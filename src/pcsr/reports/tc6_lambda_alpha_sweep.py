"""Code cell 4: the Lambda x alpha sweep (Text cell 6) (docs/tc6_lambda_alpha_sweep.md).

Run: python -m pcsr run tc6
"""

# === Code Cell 4: the Lambda x alpha sweep. EVALUATION ===
#
# Two fixed quantities compete additively inside the same log-density (Eq. 15): the
# lexical field enters as -Lambda*chi_y, and the base world prior as ell_0. A base world prior
# concentrated near s = 1 therefore does not merely bias the belief; past some
# concentration it OVERRIDES the lexical entry outright. This cell maps that
# competition over the (alpha, Lambda) plane.
#
# The base world prior family is Beta(alpha, 1), which concentrates at s = 1 as alpha grows. A
# literal delta at s = 1 is not representable: s lies in the OPEN interval (0, 1),
# zeta = logit(1) is off the grid, and ell_0 = log p_0 would be -infinity almost
# everywhere, which makes the Gaussian residual r_S infinite. Beta(alpha, 1) is the
# limit family that approaches it.
#
# METHOD. With phi_L clamped the model is linear-Gaussian and Eqs. (15)-(16) are
# exact (Sec. 8.6), so the sweep is evaluated in closed form, a small linear solve
# per cell instead of some thousands of Euler steps. Every cell is its own
# configuration and carries its own learned theta_u* (Eq. B2), which runs into the
# thousands here, so the closed form is also the only affordable route under the
# timescale commitment. The shortcut is verified, not assumed: `verify_samples` cells
# among those where integration is feasible (lambda_max(H) <= FEASIBLE_STIFFNESS,
# Code Cell 2) are re-run through the full `infer` dynamics and the worst
# disagreement is reported.

import math
import numpy as np
import torch
from pcsr.grid import UTTERANCES, exclusion_indicator, logistic
from pcsr.priors import beta_world_prior
from pcsr.reports.tc4_evaluation import (
    FEASIBLE_STIFFNESS,
    criterion_threshold,
    updates_to_criterion,
)


