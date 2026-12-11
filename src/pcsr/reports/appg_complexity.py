"""Code cell G: the numbers Appendix G quotes (docs/appg_complexity.md).

Run: python -m pcsr run appg
"""

# === Code Cell G: the numbers Appendix G quotes. EVALUATION ===
#
# The cost of THIS SIMULATION, one instantiation of the architecture (Appendix G, opening). Three
# blocks: the spectrum of H against Eq. (G1); Euler step counts against Eq. (G2), and at fixed
# theta_u against the atom count n; and the wall clock, printed behind `cost:` because it moves with the machine. Every helper is
# local to this cell, so `code cell 1` is untouched.

import time
import math
import torch

SPECTRUM_NODE_COUNTS = (51, 101, 201)
SPECTRUM_BASIS_DEGREES = (1, 2, 3)
STEP_COUNT_THETAS = (2.0, 5.0, 10.0, 20.0)     # theta_u fixed: a stated control (B4)
N_LADDER = (2, 10, 100)
N_LADDER_THETA = 5.0                           # theta_u fixed: a stated control (B4)
TIMING_THETA = 20.0
TIMING_NODE_COUNTS = (101, 401, 1601, 3201)
GENERAL_SIGMAS = ((2.0, 1.0, 1.0), (1.0, 3.0, 1.0), (2.5, 4.0, 1.5))


def state_hessian(net, theta_u):
    """H in the quadrature metric, whole and dense, in symmetrized coordinates: the
    matrix `stiffest_state_rate` (Code Cell 1) avoids building, kept here to check it."""
    root_w_basis = torch.sqrt(net.weights)[:, None] * net.basis
    gram = net.basis.T @ (net.weights[:, None] * net.basis)
    eye_K = torch.eye(net.num_nodes, dtype=net.dtype)
    eye_m = torch.eye(net.num_basis, dtype=net.dtype)
    a = 1.0 / net.sigma_lexical + 1.0 / net.sigma_state
    return torch.cat([
        torch.cat([a * eye_K, -theta_u * root_w_basis / net.sigma_state], dim=1),
        torch.cat([-theta_u * root_w_basis.T / net.sigma_state,
                   eye_m / net.sigma_utility + theta_u ** 2 * gram / net.sigma_state], dim=1),
    ], dim=0)


def recurrence_factors(lam, dt, tau_error, tau_state=1.0):
    """The two per-step factors of one mode of H, eigenvalue `lam`, under `infer`'s update
    order: the error units first, then the states from the updated errors (Sec. 3)."""
    alpha, beta = dt / tau_error, dt / tau_state
    trace = 2.0 - alpha - alpha * beta * lam
    det = 1.0 - alpha
    root = math.sqrt(trace * trace - 4.0 * det)
    return 0.5 * (trace + root), 0.5 * (trace - root)


def predicted_spectrum(K, m, theta_u):
    """Eq. (G1), ascending."""
    return sorted([1.0] * m + [2.0] * (K - m) + [theta_u ** 2 + 2.0] * m)


