"""Code cell A: the numbers Appendix A quotes (docs/appa_threshold.md).

Run: python -m pcsr run appa
"""

# === Code Cell A: the numbers Appendix A quotes, and those of Text cell 3 Sec. 2. EVALUATION ===
#
# g_y and its profile matrix A are defined in Appendix A and exist nowhere in the
# architecture cell, so the numbers Text cell 3 Sec. 2 quotes about them are printed here
# too.

import math
import numpy as np
from pcsr.grid import UTTERANCES, exclusion_indicator, logistic
from pcsr.numbers import record
from pcsr.priors import BASE_WORLD_PRIORS, beta_world_prior
from pcsr.reports.tc4_evaluation import HALF_WIDTHS
from pcsr.reports.tc4b_strong_lambda import STRONG_LAMBDA, delta_like_row


def utterance_level_report(net):
    """Text cell 3 Sec. 2 and Appendix A: the clamped fields, the A of Eq. (A2), and theta_L."""
    fields = np.stack([net.lexical_field(y) for y in UTTERANCES], axis=1)     # X, K x |Y|
    gram = fields.T @ (net.weights[:, None] * fields)                            # X^T W X
    eigenvalues = np.linalg.eigvalsh(gram)
    # the A for which g_y returns each observed word form exactly: theta_L A W X = I
    profile = np.linalg.solve(gram, fields.T) / net.theta_L
    identity_gap = float(np.abs(net.theta_L * profile @ (net.weights[:, None] * fields)
                          - np.eye(len(UTTERANCES), dtype=net.dtype)).max())
    print("TEXT CELL 3 SEC. 2: THE CLAMPED FIELDS, AND THE A OF Eq. (A2)")
    print(f"  Gram matrix X^T W X of the fields Lambda chi_y: rank "
          f"{int(np.linalg.matrix_rank(gram))}, condition number "
          f"{float(eigenvalues.max() / eigenvalues.min()):.1f}")
    print(f"  A = (X^T W X)^-1 X^T / theta_L gives theta_L A W X = I to {identity_gap:.1e}")
    print()

    half_width = float(net.zeta[-1])
    print("APPENDIX A: theta_L AND ITS DENOTATION n (Eq. A5)")
    print(f"  n = {net.num_atoms:g}: theta_L = log(2n - 1) = {net.theta_L:.4f}, "
          f"sigma(-theta_L) = {float(logistic(-net.theta_L)):.4f}")
    print(f"  grid half-width Z = {half_width:g}: theta_L < Z requires n < (e^Z + 1)/2 = "
          f"{(math.exp(half_width) + 1.0) / 2.0:.2f}")
    for atoms in (202, 203):
        try:
            net.respawn(num_atoms=atoms, theta_u=1.0)
            outcome = "accepted"
        except ValueError:
            outcome = "rejected"
        print(f"    n = {atoms}: theta_L = {math.log(2 * atoms - 1):.5f}, {outcome} by the constructor")
    print()


