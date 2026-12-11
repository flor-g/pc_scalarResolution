"""Code cell 2b: Part D at a strong Lambda (Text cell 4b) (docs/tc4b_strong_lambda.md).

Run: python -m pcsr run tc4b
"""

# === Code Cell 2b: EVALUATION, Part D's base world priors at a strong Lambda ===
#
# Part D's four base world priors and the delta-like base world prior, all at Lambda = 512, each
# configuration at its own learned theta_u* (Text cell 4b). Code Cell 2's functions do
# the measuring; this cell supplies the rows, the blocks about the delta-like row, and
# the figures.

import math
import torch
from pcsr.grid import UTTERANCES, logistic
from pcsr.priors import beta_world_prior
from pcsr.reports.tc4_evaluation import (
    base_prior_sweep,
    delta_readout_report,
    part_d_priors,
    realizability_report,
)


# ============================================================================
# THE STRONG LAMBDA
# ============================================================================

# The delta-like row. Part D's four base world priors are all diffuse over the scale, so
# none of them puts the criterion under any pressure: hearing "some" under a base world prior
# that is already spread out, there is little all-region mass to move away from. The
# sharp case is the one worth testing, and it is the case Code Cell 4 is built around.
#
# A literal delta at s = 1 is not representable, since s lies in the OPEN interval, so
# zeta = logit(1) is off the grid and ell_0 = log p_0 would be -infinity almost
# everywhere. Beta(alpha, 1) is the limit family that approaches it (Text cell 6).
#
#   alpha = 64 puts the mode in zeta at log(alpha) = 4.16, well inside the all-region
#   (zeta > theta_L = 2.9444) and well clear of the grid ceiling, which Text cell 6
#   warns sets in above alpha ~ 300; it carries 95.7% of its mass in the
#   all-region and only 0.95% on the top node.
#
#   Lambda must then be raised to match, or ell_0 simply overrides the lexicon and
#   the sweep measures the override rather than the criterion. Eq. (41) puts the
#   override threshold at Lambda_crit ~ alpha * log(2n) = 64 * 2.9957 = 192. Taking
#   Lambda = 8 alpha = 512, about 2.7x that, drives every leak below 1e-70: the entry
#   holds against ell_0, which is the precondition for the probe to mean anything.
DELTA_ALL_ALPHA = 64.0
DELTA_ALL_LAMBDA = 8.0 * DELTA_ALL_ALPHA          # = 512, about 2.7 x Lambda_crit

# Every row of this cell carries that Lambda. At Part D's own Lambda the diffuse base world priors
# override the entries for "no" and "all" (Code Cell 2 prints the leak), so the same
# base world priors are read again here with every entry holding.
STRONG_LAMBDA = DELTA_ALL_LAMBDA


def delta_like_row():
    """The delta-like row, with the Lambda it needs (the derivation above)."""
    return {"delta (all)": (beta_world_prior(DELTA_ALL_ALPHA, 1.0),
                            {"lexical_strength": DELTA_ALL_LAMBDA})}


def strong_lambda_priors():
    """Part D's base world priors and the delta-like row, every one at STRONG_LAMBDA."""
    rows = {name: (prior, {"lexical_strength": STRONG_LAMBDA})
            for name, prior in part_d_priors().items()}
    return {**rows, **delta_like_row()}


def strong_lambda_comparison(base_rows, rows):
    """Each base world prior at Part D's Lambda beside the same base world prior at STRONG_LAMBDA, under "some"."""
    print(f"  THE SAME PRIORS AT PART D'S LAMBDA AND AT LAMBDA = {STRONG_LAMBDA:.0f}, under \"some\"")
    print(f"    {'p_0':<13}{'Lambda':>8}{'theta_u*':>12}{'shift':>10}{'P(all|some)':>13}"
          f"{'max leak':>11}{'mass shift':>12}{'mass position':>15}")
    for name, entry in rows.items():
        pairs = ([base_rows[name]] if name in base_rows else []) + [entry]
        for i, row in enumerate(pairs):
            some = row["utterances"]["some"]
            leak = max(row["utterances"][y]["leak"] for y in UTTERANCES)
            print(f"    {(name if i == 0 else ''):<13}{row['lexical_strength']:>8.0f}"
                  f"{row['theta_u']:>12.4f}{some['shift']:>+10.4f}{some['full_upper']:>13.4f}"
                  f"{leak:>11.1e}{('met' if some['shift'] < 0 else '-'):>12}"
                  f"{('met' if some['full_upper'] < 0.5 else '-'):>15}")
    print("    (mass shift criterion: shift for \"some\" < 0; mass position criterion: P(all-region | \"some\") < 1/2.")
    print("     The delta-like base world prior has no row at Part D's Lambda, since it needs this one.)")
    print()


