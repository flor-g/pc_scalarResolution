"""Fig. 2 (Sec. 4.1.4): "some" under the five base world priors at Lambda = 512.

Adapted from Text cell 4b's second figure, with one substantive change: densities are drawn
over the logit coordinate zeta, in which the mode criteria are defined (Secs. 3.6, 4.1.2),
not as densities in s. The diagnostic plots (pcsr.plots) divide by ds/dzeta, which moves the
visible peak away from the zeta-mode that the text reports. Ticks in s are given on the top axis.

Each panel: base world prior, literal listener q_lit, full network q_H (each at its own
theta_u*), the cell of "all" shaded, and markers at the literal and settled modes. The
annotations give the all-region masses that the second table of Sec. 4.1.4 reports.
"""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

from pcsr.reports.tc4b_strong_lambda import strong_lambda_priors

import common as C

ORDER = ["gaussian", "flat", "skewed low", "skewed high", "delta (all)"]


def make(args=None):
    C.style()
    base = C.network()
    rows = strong_lambda_priors()
    fig, axes = plt.subplots(1, 5, figsize=(C.DOUBLE, 2.15), sharey=True)
    report = []
    for col, (ax, name) in enumerate(zip(axes, ORDER)):
        prior, overrides = rows[name]
        net = base.respawn(base_prior=prior, **overrides)
        r = C.readouts(net)
        z = np.asarray(net.zeta)
        floor = 1e-4
        ax.plot(z, np.maximum(np.asarray(r["prior"]), floor), **C.PRIOR)
        ax.plot(z, np.maximum(np.asarray(r["literal"]), floor), **C.LITERAL)
        ax.plot(z, np.maximum(np.asarray(r["full"]), floor), **C.FULL)
        C.shade_all_cell(ax, net)
        ax.set_yscale("log")
        ax.set_ylim(floor, 3e3)
        ax.set_xlim(z[0], z[-1])

        k_lit = int(r["literal_field"].argmax())
        k_set = int(r["phi_S"].argmax())
        for k, style, y in ((k_lit, C.LITERAL, 1.2e3), (k_set, C.FULL, 1.2e3)):
            ax.plot(z[k], y, marker="v", ms=4.5, color=style["color"], clip_on=False, zorder=6)
        region = C.all_region(net)
        m_lit, m_full = C.mass(net, r["literal"], region), C.mass(net, r["full"], region)
        position = bool(z[k_set] < net.theta_L)
        shift = k_set < int(net.base_log_prior.argmax())
        # per-panel legend: the all-region masses (Sec. 4.1.4, second table)
        ax.legend(handles=[
            Line2D([], [], color=C.LITERAL["color"], ls=C.LITERAL["ls"], lw=1.0,
                   label=f"$P$(all) = {m_lit:.3f}"),
            Line2D([], [], color=C.FULL["color"], lw=1.4, label=f"$P$(all) = {m_full:.3f}"),
        ], loc="upper left", bbox_to_anchor=(0.0, 0.88), fontsize=5.8, frameon=False,
           handlelength=1.4, borderaxespad=0.2)
        ax.set_title(C.PRIOR_LABELS[name], fontsize=7)
        ax.set_xlabel(r"$\zeta$  (top: $s$)")
        C.add_s_axis(ax, ticks=(0.01, 0.5, 0.99)).set_xlabel("")
        report.append((name, net.theta_u, float(C.logistic(z[k_lit])), float(C.logistic(z[k_set])),
                       position, shift, m_lit, m_full))
    axes[0].set_ylabel(r"density in $\zeta$ (log)")
    fig.legend(handles=[
        Line2D([], [], **C.PRIOR),
        Line2D([], [], **C.LITERAL),
        Line2D([], [], **C.FULL),
        Line2D([], [], ls="", marker="v", ms=4.5, color=C.LITERAL["color"], label="literal mode"),
        Line2D([], [], ls="", marker="v", ms=4.5, color=C.FULL["color"], label="settled mode"),
        Patch(**{k: v for k, v in C.ALL_SHADE.items() if k != "lw"}, label=r"cell of $\it{all}$"),
    ], loc="lower center", bbox_to_anchor=(0.5, -0.2), ncol=6, frameon=False)
    paths = C.save(fig, "fig02_five_priors")
    if args is not None and getattr(args, "verbose", False):
        for row in report:
            print("  fig02 %-12s theta*=%8.2f  lit s=%.4f  settled s=%.4f  pos=%s shift=%s  "
                  "P_lit=%.4f P_H=%.4f" % row)
    return paths


if __name__ == "__main__":
    import types
    print(make(types.SimpleNamespace(verbose=True)))