def granularity_report(net, atom_ladder=(2, 3, 4, 5, 10, 15, 20, 50, 100, 201),
                       strengths=(8.0, 512.0), priors=None):
    """O10: where the four criteria of Text cell 4 stand at every (n, Lambda, ell_0).

    n = 10 is a STIPULATION (O1), not a neutral choice of units, and this block is what
    makes that consequential rather than cosmetic. It reports the status of ALL FOUR
    criteria at EVERY combination of n, Lambda and ell_0 on the ladder, so that what the
    stipulation settles can be read off the rows themselves. Both lexical strengths the
    evaluation uses are run, and all four base world priors of BASE_WORLD_PRIORS, because the
    probe that raised this measured Lambda = 8 under one base world prior only.

    The four criteria are the evaluation's own (Text cell 4 Parts C and D):

        mass shift     P(all-region | "some") - P(all-region | q_lit) < 0
        mass position  P(all-region | "some") < 1/2
        mode shift     mode(phi_S*) - mode(ell_0) < 0, counted in grid steps
        mode position  mode(phi_S*) outside the cell of "all", i.e. zeta < theta_L

    The mode shift is measured against the mode of ell_0, the control Code Cell 2 and
    Code Cell 4 use, so that the name carries one quantity across the notebook.

    The mass shift is printed in scientific notation: over this ladder it spans ten orders
    of magnitude, and a fixed-decimal column would print values of both signs as 0.0000.
    The magnitude is part of what a row reports, since a status is a threshold test and a
    test on a quantity that has decayed to 1e-06 is not the finding that the same test is
    on a quantity of order 1.

    <mu_u, sum_y c_y> is printed beside theta_u* because it is what that column does.
    Eq. (B2)'s two roots have product -S / sigma_u, a constant, so the maximizer theta_u*
    diverges exactly as this coupling passes through zero: Appendix B's degenerate ray,
    which `theta_u_stationary_points` refuses only at exact zero. Where the coupling is
    small the theta_u* beside it is large for that reason and not for a numerical one.

    Two rows whose theta_L fall between the same two grid nodes are the SAME network but
    for theta_L itself, since chi_y is a threshold on the grid: n is resolved here only as
    finely as the grid resolves theta_L. No two rungs of this ladder collide.

    This cell reports statuses and takes no position on what any of them means
    (Text cell 4, B10).
    """
    if priors is None:
        priors = BASE_WORLD_PRIORS
    upper = lambda p: (p.zeta > p.theta_L).astype(p.dtype)
    met = lambda flag: "met" if flag else "no"

    def readings(p):
        w, up = p.weights, upper(p)
        literal = p.read_out(p.literal_fixed_point("some"))
        settled = p.closed_form_fixed_point("some")[0]
        mass = lambda q: float((w * q * up).sum())
        position = mass(p.read_out(settled))
        peak = int(np.argmax(settled))
        coupling = float(p.dot(p.mu_u, np.stack([p.project(p.base_log_prior - p.lexical_field(y)) for y in UTTERANCES]).sum(axis=0)))
        return (coupling, float(p.theta_u), position - mass(literal), position,
                peak - int(np.argmax(p.base_log_prior)), float(p.zeta[peak]))

    print("APPENDIX A: THE FOUR CRITERIA AT EVERY (n, Lambda, ell_0) (Eq. A5; decision O10)")
    print("  n is STIPULATED at 10 in every other cell (O1). theta_L = log(2n - 1) throughout,")
    print("  and every row is the closed-form settled state under \"some\" (Eqs. 15-16).")
    print("    mass shift     P(all-region | \"some\") - P(all-region | q_lit) < 0")
    print("    mass position  P(all-region | \"some\") < 1/2")
    print("    mode shift     mode(phi_S*) - mode(ell_0) < 0, in grid steps")
    print("    mode position  mode(phi_S*) outside the cell of \"all\", zeta < theta_L")
    default = net.respawn(num_atoms=10, lexical_strength=8.0)
    named = net.respawn(num_atoms=10, lexical_strength=8.0, base_prior=priors["gaussian"])
    print(f"  \"gaussian\" below is the constructor's default ell_0, agreeing to "
          f"{float(np.abs(default.base_log_prior - named.base_log_prior).max()):.1e} in log density.")
    for strength in strengths:
        for name, prior in priors.items():
            print()
            print(f'  "some", Lambda = {strength:g}, ell_0 = {name}'
                  f'{" (the default)" if name == "gaussian" else ""}')
            print(f"    {'n':>4}{'theta_L':>9}{'<mu_u,sum c>':>14}{'theta_u*':>12}"
                  f"{'shift':>12}{'P(all)':>10}{'steps':>7}   {'mass shift':>11}"
                  f"{'mass position':>14}{'mode shift':>12}{'mode position':>15}")
            for atoms in atom_ladder:
                probe = net.respawn(num_atoms=atoms, lexical_strength=strength,
                                    base_prior=prior)
                coupling, theta, shift, position, step, peak = readings(probe)
                print(f"    {atoms:>4}{probe.theta_L:>9.4f}{coupling:>+14.3e}{theta:>12.3f}"
                      f"{shift:>+12.3e}{position:>10.4f}{step:>+7d}   {met(shift < 0.0):>11}"
                      f"{met(position < 0.5):>14}{met(step < 0):>12}"
                      f"{met(peak < probe.theta_L):>15}")
    print()
    print("  SEPARATION AND RANK AGAINST n, which do NOT depend on ell_0 or on Lambda:")
    print(f"    {'n':>5}{'theta_L':>9}{'min kappa separation':>22}{'rank of the three chi_y':>25}")
    best = (0.0, None)
    for atoms in atom_ladder:
        probe = net.respawn(num_atoms=atoms)
        fields = [probe.lexical_field(y) / probe.lexical_strength for y in UTTERANCES]
        kappa = [probe.project(f) for f in fields]
        separation = min(float(np.linalg.norm(kappa[i] - kappa[j]))
                         for i in range(len(kappa)) for j in range(i + 1, len(kappa)))
        stacked = np.stack(fields, axis=1)
        rank = int(np.linalg.matrix_rank(stacked))
        if separation > best[0]:
            best = (separation, atoms)
        print(f"    {atoms:>5}{probe.theta_L:>9.4f}{separation:>22.5f}{rank:>25}")
    print(f"    best separated over the ladder: n = {best[1]} at {best[0]:.5f}; the "
          f"implementation's n = 10 is near that maximum.")
    print("    The rank stays 3, so Appendix C's count of thresholds, and with it m = 2,")
    print("    does not move with n.")
    print()
    print("  n = 1 is refused by the constructor, and is the only degenerate case: there")
    print("  theta_L = 0 and the entries for \"some\" and \"all\" coincide.")
    for atoms in (1, 2):
        try:
            net.respawn(num_atoms=atoms, theta_u=1.0)
            outcome = "accepted"
        except ValueError:
            outcome = "rejected"
        print(f"    n = {atoms}: theta_L = {math.log(max(2 * atoms - 1, 1e-300)):.4f}, "
              f"{outcome} by the constructor")
    print()


# Appendix A's cell of "all" is {zeta >= theta_L} cut at +Z, so theta_L fixes its lower
# end and the grid's half-width fixes its upper one. The ladder above varies n and so
# theta_L; this one varies Z. Both are stipulated (O1 for n, I6 for Z), and neither is
# measured, so the appendix reports what each end does to the four criteria and takes no
# position on them (B10). HALF_WIDTHS is defined in Code Cell 2.
NODE_SPACING = 0.12          # the default grid's spacing, 2 * 6.0 / 100