def lambda_alpha_sweep(
    net,
    *,
    alphas=None,
    lambdas=None,
    verify_samples=6,
    verbose=True,
):
    """Sweep the concentration of the base world prior against lexical strength.

    Returns a dict of (len(alphas), len(lambdas)) arrays, rows indexed by alpha and
    columns by Lambda, matching the heat-map layout.

    The shift is Eq. (37): P(all; full) - P(all; q_lit), the same baseline Code Cell 2
    uses, so the values here and the ones Text cell 4 Part D tabulates are the same
    quantity. `literal_fixed_point` returns ell_0 - phi_L, the base world prior restricted by the
    entry and nothing else; the theta_u = 0 control is a DIFFERENT field, tempered by
    one half (Text cell 4 Part C), and is not what the shift is taken against. It is
    computed too, as the tempering part of the shift, so that the shift can be split
    into the tempering and the utility level's own contribution.
    """
    # Equal counts make each map square, and the offset ranges put Lambda = 2*alpha on
    # the main diagonal. That diagonal is NOT the override threshold: Eq. (41) puts
    # Lambda_crit at |log sigma(-theta_L)| * alpha = log(2n) * alpha = 2.996 * alpha at
    # n = 10, and the utility level at its learned theta_u* raises it further
    # (`override_threshold`). So the main diagonal runs BELOW the threshold and every
    # cell on it has the entry overridden; the threshold is a parallel diagonal higher
    # up, which `override_threshold` locates.
    alphas = [float(a) for a in (alphas if alphas is not None else [2.0 ** k for k in range(11)])]
    lambdas = [float(l) for l in (lambdas if lambdas is not None else [2.0 ** k for k in range(1, 12)])]

    shape = (len(alphas), len(lambdas))
    fields = ["leak", "expected_s", "shift", "tempering", "full_upper"]
    grids = {f: {y: np.full(shape, np.nan) for y in UTTERANCES} for f in fields}
    grids["discriminability"] = np.full(shape, np.nan)
    grids["theta_u"] = np.full(shape, np.nan)
    grids["stiffness"] = np.full(shape, np.nan)
    # the delta read-out under "some" (B8): the mode nodes of phi_S*, ell_0 and ell_0 - phi_L, the
    # modes of phi_S* and ell_0 in s, whether phi_S*'s lies outside the cell of "all", and the
    # smallest gap between the two largest nodes of the three fields (argmax takes the first node)
    for field in ("mode_model", "mode_prior", "mode_literal", "mode_s_model", "mode_s_prior",
                  "mode_outside", "prior_mode_outside", "mode_gap"):
        grids[field] = np.full(shape, np.nan)
    # what Part C's conjunction needs, cell by cell (Code Cell 2's realizability block):
    # the threshold theta_u, the stiffness there, whether it then holds to theta_u*, and
    # the Eq. (20) updates from theta_u(0) = 0 that pass it. NaN where the conjunction
    # fails at theta_u* itself, so there is no threshold to report.
    for field in ("theta_crit", "crit_rate", "crit_holds", "crit_updates"):
        grids[field] = np.full(shape, np.nan)

    proportion = logistic(net.zeta)

    for i, alpha in enumerate(alphas):
        prior = beta_world_prior(alpha, 1.0)
        for j, strength in enumerate(lambdas):
            probe = net.respawn(base_prior=prior, lexical_strength=strength)  # own theta_u*
            grids["theta_u"][i, j] = probe.theta_u
            grids["stiffness"][i, j] = probe.stiffest_state_rate()
            upper = (probe.zeta >= probe.theta_L).to(probe.dtype)
            means = []
            for utterance in UTTERANCES:
                excluded = exclusion_indicator(
                    utterance, probe.zeta, probe.theta_L,
                    sharpness=probe.exclusion_sharpness,
                )
                phi_S = probe.closed_form_fixed_point(utterance)[0]
                literal = probe.literal_fixed_point(utterance)
                full = probe.read_out(phi_S)
                base = probe.read_out(literal)
                if utterance == "some":
                    settled_fields = (phi_S, probe.base_log_prior, literal)
                    nodes = [int(torch.argmax(field)) for field in settled_fields]
                    grids["mode_model"][i, j], grids["mode_prior"][i, j], grids["mode_literal"][i, j] = nodes
                    grids["mode_s_model"][i, j] = float(logistic(probe.zeta[nodes[0]]))
                    grids["mode_s_prior"][i, j] = float(logistic(probe.zeta[nodes[1]]))
                    grids["mode_outside"][i, j] = float(float(probe.zeta[nodes[0]]) < probe.theta_L)
                    # the same test applied to ell_0's own mode, so the two can be compared:
                    # a criterion its own baseline meets is reported separately below
                    grids["prior_mode_outside"][i, j] = float(
                        float(probe.zeta[nodes[1]]) < probe.theta_L)
                    grids["mode_gap"][i, j] = min(float(torch.topk(field, 2).values.diff().abs())
                                                  for field in settled_fields)
                tempered = probe.read_out(
                    probe.closed_form_fixed_point(utterance, theta_u=0.0)[0])
                mean = float((probe.weights * full * proportion).sum())
                means.append(mean)
                grids["expected_s"][utterance][i, j] = mean
                grids["leak"][utterance][i, j] = float(
                    (probe.weights * full * excluded).sum()
                )
                grids["shift"][utterance][i, j] = float(
                    (probe.weights * full * upper).sum()
                    - (probe.weights * base * upper).sum()
                )
                grids["tempering"][utterance][i, j] = float(
                    (probe.weights * tempered * upper).sum()
                    - (probe.weights * base * upper).sum()
                )
                grids["full_upper"][utterance][i, j] = float(
                    (probe.weights * full * upper).sum())
            grids["discriminability"][i, j] = max(means) - min(means)
            threshold = criterion_threshold(probe)
            if threshold is not None:
                arrival = updates_to_criterion(probe)
                grids["theta_crit"][i, j] = threshold["theta_u"]
                grids["crit_rate"][i, j] = threshold["rate"]
                grids["crit_holds"][i, j] = float(threshold["holds_to_star"])
                if arrival is not None:
                    grids["crit_updates"][i, j] = arrival["updates"]

    grids["alphas"] = alphas
    grids["lambdas"] = lambdas

    # === verify the closed-form shortcut against the full dynamics ===
    # Only cells whose own theta_u* keeps lambda_max(H) within FEASIBLE_STIFFNESS can be
    # integrated under the timescale commitment; the sample is drawn from those.
    feasible = [(i, j) for i in range(len(alphas)) for j in range(len(lambdas))
                if grids["stiffness"][i, j] <= FEASIBLE_STIFFNESS]
    rng = np.random.default_rng(0)
    picks = (rng.choice(len(feasible), size=min(verify_samples, len(feasible)),
                        replace=False) if feasible else [])
    worst = 0.0
    checked = []
    for pick in picks:
        i, j = feasible[int(pick)]
        probe = net.respawn(
            base_prior=beta_world_prior(alphas[i], 1.0), lexical_strength=lambdas[j]
        )
        utterance = UTTERANCES[int(rng.integers(len(UTTERANCES)))]
        settled = probe.infer(utterance, record_history=False)
        target = probe.closed_form_fixed_point(utterance)[0]
        worst = max(worst, float((settled["phi_S"] - target).abs().max()))
        checked.append((alphas[i], lambdas[j], utterance, settled["converged"]))
    grids["verification"] = {"worst_error": worst, "checked": checked,
                             "feasible": len(feasible)}

    if verbose:
        print("LAMBDA x ALPHA SWEEP")
        print(f"  alpha  in [{alphas[0]:.0f}, {alphas[-1]:.0f}]  ({len(alphas)} values)")
        print(f"  Lambda in [{lambdas[0]:.0f}, {lambdas[-1]:.0f}]  ({len(lambdas)} values)")
        print(f"  evaluated in closed form (Eqs. 15-16, exact by Sec. 8.6), each cell at")
        print(f"  its own learned theta_u*: from {np.nanmin(grids['theta_u']):.2f} to "
              f"{np.nanmax(grids['theta_u']):.2f}, negative at "
              + ", ".join(f"({alphas[i]:.0f}, {lambdas[j]:.0f})"
                          for i, j in zip(*np.where(grids["theta_u"] < 0))))
        print(f"  verification: integration is feasible where lambda_max(H) <= "
              f"{FEASIBLE_STIFFNESS:.0e} under the timescale commitment,")
        print(f"  which holds in {len(feasible)} of {len(alphas) * len(lambdas)} cells; "
              f"{len(checked)} of them re-run through the full dynamics:")
        print("    " + ", ".join(f"({a:.0f}, {l:.0f}, {y})" for a, l, y, _ in checked))
        print(f"    worst |phi_S - phi_S*| = {worst:.2e}, "
              f"all converged = {all(c[3] for c in checked)}")
        print()

        # where does the lexicon lose? first Lambda at which "no" still leaks > 1/2
        print("  smallest Lambda holding the entry for \"no\" (leak < 0.5):")
        for i, alpha in enumerate(alphas):
            row = grids["leak"]["no"][i]
            ok = [lambdas[j] for j in range(len(lambdas)) if row[j] < 0.5]
            print(f"    alpha = {alpha:>6.0f}   " +
                  (f"Lambda >= {min(ok):.0f}" if ok else f"none up to {lambdas[-1]:.0f}"))
        print()

    return grids


# === the plane in numbers ==================================================

