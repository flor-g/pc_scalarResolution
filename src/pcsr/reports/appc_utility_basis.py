"""Code cell C: the numbers Appendix C quotes (docs/appc_utility_basis.md).

Run: python -m pcsr run appc
"""

# === Code Cell C: the numbers Appendix C quotes. EVALUATION ===
#
# Projections are per unit Lambda, B^T W chi_y, wherever Appendix C writes them so. The
# m = 1 networks of Sec. 6 are respawned with basis_degree = 1 and carry their own
# theta_u*.

import itertools
import math
import numpy as np
from pcsr.grid import UTTERANCES, exclusion_indicator, logistic
from pcsr.numbers import record
from pcsr.priors import beta_world_prior
from pcsr.reports.tc4_evaluation import part_d_priors


def interval_indicators(net, cuts):
    """Indicators of the intervals the cut points divide the grid into, each open below."""
    edges = [-math.inf] + list(cuts) + [math.inf]
    return [((net.zeta > low) & (net.zeta <= high)).astype(net.dtype)
            for low, high in zip(edges[:-1], edges[1:])]


def appendix_c_report(net):
    zeta, theta_L = net.zeta, net.theta_L
    chi = {y: exclusion_indicator(y, zeta, theta_L) for y in UTTERANCES}
    chi["not all"] = (zeta >= theta_L).astype(net.dtype)
    ones = np.ones_like(zeta)

    def rank(columns):
        return int(np.linalg.matrix_rank(np.stack(columns, axis=1)))

    def shown(value):
        return f"{value:+.5f}" if abs(value) > 1e-9 else f"{value:+.1e}"

    print("APPENDIX C, Secs. 1 and 4: LEXICAL PROJECTIONS PER UNIT LAMBDA, B^T W chi_y")
    for y, field in chi.items():
        value = net.project(field)
        print(f"  {y:<8}[{float(value[0]):+.5f}, {float(value[1]):+.5f}]")
    print(f"  (Code Cell 3 prints them at Lambda = {net.lexical_strength:g}.)")
    print(f"  max |chi_(not all) - (1 - chi_all)| = "
          f"{float(np.abs(chi['not all'] - (1.0 - chi['all'])).max()):.1e}")
    three = [chi[y] for y in UTTERANCES]
    with_one = rank(three + [chi["not all"], ones])
    print(f"  rank of the three chi_y {rank(three)}; with chi_(not all) "
          f"{rank(three + [chi['not all']])}; with the constant as well {with_one}, "
          f"so {with_one - 1} modulo the constant")
    print()

    print("  Sec. 3: WHAT B CANNOT SEE, in coordinates on the intervals")
    for cuts, label in (([-theta_L, theta_L], "-theta_L, +theta_L"),
                        ([-theta_L, 0.0, theta_L], "-theta_L, 0, +theta_L")):
        pieces = interval_indicators(net, cuts)
        seen = np.stack([net.project(piece) for piece in pieces], axis=1)      # m x intervals
        _, singular, right = np.linalg.svd(seen)
        unseen = right[int((singular > 1e-10).sum()):]
        constant = np.ones(len(pieces), dtype=net.dtype) / math.sqrt(len(pieces))
        if unseen.shape[0] == 1:
            direction = unseen[0] / float(unseen[0][np.abs(unseen[0]).argmax()])
            note = "(the constant)"
        else:
            beyond = [row - float(row @ constant) * constant for row in unseen]
            direction = max(beyond, key=lambda row: float(np.linalg.norm(row)))
            direction = direction / float(direction[np.abs(direction).argmax()])
            note = "(the unseen direction orthogonal to the constant)"
        hidden = [pattern for pattern in itertools.product((-1, 0, 1), repeat=len(pieces))
                  if len(set(pattern)) > 1
                  and float(np.abs(seen @ np.array(pattern, dtype=net.dtype)).max()) < 1e-10]
        print(f"    cuts {label}: {len(pieces)} intervals, unseen subspace of dimension "
              f"{unseen.shape[0]}: [" + ", ".join(f"{float(v):+.3f}" for v in direction)
              + f"] {note}")
        print(f"      non-constant {{-1, 0, 1}} combinations of the intervals that B cannot see: "
              f"{len(hidden)}")
    print()

    print("  Sec. 5: INVENTORIES OF TWO, <chi_a - chi_b, b_j> per unit Lambda")
    print(f"    {'pair':<12}{'thresholds':>11}{'span mod 1':>12}{'odd b_1':>14}{'even b_2':>14}")
    for a, b in (("no", "some"), ("no", "all"), ("some", "all")):
        difference = chi[a] - chi[b]
        changes = (np.diff(np.stack([chi[a], chi[b]]), axis=1) != 0).any(axis=0)
        print(f"    {a + ' - ' + b:<12}{int(changes.sum()):>11}{rank([chi[a], chi[b], ones]) - 1:>12}"
              f"{shown(float(net.inner(difference, net.basis[:, 0]))):>14}"
              f"{shown(float(net.inner(difference, net.basis[:, 1]))):>14}")
    print()

    def expected(model, field):
        return float((model.weights * model.read_out(field) * logistic(model.zeta)).sum())

    def all_mass(model, field):
        return float((model.weights * model.read_out(field)
                      * (model.zeta >= model.theta_L).astype(model.dtype)).sum())

    print("  Sec. 6: AN ODD m = 1 BASIS, b = zeta")
    for label, overrides in (("theta_u = 1, a control", {"theta_u": 1.0}), ("learned", {})):
        model = net.respawn(basis_degree=1, mu_u=1.0, **overrides)
        fixed = {y: model.closed_form_fixed_point(y) for y in UTTERANCES}
        kappa = [float(model.project(exclusion_indicator(y, model.zeta, model.theta_L))[0])
                 for y in UTTERANCES]
        print(f"    {label}: theta_u = {model.theta_u:+.4f}; kappa per unit Lambda "
              + ", ".join(f"{y} {k:+.5f}" for y, k in zip(UTTERANCES, kappa)))
        for a, b in (("some", "all"), ("no", "all")):
            print(f"      {a} vs {b}: |d phi_u*| {float(np.abs(fixed[a][1] - fixed[b][1]).max()):.4f}"
                  f"  |d phi_S*| {float(np.abs(fixed[a][0] - fixed[b][0]).max()):.4f}"
                  f"  |d E[s]| {abs(expected(model, fixed[a][0]) - expected(model, fixed[b][0])):.4f}")
        literal = {y: all_mass(model, model.literal_fixed_point(y)) for y in ("some", "all")}
        tempered = {y: all_mass(model, model.closed_form_fixed_point(y, theta_u=0.0)[0])
                    for y in ("some", "all")}
        full = {y: all_mass(model, fixed[y][0]) for y in ("some", "all")}
        print(f"      shift against q_lit: some {full['some'] - literal['some']:+.4f}, "
              f"all {full['all'] - literal['all']:+.4f}; against the theta_u = 0 control: "
              f"some {full['some'] - tempered['some']:+.4f}, all {full['all'] - tempered['all']:+.4f}")
    for degree in (1, 2):
        model = net.respawn(basis_degree=degree, mu_u=1.0)
        thetas = (0.0, 1.0, -1.0, 5.0, model.theta_u)
        contrasts = [model.closed_form_fixed_point("all", theta_u=t)[0]
                     - model.closed_form_fixed_point("some", theta_u=t)[0] for t in thetas]
        change = max(float(np.abs(c - contrasts[0]).max()) for c in contrasts[1:])
        norms = [float(model.squared_norm(c)) ** 0.5 for c in contrasts]
        print(f"    (C3) m = {degree}, theta_u in {{0, 1, -1, 5}} and theta_u* = {model.theta_u:+.3f}: "
              f"largest change of phi_S*(all) - phi_S*(some) {change:.1e}; its quadrature norm "
              f"ranges {max(norms[:4]) - min(norms[:4]):.2f} without theta_u* and "
              f"{max(norms) - min(norms):.2f} with it")
    print()

    print("  Sec. 7: SEPARATION WITHOUT SPANNING, every nonempty proper union of intervals")
    for cuts, label in (([-theta_L, 0.0, theta_L], "-theta_L, 0, +theta_L"),
                        ([-4.0, -1.0, 2.5], "-4, -1, 2.5")):
        pieces = interval_indicators(net, cuts)
        unions = [sum(pieces[i] for i in chosen) for size in range(1, len(pieces))
                  for chosen in itertools.combinations(range(len(pieces)), size)]
        points = [net.project(union) for union in unions]
        distances = [float(np.linalg.norm(points[i] - points[j]))
                     for i in range(len(points)) for j in range(i + 1, len(points))]
        print(f"    cuts {label}: {len(unions)} unions, least distance between projections "
              f"{min(distances):.5f}, collisions {sum(d < 1e-9 for d in distances)}")
    print()