def headroom_report(rows):
    """Room to fall and to rise in all-region mass, for every row and utterance."""
    print("  HEADROOM, EVERY ROW. A zero shift where q_lit holds none of the all-region, or all")
    print("  of it, is saturation and not restraint, so read these columns before the shifts.")
    print(f"    {'p_0':<13}{'utterance':<10}{'P(all) base':>13}{'P(all) full':>13}{'shift':>10}"
          f"{'room to fall':>14}{'room to rise':>14}")
    for name, entry in rows.items():
        for y in UTTERANCES:
            row = entry["utterances"][y]
            print(f"    {(name if y == UTTERANCES[0] else ''):<13}{y:<10}"
                  f"{row['baseline_upper']:>13.6f}{row['full_upper']:>13.6f}{row['shift']:>+10.4f}"
                  f"{row['baseline_upper']:>14.2e}{1.0 - row['baseline_upper']:>14.2e}")
    print()


def delta_like_row_report(net, rows):
    """The delta-like row's headroom and mechanism (Text cell 4 Part C, Eqs. 23-24).

    `net` is the default network: Eq. (23) is also checked at its theta_u*."""
    upper_region = (net.zeta >= net.theta_L).to(net.dtype)
    entry = rows["delta (all)"]
    print("  THE DELTA-LIKE ROW. This is the case the criterion is under the most")
    print("  pressure in: the base world prior already puts %.1f%% of its mass in the all-region,"
          % (100 * entry["prior_upper_mass"]))
    print("  so the literal listener, given \"some\", an entry that does NOT")
    print("  exclude the all-region, stays there. Leak stays below")
    print("  %.0e, so the lexicon is holding and the probe is measuring the utility"
          % max(entry["utterances"][y]["leak"] for y in UTTERANCES))
    print("  level rather than ell_0 overriding the entry.")
    print()
    print(f"    {'utterance':<10}{'P(all) base':>13}{'P(all) full':>13}{'shift':>10}"
          f"{'room to fall':>14}{'room to rise':>14}")
    for y in UTTERANCES:
        row = entry["utterances"][y]
        print(f"    {y:<10}{row['baseline_upper']:>13.6f}{row['full_upper']:>13.6f}"
              f"{row['shift']:>+10.4f}{row['baseline_upper']:>14.2e}"
              f"{1.0 - row['baseline_upper']:>14.2e}")
    print()
    some_row, all_row = entry["utterances"]["some"], entry["utterances"]["all"]
    shed_some = 1.0 - some_row["full_upper"] / some_row["baseline_upper"]
    print("  READ THE HEADROOM BEFORE THE SHIFTS. \"no\" has essentially no")
    print("  all-region mass to lose and \"all\" essentially none to gain, so their")
    print("  zeros are saturation, not restraint; only \"some\" is free to move in")
    print("  both directions, and it is the one that moves. What is NOT saturation")
    print(f"  is that \"all\" keeps its all-region mass (it moves by {all_row['shift']:+.1e})")
    print(f"  while \"some\" sheds {shed_some:.1%} of its own: both had room to fall, and only")
    print("  one fell. That difference is the even-parity (width) coordinate of their")
    print("  lexical projections, which is the one place the two entries differ.")
    print()

    # === the mechanism Text cell 4 Part C reads off this row (Eqs. 23-24) ===
    probe = entry["network"]
    couplings = {y: probe.project(probe.base_log_prior - probe.lexical_field(y))
                 for y in ("some", "all")}

    def eq23_gap(model):
        """max |phi_S*(theta) - phi_S*(0) - (sigma_L theta / S) B phi_u*| at theta_u*."""
        share = model.sigma_lexical / (model.sigma_lexical + model.sigma_state)
        worst = 0.0
        for y in UTTERANCES:
            phi_S, phi_u = model.closed_form_fixed_point(y)
            phi_S_zero = model.closed_form_fixed_point(y, theta_u=0.0)[0]
            worst = max(worst, float((phi_S - phi_S_zero - share * model.theta_u
                                      * torch.mv(model.basis, phi_u)).abs().max()))
        return worst

    field = probe.base_log_prior - probe.lexical_field("some")
    limit = 0.5 * field + 0.5 * torch.mv(probe.basis, probe.project(field))

    def shift_at(belief):
        return (float((probe.weights * belief * upper_region).sum())
                - some_row["baseline_upper"])

    print("  THE MECHANISM (Text cell 4 Part C, Eqs. 23-24), on this row")
    print(f"    ell_0's mode in zeta sits at log(alpha) = {math.log(DELTA_ALL_ALPHA):.2f}")
    print("    c_y = B^T W (ell_0 - phi_L), as (odd tilt, even width): "
          + "; ".join(f"{y} [{float(c[0]):+.2f}, {float(c[1]):+.2f}]"
                      for y, c in couplings.items()))
    print(f"    Eq. (23) holds to {eq23_gap(net):.1e} at the Gaussian theta_u* and to "
          f"{eq23_gap(probe):.1e} at this row's")
    print(f"    Eq. (24)'s limit gives a shift for \"some\" of "
          f"{shift_at(probe.read_out(limit)):+.4f}; this row's theta_u* = "
          f"{probe.theta_u:.2f} gives {some_row['shift']:+.4f}")
    sweep = (-1e7, -1e3, -1e2, -10.0, -1.0, -0.1, -1e-8,
             0.0, 1e-8, 0.1, 1.0, 10.0, 1e2, 1e3, 1e7)
    shifts = {theta: shift_at(probe.read_out(
        probe.closed_form_fixed_point("some", theta_u=theta)[0])) for theta in sweep}
    print("    shift for \"some\" at fixed theta_u, a control:")
    for part in (sweep[:7], sweep[7:]):
        print("      " + "  ".join(f"{theta:g}: {shifts[theta]:+.4f}" for theta in part))
    nonzero = [value for theta, value in shifts.items() if theta != 0.0]
    print(f"    negative at every theta_u != 0 above: {all(value < 0 for value in nonzero)}; "
          f"least negative {max(nonzero):+.4f}, most negative {min(nonzero):+.4f}")
    print()