def half_width_report(net, half_widths=HALF_WIDTHS, spacing=NODE_SPACING):
    """Appendix A: the four criteria at every half-width Z, and the plane at each.

    The node count is scaled with Z so that the spacing stays at the default grid's,
    which separates TRUNCATION from RESOLUTION. Code Cell 2's specification check varies
    nodes at fixed half-width and so cannot see this axis; the two ladders together are
    what Text cell 3 Sec. 1 means by K and Z not being parameters of the same kind.
    Every row is the closed-form settled state under "some" (Eqs. 15-16), each
    configuration at its own theta_u* (A9).
    """
    nodes_for = lambda Z: int(round(2 * Z / spacing)) + 1
    roundoff = 1e-12

    def verdicts(probe):
        upper = (probe.zeta >= probe.theta_L).astype(probe.dtype)
        mass = lambda field: float((probe.weights * probe.read_out(field) * upper).sum())
        literal = mass(probe.literal_fixed_point("some"))
        phi_S = probe.closed_form_fixed_point("some")[0]
        settled = mass(phi_S)
        node = int(np.argmax(phi_S))
        prior_node = int(np.argmax(probe.base_log_prior))
        shift = settled - literal
        return dict(
            literal=literal, settled=settled, shift=shift,
            peak=float(logistic(probe.zeta[node])),
            q_shift=(abs(shift) >= roundoff and shift < 0.0), q_position=settled < 0.5,
            mode_shift=node < prior_node,
            mode_position=float(probe.zeta[node]) < probe.theta_L,
        )

    print("APPENDIX A: THE FOUR CRITERIA AT EVERY HALF-WIDTH Z (Eq. A5's cell, from the other end)")
    print("  Z is STIPULATED at 6.0 in every other cell (I6), as n is at 10 (O1). The cell of")
    print("  \"all\" runs from theta_L to the cut at +Z, so its width in log-odds is Z - theta_L:")
    print("  the ladder above moves its lower end and this one moves its upper end.")
    print(f"  Nodes are scaled with Z to hold the spacing at {spacing}, which separates truncation")
    print("  from resolution. 'mode s' is the mode of phi_S* in s, which is the mode position")
    print("  criterion's own left-hand side; the cell of \"all\" starts at "
          f"s = {float(logistic(net.theta_L)):.4f}.")
    say = lambda flag: "met" if flag else "no"
    for strength in (8.0, 512.0):
        for prior_name in ("gaussian", "flat"):
            print()
            print(f'  "some", Lambda = {strength:g}, ell_0 = {prior_name}')
            print(f"    {'Z':>6}{'K':>5}{'Z-theta_L':>11}{'theta_u*':>12}{'shift':>12}"
                  f"{'P(all)':>10}{'mode s':>9}{'mass shift':>11}{'mass position':>14}"
                  f"{'mode shift':>12}{'mode position':>15}")
            for half_width in half_widths:
                probe = net.respawn(
                    grid_half_width=half_width, num_nodes=nodes_for(half_width),
                    lexical_strength=strength,
                    base_prior=None if prior_name == "gaussian"
                    else BASE_WORLD_PRIORS[prior_name])
                row = verdicts(probe)
                print(f"    {half_width:>6.1f}{nodes_for(half_width):>5}"
                      f"{half_width - probe.theta_L:>11.4f}{probe.theta_u:>12.3f}"
                      f"{row['shift']:>+12.3e}{row['settled']:>10.4f}{row['peak']:>9.4f}"
                      f"{say(row['q_shift']):>11}{say(row['q_position']):>14}"
                      f"{say(row['mode_shift']):>12}{say(row['mode_position']):>15}")
    print()

    # Code Cell 4's plane at each half-width. The two "carried" columns are its
    # baseline-conditioned counts: the cells where ell_0 does NOT already meet a position
    # criterion and the settled state meets it anyway.
    alphas = [2.0 ** k for k in range(11)]
    lambdas = [2.0 ** k for k in range(1, 12)]
    print("  CODE CELL 4's PLANE AT EACH HALF-WIDTH. Beta(alpha,1), alpha = 2^0..2^10,")
    print(f"  Lambda = 2^1..2^11, {len(alphas) * len(lambdas)} cells, each at its own theta_u*.")
    print(f"    {'Z':>6}{'Z-theta_L':>11}{'mass shift':>12}{'mass position':>15}{'mass both':>11}"
          f"{'mode shift':>12}{'mode position':>15}{'mode both':>11}{'mode not mass':>15}"
          f"{'carried mass':>14}{'carried mode':>14}")
    for half_width in half_widths:
        counts = dict(qs=0, qp=0, qb=0, ms=0, mp=0, mb=0, rev=0, cq=0, cm=0)
        for alpha in alphas:
            prior = beta_world_prior(alpha, 1.0)
            for strength in lambdas:
                probe = net.respawn(grid_half_width=half_width,
                                    num_nodes=nodes_for(half_width),
                                    lexical_strength=strength, base_prior=prior)
                row = verdicts(probe)
                prior_node = int(np.argmax(probe.base_log_prior))
                counts["qs"] += row["q_shift"]; counts["qp"] += row["q_position"]
                counts["qb"] += row["q_shift"] and row["q_position"]
                counts["ms"] += row["mode_shift"]; counts["mp"] += row["mode_position"]
                counts["mb"] += row["mode_shift"] and row["mode_position"]
                # Sec. 4.1.5 argues from the delta conjunction being a SUBSET of the q
                # conjunction, so the reversals are counted rather than the gap alone
                counts["rev"] += ((row["mode_shift"] and row["mode_position"])
                                  and not (row["q_shift"] and row["q_position"]))
                counts["cq"] += row["literal"] >= 0.5 and row["q_position"]
                counts["cm"] += (float(probe.zeta[prior_node]) >= probe.theta_L
                                 and row["mode_position"])
        print(f"    {half_width:>6.1f}{half_width - net.theta_L:>11.4f}{counts['qs']:>12}"
              f"{counts['qp']:>15}{counts['qb']:>11}{counts['ms']:>12}{counts['mp']:>15}"
              f"{counts['mb']:>11}{counts['rev']:>15}{counts['cq']:>14}{counts['cm']:>14}")
    print("    ('mode not mass' counts the cells where the mode conjunction holds and the mass")
    print("     conjunction does not, so a zero column is the subset relation, cell by cell.")
    print("    (the Z = 6.0 row is Code Cell 4's own, and every column there is the count it")
    print("     prints. 'carried' counts the cells where ell_0 does not already meet the")
    print("     position criterion and the settled state meets it: it is bounded above by the")
    print("     shift count, since a belief that falls below half of what the baseline held")
    print("     above half has fallen.)")
    print()