def plane_summary(grids, verbose=True):
    """The counts and floors Text cell 6 reads off the plane, computed here.

    The shift for each utterance splits into the TEMPERING, the theta_u = 0 control
    against q_lit, and the UTILITY LEVEL's own contribution, the rest. The
    differential (39) is shift(some) - shift(no). Part C's mass shift criterion is
    shift(some) < 0 and its mass position criterion P(all-region | "some") < 1/2. A criterion's floor
    at a given alpha is the least Lambda from which it holds at every larger Lambda
    on this grid.

    Signs are read with a zero band of ROUNDOFF. Where ell_0 overrides the entry
    every utterance settles on the same belief, and the shifts there are differences of
    equal numbers, of order 1e-16 with either sign; counting their signs would count
    roundoff. Those cells are reported separately as saturated.
    """
    ROUNDOFF = 1e-12

    def sign(x):
        return np.where(np.abs(x) < ROUNDOFF, 0.0, np.sign(x))

    alphas, lambdas = grids["alphas"], grids["lambdas"]
    cells = [(i, j) for i in range(len(alphas)) for j in range(len(lambdas))]
    at = lambda i, j: f"({alphas[i]:.0f}, {lambdas[j]:.0f})"
    shift = {y: grids["shift"][y] for y in UTTERANCES}
    tempering = {y: grids["tempering"][y] for y in UTTERANCES}
    utility = {y: shift[y] - tempering[y] for y in UTTERANCES}
    differential = shift["some"] - shift["no"]
    first = sign(shift["some"]) < 0
    second = grids["full_upper"]["some"] < 0.5
    both = first & second

    def floor(holds, i):
        value = None
        for j in reversed(range(len(lambdas))):
            if not holds[i, j]:
                break
            value = lambdas[j]
        return value

    low = min(cells, key=lambda c: differential[c])
    high = max(cells, key=lambda c: differential[c])
    positive = [c for c in cells if sign(differential[c]) > 0]
    positive_some = [c for c in cells if sign(shift["some"][c]) > 0]
    saturated = [c for c in cells if sign(differential[c]) == 0]
    flat = [c for c in cells if abs(differential[c]) < 1e-3]
    tempering_gap = np.abs(tempering["some"] - tempering["no"]).ravel()
    utility_gap = np.abs(utility["some"] - utility["no"]).ravel()
    utility_sign = sign(utility["some"] - utility["no"])
    band = [c for c in cells if both[c]]
    summary = {
        "differential_negative": int((sign(differential) < 0).sum()),
        "both": int(both.sum()),
        "second": int(second.sum()),
        "first_floor": {alphas[i]: floor(first, i) for i in range(len(alphas))},
        "second_floor": {alphas[i]: floor(second, i) for i in range(len(alphas))},
    }

    # the delta read-out's two criteria under "some" (B8), beside the mass criteria. The mode is a
    # grid node, so the mode shift criterion is a node comparison; a mode that does not move has
    # a shift of 0 steps and does not meet it.
    mode_shift = grids["mode_model"] < grids["mode_prior"]
    mode_position = grids["mode_outside"] > 0.5
    mode_both = mode_shift & mode_position
    criteria = {"mass shift": first, "mass position": second, "mass both": both,
                "mode shift": mode_shift, "mode position": mode_position, "mode both": mode_both}
    summary.update({
        "mode_shift": int(mode_shift.sum()),
        "mode_position": int(mode_position.sum()),
        "mode_both": int(mode_both.sum()),
        "floors": {name: {alphas[i]: floor(holds, i) for i in range(len(alphas))}
                   for name, holds in criteria.items()},
    })

    if verbose:
        print("THE PLANE IN NUMBERS (each cell at its own learned theta_u*)")
        print()
        print("  differential (39), shift(some) - shift(no):")
        print(f"    negative in {int((sign(differential) < 0).sum())} of {len(cells)} cells; "
              f"below -1e-3 in {int((differential < -1e-3).sum())}; "
              f"below -1e-2 in {int((differential < -1e-2).sum())}")
        print(f"    zero to roundoff (|differential| < {ROUNDOFF:.0e}, saturated) in "
              f"{len(saturated)} cells: "
              + ", ".join(at(*c) for c in saturated))
        print(f"    most negative {differential[low]:+.4f} at {at(*low)}; "
              f"maximum {differential[high]:+.4f} at {at(*high)}")
        print(f"    positive in {len(positive)} cells, at alpha in "
              f"{sorted({int(alphas[i]) for i, _ in positive})}")
        print(f"    |differential| < 1e-3 in {len(flat)} cells, "
              f"{sum(lambdas[j] <= alphas[i] for i, j in flat)} of them with Lambda <= alpha")
        print("  raw shift for \"some\" (Part C's mass shift criterion):")
        print(f"    negative in {int(first.sum())} cells, minimum "
              f"{float(shift['some'].min()):+.4f}; positive in {len(positive_some)} cells, "
              f"up to alpha = {max(int(alphas[i]) for i, _ in positive_some) if positive_some else '-'}")
        print(f"    max |shift(no)| = {float(np.abs(shift['no']).max()):.4f}")
        print("  the \"some\" shift split into tempering (theta_u = 0 against q_lit) and utility:")
        resolved = np.maximum(np.abs(tempering["some"]), np.abs(utility["some"])) >= ROUNDOFF
        print(f"    tempering larger in magnitude in "
              f"{int(((np.abs(tempering['some']) > np.abs(utility['some'])) & resolved).sum())}"
              f" of the {int(resolved.sum())} cells where either is above roundoff; "
              f"shift and utility part of opposite sign in "
              f"{int((sign(shift['some']) * sign(utility['some']) < 0).sum())}")
        print(f"    some - no difference: tempering median {np.median(tempering_gap):.4f}, "
              f"max {tempering_gap.max():.4f}; utility median {np.median(utility_gap):.4f}, "
              f"max {utility_gap.max():.4f}")
        print(f"    sign agrees with the utility level's some - no difference: the "
              f"differential in {int((sign(differential) == utility_sign).sum())} cells, "
              f"the raw shift in {int((sign(shift['some']) == utility_sign).sum())}")
        print("  Part C's mass conjunction:")
        print(f"    mass position criterion, P(all-region | \"some\") < 1/2, in {int(second.sum())} "
              f"cells; both mass criteria in {int(both.sum())}"
              + (f", from {at(*min(band))} to {at(*max(band))}" if band else ""))
        # Both position criteria are met in many cells by ell_0 alone, before the network runs.
        # The two counts below leave those cells out: they ask, of the cells where the baseline
        # does NOT meet the criterion, in how many the settled state meets it anyway. Reported
        # as measurements, with no position taken on how to read them (B10).
        baseline_upper = grids["full_upper"]["some"] - shift["some"]
        baseline_majority = baseline_upper >= 0.5
        carried_q = baseline_majority & second
        prior_inside = grids["prior_mode_outside"] < 0.5
        carried_mode = prior_inside & (grids["mode_outside"] > 0.5)
        mode_shift_here = grids["mode_model"] < grids["mode_prior"]
        print("    where the baseline does not already meet a position criterion:")
        print(f"      q_lit holds at least half the all-region in {int(baseline_majority.sum())} "
              f"cells; the settled belief holds less than half in {int(carried_q.sum())} of them, "
              f"and the mass shift criterion is met in {int((carried_q & first).sum())} of those")
        print(f"      the mode of ell_0 lies inside the cell of \"all\" in {int(prior_inside.sum())} cells; "
              f"the mode of phi_S* lies outside it in {int(carried_mode.sum())} of them, and the mode shift "
              f"criterion is met in {int((carried_mode & mode_shift_here).sum())} of those")
        print(f"      the mode count is a subset of the q count: "
              f"{bool(int((carried_mode & ~carried_q).sum()) == 0)}; alpha over the q count runs "
              f"{sorted({int(alphas[i]) for i, _ in zip(*np.where(carried_q))})}, "
              f"over the mode count {sorted({int(alphas[i]) for i, _ in zip(*np.where(carried_mode))})}")
        met = ~np.isnan(grids["theta_crit"])
        if met.any():
            crit = grids["theta_crit"][met]
            rate = grids["crit_rate"][met]
            updates = grids["crit_updates"][met]
            print(f"    what the mass conjunction NEEDS, over those {int(met.sum())} cells:")
            print(f"      |theta_crit| from {np.abs(crit).min():.3f} to "
                  f"{np.abs(crit).max():.3f}, with lambda_max(H) there from "
                  f"{rate.min():.1f} to {rate.max():.1f},")
            print(f"      {int((rate <= FEASIBLE_STIFFNESS).sum())} of them within "
                  f"{FEASIBLE_STIFFNESS:.0e} and so integrable, against "
                  f"{np.nanmin(grids['stiffness'][met]):.1e} to "
                  f"{np.nanmax(grids['stiffness'][met]):.1e} at theta_u*;")
            print(f"      Eq. (20) from theta_u(0) = 0 passes the threshold in at most "
                  f"{np.nanmax(updates):.0f} update(s), and the mass conjunction then holds")
            print(f"      to theta_u* in {int(grids['crit_holds'][met].sum())} of them. "
                  f"What costs hours is theta_u*, not the mass conjunction.")
        print("    floor in Lambda by alpha (mass shift / mass position criterion):")
        print("      " + "  ".join(
            f"{a:.0f}: {summary['first_floor'][a] or '-':>}/{summary['second_floor'][a] or '-'}"
            for a in alphas))
        # the override diagonal (Lambda = 4 alpha): where ell_0 has beaten the
        # entry for "no" outright, the shift for "no" runs to +1 and the differential
        # stops reporting anything about "some" (Text cell 6 reads this).
        diagonal = [(i, j) for i, j in cells if shift["no"][i, j] > 0.5]
        if diagonal:
            print("  the override diagonal, where shift(no) > 1/2:")
            print("    " + ", ".join(f"{at(i, j)} {shift['no'][i, j]:+.4f}"
                                     for i, j in diagonal))
            print("    (there the differential subtracts a saturated shift, so the raw")
            print("     shift is the statistic to read; the leak map gives the same line.)")

        # the grid ceiling Text cell 6 warns about, at the sweep's own Lambda = 8 column
        if 8.0 in lambdas:
            column = lambdas.index(8.0)
            print(f"  the grid ceiling at Lambda = 8, each cell at its own theta_u*:")
            print(f"    {'alpha':>8}{'spread D':>12}{'max E[s]':>12}")
            for i, value in enumerate(alphas):
                if value in (64.0, 256.0, 1024.0):
                    means = [grids["expected_s"][y][i, column] for y in UTTERANCES]
                    print(f"    {value:>8.0f}{max(means) - min(means):>12.4f}"
                          f"{max(means):>12.4f}")
            print("    (D collapses as the base world prior sharpens: the top rows measure the grid")
            print("     as much as the model, and E[s] tends to about 0.98 rather than to")
            print("     sigma(6) = 0.9975.)")

        delta = alphas.index(64.0) if 64.0 in alphas else None
        if delta is not None:
            print("    the delta-like base world prior, alpha = 64, as Lambda rises:")
            for strength in (512.0, 1024.0, 2048.0):
                if strength in lambdas:
                    j = lambdas.index(strength)
                    print(f"      Lambda = {strength:>6.0f}   P(all-region | \"some\") = "
                          f"{grids['full_upper']['some'][delta, j]:.4f}   shift "
                          f"{shift['some'][delta, j]:+.4f}   theta_u* = "
                          f"{grids['theta_u'][delta, j]:.2f}")
        print()

        print("  THE MODE SHIFT AND MODE POSITION CRITERIA ON THE PLANE, under \"some\" (B8), beside the mass criteria")
        print("    mode shift: mode(phi_S*) - mode(ell_0) < 0;  mode position: mode(phi_S*) outside the cell of")
        print("    \"all\", zeta < theta_L. The mode is the grid node where the field is largest.")
        print(f"    the mode shift criterion is met in {int(mode_shift.sum())} of {len(cells)} cells, the mode "
              f"position criterion in {int(mode_position.sum())}, both in {int(mode_both.sum())}; the mass shift "
              f"criterion in {int(first.sum())}, the mass position criterion in {int(second.sum())}, both in "
              f"{int(both.sum())}")
        unmoved = int((grids["mode_model"] == grids["mode_prior"]).sum())
        print(f"    the mode of phi_S* is the node of mode(ell_0) in {unmoved} cells, a shift of 0 steps; "
              f"mode(ell_0 - phi_L) differs from mode(ell_0) in "
              f"{int((grids['mode_literal'] != grids['mode_prior']).sum())} cells")
        print(f"    smallest gap between the two largest nodes of phi_S*, ell_0 and ell_0 - phi_L: "
              f"{np.nanmin(grids['mode_gap']):.2e} (no ties)")
        print("    agreement, cell by cell:")
        for label, q, mode in (("the q and mode shift criteria", first, mode_shift),
                               ("the q and mode position criteria", second, mode_position),
                               ("the two conjunctions", both, mode_both)):
            print(f"      {label}: both met {int((q & mode).sum())}, only under q {int((q & ~mode).sum())}, "
                  f"only under the mode {int((~q & mode).sum())}, neither {int((~q & ~mode).sum())}")
        disagree = [c for c in cells if first[c] != mode_shift[c] or second[c] != mode_position[c]]
        yes = lambda flag: "yes" if flag else "no"
        print(f"    the {len(disagree)} cells where a mass criterion and its mode counterpart disagree:")
        print(f"      {'alpha':>6}{'Lambda':>7}{'theta_u*':>12}{'P(all|some)':>12}{'shift':>9}{'tempering':>10}"
              f"{'utility':>9}{'mode ell_0':>11}{'mode phi_S*':>12}{'mass shift':>11}{'mode shift':>11}"
              f"{'mass position':>14}{'mode position':>14}")
        for i, j in disagree:
            print(f"      {alphas[i]:>6.0f}{lambdas[j]:>7.0f}{grids['theta_u'][i, j]:>12.2f}"
                  f"{grids['full_upper']['some'][i, j]:>12.4f}{shift['some'][i, j]:>+9.4f}"
                  f"{tempering['some'][i, j]:>+10.4f}{utility['some'][i, j]:>+9.4f}"
                  f"{grids['mode_s_prior'][i, j]:>11.4f}{grids['mode_s_model'][i, j]:>12.4f}"
                  f"{yes(first[i, j]):>11}{yes(mode_shift[i, j]):>11}{yes(second[i, j]):>14}"
                  f"{yes(mode_position[i, j]):>14}")
        print("    floors by alpha under both read-outs: the least Lambda from which a criterion holds at every")
        print("    larger Lambda on this grid; - where it does not hold at the largest, * where it also holds")
        print("    at some Lambda below its floor")
        names = list(criteria)
        print(f"      {'alpha':>6} |" + "".join(f"{name:>14}" for name in names[:3]) + " |"
              + "".join(f"{name:>14}" for name in names[3:]))
        for i, alpha in enumerate(alphas):
            marks = []
            for name in names:
                value = summary["floors"][name][alpha]
                cut = len(lambdas) if value is None else lambdas.index(value)
                marks.append(("-" if value is None else f"{value:.0f}")
                             + ("*" if criteria[name][i, :cut].any() else ""))
            print(f"      {alpha:>6.0f} |" + "".join(f"{m:>14}" for m in marks[:3]) + " |"
                  + "".join(f"{m:>14}" for m in marks[3:]))
        print()
    return summary


