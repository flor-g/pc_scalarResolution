"""Code cell B: the numbers Appendix B quotes (docs/appb_gain.md).

Run: python -m pcsr run appb
"""

# === Code Cell B: the numbers Appendix B quotes. EVALUATION ===
#
# Everything is in closed form (Eqs. 15-16, exact by Sec. 8.6). Numbers Appendix B
# attributes to another cell are printed there and not repeated: the learning probe's
# first gradient and endpoint, Part A's bisection gap and margin, and Code Cell 4's range
# of theta_u* over the plane.

import math
import numpy as np
from pcsr.grid import UTTERANCES
from pcsr.priors import BASE_WORLD_PRIORS


def equilibrium_gradient(net, theta_u, utterances=UTTERANCES):
    """dF~/dtheta_u of Eq. (20) at the equilibrium of Eqs. (15)-(16), averaged over `utterances`."""
    total = 0.0
    for y in utterances:
        phi_S, phi_u = net.closed_form_fixed_point(y, theta_u=theta_u)
        _, r_state, _ = net.residuals(phi_S, phi_u, net.lexical_field(y), theta_u=theta_u)
        total += float(net.dot(phi_u, net.project(r_state / net.sigma_state)))
    return total / len(utterances)


def stationary_maximizer(net, couplings):
    """The maximizing root of Eq. (B2), summed over `couplings` as in Eq. (B3), with G = I."""
    total_sigma = net.sigma_lexical + net.sigma_state
    total = sum(couplings)
    a = net.sigma_utility * float(net.dot(net.mu_u, total))
    b = (len(couplings) * total_sigma * float(net.dot(net.mu_u, net.mu_u))
         - net.sigma_utility * sum(float(net.dot(c, c)) for c in couplings))
    c0 = -total_sigma * a / net.sigma_utility
    q = -0.5 * (b + math.copysign(math.sqrt(b * b - 4.0 * a * c0), b))
    roots = (q / a, c0 / q)
    return roots[0] if (roots[0] > 0) == (a > 0) else roots[1]


def appendix_b_report(net):
    couplings = {y: net.project(net.base_log_prior - net.lexical_field(y)) for y in UTTERANCES}
    total = sum(couplings.values())
    print("APPENDIX B: THE COUPLINGS c_y = B^T W (ell_0 - phi_L)")
    for y, c in couplings.items():
        print(f"  {y:<5} c = [{float(c[0]):+.5f}, {float(c[1]):+.5f}]   "
              f"<mu_u, c> = {float(net.dot(net.mu_u, c)):+.4f}")
    print(f"  sum   c = [{float(total[0]):+.5f}, {float(total[1]):+.5f}]   "
          f"<mu_u, c> = {float(net.dot(net.mu_u, total)):+.4f}")
    print(f"  theta_u* = {net.theta_u:.4f}; dF~/dtheta_u there = "
          f"{equilibrium_gradient(net, net.theta_u):.1e}")
    print()

    print("  THE SIGN OF theta_u*, against the signs with which ell_0 and phi_L enter c_y")
    model = stationary_maximizer(net, list(couplings.values()))
    for label, prior_sign, lexical_sign in (
            ("ell_0 - phi_L  (Eq. 9, the model)", 1.0, -1.0),
            ("-ell_0 + phi_L (both signs reversed)", -1.0, 1.0),
            ("-ell_0 - phi_L (ell_0's sign reversed)", -1.0, -1.0),
            ("ell_0 + phi_L  (phi_L's sign reversed)", 1.0, 1.0)):
        variant = [net.project(prior_sign * net.base_log_prior + lexical_sign * net.lexical_field(y))
                   for y in UTTERANCES]
        print(f"    {label:<40} sum <mu_u, c> = {float(net.dot(net.mu_u, sum(variant))):+8.3f}   "
              f"maximizer {stationary_maximizer(net, variant):+.4f}")
    print(f"    (the model's row matches the network's theta_u* to {abs(model - net.theta_u):.1e})")
    print("  Bogacz's Eq. (25) model at u = 2: theta* = u / v_p = "
          + ", ".join(f"{2.0 / v_p:.3f} at v_p = {v_p:g}" for v_p in (3.0, 1.0))
          + "; no maximizer at v_p = 0")
    print()

    print("  EXACT SOLVABILITY AT theta_u*")
    cosines, residual_norms, energies = [], [], []
    for y in UTTERANCES:
        c = couplings[y]
        cosines.append(float(net.dot(net.mu_u, c) / (np.linalg.norm(net.mu_u) * np.linalg.norm(c))))
        phi_S, phi_u = net.closed_form_fixed_point(y)
        residual_norms.append(float(net.squared_norm(phi_S - net.predict_state(phi_u))) ** 0.5)
        energies.append(float(net.free_energy(phi_S, phi_u, net.lexical_field(y))))
    print("    cos(mu_u, c_y) = " + ", ".join(f"{v:+.3f}" for v in cosines)
          + "   (no, some, all)")
    print("    ||r_S|| = " + ", ".join(f"{v:.2f}" for v in residual_norms)
          + f";  F~(theta_u*) = {sum(energies) / len(energies):.3f} (mean over the three)")
    print("    largest ||c_a - c_b|| = "
          f"{max(float(np.linalg.norm(couplings[a] - couplings[b])) for a in UTTERANCES for b in UTTERANCES):.2f}")
    print()

    print("  ALTERNATIVE SPACES")
    gram = net.basis.T @ (net.weights[:, None] * net.basis)
    total_sigma = net.sigma_lexical + net.sigma_state
    rebuilt = 0.0
    for y in UTTERANCES:
        _, phi_u = net.closed_form_fixed_point(y)
        alone = np.linalg.solve(
            np.eye(net.num_basis, dtype=net.dtype)
            + net.sigma_utility * net.theta_u ** 2 * gram / total_sigma,
            net.mu_u + net.sigma_utility * net.theta_u * couplings[y] / total_sigma)
        rebuilt = max(rebuilt, float(np.abs(phi_u - alone).max()))
    print(f"    phi_u* rebuilt from c_y alone agrees with the fixed point to {rebuilt:.1e}")
    print("    theta_u* by exposure:")
    for exposure in (["no"], ["some"], ["all"], ["no", "some"], ["no", "all"],
                     ["some", "all"], list(UTTERANCES)):
        print(f"      {', '.join(exposure):<16}{net.learned_theta_u(exposure):>10.4f}")
    print()


