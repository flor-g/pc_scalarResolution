# A variational cut theta_A carrying exclusion: where does it settle relative to the lexical
# cuts +-theta_L?  (revision 2 Sec. 17.16, the user's three thoughts; a PROBE, not a result.)
# Loads Code Cell 1 of main.ipynb (cell index 5) unmodified; the notebook is not executed.
# Run from the project root:  .venv/bin/python agent/audits/2026-10-01-theta-A-probe/probe.py
#
# WHAT IS STIPULATED HERE AND NOWHERE IN THE PAPER. Level A is given one exclusion field
#     phi_A(zeta; theta_A) = Lambda_A * sigmoid(+-(theta_A - zeta) / w),
# "lower" excluding zeta < theta_A and "upper" excluding zeta > theta_A, and theta_A is a state.
# Two placements of phi_A in the chain are tried, because the paper leaves it unspecified:
#   P1  stacked with L, on the clamped side:   r_L = (phi_L + phi_A) - (ell_0 - phi_S)
#   P2  a top-down prediction of phi_S:        r_S = phi_S - (theta_u B phi_u - phi_A)
# Both lower the settled belief by phi_A / 2 on A's excluded region. With f = ell_0 - phi_L
# and D = f - phi_A (P1) or D = f + phi_A (P2), eliminating phi_S and phi_u (exact, the model
# is linear-Gaussian at fixed theta_A) gives
#     (I + s_u th^2 G / S) phi_u* = mu_u + s_u th B^T W D / S,          S = s_L + s_S,
#     F*(theta_A) = -||D - th B phi_u*||^2_W / (2 S) - |phi_u* - mu_u|^2 / (2 s_u).
# The script (1) checks that reduction against the notebook's own free energy, (2) sweeps
# theta_A across the grid and finds where F* is stationary, with no anchor on theta_A, and
# (3) reports the jump of dF*/dtheta_A across the lexical cut.
# theta_u is held at 0 (the tempered control) or at the base network's learned theta_u*:
# theta_u is slow (across trials), theta_A fast (within the trial).
import json, io, contextlib, math, torch

_nb = json.load(open("main.ipynb"))
g = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile("".join(_nb["cells"][5]["source"]), "cell1", "exec"), g)
Net = g["LexicalPredictiveCodingNetwork"]; beta = g["beta_world_prior"]
gauss = g["gaussian_world_prior"]

K, Z, N_ATOMS, WIDTH = 601, 6.0, 10, 0.05
PRIORS = [("N(0,1)", gauss(0.0, 1.0)), ("Beta(1,1)", beta(1.0, 1.0)), ("Beta(64,1)", beta(64.0, 1.0))]
SWEEP = [round(-5.5 + 0.01 * i, 2) for i in range(1101)]


def phi_A(net, theta_A, lam_A, side):
    sign = 1.0 if side == "lower" else -1.0
    return lam_A * torch.sigmoid(sign * (theta_A - net.zeta) / WIDTH)


def reduced(net, utterance, theta_u, a_field, placement):
    """phi_S*, phi_u*, F* at one theta_A."""
    S = net.sigma_lexical + net.sigma_state
    f = net.base_log_prior - net.lexical_field(utterance)
    D = f - a_field if placement == "P1" else f + a_field
    gram = net.basis.T @ (net.weights[:, None] * net.basis)
    eye = torch.eye(net.num_basis, dtype=net.dtype)
    phi_u = torch.linalg.solve(eye + net.sigma_utility * theta_u ** 2 * gram / S,
                               net.mu_u + net.sigma_utility * theta_u * net.project(D) / S)
    top = theta_u * torch.mv(net.basis, phi_u)
    a1, a2 = (a_field, 0.0 * a_field) if placement == "P1" else (0.0 * a_field, a_field)
    phi_S = (net.sigma_state * (f - a1) + net.sigma_lexical * (top - a2)) / S
    F = (-net.squared_norm(D - top) / (2.0 * S)
         - net.dot(phi_u - net.mu_u, phi_u - net.mu_u) / (2.0 * net.sigma_utility))
    return phi_S, phi_u, float(F), a1, a2


def direct_F(net, utterance, theta_u, phi_S, phi_u, a1, a2):
    """The three residual terms written out, not reduced."""
    r_L = net.lexical_field(utterance) + a1 - (net.base_log_prior - phi_S)
    r_S = phi_S - (theta_u * torch.mv(net.basis, phi_u) - a2)
    r_u = phi_u - net.mu_u
    return float(-0.5 * net.squared_norm(r_L) / net.sigma_lexical
                 - 0.5 * net.squared_norm(r_S) / net.sigma_state
                 - 0.5 * net.dot(r_u, r_u) / net.sigma_utility)


def landscape(net, utterance, theta_u, lam_A, side, placement):
    return [reduced(net, utterance, theta_u, phi_A(net, t, lam_A, side), placement)[2]
            for t in SWEEP]