def raised_lambda_control(net, rows, strong_rows):
    """The default Gaussian base world prior at the delta-like row's Lambda, against Part D's row, and the
    base world priors under which raising Lambda alone carries the shift for "some" below zero."""
    upper_region = (net.zeta >= net.theta_L).to(net.dtype)
    # === is it ell_0 or the raised Lambda? a control for Part C ===
    raised = net.respawn(lexical_strength=DELTA_ALL_LAMBDA)
    belief = raised.read_out(raised.closed_form_fixed_point("some")[0])
    literal = raised.read_out(raised.literal_fixed_point("some"))
    shifted = float((raised.weights * belief * upper_region).sum()
                    - (raised.weights * literal * upper_region).sum())
    print(f"  the default Gaussian base world prior at the delta row's Lambda = {DELTA_ALL_LAMBDA:.0f}: "
          f"theta_u* = {raised.theta_u:.2f}, shift for \"some\" = {shifted:+.4f},")
    print(f"  against {rows['gaussian']['utterances']['some']['shift']:+.4f} at "
          f"Lambda = {net.lexical_strength:.0f}. Raising Lambda alone moves this shift")
    print("  AWAY from the mass shift criterion. At the same Lambda the delta-like row reads "
          f"{strong_rows['delta (all)']['utterances']['some']['shift']:+.4f}, so between")
    print("  those two rows the difference is ell_0's (Text cell 4 Part C).")
    crossed = [name for name, entry in strong_rows.items() if name in rows
               and rows[name]["utterances"]["some"]["shift"] >= 0.0
               > entry["utterances"]["some"]["shift"]]
    print("  Raising Lambda alone carries the shift for \"some\" below zero under: "
          + (", ".join(crossed) if crossed else "no base world prior") + ".")
    print()


