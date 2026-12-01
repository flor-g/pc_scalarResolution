"""Fig. 4 (Secs. 4.2.3-4.2.4): degree profiles by class and image type.

For each absolute class (rows) and image type (columns), the mass at each of the five image
positions, averaged over the scored items, in the adjective's own ordering:
    Experiment 1's elicited prior (grey), the literal listener q_lit (blue dashed), the
    tempered control (green dotted), the full network q_H (orange), and Experiment 3's
    response proportions (black).
All read-outs are evaluated at each class's located full-network fit (n, Lambda), as in the
second table of Sec. 4.2.2. The panel title gives the full network's R^2 for the condition.

Requires Appendix F's data (data/xiang_2022/xiang_items.csv).
"""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

import common as C

LEVELS = [("q_lit", C.LITERAL), ("tempered", C.TEMPERED), ("model", C.FULL)]


def mean_profile(ns, keys, n, lam, level):
    return np.mean([ns["profile_of"](k, n, lam, level) for k in keys], axis=0)


def observed_profile(ns, keys):
    rows = []
    for k in keys:
        item = ns["xiang_items"][k]
        rows.append([d if o else np.nan for d, o in zip(item["data"], item["observed"])])
    return np.nanmean(np.array(rows, dtype=float), axis=0)


def make(ns, args=None):
    if not ns["DATA_AVAILABLE"]:
        print("  fig04 skipped: Appendix F data not found")
        return []
    C.style()
    fits = getattr(args, "fits", None) or C.FIT
    x = np.arange(1, 6)
    fig, axes = plt.subplots(2, 2, figsize=(C.DOUBLE * 0.82, 4.0), sharex=True, sharey="row")
    for row, cls in enumerate(ns["CLASSES_F"]):
        n, lam = fits[cls]
        for col, img in enumerate(("shape", "artifact")):
            ax = axes[row, col]
            keys = ns["by_class"](cls, img)
            prior = np.mean([ns["item_prior"](k) for k in keys], axis=0)
            ax.plot(x, prior, marker="s", ms=2.5, **C.PRIOR)
            for level, style in LEVELS:
                ax.plot(x, mean_profile(ns, keys, n, lam, level), marker="o", ms=2.5, **style)
            ax.plot(x, observed_profile(ns, keys), **C.DATA)
            r2 = ns["class_r_squared"](cls, n, lam, "model", img_type=img)[0]
            ax.set_title(f"{C.CLASS_LABELS[cls]}, {C.IMG_LABELS[img]}", fontsize=7)
            ax.legend(handles=[Line2D([], [], color=C.FULL["color"], lw=1.5,
                                      label=f"full network $R^2={r2:.3f}$")],
                      loc="upper left", frameon=False, fontsize=6, handlelength=1.4)
            ax.set_xticks(x)
            if row == 1:
                ax.set_xlabel("image position (adjective's own ordering)")
            if col == 0:
                ax.set_ylabel(f"mass\n($n={n}$, $\\Lambda={lam:.2f}$)")
    fig.tight_layout()
    handles = [Line2D([], [], marker="s", ms=2.5, **C.PRIOR)]
    handles += [Line2D([], [], marker="o", ms=2.5, **style) for _, style in LEVELS]
    handles += [Line2D([], [], **C.DATA)]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.07), ncol=5, frameon=False)
    return C.save(fig, "fig04_profiles")


if __name__ == "__main__":
    import nbenv
    print(make(nbenv.load()))
