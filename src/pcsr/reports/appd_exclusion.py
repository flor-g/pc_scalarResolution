"""Code cell D: the numbers Appendix D quotes (docs/appd_exclusion.md).

Run: python -m pcsr run appd
"""

# === Code Cell D: the numbers Appendix D quotes. EVALUATION ===
#
# Two alternatives to the model are built here, each as a network of its own and each
# solved from its own free energy, Eq. (13): the truth-set convention of Secs. 1-3, and
# the g_S placement of ell_0 of Sec. 5. Both are counterfactual manipulations, not
# controls: no setting of this model produces either.
#
# The truth-set convention is built with phi_L = Lambda chi_T and
# the order-preserving g_L(phi_S) = phi_S - ell_0, and solved from its own free energy,
# Eq. (13), by Newton's method, which is exact for a quadratic. Nothing is carried over
# from the exclusion convention's closed forms, so the agreements below are measured, not
# built in. Its theta_u* is found by bisection on the gradient of Eq. (20) at that
# equilibrium.

import math
import numpy as np
from pcsr.grid import UTTERANCES, exclusion_indicator
from pcsr.priors import beta_world_prior
from pcsr.network import LexicalPredictiveCodingNetwork
from pcsr.reports.tc4_evaluation import criterion_for_some, part_d_priors
from pcsr.reports.tc4b_strong_lambda import DELTA_ALL_ALPHA, STRONG_LAMBDA
from pcsr.reports.appg_complexity import state_hessian


class TruthSetNetwork(LexicalPredictiveCodingNetwork):
    """Appendix D's alternative: each entry fixed by its truth set T_y (Eq. D1).

    Construct it with a numeric theta_u: the parent's closed forms and its learned
    theta_u* are the exclusion convention's, and are not used here."""

    def lexical_field(self, utterance):
        return self.lexical_strength * (1.0 - exclusion_indicator(
            utterance, self.zeta, self.theta_L, sharpness=self.exclusion_sharpness))

    def predict_lexical(self, phi_S):
        return phi_S - self.base_log_prior


def settle_by_newton(net, phi_L, theta_u):
    """The maximizer of Eq. (13) over (phi_S, phi_u): a Newton step and one refinement.

    F is quadratic in x = (phi_S, phi_u). Its Hessian is therefore constant: -D H D, with H the
    symmetrized Hessian of Appendix G (`state_hessian`) and D = diag(sqrt(w), 1). Its gradient is
    read off F itself, by central differences at unit step, which are exact for a quadratic up to
    roundoff; so the solver does not use the messages whose closed forms it is checked against."""
    size = net.num_nodes

    def energy(x):
        return float(net.free_energy(x[:size], x[size:], phi_L, theta_u=theta_u))

    def gradient(x):
        g = np.empty_like(x)
        for i in range(len(x)):
            up, down = x.copy(), x.copy()
            up[i] += 1.0
            down[i] -= 1.0
            g[i] = 0.5 * (energy(up) - energy(down))
        return g

    root = np.concatenate([np.sqrt(net.weights), np.ones(net.num_basis)])
    hessian = -root[:, None] * state_hessian(net, theta_u) * root[None, :]
    x = np.zeros(size + net.num_basis, dtype=net.dtype)
    for _ in range(2):
        x = x - np.linalg.solve(hessian, gradient(x))
    return x[:size], x[size:]


def learned_by_bisection(net, bisections=40):
    """theta_u* as the zero of Eq. (20)'s gradient at the Newton equilibrium."""
    def gradient(theta):
        total = 0.0
        for y in UTTERANCES:
            phi_L = net.lexical_field(y)
            phi_S, phi_u = settle_by_newton(net, phi_L, theta)
            _, r_state, _ = net.residuals(phi_S, phi_u, phi_L, theta_u=theta)
            total += float(net.dot(phi_u, net.project(r_state / net.sigma_state)))
        return total / len(UTTERANCES)

    sign = 1.0 if gradient(0.0) > 0 else -1.0
    low, high = 1e-3, 1e6
    for _ in range(bisections):
        middle = math.sqrt(low * high)
        if sign * gradient(sign * middle) > 0:
            low = middle
        else:
            high = middle
    return sign * math.sqrt(low * high)