def strong_lambda_report(net, base_rows):
    """Part D's evaluations with every base world prior at STRONG_LAMBDA.

    `net` is the default network and `base_rows` Part D's rows from `base_prior_sweep`.
    Returns the strong network, its rows, and its realizability rows."""
    strong = net.respawn(lexical_strength=STRONG_LAMBDA)
    priors = strong_lambda_priors()
    print(f"PART D AT A STRONG LAMBDA: EVERY PRIOR AT LAMBDA = {STRONG_LAMBDA:.0f}")
    print()
    rows = base_prior_sweep(strong, priors)
    strong_lambda_comparison(base_rows, rows)
    headroom_report(rows)
    delta_like_row_report(net, rows)
    raised_lambda_control(net, base_rows, rows)
    realizability = realizability_report(strong, priors)
    return {"network": strong, "rows": rows, "realizability": realizability}


def cell_margin_report(realizability):
    """How far below the cell of "all" the mode of phi_S*("some") sits, every row at theta_u*."""
    print("  THE PEAK OF phi_S*(\"some\") AGAINST THE CELL OF \"all\", every row at theta_u*")
    print(f"    {'p_0':<13}{'mode (s)':>10}{'nodes below':>13}{'inside against outside':>24}")
    for name, row in realizability.items():
        probe = row["network"]
        phi_S = probe.closed_form_fixed_point("some")[0]
        k = int(torch.argmax(phi_S))
        inside = probe.zeta >= probe.theta_L
        first_inside = int(torch.nonzero(inside)[0])
        margin = float(phi_S[inside].max() - phi_S[~inside].max())
        print(f"    {name:<13}{float(logistic(probe.zeta[k])):>10.4f}"
              f"{max(0, first_inside - k):>13d}{margin:>+24.3f}")
    print("    (nodes below: grid steps from the mode up to the first node inside the cell, 0 if")
    print("     the mode is inside it; the last column is the largest phi_S* inside the cell")
    print("     less the largest outside it)")
    print()


