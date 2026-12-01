"""Fig. 7 (Sec. 4.1.7, last paragraph): the direction of mode displacement.

For every cell of the Z = 6 plane in which the mode under "some" moves, the displacement of
the settled mode from the literal mode (in grid nodes; negative = downwards, the direction
of strengthening), against the literal mode's location in s. The four diffuse base world
priors at Lambda = 512 are added as larger markers. The paper locates the transition near
s = 0.9405: upward shifts below it, downward shifts above it, and all three outcomes at it.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

import common as C

TRANSITION_S = 0.9405
MARKERS = {"gaussian": "D", "flat": "s", "skewed low": "^", "skewed high": "v"}


def make(ns, args=None):
    C.style()
    p = C.plane(ns, Z=6.0)
    c = C.criteria(p)
    disp = p["mode_model"] - p["mode_literal"]
    s_lit = C.logistic(p["zeta_literal"])
    lam = np.broadcast_to(p["lambdas"][None, :], disp.shape)
    moved = disp != 0

    fig, ax = plt.subplots(figsize=(C.SINGLE, 2.6))
    norm = LogNorm(vmin=p["lambdas"].min(), vmax=p["lambdas"].max())
    cmap = plt.get_cmap("viridis")
    for inside in (True, False):
        sel = moved & (c["domain"] == inside)
        colours = cmap(norm(lam[sel]))
        ax.scatter(s_lit[sel], disp[sel], s=14, marker="o", linewidths=0.6 if not inside else 0.2,
                   facecolors=colours if inside else "none",
                   edgecolors="k" if inside else colours,
                   label="plane cell, in domain" if inside else "plane cell, entry overridden")
    # the four diffuse priors at Lambda = 512
    base = ns["evaluation_network"]
    for name, prior in ns["part_d_priors"]().items():
        net = base.respawn(base_prior=prior, lexical_strength=512.0)
        r = C.readouts(net)
        k_lit = int(r["literal_field"].argmax())
        k_set = int(r["phi_S"].argmax())
        ax.scatter(C.logistic(float(net.zeta[k_lit])), k_set - k_lit, marker=MARKERS[name], s=30,
                   facecolor="white", edgecolor="#e07b00", lw=1.1, zorder=5,
                   label=f"{C.PRIOR_LABELS[name]}, $\\Lambda=512$")
    ax.axhline(0, color="0.6", lw=0.6)
    ax.axvline(TRANSITION_S, color="0.3", lw=0.7, ls="--", label=f"transition, $s\\approx{TRANSITION_S}$")
    ax.set_xscale("logit")
    ticks = [0.2, 0.5, 0.8, 0.9, 0.95, 0.99]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:g}" for t in ticks])
    ax.xaxis.set_minor_locator(plt.NullLocator())
    ax.set_xlabel(r"literal mode under $\it{some}$, as proportion $s$ (logit scale)")
    ax.set_ylabel("settled minus literal mode (grid nodes)")
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=norm, cmap="viridis"), ax=ax, pad=0.02, aspect=30)
    cb.set_ticks([2, 8, 32, 128, 512, 2048])
    cb.set_ticklabels(["2", "8", "32", "128", "512", "2048"])
    cb.minorticks_off()
    cb.set_label(r"lexical strength $\Lambda$")
    ax.legend(loc="upper left", bbox_to_anchor=(-0.02, -0.2), ncol=2, frameon=False, fontsize=6)
    return C.save(fig, "fig07_mode_direction")


if __name__ == "__main__":
    import nbenv
    print(make(nbenv.load()))