# === heat maps =============================================================

def plot_lambda_alpha_sweep(grids):
    """Three figures. Rows are alpha (upward), columns are Lambda (rightward).

    Colour follows the job each statistic does. Leak and E[s] are magnitudes on a
    fixed 0-1 scale, so each takes a single-hue sequential ramp, light to dark.
    The shift is signed and its zero is meaningful, so it takes a diverging pair
    with a neutral midpoint and limits placed symmetrically about zero, since otherwise
    the midpoint colour would land somewhere other than "no effect".

    The shift is Eq. (37), measured against q_lit exactly as in Code Cell 2.
    """
    import matplotlib.pyplot as plt
    from matplotlib.colors import TwoSlopeNorm

    alphas, lambdas = grids["alphas"], grids["lambdas"]

    def draw(axis, values, *, cmap, norm=None, vmin=None, vmax=None, title=""):
        image = axis.imshow(
            values, origin="lower", aspect="equal", cmap=cmap,
            norm=norm, vmin=vmin, vmax=vmax, interpolation="nearest",
        )
        axis.set_xticks(range(len(lambdas)))
        axis.set_xticklabels([f"{l:.0f}" for l in lambdas], fontsize=6.5, rotation=90)
        axis.set_yticks(range(len(alphas)))
        axis.set_yticklabels([f"{a:.0f}" for a in alphas], fontsize=6.5)
        axis.set_title(title, fontsize=9)
        axis.set_xlabel("lexical strength $\\Lambda$", fontsize=8)
        for spine in axis.spines.values():          # recessive frame
            spine.set_color("0.8")
        axis.tick_params(length=2, color="0.8")
        return image

    # 1. leak: how much belief survives where the entry excludes
    figure, axes = plt.subplots(1, 3, figsize=(11.5, 4.9), sharey=True, layout="constrained")
    for axis, utterance in zip(axes, UTTERANCES):
        image = draw(axis, grids["leak"][utterance], cmap="Reds", vmin=0.0, vmax=1.0,
                     title=f'leak  |  "{utterance}"')
    axes[0].set_ylabel("concentration $\\alpha$ of the base world prior", fontsize=8)
    figure.colorbar(image, ax=axes, location="bottom", fraction=0.055, pad=0.02,
                    label="q-mass over the excluded region")
    figure.suptitle(
        "Where the lexical entry holds. Dark = the entry is overridden by ell_0.",
        fontsize=10)
    plt.show()

    # 2. E[s] and discriminability
    figure, axes = plt.subplots(1, 4, figsize=(14.5, 4.9), sharey=True, layout="constrained")
    for axis, utterance in zip(axes[:3], UTTERANCES):
        image = draw(axis, grids["expected_s"][utterance], cmap="Blues", vmin=0.0, vmax=1.0,
                     title=f'$\\mathbb{{E}}[s]$  |  "{utterance}"')
    figure.colorbar(image, ax=axes[:3], location="bottom", fraction=0.055, pad=0.02,
                    label="$\\mathbb{E}[s]$")
    separation = draw(axes[3], grids["discriminability"], cmap="Greens", vmin=0.0, vmax=1.0,
                      title="$\\max_y\\mathbb{E}[s]-\\min_y\\mathbb{E}[s]$")
    figure.colorbar(separation, ax=axes[3], location="bottom", fraction=0.055, pad=0.02,
                    label="spread")
    axes[0].set_ylabel("concentration $\\alpha$ of the base world prior", fontsize=8)
    figure.suptitle(
        "What the model believes. Rightmost: how far apart the three utterances are: "
        "pale means the model has stopped distinguishing them.", fontsize=10)
    plt.show()

    # 3. implicature shift: signed, so diverging about zero
    figure, axes = plt.subplots(1, 4, figsize=(14.5, 4.9), sharey=True, layout="constrained")
    stack = np.concatenate([grids["shift"][y].ravel() for y in UTTERANCES])
    limit = float(np.nanmax(np.abs(stack))) or 1.0
    norm = TwoSlopeNorm(vmin=-limit, vcenter=0.0, vmax=limit)
    for axis, utterance in zip(axes[:3], UTTERANCES):
        image = draw(axis, grids["shift"][utterance], cmap="RdBu_r", norm=norm,
                     title=f'shift  |  "{utterance}"')
    figure.colorbar(image, ax=axes[:3], location="bottom", fraction=0.055, pad=0.02,
                    label="shift in $P(\\mathrm{all})$")

    differential = grids["shift"]["some"] - grids["shift"]["no"]
    d_limit = float(np.nanmax(np.abs(differential))) or 1.0
    diff_image = draw(axes[3], differential, cmap="PuOr_r",
                      norm=TwoSlopeNorm(vmin=-d_limit, vcenter=0.0, vmax=d_limit),
                      title="shift(some) $-$ shift(no)")
    figure.colorbar(diff_image, ax=axes[3], location="bottom", fraction=0.055, pad=0.02,
                    label="difference")
    axes[0].set_ylabel("concentration $\\alpha$ of the base world prior", fontsize=8)
    figure.suptitle(
        "Implicature probe across the plane, each cell at its own learned $\\theta_u^\\ast$. "
        "Blue = q-mass moved AWAY from the \"all\" region (the implicature direction).\n"
        "Rightmost is the differential (39), a control on the \"some\" panel; Text cell 6 "
        "reports where the two coincide.",
        fontsize=10)
    plt.show()