def run(network, *, base_prior_rows):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global all_region_start, axes, axis, ceiling, curves, delta_axes, delta_entry
    global delta_figure, delta_peak, delta_prior, delta_some, draw, ds_dzeta, entry
    global evaluation_network, figure, gaussian, gaussian_prior, name, plt, prior, prior_axes
    global prior_figure, prior_rows, proportion, row, strong, strong_network, strong_rows
    global to_s_density, top, utterance
    evaluation_network = network
    prior_rows = base_prior_rows
    # ============================================================================
    # RUN
    # ============================================================================

    strong = strong_lambda_report(evaluation_network, prior_rows)


    # ---- figures ----

    try:
        import matplotlib.pyplot as plt

        strong_network, strong_rows = strong["network"], strong["rows"]
        proportion = logistic(strong_network.zeta).numpy()
        ds_dzeta = proportion * (1.0 - proportion)          # densities in s, as in Code Cell 2

        def to_s_density(field):
            return field.numpy() / ds_dzeta

        all_region_start = float(logistic(torch.tensor(strong_network.theta_L)))

        # All three figures use a LOGARITHMIC vertical axis. At this Lambda every entry holds,
        # so the settled densities pile against the ends of the scale and span several orders
        # of magnitude between panels; on a linear axis most panels would be a flat line under
        # one spike. The comparison to read is the full network against the literal listener
        # WITHIN each panel. The upper limit is set from the curves themselves.
        def draw(axis, prior, row, title):
            axis.plot(proportion, to_s_density(prior), color="0.6", linewidth=1.0,
                      label="base world prior")
            axis.plot(proportion, to_s_density(row["baseline_q"]), linestyle="--",
                      label="literal listener $q_{\\mathrm{lit}}$")
            axis.plot(proportion, to_s_density(row["full_q"]), label="full network")
            axis.axvspan(all_region_start, 1.0, alpha=0.12, color="tab:red")
            axis.set_yscale("log")
            axis.set_title(title, fontsize=9)
            axis.set_xlabel("proportion $s$")

        def ceiling(curves):
            return 3.0 * max(float(to_s_density(curve).max()) for curve in curves)

        # first figure: the three utterances under the default Gaussian base world prior
        gaussian = strong_rows["gaussian"]
        gaussian_prior = torch.exp(gaussian["network"].base_log_prior)
        figure, axes = plt.subplots(1, 3, figsize=(13, 3.6), sharey=True)
        for axis, utterance in zip(axes, UTTERANCES):
            row = gaussian["utterances"][utterance]
            draw(axis, gaussian_prior, row, f'"{utterance}"  (shift {row["shift"]:+.4f})')
        top = ceiling([gaussian_prior] + [gaussian["utterances"][y][key] for y in UTTERANCES
                                          for key in ("baseline_q", "full_q")])
        for axis in axes:
            axis.set_ylim(1e-4, top)
        axes[0].set_ylabel("read-out density $q(s)$, log scale")
        axes[0].legend(fontsize=8, loc="upper center")
        figure.suptitle(
            "Settled belief against the literal listener under the Gaussian base world prior at "
            "$\\Lambda=%g$, $\\theta_u^\\ast=%.2f$ (shaded: the region where \"all\" is true)"
            % (STRONG_LAMBDA, gaussian["theta_u"]), fontsize=10)
        figure.tight_layout()
        plt.show()

        # second figure: "some" under all five base world priors, which at this Lambda share their panels
        prior_figure, prior_axes = plt.subplots(
            1, len(strong_rows), figsize=(3.4 * len(strong_rows), 3.4), sharey=True
        )
        curves = []
        for axis, (name, entry) in zip(prior_axes, strong_rows.items()):
            row = entry["utterances"]["some"]
            prior = torch.exp(entry["network"].base_log_prior)
            draw(axis, prior, row, f"{name}\n(shift {row['shift']:+.4f})")
            curves += [prior, row["baseline_q"], row["full_q"]]
        top = ceiling(curves)
        for axis in prior_axes:
            axis.set_ylim(1e-4, top)
        prior_axes[0].set_ylabel("read-out density $q(s)$, log scale")
        prior_axes[0].legend(fontsize=8, loc="upper left")
        prior_figure.suptitle(
            '"some" under the five base world priors at $\\Lambda=%g$, each at its own learned '
            "$\\theta_u^\\ast$" % STRONG_LAMBDA, fontsize=10)
        prior_figure.tight_layout()
        plt.show()

        # third figure: the three utterances under the delta-like base world prior, the sharp base world prior the
        # criterion is under most pressure from, and the case Code Cell 4 is built around
        delta_entry = strong_rows["delta (all)"]
        delta_prior = torch.exp(delta_entry["network"].base_log_prior)
        delta_peak = max(
            float(to_s_density(curve).max())
            for y in UTTERANCES
            for curve in (delta_entry["utterances"][y]["baseline_q"],
                          delta_entry["utterances"][y]["full_q"], delta_prior)
        )
        delta_figure, delta_axes = plt.subplots(1, 3, figsize=(13, 3.6), sharey=True)
        for axis, utterance in zip(delta_axes, UTTERANCES):
            row = delta_entry["utterances"][utterance]
            draw(axis, delta_prior, row, f'"{utterance}"  (shift {row["shift"]:+.4f})')
            axis.set_ylim(1e-4, 3.0 * delta_peak)
        delta_axes[0].set_ylabel("read-out density $q(s)$, log scale")
        delta_axes[0].legend(fontsize=8, loc="upper left")
        delta_some = delta_entry["utterances"]["some"]
        delta_figure.suptitle(
            "The delta-like base world prior, $\\mathrm{Beta}(%g,1)$ at "
            "$\\Lambda=%g$ (shaded: the region where \"all\" is true).\nUnder "
            "\"some\" the literal listener holds %.1f%% of its mass inside that region "
            "and the full network %.1f%%"
            % (DELTA_ALL_ALPHA, DELTA_ALL_LAMBDA, 100 * delta_some["baseline_upper"],
               100 * delta_some["full_upper"]), fontsize=10)
        delta_figure.tight_layout()
        plt.show()

    except ImportError:
        print("matplotlib unavailable; skipping the figures")


    # ---- the delta read-out, after the q figures ----

    delta_readout_report(strong["network"], strong["realizability"])
    cell_margin_report(strong["realizability"])
