"""Fig. 10 (Sec. 4.2.2): the R^2 landscape over (n, Lambda).

For each absolute class (rows) and read-out (columns: full network, literal listener), R^2
against Experiment 3 over Appendix F's ladder, n = 4 ... 128 and Lambda = 4 ... 1024. Cells
within RESOLUTION_F (0.005) of the class-and-read-out maximum are outlined: the maximum
class's plateau against the minimum class's bounded band, which Sec. 6.1 relies on. The
star marks the located full-network fit.

Requires Appendix F's data (data/xiang_2022/xiang_items.csv).
"""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

import common as C

READOUTS = [("model", "full network"), ("q_lit", "literal listener")]


def grid(ns, cls, level):
    ns_, ls_ = ns["N_LADDER_F"], ns["LAMBDA_LADDER_F"]
    out = np.full((len(ns_), len(ls_)), np.nan)
    for i, n in enumerate(ns_):
        for j, lam in enumerate(ls_):
            out[i, j] = ns["class_r_squared"](cls, n, lam, level)[0]
    return out


def make(ns, args=None):
    if not ns["DATA_AVAILABLE"]:
        print("  fig10 skipped: Appendix F data not found")
        return []
    C.style()
    fits = getattr(args, "fits", None) or C.FIT
    n_ladder, l_ladder = ns["N_LADDER_F"], ns["LAMBDA_LADDER_F"]
    fig, axes = plt.subplots(2, 2, figsize=(C.DOUBLE * 0.82, 4.4), sharex=True, sharey=True,
                             gridspec_kw={"hspace": 0.5})
    for row, cls in enumerate(ns["CLASSES_F"]):
        for col, (level, name) in enumerate(READOUTS):
            ax = axes[row, col]
            r2 = grid(ns, cls, level)
            im = ax.imshow(r2, origin="lower", cmap="magma", vmin=0, vmax=1, aspect="auto",
                           interpolation="nearest")
            best = np.nanmax(r2)
            for i, j in zip(*np.nonzero(r2 >= best - ns["RESOLUTION_F"])):
                ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, edgecolor="#4fc3f7", lw=1.2))
            if level == "model":
                n_fit, l_fit = fits[cls]
                jx = np.interp(np.log2(l_fit), np.log2(l_ladder), np.arange(len(l_ladder)))
                iy = np.interp(np.log2(n_fit), np.log2(n_ladder), np.arange(len(n_ladder)))
                ax.plot(jx, iy, marker="*", ms=9, color="#4fc3f7", mec="k", mew=0.4)
            ax.set_title(f"{C.CLASS_LABELS[cls]}, {name}", fontsize=7)
            ax.set_xticks(range(len(l_ladder)))
            ax.set_xticklabels([f"{x:g}" for x in l_ladder], rotation=90)
            ax.set_yticks(range(len(n_ladder)))
            ax.set_yticklabels([str(n) for n in n_ladder])
            if row == 1:
                ax.set_xlabel(r"lexical strength $\Lambda$")
            if col == 0:
                ax.set_ylabel("number of atoms $n$")
    fig.colorbar(im, ax=axes, shrink=0.8, label="$R^2$ against Experiment 3")
    fig.legend(handles=[
        Patch(facecolor="none", edgecolor="#4fc3f7", lw=1.2, label=r"within 0.005 of the panel's maximum $R^2$"),
        Line2D([], [], ls="", marker="*", ms=9, color="#4fc3f7", mec="k", mew=0.4,
               label="located full-network fit"),
    ], loc="lower center", bbox_to_anchor=(0.45, -0.09), ncol=2, frameon=False)
    return C.save(fig, "fig10_fit_landscape")


if __name__ == "__main__":
    import nbenv
    print(make(nbenv.load()))
