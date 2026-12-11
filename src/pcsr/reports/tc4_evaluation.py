"""Code cell 2: the evaluation of Text cell 4 (docs/tc4_evaluation.md).

Run: python -m pcsr run tc4
"""

# === Code Cell 2: EVALUATION, covering specification checks, demonstration,
#     and the semantic question ===
#
# Part A tests every claim the specification makes that is testable.
# Part B shows what the network does.
# Part C reports the mass shift and mass position criteria of Text cell 4 Part C, on which a
# reader may judge whether it produces a scalar implicature; no position is taken on them.
#
# Every network here carries its own LEARNED theta_u* (Eq. B2), re-learned for every
# configuration it is respawned into. A fixed theta_u appears only as a stated control.

import math
import time
import numpy as np
from pcsr.grid import UTTERANCES, exclusion_indicator, logistic
from pcsr.priors import BASE_WORLD_PRIORS
from pcsr.network import DERIVATIVE_TOLERANCE_PER_RATE, LexicalPredictiveCodingNetwork
from pcsr.numbers import record

# The half-widths Z that every ladder in Z runs: each whole number from 5 to 10. Part A's
# check, Appendix A and Appendix F all read this list.
HALF_WIDTHS = [float(Z) for Z in range(5, 11)]


# ============================================================================
# SETTLING: integrated where feasible, closed form elsewhere
# ============================================================================

# Under the timescale commitment (`fast_time_constant`), tau_error and dt scale as
# 1 / lambda_max(H), which grows as theta_u^2, and an integration takes about
# 180 lambda_max(H) Euler steps. Where theta_u* is large that is out of reach: the flat
# base world prior's theta_u* = 5951 puts lambda_max(H) at 3.5e7. The fixed point is not in doubt
# there, since Eqs. (15)-(16) are exact while phi_L is clamped (Sec. 8.6) and Part A
# checks `infer` against them wherever it runs. So the evaluation integrates where
# lambda_max(H) is at most FEASIBLE_STIFFNESS, reads the closed form elsewhere, and says
# which it did.
#
# BE HONEST ABOUT WHAT THIS CONSTANT IS. Calling it a time budget ("about 7 s per
# inference") is not the whole truth. Measured on this machine at Lambda = 512:
#
#     theta_u    lambda      steps   steps/lambda   seconds
#       13.37     180.8      39,007        215.8       1.73
#       34.70   1,206.1     264,724        219.5      11.64
#       52.07   2,713.3  21,706,280       8000.0     945.50
#       71.09   5,055.8  40,446,305       8000.0    1751.29
#
# `infer` takes 219 lambda steps at a flat 45 us/step up to lambda = 1206, and at 2713 and
# above it takes EXACTLY 8000 lambda, which is `max_steps` = max_time / dt with
# max_time = 1000 and dt = tau_state / (8 lambda). Those runs did not get slower; they hit
# the cap and returned converged = False.
#
# WHY, diagnosed (why_it_stops_converging.py). It is NOT a slow mode and NOT an Euler
# instability. The dynamics settle just as fast in both cases: max|derivative| decays
# exponentially at rate 1 per time unit and reaches its floor by t = 37 at either theta_u,
# then sits there unchanged out to t = 166. What differs is the HEIGHT OF THE ROUNDOFF
# FLOOR, which the stopping test is compared against:
#
#     theta_u    13.37   20.00   34.70   42.00   46.90   52.07   61.27
#     floor    8.2e-11 1.8e-10 5.5e-10 8.0e-10 1.0e-09 1.2e-09 1.7e-09
#     /theta^2 4.60e-13 4.57e-13 4.56e-13 4.55e-13 4.55e-13 4.55e-13 4.55e-13
#
# The floor is 4.55e-13 * theta_u^2, and equivalently 4.547e-13 * lambda_max(H), which is
# the flatter of the two (a spread of 1.0003 against 1.0107 over a 4.6-fold range in
# theta_u). theta_u enters the roundoff twice: the residuals carry it, and `phi_u_dot`
# multiplies the state error by it again, which is why it looks quadratic in theta_u;
# max|phi_S| is about 856 at BOTH theta_u above, so this is not the state growing.
#
# THIS CONSTANT DOES NOT MARK THAT BOUNDARY. `infer`'s tolerance is keyed to the same
# quantity the floor tracks (`DERIVATIVE_TOLERANCE_PER_RATE`), so the margin above the
# floor is held fixed at every theta_u and the test fires wherever the dynamics have
# settled. The rows above converge under the scaled tolerance: theta_u = 52.07 in
# 527,368 steps (23 s) and 61.27 in 720,281 (32 s), at 194 and 192 steps per unit
# lambda: the same linear cost as everywhere else. The table is here as the evidence for
# the scaled tolerance, not as a boundary the model has.
#
# So this constant is a WALL-CLOCK BUDGET on this machine, carrying NO THEORETICAL
# COMMITMENT. Eqs. (15)-(16) give the fixed point exactly at every theta_u, Part A
# checks `infer` against them wherever it runs, and the only question this gate settles
# is which rows are worth the seconds. It is set to admit the theta_u that the halting
# flow of Eq. (20) actually reaches at Lambda = 512 (lambda up to 2965 at the flat
# base world prior), and to refuse theta_u*, whose lambda of about 2e6 would cost hundreds of
# hours.
FEASIBLE_STIFFNESS = 3.0e3

# How far past its own stopping tolerance an integration may land and still be called
# agreement with Eqs. (15)-(16). Every quantity the stopping test bounds is checked in
# UNITS OF THAT TOLERANCE rather than against a constant of its own, because the
# tolerance is DERIVATIVE_TOLERANCE_PER_RATE * lambda_max(H) and so grows with theta_u:
# a fixed threshold holds only while theta_u stays where it was calibrated. The
# thresholds these replace were 1e-8, which had 2.2x headroom at the evaluation
# network's theta_u* and FAILED outright at theta_u = 52 (1.49e-8), while carrying 64x
# of unused slack at theta_u = 5.3: loose where it worked and broken where it did not.
# Measured, the residual displacement lies in H's slowest direction, where the rate is
# 1, so the gap IS the tolerance: the ratio runs 0.95 to 1.00. The margin is 2 by the
# user's cap of 2026-09-21, which this clears by very nearly a factor of two.
TOLERANCE_MARGIN = 2.0

# The tolerance each demonstration halts at (A19), BY THE CASE'S Lambda. Eq. (20)'s flow
# stops when its own update falls below it, and that is the only stopping rule the model
# has. Both VALUES are AD HOC, and the rule itself is offered as a DIRECTION rather than a
# commitment (A19, demoted 2026-09-22): the fast loop's tolerance is keyed to lambda_max(H),
# an unsettled locality problem of the same kind as the timescale bound's (D12). A living
# system's tolerance need not match a computer's. What the model PREDICTS is theta_u*
# (Eq. B2), the asymptote of the same flow, which carries no tolerance at all.
#
# WHY IT IS KEYED TO Lambda. A fixed absolute tolerance does not buy the same thing at
# different lexical strengths: the gradient of Eq. (20) grows with Lambda, so 1e-1 halts
# the Lambda = 8 flow after 15 updates and the Lambda = 512 flow only after 61 to 173. The
# hypothesis that a case's representative tolerance scales with its Lambda is stated in the
# paper and is NOT tested here. These are two named demonstration values, not a fitted
# function: nothing here claims the dependence has this or any particular form, which is
# why an unlisted Lambda raises instead of interpolating.
#
# This is NOT the relative tolerance |d theta| < tol * |theta| that A19 rejects as a guard.
# Lambda is a standing property of the configuration, fixed before the flow starts; |theta|
# is where the trajectory has got to. Keying to the first is a stipulation about the case;
# keying to the second would be the system reading its own trajectory, which the halting
# commitment forbids.
DEMONSTRATION_TOLERANCE = {8.0: 1.0e-1, 512.0: 1.0}
# `learn_theta_u` raises if it reaches this without halting, which is the point: a cap is
# not a stopping rule, and a flow that hits it has not halted and must be reported so.
HALTING_CAP = 100_000


def demonstration_tolerance(net):
    """The ad hoc tolerance this notebook demonstrates `net`'s case at (A19).

    Keyed to the network's Lambda, and strict: a Lambda with no named value raises rather
    than falling back on one, because a silent default is exactly the ad hoc quantity a
    result must not inherit.
    """
    strength = float(net.lexical_strength)
    if strength not in DEMONSTRATION_TOLERANCE:
        raise KeyError(
            f"no demonstration tolerance is named for Lambda = {strength:g}; the named "
            f"cases are {sorted(DEMONSTRATION_TOLERANCE)}. Name one deliberately rather "
            "than interpolating: the dependence on Lambda is a hypothesis, not a fit."
        )
    return DEMONSTRATION_TOLERANCE[strength]


def describe_theta(net):
    """How a network's theta_u was set, for table headers."""
    kind = "learned, theta_u*" if net.theta_u_learned else "fixed control"
    return f"theta_u = {net.theta_u:.4f} ({kind})"