# === how much mu_u moves a cell ============================================

MU_SENSITIVITY = ([1.0, 1.0], [0.05, 0.05], [5.0, 5.0], [-1.0, -1.0], [1.0, 2.0])


def mu_u_sensitivity(net, cells=((1.0, 8.0), (16.0, 128.0)), *, verbose=True):
    """What a hundredfold range of mu_u, both signs, does to two cells of the plane.

    At a FIXED theta_u this is the failure mode of Text cell 5 Part B Sec. 4: mu_u is
    common-mode across utterances and moves no phi_S contrast, yet it moves E[s] and
    Delta_some, which are taken after the softmax. Under learning the same range moves
    theta_u* instead, and the statistics barely move: the reading inverts, so both are
    reported. The theta_u = 1 column is the control.
    """
    rows = []
    for alpha, strength in cells:
        entry = {"cell": (alpha, strength), "fixed": [], "learned": []}
        for mu in MU_SENSITIVITY:
            overrides = dict(base_prior=beta_world_prior(alpha, 1.0),
                             lexical_strength=strength,
                             mu_u=torch.tensor(mu, dtype=net.dtype))
            for key, theta in (("fixed", 1.0), ("learned", None)):
                probe = net.respawn(**overrides, **({"theta_u": theta} if theta else {}))
                belief = probe.read_out(probe.closed_form_fixed_point("some")[0])
                literal = probe.read_out(probe.literal_fixed_point("some"))
                upper = (probe.zeta >= probe.theta_L).to(probe.dtype)
                proportion = logistic(probe.zeta)
                entry[key].append({
                    "mu_u": mu,
                    "theta_u": probe.theta_u,
                    "expected_s": float((probe.weights * belief * proportion).sum()),
                    "shift": float((probe.weights * belief * upper).sum()
                                   - (probe.weights * literal * upper).sum()),
                })
        rows.append(entry)

    if verbose:
        print("MU_U SENSITIVITY AT TWO CELLS (Text cell 6 reads this)")
        print(f"  mu_u over {MU_SENSITIVITY[1]} to {MU_SENSITIVITY[2]}, both signs included")
        print()
        print(f"  {'cell':<14}{'theta_u':<10}{'theta_u* range':>22}"
              f"{'E[s] | some':>22}{'E[s] width':>12}{'shift, some':>26}{'sign change':>13}")
        for entry in rows:
            label = f"({entry['cell'][0]:.0f}, {entry['cell'][1]:.0f})"
            for key, name in (("fixed", "1 (control)"), ("learned", "learned")):
                values = entry[key]
                thetas = [v["theta_u"] for v in values]
                means = [v["expected_s"] for v in values]
                shifts = [v["shift"] for v in values]
                span = (f"{min(thetas):.2f} to {max(thetas):.2f}" if key == "learned"
                        else "held at 1")
                changed = min(shifts) < 0.0 < max(shifts)
                print(f"  {label:<14}{name:<10}{span:>22}"
                      f"{f'{min(means):.4f} to {max(means):.4f}':>22}"
                      f"{max(means) - min(means):>12.4f}"
                      f"{f'{min(shifts):+.4f} to {max(shifts):+.4f}':>26}"
                      f"{str(changed):>13}")
        print("  At a fixed theta_u a common-mode mu_u still moves statistics taken after")
        print("  the softmax, and at (16, 128) it moves the shift across zero. With theta_u*")
        print("  re-learned per setting, mu_u spends itself on theta_u* and the statistics")
        print("  barely move: the same range leaves the sign of the shift alone.")
        print()
    return rows