# Text cell 4's mode criteria read the argmax of phi_S*; this block reports whether, under
# "some", the argmax can be found by comparing neighbours alone. It reads STRONG_LAMBDA and
# delta_like_row from Code Cell 2b, so that Part D's rows are the ones Text cell 4b reports.
def peak_locality_report(net, half_widths=HALF_WIDTHS, spacing=NODE_SPACING,
                         atom_ladder=(2, 3, 4, 5, 10, 15, 20, 50, 100, 201),
                         node_counts=(101, 201, 401)):
    """Where the mode of phi_S* under "some" can be found by comparing neighbours alone.

    The mode criteria read the grid node where phi_S* is largest (Text cell 4). A unit
    that exceeds both its neighbours is a local maximum; where phi_S* has exactly one,
    that unit is the mode and no comparison across the grid is needed. And where ell_0
    has exactly one, the mode shift criterion, k* < k0, is the sign of ell_0's slope at
    the mode: k* < k0 exactly when ell_0 still rises from k* to k* + 1. This block counts
    both, and checks the two neighbour rules against the argmax, over every configuration
    the evaluation reports and over the ladders of this cell. It then runs base world priors the
    evaluation does not use, with their mode inside the region "some" excludes, s < 1/2n.
    """
    nodes_for = lambda Z: int(round(2 * Z / spacing)) + 1

    def local_maxima(field):
        # a run of equal values counts once, at its first node (the argmax's tie-break,
        # I12): on a grid with an even node count a base world prior symmetric about zeta = 0 has
        # two equal central nodes, and a strict test would find no maximum at all
        v, peaks, start = field.tolist(), [], 0
        while start < len(v):
            end = start
            while end + 1 < len(v) and v[end + 1] == v[start]:
                end += 1
            if (start == 0 or v[start - 1] < v[start]) and (end == len(v) - 1 or v[end + 1] < v[end]):
                peaks.append(start)
            start = end + 1
        return peaks

    def inspect(probe):
        phi_S = probe.closed_form_fixed_point("some")[0]
        ell_0 = probe.base_log_prior
        peaks, prior_peaks = local_maxima(phi_S), local_maxima(ell_0)
        node, prior_node = int(np.argmax(phi_S)), int(np.argmax(ell_0))
        row = dict(peaks=peaks, one=len(peaks) == 1, prior_one=len(prior_peaks) == 1,
                   node=node, position_rule=None, shift_rule=None)
        if row["one"]:
            k = peaks[0]
            row["position_rule"] = ((float(probe.zeta[k]) < probe.theta_L)
                                    == (float(probe.zeta[node]) < probe.theta_L))
            rises = k + 1 < len(ell_0) and float(ell_0[k + 1]) > float(ell_0[k])
            row["shift_rule"] = rises == (node < prior_node)
        return row

    def tally(label, probes):
        rows = [inspect(p) for p in probes]
        print(f"    {label:<46}{len(rows):>6}{sum(r['one'] for r in rows):>10}"
              f"{sum(r['prior_one'] for r in rows):>10}"
              f"{sum(bool(r['position_rule']) for r in rows):>11}"
              f"{sum(bool(r['shift_rule']) for r in rows):>9}")
        return rows

    rows = {**{f"{name}, Lambda = 8": (prior, {"lexical_strength": 8.0})
               for name, prior in BASE_WORLD_PRIORS.items()},
            **{f"{name}, Lambda = {STRONG_LAMBDA:g}": (prior, {"lexical_strength": STRONG_LAMBDA})
               for name, prior in BASE_WORLD_PRIORS.items()},
            **delta_like_row()}
    configurations = list(rows.values())

    print('APPENDIX A: FINDING THE MODE OF phi_S* UNDER "some" BY NEIGHBOUR COMPARISON')
    print("  A local maximum is a node larger than both neighbours (an end node, than its one;")
    print("  a run of equal values counts once, at its first node, as the argmax breaks ties).")
    print("  'one max' counts configurations where phi_S* has exactly one, 'ell_0 one' the same")
    print("  for the base world prior; the last two columns count where the neighbour rule for each")
    print("  mode criterion returns the argmax's answer (a configuration with more than one")
    print("  local maximum counts as a disagreement).")
    print(f"    {'configurations':<46}{'count':>6}{'one max':>10}{'ell_0 one':>10}"
          f"{'position':>11}{'shift':>9}")
    total = []
    total += tally(f"Part D's {len(rows)} rows, Z ladder ({len(half_widths)} rungs)",
                   [net.respawn(base_prior=p, grid_half_width=Z, num_nodes=nodes_for(Z), **o)
                    for p, o in configurations for Z in half_widths])
    total += tally(f"Part D's {len(rows)} rows, n ladder ({len(atom_ladder)} rungs)",
                   [net.respawn(base_prior=p, num_atoms=n, **o)
                    for p, o in configurations for n in atom_ladder])
    total += tally(f"Part D's {len(rows)} rows, K = {node_counts}",
                   [net.respawn(base_prior=p, num_nodes=K, **o)
                    for p, o in configurations for K in node_counts])
    alphas = [2.0 ** k for k in range(11)]
    lambdas = [2.0 ** k for k in range(1, 12)]
    total += tally(f"Code Cell 4's plane ({len(alphas) * len(lambdas)} cells) at each Z",
                   [net.respawn(base_prior=beta_world_prior(a, 1.0), lexical_strength=l,
                                grid_half_width=Z, num_nodes=nodes_for(Z))
                    for Z in half_widths for a in alphas for l in lambdas])
    print(f"    {'all of the above':<46}{len(total):>6}{sum(r['one'] for r in total):>10}"
          f"{sum(r['prior_one'] for r in total):>10}"
          f"{sum(bool(r['position_rule']) for r in total):>11}"
          f"{sum(bool(r['shift_rule']) for r in total):>9}")
    print()

    cut = float(logistic(-net.theta_L))
    print(f"  A CONTROL: PRIORS THE EVALUATION DOES NOT USE, with their mode inside the region \"some\"")
    print(f"  excludes, s < 1/2n = {cut:.4f}: Beta(1, beta), whose mode in zeta is at s = 1/(1 + beta).")
    print(f"    {'p_0':<14}{'Lambda':>8}{'ell_0 mode s':>14}{'local maxima of phi_S* in s':>40}{'argmax s':>10}")
    for beta in (3.0, 16.0, 64.0, 256.0):
        for strength in (8.0, STRONG_LAMBDA):
            probe = net.respawn(base_prior=beta_world_prior(1.0, beta), lexical_strength=strength)
            row = inspect(probe)
            where = ", ".join(f"{float(logistic(probe.zeta[k])):.4f}" for k in row["peaks"])
            print(f"    {f'Beta(1, {beta:g})':<14}{strength:>8g}{1.0 / (1.0 + beta):>14.4f}"
                  f"{where:>40}{float(logistic(probe.zeta[row['node']])):>10.4f}")
    print()


