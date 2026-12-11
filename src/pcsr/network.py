"""The three-level network and its stopping tolerance: code cell 1, Sec. 4 (docs/tc3_network.md)."""

# === code cell 1: three-level predictive-coding network over a continuous
#     world state. ARCHITECTURE ===
#
# Implements the specification in the preceding markdown cell. Equation numbers below
# refer to that cell throughout.
#
# SIGN CONVENTION: F is Bogacz's negative free energy and is MAXIMIZED; every state
# equation is gradient ASCENT (spec preamble item 4, Eq. 13).

import math
import torch
from pcsr.grid import DTYPE, UTTERANCES, build_grid, exclusion_indicator
from pcsr.priors import gaussian_world_prior


# `infer`'s stopping tolerance, PER UNIT of lambda_max(H) (decision I3, revised).
#
# The stopping test is max|derivative| < tolerance. A derivative cannot be resolved below
# the roundoff floor of the arithmetic that forms it, and that floor is NOT a constant:
# measured, it is 4.547e-13 * lambda_max(H), flat to four significant figures from
# theta_u = 13.4 to 61.3. The mechanism is
# arithmetic rather than fitted: a derivative is a rate times a state error, the state
# error sits at machine precision relative to the state, and the stiffest rate is
# lambda_max(H), so the floor is about 2.4 * eps * |phi_S| * lambda_max(H).
#
# I3 originally set a FIXED 1e-9, chosen to sit above the floor measured at the theta_u of
# the day (F34). The PRINCIPLE was right and the CONSTANT does not travel: 1e-9 is 12.2
# times the floor at lambda = 181, 1.8 times at lambda = 1206, where the stopping step
# already drifts 31 steps under a change in theta_u of one part in 1e15, which is exactly
# the non-reproducibility F34 set the tolerance to avoid, and BELOW the floor above
# lambda = 2177, where the test can never fire at all and the run ends at its step cap.
#
# So the tolerance is keyed to the quantity the floor tracks. The value below is 12.1
# floors, which is 1e-9's own margin at the lambda I3 was calibrated at, made scale-free:
# the old constant becomes a consequence rather than a stipulation. lambda_max(H) is not a
# quantity smuggled in from outside the system: `fast_time_constant` already computes it
# to set tau_error, and the architecture's timescale commitment is stated in terms of it
# (tau_error <= tau_state / (4 lambda_max(H))).
#
# What it buys, measured: convergence at every theta_u tested, including two that ran to
# the cap under 1e-9; 181-224 Euler steps per unit lambda against 216-220 before; and a
# stopping step that does not move at all under a 1e-15 perturbation of theta_u.
DERIVATIVE_TOLERANCE_PER_RATE = 5.5e-12


# 4. THE NETWORK