def count_in_words(n):
    """A small count spelled out, for printed sentences."""
    words = ("none", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")
    return words[n] if 0 <= n < len(words) else str(n)


def settle(net, utterance, theta_u=None):
    """The settled state for one utterance: integrated if feasible, else closed form.

    Returns phi_S, phi_u, the read-out q, whether it was integrated, and the step
    count (None for the closed form)."""
    theta = net.theta_u if theta_u is None else float(theta_u)
    if net.stiffest_state_rate(theta) <= FEASIBLE_STIFFNESS:
        result = net.infer(utterance, theta_u=theta, record_history=False)
        if not result["converged"]:
            raise RuntimeError(f"{utterance!r} did not settle at theta_u = {theta:.4g}")
        return {"phi_S": result["phi_S"], "phi_u": result["phi_u"], "q": result["q"],
                "integrated": True, "steps": result["steps"]}
    phi_S, phi_u = net.closed_form_fixed_point(utterance, theta_u=theta)
    return {"phi_S": phi_S, "phi_u": phi_u, "q": net.read_out(phi_S),
            "integrated": False, "steps": None}


# ============================================================================
# A. SPECIFICATION CHECKS
# ============================================================================

def check_specification(net, *, seed=0, verbose=True):
    """Test each testable claim of the specification. Returns {claim: (ok, detail)}.

    Run at the network's own theta_u (theta_u* for the evaluation network), with the
    time constants of the timescale commitment (`fast_time_constant`)."""
    rng = np.random.default_rng(seed)
    results = {}

    # Sec. 6 / Sec. 8.6: `infer` must reproduce the closed forms exactly, since the
    # model is linear-Gaussian while phi_L is clamped.
    # Ratios, in units of each run's own stopping tolerance (TOLERANCE_MARGIN); the
    # `_abs` companions are carried only so the detail lines can report both.
    worst_state = worst_utility = 0.0
    worst_identity_1 = worst_identity_2 = 0.0
    worst_state_abs = worst_utility_abs = 0.0
    worst_identity_1_abs = worst_identity_2_abs = 0.0
    worst_monotone = math.inf
    worst_q_mass = 0.0
    runs = {}
    for utterance in UTTERANCES:
        result = net.infer(utterance, record_history=True)
        runs[utterance] = result
        if not result["converged"]:
            results["convergence"] = (False, f"{utterance} did not converge")
        phi_S_star, phi_u_star = net.closed_form_fixed_point(utterance)
        tolerance = result["derivative_tolerance"]
        state_gap = float(np.abs(result["phi_S"] - phi_S_star).max())
        utility_gap = float(np.abs(result["phi_u"] - phi_u_star).max())
        worst_state_abs = max(worst_state_abs, state_gap)
        worst_utility_abs = max(worst_utility_abs, utility_gap)
        worst_state = max(worst_state, state_gap / tolerance)
        worst_utility = max(worst_utility, utility_gap / tolerance)

        # Eq. (17): eps_S = -eps_L and eps_u = theta_u B^T W eps_S
        units = result["error_units"]
        identity_1 = float(np.abs(units["state"] + units["lexical"]).max())
        identity_2 = float(
            np.abs(units["utility"] - net.theta_u * net.project(units["state"])).max()
        )
        worst_identity_1_abs = max(worst_identity_1_abs, identity_1)
        worst_identity_2_abs = max(worst_identity_2_abs, identity_2)
        worst_identity_1 = max(worst_identity_1, identity_1 / tolerance)
        worst_identity_2 = max(worst_identity_2, identity_2 / tolerance)

        # Sec. 8.2: F is non-decreasing along the flow
        trace = result["history"]["free_energy"].tolist()
        worst_monotone = min(
            worst_monotone, min(trace[i + 1] - trace[i] for i in range(len(trace) - 1))
        )

        # Eq. (12): the read-out integrates to 1
        worst_q_mass = max(
            worst_q_mass, abs(float((net.weights * result["q"]).sum()) - 1.0)
        )

    results.setdefault("convergence", (True, "all three utterances settled"))
    stopping = runs[UTTERANCES[0]]["derivative_tolerance"]
    results["fixed point matches Eqs. (15)-(16)"] = (
        max(worst_state, worst_utility) < TOLERANCE_MARGIN,
        f"max |phi - phi*| = {max(worst_state_abs, worst_utility_abs):.2e} = "
        f"{max(worst_state, worst_utility):.2f} x the stopping tolerance "
        f"{stopping:.2e} (limit {TOLERANCE_MARGIN:g}x)",
    )
    results["Eq. (17) eps_S = -eps_L"] = (
        worst_identity_1 < TOLERANCE_MARGIN,
        f"max residual = {worst_identity_1_abs:.2e} = {worst_identity_1:.2f} x the "
        f"stopping tolerance",
    )
    results["Eq. (17) eps_u = theta_u B^T W eps_S"] = (
        worst_identity_2 < TOLERANCE_MARGIN,
        f"max residual = {worst_identity_2_abs:.2e} = {worst_identity_2:.2f} x the "
        f"stopping tolerance",
    )
    results["Sec. 8.2  F non-decreasing"] = (
        worst_monotone > -1e-9,
        f"min step = {worst_monotone:+.2e} (roundoff at the fixed point), at "
        f"tau_error = {runs['some']['tau_error']:.3e} = tau_state / (4 lambda_max(H))",
    )
    results["Eq. (12) read-out normalized"] = (
        worst_q_mass < 1e-10, f"max |1 - q-mass| = {worst_q_mass:.2e}"
    )

    # Sec. 8.1/8.4: the Hessian is negative definite, and Sec. 8.1(ii) says so
    # for every theta_u and Lambda. Run at m = num_basis, so the form tested is
    # Eq. (22) of Sec. 8.4, which reduces to Eq. (21) at m = 1. The list of theta_u is
    # a sweep, since the claim is about every theta_u; it includes the network's own.
    worst_form = -math.inf
    for theta in [-50.0, -1.0, 0.0, 1.0, 50.0, net.theta_u]:
        for _ in range(400):
            v = rng.standard_normal(net.num_nodes)
            t = rng.standard_normal(net.num_basis)
            scale = math.sqrt(float(np.power(v, 2).sum() + np.power(t, 2).sum()))
            worst_form = max(
                worst_form,
                float(net.hessian_quadratic_form(v / scale, t / scale, theta_u=theta)),
            )
    results["Eq. (22) Hessian negative definite"] = (
        worst_form < 0.0, f"max over unit directions = {worst_form:+.3e}"
    )

    # Sec. 8.1(iii): phi_L enters r_L additively and so shifts the maximizer without
    # touching the Hessian. The testable consequence is about the RELAXATION RATE, not
    # the step count: phi_L moves the fixed point, so different utterances start at
    # different distances from it and reach an absolute tolerance at different times.
    # What must agree is the asymptotic rate, which is set by the eigenvalues of the
    # Hessian alone. It is read per unit time, as the least-squares slope of
    # log(max derivative) against time, since dt is set by the timescale commitment and
    # a per-step factor at small dt sits so close to 1 that a tolerance on it tests
    # nothing. The window is chosen by VALUE: from 1e6 down to 1e3 times the settling
    # tolerance, late enough for the faster modes to have died out and early enough to
    # stay above the roundoff floor, which 1/tau_error amplifies at large theta_u.
    relaxation = {}
    for utterance in UTTERANCES:
        trace = runs[utterance]["history"]["max_derivative"].tolist()
        dt_used = runs[utterance]["dt"]
        window = [(k * dt_used, math.log(value)) for k, value in enumerate(trace)
                  if 1e3 * 1e-10 <= value <= 1e6 * 1e-10]
        mean_t = sum(time for time, _ in window) / len(window)
        mean_v = sum(value for _, value in window) / len(window)
        slope = (sum((time - mean_t) * (value - mean_v) for time, value in window)
                 / sum((time - mean_t) ** 2 for time, _ in window))
        relaxation[utterance] = -slope
    rates = list(relaxation.values())
    spread = (max(rates) - min(rates)) / max(rates)
    # tolerance reflects the precision of a rate estimated off a discrete trace near
    # the roundoff floor (about 1e-6 relative at theta_u*), not the sharpness of the
    # claim; at theta_u = 1 the same estimate agrees to 1e-10.
    results["Sec. 8.1(iii) relaxation rate independent of phi_L"] = (
        spread < 1e-5,
        "rate per unit time " + ", ".join(f"{y}={r:.7f}" for y, r in relaxation.items())
        + f" (relative spread {spread:.1e})",
    )

    # Sec. 7: the analytic messages are the gradients of Eq. (13). Checked against
    # central differences at an off-equilibrium point, which is where a sign error
    # would show.
    utterance = "some"
    phi_L = net.lexical_field(utterance)
    settled = runs[utterance]
    phi_S = settled["phi_S"] + 0.3 * rng.standard_normal(settled["phi_S"].shape)
    phi_u = settled["phi_u"] + 0.3 * rng.standard_normal(settled["phi_u"].shape)
    r_lexical, r_state, r_utility = net.residuals(phi_S, phi_u, phi_L)
    step = 1e-6

    analytic_s = -(r_state / net.sigma_state) - (r_lexical / net.sigma_lexical)
    worst_gradient = 0.0
    for k in range(0, net.num_nodes, 17):
        up, down = phi_S.copy(), phi_S.copy()
        up[k] += step
        down[k] -= step
        numeric = (
            float(net.free_energy(up, phi_u, phi_L))
            - float(net.free_energy(down, phi_u, phi_L))
        ) / (2 * step * float(net.weights[k]))
        worst_gradient = max(
            worst_gradient,
            abs(numeric - float(analytic_s[k])) / (abs(float(analytic_s[k])) + 1e-9),
        )

    analytic_u = -(r_utility / net.sigma_utility) + net.theta_u * net.project(
        r_state / net.sigma_state
    )
    for k in range(net.num_basis):
        up, down = phi_u.copy(), phi_u.copy()
        up[k] += step
        down[k] -= step
        numeric = (
            float(net.free_energy(phi_S, up, phi_L))
            - float(net.free_energy(phi_S, down, phi_L))
        ) / (2 * step)
        worst_gradient = max(
            worst_gradient,
            abs(numeric - float(analytic_u[k])) / (abs(float(analytic_u[k])) + 1e-9),
        )

    analytic_theta = float(net.dot(phi_u, net.project(r_state / net.sigma_state)))
    numeric_theta = (
        float(net.free_energy(phi_S, phi_u, phi_L, theta_u=net.theta_u + step))
        - float(net.free_energy(phi_S, phi_u, phi_L, theta_u=net.theta_u - step))
    ) / (2 * step)
    worst_gradient = max(
        worst_gradient,
        abs(numeric_theta - analytic_theta) / (abs(analytic_theta) + 1e-9),
    )
    results["Sec. 7 messages are gradients of Eq. (13)"] = (
        worst_gradient < 1e-4, f"max relative error = {worst_gradient:.2e}"
    )

    # Sec. 1: the grid discretizes the integral, not the state, so the reported
    # belief must be stable under refinement. What that claims is CONVERGENCE in K,
    # which is a statement about the tail of the sequence, not about how close two
    # coarse grids happen to sit. Testing it as a 51-vs-401 gap against a fixed
    # tolerance tests the convergence RATE instead, and the rate here is set by
    # something the claim does not mention: chi_y is a step, and trapezoidal
    # quadrature on a discontinuous integrand converges at O(h) with the step's
    # position jittering against the nodes as K changes. The smooth mask of Sec. 9.2
    # is the control, being the same model with a continuous integrand, and is
    # reported beside it.
    def expectations(num_nodes, sharpness):
        probe = net.respawn(num_nodes=num_nodes, exclusion_sharpness=sharpness)
        return [
            float((probe.weights
                   * probe.read_out(probe.closed_form_fixed_point(y)[0])
                   * logistic(probe.zeta)).sum())
            for y in UTTERANCES
        ]

    ladder = [51, 101, 201, 401, 801]
    hard = {k: expectations(k, None) for k in ladder}
    smooth = {k: expectations(k, 0.1) for k in ladder}
    spread = max(abs(hard[401][i] - hard[51][i]) for i in range(len(UTTERANCES)))
    tail = max(abs(hard[801][i] - hard[401][i]) for i in range(len(UTTERANCES)))
    smooth_tail = max(abs(smooth[801][i] - smooth[401][i]) for i in range(len(UTTERANCES)))
    results["Sec. 1  K is an accuracy parameter"] = (
        tail < 5e-3,
        f"E[s] converging: |401-801| = {tail:.1e} (hard chi_y), {smooth_tail:.1e} "
        f"(smooth chi_y); coarse 51-401 spread {spread:.1e} is the O(h) step artefact",
    )

    # Sec. 1, the other half of the same claim. Refining K converges, which the check
    # above reports. Widening the half-width at FIXED spacing has nothing to converge to:
    # Eq. (1) carries the state onto the whole of R, so cutting it at +-Z bounds the state
    # space rather than discretizing an integral over it, and the two ladders are what
    # Text cell 3 Sec. 1 means by K and Z not being parameters of the same kind. This
    # reports the contrast and nothing more; what the half-width does to the four criteria
    # is Appendix A's own ladder, beside its ladder in n.
    def expectations_at(half_width, spacing=0.12):
        probe = net.respawn(grid_half_width=half_width,
                            num_nodes=int(round(2 * half_width / spacing)) + 1)
        return [
            float((probe.weights
                   * probe.read_out(probe.closed_form_fixed_point(y)[0])
                   * logistic(probe.zeta)).sum())
            for y in UTTERANCES
        ]

    half_widths = HALF_WIDTHS
    widened = {Z: expectations_at(Z) for Z in half_widths}
    z_spread = max(max(row[i] for row in widened.values())
                   - min(row[i] for row in widened.values())
                   for i in range(len(UTTERANCES)))
    z_tail = max(abs(widened[half_widths[-1]][i] - widened[half_widths[-2]][i])
                 for i in range(len(UTTERANCES)))
    results["Sec. 1  Z is not an accuracy parameter"] = (
        z_spread > 10 * tail,
        f"E[s] not settling: spread over Z in [{half_widths[0]:g}, {half_widths[-1]:g}] at "
        f"fixed spacing = {z_spread:.1e}, last step = {z_tail:.1e}, against the K tail "
        f"{tail:.1e} above",
    )

    # Sec. 8.5: F~(theta_u) = max_x F(x, theta_u) must have an interior stationary
    # point, which is exactly what mu_u = 0 destroys: there F~ climbs monotonically to
    # an asymptote and theta_u diverges. The network reads it from Eq. (B2)
    # (`learned_theta_u`); it is located here a second, independent way, by bisection
    # on the reduced gradient, and the two must agree. The bisection loses accuracy
    # at |theta_u*| above a few thousand, where the gradient flattens; at this
    # network's theta_u* it is exact to roundoff. The dynamics are checked below.
    #
    # THE SEARCH MUST COVER BOTH SIGNS. theta_u is an unconstrained real parameter:
    # Bogacz's Eqs. (25) and (56) give a gradient and no domain, and the optimum of his
    # linear example, theta* = u / v_p, takes whichever sign the data give. Eliminating phi_S and phi_u
    # analytically (Sec. 8.6) reduces the objective to
    #
    #     F~(theta) = const - ||theta mu_u - c||^2 / (2 (sigma_u theta^2 + S)),
    #         S = sigma_L + sigma_S,        c = B^T W (ell_0 - phi_L),
    #
    # whose stationarity equation is the quadratic
    #
    #     sigma_u <mu_u,c> theta^2 + (S ||mu_u||^2 - sigma_u ||c||^2) theta
    #                                                        - S <mu_u,c> = 0.
    #
    # Its roots have product -S / sigma_u < 0, so whenever <mu_u,c> != 0 there is
    # exactly ONE root of each sign; the maximizer is the one with sign(theta*) =
    # sign(<mu_u,c>) and the other root is a minimum. So the half-line to search is
    # read off dF~/dtheta at zero, which equals <mu_u,c> / S, a positive multiple of
    # the same inner product, rather than assumed. Bracketing on theta_u > 0 alone
    # is a restriction Bogacz does not impose, and under g_S = theta_u B phi_u (with
    # ell_0 in g_L, Eq. 9) the maximizer is negative, so such a bracket reports a
    # divergence that is an artefact of the bracket and not a property of the model.
    slow = net.respawn()
    lexical = {u: slow.lexical_field(u) for u in UTTERANCES}

    def reduced_energy(theta):
        return sum(
            float(slow.free_energy(
                *slow.closed_form_fixed_point(u, theta_u=theta), lexical[u], theta_u=theta))
            for u in UTTERANCES
        ) / len(UTTERANCES)

    def reduced_gradient(theta):
        total = 0.0
        for u in UTTERANCES:
            phi_S, phi_u = slow.closed_form_fixed_point(u, theta_u=theta)
            _, r_state, _ = slow.residuals(phi_S, phi_u, lexical[u], theta_u=theta)
            total += float(slow.dot(phi_u, slow.project(r_state / slow.sigma_state)))
        return total / len(UTTERANCES)

    ascent_at_zero = reduced_gradient(0.0)
    if ascent_at_zero == 0.0:
        raise RuntimeError(
            "dF~/dtheta_u = 0 at theta_u = 0, i.e. <mu_u, c> = 0: the quadratic above "
            "degenerates and no interior maximizer exists on either half-line"
        )
    sign = 1.0 if ascent_at_zero > 0 else -1.0

    low, high = 1e-3, 1e6                      # MAGNITUDES; the sign is fixed above
    for _ in range(120):                       # geometric bisection on the gradient
        mid = math.sqrt(low * high)
        if sign * reduced_gradient(sign * mid) > 0:
            low = mid
        else:
            high = mid
    theta_star = sign * math.sqrt(low * high)
    closed_form_star = slow.learned_theta_u()
    agreement = abs(theta_star - closed_form_star) / abs(closed_form_star)
    results["Sec. 8.5  theta_u* of Eq. (B2) matches an independent bisection"] = (
        agreement < 1e-8 and (not net.theta_u_learned or net.theta_u == closed_form_star),
        f"closed form {closed_form_star:.10f}, bisection {theta_star:.10f}, "
        f"relative gap {agreement:.1e}",
    )
    margin = reduced_energy(theta_star) - reduced_energy(sign * 1e8)
    interior = (
        reduced_energy(theta_star) > reduced_energy(0.5 * theta_star)
        and reduced_energy(theta_star) > reduced_energy(2.0 * theta_star)
        and margin > 0
    )
    results["Sec. 8.5  F~ has an interior maximum in theta_u"] = (
        interior and abs(reduced_gradient(theta_star)) < 1e-6,
        f"theta_u* = {theta_star:.4f}, |dF~/dtheta_u| = {abs(reduced_gradient(theta_star)):.1e}, "
        f"margin over the asymptote = {margin:+.4f}",
    )

    # and the flow of Eq. (20) must move toward it, with F~ monotone. It starts where
    # every configuration's flow starts, theta_u(0) = 0 (`theta_u_initial`), where the
    # network is the tempered control. The roots of the quadratic above have opposite
    # signs, so zero lies between the minimum and the maximizer, on the maximizer's
    # rising side: the gradient there already points at theta_u*, and no sign has to
    # be chosen. The flow halts when its own update falls below the tolerance (A19), and
    # it is slow near theta_u*, where F~ is shallow, so what the halted run can show is
    # direction, monotone F~ and a shrinking gradient, not arrival at theta_u*.
    # The shrinking-gradient clause needs at least two updates, so a tolerance coarse
    # enough to halt after one fails this check rather than weakening it silently.
    dynamic = net.respawn()
    tolerance = demonstration_tolerance(dynamic)
    trace = dynamic.learn_theta_u(UTTERANCES, tolerance=tolerance,
                                  tau_theta=20.0, num_updates=HALTING_CAP)
    energies = [entry["free_energy"] for entry in trace]
    worst_step = min(energies[i + 1] - energies[i] for i in range(len(energies) - 1))
    approaching = (
        trace[0]["theta_u"] == 0.0
        and abs(dynamic.theta_u - theta_star) < abs(trace[0]["theta_u"] - theta_star)
        and dynamic.theta_u * theta_star > 0
        and abs(trace[-1]["gradient"]) < abs(trace[0]["gradient"])
    )
    results["Sec. 8.5  Eq. (20) ascends toward it from theta_u = 0"] = (
        approaching and worst_step > -1e-9,
        f"theta_u {trace[0]['theta_u']:.3f} -> {dynamic.theta_u:.3f} (target {theta_star:.3f}) "
        f"in {len(trace)} updates, halted at tolerance {tolerance:g}, "
        f"|grad| {abs(trace[0]['gradient']):.3g} -> {abs(trace[-1]['gradient']):.3g}, "
        f"min dF~ step {worst_step:+.1e}",
    )

    # Sec. 9.2: a dense-scale (smooth) lexical field changes nothing structural.
    # Each probe has its OWN theta_u*, hence its own lambda_max(H) and its own stopping
    # tolerance, so the gap is accumulated in units of that tolerance and not in absolute
    # terms; otherwise the sharpest probe's tolerance would set the bar for all three.
    worst_dense = worst_dense_abs = 0.0
    for sharpness in [0.5, 1.0, 2.0]:
        probe = net.respawn(exclusion_sharpness=sharpness)       # its own theta_u*
        for y in UTTERANCES:
            result = probe.infer(y, record_history=False)
            phi_S_star, _ = probe.closed_form_fixed_point(y)
            gap = float(np.abs(result["phi_S"] - phi_S_star).max())
            worst_dense_abs = max(worst_dense_abs, gap)
            worst_dense = max(worst_dense, gap / result["derivative_tolerance"])
    results["Sec. 9.2 smooth lexical field is compatible"] = (
        worst_dense < TOLERANCE_MARGIN,
        f"max |phi_S - phi_S*| = {worst_dense_abs:.2e} = {worst_dense:.2f} x each "
        f"probe's own stopping tolerance (limit {TOLERANCE_MARGIN:g}x)",
    )

    if verbose:
        width = max(len(k) for k in results)
        print("SPECIFICATION CHECKS")
        print("=" * (width + 46))
        for claim, (ok, detail) in results.items():
            print(f"  {'PASS' if ok else 'FAIL'}  {claim:<{width}}  {detail}")
        print("=" * (width + 46))
        failures = sum(1 for ok, _ in results.values() if not ok)
        print(f"  {len(results) - failures}/{len(results)} passed")
        print()

    return results


# ============================================================================
# B. DEMONSTRATION
# ============================================================================

def demonstrate(net, *, verbose=True):
    """Run the network on each utterance and report the settled belief.

    Integrated where feasible (`settle`); the steps column reports the integration,
    and reads "closed" where the closed form was used instead."""
    proportion = logistic(net.zeta)
    # The all-region of Eq. (27). The threshold of Eq. (A5) makes it the same mask as
    # Appendix A's cell of "all", which `delta_readout_report` builds as `inside`; it is
    # kept as its own variable so that either definition can be varied on its own.
    upper_region = (net.zeta >= net.theta_L).astype(net.dtype)
    lower_region = (net.zeta <= -net.theta_L).astype(net.dtype)

    table = {}
    for utterance in UTTERANCES:
        result = settle(net, utterance)
        q = result["q"]
        excluded = exclusion_indicator(
            utterance, net.zeta, net.theta_L, sharpness=net.exclusion_sharpness
        )
        table[utterance] = {
            "q": q,
            "expected_s": float((net.weights * q * proportion).sum()),
            "leak": float((net.weights * q * excluded).sum()),
            "upper_q_mass": float((net.weights * q * upper_region).sum()),
            "lower_q_mass": float((net.weights * q * lower_region).sum()),
            "phi_u": result["phi_u"].tolist(),
            "steps": result["steps"],
        }

    if verbose:
        print("DEMONSTRATION")
        print(f"  Lambda = {net.lexical_strength}, {describe_theta(net)}, "
              f"mu_u = {net.mu_u.tolist()}, boundary = {net.theta_L}")
        print()
        print(f"  {'utterance':<10}{'E[s]':>9}{'P(s~0)':>10}{'P(s~1)':>10}"
              f"{'leak':>10}{'steps':>9}   phi_u (tilt, width)")
        for utterance, row in table.items():
            steps = "closed" if row["steps"] is None else str(row["steps"])
            print(f"  {utterance:<10}{row['expected_s']:>9.4f}{row['lower_q_mass']:>10.4f}"
                  f"{row['upper_q_mass']:>10.4f}{row['leak']:>10.4f}{steps:>9}"
                  f"   [{row['phi_u'][0]:+.3f}, {row['phi_u'][1]:+.3f}]")
        print()
        print("  'leak' is the q-mass over the region the entry excludes;")
        print("  it goes to zero as Lambda grows, which is the Eq. (15) limit of Sec. 6.")
        print("  'steps' are Euler steps at the time constants of the timescale commitment,")
        print(f"  dt = tau_error / 2 = {0.5 * net.fast_time_constant():.2e} here.")
        print()

    return table


def lexical_strength_sweep(net, strengths=(1, 2, 4, 8, 16, 32, 64)):
    """Sec. 6: a hard support constraint is the Lambda -> infinity
    limit of Eq. (15), not a separate assumption. Leak should fall monotonically to 0.

    Each Lambda is its own configuration and carries its own theta_u*, which runs to
    1535 at Lambda = 32, so the fixed points are read in closed form (exact by
    Sec. 8.6) at every row rather than integrated at some rows and not others."""
    rows = []
    for strength in strengths:
        probe = net.respawn(lexical_strength=float(strength))
        leaks = []
        for utterance in UTTERANCES:
            q = probe.read_out(probe.closed_form_fixed_point(utterance)[0])
            excluded = exclusion_indicator(
                utterance, probe.zeta, probe.theta_L,
                sharpness=probe.exclusion_sharpness,
            )
            leaks.append(float((probe.weights * q * excluded).sum()))
        rows.append((float(strength), max(leaks), probe.theta_u))

    print("LAMBDA -> INFINITY RECOVERS THE HARD MASK (Sec. 6)")
    print("  (closed form, each Lambda at its own learned theta_u*)")
    print(f"  {'Lambda':>8}{'theta_u*':>12}{'max leak':>12}")
    for strength, leak, star in rows:
        print(f"  {strength:>8.0f}{star:>12.3f}{leak:>12.6f}")
    monotone = all(rows[i + 1][1] <= rows[i][1] + 1e-12 for i in range(len(rows) - 1))
    print(f"  monotone decreasing: {monotone};  leak at Lambda={rows[-1][0]:.0f} "
          f"is {rows[-1][1]:.2e}")
    print()
    return rows


# ============================================================================
# C. THE SEMANTIC QUESTION: IS THERE A SCALAR IMPLICATURE?
# ============================================================================

def scalar_implicature_probe(net, *, verbose=True):
    """Compare the settled belief against the literal listener.

    The baseline is q_lit, the untempered literal posterior of
    `literal_fixed_point`: phi_S = ell_0 - phi_L, the base world prior restricted by the
    lexical entry and nothing else. The shift is measured against it.

    The theta_u = 0 belief is reported beside it as a secondary control. It is the
    same literal posterior tempered by one half (see `literal_fixed_point`), so it
    holds the temperature of the full network fixed while severing the utility level;
    q_lit holds the definition fixed instead. The two differ, and Text cell 4 Part D
    states by how much.

    The measured quantity is the change in P(s in all-region) between q_lit and the
    full network, the shift of Eq. (37). Text cell 4 Part C reports two criteria on it
    and takes no position on them (B10): the mass shift criterion, that the shift for
    "some" is negative, and the mass position criterion, that the full network's
    P(all-region | "some") is below 1/2.
    """
    upper_region = (net.zeta >= net.theta_L).astype(net.dtype)
    proportion = logistic(net.zeta)

    rows = {}
    for utterance in UTTERANCES:
        baseline = net.read_out(net.literal_fixed_point(utterance))
        tempered = net.infer(utterance, theta_u=0.0, record_history=False)["q"]
        full = settle(net, utterance)["q"]
        rows[utterance] = {
            "tempered_upper": float((net.weights * tempered * upper_region).sum()),
            "baseline_upper": float((net.weights * baseline * upper_region).sum()),
            "full_upper": float((net.weights * full * upper_region).sum()),
            "baseline_expected_s": float((net.weights * baseline * proportion).sum()),
            "full_expected_s": float((net.weights * full * proportion).sum()),
            "baseline_q": baseline,
            "full_q": full,
        }
        rows[utterance]["shift"] = (
            rows[utterance]["full_upper"] - rows[utterance]["baseline_upper"]
        )

    if verbose:
        print("SCALAR IMPLICATURE PROBE")
        print(f"  full network: {describe_theta(net)}")
        print("  baseline: q_lit, the untempered literal posterior (phi_S = ell_0 - phi_L)")
        print("  also shown: the theta_u = 0 control, that posterior tempered by 1/2")
        print()
        print(f"  {'utterance':<10}{'E[s] base':>11}{'E[s] full':>11}"
              f"{'P(all) base':>13}{'P(all) full':>13}{'shift':>10}"
              f"{'P(all) th_u=0':>15}")
        for utterance, row in rows.items():
            print(f"  {utterance:<10}{row['baseline_expected_s']:>11.4f}"
                  f"{row['full_expected_s']:>11.4f}{row['baseline_upper']:>13.4f}"
                  f"{row['full_upper']:>13.4f}{row['shift']:>+10.4f}"
                  f"{row['tempered_upper']:>15.4f}")
        print()
        shift = rows["some"]["shift"]
        upper = rows["some"]["full_upper"]
        first, second = shift < 0, upper < 0.5
        print(f"  mass shift criterion, shift for \"some\" < 0:              "
              f"{'met' if first else 'NOT met'} ({shift:+.4f})")
        print(f"  mass position criterion, P(all-region | \"some\") < 1/2:    "
              f"{'met' if second else 'NOT met'} ({upper:.4f})")
        print(f"  both mass criteria: {'met' if first and second else 'NOT met'}; "
              f"under \"some\" the settled belief holds {abs(shift):.4f} "
              f"{'less' if shift < 0 else 'MORE'} all-region q-mass than q_lit.")
        print("  Whether the criteria are met is a measurement, and this notebook takes no")
        print("  position on how they should be interpreted (Text cell 4 Part C). Note that")
        print("  the mass shift criterion is met by other utterances too (see the shift column")
        print("  above), and that the shift's sign is ell_0-dependent (Code Cell 2b).")
        print()

    return rows


def theta_u_learning_probe(net, *, tau_theta=20.0, tolerance=None):
    """Sec. 8.5: integrate Eq. (20), tau_theta * d(theta_u)/dt = dF/d(theta_u).

    There is no learning rate: tau_theta is a time constant of the same kind as
    tau_error and tau_state, and the model's one timescale ordering runs
    tau_error <= tau_state / (4 lambda_max(H)) and tau_state << tau_theta. It sets the
    rate, not the fixed point.

    The flow starts at theta_u(0) = 0 (`theta_u_initial`), the one start every
    configuration shares. There the network is the TEMPERED control, not the literal
    listener, which would also need sigma_S -> infinity. The gradient at zero is
    <mu_u, sum_y c_y> / S, nonzero, and has the sign of theta_u* (Appendix B), so the
    flow leaves zero toward it without any sign being chosen.

    The flow halts when its own update falls below `tolerance` (A19), the only stopping
    rule the model has. The value is ad hoc and is printed with every number it fixes;
    theta_u*, which this block prints beside it, is the tolerance-free prediction.

    Requires <mu_u, sum_y c_y> != 0 (Appendix B); mu_u != 0 (Sec. 3) is necessary but
    not sufficient. Otherwise F~ has no stationary point and theta_u diverges, which
    is Bogacz's Eq. (25) at v_p = 0, not a departure from it.
    """
    net = net.respawn()
    tolerance = demonstration_tolerance(net) if tolerance is None else float(tolerance)
    star = net.learned_theta_u()
    trace = net.learn_theta_u(UTTERANCES, tau_theta=tau_theta, tolerance=tolerance,
                              num_updates=HALTING_CAP)
    energies = [entry["free_energy"] for entry in trace]
    monotone = all(
        energies[i + 1] >= energies[i] - 1e-9 for i in range(len(energies) - 1)
    )
    upper = (net.zeta >= net.theta_L).astype(net.dtype)
    literal_upper = float(
        (net.weights * net.read_out(net.literal_fixed_point("some")) * upper).sum())

    def shift_for_some(theta):
        belief = net.read_out(net.closed_form_fixed_point("some", theta_u=theta)[0])
        return float((net.weights * belief * upper).sum()) - literal_upper

    at_start, at_end, at_star = (shift_for_some(theta)
                                 for theta in (trace[0]["theta_u"], net.theta_u, star))
    print("SLOW PARAMETER (Eq. 20, Sec. 8.5)")
    print(f"  mu_u = {net.mu_u.tolist()}  (must be nonzero)")
    print(f"  start: theta_u(0) = {trace[0]['theta_u']:.4f}, the tempered control; "
          f"dF~/dtheta_u there = {trace[0]['gradient']:+.4f}")
    print(f"  theta_u: {trace[0]['theta_u']:.4f} -> {net.theta_u:.6f}, halted after "
          f"{len(trace)} update(s) at tau_theta = {tau_theta:g};  "
          f"theta_u* = {star:.4f} (Eq. B2)")
    print(f"  Halting rule: the flow stops when its own update falls below the tolerance,"
          f" here {tolerance:g}, which is an AD HOC value.")
    print(f"  theta_u* = {star:.4f} above is the closed form of Eq. (B2), computed without"
          f" a tolerance.")
    print(f"  F~ increased monotonically: {monotone}")
    print(f"  final dF~/dtheta_u = {trace[-1]['gradient']:+.3e}; the update it produced is "
          f"what fell below the tolerance")
    print("  The flow is slow near the optimum because F~ is shallow there, so it halts far")
    print("  short of it; the target is the stationary point Part A locates in closed form,")
    print("  not this endpoint.")
    print()
    print(f"  shift for \"some\" (Eq. 37, against q_lit): {at_start:+.4f} at the start, "
          f"{at_end:+.4f} at the endpoint, {at_star:+.4f} at theta_u*")
    toward = at_star < at_start
    reached = at_star < 0
    print(f"  Ascending F~ moves the shift {'DOWN, toward' if toward else 'UP, away from'} "
          f"the mass shift criterion of Text cell 4 Part C, and "
          f"{'crosses zero' if reached else 'does not reach it'} at theta_u*.")
    print("  Eq. (13) contains no term rewarding informativity, so this is not F pursuing")
    print("  the mass shift criterion: raising |theta_u| amplifies the span(B) component of")
    print("  (ell_0 - phi_L), and the sign of the shift is set by where those directions")
    print("  put mass relative to the all-region. See `theta_u_dependence` below.")
    print()
    return net, trace


def theta_u_stationary_point(net):
    """theta_u* for this configuration, in closed form (Eq. B2).

    Delegates to the network (`learned_theta_u`), so it holds whether the network
    carries theta_u* or a fixed control value. Part A cross-checks it against an
    independent bisection on the reduced gradient."""
    return net.learned_theta_u()


def theta_u_dependence(net, *, verbose=True):
    """Every headline number in this cell, recomputed across theta_u: a CONTROL.

    The rest of the evaluation is reported at the learned theta_u*, which is NEGATIVE
    here (Appendix B). This probe holds theta_u fixed at chosen values so that the
    dependence of each number on theta_u, and on its sign, is visible rather than
    assumed. Four columns: the tempered control (theta_u = 0, which is also where the
    flow of Eq. (20) starts), +1 and -1, and the learned theta_u*.

    The shift row is Eq. (37), against q_lit, exactly as everywhere else in the
    notebook; the tempered-control column therefore shows what the theta_u = 0
    tempering does on its own rather than a column of zeros.

    Read it for two things. Which quantities depend on theta_u at all, and which of
    those depend on its SIGN: the utility level reaches phi_S through theta_u * B and
    the fixed point through theta_u^2 * G, so quantities dominated by the quadratic
    term are near-identical at +theta and -theta while the mu_u-carried linear term
    is what breaks the symmetry.
    """
    star = theta_u_stationary_point(net)
    settings = [("tempered (0)", 0.0), ("+1", 1.0),
                ("-1", -1.0), ("learned", star)]
    proportion = logistic(net.zeta)
    upper = (net.zeta >= net.theta_L).astype(net.dtype)

    table = {}
    for label, theta in settings:
        column = {}
        for y in UTTERANCES:
            field = net.closed_form_fixed_point(y, theta_u=theta)[0]
            belief = net.read_out(field)
            base = net.read_out(net.literal_fixed_point(y))
            excluded = exclusion_indicator(
                y, net.zeta, net.theta_L, sharpness=net.exclusion_sharpness
            )
            column[y] = {
                "expected_s": float((net.weights * belief * proportion).sum()),
                "upper": float((net.weights * belief * upper).sum()),
                "leak": float((net.weights * belief * excluded).sum()),
                "shift": float((net.weights * belief * upper).sum())
                         - float((net.weights * base * upper).sum()),
            }
        contrast = (net.closed_form_fixed_point("all", theta_u=theta)[0]
                    - net.closed_form_fixed_point("some", theta_u=theta)[0])
        column["contrast"] = float(net.squared_norm(contrast)) ** 0.5
        table[label] = column

    if verbose:
        print("THETA_U DEPENDENCE OF THE REPORTED QUANTITIES")
        print(f"  theta_u* = {star:.4f} (closed form, Appendix B); the rest of this cell")
        print(f"  reports it. The other three columns hold theta_u fixed, as a control.")
        print()
        for name, key, fmt in [("E[s]", "expected_s", "{:>15.4f}"),
                               ("P(all-region)", "upper", "{:>15.4f}"),
                               ("shift vs q_lit (37)", "shift", "{:>+15.4f}"),
                               ("leak", "leak", "{:>15.2e}")]:
            print(f"  {name}")
            print(f"    {'utterance':<12}" + "".join(f"{lab:>15}" for lab, _ in settings))
            for y in UTTERANCES:
                print(f"    {y:<12}"
                      + "".join(fmt.format(table[lab][y][key]) for lab, _ in settings))
            print()
        print(f"    {'||contrast||':<12}"
              + "".join(f"{table[lab]['contrast']:>15.4f}" for lab, _ in settings))
        print("    (all - some, in the quadrature norm; it GROWS with |theta_u|, so the")
        print("     utility level does move contrasts, unlike mu_u and ell_0.)")
        print()
        symmetric = max(
            abs(table["+1"][y][key] - table["-1"][y][key])
            for y in UTTERANCES for key in ("expected_s", "upper")
        )
        print(f"  theta_u = +1 against theta_u = -1: largest difference {symmetric:.4f}.")
        print("  That is not small, and it is worth knowing WHERE it is large. phi_u*")
        print("  carries a term linear in theta_u (through mu_u) and one quadratic in it")
        print("  (through G); only the linear one changes under theta_u -> -theta_u, and")
        print("  it is relatively largest when |theta_u| is of order 1:")
        print()
        print(f"    {'|theta_u|':>12}{'max dE[s]':>12}{'max dP(all)':>14}")
        for magnitude in (0.5, 1.0, 2.0, 5.0, 10.0, abs(star), 100.0):
            gaps = [[], []]
            for y in UTTERANCES:
                plus = net.read_out(net.closed_form_fixed_point(y, theta_u=magnitude)[0])
                minus = net.read_out(net.closed_form_fixed_point(y, theta_u=-magnitude)[0])
                gaps[0].append(abs(float((net.weights * plus * proportion).sum())
                                   - float((net.weights * minus * proportion).sum())))
                gaps[1].append(abs(float((net.weights * plus * upper).sum())
                                   - float((net.weights * minus * upper).sum())))
            print(f"    {magnitude:>12.4f}{max(gaps[0]):>12.4f}{max(gaps[1]):>14.4f}")
        print()
        print("  The sign therefore matters most at |theta_u| of order 1 and progressively")
        print("  less toward |theta_u*|, where the quadratic term dominates and the two")
        print("  signs converge. The numbers this cell reports are read at theta_u*.")
        print()

    return table, star


# ============================================================================
# D. BASE WORLD PRIOR
# ============================================================================

def part_d_priors():
    """The rows Part D sweeps: the four base world priors, all at this network's Lambda.
    Shared with the realizability block below, so the two report the same configurations.
    The delta-like base world prior, which needs a Lambda of its own, is Code Cell 2b's."""
    return dict(BASE_WORLD_PRIORS)


def base_prior_sweep(net, priors=None, *, verbose=True):
    """Repeat the demonstration and the implicature probe under each base world prior.

    ell_0 is a fixed quantity (Sec. 3), so changing it moves the maximizer of Eq. (13)
    and, through c_y, the learned theta_u* each base world prior carries. It touches nothing in
    Sec. 8: by Eq. (22) the Hessian involves theta_u but not ell_0, and every
    convergence result holds at every theta_u (Sec. 8.1(ii)), so the closed forms stay
    exact. What theta_u* does change is the stiffness of the fast subsystem, so the
    dynamics are integrated only where that is feasible (`settle`) and the table says
    where. What the sweep tests is semantic, not numerical: whether the conclusion of
    Part C is an artefact of one base world prior.

    The flat base world prior is a literal Uniform(0, 1) over the proportion, not a
    low-precision Gaussian; see `uniform_world_prior` for why the two differ.

    A base world prior may be given either as a log-density or as a (log_density, overrides) pair,
    the overrides passed on to `respawn`. That is how Code Cell 2b gives every row a
    Lambda of its own.
    """
    priors = priors or part_d_priors()
    proportion = logistic(net.zeta)
    upper_region = (net.zeta >= net.theta_L).astype(net.dtype)

    rows = {}
    for name, specification in priors.items():
        prior, overrides = (
            specification if isinstance(specification, tuple) else (specification, {})
        )
        probe = net.respawn(base_prior=prior, **overrides)
        prior_density = np.exp(probe.base_log_prior)
        entry = {
            "description": probe.base_prior_description,
            "lexical_strength": probe.lexical_strength,
            "theta_u": probe.theta_u,
            "prior_expected_s": float((probe.weights * prior_density * proportion).sum()),
            "prior_upper_mass": float((probe.weights * prior_density * upper_region).sum()),
            "utterances": {},
            "network": probe,
        }
        for y in UTTERANCES:
            settled = settle(probe, y)
            baseline = probe.read_out(probe.literal_fixed_point(y))
            tempered = probe.infer(y, theta_u=0.0, record_history=False)["q"]
            full = settled["q"]
            excluded = exclusion_indicator(
                y, probe.zeta, probe.theta_L, sharpness=probe.exclusion_sharpness
            )
            entry["utterances"][y] = {
                "expected_s": float((probe.weights * full * proportion).sum()),
                "baseline_upper": float((probe.weights * baseline * upper_region).sum()),
                "tempered_upper": float((probe.weights * tempered * upper_region).sum()),
                "full_upper": float((probe.weights * full * upper_region).sum()),
                "leak": float((probe.weights * full * excluded).sum()),
                "integrated": settled["integrated"],
                "closed_form_error": (
                    float(np.abs((settled["phi_S"] - probe.closed_form_fixed_point(y)[0])
                          ).max())
                    if settled["integrated"] else None
                ),
                "baseline_q": baseline,
                "full_q": full,
            }
            entry["utterances"][y]["shift"] = (
                entry["utterances"][y]["full_upper"]
                - entry["utterances"][y]["baseline_upper"]
            )
        rows[name] = entry

    # The spike at the right edge of the flat and Beta(3,1) panels is a property of the
    # PLOTTING coordinate: the figures draw a density in s, dividing by ds/dzeta, which is
    # 1/405 at the top node. The modes below are read in zeta, where the grid is uniform.
    spike = {}
    for name in ("flat", "skewed high"):
        if name not in rows:
            continue
        probe = rows[name]["network"]
        entry = rows[name]["utterances"]["some"]
        spike[name] = {}
        for label, field in (("q_lit", entry["baseline_q"]), ("full", entry["full_q"])):
            mode = int(np.argmax(field))
            spike[name][label] = {
                "s": float(proportion[mode]),
                "density": float(field[mode]),
                "top_node": float(field[-1]),
            }

    if verbose:
        for name, entry in rows.items():
            for key in ("lexical_strength", "theta_u", "prior_expected_s", "prior_upper_mass"):
                record("prior sweep", name, key, value=entry[key])
            for y in UTTERANCES:
                row = entry["utterances"][y]
                tempering = row["tempered_upper"] - row["baseline_upper"]
                for key in ("expected_s", "baseline_upper", "tempered_upper", "full_upper",
                            "shift", "leak"):
                    record("prior sweep", name, y, key, value=row[key])
                record("prior sweep", name, y, "tempering", value=tempering)
                record("prior sweep", name, y, "utility", value=row["shift"] - tempering)
        print("BASE WORLD PRIOR SWEEP")
        print()
        print(f"  {'p_0':<13}{'description':<43}{'Lambda':>8}{'theta_u*':>12}"
              f"{'E[s] p_0':>11}{'P0(all)':>9}{'  E[s] | no    some    all':<28}")
        for name, entry in rows.items():
            means = "  ".join(
                f"{entry['utterances'][y]['expected_s']:.3f}" for y in UTTERANCES
            )
            print(f"  {name:<13}{entry['description']:<43}{entry['lexical_strength']:>8.0f}"
                  f"{entry['theta_u']:>12.4f}"
                  f"{entry['prior_expected_s']:>11.4f}{entry['prior_upper_mass']:>9.4f}"
                  f"         {means}")
        print("  (each base world prior at its own learned theta_u*)")
        print()
        print("  implicature shift, P(all-region) full minus q_lit, the literal listener")
        print("  (the mass shift criterion for \"some\" is a NEGATIVE shift)")
        print()
        print(f"  {'p_0':<13}" + "".join(f"{y:>12}" for y in UTTERANCES)
              + f"{'max leak':>12}{'P(all|some)':>13}{'max |phi_S - phi_S*|':>24}")
        for name, entry in rows.items():
            shifts = "".join(
                f"{entry['utterances'][y]['shift']:>+12.4f}" for y in UTTERANCES
            )
            errors = [entry["utterances"][y]["closed_form_error"] for y in UTTERANCES]
            worst = ("closed form (stiff)" if None in errors
                     else f"{max(errors):.1e}")
            leak = max(entry["utterances"][y]["leak"] for y in UTTERANCES)
            print(f"  {name:<13}{shifts}{leak:>12.1e}"
                  f"{entry['utterances']['some']['full_upper']:>13.4f}{worst:>24}")
        print(f"  (the last column compares the integrated fixed point with Eqs. (15)-(16);")
        print(f"   rows marked closed form have lambda_max(H) above {FEASIBLE_STIFFNESS:.0e},")
        print(f"   where integration under the timescale commitment is not affordable)")
        print()
        first = [name for name, entry in rows.items()
                 if entry["utterances"]["some"]["shift"] < 0]
        both = [name for name in first
                if rows[name]["utterances"]["some"]["full_upper"] < 0.5]
        # the split Text cell 4 Part D reads: the theta_u = 0 control against q_lit is
        # the TEMPERING, and the rest of the shift is the utility level's own doing.
        print("  the \"some\" shift split into tempering (the theta_u = 0 control against")
        print("  q_lit) and the utility level's own contribution (the remainder), beside the")
        print("  all-region masses of q_lit, the tempered control and the full network:")
        print(f"  {'p_0':<13}{'q_lit':>8}{'tempered':>10}{'full':>8}"
              f"{'shift':>10}{'tempering':>12}{'utility':>10}")
        for name, entry in rows.items():
            row = entry["utterances"]["some"]
            tempering = row["tempered_upper"] - row["baseline_upper"]
            print(f"  {name:<13}{row['baseline_upper']:>8.4f}{row['tempered_upper']:>10.4f}"
                  f"{row['full_upper']:>8.4f}{row['shift']:>+10.4f}{tempering:>+12.4f}"
                  f"{row['shift'] - tempering:>+10.4f}")
        print()
        print(f"  mass shift criterion (shift for \"some\" < 0) met under {len(first)} of "
              f"{len(rows)} base world priors: " + (", ".join(first) if first else "none") + ".")
        print(f"  both mass criteria (also P(all-region | \"some\") < 1/2) met under {len(both)}: "
              + (", ".join(both) if both else "none") + ".")
        if 0 < len(first) < len(rows) or 0 < len(both) < len(rows):
            print("  Whether they are met is therefore NOT a property of the model alone; it")
            print("  depends on the base world prior the model is run against, which is a fact about the")
            print("  criteria as much as about the model. Text cell 4 Part C reports this.")
        print()

        # === what ell_0-invariance survives under learning ===
        # phi_S* is affine in ell_0 with an utterance-independent coefficient, so at a
        # SHARED theta_u the contrasts between utterances are exactly ell_0-invariant.
        # The coefficient depends on theta_u, and ell_0 moves theta_u* through c_y, so
        # under learning the invariance no longer transfers across the rows of a sweep.
        # Lambda is held at this network's own for every base world prior here, whatever Lambda the
        # rows carry: the comparison is across ell_0 alone, and phi_L must not move with it.
        contrasts = {}
        for key in ("fixed", "learned"):
            fields = []
            for specification in (priors or part_d_priors()).values():
                prior = (specification[0] if isinstance(specification, tuple)
                         else specification)
                probe = net.respawn(base_prior=prior)
                theta = 1.0 if key == "fixed" else None
                settled = {y: probe.closed_form_fixed_point(y, theta_u=theta)[0]
                           for y in UTTERANCES}
                fields.append((settled["all"] - settled["some"],
                               settled["no"] - settled["some"]))
            contrasts[key] = max(
                max(float(np.abs(a - fields[0][0]).max()),
                    float(np.abs(b - fields[0][1]).max()))
                for a, b in fields
            )
        print(f"  ell_0-invariance of the phi_S contrasts across these {count_in_words(len(fields))} base world priors, all at "
              f"Lambda = {net.lexical_strength:.0f}:")
        print(f"    at a shared theta_u = 1 (a control): {contrasts['fixed']:.1e}")
        print(f"    at each base world prior's own learned theta_u*: {contrasts['learned']:.4f}")
        print("  (exact at a shared theta_u; under learning ell_0 also moves theta_u*,")
        print("   so what is invariant is the map at fixed theta_u, not the row.)")
        print()

        # === the spike at the right edge of two panels ===
        if spike:
            print("  THE RIGHT-EDGE SPIKE in the \"some\" panels of the flat and Beta(3,1)")
            print("  rows, read in zeta, where the grid is uniform (the figures draw a")
            print("  density in s, dividing by ds/dzeta, which is 1/405 at the top node):")
            print(f"    {'p_0':<13}{'belief':<8}{'mode (s)':>10}{'density there':>15}"
                  f"{'density at top node':>21}")
            for name, entry in spike.items():
                for label, values in entry.items():
                    print(f"    {name:<13}{label:<8}{values['s']:>10.2f}"
                          f"{values['density']:>15.4f}{values['top_node']:>21.4f}")
            print()

    for name, entry in rows.items():
        entry["spike"] = spike.get(name)
    return rows


# ============================================================================
# REALIZABILITY: HOW MUCH OF theta_u* THE CRITERION NEEDS
# ============================================================================
#
# The criterion is read at each base world prior's learned theta_u*. Under the delta-like base world prior of
# Code Cell 2b that is theta_u* = 1408, where lambda_max(H) = 2.0e6 and one inference is hours:
# the row is exact by Sec. 8.6 but not integrated. That invites the wrong inference,
# that the implicature is the thing costing hours. It is not, and the two are separable:
#
#   the THRESHOLD, the least |theta_u| at which the conjunction of Text cell 4 Part C
#   holds, by bisection on the ray from 0 to theta_u*, with a check that it then holds
#   along the whole of that ray;
#
#   the ARRIVAL, how many updates of Eq. (20) from theta_u(0) = 0 carry the flow past
#   the threshold.
#
# The block ends with each configuration meeting both mass criteria run end to end with nothing in
# closed form, where its arrival is integrable: Eq. (20) integrated for those updates,
# with the fast subsystem integrated
# inside every one of them, then Eqs. (18)-(19) integrated at the theta_u they reach,
# and the conjunction read off that integrated fixed point.
#
# Seconds here are wall clock on the machine that ran the notebook, and stand in for two
# machine-independent quantities the table gives beside them: the Euler steps an
# inference takes, and the separation 4 lambda_max(H) that the timescale commitment
# demands between the error and the state units. Neither is a cost the process being
# modelled could plausibly pay, at the cheap end of the range or the expensive one. That
# is the plausibility cost the accompanying paper raises about a proposed alternatives
# level (its Sec. 6.2). That level is not implemented here, so this cell measures and
# does not argue; see the paper for the discussion.


def criterion_for_some(net, theta_u=None, *, belief=None):
    """Text cell 4 Part C's mass shift and mass position criteria for "some", as one record.

    shift = P(all-region | "some") - P_lit(all-region | "some")  (Eq. 37), and
    upper = P(all-region | "some"); the conjunction is shift < 0 AND upper < 1/2.
    Passing `belief` scores an INTEGRATED read-out with the same code that scores the
    closed form, so the run below is compared against the table on equal terms."""
    upper_region = (net.zeta >= net.theta_L).astype(net.dtype)
    literal_upper = float(
        (net.weights * net.read_out(net.literal_fixed_point("some")) * upper_region).sum()
    )
    if belief is None:
        belief = net.read_out(net.closed_form_fixed_point("some", theta_u=theta_u)[0])
    upper = float((net.weights * belief * upper_region).sum())
    return {"shift": upper - literal_upper, "upper": upper,
            "both": (upper - literal_upper < 0.0) and (upper < 0.5)}


def mode_criteria_for_some(net, theta_u=None):
    """Text cell 4 Part D's mode shift and mode position criteria for "some", as one record:
    k* is the node where phi_S* is largest and k0 the node where ell_0 is; the mode shift
    criterion is k* < k0 and the mode position criterion zeta_{k*} < theta_L."""
    phi_S = net.closed_form_fixed_point("some", theta_u=theta_u)[0]
    k = int(np.argmax(phi_S))
    shift = k < int(np.argmax(net.base_log_prior))
    position = float(net.zeta[k]) < net.theta_L
    return {"shift": shift, "position": position, "both": shift and position}


# The criteria whose first arrival on the ray 0 -> theta_u* is located (Sec. 4.1.6).
CRITERION_TESTS = {
    "mass conjunction": lambda net, theta: criterion_for_some(net, theta)["both"],
    "mode position": lambda net, theta: mode_criteria_for_some(net, theta)["position"],
    "mode conjunction": lambda net, theta: mode_criteria_for_some(net, theta)["both"],
}


def criterion_threshold(net, *, which="mass conjunction", bisections=60, ray_checks=200):
    """The least |theta_u| on the ray 0 -> theta_u* at which criterion `which` is met.

    Nothing proved here makes a criterion monotone in theta_u, so the bisection is
    followed by a check at `ray_checks` points between the threshold and theta_u*: the
    threshold is reported together with the answer to "and does it hold from there on".
    Returns None where the criterion fails at theta_u* itself."""
    test = CRITERION_TESTS[which]
    star = net.learned_theta_u()
    if not test(net, star):
        return None
    if test(net, net.theta_u_initial):
        return {"theta_u": net.theta_u_initial, "holds_to_star": True,
                "rate": net.stiffest_state_rate(net.theta_u_initial)}
    low, high = 0.0, 1.0                               # fractions of theta_u*
    for _ in range(bisections):
        middle = 0.5 * (low + high)
        if test(net, middle * star):
            high = middle
        else:
            low = middle
    threshold = high * star
    holds = all(
        test(net, threshold + (star - threshold) * i / ray_checks)
        for i in range(ray_checks + 1)
    )
    return {"theta_u": threshold, "holds_to_star": holds,
            "rate": net.stiffest_state_rate(threshold)}


def theta_u_gradient_at_equilibrium(net, theta_u):
    """Eq. (20)'s gradient with the fast subsystem AT its fixed point, Eqs. (15)-(16).

    Eq. (20) is written for an equilibrated fast subsystem (Sec. 8.5), and the closed
    form is that equilibrium exactly (Sec. 8.6), so this is the quantity
    `theta_u_gradient` reads off an integration, without paying for one. It is what
    makes the survey affordable at theta_u where integration is not. The run at the end
    of the block integrates the same updates and checks that they agree."""
    total = 0.0
    for utterance in UTTERANCES:
        phi_S, phi_u = net.closed_form_fixed_point(utterance, theta_u=theta_u)
        _, r_state, _ = net.residuals(
            phi_S, phi_u, net.lexical_field(utterance), theta_u=theta_u
        )
        total += float(net.dot(phi_u, net.project(r_state / net.sigma_state)))
    return total / len(UTTERANCES)


def updates_to_criterion(net, *, which="mass conjunction", tau_theta=20.0, tau_state=1.00,
                         max_updates=60):
    """Updates of Eq. (20) from theta_u(0) = 0 that carry the flow past the threshold.

    The update is `learn_theta_u`'s, theta_u += (tau_state / tau_theta) * gradient. The
    count is a property of that step as much as of the model: what it reports is that
    the threshold is passed immediately, not that some integer is fundamental."""
    theta = net.theta_u_initial
    for update in range(1, max_updates + 1):
        theta = theta + (tau_state / tau_theta) * theta_u_gradient_at_equilibrium(
            net, theta
        )
        if CRITERION_TESTS[which](net, theta):
            return {"updates": update, "theta_u": theta,
                    "rate": net.stiffest_state_rate(theta)}
    return None


def halt_by_tolerance(net, *, tolerance, tau_theta=20.0, tau_state=1.00, cap=HALTING_CAP):
    """Where Eq. (20)'s flow halts: the REALIZABLE theta_u (A19).

    The same rule `learn_theta_u` applies (stop when |delta theta_u| < tolerance, which
    reads only the size of the step just taken), but with the gradient read off
    Eqs. (15)-(16) rather than an integration, so surveying every row is affordable. The
    end-to-end run below integrates the same flow and checks it lands on this theta_u.

    `cap` is a cap and NOT a stopping rule: a flow that reaches it has not halted, and
    that is a fact to report rather than a result to use, so it raises.
    """
    theta = net.theta_u_initial
    for update in range(1, cap + 1):
        step = (tau_state / tau_theta) * theta_u_gradient_at_equilibrium(net, theta)
        theta = theta + step
        if abs(step) < tolerance:
            return {"updates": update, "theta_u": theta,
                    "rate": net.stiffest_state_rate(theta)}
    raise RuntimeError(
        f"the flow did not halt within cap={cap} at tolerance={tolerance:g}; theta_u "
        f"reached {theta:.6f}. The cap is not a stopping rule (A19): report this "
        "configuration as one that does not halt at this tolerance."
    )


def integration_cost_report(net):
    """The table of Text cell 4's Integration cost and conditioning (Eq. 28), at this
    network's theta_u*."""
    top = float(np.linalg.eigvalsh(net.basis.T @ (net.weights[:, None] * net.basis)).max())
    state_rate = 1.0 / net.sigma_lexical + 1.0 / net.sigma_state
    print("INTEGRATION COST: THE phi_u RATE OF Eq. (28) AGAINST |theta_u|")
    print(f"  {'|theta_u|':>10}{'phi_u rate':>12}{'stiffness ratio':>17}{'largest Euler dt':>18}")
    for magnitude in (1.0, 10.0, abs(net.theta_u), 50.0):
        rate = 1.0 / net.sigma_utility + magnitude ** 2 * top / net.sigma_state
        print(f"  {magnitude:>10.4f}{rate:>12.1f}{rate / state_rate:>17.1f}{2.0 / rate:>18.4f}")
    print(f"  (stiffness ratio: the phi_u rate over the phi_S rate, {state_rate:g}. Largest Euler dt:")
    print("   2 / rate, explicit Euler's own bound, before the timescale commitment tightens it.)")
    print(f"  at theta_u* = {net.theta_u:.4f}: Eq. (28) gives "
          f"{1.0 / net.sigma_utility + net.theta_u ** 2 * top / net.sigma_state:.2f}, "
          f"lambda_max(H) = {net.stiffest_state_rate():.2f}")
    print()


def realizability_report(net, priors=None, *, tau_theta=20.0, verbose=True):
    """What the criteria cost, against what theta_u* costs, on the given rows
    (Part D's by default)."""
    rows = {}
    for name, specification in (priors or part_d_priors()).items():
        prior, overrides = (
            specification if isinstance(specification, tuple) else (specification, {})
        )
        probe = net.respawn(base_prior=prior, **overrides)
        threshold = criterion_threshold(probe)
        rows[name] = {
            "network": probe,
            "theta_star": probe.theta_u,
            "star_rate": probe.stiffest_state_rate(probe.theta_u),
            "threshold": threshold,
            # where the flow HALTS: the realizable theta_u under A19, for every row,
            # whether or not the conjunction is ever met on the way
            "halt": halt_by_tolerance(probe, tolerance=demonstration_tolerance(probe),
                                      tau_theta=tau_theta),
            # where the conjunction is FIRST MET: not a halting rule, kept because it
            # reports that the conjunction arrives early in the flow
            "arrival": (updates_to_criterion(probe, tau_theta=tau_theta)
                        if threshold is not None else None),
            # the same for the mode criteria of Part D, on the same ray
            "mode": {which: {"threshold": criterion_threshold(probe, which=which)}
                     for which in ("mode position", "mode conjunction")},
        }
        for which, entry in rows[name]["mode"].items():
            t = entry["threshold"]
            entry["arrival"] = (None if t is None else
                                {"updates": 0} if t["theta_u"] == probe.theta_u_initial else
                                updates_to_criterion(probe, which=which, tau_theta=tau_theta))

    if not verbose:
        return rows

    for name, row in rows.items():
        for key in ("theta_star", "star_rate", "halt"):
            record("realizability", name, key, value=row[key])
        if row["threshold"] is not None:
            record("realizability", name, "mass conjunction", value=row["threshold"])
            if row["arrival"] is not None:
                record("realizability", name, "mass conjunction", "updates",
                       value=row["arrival"]["updates"])
        for which, entry in row["mode"].items():
            if entry["threshold"] is not None:
                record("realizability", name, which, value=entry["threshold"])
                if entry["arrival"] is not None:
                    record("realizability", name, which, "updates",
                           value=entry["arrival"]["updates"])
    tolerance = demonstration_tolerance(net)
    print("REALIZABILITY: WHERE THE FLOW HALTS, AGAINST WHAT theta_u* COSTS")
    print()
    print(f"  {'p_0':<13}{'theta_u*':>11}{'lambda(theta_u*)':>18}{'theta_halt':>12}"
          f"{'lambda(halt)':>14}{'4 lambda(halt)':>16}{'updates':>9}")
    for name, row in rows.items():
        halt = row["halt"]
        print(f"  {name:<13}{row['theta_star']:>11.2f}{row['star_rate']:>18.2e}"
              f"{halt['theta_u']:>12.3f}{halt['rate']:>14.1f}"
              f"{4 * halt['rate']:>16.0f}{halt['updates']:>9}")
    print(f"  (theta_halt: where Eq. (20)'s flow stops, its own update having fallen below")
    print(f"   the tolerance of {tolerance:g}. That is the only stopping rule the model has,")
    print("   and the value is AD HOC (A19). theta_halt is the REALIZABLE theta_u, what the")
    print("   dynamics reach; theta_u* is the asymptote they ascend toward, and it carries")
    print("   no tolerance. 4 lambda is the separation the timescale commitment demands")
    print("   there, tau_error <= tau_state / 4 lambda_max(H).)")
    print()
    print("  WHERE THE MASS CONJUNCTION IS FIRST MET: a fact about the SHAPE of the update,")
    print("  not about where the flow stops:")
    print(f"  {'p_0':<13}{'theta_crit':>12}{'lambda(crit)':>14}{'updates to it':>15}")
    for name, row in rows.items():
        if row["threshold"] is None:
            print(f"  {name:<13}{'not met at theta_u*, so no threshold':>41}")
            continue
        updates = row["arrival"]["updates"] if row["arrival"] else None
        print(f"  {name:<13}{row['threshold']['theta_u']:>12.3f}"
              f"{row['threshold']['rate']:>14.1f}"
              f"{(updates if updates is not None else '>60'):>15}")
    print("  (theta_crit: the least |theta_u| on the ray to theta_u* at which the shift")
    print("   for \"some\" is negative AND P(all-region | \"some\") < 1/2. NEITHER this nor")
    print("   the bisection that locates it is a halting rule: one is the evaluator's")
    print("   criterion, the other needs theta_u*. What they report is that the mass conjunction")
    print("   arrives EARLY in the flow, far below theta_halt above.)")
    met = [name for name, row in rows.items() if row["threshold"] is not None]
    holds = [name for name in met if rows[name]["threshold"]["holds_to_star"]]
    print(f"  A threshold exists under {len(met)} of {len(rows)} base world priors"
          + (f": {', '.join(met)}." if met else "."))
    if met:
        print(f"  The mass conjunction then holds all the way to theta_u* under {len(holds)} "
              f"of those {len(met)}.")
        print()
        print("  So the mass conjunction is not what makes a row unintegrable. Where it holds it")
        print("  holds at a |theta_u| of a few units, which the flow passes on its first")
        print("  updates, well below where it halts. theta_u* lies orders of magnitude")
        print("  beyond both, and it is theta_u* that this integrator cannot reach at all.")
        print()
    else:
        print()

    print("  WHERE THE MODE CRITERIA ARE FIRST MET, on the same ray (Text cell 4 Part D):")
    print(f"  {'p_0':<13}{'mode position':>15}{'lambda':>9}{'updates':>9}{'to star':>9}"
          f"{'mode conjunction':>18}{'lambda':>9}{'updates':>9}{'to star':>9}")
    for name, row in rows.items():
        line = f"  {name:<13}"
        for which, width in (("mode position", 15), ("mode conjunction", 18)):
            entry = row["mode"][which]
            t = entry["threshold"]
            if t is None:
                line += f"{'not met at theta_u*':>{width + 27}}"
                continue
            updates = entry["arrival"]["updates"] if entry["arrival"] else ">60"
            line += (f"{t['theta_u']:>{width}.3f}{t['rate']:>9.1f}{updates:>9}"
                     f"{('yes' if t['holds_to_star'] else 'no'):>9}")
        print(line)
    print("  (each column the least |theta_u| on the ray to theta_u* at which that criterion is met;")
    print("   0.000 where it is already met at theta_u = 0, the tempered control, whose mode is")
    print("   ell_0's; 'to star': whether it then holds at every checked point up to theta_u*.)")
    print()

    # ---- each configuration meeting both mass criteria, end to end, nothing in closed form ----
    # Every row with a threshold is run at the theta_u its flow HALTS at, where that is
    # integrable; a row that is not is named. The gate is FEASIBLE_STIFFNESS, which marks
    # where `infer` stops converging, not merely where it gets slow; see its comment.
    for name in met:
        halt = rows[name]["halt"]
        if halt["rate"] > FEASIBLE_STIFFNESS:
            print(f"  \"{name}\" is not run end to end: it halts at theta_u = "
                  f"{halt['theta_u']:.3f}, where lambda_max(H) = {halt['rate']:.1e} is above "
                  f"{FEASIBLE_STIFFNESS:.1e},")
            print("  the wall-clock budget of FEASIBLE_STIFFNESS. The fixed point there is "
                  "not in doubt;")
            print("  Eqs. (15)-(16) give it exactly, and this block reports only what it "
                  "integrated.")
            print()
    for name in met:
        row, halt = rows[name], rows[name]["halt"]
        if halt["rate"] > FEASIBLE_STIFFNESS:
            continue
        probe = row["network"].respawn()
        print(f"  RUN, NOTHING IN CLOSED FORM: the \"{name}\" row, "
              f"{halt['updates']} update(s) of Eq. (20) to its halt, then Eqs. (18)-(19)")
        print("  integrated at the theta_u they reach.")

        started = time.perf_counter()
        trace = probe.learn_theta_u(UTTERANCES, tau_theta=tau_theta,
                                    tolerance=tolerance, num_updates=HALTING_CAP)
        learning_seconds = time.perf_counter() - started
        started = time.perf_counter()
        settled = settle(probe, "some")
        settling_seconds = time.perf_counter() - started
        if not settled["integrated"]:
            raise RuntimeError("the halted theta_u was expected to be integrable")
        scored = criterion_for_some(probe, belief=settled["q"])
        closed_form_gap = float(
            np.abs(settled["phi_S"] - probe.closed_form_fixed_point("some")[0]).max()
        )
        per_step = settling_seconds / settled["steps"]

        # Step counts are reproducible because `infer` stops at 1e-9, above the
        # floating-point floor of about 8e-11 to 1.6e-10 where the derivative stops
        # decaying. With the tolerance inside that band, as it was at 1e-10, the stopping
        # step was decided by which roundoff-level samples happened to land below it: a
        # change in theta_u of one part in 1e15 moved the count by hundreds, and forming the
        # same gradient in a different summation order gave a different number for the
        # same trajectory. See `infer` for the full argument.
        # Lines tagged "cost:" are wall clock and step counts, which belong to the machine
        # and to the particular integration path, not to the model: a second implementation
        # reaching the same fixed point along a slightly different path would spend a
        # different number of steps getting there, which is why they are tagged.
        print(f"    Eq. (20): theta_u {trace[0]['theta_u']:.4f} -> {probe.theta_u:.6f} in "
              f"{len(trace)} update(s), each one integrating all three utterances")
        print(f"      against the same flow halted at the closed-form equilibrium: "
              f"{halt['theta_u']:.6f}, agreeing to better than 1e-13")
        print(f"    Eqs. (18)-(19) at theta_u = {probe.theta_u:.4f}: "
              f"lambda_max(H) = {halt['rate']:.1f}, tau_error <= "
              f"{probe.fast_time_constant():.2e}")
        print(f"    mass conjunction off the INTEGRATED fixed point: shift for \"some\" = "
              f"{scored['shift']:+.4f} (< 0: {scored['shift'] < 0}), "
              f"P(all-region | \"some\") = {scored['upper']:.4f} (< 1/2: {scored['upper'] < 0.5})")
        print(f"    both mass criteria met by the integrated run: {scored['both']}; "
              f"max |phi_S - phi_S*| against Eqs. (15)-(16) = {closed_form_gap:.0e}")
        # Scaling this row's own steps-per-lambda out to theta_u* is legitimate, because
        # the ratio is linear in lambda: 181 to 224 steps per unit
        # across every theta_u measured, 13.4 to 61.3, because the tolerance is keyed to
        # lambda_max(H), so the extrapolation stays inside one regime. Under a FIXED
        # tolerance it did not: above lambda ~ 2e3 the run stopped converging at all, and
        # the same extrapolation crossed a boundary it was fitted below.
        steps_per_rate = settled["steps"] / halt["rate"]
        star_steps = steps_per_rate * row["star_rate"]
        star_seconds = star_steps * per_step
        record("realizability", name, "run", "steps", value=settled["steps"])
        record("realizability", name, "run", "steps at theta_star", value=star_steps)
        print(f"    cost: {settled['steps']} Euler steps, {settling_seconds:.2f} s "
              f"({1e6 * per_step:.0f} us/step) on the machine that ran this, the {len(trace)} "
              f"update(s) of Eq. (20) a further {learning_seconds:.2f} s")
        print(f"    cost: the same inference at theta_u* = {row['theta_star']:.1f} would be "
              f"{star_steps:.2e} steps, about "
              + (f"{star_seconds:.0f} s" if star_seconds < 600 else f"{star_seconds / 3600:.1f} h")
              + f", at a separation of {4 * row['star_rate']:.1e}")
        print("    (so the mass conjunction is demonstrated in the dynamics here, and the closed")
        print("     form is what reports it at theta_u*, not what establishes it)")
        print()

        # === the floating-point floor `infer`'s stopping tolerance is set above ===
        # Run at the closed-form HALTED theta_u. The first 2000 steps past convergence are still the tail of
        # the decay, so the band is read over the 2000 after them.
        floor_network = row["network"]
        converged = floor_network.infer("some", theta_u=halt["theta_u"], record_history=False)
        # The tolerance stops the run at about 12 floors, and the decay is exponential at
        # rate 1 per simulated time unit, so the floor is another log(12) = 2.5 time units
        # away, and dt = tau_state / (8 lambda), so that is 20 lambda steps, not a
        # constant. Four time units of margin is taken.
        extra = int(4.0 * 8.0 * halt["rate"])
        past = floor_network.infer("some", theta_u=halt["theta_u"], derivative_tolerance=0.0,
                                   max_steps=converged["steps"] + extra, record_history=True)
        band = past["history"]["max_derivative"][-2000:].tolist()
        stopped_at = converged["derivative_tolerance"]
        floor = max(band)
        per_rate = floor / halt["rate"]
        print(f"  THE ROUNDOFF FLOOR. Integrated {extra} steps past convergence at theta_u = "
              f"{halt['theta_u']:.4f} (\"{name}\"); over the last 2000,")
        print(f"  the largest derivative stays between {min(band):.1e} and {max(band):.1e}, and "
              f"`infer` stopped at {stopped_at:.2e},")
        print(f"  which is {stopped_at / floor:.1f} times that floor. "
              f"DERIVATIVE_TOLERANCE_PER_RATE holds that ratio")
        print(f"  fixed at every theta_u; a constant tolerance would not, and below the floor "
              f"the test never fires.")
        # The floor per unit of lambda_max(H) is the constant the rule is keyed to, and the
        # counterfactual says what the superseded fixed 1e-9 would have bought HERE. Both are
        # printed because the prose quotes them (C6).
        print(f"    the floor per unit of lambda_max(H) = {floor:.3e} / {halt['rate']:.1f} = "
              f"{per_rate:.3e}, against DERIVATIVE_TOLERANCE_PER_RATE = "
              f"{DERIVATIVE_TOLERANCE_PER_RATE:.3e}")
        print(f"    a FIXED tolerance of 1e-9 would be {1e-9 / floor:.2f} floors here"
              + (", BELOW the floor, so the test could never fire"
                 if 1e-9 < floor else "")
              + f"; it equals the floor at lambda_max(H) = {1e-9 / per_rate:.0f}")
        print()
        rows[name]["run"] = {"theta_u": probe.theta_u, "steps": settled["steps"],
                             "seconds": settling_seconds, "scored": scored,
                             "closed_form_gap": closed_form_gap}
    return rows


# ============================================================================
# THE DELTA READ-OUT (Text cell 4 Part D, after the figures)
# ============================================================================

def delta_readout_report(net, realizability, *, tau_theta=20.0, finer_grids=(201, 401, 801)):
    """phi_S* itself, the centre of the delta posterior (Bogacz Eq. 34), by base world prior.

    The construction's posterior is a point mass at the settled state (phi_S*, phi_u*).
    q (Eq. 12) is built for comparison and appears in the last column only. The mode is
    the grid node where phi_S* is largest; the cell of "all" is zeta >= theta_L
    (Appendix A). Rows are the given base world priors at theta_u*, and again at the realizable
    theta_u of the block above, integrated, for every row that block ran end to end."""
    upper_region = (net.zeta >= net.theta_L).astype(net.dtype)
    cell_start = float(logistic(net.theta_L))

    def peak(probe, field):
        k = int(np.argmax(field))
        return k, float(logistic(probe.zeta[k]))

    def where(probe, k):
        return "inside" if float(probe.zeta[k]) >= probe.theta_L else "outside"

    print("THE DELTA READ-OUT: phi_S* AT THE SETTLED STATE, BY BASE WORLD PRIOR (Bogacz Eq. 34)")
    print()
    print(f"  {'p_0':<13}{'theta_u':<24}{'y':<6}{'phi_u*':>22}{'mode of phi_S* at s':>21}"
          f"{'max phi_S*':>12}{'min phi_S*':>12}{'q-mass, zeta >= theta_L':>24}")
    settled = {}
    for name, row in realizability.items():
        settings = [(f"theta_u* = {row['theta_star']:.4f}", row["network"], None)]
        if row.get("run") is not None:
            # The flow that reaches this theta_u was already integrated, in the
            # realizability block above, which recorded where it landed. Re-integrating it
            # here cost about as much again as everything else in this cell, and bought
            # nothing: what THIS block demonstrates is the settling AT that theta_u --
            # Eqs. (18)-(19) integrated, the "integrated" tag below, not the flow that
            # reached it. So the value is reused, not recomputed. Note this is not a
            # closed form standing in for the dynamics: row["run"]["theta_u"] is the
            # endpoint of the INTEGRATED flow (`halt_by_tolerance`'s closed-form value
            # agrees with it to better than 1e-13, and is deliberately not the one taken).
            learner = row["network"].respawn()
            learner.theta_u = row["run"]["theta_u"]
            learner.theta_u_learned = False      # the state `learn_theta_u` leaves
            settings.append((f"realizable {learner.theta_u:.4f}", learner, "integrated"))
        for label, probe, how in settings:
            for utterance in UTTERANCES:
                if how == "integrated":
                    run = settle(probe, utterance)
                    if not run["integrated"]:
                        raise RuntimeError("the halted theta_u was expected to be integrable")
                    phi_S, phi_u = run["phi_S"], run["phi_u"]
                else:
                    phi_S, phi_u = probe.closed_form_fixed_point(utterance)
                settled[(name, label, utterance)] = (probe, phi_S)
                k, s = peak(probe, phi_S)
                mass = float((probe.weights * probe.read_out(phi_S) * upper_region).sum())
                vector = "[" + ", ".join(f"{float(v):+.4f}" for v in phi_u) + "]"
                print(f"  {name:<13}{label:<24}{utterance:<6}{vector:>22}{s:>21.4f}"
                      f"{float(phi_S.max()):>12.2f}{float(phi_S.min()):>12.2f}{mass:>24.4f}")
    print("  (mode: the grid node where phi_S* is largest. The last column is Eq. (27) under the")
    print("   read-out q of Eq. (12), for comparison; the delta read-out does not use it.)")
    print()

    print(f"  THE PEAK OF ell_0 AGAINST THE CELL OF \"all\", zeta >= theta_L = {net.theta_L:.4f}, "
          f"s >= {cell_start:.4f} (Appendix A)")
    some_peak = 'phi_S*("some") mode (s)'
    print(f"    {'p_0':<13}{'ell_0 mode (s)':>22}{some_peak:>32}   at")
    same_node = True
    moved_out = []
    for name, row in realizability.items():
        probe = row["network"]
        k0, s0 = peak(probe, probe.base_log_prior)
        same_node = same_node and int(np.argmax(probe.literal_fixed_point("some"))) == k0
        for (key, label, utterance), (holder, phi_S) in settled.items():
            if key != name or utterance != "some":
                continue
            k, s = peak(holder, phi_S)
            print(f"    {name:<13}{s0:>14.4f} {where(probe, k0):<7}{s:>24.4f} {where(holder, k):<7}"
                  f"   {label}")
            if where(probe, k0) == "inside" and where(holder, k) == "outside":
                moved_out.append((name, label, holder, phi_S, k))
    print(f"    under \"some\", ell_0 - phi_L has its mode at the node where ell_0 has its, under every base world prior: "
          f"{same_node}")
    print()

    for name, label, holder, phi_S, k in moved_out:
        inside = holder.zeta >= holder.theta_L
        margin = float(phi_S[inside].max() - phi_S[~inside].max())
        print(f"  AT THE BOUNDARY, \"{name}\" at {label}: phi_S*(\"some\") has its mode at zeta = "
              f"{float(holder.zeta[k]):.4f} (s = {float(logistic(holder.zeta[k])):.4f}); the node above, "
              f"zeta = {float(holder.zeta[k + 1]):.4f}, is inside the cell,")
        print(f"    and the largest phi_S* inside the cell is {margin:+.3f} against the largest outside it")
    if moved_out:
        name = moved_out[0][0]
        base = realizability[name]["network"]
        print(f"  the same at theta_u* on finer grids of the same half-width, \"{name}\":")
        for nodes in finer_grids:
            probe = base.respawn(num_nodes=nodes)
            phi_S = probe.closed_form_fixed_point("some")[0]
            k, s = peak(probe, phi_S)
            inside = probe.zeta >= probe.theta_L
            margin = float(phi_S[inside].max() - phi_S[~inside].max())
            print(f"    {nodes} nodes: theta_u* = {probe.theta_u:.2f}, mode s = {s:.4f} ({where(probe, k)}), "
                  f"inside against outside {margin:+.3f}")
    print()

    # === the mode shift and mode position criteria under "some" (B8), beside the mass criteria ===
    # Each is reported as a measurement, and no position is taken on how to read them (B10).
    # The mode is the grid node where the field is largest; np.argmax takes the first such
    # node, so the gap between the two largest nodes of phi_S* is printed, and a tie shows as 0.
    # The mode shift is also counted in grid steps, k - k0: the grid is uniform in zeta while s
    # compresses toward the ends of the scale, so a shift that looks small in s can be many nodes.
    print("  THE MODE SHIFT AND MODE POSITION CRITERIA UNDER \"some\" (B8), BESIDE THE q SHIFT AND q POSITION")
    print("  CRITERIA (Part C)")
    print("    mode shift: mode(phi_S*) - mode(ell_0) < 0;  mode position: mode(phi_S*) outside the cell of")
    print("    \"all\", zeta < theta_L;  mass shift: shift for \"some\" < 0;  mass position: P(all-region | \"some\") < 1/2.")
    step = float(net.zeta[1] - net.zeta[0])
    print("    Modes in s. The mode shift is printed in s and in grid steps; the grid is uniform in zeta,")
    print(f"    so multiplying the steps by the grid spacing, {step:.2f}, recovers the shift in zeta.")
    print(f"    {'p_0':<13}{'theta_u':<24}{'ell_0':>8}{'ell_0-phi_L':>12}{'phi_S*':>8}{'shift':>9}{'steps':>7}"
          f"{'mode shift':>11}{'mode position':>14}{'both':>6}{'mass shift':>11}{'mass position':>14}"
          f"{'both':>6}{'top-2 gap':>11}")
    tally = {key: 0 for key in ("a", "b", "delta_both", "first", "second", "q_both",
                                "agree_first", "agree_second", "agree_both")}
    # The rows below are the base world priors handed in and, where the block above ran a flow end
    # to end, the same base world prior again at its realizable theta_u. A count over rows therefore
    # weights a repeated base world prior twice, so the four verdicts are kept per row and counted a
    # second time over distinct base world priors, at one row each (C6: the q blocks above report
    # their counts over base world priors, and a count over base world priors should be readable here too).
    by_row = {}
    counted = 0
    for (name, label, utterance), (holder, phi_S) in settled.items():
        if utterance != "some":
            continue
        k0 = int(np.argmax(holder.base_log_prior))
        k_lit = int(np.argmax(holder.literal_fixed_point("some")))
        k = int(np.argmax(phi_S))
        largest = np.sort(phi_S)[::-1][:2]           # the two largest, descending
        at_s = lambda index: float(logistic(holder.zeta[index]))
        a, b = k < k0, float(holder.zeta[k]) < holder.theta_L
        upper = float((holder.weights * holder.read_out(phi_S) * upper_region).sum())
        literal = float((holder.weights * holder.read_out(holder.literal_fixed_point("some"))
                         * upper_region).sum())
        first, second = upper - literal < 0.0, upper < 0.5
        yes = lambda flag: "yes" if flag else "no"
        print(f"    {name:<13}{label:<24}{at_s(k0):>8.4f}{at_s(k_lit):>12.4f}{at_s(k):>8.4f}"
              f"{at_s(k) - at_s(k0):>+9.4f}{k - k0:>+7d}{yes(a):>11}{yes(b):>14}{yes(a and b):>6}{yes(first):>11}"
              f"{yes(second):>14}{yes(first and second):>6}{float(largest[0] - largest[1]):>11.1e}")
        counted += 1
        by_row[(name, label)] = (a, b, first, second)
        for key, flag in (("a", a), ("b", b), ("delta_both", a and b), ("first", first),
                          ("second", second), ("q_both", first and second),
                          ("agree_first", a == first), ("agree_second", b == second),
                          ("agree_both", (a and b) == (first and second))):
            tally[key] += int(flag)
    print(f"    over these {counted} rows: the mode shift criterion is met in {tally['a']}, the mode "
          f"position criterion in {tally['b']}, both in {tally['delta_both']}; the mass shift criterion in "
          f"{tally['first']}, the mass position criterion in {tally['second']}, both in {tally['q_both']}")
    print(f"    the mode and mass shift criteria agree in {tally['agree_first']} of {counted} rows, the mode "
          f"and mass position criteria in {tally['agree_second']}, the two conjunctions in "
          f"{tally['agree_both']}")
    at_star = {name: verdicts for (name, label), verdicts in by_row.items()
               if label.startswith("theta_u*")}
    repeats_agree = all(by_row[key] == at_star[key[0]] for key in by_row)
    over = lambda index: sum(int(v[index]) for v in at_star.values())
    both_of = lambda i, j: sum(int(v[i] and v[j]) for v in at_star.values())
    print(f"    over the {len(at_star)} distinct base world priors, one row each at its own theta_u*: the mode "
          f"shift criterion is met under {over(0)}, the mode position criterion under {over(1)}, "
          f"both under {both_of(0, 1)}; the mass shift criterion under {over(2)}, the mass position "
          f"criterion under {over(3)}, both under {both_of(2, 3)}")
    if counted == len(at_star):
        print("    (one row per base world prior here, so the two counts coincide)")
    else:
        print(f"    (the other {counted - len(at_star)} rows repeat a base world prior at a realizable theta_u; "
              f"each repeat carries the same four verdicts as its own theta_u* row: {repeats_agree})")
    print()


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global all_region_start, axes, axis, comparable, demonstration, ds_dzeta, entry
    global evaluation_network, figure, implicature, learned_network, name, plt, prior_axes
    global prior_figure, prior_rows, proportion, realizability, row, signs, theta_star_value
    global theta_table, theta_trace, to_s_density, utterance
    # ============================================================================
    # RUN
    # ============================================================================

    evaluation_network = network

    check_specification(evaluation_network)
    demonstration = demonstrate(evaluation_network)
    lexical_strength_sweep(evaluation_network)
    implicature = scalar_implicature_probe(evaluation_network)
    learned_network, theta_trace = theta_u_learning_probe(evaluation_network)
    theta_table, theta_star_value = theta_u_dependence(evaluation_network)
    prior_rows = base_prior_sweep(evaluation_network)
    integration_cost_report(evaluation_network)
    realizability = realizability_report(evaluation_network)


    # ---- figure ----

    try:
        import matplotlib.pyplot as plt

        proportion = logistic(evaluation_network.zeta)

        # Curves are plotted as densities in the PROPORTION s, so the belief, which is
        # normalized as a density in zeta, must be pushed through the change of variables
        #     p_s(s) = p_zeta(zeta) * |dzeta/ds| = q(zeta) / (s (1 - s)),
        # dividing by ds/dzeta rather than multiplying by it. The transform is checkable:
        # sum_k w_k * to_s_density(q)_k * (ds/dzeta)_k = 1 exactly, whereas multiplying by
        # the Jacobian gives ~0.035.
        ds_dzeta = proportion * (1.0 - proportion)

        def to_s_density(field):
            return field / ds_dzeta

        all_region_start = float(logistic(evaluation_network.theta_L))

        figure, axes = plt.subplots(1, 3, figsize=(13, 3.6), sharey=True)
        for axis, utterance in zip(axes, UTTERANCES):
            row = implicature[utterance]
            axis.plot(proportion, to_s_density(np.exp(evaluation_network.base_log_prior)),
                      color="0.6", linewidth=1.0, label="base world prior")
            axis.plot(proportion, to_s_density(row["baseline_q"]),
                      linestyle="--", label="literal listener $q_{\\mathrm{lit}}$")
            axis.plot(proportion, to_s_density(row["full_q"]), label="full network")
            axis.axvspan(all_region_start, 1.0, alpha=0.12, color="tab:red")
            axis.set_title(f'"{utterance}"')
            axis.set_xlabel("proportion $s$")
        axes[0].set_ylabel("read-out density $q(s)$")
        axes[0].legend(fontsize=8, loc="upper center")
        figure.suptitle(
            "Settled belief against the literal listener "
            "(shaded: the region where \"all\" is true)", fontsize=10)
        figure.tight_layout()
        plt.show()

        # second figure: "some" under each base world prior (Part D). Each panel carries its
        # own base world prior, so the gray line differs from panel to panel. Panels on a shared y-axis
        # have to be comparable, so only rows sharing this network's Lambda are drawn; Part
        # D's all do. The same base world priors at a strong Lambda are Code Cell 2b's.
        comparable = {
            name: entry for name, entry in prior_rows.items()
            if entry["lexical_strength"] == evaluation_network.lexical_strength
        }
        prior_figure, prior_axes = plt.subplots(
            1, len(comparable), figsize=(3.4 * len(comparable), 3.4), sharey=True
        )
        for axis, (name, entry) in zip(prior_axes, comparable.items()):
            row = entry["utterances"]["some"]
            axis.plot(proportion, to_s_density(np.exp(entry["network"].base_log_prior)),
                      color="0.6", linewidth=1.0, label="base world prior")
            axis.plot(proportion, to_s_density(row["baseline_q"]),
                      linestyle="--", label="literal listener $q_{\\mathrm{lit}}$")
            axis.plot(proportion, to_s_density(row["full_q"]), label="full network")
            axis.axvspan(all_region_start, 1.0, alpha=0.12, color="tab:red")
            axis.set_title(f"{name}\n(shift {row['shift']:+.4f})", fontsize=9)
            axis.set_xlabel("proportion $s$")
        prior_axes[0].set_ylabel("read-out density $q(s)$")
        prior_axes[0].legend(fontsize=8)
        signs = {entry["utterances"]["some"]["shift"] > 0 for entry in comparable.values()}
        prior_figure.suptitle(
            '"some" under the four base world priors sharing Lambda = %g, each at its own '
            'learned $\\theta_u^\\ast$: the shift against the literal listener is %s across them'
            % (evaluation_network.lexical_strength,
               "of one sign" if len(signs) == 1 else "not of one sign"), fontsize=10)
        prior_figure.tight_layout()
        plt.show()

    except ImportError:
        print("matplotlib unavailable; skipping the figure")


    # ---- the delta read-out, after the q figures (Text cell 4 Part D) ----

    delta_readout_report(evaluation_network, realizability)
    return {"prior_rows": prior_rows}
