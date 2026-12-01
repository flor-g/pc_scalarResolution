"""Fig. 3 (Sec. 4.1.5): the concentration-lexical-strength plane.

(a) Which criteria hold in each cell of the 11 x 11 plane at Z = 6, K = 101, each cell at
    its own learned theta_u*; hatched cells lie outside H1's domain (the entry for "no"
    is overridden, leak >= 1/2).
(b) The sampled Lambda floors against alpha: the least Lambda from which a criterion holds
    at every larger sampled Lambda. Shows the crossing of the mass-shift and mass-position
    floors between alpha = 8 and 16, the V of the mass conjunction, and the shared
    ascending branch from alpha = 32.

Supplementary fig03s: panel (a) at every tested half-width Z = 5, 6, 7, 8, 10 (node spacing
held at 0.12), the visual form of the Sec. 4.1.5 table.
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

import common as C

CATEGORIES = [
    ("mode position fails", "#f2f2f2"),
    ("mode position only", "#c9d9ec"),
    ("mass conjunction", "#6fa0d0"),
    ("mode and mass conjunctions", "#1f4e8c"),
    ("mode conjunction only", "#d95f02"),   # empty on the default plane; kept so it shows if it occurs
]


def category_map(c):
    cat = np.zeros(c["mode position"].shape, dtype=int)
    cat[c["mode position"]] = 1
    cat[c["mass conjunction"]] = 2
    cat[c["mass conjunction"] & c["mode conjunction"]] = 3
    cat[c["mode conjunction"] & ~c["mass conjunction"]] = 4
    return cat


def draw_map(ax, p, c, *, labels=True, title=None):
    cat = category_map(c)
    cmap = ListedColormap([col for _, col in CATEGORIES])
    ax.imshow(cat, origin="lower", cmap=cmap, vmin=-0.5, vmax=len(CATEGORIES) - 0.5,
              aspect="equal", interpolation="nearest")
    outside = ~c["domain"]
    for i, j in zip(*np.nonzero(outside)):
        ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, hatch="////",
                                   edgecolor="0.45", lw=0))
    # mark the cells whose base-prior mode lies inside the cell of "all"
    for i, j in zip(*np.nonzero(c["prior mode inside all"])):
        ax.plot(j, i, marker=".", ms=2.2, color="0.25")
    lam, alp = p["lambdas"], p["alphas"]
    ax.set_xticks(range(len(lam)))
    ax.set_yticks(range(len(alp)))
    if labels:
        ax.set_xticklabels([f"{x:g}" for x in lam], rotation=90)
        ax.set_yticklabels([f"{a:g}" for a in alp])
        ax.set_xlabel(r"lexical strength $\Lambda$")
        ax.set_ylabel(r"concentration $\alpha$ of Beta($\alpha$, 1)")
    else:
        ax.set_xticklabels([])
        ax.set_yticklabels([])
    ax.tick_params(length=0)
    if title:
        ax.set_title(title)
    for s in ax.spines.values():
        s.set_visible(False)


def legend_handles():
    handles = [Patch(facecolor=col, edgecolor="0.6", lw=0.4, label=name) for name, col in CATEGORIES[:4]]
    handles.append(Patch(facecolor="white", edgecolor="0.45", hatch="////", lw=0.4,
                         label=r'outside the domain ("no" overridden)'))
    handles.append(plt.Line2D([], [], ls="", marker=".", color="0.25", ms=4,
                              label=r'base-prior mode inside the cell of "all"'))
    return handles


def make(ns, args=None):
    C.style()
    p = C.plane(ns, Z=6.0)
    c = C.criteria(p)
    lam, alp = p["lambdas"], p["alphas"]

    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(C.DOUBLE, 3.3),
                                     gridspec_kw={"width_ratios": [1, 1.15], "wspace": 0.35})
    draw_map(ax_a, p, c, title="(a)")
    ax_a.legend(handles=legend_handles(), loc="upper left", bbox_to_anchor=(0.0, -0.32),
                ncol=2, frameon=False, handlelength=1.2, columnspacing=1.0)

    series = [
        ("mode position (= mass position)", c["mode position"], dict(color="0.2", lw=1.4)),
        ("mass shift", c["mass shift"], dict(color="#2a8a3e", lw=1.2, ls="--")),
        ("mass conjunction", c["mass conjunction"], dict(color="#1f4e8c", lw=1.8)),
        ("mode conjunction", c["mode conjunction"], dict(color="#d95f02", lw=1.2, ls="-.")),
    ]
    # check the paper's statement that mode and mass position share their floors
    assert np.array_equal(C.floor(c["mode position"], lam), C.floor(c["mass position"], lam),
                          equal_nan=True), "mode and mass position floors differ on this plane"
    for k, (name, holds, kw) in enumerate(series):
        f = C.floor(holds, lam)
        jitter = 1.0 + 0.025 * (k - 1.5)          # separates overlapping lines slightly
        ax_b.plot(alp, f * jitter, marker="o", ms=3, label=name, **kw)
    ax_b.set_xscale("log", base=2)
    ax_b.set_yscale("log", base=2)
    ax_b.set_xticks(alp)
    ax_b.set_xticklabels([f"{a:g}" for a in alp])
    ax_b.set_yticks(lam)
    ax_b.set_yticklabels([f"{x:g}" for x in lam])
    ax_b.set_xlabel(r"concentration $\alpha$")
    ax_b.set_ylabel(r"floor in $\Lambda$")
    ax_b.set_title("(b)")
    ax_b.axvspan(8, 16, color="0.92", lw=0, label="mass-shift and mass-position\nfloors cross")
    ax_b.legend(loc="upper left", bbox_to_anchor=(0.0, -0.18), ncol=2, frameon=False)
    ax_b.set_ylim(lam[0] / 1.3, lam[-1] * 1.9)
    paths = C.save(fig, "fig03_plane")

    if getattr(args, "with_z", True):
        paths += make_supplement(ns)
    return paths


def make_supplement(ns, half_widths=(5.0, 6.0, 7.0, 8.0, 10.0)):
    C.style()
    fig, axes = plt.subplots(1, len(half_widths), figsize=(C.DOUBLE, 2.0))
    for k, (ax, Z) in enumerate(zip(axes, half_widths)):
        p = C.plane(ns, Z=Z)
        c = C.criteria(p)
        draw_map(ax, p, c, labels=(k == 0), title=f"$Z={Z:g}$")
    axes[0].legend(handles=legend_handles(), loc="upper left", bbox_to_anchor=(0.0, -0.55),
                   ncol=3, frameon=False)
    return C.save(fig, "fig03s_plane_by_half_width")


if __name__ == "__main__":
    import nbenv
    print(make(nbenv.load()))