def stationary(F):
    """Interior maxima of F* on the sweep, and which way F* runs at the two ends."""
    d = [F[i + 1] - F[i] for i in range(len(F) - 1)]
    maxima = [SWEEP[i + 1] for i in range(len(d) - 1) if d[i] > 0 and d[i + 1] <= 0]
    left = "falls" if d[0] < 0 else "rises"      # as theta_A increases from the left edge
    right = "rises" if d[-1] > 0 else "falls"
    return maxima, left, right, d


def slope(d, at):
    """dF*/dtheta_A at a sweep value, central over 0.2 to clear the soft cut's width."""
    i = SWEEP.index(round(at, 2))
    return sum(d[i - 10:i + 10]) / 0.2


print("=" * 100)
print("1. CHECKS")
print("=" * 100)
net = Net(num_nodes=K, grid_half_width=Z, num_atoms=N_ATOMS, lexical_strength=8.0)
tL = net.theta_L
print(f"  grid K = {K}, Z = {Z}; n = {N_ATOMS}, theta_L = {tL:.4f}; soft-cut width w = {WIDTH}")
zero = 0.0 * net.zeta
worst = 0.0
for y in ("some", "all"):
    for th in (0.0, net.learned_theta_u()):
        s_ref, u_ref = net.closed_form_fixed_point(y, theta_u=th)
        s, u, F, a1, a2 = reduced(net, y, th, zero, "P1")
        worst = max(worst, float((s - s_ref).abs().max()), float((u - u_ref).abs().max()),
                    abs(F - float(net.free_energy(s_ref, u_ref, net.lexical_field(y), theta_u=th))))
print(f"  with phi_A = 0, the reduction against `closed_form_fixed_point` and `free_energy`: {worst:.1e}")
worst = 0.0
for placement in ("P1", "P2"):
    for th in (0.0, net.learned_theta_u()):
        a = phi_A(net, -1.0, 8.0, "lower")
        s, u, F, a1, a2 = reduced(net, "some", th, a, placement)
        worst = max(worst, abs(F - direct_F(net, "some", th, s, u, a1, a2)))
        for eps in (1e-4,):                      # stationarity: no direction improves F
            for dv in (torch.randn_like(s) * eps,):
                worst_dir = direct_F(net, "some", th, s + dv, u, a1, a2) - F
                assert worst_dir <= 1e-9, worst_dir
print(f"  with phi_A on, the reduced F* against the three residual terms written out: {worst:.1e}")
print("  a random perturbation of phi_S* never raises F (the fixed point is the maximum)")

print()
print("=" * 100)
print("2. WHERE theta_A SETTLES, with no anchor on theta_A. 'maxima' are the interior maxima of")
print("   F*(theta_A); 'edges' says whether F* rises or falls as theta_A increases at the left and")
print("   right ends of the sweep [-5.5, 5.5]. The lexical cut in play is -theta_L for 'some'")
print("   (L excludes zeta <= -theta_L) and +theta_L for 'all' (L excludes zeta < +theta_L).")
print("=" * 100)
CASES = [("some", "lower", "A excludes below theta_A (the zero-end cut)"),
         ("some", "upper", "A excludes above theta_A (the strengthening cut)"),
         ("all", "lower", "A excludes below theta_A (the cut of an entry true at the top)")]
for utterance, side, gloss in CASES:
    cut = -tL if utterance == "some" else tL
    print(f"\n  utterance '{utterance}', {side} cut: {gloss}; lexical cut at {cut:+.3f}")
    print(f"    {'placement':<10}{'prior':<12}{'Lambda':>7}{'Lam_A':>7}{'theta_u':>10}   "
          f"{'maxima of F*':<26}{'edges (left, right)':<22}{'slope below/above the cut':<26}")
    for placement in ("P1", "P2"):
        for name, prior in PRIORS:
            for lam in (8.0, 512.0):
                base = Net(num_nodes=K, grid_half_width=Z, num_atoms=N_ATOMS,
                           base_prior=prior, lexical_strength=lam)
                for th_label, th in (("0", 0.0), ("learned", base.learned_theta_u())):
                    for lam_A in (4.0, 16.0):
                        F = landscape(base, utterance, th, lam_A, side, placement)
                        maxima, left, right, d = stationary(F)
                        m = ", ".join(f"{x:+.2f}" for x in maxima) if maxima else "none"
                        th_show = "0" if th == 0.0 else f"{th:.1f}"
                        print(f"    {placement:<10}{name:<12}{lam:>7.0f}{lam_A:>7.0f}{th_show:>10}   "
                              f"{m:<26}{left + ', ' + right:<22}"
                              f"{slope(d, round(cut - 0.3, 2)):>+10.2f} /{slope(d, round(cut + 0.3, 2)):>+10.2f}")