# Text cell 3 Sec. 1 holds Z and K apart: Z truncates the scale and K resolves it. The two
# ladders above vary n and Z; this one varies K at Z = 6.0, so that the spacing is the only
# thing that moves. K is STIPULATED at 101 in every other cell (I6), and the block reports
# what the four criteria do along the ladder and takes no position on it (B10).
FINE_NODE_COUNTS = (101, 201, 401, 801, 1601)
COARSE_NODE_COUNTS = (101, 81, 61, 51, 41, 31, 25, 21, 17, 15, 13, 11, 9, 7, 5)


def node_count_report(net, fine=FINE_NODE_COUNTS, coarse=COARSE_NODE_COUNTS,
                      reference=801, control_sharpness=0.1):
    """Appendix A: the four criteria at every node count K, at the default half-width.

    Every configuration is the closed-form settled state under "some" (Eqs. 15-16), each
    at its own theta_u* (A9). The statistics are the ones Text cell 4 defines, and the
    all-region they integrate over is {zeta >= theta_L} on the grid, so the region's
    lower edge moves with the nodes. The coarse ladder takes odd K only: an even K ties
    the two central nodes of a base world prior symmetric about zeta = 0.
    """
    roundoff = 1e-12
    keys = ("mas", "map", "mab", "mos", "mop", "mob")
    alphas = [2.0 ** k for k in range(11)]
    lambdas = [2.0 ** k for k in range(1, 12)]
    part_d = {**{f"{name}, Lambda = 8": (prior, {"lexical_strength": 8.0})
                 for name, prior in BASE_WORLD_PRIORS.items()},
              **{f"{name}, Lambda = {STRONG_LAMBDA:g}": (prior, {"lexical_strength": STRONG_LAMBDA})
                 for name, prior in BASE_WORLD_PRIORS.items()},
              **delta_like_row()}

    def verdicts(probe):
        upper = (probe.zeta >= probe.theta_L).astype(probe.dtype)
        mass = lambda field: float((probe.weights * probe.read_out(field) * upper).sum())
        literal = mass(probe.literal_fixed_point("some"))
        phi_S = probe.closed_form_fixed_point("some")[0]
        settled = mass(phi_S)
        node = int(np.argmax(phi_S))
        shift = settled - literal
        row = dict(settled=settled,
                   mas=abs(shift) >= roundoff and shift < 0.0, map=settled < 0.5,
                   mos=node < int(np.argmax(probe.base_log_prior)),
                   mop=float(probe.zeta[node]) < probe.theta_L)
        row["mab"], row["mob"] = row["mas"] and row["map"], row["mos"] and row["mop"]
        return row

    def plane(base, K):
        return {(a, l): verdicts(base.respawn(num_nodes=K, base_prior=beta_world_prior(a, 1.0),
                                              lexical_strength=l))
                for a in alphas for l in lambdas}

    def rows(base, K):
        return {label: verdicts(base.respawn(num_nodes=K, base_prior=p, **o))
                for label, (p, o) in part_d.items()}

    agree = lambda A, B, k: sum(A[c][k] == B[c][k] for c in A)
    agree_d = lambda A, B: sum(A[r][k] == B[r][k] for r in A for k in ("mas", "map", "mos", "mop"))
    say = lambda flag: "met" if flag else "no"
    half_width = float(net.zeta[-1])

    print("APPENDIX A: THE FOUR CRITERIA AT EVERY NODE COUNT K (the third grid axis)")
    print(f"  K is STIPULATED at {len(net.zeta)} in every other cell (I6). Z is held at {half_width:g}, so the")
    print(f"  spacing is 2Z/(K - 1). The all-region is the nodes at zeta >= theta_L = {net.theta_L:.4f};")
    print("  under the grid's trapezoidal weights (build_grid, Code Cell 1) the first of them carries")
    print("  the interval down to the midpoint with the node below it, and that midpoint is the")
    print("  region's lower edge on the grid.")
    print("  Columns mas map mab | mos mop mob are the mass shift, mass position and mass conjunction |")
    print("  the mode shift, mode position and mode conjunction.")
    print()

    references = {K: plane(net, K) for K in (401, reference)}
    floor = {k: agree(references[401], references[reference], k) for k in keys}
    print(f"  THE FLOOR: Code Cell 4's plane at K = 401 against K = {reference}, cells agreeing of "
          f"{len(alphas) * len(lambdas)}")
    print("    " + "  ".join(f"{k} {floor[k]}" for k in keys))
    print()

    # the finer end: Part D's rows, and the plane
    fine_rows = {K: rows(net, K) for K in fine}
    first = fine[0]
    print(f"  THE FINER END, PART D'S {len(part_d)} ROWS: the four statuses at K = {first}, the number of")
    print("  the four that agree with them at each finer K, and P(all | \"some\") at every K.")
    print(f"    {'row':<24}{'mass shift':>11}{'mass position':>14}{'mode shift':>12}{'mode position':>15}"
          + "".join(f"{f'K={K}':>8}" for K in fine[1:]))
    for label in part_d:
        r = fine_rows[first][label]
        same = [sum(fine_rows[K][label][k] == r[k] for k in ("mas", "map", "mos", "mop")) for K in fine[1:]]
        print(f"    {label:<24}{say(r['mas']):>11}{say(r['map']):>14}{say(r['mos']):>12}{say(r['mop']):>15}"
              + "".join(f"{v:>8}" for v in same))
    heading = 'P(all | "some")'
    print(f"    {heading:<24}" + "".join(f"{f'K={K}':>9}" for K in fine))
    for label in part_d:
        print(f"    {label:<24}" + "".join(f"{fine_rows[K][label]['settled']:>9.4f}" for K in fine))
    print()

    planes = {K: (references[K] if K in references else plane(net, K))
              for K in fine if K <= reference}
    print(f"  THE FINER END, CODE CELL 4's PLANE ({len(alphas) * len(lambdas)} cells) at each K.")
    print(f"    {'K':>6}{'mass shift':>12}{'mass position':>15}{'mass both':>11}{'mode shift':>12}"
          f"{'mode position':>15}{'mode both':>11}{'mode not mass':>15}")
    for K, g in planes.items():
        c = {k: sum(v[k] for v in g.values()) for k in keys}
        reversals = sum(v["mob"] and not v["mab"] for v in g.values())
        print(f"    {K:>6}{c['mas']:>12}{c['map']:>15}{c['mab']:>11}{c['mos']:>12}{c['mop']:>15}"
              f"{c['mob']:>11}{reversals:>15}")
    print("    ('mode not mass' as in the half-width plane above: a zero is the subset relation.)")
    moved = {}
    for K, g in planes.items():
        for cell in g:
            for k in keys:
                if g[cell][k] != planes[first][cell][k]:
                    moved.setdefault(cell, set()).add(k)
    print(f"    Cells whose status differs from K = {first} at any finer K, and in which columns:")
    for (a, l), which in sorted(moved.items()):
        print(f"      alpha = {a:g}, Lambda = {l:g}: {' '.join(k for k in keys if k in which)}")
    print()

    # the coarse end, and the same ladder with a smooth exclusion
    def ladder(base, refs, ref_rows, title):
        if title:
            print(title)
        print(f"    {'K':>4}{'spacing':>9}{'nodes in':>10}{'first node':>12}{'lower edge':>12}"
              f"{'mass both':>10}{'mode both':>11}   agree with K = {reference}"
              f"{'':>6}{'Part D':>8}")
        print(f"    {'':>4}{'':>9}{'region':>10}{'- theta_L':>12}{'- theta_L':>12}"
              f"{'':>10}{'':>11}   {'mas map mab | mos mop mob':>26}{'of 36':>9}")
        for K in coarse:
            g, d = plane(base, K), rows(base, K)
            probe = base.respawn(num_nodes=K)
            spacing = float(probe.zeta[1] - probe.zeta[0])
            inside = probe.zeta >= probe.theta_L
            first_node = float(probe.zeta[inside][0])
            a = [agree(g, refs, k) for k in keys]
            print(f"    {K:>4}{spacing:>9.3f}{int(inside.sum()):>10}{first_node - probe.theta_L:>+12.3f}"
                  f"{first_node - spacing / 2 - probe.theta_L:>+12.3f}"
                  f"{sum(v['mab'] for v in g.values()):>10}{sum(v['mob'] for v in g.values()):>11}   "
                  f"{a[0]:>3} {a[1]:>3} {a[2]:>3} | {a[3]:>3} {a[4]:>3} {a[5]:>3}"
                  f"{agree_d(d, ref_rows):>9}")

    ladder(net, references[reference], rows(net, reference),
           f"  THE COARSE END, against K = {reference} (its floor is the first line of this block).")
    print()
    smooth = net.respawn(exclusion_sharpness=control_sharpness)
    smooth_refs = {K: plane(smooth, K) for K in (401, reference)}
    smooth_floor = {k: agree(smooth_refs[401], smooth_refs[reference], k) for k in keys}
    print(f"  A CONTROL: THE SAME LADDER WITH A SMOOTH EXCLUSION, sharpness {control_sharpness:g}, the")
    print("  control of Code Cell 2's Sec. 1 check, against the smooth network at "
          f"K = {reference}.")
    print(f"  Its floor, K = 401 against K = {reference}: "
          + "  ".join(f"{k} {smooth_floor[k]}" for k in keys))
    ladder(smooth, smooth_refs[reference], rows(smooth, reference), "")
    print()