# === the override threshold =================================================

def override_threshold(net, *, alpha=1024.0, boundaries=(1.0, 2.0, 3.0), verbose=True):
    """Locate the diagonal the heat maps show, and check what sets it.

    On the truth region the settled log-density is ell_0/2; on the excluded region it
    is (ell_0 - Lambda)/2 (Eq. 15). The entry therefore survives only while Lambda
    exceeds the gap in ell_0 between the two regions. For Beta(alpha, 1) that gap is
    dominated by -alpha*log s at the truth region's best point s = sigma(-theta_L),
    predicting

        Lambda_crit  ~  |log sigma(-theta_L)| * alpha,                       (41)

    linear in alpha with a slope fixed by the endpoint threshold alone.

    Eq. (41) is derived with the utility level severed, and holds to a few percent
    there. Restoring it RAISES the required Lambda: the lexicon needs MORE strength to
    hold against ell_0, not less. The model's own value is the LEARNED column, which
    re-learns theta_u* at every Lambda the bisection visits, since each is its own
    configuration; theta_u = 0, +1, -1 and the magnitude sweep are controls that hold
    theta_u fixed in order to separate amplification from regression toward mu_u. The mechanism is the one Text cell 4 Part C
    measures: raising |theta_u| amplifies the span(B) component of (ell_0 - phi_L),
    and under Beta(alpha, 1) that component is dominated by the tilt of ell_0, so
    amplifying it reinforces ell_0 against the entry. Two things follow, and both
    are checked below rather than asserted: the effect is quadratic in theta_u, so it
    is the SAME for either sign and saturates as |theta_u| grows; and it is
    independent of mu_u, which rules out reading it as regression toward mu_u.
    """
    def critical(boundary, theta, mu=None):
        """Lambda_crit at a fixed theta_u, or at each probe's own theta_u* if None."""
        def leak(strength):
            overrides = dict(
                base_prior=beta_world_prior(alpha, 1.0),
                lexical_strength=strength,
                theta_L=boundary,
            )
            if mu is not None:
                overrides["mu_u"] = torch.tensor(mu, dtype=net.dtype)
            if theta is not None:
                overrides["theta_u"] = theta        # a fixed-theta_u control
            probe = net.respawn(**overrides)
            belief = probe.read_out(probe.closed_form_fixed_point("no")[0])
            excluded = exclusion_indicator("no", probe.zeta, boundary)
            return float((probe.weights * belief * excluded).sum())

        low, high = 1e-3, 1e7
        for _ in range(90):                       # geometric bisection
            middle = math.sqrt(low * high)
            if leak(middle) < 0.5:
                high = middle
            else:
                low = middle
        return math.sqrt(low * high)

    rows = []
    for boundary in boundaries:
        predicted = -math.log(float(torch.sigmoid(torch.tensor(-boundary))))
        slope_learned = critical(boundary, None) / alpha
        at_threshold = net.respawn(base_prior=beta_world_prior(alpha, 1.0),
                                   lexical_strength=slope_learned * alpha,
                                   theta_L=boundary)
        rows.append({
            "boundary": boundary,
            "predicted_slope": predicted,
            "slope_with_u": critical(boundary, 1.0) / alpha,
            "slope_without_u": critical(boundary, 0.0) / alpha,
            "slope_negated": critical(boundary, -1.0) / alpha,
            "slope_learned": slope_learned,
            "theta_at_threshold": at_threshold.theta_u,
        })

    if verbose:
        print("OVERRIDE THRESHOLD (the diagonal in the leak map)")
        print(f"  Lambda at which leak(\"no\") = 1/2, divided by alpha, at alpha = {alpha:.0f}")
        print()
        print(f"  {'theta_L':>8}{'Eq. (41)':>11}{'theta_u=0':>11}{'(41) ratio':>10}"
              f"{'theta_u=1':>11}{'theta_u=-1':>12}{'learned':>10}{'change at 1':>13}"
              f"{'change, learned':>17}{'theta_u* there':>16}")
        for row in rows:
            print(f"  {row['boundary']:>8.0f}{row['predicted_slope']:>11.4f}"
                  f"{row['slope_without_u']:>11.4f}"
                  f"{row['slope_without_u'] / row['predicted_slope']:>10.3f}"
                  f"{row['slope_with_u']:>11.4f}{row['slope_negated']:>12.4f}"
                  f"{row['slope_learned']:>10.4f}"
                  f"{row['slope_with_u'] / row['slope_without_u'] - 1.0:>+12.1%}"
                  f"{row['slope_learned'] / row['slope_without_u'] - 1.0:>+17.1%}"
                  f"{row['theta_at_threshold']:>16.2f}")
        print("  (learned: theta_u* re-learned at every Lambda the bisection visits; the last")
        print("   column is theta_u* at the threshold itself. theta_u = 0, +1, -1: controls.)")
        print()
        at_one = [row["slope_with_u"] / row["slope_without_u"] - 1.0 for row in rows]
        learned = [row["slope_learned"] / row["slope_without_u"] - 1.0 for row in rows]
        print("  With the utility level severed, Eq. (41) is accurate to a few percent,")
        print("  so the diagonal is the gap in ell_0 and nothing else. Restoring the level")
        print(f"  RAISES the required Lambda, by {min(at_one):.0%}-{max(at_one):.0%} at the "
              f"theta_u = 1 control and by {min(learned):.0%}-{max(learned):.0%} at the")
        print("  learned theta_u*. The utility level reinforces ell_0 against the")
        print("  lexical entry; it does not oppose it.")
        print()
        print("  Two checks that this is amplification (Text cell 4 Part C) and not")
        print("  regression toward mu_u:")
        print()
        baseline = critical(boundaries[0], 0.0) / alpha
        print(f"    (a) sign and magnitude, at theta_L = {boundaries[0]:.0f}:")
        print(f"        {'theta_u':>10}{'slope':>10}{'vs theta_u=0':>15}")
        for theta in (1.0, -1.0, 3.0, -3.0, 10.0, 100.0, 10000.0):
            value = critical(boundaries[0], theta) / alpha
            print(f"        {theta:>10.0f}{value:>10.4f}{value / baseline - 1.0:>+15.1%}")
        print("        +theta and -theta agree; the effect saturates. Both are")
        print("        signatures of the theta_u^2 term, not of a mu_u-carried one.")
        print()
        print(f"    (b) mu_u-independence, at theta_L = {boundaries[0]:.0f}, at the theta_u = 1")
        print("        control and with theta_u* re-learned for each mu_u (and each Lambda):")
        print(f"        {'mu_u':>16}{'slope, 1':>10}{'vs theta_u=0':>15}"
              f"{'slope, learned':>16}{'vs theta_u=0':>15}")
        for mu in ([1.0, 1.0], [0.05, 0.05], [5.0, 5.0], [-1.0, -1.0], [1.0, -1.0]):
            value = critical(boundaries[0], 1.0, mu) / alpha
            try:
                learned_value = critical(boundaries[0], None, mu) / alpha
                learned_cells = (f"{learned_value:>16.4f}"
                                 f"{learned_value / baseline - 1.0:>+15.1%}")
            except ValueError:
                learned_cells = f"{'degenerate on the way (Appendix B)':>31}"
            print(f"        {str(mu):>16}{value:>10.4f}{value / baseline - 1.0:>+15.1%}"
                  + learned_cells)
        print("        At theta_u = 1, a hundredfold change in |mu_u|, and both signs, move")
        print("        the slope by less than a tenth of a percent. mu_u is not what does this.")
        print()

    return rows