print()
print("=" * 100)
print("3. THE SHARP-CUT FORMULA at theta_u = 0, against the sweep. For a lower cut,")
print("     dF*/dtheta_A = -Lam_A (Lam_A - 2 f(theta_A)) / (2 S)   under P1 (always negative where f < 0),")
print("     dF*/dtheta_A = -Lam_A (Lam_A + 2 f(theta_A)) / (2 S)   under P2 (positive where f < -Lam_A / 2),")
print("   f = ell_0 - phi_L. Under P2 the cut therefore rests where f rises through -Lam_A / 2:")
print("   at the lexical cut if ell_0 there is already above -Lam_A / 2, above it otherwise.")
print("=" * 100)
base = Net(num_nodes=K, grid_half_width=Z, num_atoms=N_ATOMS, lexical_strength=512.0)
S = base.sigma_lexical + base.sigma_state
ell = base.base_log_prior
i_cut = int(torch.argmin((base.zeta + tL).abs()))
print(f"  N(0,1), 'some', Lambda = 512: ell_0 at the lexical cut -theta_L is {float(ell[i_cut]):+.3f}")
print(f"    {'Lam_A':>6}{'-Lam_A/2':>10}{'predicted rest':>16}{'sweep maximum (P2)':>20}"
      f"{'slope at -1 (P1): formula / sweep':>36}")
for lam_A in (2.0, 4.0, 8.0, 12.0, 16.0):
    level = -lam_A / 2.0
    above = [float(z) for z, e in zip(base.zeta, ell) if float(z) > -tL and float(e) >= level]
    predicted = min(above) if float(ell[i_cut + 1]) < level else -tL
    F2 = landscape(base, "some", 0.0, lam_A, "lower", "P2")
    maxima, _, _, _ = stationary(F2)
    F1 = landscape(base, "some", 0.0, lam_A, "lower", "P1")
    _, _, _, d1 = stationary(F1)
    i1 = int(torch.argmin((base.zeta + 1.0).abs()))
    formula = -lam_A * (lam_A - 2.0 * float(ell[i1])) / (2.0 * S)
    shown = ", ".join(f"{x:+.2f}" for x in maxima) if maxima else "none"
    print(f"    {lam_A:>6.0f}{level:>10.1f}{predicted:>16.2f}{shown:>20}"
          f"{formula:>22.3f} /{slope(d1, -1.0):>10.3f}")
print(f"  the jump of the slope across the lexical cut, Lambda * Lam_A / S, at Lambda = 512, Lam_A = 4:"
      f" formula {512.0 * 4.0 / S:.1f}")
F1 = landscape(base, "some", 0.0, 4.0, "lower", "P1"); _, _, _, d1 = stationary(F1)
F2 = landscape(base, "some", 0.0, 4.0, "lower", "P2"); _, _, _, d2 = stationary(F2)
c = round(-tL, 2)
print(f"    sweep, P1: slope below {slope(d1, round(c - 0.3, 2)):+.1f}, above {slope(d1, round(c + 0.3, 2)):+.1f};"
      f"  P2: below {slope(d2, round(c - 0.3, 2)):+.1f}, above {slope(d2, round(c + 0.3, 2)):+.1f}")

print()
print("=" * 100)
print("4. TWO FURTHER CHECKS, P2, lower cut, 'some', N(0,1), theta_u = 0.")
print("=" * 100)
print("  (a) The resting point at Lambda = 512, Lam_A = 16 against the soft cut's width w.")
print("      The sharp-cut prediction is the lexical cut, -theta_L = %.3f." % (-tL))
for width, nodes in ((0.10, 601), (0.05, 601), (0.02, 1201), (0.01, 2401)):
    WIDTH = width
    fine = Net(num_nodes=nodes, grid_half_width=Z, num_atoms=N_ATOMS, lexical_strength=512.0)
    maxima, _, _, _ = stationary(landscape(fine, "some", 0.0, 16.0, "lower", "P2"))
    print(f"      w = {width:.2f} (K = {nodes}): rests at " + ", ".join(f"{x:+.2f}" for x in maxima))
WIDTH = 0.05
print("  (b) Weak lexical strength, Lam_A = 16. Inside L's region f = ell_0 - Lambda, so the cut is")
print("      driven out only while ell_0 - Lambda < -Lam_A / 2 there. Sharp-cut prediction of the")
print("      resting point: where ell_0 - Lambda (below the cut) or ell_0 (above it) rises through -8.")
for lam in (0.5, 1.0, 2.0, 4.0, 8.0, 512.0):
    weak = Net(num_nodes=K, grid_half_width=Z, num_atoms=N_ATOMS, lexical_strength=lam)
    f = weak.base_log_prior - weak.lexical_field("some")
    crossing = [float(z) for z, v in zip(weak.zeta, f) if float(v) >= -8.0]
    maxima, left, right, _ = stationary(landscape(weak, "some", 0.0, 16.0, "lower", "P2"))
    shown = ", ".join(f"{x:+.2f}" for x in maxima) if maxima else "none"
    where = "BELOW the lexical cut" if maxima and maxima[0] < -tL - 0.1 else "at or above it"
    print(f"      Lambda = {lam:>5.1f}: predicted {min(crossing):+.2f}; sweep maximum {shown}  ({where})")