def h1_domain_report(net, alphas=tuple(2.0 ** k for k in range(11)),
                     lambdas=tuple(2.0 ** k for k in range(1, 12))):
    """Sec. 4.1's hypothesis over its domain: on Code Cell 4's Beta(alpha, 1) plane, the cells
    where the entry for "no" holds (leak < 1/2, Eq. 40), and in how many of them the mode of
    phi_S* under "some" lies outside the cell of "all". Then what moves that mode as Z widens.

    The five readings of the second table, at each Z with the spacing held:
      model      the network at its own theta_u*(Z)                      (Eqs. 15-16, B2)
      theta6     theta_u held at its Z = 6 value
      limit      the large-gain limit of Eq. (24), which has no theta_u
      Z6 field   the Z = 6 utility field, same polynomials and coefficients, extended onto
                 the wider grid and added to the tempered control
      Z6 basis   the Z = 6 basis polynomials, not re-orthonormalized, with the limit's
                 projection recomputed over the wider grid (general Gram matrix)."""
    def poly_basis(zeta, weights):
        # Gram-Schmidt of 1, zeta, zeta^2 under W, as code cell 1 builds B, kept as
        # coefficients on (1, zeta, zeta^2) so that it can be evaluated on another grid
        raw = [np.ones_like(zeta), zeta, zeta ** 2]
        unit = np.eye(3, dtype=zeta.dtype)
        vectors, coefs = [], []
        for v, c in zip(raw, unit):
            for p, pc in zip(vectors, coefs):
                a = np.sum(weights * v * p)
                v, c = v - a * p, c - a * pc
            norm = np.sqrt(np.sum(weights * v * v))
            vectors.append(v / norm)
            coefs.append(c / norm)
        return coefs[1:]

    def evaluate(coefs, zeta):
        return np.stack([c[0] + c[1] * zeta + c[2] * zeta ** 2 for c in coefs], axis=1)

    def outside(probe, field):
        return float(probe.zeta[int(np.argmax(field))]) < probe.theta_L

    def holds(probe):
        belief = probe.read_out(probe.closed_form_fixed_point("no")[0])
        excluded = exclusion_indicator("no", probe.zeta, probe.theta_L)
        return float((probe.weights * belief * excluded).sum()) < 0.5

    grids = [(Z, int(round(2 * Z / NODE_SPACING)) + 1) for Z in HALF_WIDTHS]
    grids += [(6.0, K) for K in (201, 401)]
    print("APPENDIX A: SEC. 4.1's HYPOTHESIS OVER ITS DOMAIN. Code Cell 4's Beta(alpha, 1) plane; the")
    print("  domain is the cells where the entry for \"no\" holds, leak < 1/2 (Eq. 40); 'outside' counts")
    print("  the domain cells whose mode of phi_S* under \"some\" lies outside the cell of \"all\";")
    print("  'literal inside' those where the literal listener's mode lies inside it, and 'moved out'")
    print("  those of these whose settled mode lies outside.")
    print(f"    {'Z':>6}{'K':>5}{'domain':>8}{'outside':>9}{'literal inside':>16}{'moved out':>11}   domain cells not outside")
    for Z, K in grids:
        base = net.respawn(grid_half_width=Z, num_nodes=K)
        dom = out = lit_in = moved = 0
        misses = []
        for a in alphas:
            for lam in lambdas:
                probe = base.respawn(base_prior=beta_world_prior(a, 1.0), lexical_strength=lam)
                if not holds(probe):
                    continue
                dom += 1
                o = outside(probe, probe.closed_form_fixed_point("some")[0])
                li = not outside(probe, probe.literal_fixed_point("some"))
                out += o
                lit_in += li
                moved += (li and o)
                if not o:
                    misses.append((a, lam))
        listed = (", ".join(f"({a:g}, {l:g})" for a, l in misses) if len(misses) <= 3
                  else f"{len(misses)} cells")
        print(f"    {Z:>6.1f}{K:>5}{dom:>8}{out:>9}{lit_in:>16}{moved:>11}   {listed or 'none'}")
    print()

    print("  WHAT MOVES THE MODE AS Z WIDENS, over the same domain at each Z (spacing held): the")
    print("  domain cells whose mode lies outside the cell of \"all\", by reading (see the docstring).")
    print(f"    {'Z':>6}{'domain':>8}{'model':>8}{'theta6':>8}{'limit':>8}{'Z6 field':>10}{'Z6 basis':>10}")
    ref = net.respawn(grid_half_width=6.0, num_nodes=101)
    coefs6 = poly_basis(ref.zeta, ref.weights)
    counts = {Z: [0] * 6 for Z, _ in grids[:len(HALF_WIDTHS)]}
    for a in alphas:
        for lam in lambdas:
            six = ref.respawn(base_prior=beta_world_prior(a, 1.0), lexical_strength=lam)
            theta6 = six.theta_u
            literal6 = six.base_log_prior - six.lexical_field("some")
            k6 = evaluate(coefs6, six.zeta).T @ (six.weights * literal6)
            for Z, K in grids[:len(HALF_WIDTHS)]:
                probe = net.respawn(grid_half_width=Z, num_nodes=K,
                                    base_prior=beta_world_prior(a, 1.0), lexical_strength=lam)
                if not holds(probe):
                    continue
                literal = probe.base_log_prior - probe.lexical_field("some")
                tempered = literal / 2
                held = probe.respawn(theta_u=theta6)
                B = probe.basis
                frozen = evaluate(coefs6, probe.zeta)
                gram = frozen.T @ (probe.weights[:, None] * frozen)
                readings = (
                    probe.closed_form_fixed_point("some")[0],
                    held.closed_form_fixed_point("some")[0],
                    tempered + 0.5 * B @ (B.T @ (probe.weights * literal)),
                    tempered + 0.5 * frozen @ k6,
                    tempered + 0.5 * frozen @ np.linalg.solve(
                        gram, frozen.T @ (probe.weights * literal)),
                )
                c = counts[Z]
                c[0] += 1
                for i, field in enumerate(readings):
                    c[i + 1] += outside(probe, field)
    for Z, _ in grids[:len(HALF_WIDTHS)]:
        d, *r = counts[Z]
        print(f"    {Z:>6.1f}{d:>8}" + "".join(f"{x:>8}" for x in r[:3])
              + "".join(f"{x:>10}" for x in r[3:]))
    print()