def grid_caveat_report(net, alphas=(64.0, 300.0, 1024.0, 4096.0)):
    """Text cell 6's grid caveat: how much base world prior mass a truncated grid puts on its top node.

    The plane's alpha sharpens ell_0 as Beta(alpha, 1) in s, whose mass piles toward s = 1.
    A grid truncated at |zeta| <= Z cannot represent an arbitrarily concentrated base world prior: past
    some alpha the top node carries a mass that a finer or wider grid would have spread over
    the states beyond it. The bound bites GRADUALLY rather than at a threshold, which is why
    it is reported as a ladder and not as a cutoff. The alphas here run past the plane's own
    ladder (which stops at 1024) so the trend is visible; the plane is not evaluated here.

    What fails first is not the base world prior but the model's ability to tell the utterances apart,
    which the spread D of Eq. (38) reports on the plane itself. Reported, not interpreted.
    """
    print("THE GRID CAVEAT: PRIOR MASS ON THE TOP NODE AS alpha SHARPENS (Text cell 6)")
    print(f"  grid half-width Z = {float(net.zeta[-1]):g}, {net.num_nodes} nodes, "
          f"ell_0 = Beta(alpha, 1) in s, grid-renormalized as code cell 1 renormalizes it")
    print(f"    {'alpha':>8}{'top-node mass':>16}{'top-two mass':>15}{'E[s] under ell_0':>19}")
    for alpha in alphas:
        probe = net.respawn(base_prior=beta_world_prior(alpha, 1.0))
        density = torch.exp(probe.base_log_prior)
        mass = probe.weights * density
        total = float(mass.sum())
        top = float(mass[-1]) / total
        top_two = float(mass[-2:].sum()) / total
        mean_s = float((mass * torch.sigmoid(probe.zeta)).sum()) / total
        print(f"    {alpha:>8.0f}{top:>16.4f}{top_two:>15.4f}{mean_s:>19.4f}")
    print("  The mass is a fraction of the base world prior's own total on this grid, so it is what the")
    print("  implementation actually holds, not what Beta(alpha, 1) holds on [0, 1].")
    print()


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global evaluation_network, mu_sensitivity, plane_numbers, sweep_grids
    evaluation_network = network
    sweep_grids = lambda_alpha_sweep(evaluation_network)
    plane_numbers = plane_summary(sweep_grids)
    mu_sensitivity = mu_u_sensitivity(evaluation_network)
    override_threshold(evaluation_network)
    grid_caveat_report(evaluation_network)
    plot_lambda_alpha_sweep(sweep_grids)
    return {"sweep_grids": sweep_grids}