def appendix_d_report(net):
    star = net.theta_u
    truth = TruthSetNetwork(theta_u=star)
    solver_gap = max(float(np.abs(settle_by_newton(net, net.lexical_field(y), star)[0]
                            - net.closed_form_fixed_point(y)[0]).max()) for y in UTTERANCES)
    print("APPENDIX D, Sec. 1: THE TRUTH-SET CONVENTION AGAINST THE EXCLUSION CONVENTION")
    print(f"  (Newton's method reproduces the exclusion convention's closed form to {solver_gap:.1e})")
    print(f"  theta_u*: {learned_by_bisection(truth):.5f} under T, {star:.5f} under E")

    utility_gap = coupling_gap = readout_gap = 0.0
    shifts = []
    for y in UTTERANCES:
        phi_S_E, phi_u_E = net.closed_form_fixed_point(y)
        phi_S_T, phi_u_T = settle_by_newton(truth, truth.lexical_field(y), star)
        utility_gap = max(utility_gap, float(np.abs(phi_u_T - phi_u_E).max()))
        coupling_gap = max(coupling_gap, float(np.abs(
            truth.project(truth.base_log_prior + truth.lexical_field(y))
            - net.project(net.base_log_prior - net.lexical_field(y))).max()))
        readout_gap = max(readout_gap, float(np.abs(truth.read_out(phi_S_T)
                                              - net.read_out(phi_S_E)).max()))
        shifts.append(phi_S_T - phi_S_E)
    shifts = np.concatenate(shifts)
    predicted = net.sigma_state * net.lexical_strength / (net.sigma_lexical + net.sigma_state)
    print(f"  at theta_u*: phi_u* agrees to {utility_gap:.1e}; c_y, as B^T W (ell_0 + phi_L) under T,"
          f" to {coupling_gap:.1e}")
    print(f"  phi_S*(T) - phi_S*(E) = {float(shifts.mean()):+.6f} everywhere to "
          f"{float(shifts.max() - shifts.min()):.1e}, against Eq. (D3)'s "
          f"sigma_S Lambda / (sigma_L + sigma_S) = {predicted:+.6f}")
    print(f"  the read-out agrees to {readout_gap:.1e}")
    for label, theta in (("learned theta_u*", star), ("theta_u = 1, a control", 1.0)):
        exclusion = net.respawn(theta_u=theta)
        truth_theta = TruthSetNetwork(theta_u=theta)
        under_E, under_T = [], []
        for y in UTTERANCES:
            phi_S, phi_u = exclusion.closed_form_fixed_point(y)
            under_E.append(float(exclusion.squared_norm(phi_S - exclusion.predict_state(phi_u))) ** 0.5)
            phi_S, phi_u = settle_by_newton(truth_theta, truth_theta.lexical_field(y), theta)
            under_T.append(float(truth_theta.squared_norm(phi_S - truth_theta.predict_state(phi_u))) ** 0.5)
        print(f"  ||r_S|| at the {label}: E " + ", ".join(f"{v:.2f}" for v in under_E)
              + "   T " + ", ".join(f"{v:.2f}" for v in under_T) + "   (no, some, all)")
    print()

    print("  Sec. 3: FIELD NORMS UNDER THE TWO CONVENTIONS")
    everything = net.lexical_strength * np.ones_like(net.zeta)
    print(f"    tautology      E {0.0:.4f}   T {float(net.squared_norm(everything)) ** 0.5:.4f}")
    print(f"    contradiction  E {float(net.squared_norm(everything)) ** 0.5:.4f}   T {0.0:.4f}")
    for y in UTTERANCES:
        print(f"    {y:<14} E {float(net.squared_norm(net.lexical_field(y))) ** 0.5:.4f}   "
              f"T {float(truth.squared_norm(truth.lexical_field(y))) ** 0.5:.4f}")
    nothing = np.zeros_like(net.zeta)
    gap_E = float(np.abs(settle_by_newton(net, nothing, star)[0]
                   - settle_by_newton(net, nothing, star)[0]).max())
    gap_T = float(np.abs(settle_by_newton(truth, everything, star)[0]
                   - settle_by_newton(truth, nothing, star)[0]).max())
    print(f"    Eq. (D4), max |phi_S*(tautology) - phi_S*(no lexical field)|: "
          f"E {gap_E:.4f} (the tautology's field is zero), T {gap_T:.4f}")
    print()


# --- Sec. 5: where ell_0 enters --------------------------------------------------------
#
# Eq. (9) puts ell_0 in g_L. It could have sat in g_S instead (decision A3), and that
# alternative is built below as a network of its own and solved from its own free energy,
# Eq. (13), so the comparisons are measured rather than asserted. It is a COUNTERFACTUAL
# MANIPULATION and not a control: no setting of this model produces it.