# `granularity_report` runs a ladder in n, and a ladder brackets a change of status. The block
# below runs every n on a range and reports where the mode position criterion is first met
# under "some". It reads delta_like_row from Code Cell 2b, as `peak_locality_report` does.
ATOM_SETTINGS = ((512.0, 6.0), (128.0, 6.0), (32.0, 6.0), (8.0, 6.0),
                 (512.0, 5.0), (512.0, 7.0), (512.0, 8.0))      # (Lambda, Z)


def atoms_threshold_report(net, settings=ATOM_SETTINGS, top=40, detail_top=12,
                           spacing=NODE_SPACING):
    """The least n at which the mode position criterion of Text cell 4 is met under "some".

    Every n from 2 to `top` that the grid admits (theta_L < Z) is run, at each setting
    (Lambda, Z) and under Part D's four base world priors and Text cell 4b's delta-like one. A
    setting's entry is the least n at which the mode of phi_S* lies outside the cell of "all",
    zeta < theta_L. The half-width is varied at the default grid's node spacing, as in
    `half_width_report`, so that truncation moves and resolution does not.

    An entry of the lexicon holds where its leak is below 1/2 (Eq. 40). '*' marks a least n at
    which the largest leak over the three utterances is not below 1/2.

    n is STIPULATED at 10 in every other cell (O1), and n is resolved here only as finely as
    the grid resolves theta_L (see `granularity_report`).

    This cell reports statuses and takes no position on what any of them means
    (Text cell 4, B10).
    """
    priors = {**BASE_WORLD_PRIORS,
              **{name: prior for name, (prior, _) in delta_like_row().items()}}
    met = lambda flag: "met" if flag else "no"
    to_s = lambda value: 1.0 / (1.0 + math.exp(-value))

    def probe_at(atoms, strength, Z, prior):
        return net.respawn(num_atoms=atoms, lexical_strength=strength, base_prior=prior,
                           grid_half_width=Z, num_nodes=int(round(2 * Z / spacing)) + 1)

    def outside(p, field):
        return float(p.zeta[int(np.argmax(field))]) < p.theta_L

    def holds(p):
        leaks = []
        for y in UTTERANCES:
            belief = p.read_out(p.closed_form_fixed_point(y)[0])
            excluded = exclusion_indicator(y, p.zeta, p.theta_L)
            leaks.append(float((p.weights * belief * excluded).sum()))
        return max(leaks) < 0.5

    def least(strength, Z, prior):
        admitted = [a for a in range(2, top + 1) if math.log(2 * a - 1) < Z]
        status = []
        for atoms in admitted:
            p = probe_at(atoms, strength, Z, prior)
            status.append(outside(p, p.closed_form_fixed_point("some")[0]))
        if not any(status):
            return None, True, False
        first = status.index(True)
        return (admitted[first], holds(probe_at(admitted[first], strength, Z, prior)),
                not all(status[first:]))

    print("APPENDIX A: THE LEAST n AT WHICH THE MODE POSITION CRITERION IS MET UNDER \"some\" (Eq. A5)")
    print(f"  n is STIPULATED at 10 in every other cell (O1). Every n from 2 to {top} that the grid admits")
    print("  (theta_L < Z) is run. An entry is the least n at which the mode of phi_S* lies outside the")
    print("  cell of \"all\", zeta < theta_L. '*' marks a least n at which an entry of the lexicon does")
    print("  not hold (largest leak over the three utterances not below 1/2, Eq. 40). K keeps the")
    print("  default grid's node spacing.")
    print(f"    {'Lambda':>6}{'Z':>6}{'K':>5}" + "".join(f"{name:>13}" for name in priors))
    unmet_again = 0
    for strength, Z in settings:
        cells = []
        for name, prior in priors.items():
            atoms, held, again = least(strength, Z, prior)
            unmet_again += again
            record("least n", f"Lambda {strength:g}, Z {Z:g}", name,
                   value={"n": atoms, "entries hold": held})
            cells.append(f"{'none' if atoms is None else atoms}{'' if held else '*'}")
        print(f"    {strength:>6g}{Z:>6.1f}{int(round(2 * Z / spacing)) + 1:>5}"
              + "".join(f"{cell:>13}" for cell in cells))
    record("least n", "top", value=top)
    record("least n", "unmet again", value=unmet_again)
    print(f"  entries at which the criterion, once met, is unmet at a larger n up to {top}: "
          f"{unmet_again} of {len(settings) * len(priors)}")
    print()

    strength, Z = settings[0]
    print(f"  AROUND THE LEAST n, at Lambda = {strength:g}, Z = {Z:g}: the mode position criterion for the")
    print("  mode of phi_S* under \"some\", and in brackets the same for the literal listener's mode.")
    print(f"    {'n':>4}{'theta_L':>9}" + "".join(f"{name:>13}" for name in priors))
    for atoms in range(2, detail_top + 1):
        cells = []
        for prior in priors.values():
            p = probe_at(atoms, strength, Z, prior)
            settled = outside(p, p.closed_form_fixed_point("some")[0])
            literal = outside(p, p.literal_fixed_point("some"))
            cells.append(f"{met(settled)} [{met(literal)}]")
        print(f"    {atoms:>4}{p.theta_L:>9.4f}" + "".join(f"{cell:>13}" for cell in cells))
    print()

    print(f"  THE DEFAULT BASE WORLD PRIOR at Lambda = {strength:g}, Z = {Z:g}: the mode of phi_S* and the")
    print("  lower end of the cell of \"all\", both in s, and the q-mass on the cell.")
    print(f"    {'n':>4}{'theta_L':>9}{'mode (s)':>10}{'cell from (s)':>15}{'P(all | some)':>15}{'theta_u*':>11}")
    for atoms in range(2, detail_top + 1):
        p = probe_at(atoms, strength, Z, priors["gaussian"])
        settled = p.closed_form_fixed_point("some")[0]
        upper = (p.zeta > p.theta_L).astype(p.dtype)
        mass = float((p.weights * p.read_out(settled) * upper).sum())
        record("least n", "gaussian by n", str(atoms), value={
            "mode s": to_s(float(p.zeta[int(np.argmax(settled))])), "P(all | some)": mass})
        print(f"    {atoms:>4}{p.theta_L:>9.4f}{to_s(float(p.zeta[int(np.argmax(settled))])):>10.4f}"
              f"{to_s(p.theta_L):>15.4f}{mass:>15.4f}{float(p.theta_u):>11.1f}")
    print()


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global evaluation_network
    evaluation_network = network
    utterance_level_report(evaluation_network)
    granularity_report(evaluation_network)
    half_width_report(evaluation_network)
    peak_locality_report(evaluation_network)
    node_count_report(evaluation_network)
    h1_domain_report(evaluation_network)
    atoms_threshold_report(evaluation_network)
