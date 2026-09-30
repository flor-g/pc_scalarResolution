# What moves the settled mode under "some" when the grid half-width Z widens (revision 2 Q54).
# Loads Code Cell 1 of main.ipynb (cell index 5) unmodified; the notebook is not executed.
# Run from the project root:  .venv/bin/python agent/audits/2026-09-30-z-mechanism/zmech.py
#
# At Z, spacing held at 0.12 (K = 84, 101, 118, 134, 168 for Z = 5, 6, 7, 8, 10), each
# configuration's settled field under "some" is read five ways:
#   M0  the model: theta_u*(Z) learned at Z                          (Eqs. 15-16, B2)
#   M1  theta_u held at theta_u*(6), everything else at Z            -> isolates theta_u's growth
#   M2  the large-gain limit at Z, (l - pL)/2 + (1/2) B_Z B_Z^T W (l - pL)   (Eq. 24; no theta_u)
#   M3  the Z = 6 utility field, same basis polynomials and same coefficients, extended onto
#       the wider grid and added to the tempered control at Z       -> nothing re-projected
#   M3b the Z = 6 basis polynomials, not re-orthonormalized, with the limit's projection
#       recomputed over the wider grid (general Gram, G != I)       -> the tails enter, basis kept
# M3 -> M3b isolates the wider domain entering the projection; M3b -> M2 the basis's
# re-orthonormalization. The tempered control's mode is that of ell_0 at every Z.
import json, io, contextlib, torch

_nb = json.load(open("main.ipynb"))
g = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile("".join(_nb["cells"][5]["source"]), "cell1", "exec"), g)
Net = g["LexicalPredictiveCodingNetwork"]; beta = g["beta_world_prior"]; excl = g["exclusion_indicator"]
PRIORS = dict(g["BASE_WORLD_PRIORS"]); PRIORS["Beta(64,1)"] = beta(64.0, 1.0)
LADDER = [(5, 84), (6, 101), (7, 118), (8, 134), (10, 168)]
sig = lambda z: float(torch.sigmoid(torch.tensor(z)))


def net_at(prior, lam, Z, K, **kw):
    return Net(num_nodes=K, grid_half_width=float(Z), base_prior=prior, lexical_strength=lam, **kw)


def mode(net, phi):
    k = int(torch.argmax(phi)); z = float(net.zeta[k])
    return sig(z), z < net.theta_L, k == len(net.zeta) - 1


def poly_basis(zeta, weights):
    """Gram-Schmidt of 1, zeta, zeta^2 under W; returns the two kept columns as
    (coefficients on (1, zeta, zeta^2)) so they can be evaluated on another grid."""
    raw = [torch.ones_like(zeta), zeta, zeta ** 2]
    coef = [torch.tensor([1.0, 0, 0], dtype=zeta.dtype), torch.tensor([0, 1.0, 0], dtype=zeta.dtype),
            torch.tensor([0, 0, 1.0], dtype=zeta.dtype)]
    ortho, ortho_c = [], []
    for v, c in zip(raw, coef):
        for p, pc in zip(ortho, ortho_c):
            a = torch.sum(weights * v * p); v = v - a * p; c = c - a * pc
        n = torch.sqrt(torch.sum(weights * v * v)); ortho.append(v / n); ortho_c.append(c / n)
    return ortho_c[1:]


def evaluate(cs, zeta):
    return torch.stack([c[0] + c[1] * zeta + c[2] * zeta ** 2 for c in cs], dim=1)


def five_readings(prior, lam):
    ref = net_at(prior, lam, 6, 101)
    theta6 = ref.theta_u
    lit6 = ref.base_log_prior - ref.lexical_field("some")
    cs6 = poly_basis(ref.zeta, ref.weights)
    B6 = evaluate(cs6, ref.zeta)
    k6 = B6.T @ (ref.weights * lit6)                           # Z = 6 limit coefficients (c, G = I)
    rows = []
    for Z, K in LADDER:
        net = net_at(prior, lam, Z, K)
        lit = net.base_log_prior - net.lexical_field("some")
        temp = lit / 2
        m0 = mode(net, net.closed_form_fixed_point("some")[0])
        n1 = net_at(prior, lam, Z, K, theta_u=theta6)
        m1 = mode(n1, n1.closed_form_fixed_point("some")[0])
        B = net.basis
        m2 = mode(net, temp + 0.5 * B @ (B.T @ (net.weights * lit)))
        Bf = evaluate(cs6, net.zeta)
        m3 = mode(net, temp + 0.5 * Bf @ k6)
        G = Bf.T @ (net.weights[:, None] * Bf)
        m3b = mode(net, temp + 0.5 * Bf @ torch.linalg.solve(G, Bf.T @ (net.weights * lit)))
        kZ = B.T @ (net.weights * lit)
        rows.append((Z, net.theta_u, theta6, m0, m1, m2, m3, m3b, kZ))
    return rows


def fmt(m):
    s, outside, edge = m
    return f"{s:.4f}{'o' if outside else 'I'}{'E' if edge else ' '}"


print("mode s under 'some'; o = outside the cell of all (criterion met), I = inside, E = on the grid's last node")
print("theta_u*(Z) is the learned value; M1 holds theta_u at theta_u*(6). k = B_Z^T W (l - pL), tilt and width.")
for name, prior in PRIORS.items():
    print(f"\n{name}, Lambda = 512")
    print(f"   Z   theta_u*(Z)     M0 model    M1 theta6    M2 limit   M3 Z=6 fld  M3b frozen B     k tilt    k width")
    for Z, th, th6, m0, m1, m2, m3, m3b, kZ in five_readings(prior, 512.0):
        print(f"{Z:>4} {th:>12.2f}   {fmt(m0):>10}  {fmt(m1):>10}  {fmt(m2):>10}  {fmt(m3):>10}  {fmt(m3b):>10} {float(kZ[0]):>10.2f} {float(kZ[1]):>10.2f}")

# The plane's domain (the entry for "no" holding), counted per reading.
alphas = [2.0 ** i for i in range(11)]; lams = [2.0 ** i for i in range(1, 12)]
counts = {Z: [0] * 6 for Z, _ in LADDER}
for a in alphas:
    for l in lams:
        prior = beta(a, 1.0)
        try:
            rows = five_readings(prior, l)
        except Exception as e:
            continue
        for (Z, th, th6, m0, m1, m2, m3, m3b, kZ), (_, K) in zip(rows, LADDER):
            net = net_at(prior, l, Z, K)
            b = net.read_out(net.closed_form_fixed_point("no")[0])
            if float((net.weights * b * excl("no", net.zeta, net.theta_L)).sum()) >= 0.5:
                continue
            c = counts[Z]; c[0] += 1
            for i, m in enumerate((m0, m1, m2, m3, m3b)):
                c[i + 1] += m[1]
print("\nThe Beta(alpha,1) plane, cells where the entry for 'no' holds at that Z: mode outside the cell of all, by reading")
print("   Z  domain   M0 model  M1 theta6  M2 limit  M3 Z=6 fld  M3b frozen B")
for Z, _ in LADDER:
    d, *r = counts[Z]
    print(f"{Z:>4} {d:>7} " + " ".join(f"{x:>10}" for x in r))
