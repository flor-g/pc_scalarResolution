"""The notebook's eight inline plots: Code Cell 2's two, 2b's three and 4's three.

Each function draws the figures one report showed in the notebook and returns them, open; the
runner saves them to figures/diagnostics/<report>_plot<k>.png with --plots and closes them
(`python -m pcsr run --plots`). The statements are the notebook's, moved unchanged in phase 6
(refactoring.md, P6 process), except that each `plt.show()` became `figures.append(...)`.
matplotlib is imported inside each function, so the package imports without it.
"""

import numpy as np
from pcsr.grid import UTTERANCES, logistic


def evaluation_figures(evaluation_network, implicature, prior_rows):
    """Code Cell 2 (Text cell 4): the three utterances, and "some" under Part D's priors."""
    import matplotlib.pyplot as plt

    figures = []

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
    figures.append(figure)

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
    figures.append(prior_figure)
    return figures


def strong_lambda_figures(strong, STRONG_LAMBDA, DELTA_ALL_ALPHA, DELTA_ALL_LAMBDA):
    """Code Cell 2b (Text cell 4b): the Gaussian prior, the five priors, the delta-like prior."""
    import matplotlib.pyplot as plt

    figures = []

    strong_network, strong_rows = strong["network"], strong["rows"]
    proportion = logistic(strong_network.zeta)
    ds_dzeta = proportion * (1.0 - proportion)          # densities in s, as in Code Cell 2

    def to_s_density(field):
        return field / ds_dzeta

    all_region_start = float(logistic(strong_network.theta_L))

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
    gaussian_prior = np.exp(gaussian["network"].base_log_prior)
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
    figures.append(figure)

    # second figure: "some" under all five base world priors, which at this Lambda share their panels
    prior_figure, prior_axes = plt.subplots(
        1, len(strong_rows), figsize=(3.4 * len(strong_rows), 3.4), sharey=True
    )
    curves = []
    for axis, (name, entry) in zip(prior_axes, strong_rows.items()):
        row = entry["utterances"]["some"]
        prior = np.exp(entry["network"].base_log_prior)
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
    figures.append(prior_figure)

    # third figure: the three utterances under the delta-like base world prior, the sharp base world prior the
    # criterion is under most pressure from, and the case Code Cell 4 is built around
    delta_entry = strong_rows["delta (all)"]
    delta_prior = np.exp(delta_entry["network"].base_log_prior)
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
    figures.append(delta_figure)
    return figures


def lambda_alpha_figures(grids):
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
    figures = []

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
    figures.append(figure)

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
    figures.append(figure)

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
    figures.append(figure)
    return figures