def complexity_report(net, patience=10):
    theta_star = net.theta_u
    thetas = (0.0, 1.0, 10.0, theta_star, 1.0e3)

    print("APPENDIX G: THE COMPUTATIONAL COMPLEXITY OF THE SIMULATION")
    print("  Eq. (G1): spec H = {1 (m times), 2 (K - m times), theta_u^2 + 2 (m times)} at sigma = 1,")
    print("  so the condition number kappa(H) = lambda_max / lambda_min = theta_u^2 + 2.")
    print()

    # 1. the spectrum
    print(f"  1. THE SPECTRUM OF H AGAINST EQ. (G1), at theta_u in "
          f"{{{', '.join(f'{t:g}' for t in thetas[:3])}, {theta_star:.4f} (theta*), {thetas[-1]:g}}}")
    print(f"    {'K':>5}{'m':>4}   largest |lambda_k - (G1)_k| / lambda_max    largest |`stiffest_state_rate`"
          f" - dense lambda_max| / lambda_max")
    print(f"    {'':>9}   over the five theta_u")
    worst, worst_rate = 0.0, 0.0
    for K in SPECTRUM_NODE_COUNTS:
        for m in SPECTRUM_BASIS_DEGREES:
            probe = net.respawn(num_nodes=K, basis_degree=m, mu_u=1.0)
            gap, rate_gap = 0.0, 0.0
            for t in thetas:
                eigenvalues = torch.linalg.eigvalsh(state_hessian(probe, t))
                predicted = torch.tensor(predicted_spectrum(K, m, t), dtype=probe.dtype)
                gap = max(gap, float((eigenvalues - predicted).abs().max()) / float(predicted.max()))
                top = float(eigenvalues.max())
                rate_gap = max(rate_gap, abs(probe.stiffest_state_rate(t) - top) / top)
            worst, worst_rate = max(worst, gap), max(worst_rate, rate_gap)
            print(f"    {K:>5}{m:>4}   {gap:.1e}{'':>36}{rate_gap:.1e}")
    count = len(SPECTRUM_NODE_COUNTS) * len(SPECTRUM_BASIS_DEGREES) * len(thetas)
    print(f"    largest over all {count} configurations: {worst:.1e} against Eq. (G1), "
          f"{worst_rate:.1e} for `stiffest_state_rate`")

    # the blockwise lambda_max away from Eq. (G1)'s premises: sigma != 1, and a basis that is
    # not orthonormal or not of full rank, set on probe networks for this check alone
    generator = torch.Generator().manual_seed(0)
    general_gap, general_count = 0.0, 0
    for sigmas in GENERAL_SIGMAS:
        for m in (2, 3):
            probe = net.respawn(num_nodes=51, basis_degree=m, mu_u=1.0, sigma_lexical=sigmas[0],
                                sigma_state=sigmas[1], sigma_utility=sigmas[2])
            random_basis = torch.randn(51, m, generator=generator, dtype=probe.dtype)
            deficient_basis = random_basis.clone()
            deficient_basis[:, -1] = 2.0 * deficient_basis[:, 0]
            for basis in (probe.basis, random_basis, deficient_basis):
                probe.basis = basis
                for t in thetas:
                    top = float(torch.linalg.eigvalsh(state_hessian(probe, t)).max())
                    general_gap = max(general_gap, abs(probe.stiffest_state_rate(t) - top) / top)
                    general_count += 1
    print(f"    the same for sigma (L, S, u) in {', '.join(str(s) for s in GENERAL_SIGMAS)}, m = 2, 3, and")
    print(f"    an orthonormal, a random and a rank-deficient basis: largest over {general_count} "
          f"configurations {general_gap:.1e}")
    lam_max = net.stiffest_state_rate()
    lam_min = float(torch.linalg.eigvalsh(state_hessian(net, theta_star)).min())
    phi_u_rate = 1.0 + theta_star ** 2              # Eq. (28) at sigma = 1, lambda_max(G) = 1
    print(f"    at the evaluation network's theta* = {theta_star:.4f}:")
    print(f"      lambda_max from `stiffest_state_rate` {lam_max:.4f}, theta*^2 + 2 = "
          f"{theta_star ** 2 + 2.0:.4f}, lambda_min {lam_min:.4f}")
    print(f"      kappa(H) = {lam_max / lam_min:.2f}; the stiffness ratio of Text cell 4, Eq. (28)'s "
          f"phi_u rate over the phi_S rate 2, is {phi_u_rate / 2.0:.2f}")
    print()

    # 2. the step count
    print("  2. EULER STEPS AGAINST EQ. (G2), under \"some\", theta_u FIXED as a control (the step")
    print("  count is read as a function of theta_u, which theta* does not vary), tau_epsilon and dt")
    print("  at their defaults. 'decay x 8 kappa' is the largest derivative's decay per step over the")
    print("  second half of the run, times 8 kappa(H); 'recurrence' is the same quantity predicted by")
    print("  the slow factor of `infer`'s update order at lambda_min(H) = 1 (Sec. 3).")
    print(f"    {'K':>5}{'m':>4}{'theta_u':>9}{'kappa(H)':>10}{'steps N':>10}{'N / kappa':>11}"
          f"{'decay x 8 kappa':>17}{'recurrence':>12}{'N dt / tau_phi':>16}")
    worst_factor, every_mode_real = 0.0, True
    configurations = ([(K, 2, t) for K in SPECTRUM_NODE_COUNTS for t in STEP_COUNT_THETAS]
                      + [(101, m, 10.0) for m in (1, 3)])
    for K, m, t in configurations:
        probe = net.respawn(num_nodes=K, basis_degree=m, mu_u=1.0, theta_u=t)
        kappa = t ** 2 + 2.0
        result = probe.infer("some", patience=patience)
        if not result["converged"]:
            raise RuntimeError(f"K = {K}, m = {m}, theta_u = {t:g} did not converge")
        steps = result["steps"]
        trace = [row["max_derivative"] for row in result["history"]]
        first, last = steps // 2, steps - 1
        decay = (math.log(trace[first]) - math.log(trace[last])) / (last - first)
        slow = recurrence_factors(1.0, result["dt"], result["tau_error"])[0]
        for lam in (1.0, 2.0, kappa):                                  # Eq. (G1)'s spectrum
            try:
                factors = recurrence_factors(lam, result["dt"], result["tau_error"])
            except ValueError:                                         # complex factors
                every_mode_real = False
                continue
            worst_factor = max(worst_factor, *(abs(f) for f in factors))
        print(f"    {K:>5}{m:>4}{t:>9g}{kappa:>10g}{steps:>10}{steps / kappa:>11.1f}"
              f"{decay * 8.0 * kappa:>17.4f}{-math.log(slow) * 8.0 * kappa:>12.4f}"
              f"{steps * result['dt']:>16.2f}")   # tau_phi = 1
    print(f"    every mode's two factors real: {every_mode_real}; the largest in modulus over every "
          f"eigenvalue of every row: {worst_factor:.6f}")
    print()

    # 2b. the atom count, at fixed theta_u and so fixed kappa(H)
    print(f"  2b. THE ATOM COUNT n AT FIXED theta_u = {N_LADDER_THETA:g} (a control) AND K = 101, under \"some\".")
    print("  The spectrum does not move, and neither does the largest derivative a at the start;")
    print("  the slowest mode's share a_1 does, because the lexical field sets the start's")
    print("  modal amplitudes. a_1 is read off the run: the last step's largest derivative over")
    print("  the slow factor to the power of its step. 'from a_1' is log(a_1 / tol) / -log(slow")
    print("  factor) + patience, Eq. (G2)'s count with the recurrence's own factor.")
    print(f"    {'n':>5}{'lambda_max(H)':>15}{'a':>12}{'a_1':>10}{'steps N':>10}{'from a_1':>10}")
    for n in N_LADDER:
        probe = net.respawn(num_atoms=n, theta_u=N_LADDER_THETA)
        result = probe.infer("some", patience=patience)
        if not result["converged"]:
            raise RuntimeError(f"n = {n} did not converge")
        trace = [row["max_derivative"] for row in result["history"]]
        slow = recurrence_factors(1.0, result["dt"], result["tau_error"])[0]
        last = result["steps"] - 1
        a_1 = trace[last] / slow ** last
        predicted = math.log(a_1 / result["derivative_tolerance"]) / -math.log(slow) + patience
        print(f"    {n:>5}{probe.stiffest_state_rate():>15.4f}{trace[0]:>12.4f}{a_1:>10.4f}"
              f"{result['steps']:>10}{predicted:>10.1f}")
    print()

    # 3. the wall clock
    print(f"  3. THE WALL CLOCK, which moves with the machine, at theta_u = {TIMING_THETA:g} (a control): one")
    print("  evaluation of lambda_max(H), and one Euler step, timed as the difference between a full")
    print(f"  run of `infer` and a run capped at one step, which pays the same set-up; theta_u = {TIMING_THETA:g}")
    print("  gives enough steps for the difference to stand clear of the set-up's own variation.")
    for K in TIMING_NODE_COUNTS:
        probe = net.respawn(num_nodes=K, theta_u=TIMING_THETA)
        start = time.perf_counter()
        probe.stiffest_state_rate()
        setup = time.perf_counter() - start
        start = time.perf_counter()
        probe.infer("some", record_history=False, max_steps=1)
        one_step = time.perf_counter() - start
        start = time.perf_counter()
        result = probe.infer("some", record_history=False)
        full = time.perf_counter() - start
        per_step = (full - one_step) / (result["steps"] - 1)
        print(f"cost: K = {K:>5}: lambda_max(H) {setup:.5f} s, "
              f"{result['steps']} steps at {per_step * 1e6:.1f} microseconds each")
    print()


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global evaluation_network
    evaluation_network = network
    complexity_report(evaluation_network)