class UtilityPlacementNetwork(LexicalPredictiveCodingNetwork):
    """The alternative of Sec. 5: ell_0 carried by g_S rather than by g_L.

        g_L(phi_S) = -phi_S,        g_S(phi_u) = ell_0 + theta_u B phi_u

    Everything else is the model's: the same F, chain, B, mu_u, sigma, read-out and
    exclusion convention. Construct it with a numeric theta_u; the parent's closed forms
    and its learned theta_u* belong to Eq. (9)'s placement, and are not used here."""

    def predict_lexical(self, phi_S):
        return -phi_S

    def predict_state(self, phi_u, theta_u=None):
        theta = self.theta_u if theta_u is None else float(theta_u)
        return self.base_log_prior + theta * (self.basis @ phi_u)


def utility_placement_coupling(net, utterance):
    """c_y under the alternative: -B^T W (ell_0 + phi_L), against B^T W (ell_0 - phi_L)."""
    return -net.project(net.base_log_prior + net.lexical_field(utterance))


def utility_placement_fixed_point(net, utterance, theta_u):
    """The stationary point of Eq. (13) under the alternative placement.

    dF/dphi_S = 0 gives phi_S* = [sigma_L (ell_0 + theta B phi_u) - sigma_S phi_L] / S and
    dF/dphi_u = 0 gives (I + sigma_u theta^2 G / S) phi_u* = mu_u + sigma_u theta c / S:
    the forms of Eqs. (15)-(16) with c as above, and with ell_0 weighted by sigma_L where
    Eq. (15) weights it by sigma_S. Checked against Newton on Eq. (13) below."""
    phi_L = net.lexical_field(utterance)
    total_sigma = net.sigma_lexical + net.sigma_state
    gram = net.basis.T @ (net.weights[:, None] * net.basis)
    matrix = (np.eye(net.num_basis, dtype=net.dtype)
              + net.sigma_utility * theta_u ** 2 * gram / total_sigma)
    coupling = utility_placement_coupling(net, utterance)
    rhs = net.mu_u + net.sigma_utility * theta_u * coupling / total_sigma
    phi_u = np.linalg.solve(matrix, rhs)
    phi_S = (net.sigma_lexical * (net.base_log_prior + theta_u * (net.basis @ phi_u))
             - net.sigma_state * phi_L) / total_sigma
    return phi_S, phi_u


def theta_star_over_couplings(net, couplings):
    """Eq. (B2)'s maximizer with c_y supplied rather than computed.

    `theta_u_stationary_points` builds c_y = B^T W (ell_0 - phi_L) inline, so the
    alternative placement's c_y cannot be put through it. This form takes the couplings
    as an argument; fed the model's own it must return learned_theta_u() exactly, and the
    report below prints that check before using it on the alternative."""
    total_sigma = net.sigma_lexical + net.sigma_state
    total = np.stack(couplings).sum(axis=0)
    a = net.sigma_utility * float(net.dot(net.mu_u, total))
    b = (len(couplings) * total_sigma * float(net.dot(net.mu_u, net.mu_u))
         - net.sigma_utility * sum(float(net.dot(c, c)) for c in couplings))
    c0 = -total_sigma * a / net.sigma_utility
    quotient = -0.5 * (b + math.copysign(math.sqrt(b * b - 4.0 * a * c0), b))
    roots = (quotient / a, c0 / quotient)
    return roots[0] if (roots[0] > 0) == (a > 0) else roots[1]