# ---- Sec. 8: the utility field under "some", split into tilt and width ----
#
# By Eq. (23) the utility field phi_S* - phi_S*(theta_u = 0) lies in span B: one coefficient on B's
# odd column (tilt) and one on its even column (width). Each part is added alone to the tempered
# control: a counterfactual manipulation of the settled field (Sec. 8), not a manipulation of the
# model, since no setting of theta_u, Lambda or mu_u produces either field. The limit field is the
# right-hand side of Eq. (24). Coefficients are at each configuration's own Lambda and theta_u*, not
# per unit Lambda. Counts over the plane read signs with the 1e-12 zero band.


def utility_split_report(net, priors, alphas, lambdas):
    ROUNDOFF = 1e-12
    parity = []
    for j in range(net.num_basis):
        column = net.basis[:, j]
        parity.append("odd" if float(np.abs(column + np.flip(column, 0)).max()) < 1e-9
                      else "even" if float(np.abs(column - np.flip(column, 0)).max()) < 1e-9 else "mixed")
    if sorted(parity) != ["even", "odd"]:
        raise RuntimeError(f"Sec. 8 needs one odd and one even column of B, found {parity}")
    TILT, WIDTH = parity.index("odd"), parity.index("even")
    PARTS = ("tempered", "tilt", "width", "model")
    CRITERIA = ("mode shift", "mode position", "mass shift", "mass position")

    def split(probe):
        if not probe.sigma_lexical == probe.sigma_state == probe.sigma_utility == 1.0:
            raise RuntimeError("Sec. 8's exact form is written at sigma = 1")
        B, w, theta = probe.basis, probe.weights, float(probe.theta_u)
        gram = B.T @ (w[:, None] * B)
        literal = probe.literal_fixed_point("some")
        phi_S = probe.closed_form_fixed_point("some")[0]
        tempered = probe.closed_form_fixed_point("some", theta_u=0.0)[0]
        utility = phi_S - tempered
        k = np.linalg.solve(gram, probe.project(utility))
        c = probe.project(literal)
        exact = (theta / 2) * (probe.mu_u + (theta / 2) * c) / (1 + theta ** 2 / 2)
        fields = {"tempered": tempered, "tilt": tempered + B[:, TILT] * k[TILT],
                  "width": tempered + B[:, WIDTH] * k[WIDTH], "model": phi_S,
                  "limit": tempered + B @ (c / 2)}
        upper = (probe.zeta >= probe.theta_L).astype(probe.dtype)

        def mass(field):
            return float((w * probe.read_out(field) * upper).sum())

        node = {key: int(np.argmax(field)) for key, field in fields.items()}
        masses = {key: mass(field) for key, field in fields.items()}
        literal_mass = mass(literal)
        k0 = int(np.argmax(probe.base_log_prior))
        at = min(max(node["tempered"], 1), len(probe.zeta) - 2)

        def slope(field):
            return float(field[at + 1] - field[at - 1]) / float(probe.zeta[at + 1] - probe.zeta[at - 1])

        def criteria(key):
            return (node[key] < k0, float(probe.zeta[node[key]]) < probe.theta_L,
                    masses[key] - literal_mass < -ROUNDOFF, masses[key] < 0.5)

        return {
            "theta": theta, "k": (float(k[TILT]), float(k[WIDTH])), "c": (float(c[TILT]), float(c[WIDTH])),
            "relative": tuple(abs(float(k[j] - c[j] / 2)) / abs(float(c[j] / 2)) for j in (TILT, WIDTH)),
            "residual": float(np.abs(utility - B @ k).max()),
            "gram_error": float(np.abs(gram - np.eye(gram.shape[0], dtype=gram.dtype)).max()),
            "exact_error": float(np.abs(k - exact).max()) / max(1.0, float(np.abs(k).max())),
            "node": node, "k0": k0, "s": {key: float(logistic(probe.zeta[n])) for key, n in node.items()},
            "mass": masses, "literal_mass": literal_mass,
            "slope": (slope(B[:, TILT] * k[TILT]), slope(B[:, WIDTH] * k[WIDTH])),
            "criteria": {key: criteria(key) for key in ("model", "limit")},
        }

    def direction(a, b):
        return (a > b) - (a < b)

    step = float(net.zeta[1] - net.zeta[0])
    part_d = {name: split(net.respawn(base_prior=prior)) for name, prior in priors.items()}
    plane = []
    for alpha in alphas:
        for strength in lambdas:
            row = split(net.respawn(base_prior=beta_world_prior(alpha, 1.0), lexical_strength=strength))
            row["alpha"], row["Lambda"] = alpha, strength
            plane.append(row)

    print("APPENDIX C, Sec. 8: THE UTILITY FIELD UNDER \"some\", SPLIT INTO TILT (odd b_1) AND WIDTH (even b_2)")
    print("  Each configuration at its own Lambda and theta_u*. \"+ tilt\" and \"+ width\" add that part alone to")
    print("  the tempered control (theta_u = 0): counterfactual manipulations of the settled field, which no")
    print("  setting of the model produces.")
    print()

    print(f"  Block 1. PART D'S PRIORS AT Lambda = {net.lexical_strength:g}")
    print(f"    {'p_0':<13}{'theta_u*':>10}{'tilt':>9}{'width':>9}{'span-B residual':>17}"
          f"{'slope of tilt':>15}{'slope of width':>16}   (slopes at the tempered control's mode)")
    for name, row in part_d.items():
        print(f"    {name:<13}{row['theta']:>10.2f}{row['k'][0]:>+9.2f}{row['k'][1]:>+9.2f}{row['residual']:>17.1e}"
              f"{row['slope'][0]:>+15.3f}{row['slope'][1]:>+16.3f}")
    print("    Modes in s, and in grid steps from the tempered control's mode; multiplying the steps by the")
    print(f"    grid spacing, {step:.2f}, recovers the distance in zeta.")
    print(f"    {'p_0':<13}{'tempered':>9}{'+ tilt':>9}{'steps':>7}{'+ width':>9}{'steps':>7}{'model':>9}{'steps':>7}")
    for name, row in part_d.items():
        s, n = row["s"], row["node"]
        print(f"    {name:<13}{s['tempered']:>9.4f}"
              + "".join(f"{s[key]:>9.4f}{n[key] - n['tempered']:>+7d}" for key in ("tilt", "width", "model")))
    print("    All-region q-mass, zeta >= theta_L (Eq. 27)")
    print(f"    {'p_0':<13}{'q_lit':>9}{'tempered':>10}{'+ tilt':>9}{'+ width':>9}{'model':>9}")
    for name, row in part_d.items():
        print(f"    {name:<13}{row['literal_mass']:>9.4f}"
              + "".join(f"{row['mass'][key]:>{10 if key == 'tempered' else 9}.4f}" for key in PARTS))
    print(f"    the tempered control's mode node is ell_0's under every base world prior: "
          f"{all(row['node']['tempered'] == row['k0'] for row in part_d.values())}")
    print()

    n = len(plane)
    print(f"  Block 2. THE PLANE, {n} cells (alpha, Lambda) of Code Cell 4")
    print(f"    largest span-B residual of the utility field: {max(row['residual'] for row in plane):.1e}")
    sign = lambda x: "+" if x > ROUNDOFF else "-" if x < -ROUNDOFF else "0"
    print("    signs of the coefficients (tilt, width): "
          + ", ".join(f"({a},{b}) {sum(1 for row in plane if (sign(row['k'][0]), sign(row['k'][1])) == (a, b))}"
                      for a in "+-" for b in "+-"))
    print(f"    the tempered control's mode node is ell_0's in {sum(1 for row in plane if row['node']['tempered'] == row['k0'])}"
          f" of {n} cells")
    groups = {label: [row for row in plane if direction(row["node"]["model"], row["node"]["tempered"]) == d]
              for label, d in (("up", 1), ("down", -1), ("unmoved", 0))}
    print("    the model's mode against the tempered control's: "
          + ", ".join(f"{label} {len(group)}" for label, group in groups.items()))
    for label, d in (("up", 1), ("down", -1)):
        group = groups[label]
        tilt = sum(1 for row in group if direction(row["node"]["tilt"], row["node"]["tempered"]) == d)
        width = sum(1 for row in group if direction(row["node"]["width"], row["node"]["tempered"]) == d)
        first = sum(1 for row in group if direction(row["slope"][0] + row["slope"][1], 0.0) == d)
        record("plane", "mode moves", label, "summed slope agrees", value=first)
        print(f"      {label}: the tilt part alone moves it the same way in {tilt}, the width part alone in {width};"
              f" the sign of the two parts' summed slope agrees in {first} of {len(group)}")
    print("    all-region q-mass below the tempered control's: "
          + ", ".join(f"{label} {sum(1 for row in plane if row['mass'][key] < row['mass']['tempered'] - ROUNDOFF)}"
                      for label, key in (("+ tilt", "tilt"), ("+ width", "width"), ("model", "model"))))
    for label, group in groups.items():
        record("plane", "mode moves", label, "cells", value=len(group))
    for label in ("up", "down"):
        record("plane", "mode moves", label, "tempered mode s", value=sorted(
            {row["s"]["tempered"] for row in groups[label]}))
        print(f"    where the tempered control's mode sits in the {label} cells (s): "
              + ", ".join(f"{s:.4f}" for s in sorted({round(row['s']['tempered'], 4) for row in groups[label]})))
    split_cells = [row for row in plane if row["criteria"]["model"][2] and not row["criteria"]["model"][0]]
    print(f"    the {len(split_cells)} cells where the mass shift criterion is met and the mode shift criterion is not:")
    print(f"      {'alpha':>6}{'Lambda':>7}{'tilt':>9}{'width':>9} | {'mode, s:':<9}{'tempered':>9}{'+ tilt':>8}"
          f"{'+ width':>8}{'model':>8} | {'q-mass:':<8}{'tempered':>9}{'+ tilt':>8}{'+ width':>8}{'model':>8}")
    for row in split_cells:
        print(f"      {row['alpha']:>6.0f}{row['Lambda']:>7.0f}{row['k'][0]:>+9.2f}{row['k'][1]:>+9.2f} | {'':<9}"
              + "".join(f"{row['s'][key]:>{9 if key == 'tempered' else 8}.4f}" for key in PARTS) + f" | {'':<8}"
              + "".join(f"{row['mass'][key]:>{9 if key == 'tempered' else 8}.4f}" for key in PARTS))
    print()

    print("  Block 3. THE HALVING OF Eq. (24): the utility coefficients k against half the literal field's, c/2,")
    print("  with c = B^T W (ell_0 - phi_L). At sigma = 1 and B^T W B = I, Eqs. (15)-(16) give exactly")
    print("  k = (theta_u/2)(mu_u + (theta_u/2) c) / (1 + theta_u^2/2). The limit field is ell_0 - phi_L, halved,")
    print("  plus B c/2.")
    print(f"    B^T W B = I to {max(row['gram_error'] for row in plane):.1e}; k against the exact form to "
          f"{max(row['exact_error'] for row in plane):.1e} (relative)")
    tilt_rel = sorted(row["relative"][0] for row in plane)
    width_rel = sorted(row["relative"][1] for row in plane)
    print(f"    |k - c/2| / |c/2|: tilt largest {tilt_rel[-1]:.2e}, median {tilt_rel[n // 2]:.2e}; "
          f"width largest {width_rel[-1]:.2e}, median {width_rel[n // 2]:.2e}")
    for bound in (1e-1, 1e-2, 1e-3):
        print(f"      cells with both columns within {bound:g} of c/2: "
              f"{sum(1 for row in plane if max(row['relative']) < bound)}")
    print(f"    sign of k = sign of c in both columns: "
          f"{sum(1 for row in plane if all(sign(a) == sign(b) for a, b in zip(row['k'], row['c'])))} of {n}")
    print("    signs of c (tilt, width): "
          + ", ".join(f"({a},{b}) {sum(1 for row in plane if (sign(row['c'][0]), sign(row['c'][1])) == (a, b))}"
                      for a in "+-" for b in "+-"))
    print(f"    the limit field's mode node is the model's in "
          f"{sum(1 for row in plane if row['node']['limit'] == row['node']['model'])} of {n} cells; largest gap "
          f"{max(abs(row['node']['limit'] - row['node']['model']) for row in plane)} nodes")
    for index, label in enumerate(CRITERIA):
        print(f"    the {label} criterion reads the same off the limit field as off the model in "
              f"{sum(1 for row in plane if row['criteria']['limit'][index] == row['criteria']['model'][index])} of {n}")
    print(f"    all four the same: {sum(1 for row in plane if row['criteria']['limit'] == row['criteria']['model'])} of {n}")

    def halving_row(label, row):
        print(f"      {label}{row['theta']:>11.2f}{row['c'][0]:>+10.2f}{row['c'][1]:>+10.2f}{row['k'][0]:>+10.2f}"
              f"{row['k'][1]:>+10.2f}{row['relative'][0]:>9.1e}{row['relative'][1]:>9.1e}{row['s']['model']:>8.4f}"
              f"{row['s']['limit']:>9.4f}{row['mass']['model']:>8.4f}{row['mass']['limit']:>9.4f}"
              f"{'yes' if row['criteria']['limit'] == row['criteria']['model'] else 'no':>12}")

    columns = (f"{'theta_u*':>11}{'c tilt':>10}{'c width':>10}{'k tilt':>10}{'k width':>10}{'rel tilt':>9}"
               f"{'rel wid':>9}{'mode':>8}{'mode lim':>9}{'mass':>8}{'mass lim':>9}{'same four':>12}")
    print("    the ten cells furthest from the halving (the larger of the two relative distances):")
    print(f"      {'alpha':>6}{'Lambda':>7}" + columns)
    for row in sorted(plane, key=lambda row: -max(row["relative"]))[:10]:
        halving_row(f"{row['alpha']:>6.0f}{row['Lambda']:>7.0f}", row)
    print(f"    Part D's base world priors at Lambda = {net.lexical_strength:g} (modes in s; \"lim\" is the limit field):")
    print(f"      {'p_0':<13}" + columns)
    for name, row in part_d.items():
        halving_row(f"{name:<13}", row)
    print()


def run(network, *, lambda_alpha_grids):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global evaluation_network, sweep_grids
    evaluation_network = network
    sweep_grids = lambda_alpha_grids
    appendix_c_report(evaluation_network)
    utility_split_report(evaluation_network, part_d_priors(), sweep_grids["alphas"], sweep_grids["lambdas"])