class LexicalPredictiveCodingNetwork:
    """y <- phi_L <- phi_S <- phi_u <- 1, with explicit error units.

    Clamped:      y, phi_L                       (Eqs. 6, 8)
    Variational:  phi_S, phi_u, and the error units    (fast, Eqs. 18-19)
                  theta_u                              (slow, Eq. 20)
    Fixed:        every sigma, Lambda, b, ell_0, mu_u, and the grid (Sec. 3)

    theta_u is LEARNED by default: `theta_u="learned"` sets it to theta_u*, the
    maximizer of F~ (Appendix B, Eq. B2), which is specific to every input and
    hyperparameter the network is built with, so `respawn` re-learns it on every
    override. A number instead of "learned" holds theta_u fixed, which the evaluation
    uses only as an explicitly stated control. The flow of Eq. (20) itself starts at
    `theta_u_initial` = 0, where the network is the TEMPERED control (theta_u = 0 at
    the model's sigmas), not the literal listener, which also needs sigma_S -> infinity.
    """

    def __init__(
        self,
        *,
        num_nodes=101,
        grid_half_width=6.0,
        base_prior=None,
        prior_mean=0.0,
        prior_precision=1.0,
        theta_L=None,
        num_atoms=10,
        lexical_strength=8.0,
        mu_u=1.0,
        theta_u="learned",
        theta_u_initial=0.0,
        basis_degree=2,
        sigma_lexical=1.0,
        sigma_state=1.0,
        sigma_utility=1.0,
        exclusion_sharpness=None,
        device=None,
    ):
        if prior_precision <= 0:
            raise ValueError("prior_precision must be positive")
        if lexical_strength <= 0:
            raise ValueError("lexical_strength (Lambda) must be positive")
        if theta_L is None and (int(num_atoms) != num_atoms or num_atoms < 2):
            raise ValueError(
                "num_atoms (n) must be an integer >= 2; below 2 the entries for "
                "\"some\" and \"all\" coincide"
            )
        if min(sigma_lexical, sigma_state, sigma_utility) <= 0:
            raise ValueError("variances must be positive")
        if min(sigma_lexical, sigma_state, sigma_utility) < 1.0:
            raise ValueError(
                "variances below 1 are outside the floor adopted in Sec. 3 "
                "(Friston 2005; Bogacz footnote 3)"
            )

        self.dtype = DTYPE
        self.device = device

        self.zeta, self.weights = build_grid(
            num_nodes=num_nodes,
            half_width=grid_half_width,
            dtype=self.dtype,
            device=device,
        )
        self.num_nodes = num_nodes

        # Fixed quantities (Sec. 3). Every sigma is carried symbolically although the
        # present phase fixes all three at 1, so that a later phase can unfix them
        # without the equations below changing shape.
        self.sigma_lexical = float(sigma_lexical)
        self.sigma_state = float(sigma_state)
        self.sigma_utility = float(sigma_utility)

        self.lexical_strength = float(lexical_strength)

        # LEXICAL THRESHOLD theta_L.
        #
        # logit is asymptotic at s = 0 and s = 1, so it is a bijection only on the OPEN
        # interval and the endpoints where Eq. (5) anchors "no" and "all" have no zeta
        # coordinate. Realizing E_y on the grid therefore requires a threshold
        # theta_L > 0, with E_y mapping to {zeta > -theta_L}, {zeta <= -theta_L} and
        # {zeta < theta_L} for "no", "some" and "all".
        #
        # theta_L is a generative weight of g_y, the lexical-content-to-word-form map:
        # recovering y from phi_L requires the threshold that produced it. Its gradient
        # is dF/dtheta_L = eps_y * dg_y/dtheta_L, which vanishes identically while
        # eps_y == 0 (Eq. 8), so theta_L is fixed BECAUSE phi_L is clamped rather than
        # by stipulation; unclamping phi_L makes it learnable.
        #
        # n is theta_L's denotation: sigma(-theta_L) = 1/(2n) (Eq. A5). A count where the
        # predicate has atoms; where it has none, n is the number of distinguishable steps
        # the scale affords and need not be an integer. One name, one formula: the two
        # cases differ in where n comes from, not in what Eq. (A5) says (Appendix A, O1).
        if theta_L is None:
            self.theta_L = math.log(2 * int(num_atoms) - 1)
        else:
            self.theta_L = float(theta_L)
        if self.theta_L <= 0:
            raise ValueError("theta_L must be positive")
        # derived from theta_L (Eq. A5), not an independent quantity
        self.num_atoms = (math.exp(self.theta_L) + 1.0) / 2.0
        if self.theta_L >= grid_half_width:
            raise ValueError(
                f"theta_L = {self.theta_L:.4f} exceeds the grid half-width "
                f"{grid_half_width}: E_no leaves no grid node unexcluded. Widen the "
                f"grid, or lower n (n = {self.num_atoms:.4g} requires half_width > "
                f"{self.theta_L:.4f})."
            )
        self.exclusion_sharpness = exclusion_sharpness
        # theta_u is resolved at the end of the constructor, once ell_0, B and mu_u exist:
        # "learned" needs all three (Eq. B2).
        if not (theta_u == "learned" or isinstance(theta_u, (int, float))):
            raise ValueError('theta_u must be "learned" or a number (a fixed control)')
        self.theta_u_initial = float(theta_u_initial)

        # UTILITY BASIS B (K x m). The default m = 2 takes zeta and zeta^2, orthonormalized under the
        # quadrature inner product against the constant function and each other. The
        # linear component separates "no" from {"some", "all"} and the quadratic
        # separates "some" from {"no", "all"}, so all three utterances receive
        # distinct projections.
        if basis_degree < 1:
            raise ValueError("basis_degree must be at least 1")
        self.basis_degree = int(basis_degree)

        raw = [torch.ones_like(self.zeta)] + [
            self.zeta ** d for d in range(1, self.basis_degree + 1)
        ]
        orthonormal = []
        for vector in raw:
            for previous in orthonormal:
                vector = vector - self.inner(vector, previous) * previous
            norm = torch.sqrt(self.inner(vector, vector))
            if float(norm) <= 1e-12:
                raise ValueError("basis degenerated during orthonormalization")
            orthonormal.append(vector / norm)
        # discard the constant, keep the m read-out-relevant directions
        self.basis = torch.stack(orthonormal[1:], dim=1)          # (K, m)
        self.num_basis = self.basis.shape[1]

        # mu_u: the weight on the terminating tonic node, one per basis direction.
        # Scalars broadcast.
        #
        # mu_u MUST BE NONZERO. The terminating contribution to g_S is theta_u * B * mu_u,
        # so at mu_u = 0 it is identically zero for every theta_u: the chain stops rather
        # than terminates, phi_u loses its anchor, and theta_u becomes unidentifiable --
        # it diverges by shifting magnitude out of the priced factor phi_u into the
        # unpriced theta_u along the exact degeneracy (theta_u, phi_u) -> (c theta_u,
        # phi_u / c), which leaves g_S invariant. This is not a departure from Bogacz:
        # his Eq. (25) model diverges identically at v_p = 0 (argmax theta = u / v_p).
        # v_p != 0 is an unstated premise of his construction, whose worked example
        # takes v_p = 3. The value 1.0 is a stipulation; a terminating prior is a fixed
        # boundary condition and has no target to be derived from.
        mu_u_tensor = torch.as_tensor(mu_u, dtype=self.dtype, device=device)
        if mu_u_tensor.ndim == 0:
            mu_u_tensor = mu_u_tensor.expand(self.num_basis).clone()
        if mu_u_tensor.shape != (self.num_basis,):
            raise ValueError(f"mu_u must be a scalar or have shape ({self.num_basis},)")
        self.mu_u = mu_u_tensor

        # Log of the base world prior, ell_0 (Sec. 3). `base_prior` is any callable
        # zeta -> log-density; when omitted, `gaussian_world_prior` at the given
        # mean and precision.
        #
        # The result is renormalized against the quadrature measure so that
        # sum_k w_k exp(ell_0) = 1 exactly on the truncated grid. An analytically
        # normalized density is not grid-normalized once the grid is cut off, and the
        # spec (Sec. 9.1) notes that phi_S is pinned in absolute terms, so the constant
        # is worth getting right even though it happens to be invisible here: B is
        # orthogonal to the constant function by construction, so <1, b_j> = 0 and an
        # additive shift in ell_0 reaches neither phi_u* (Eq. 16) nor the read-out.
        if base_prior is None:
            base_prior = gaussian_world_prior(prior_mean, prior_precision)
        if not callable(base_prior):
            raise TypeError("base_prior must be a callable zeta -> log-density")

        self.prior_mean = float(prior_mean)
        self.prior_precision = float(prior_precision)
        self.base_prior = base_prior
        self.base_prior_description = getattr(base_prior, "description", "custom")

        raw_log_prior = base_prior(self.zeta)
        if raw_log_prior.shape != self.zeta.shape:
            raise ValueError("base_prior must return one log-density per grid node")
        shift = raw_log_prior.max()
        prior_grid_mass = torch.sum(self.weights * torch.exp(raw_log_prior - shift))
        self.base_log_prior = raw_log_prior - shift - torch.log(prior_grid_mass)

        # retained so that probe networks can be respawned with the same configuration
        self._configuration = dict(
            num_nodes=num_nodes,
            grid_half_width=grid_half_width,
            base_prior=base_prior,
            prior_mean=prior_mean,
            prior_precision=prior_precision,
            theta_L=theta_L,
            num_atoms=num_atoms,
            lexical_strength=lexical_strength,
            mu_u=self.mu_u.clone(),
            theta_u=theta_u,
            theta_u_initial=theta_u_initial,
            basis_degree=basis_degree,
            sigma_lexical=sigma_lexical,
            sigma_state=sigma_state,
            sigma_utility=sigma_utility,
            exclusion_sharpness=exclusion_sharpness,
            device=device,
        )

        # theta_u: learned (theta_u*, Eq. B2) unless a fixed control value is given.
        # "learned" is what `_configuration` carries, so every respawn re-learns it for
        # its own inputs and hyperparameters (a variational theta_u is a commitment of
        # the model, not a setting carried over between configurations).
        self.theta_u_learned = theta_u == "learned"
        self.theta_u = (
            self.learned_theta_u() if self.theta_u_learned else float(theta_u)
        )

    def respawn(self, **overrides):
        """A new network with this one's configuration, plus any overrides.

        theta_u is re-learned for the new configuration unless the override, or the
        configuration being copied, fixes it to a number."""
        return LexicalPredictiveCodingNetwork(**{**self._configuration, **overrides})

    # === quadrature (Eq. 2) ===

    def inner(self, f, h):
        """<f, h> under the fixed quadrature measure (Eq. 2)."""
        return torch.sum(self.weights * f * h)

    def project(self, f):
        """B^T W f: contract a field onto the m basis directions (Eq. 3)."""
        return torch.mv(self.basis.T, self.weights * f)

    def squared_norm(self, f):
        return self.inner(f, f)

    @staticmethod
    def dot(a, b):
        """Ordinary inner product, for the utility vector (no quadrature measure)."""
        return torch.sum(a * b)

    # === clamped lexical field (Eqs. 5-6) ===

    def lexical_field(self, utterance):
        """phi_L = Lambda * chi_y, clamped by the observed utterance."""
        chi = exclusion_indicator(
            utterance,
            self.zeta,
            self.theta_L,
            sharpness=self.exclusion_sharpness,
        )
        return self.lexical_strength * chi

    # === generative pass (Sec. 4) ===

    def predict_lexical(self, phi_S):
        """g_L(phi_S) = ell_0 - phi_S (Eq. 9).

        The complement, transported to log-weights and reflected through the base world
        base world prior rather than through zero. Still an affine involution --
        g_L(g_L(x)) = x, so the structure of Eq. (9) is unchanged; ell_0 supplies the
        reference point the complement is taken about."""
        return self.base_log_prior - phi_S

    def predict_state(self, phi_u, theta_u=None):
        """g_S(phi_u) = theta_u * B phi_u (Eq. 10, with M = B theta_u of Sec. 8.4).

        ell_0 has moved to g_L, so the utility level's prediction of the situation is
        now purely its own contribution, with no tonic offset. `theta_u=None` uses the
        network's own theta_u, which is theta_u* unless it was fixed as a control."""
        theta = self.theta_u if theta_u is None else float(theta_u)
        return theta * torch.mv(self.basis, phi_u)

    def residuals(self, phi_S, phi_u, phi_L, theta_u=None):
        """r_L, r_S, r_u of Eq. (11). r_y == 0 by Eq. (8) and is omitted; Appendix A
        gives its space (Eq. 4) and why omitting it is safe (Eq. A3)."""
        r_lexical = phi_L - self.predict_lexical(phi_S)
        r_state = phi_S - self.predict_state(phi_u, theta_u=theta_u)
        r_utility = phi_u - self.mu_u
        return r_lexical, r_state, r_utility

    def free_energy(self, phi_S, phi_u, phi_L, theta_u=None):
        """Bogacz's F, to be MAXIMIZED (Eq. 13). The log-sigma terms vanish at
        sigma = 1 and are constant in every variational quantity; they are carried
        only to mark where a precision-bearing version would reintroduce them."""
        r_lexical, r_state, r_utility = self.residuals(
            phi_S, phi_u, phi_L, theta_u=theta_u
        )
        quadratic = (
            -0.5 * self.squared_norm(r_lexical) / self.sigma_lexical
            - 0.5 * self.squared_norm(r_state) / self.sigma_state
            - 0.5 * self.dot(r_utility, r_utility) / self.sigma_utility
        )
        normalizer = -0.5 * (
            self.num_nodes * math.log(self.sigma_lexical)
            + self.num_nodes * math.log(self.sigma_state)
            + self.num_basis * math.log(self.sigma_utility)
        )
        return quadratic + normalizer

    # === read-out (Eq. 12) ===

    def read_out(self, phi_S):
        """Normalized belief q(zeta_k), computed in log-space (Sec. 9.2 caveat 2)."""
        shifted = phi_S - phi_S.max()
        unnormalized = torch.exp(shifted)
        return unnormalized / torch.sum(self.weights * unnormalized)

    # === closed-form targets (Sec. 6) ===

    def closed_form_fixed_point(self, utterance, theta_u=None):
        """Eqs. (15)-(16), generalized to arbitrary fixed sigma and to B of Sec. 8.4.

        Writing S = sigma_L + sigma_S, G = B^T W B and c = B^T W (ell_0 - phi_L),

            (I + sigma_u theta^2 G / S) phi_u* = mu_u + sigma_u theta c / S
            phi_S* = [sigma_L theta B phi_u* + sigma_S (ell_0 - phi_L)] / S

        The signs follow ell_0 having moved into g_L (Eq. 9): the utility level couples
        to the NET ell_0 - phi_L where it coupled to the sum ell_0 + phi_L before.

        At sigma = 1 and m = 1 these reduce to Eqs. (15)-(16) as written. G = I for the
        orthonormal basis built above, but the m x m system is solved in general so the
        result stays correct if a later phase supplies a non-orthonormal B.

        Because the model is linear-Gaussian while phi_L is clamped (Sec. 8.6), these
        are exact, and they are the correctness test for `infer`.
        """
        theta = self.theta_u if theta_u is None else float(theta_u)
        phi_L = self.lexical_field(utterance)
        total_sigma = self.sigma_lexical + self.sigma_state

        gram = self.basis.T @ (self.weights[:, None] * self.basis)
        # ell_0 now enters through g_L, so the utility level couples to the NET of ell_0
        # and lexicon, ell_0 - phi_L, where before it coupled to their sum.
        coupling = self.project(self.base_log_prior - phi_L)

        matrix = (
            torch.eye(self.num_basis, dtype=self.dtype, device=self.device)
            + self.sigma_utility * theta ** 2 * gram / total_sigma
        )
        rhs = self.mu_u + self.sigma_utility * theta * coupling / total_sigma
        phi_u_star = torch.linalg.solve(matrix, rhs)

        phi_S_star = (
            self.sigma_lexical * self.predict_state(phi_u_star, theta_u=theta)
            + self.sigma_state * (self.base_log_prior - phi_L)
        ) / total_sigma

        return phi_S_star, phi_u_star

    # === the literal listener (Part C, Part D) ===

    def literal_fixed_point(self, utterance):
        """phi_S of the LITERAL listener: the base world prior restricted by the entry.

        phi_S = ell_0 - phi_L, whose read-out is q_lit proportional to
        p_0 * exp(-Lambda chi_y): the base world prior times the soft semantic mask, and nothing
        else. This is the baseline the mass shift criterion of Text cell 4 Part C
        is measured against.

        It is a fixed point of THIS network, not an external construction. Eq. (15)
        reads phi_S* = [sigma_L theta_u B phi_u + sigma_S (ell_0 - phi_L)] / S with
        S = sigma_L + sigma_S, so sigma_S -> infinity sends it to ell_0 - phi_L: the
        situation level keeps no prior of its own and the lexical channel alone fixes
        the belief. That limit is what "literal" means here.

        NOT the same as theta_u = 0. At theta_u = 0 the r_S term still penalizes phi_S
        against a prediction of zero, which leaves phi_S* = (ell_0 - phi_L)/2: the
        literal posterior TEMPERED by one half, since the read-out (Eq. 12) is
        exponential. The half is a genuine temperature, so the theta_u = 0 belief is
        flatter than the literal one and holds systematically more mass at the ends of
        the scale. Both are reported below: this is the baseline, and theta_u = 0 is
        kept beside it as the temperature-matched control. The tempered control is
        also where the flow of Eq. (20) starts (`theta_u_initial`); the literal
        listener is not.
        """
        return self.base_log_prior - self.lexical_field(utterance)

    # === the learned theta_u (Sec. 8.5, Appendix B) ===

    def theta_u_stationary_points(self, utterances=None):
        """Both roots of Eq. (B2): (theta_u*, theta_min), the maximizer and the minimum.

        Eliminating phi_S and phi_u (exact by Sec. 8.6) reduces F, averaged over the
        exposure ensemble `utterances` (default: the three utterances at uniform
        p(y), Appendix B), to

            F~(theta) = const - sum_y ||theta mu_u - c_y||^2 / (2 (sigma_u theta^2 + S)),
                S = sigma_L + sigma_S,        c_y = B^T W (ell_0 - phi_L,y),

        whose stationarity equation is the quadratic

            sigma_u <mu_u, sum c> theta^2 + (n S ||mu_u||^2 - sigma_u sum ||c_y||^2) theta
                                                          - S <mu_u, sum c> = 0,

        n the number of utterances. The roots have product -S / sigma_u < 0: exactly one
        of each sign, the maximizer being the one with sign <mu_u, sum c>. The reduction
        uses G = B^T W B = I, which the basis built above satisfies.
        """
        utterances = UTTERANCES if utterances is None else list(utterances)
        gram = self.basis.T @ (self.weights[:, None] * self.basis)
        identity = torch.eye(self.num_basis, dtype=self.dtype, device=self.device)
        if float((gram - identity).abs().max()) > 1e-10:
            raise NotImplementedError(
                "the closed form of Eq. (B2) assumes B^T W B = I (the basis built here)"
            )
        couplings = [self.project(self.base_log_prior - self.lexical_field(y))
                     for y in utterances]
        total = torch.stack(couplings).sum(dim=0)
        S = self.sigma_lexical + self.sigma_state
        a = self.sigma_utility * float(self.dot(self.mu_u, total))
        if a == 0.0:
            raise ValueError(
                "<mu_u, sum_y c_y> = 0: F~ has no interior maximizer and theta_u "
                "diverges (Appendix B's degenerate ray)"
            )
        b = (len(utterances) * S * float(self.dot(self.mu_u, self.mu_u))
             - self.sigma_utility * sum(float(self.dot(c, c)) for c in couplings))
        c0 = -S * a / self.sigma_utility
        root = math.sqrt(b * b - 4.0 * a * c0)       # discriminant > 0: a * c0 < 0
        # numerically stable pair: q = -(b + sign(b) root) / 2
        q = -0.5 * (b + math.copysign(root, b))
        roots = (q / a, c0 / q)
        maximizer = roots[0] if (roots[0] > 0) == (a > 0) else roots[1]
        minimum = roots[1] if maximizer == roots[0] else roots[0]
        return maximizer, minimum

    def learned_theta_u(self, utterances=None):
        """theta_u*, the maximizer of F~ (Eq. B2): the value Eq. (20) ascends to."""
        return self.theta_u_stationary_points(utterances)[0]

    # === Hessian check (Eq. 21) ===

    def hessian_quadratic_form(self, v, t, theta_u=None):
        """(v, t)^T grad^2 F (v, t) of Eq. (21), in the sigma-weighted form

            -||v||^2/sigma_L - ||v - theta_u B t||^2/sigma_S - ||t||^2/sigma_u,

        obtained by reading off the directional derivative of each residual. Strictly
        negative for (v, t) != 0, for every theta_u and every Lambda (Sec. 8.1), and
        for arbitrary B and m (Sec. 8.4).
        """
        theta = self.theta_u if theta_u is None else float(theta_u)
        return (
            -self.squared_norm(v) / self.sigma_lexical
            - self.squared_norm(v - theta * torch.mv(self.basis, t)) / self.sigma_state
            - self.dot(t, t) / self.sigma_utility
        )

    # === recurrent inference (Sec. 7) ===

    def stiffest_state_rate(self, theta_u=None):
        """lambda_max(H), H = -grad^2 F in the state (Eqs. 21-22), quadrature metric.

        The rate of the stiffest state mode under Eq. (19) with instantaneous errors.
        Eq. (28) is H's diagonal phi_u entry, 1/sigma_u + theta_u^2 lambda_max(G)/sigma_S;
        the coupling to phi_S puts the top eigenvalue slightly above it (810.69 against
        809.69 at the Gaussian theta_u*).

        Computed blockwise, without decomposing H (Appendix G Sec. 1). In the symmetrized
        coordinates diag(W^1/2, I) H diag(W^-1/2, I), which have H's eigenvalues, H couples
        phi_S to phi_u only through W^1/2 B, whose singular values are the square roots
        of the eigenvalues gamma_j of G = B^T W B. So H splits into one 2 x 2 block per
        gamma_j,

            [[a,                            -theta sqrt(gamma_j) / sigma_S       ],
             [-theta sqrt(gamma_j) / sigma_S, 1/sigma_u + theta^2 gamma_j / sigma_S]],

        with a = 1/sigma_L + 1/sigma_S, and acts as a on the directions of phi_S that B
        does not reach. Every block's larger root is at least a, so lambda_max(H) is the
        largest of those roots. Exact for every sigma and every B, orthonormal or not, and
        Theta(K m^2) where a dense decomposition of H is Theta(K^3). At sigma = 1 and
        G = I it is theta_u^2 + 2, Eq. (G1).
        """
        theta = self.theta_u if theta_u is None else float(theta_u)
        a = 1.0 / self.sigma_lexical + 1.0 / self.sigma_state
        gram = self.basis.T @ (self.weights[:, None] * self.basis)
        gammas = torch.linalg.eigvalsh(gram).clamp(min=0.0)       # roundoff below zero
        d = 1.0 / self.sigma_utility + theta ** 2 * gammas / self.sigma_state
        coupling = theta ** 2 * gammas / self.sigma_state ** 2
        roots = 0.5 * ((a + d) + torch.sqrt((a - d) ** 2 + 4.0 * coupling))
        return float(roots.max())
    def fast_time_constant(self, theta_u=None, tau_state=1.00):
        """The D4 commitment: the largest tau_error that keeps every mode non-oscillatory.

        Eliminating the error units from Eqs. (18)-(19) gives, for each eigenvalue
        lambda of H, the pair of rates s solving

            tau_error tau_state s^2 + tau_state s + lambda = 0,

        plus s = -1/tau_error for the error directions the states do not read. Both
        roots are real iff tau_error <= tau_state / (4 lambda), so the bound is set by
        lambda_max(H) and is a critical damping, not a rule of thumb. It scales as
        theta_u^-2: the error units must be fast relative to the stiffest state mode,
        not only relative to tau_state (Sec. 8.3's tau_error << tau_state is the
        theta_u -> 0 end of it). Above the bound the stiff mode rings and F is not
        monotone along the flow, which Sec. 8.2 asserts.
        """
        return tau_state / (4.0 * self.stiffest_state_rate(theta_u))

    @torch.no_grad()
    def infer(
        self,
        utterance,
        *,
        dt=None,
        tau_error=None,
        tau_state=1.00,
        max_steps=None,
        max_time=1000.0,
        derivative_tolerance=None,
        patience=10,
        record_history=True,
        theta_u=None,
    ):
        """Integrate Eqs. (18)-(19) to the fixed point.

        The time constants follow the D4 commitment (`fast_time_constant`): by default
        tau_error sits at the critical-damping bound tau_state / (4 lambda_max(H)),
        which depends on theta_u, and dt = tau_error / 2. `max_steps` defaults to
        `max_time` / dt, so the time horizon, not the step count, is what is fixed.
        F is monitored but never differentiated: the messages are computed locally and
        F only records that they are ascending it.

        derivative_tolerance: the stopping test is max|derivative| < this for
        `patience` consecutive steps. It is set ABOVE the floating-point floor on
        purpose, because a tolerance inside that band is crossed by roundoff rather
        than by the dynamics: the step count then moves by hundreds under a change in
        theta_u of one part in 1e15, and two implementations of the same gradient
        disagree on it.

        THE FLOOR IS NOT A CONSTANT. It is 4.547e-13 * lambda_max(H) (see
        `DERIVATIVE_TOLERANCE_PER_RATE`), so the tolerance is not one either: by default
        it is DERIVATIVE_TOLERANCE_PER_RATE * lambda_max(H), which holds the margin above
        the floor fixed at 12.1 at every theta_u. The old fixed 1e-9 is what this
        returns at lambda = 182, and it is reported in the result so that anything
        checked against it can be checked in units of it rather than against a constant
        of its own.

        The fixed point is correspondingly accurate to about the tolerance: the
        residual displacement lies in H's slowest direction, where the rate is 1, so
        |phi - phi*| is the tolerance rather than the tolerance over lambda. That is
        1.6e-10 at theta_u = 5.3 and 2.1e-8 at theta_u = 61.3, four orders below
        anything reported in either case.
        """
        if utterance not in UTTERANCES:
            raise ValueError(f"utterance must be one of {UTTERANCES}")
        theta = self.theta_u if theta_u is None else float(theta_u)
        if derivative_tolerance is None:
            derivative_tolerance = (
                DERIVATIVE_TOLERANCE_PER_RATE * self.stiffest_state_rate(theta)
            )
        bound = self.fast_time_constant(theta, tau_state=tau_state)
        tau_error = bound if tau_error is None else tau_error
        dt = 0.5 * tau_error if dt is None else dt
        if min(dt, tau_error, tau_state) <= 0:
            raise ValueError("dt and both time constants must be positive")
        if dt > tau_error:
            raise ValueError("require dt <= tau_error (Euler, Sec. 8.3)")
        if tau_error >= tau_state:
            raise ValueError("require tau_error << tau_state (Sec. 8.3)")
        if tau_error > bound * (1.0 + 1e-12):
            raise ValueError(
                f"tau_error={tau_error:.3g} violates the timescale commitment "
                f"tau_error <= tau_state / (4 lambda_max(H)) = {bound:.3g} at "
                f"theta_u = {theta:.4g}: the stiffest mode would oscillate"
            )
        # The loop updates the error units first and the states from the updated errors,
        # so each mode of H with eigenvalue lambda steps by a 2 x 2 map of determinant
        # 1 - dt/tau_error and trace 2 - dt/tau_error - dt^2 lambda / (tau_error tau_state)
        # (Appendix G Sec. 3). Under the guards above both of its factors are real and lie
        # in [0, 1) for every lambda <= lambda_max(H), so the loop is stable and does not
        # oscillate without a separate check.
        if max_steps is None:
            max_steps = int(math.ceil(max_time / dt))

        phi_L = self.lexical_field(utterance)

        # initialization: the belief starts at the base world prior, the utility state at the
        # mean of its terminating prior, and every error unit silent.
        phi_S = self.base_log_prior.clone()
        phi_u = self.mu_u.clone()

        eps_lexical = torch.zeros_like(phi_S)
        eps_state = torch.zeros_like(phi_S)
        eps_utility = torch.zeros_like(phi_u)

        history = []
        settled = 0
        converged = False

        for step in range(max_steps):
            r_lexical, r_state, r_utility = self.residuals(
                phi_S, phi_u, phi_L, theta_u=theta
            )

            # Eq. (18): tau_e * eps_dot = r - eps
            eps_lexical_dot = (r_lexical / self.sigma_lexical - eps_lexical) / tau_error
            eps_state_dot = (r_state / self.sigma_state - eps_state) / tau_error
            eps_utility_dot = (
                r_utility / self.sigma_utility - eps_utility
            ) / tau_error

            eps_lexical = eps_lexical + dt * eps_lexical_dot
            eps_state = eps_state + dt * eps_state_dot
            eps_utility = eps_utility + dt * eps_utility_dot

            # Eq. (19): state units ascend F. The lexical error arrives inhibitorily
            # because g_L' = -I.
            phi_s_dot = (-eps_state - eps_lexical) / tau_state
            phi_u_dot = (
                -eps_utility + theta * self.project(eps_state)
            ) / tau_state

            max_derivative = max(
                float(eps_lexical_dot.abs().max()),
                float(eps_state_dot.abs().max()),
                float(eps_utility_dot.abs().max()),
                float(phi_s_dot.abs().max()),
                float(phi_u_dot.abs().max()),
            )

            if record_history:
                history.append(
                    {
                        "step": step,
                        "free_energy": float(
                            self.free_energy(phi_S, phi_u, phi_L, theta_u=theta)
                        ),
                        "max_derivative": max_derivative,
                        "phi_u": phi_u.tolist(),
                    }
                )

            settled = settled + 1 if max_derivative < derivative_tolerance else 0
            if settled >= patience:
                converged = True
                break

            phi_S = phi_S + dt * phi_s_dot
            phi_u = phi_u + dt * phi_u_dot

            if not (torch.isfinite(phi_S).all() and torch.isfinite(phi_u).all()):
                raise FloatingPointError(
                    "non-finite activity: reduce dt or lower the lexical strength"
                )

        r_lexical, r_state, r_utility = self.residuals(
            phi_S, phi_u, phi_L, theta_u=theta
        )

        return {
            "utterance": utterance,
            "converged": converged,
            "steps": step + 1,
            "phi_S": phi_S,
            "phi_u": phi_u,
            "phi_L": phi_L,
            "q": self.read_out(phi_S),
            "free_energy": self.free_energy(phi_S, phi_u, phi_L, theta_u=theta),
            "error_units": {
                "lexical": eps_lexical,
                "state": eps_state,
                "utility": eps_utility,
            },
            "residuals": {
                "lexical": r_lexical,
                "state": r_state,
                "utility": r_utility,
            },
            "theta_u": theta,
            "dt": dt,
            "tau_error": tau_error,
            "derivative_tolerance": derivative_tolerance,
            "history": history,
        }

    # === the slow parameter (Sec. 7 Eq. 20, Sec. 8.5) ===

    def theta_u_gradient(self, result):
        """dF/dtheta_u = phi_u <eps_S, b> (Eq. 20).

        This is Bogacz Eq. (25), dF/dtheta = eps_u * phi, the error BELOW times the
        state ABOVE, with phi_S being a field rather than a scalar, which is the only
        reason the contraction against b appears. Eq. (29) is the same quantity for a
        nonlinear h; ours is h = identity."""
        return self.dot(
            result["phi_u"], self.project(result["error_units"]["state"])
        )

    def learn_theta_u(
        self,
        utterances,
        *,
        tolerance,
        tau_theta=20.0,
        num_updates=50,
        tau_state=1.00,
        theta_u_initial=None,
        **infer_kwargs,
    ):
        """Integrate Eq. (20), tau_theta * d(theta_u)/dt = dF/d(theta_u), from theta_u(0).

        There is no learning rate here, and none is needed. Bogacz gives the GRADIENT
        (his Eqs. 25 and 29) and states that parameters move proportionally to it; the
        constant of proportionality is a time constant of exactly the kind Eqs. (18)
        and (19) already carry for the error and state units. So theta_u takes a third,
        tau_theta, and the architecture requires

            tau_error <= tau_state / (4 lambda_max(H)),    tau_state << tau_theta,

        the slow end of the same ordering whose fast end is `fast_time_constant`.
        tau_theta sets the RATE only: the fixed point of the flow is the stationary
        point of F~(theta_u) = max_x F(x, theta_u) and does not depend on it.

        The flow starts at `theta_u_initial` (default: the network's, 0), one start
        shared by every configuration. There the network is the TEMPERED control; the
        update is <mu_u, sum_y c_y>-driven and nonzero, so theta_u leaves zero at once,
        toward theta_u*: the roots of Eq. (B2) have opposite signs, so zero lies
        between the minimum and the maximizer, on the maximizer's rising side. The
        network's theta_u is left where the flow ends. Every update re-derives the fast
        time constants from the current theta_u, since H stiffens as theta_u^2.

        HALTING (A19). The flow stops when its own update falls below `tolerance`:
        |delta theta_u| = (tau_state / tau_theta) |gradient| < tolerance. That is the
        ONLY stopping rule. It reads the size of the step the unit has just taken and
        nothing else: no closed form, and nothing about the shape of the trajectory,
        which the unit has no access to. `infer` halts the fast subsystem by the same
        mechanism at its own timescale.

        `tolerance` HAS NO DEFAULT, so every call names it and no result inherits a
        value silently. Halting by a tolerance is offered as a DIRECTION and not as a
        commitment (A19, demoted): the fast loop's own tolerance is keyed to
        lambda_max(H), which is an unsettled locality problem of the same kind as the
        timescale bound's (D12). The value here is ad hoc in any case. Predictions are therefore reported
        at theta_u* (Eq. B2), the asymptote of this flow, which carries no tolerance;
        a theta_u taken FROM this flow is a REALIZABLE one and carries on its face the
        tolerance it halted at.

        `num_updates` is a CAP and not a stopping rule. Reaching it means the flow did
        not halt, which is a fact to report rather than a result to use, so it raises.

        Requires <mu_u, sum_y c_y> != 0 (Appendix B). mu_u != 0 (Sec. 3) is
        necessary but not sufficient; otherwise F~ has no stationary point and this
        flow diverges.
        """
        if tolerance <= 0:
            raise ValueError(
                "tolerance must be positive: it is the halting mechanism (A19), and "
                "a nonpositive one never fires"
            )
        if num_updates < 1:
            raise ValueError(
                "num_updates caps the flow and must be at least 1; it is a cap, not "
                "a stopping rule"
            )
        if tau_theta <= tau_state:
            raise ValueError(
                "require tau_state << tau_theta: the fast subsystem must equilibrate "
                "between theta_u updates for Eq. (20) to be ascent on F~"
            )
        # necessary part only; the full requirement is Appendix B's
        if float(self.mu_u.abs().max()) == 0.0:
            raise ValueError(
                "mu_u = 0 leaves theta_u unidentifiable (Sec. 3). This test is the "
                "necessary part only: Appendix B requires <mu_u, sum_y c_y> != 0, "
                "which a nonzero mu_u on a degenerate ray still violates "
                "(Text cell 5 Part B Sec. 6)."
            )
        if "dt" in infer_kwargs or "tau_error" in infer_kwargs:
            raise ValueError(
                "dt and tau_error are re-derived at every update from the current "
                "theta_u (`fast_time_constant`); a fixed value would break the "
                "commitment as |theta_u| grows"
            )

        self.theta_u = self.theta_u_initial if theta_u_initial is None else float(theta_u_initial)
        self.theta_u_learned = False       # theta_u now follows the flow, not theta_u*

        trace = []
        for update in range(num_updates):
            gradient = 0.0
            free_energy = 0.0
            for utterance in utterances:
                result = self.infer(
                    utterance, record_history=False, tau_state=tau_state, **infer_kwargs
                )
                if not result["converged"]:
                    raise RuntimeError(
                        f"fast subsystem did not equilibrate for {utterance!r}; "
                        "the two-timescale argument of Sec. 8.5 does not apply"
                    )
                gradient += float(self.theta_u_gradient(result))
                free_energy += float(result["free_energy"])

            gradient /= len(utterances)
            free_energy /= len(utterances)

            trace.append(
                {"update": update, "theta_u": self.theta_u,
                 "gradient": gradient, "free_energy": free_energy}
            )
            step = (tau_state / tau_theta) * gradient
            self.theta_u = self.theta_u + step
            if abs(step) < tolerance:
                return trace

        raise RuntimeError(
            f"theta_u did not halt within num_updates={num_updates}: the last update "
            f"was {abs(step):.3e}, at or above tolerance={tolerance:.3e}, with theta_u "
            f"at {self.theta_u:.6f}. num_updates is a cap and not a stopping rule "
            "(A19), so a run that reaches it HAS NOT HALTED: report the configuration "
            "as one that does not halt at this tolerance within this cap, rather than "
            "reading its theta_u as a realizable value."
        )


def default_network():
    """The network every report evaluates: code cell 2's `evaluation_network`."""
    return LexicalPredictiveCodingNetwork()