def ell0_placement_report(net):
    couplings = {y: net.project(net.base_log_prior - net.lexical_field(y)) for y in UTTERANCES}
    alternative = {y: utility_placement_coupling(net, y) for y in UTTERANCES}
    constant = np.ones_like(net.zeta)

    print("  Sec. 5: WHERE ell_0 ENTERS, Eq. (9)'s g_L AGAINST g_S")
    print("    A counterfactual manipulation, not a control: no setting of this model")
    print("    produces g_L(phi_S) = -phi_S with g_S(phi_u) = ell_0 + theta_u B phi_u.")

    # --- self-checks, before anything is read off the alternative ---
    placement = UtilityPlacementNetwork(theta_u=1.0)
    star_here = theta_star_over_couplings(net, [couplings[y] for y in UTTERANCES])
    star_there = theta_star_over_couplings(placement, [alternative[y] for y in UTTERANCES])
    newton_gap = 0.0
    for y in UTTERANCES:
        phi_S, phi_u = utility_placement_fixed_point(placement, y, 1.0)
        by_newton = settle_by_newton(placement, placement.lexical_field(y), 1.0)
        newton_gap = max(newton_gap, float(np.abs(phi_S - by_newton[0]).max()),
                         float(np.abs(phi_u - by_newton[1]).max()))
    by_bisection = learned_by_bisection(UtilityPlacementNetwork(theta_u=star_there))
    print(f"    checks: Eq. (B2) over given couplings returns {star_here:.5f} for the model "
          f"({net.learned_theta_u():.5f} from the parent);")
    print(f"            its closed form matches Newton on Eq. (13) to {newton_gap:.1e};")
    print(f"            its theta_u* is {star_there:.5f} in closed form and {by_bisection:.5f} "
          f"by bisection on Eq. (20)")
    print()

    # --- 1. the coupling ---
    print("    (1) THE COUPLING, THE ONE QUANTITY THE PLACEMENT CHANGES (Eq. 16)")
    print(f"        {'utterance':<12}{'c_y under g_L':>26}{'c_y under g_S':>26}")
    for y in UTTERANCES:
        show = lambda c: "[" + ", ".join(f"{float(v):+9.4f}" for v in c) + "]"
        print(f"        {y:<12}{show(couplings[y]):>26}{show(alternative[y]):>26}")
    prior_part = 2.0 * net.project(net.base_log_prior)
    difference = max(float(np.abs(couplings[y] - alternative[y] - prior_part).max())
                     for y in UTTERANCES)
    summed = max(float(np.abs(couplings[y] + alternative[y]
                        + 2.0 * net.project(net.lexical_field(y))).max())
                 for y in UTTERANCES)
    print(f"        c(g_L) - c(g_S) = 2 B^T W ell_0 to {difference:.1e}, the same for every entry")
    print(f"        c(g_L) + c(g_S) = -2 B^T W phi_L to {summed:.1e}, so the entry enters both alike")
    tidy = [0.0 if abs(float(v)) < 5e-5 else float(v) for v in prior_part]
    print("        2 B^T W ell_0 = [" + ", ".join(f"{v:+.4f}" for v in tidy)
          + "]: the whole of the difference is the sign ell_0 carries")
    print()

    # --- 2. the coupling is a rank-2 projection ---
    offset = 3.7
    print("    (2) THE COUPLING IS A RANK-2 PROJECTION, AND IT DISCARDS THE CONSTANT")
    print(f"        B^T W 1 = [" + ", ".join(f"{float(v):+.1e}" for v in net.project(constant))
          + "], so c_y cannot see the constant component of the")
    print("        field it reads, and that component is not the same for every entry:")
    heading = f"c_y under ell_0 - phi_L + {offset} * 1"
    print(f"        {'utterance':<12}{'<1, ell_0 - phi_L>_W':>22}{heading:>36}")
    for y in UTTERANCES:
        field = net.base_log_prior - net.lexical_field(y)
        blind = float(np.abs(net.project(field + offset * constant) - couplings[y]).max())
        print(f"        {y:<12}{float(net.inner(constant, field)):>22.4f}"
              f"{f'unchanged to {blind:.1e}':>36}")
    print(f"        Eq. (15) carries that component into phi_S* with weight sigma_S / S = "
          f"{net.sigma_state / (net.sigma_lexical + net.sigma_state):.4f}; Eq. (16) drops it.")
    print("        The model is not blind to the constant (Sec. 9.1: no flat direction); the")
    print("        coupling is.")
    print()

    # --- 3. is the literal listener a fixed point ---
    print("    (3) IS THE LITERAL LISTENER ell_0 - phi_L A FIXED POINT OF THE NETWORK?")
    print("        max |phi_S* - (ell_0 - phi_L)|, at theta_u = 1, a control:")
    print(f"        {'sigma':<22}{'under g_L':>14}{'under g_S':>14}")
    for label, lexical, state in (("sigma_S = 1e6", 1.0, 1e6), ("sigma_L = 1e6", 1e6, 1.0)):
        limit = net.respawn(sigma_lexical=lexical, sigma_state=state)
        literal = limit.literal_fixed_point("some")
        here = float(np.abs(limit.closed_form_fixed_point("some", theta_u=1.0)[0] - literal).max())
        there = float(np.abs(utility_placement_fixed_point(limit, "some", 1.0)[0] - literal).max())
        print(f"        {label:<22}{here:>14.1e}{there:>14.1e}")
    print("        (Under g_S, sigma_S -> infinity leaves -phi_L and sigma_L -> infinity leaves")
    print("         ell_0 + theta_u B phi_u: the baseline of Text cell 4 Part C is reachable at")
    print("         no sigma at all.)")
    print()

    # --- 4. same phi_u, and sigma_L != sigma_S ---
    print("    (4) THE TWO AGREE GIVEN phi_u, AND PART COMPANY IN phi_u* ITSELF")
    for label, lexical in (("sigma_L = sigma_S = 1", 1.0), ("sigma_L = 2, sigma_S = 1", 2.0)):
        pair = net.respawn(sigma_lexical=lexical)
        total_sigma = pair.sigma_lexical + pair.sigma_state
        held = utility_gap = field_gap = 0.0
        for y in UTTERANCES:
            phi_S, phi_u = pair.closed_form_fixed_point(y, theta_u=1.0)
            same_phi_u = (pair.sigma_lexical * (pair.base_log_prior + (pair.basis @ phi_u))
                          - pair.sigma_state * pair.lexical_field(y)) / total_sigma
            other_S, other_u = utility_placement_fixed_point(pair, y, 1.0)
            held = max(held, float(np.abs(phi_S - same_phi_u).max()))
            utility_gap = max(utility_gap, float(np.abs(phi_u - other_u).max()))
            field_gap = max(field_gap, float(np.abs(phi_S - other_S).max()))
        predicted = float(np.abs((pair.sigma_lexical - pair.sigma_state)
                           * pair.base_log_prior / total_sigma).max())
        print(f"        {label:<24} at the same phi_u {held:.4g} (predicted "
              f"(sigma_L - sigma_S)|ell_0|/S {predicted:.4g});")
        print(f"        {'':<24} phi_u* differs by {utility_gap:.4f} and phi_S* by {field_gap:.4f}")
    print("        (at theta_u = 1, a control)")
    print()

    # --- 5. Part D's base world priors under both placements ---
    print(f"    (5) PART D'S PRIORS UNDER BOTH PLACEMENTS, AT LAMBDA = 8 AND {STRONG_LAMBDA:.0f}")
    print("        closed form at each configuration's own theta_u*; shift = q_H - q_lit for")
    print("        \"some\", both placements read against ell_0 - phi_L, which the g_S placement")
    print("        cannot itself produce (3)")
    rows = {**part_d_priors(), "delta-like": beta_world_prior(DELTA_ALL_ALPHA, 1.0)}
    for strength in (net.lexical_strength, STRONG_LAMBDA):
        print(f"        Lambda = {strength:.0f}")
        print(f"        {'p_0':<13}{'theta* g_L':>12}{'theta* g_S':>12}{'q_lit':>9}"
              f"{'q_H g_L':>9}{'q_H g_S':>9}{'shift g_L':>11}{'shift g_S':>11}"
              f"{'both g_L':>10}{'both g_S':>10}")
        for name, prior in rows.items():
            row = net.respawn(base_prior=prior, lexical_strength=strength)
            here = theta_star_over_couplings(
                row, [row.project(row.base_log_prior - row.lexical_field(y)) for y in UTTERANCES])
            there = theta_star_over_couplings(
                row, [utility_placement_coupling(row, y) for y in UTTERANCES])
            under_g_L = criterion_for_some(row, here)
            under_g_S = criterion_for_some(
                row, belief=row.read_out(utility_placement_fixed_point(row, "some", there)[0]))
            print(f"        {name:<13}{here:>12.2f}{there:>12.2f}"
                  f"{under_g_L['upper'] - under_g_L['shift']:>9.4f}"
                  f"{under_g_L['upper']:>9.4f}{under_g_S['upper']:>9.4f}"
                  f"{under_g_L['shift']:>+11.4f}{under_g_S['shift']:>+11.4f}"
                  f"{'met' if under_g_L['both'] else 'not met':>10}"
                  f"{'met' if under_g_S['both'] else 'not met':>10}")
    print()


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global evaluation_network
    evaluation_network = network
    appendix_d_report(evaluation_network)
    ell0_placement_report(evaluation_network)