def batching_report(net, *, tau_theta=20.0, tau_state=1.00, cycles=400000):
    """Appendix B, Locality: the batched update against one local update per presentation.

    The batched flow is `learn_theta_u`'s, theta_u += (tau_state / tau_theta) times the
    gradient averaged over the three utterances. The per-presentation flow takes one
    update of a third of that size after each utterance in turn, so a cycle of three
    carries the same total step. Both read the gradient at the closed-form equilibrium,
    in the reduced form Eq. (20) takes there, phi_u* . (c_y - theta_u G phi_u*) / S."""
    gram = net.basis.T @ (net.weights[:, None] * net.basis)
    if float(np.abs(gram - np.eye(net.num_basis, dtype=net.dtype)).max()) > 1e-10:
        raise NotImplementedError("the reduced gradient below assumes B^T W B = I")
    total_sigma = net.sigma_lexical + net.sigma_state
    mu = [float(v) for v in net.mu_u]
    coupling = {y: [float(v) for v in net.project(net.base_log_prior - net.lexical_field(y))]
                for y in UTTERANCES}

    def gradient(y, theta):
        c = coupling[y]
        denominator = 1.0 + net.sigma_utility * theta * theta / total_sigma
        phi_u = [(mu[j] + net.sigma_utility * theta * c[j] / total_sigma) / denominator
                 for j in range(len(mu))]
        return sum(phi_u[j] * (c[j] - theta * phi_u[j]) for j in range(len(mu))) / total_sigma

    check = max(abs(sum(gradient(y, theta) for y in UTTERANCES) / len(UTTERANCES)
                    - equilibrium_gradient(net, theta)) for theta in (-1.0, -10.0, net.theta_u))
    rate = tau_state / tau_theta
    batched = local = 0.0
    marks = (10, 100, 1000, 10000, 100000, cycles)
    print("  BATCHED AGAINST PER-PRESENTATION UPDATES OF Eq. (20), from theta_u(0) = 0")
    print(f"    (reduced gradient checked against the fixed point to {check:.1e}; "
          f"tau_theta = {tau_theta:g})")
    print(f"    {'cycles':>8}{'batched':>12}{'per-presentation':>18}{'gap':>10}")
    for cycle in range(1, cycles + 1):
        batched += rate * sum(gradient(y, batched) for y in UTTERANCES) / len(UTTERANCES)
        for y in UTTERANCES:
            local += (rate / len(UTTERANCES)) * gradient(y, local)
        if cycle in marks:
            print(f"    {cycle:>8}{batched:>12.4f}{local:>18.4f}{abs(batched - local):>10.1e}")
    print(f"    theta_u* = {net.theta_u:.4f}: the batched flow ends {abs(batched - net.theta_u):.1e} "
          f"from it and the per-presentation flow {abs(local - net.theta_u):.1e}")
    print()


