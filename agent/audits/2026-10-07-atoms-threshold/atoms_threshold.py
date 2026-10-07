# Where, as the number of atoms n grows, the mode position criterion under "some" first holds.
# Loads Code Cell 1 of main.ipynb (cell index 5) unmodified and uses its closed form. The notebook
# is not executed. Run from the repository root:
#   .venv/bin/python agent/audits/2026-10-07-atoms-threshold/atoms_threshold.py
import json, io, contextlib, math, torch
nb = json.load(open("main.ipynb"))
g = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile("".join(nb["cells"][5]["source"]), "cell1", "exec"), g)
Net = g["LexicalPredictiveCodingNetwork"]; beta = g["beta_world_prior"]; excl = g["exclusion_indicator"]
PRIORS = {"N(0,1)": g["gaussian_world_prior"](0.0, 1.0), "Beta(1,1)": g["uniform_world_prior"](),
          "Beta(1,3)": beta(1.0, 3.0), "Beta(3,1)": beta(3.0, 1.0), "Beta(64,1)": beta(64.0, 1.0)}
sig = lambda x: 1.0 / (1.0 + math.exp(-x))

def row(n, lam, prior, K=101, Z=6.0):
    net = Net(num_nodes=K, grid_half_width=Z, base_prior=prior, lexical_strength=lam, num_atoms=n)
    z, tl, w = net.zeta, net.theta_L, net.weights
    inside = z >= tl
    phi = net.closed_form_fixed_point("some")[0]
    lit = net.literal_fixed_point("some")
    k, kl = int(torch.argmax(phi)), int(torch.argmax(lit))
    leaks = {}
    for y in ("no", "all"):
        b = net.read_out(net.closed_form_fixed_point(y)[0])
        leaks[y] = float((w * b * excl(y, z, tl)).sum())
    hold = max(leaks.values()) < 0.5
    q = net.read_out(phi)
    return dict(theta_L=float(tl), s_cut=sig(float(tl)), hold=hold, lit_out=bool(z[kl] < tl),
                out=bool(z[k] < tl), mode_s=sig(float(z[k])), mass=float((w * q * inside).sum()),
                theta_u=float(net.theta_u))

LADDER = list(range(2, 13)) + [15, 20]
for lam in (512.0, 128.0, 32.0, 8.0):
    for K in ((101, 401) if lam == 512.0 else (101,)):
        print(f"\nLambda = {lam:g}, Z = 6, K = {K}.  Per cell: mode position met (Y/n), '*' where an entry does not hold,")
        print("  and in brackets the literal listener's mode position (Y/n).")
        print(f"  {'n':>3} {'theta_L':>7} {'cell of all from s':>18} " + " ".join(f"{name:>11}" for name in PRIORS))
        for n in LADDER:
            cells = []
            for name, pr in PRIORS.items():
                r = row(n, lam, pr, K=K)
                cells.append(f"{'Y' if r['out'] else 'n'}{'' if r['hold'] else '*'}[{'Y' if r['lit_out'] else 'n'}]".rjust(11))
            print(f"  {n:>3} {r['theta_L']:>7.4f} {r['s_cut']:>18.4f} " + " ".join(cells))

print("\nDetail at Lambda = 512, K = 101, N(0,1): settled mode (s), mass on the cell of all, theta_u*")
for n in LADDER:
    r = row(n, 512.0, PRIORS["N(0,1)"])
    print(f"  n={n:>3}  mode s={r['mode_s']:.4f}  cell from s={r['s_cut']:.4f}  P(all|some)={r['mass']:.4f}  theta_u*={r['theta_u']:.1f}")

print("\nHalf-width: Lambda = 512, K at the spacing of Z = 6 (0.12), N(0,1) and Beta(64,1): least n at which the mode position criterion is met")
for Z, K in ((5.0, 84), (6.0, 101), (7.0, 118), (8.0, 134)):
    for name in ("N(0,1)", "Beta(1,1)", "Beta(64,1)"):
        first = next((n for n in range(2, 60) if math.log(2 * n - 1) < Z and row(n, 512.0, PRIORS[name], K=K, Z=Z)["out"]), None)
        runs = [n for n in range(2, 40) if math.log(2 * n - 1) < Z and row(n, 512.0, PRIORS[name], K=K, Z=Z)["out"]]
        print(f"  Z={Z:g} K={K} {name:>10}: least n = {first}; met at n in 2..39: {runs[:12]}{'...' if len(runs) > 12 else ''}")