def degenerate_ray_report(net, priors=None, atom_ladder=(8, 9, 10, 11, 12, 15),
                          magnitudes=(1.0e2, 1.0e3, 1.0e4, 1.0e5, 1.0e6)):
    """Appendix B: how near the ray <mu_u, sum_y c_y> = 0 this notebook's own rows come,
    and what happens to the readings when theta_u* passes through it.

    The standing requirement above is stated at the default configuration, where the
    coupling is -40.9119. That is the best case, not a general margin: the coupling is a
    function of ell_0 and of theta_L, so it moves with the base world prior and with n while
    mu_u stays at its stipulated value, and this block prints how close the rows the
    evaluation actually runs come to zero.

    Nothing here is a hazard, and the last two parts are why. The two roots of Eq. (B2)
    have the constant product -S / sigma_u, so a large theta_u* means the OTHER root is
    near zero and the maximizer is about to change sign through infinity; but phi_S*
    converges to a single limit as |theta_u| -> inf, approached from both signs, so the
    readings pass through the ray continuously. Reported, not interpreted (B10).
    """
    if priors is None:
        priors = BASE_WORLD_PRIORS
    upper = lambda p: (p.zeta > p.theta_L).astype(p.dtype)

    def coupling(p):
        return float(p.dot(p.mu_u, sum(p.project(p.base_log_prior - p.lexical_field(y))
                                       for y in UTTERANCES)))

    def q_readings(p):
        w, up = p.weights, upper(p)
        mass = lambda f: float((w * p.read_out(f) * up).sum())
        position = mass(p.closed_form_fixed_point("some")[0])
        return position - mass(p.literal_fixed_point("some")), position

    print("APPENDIX B: THE RAY <mu_u, sum_y c_y> = 0, AND theta_u* PASSING THROUGH IT")
    print("  Eq. (B2)'s two roots have the product -S / sigma_u, a constant, so theta_u* and the")
    print("  other stationary point are reciprocal up to that factor: theta_u* is large exactly")
    print("  where the coupling is small, and changes sign with it.")
    print(f"    {'ell_0':<14}{'<mu_u,sum c>':>14}{'theta_u*':>13}{'theta_min':>13}"
          f"{'product':>10}{'-S/sigma_u':>12}")
    for name, prior in priors.items():
        probe = net.respawn(num_atoms=10, lexical_strength=8.0, base_prior=prior)
        top, bottom = probe.theta_u_stationary_points()
        print(f"    {name:<14}{coupling(probe):>+14.4f}{top:>13.4f}{bottom:>13.6f}"
              f"{top * bottom:>10.5f}"
              f"{-(probe.sigma_lexical + probe.sigma_state) / probe.sigma_utility:>12.5f}")
    print("  So the -40.9119 the appendix quotes is the DEFAULT base world prior's margin, not a bound:")
    print("  at n = 10 and Lambda = 8 the flat base world prior's coupling is three orders of magnitude")
    print("  smaller and of the opposite sign, and that row is one Code Cell 2 prints.")
    print()

    print("  THE RAY IS CROSSED BY VARYING n ALONE, with mu_u at its stipulated value.")
    print("  Under the flat base world prior at Lambda = 8 the coupling changes sign between two rungs, so")
    print("  theta_u* diverges between them. The mass criteria are printed beside it:")
    print(f"    {'n':>4}{'theta_L':>9}{'<mu_u,sum c>':>14}{'theta_u*':>12}{'shift':>12}"
          f"{'P(all)':>10}   {'mass shift':>11}{'mass position':>14}")
    for atoms in atom_ladder:
        probe = net.respawn(num_atoms=atoms, lexical_strength=8.0, base_prior=priors["flat"])
        shift, position = q_readings(probe)
        print(f"    {atoms:>4}{probe.theta_L:>9.4f}{coupling(probe):>+14.4e}"
              f"{float(probe.theta_u):>12.2f}{shift:>+12.4e}{position:>10.4f}   "
              f"{('met' if shift < 0.0 else 'no'):>9}"
              f"{('met' if position < 0.5 else 'no'):>12}")
    print("  theta_u* changes sign across the ray while both q readings vary monotonically and")
    print("  neither criterion changes status. The next block is why.")
    print()

    print("  WHY THE READINGS DO NOT FEEL IT: phi_S* HAS ONE LIMIT AS |theta_u| -> inf,")
    print("  REACHED FROM BOTH SIGNS. Under the flat base world prior at Lambda = 8, for \"some\":")
    probe = net.respawn(num_atoms=10, lexical_strength=8.0,
                        base_prior=priors["flat"], theta_u=1.0)
    print(f"    {'|theta_u|':>11}{'max|phi_S*(+) - phi_S*(-)|':>28}{'mode zeta (+)':>15}"
          f"{'mode zeta (-)':>15}")
    for size in magnitudes:
        plus = probe.closed_form_fixed_point("some", theta_u=+size)[0]
        minus = probe.closed_form_fixed_point("some", theta_u=-size)[0]
        print(f"    {size:>11.0e}{float(np.abs(plus - minus).max()):>28.3e}"
              f"{float(probe.zeta[int(np.argmax(plus))]):>15.3f}"
              f"{float(probe.zeta[int(np.argmax(minus))]):>15.3f}")
    print("    The gap falls like 1/|theta_u|, so the two branches meet in one limit field and")
    print("    the ray is a pole of theta_u* and not of anything the evaluation reads off.")
    print("    Eq. (B2) still REQUIRES the coupling to be nonzero: exactly on the ray there is")
    print("    no interior maximizer to report, which is what the constructor refuses.")
    print()


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global evaluation_network
    evaluation_network = network
    appendix_b_report(evaluation_network)
    degenerate_ray_report(evaluation_network)
    batching_report(evaluation_network)
