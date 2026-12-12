"""Fig. 6 (Secs. 3.2-3.3 and 3.5): the represented scale and the utility basis.

(a) The logit coordinate zeta on the grid [-Z, Z], with the proportion s on the top axis.
    Grey ticks are the Voronoi boundaries between the counts k/n (k = 0..n) at n = 10;
    the lexical threshold theta_L = log(2n - 1) puts the cells of counts 0 and n at the two
    ends. Bars show the region each entry EXCLUDES (chi_y = 1, exclusion coding).
(b) The two columns of the utility basis B: the odd column (tilt) and the even column
    (width), orthonormal under the quadrature and orthogonal to the constant field.
"""

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

from pcsr.grid import exclusion_indicator

import common as C

ENTRY_COLOURS = {"no": "#7570b3", "some": "#1b9e77", "all": "#d95f02"}


def make(args=None):
    C.style()
    net = C.network()
    z = np.asarray(net.zeta)
    n = int(round(net.num_atoms))
    Z = float(z[-1])

    fig, (ax_a, ax_b) = plt.subplots(2, 1, figsize=(C.DOUBLE * 0.72, 3.4),
                                     gridspec_kw={"height_ratios": [1.1, 1.0], "hspace": 0.75})
    # (a) cells and exclusions
    for k in range(n):                         # boundaries between counts k and k+1
        b = C.logit((k + 0.5) / n)
        ax_a.axvline(b, color="0.75", lw=0.6, zorder=0)
    for k in range(n + 1):                     # the counts themselves, where representable
        s = k / n
        if 0 < s < 1:
            ax_a.plot(C.logit(s), 3.55, "|", color="0.35", ms=5)
    for x, lab in ((-net.theta_L, r"$-\theta_L$"), (net.theta_L, r"$+\theta_L$")):
        ax_a.axvline(x, color="k", lw=0.9, ls="--")
        ax_a.text(x, -0.55, lab, ha="center", va="top", fontsize=7)
    for row, y in enumerate(("no", "some", "all")):
        chi = np.asarray(exclusion_indicator(y, net.zeta, net.theta_L))
        excluded = chi > 0.5
        ax_a.fill_between(z, 2.6 - row - 0.32, 2.6 - row + 0.32, where=excluded, step="mid",
                          color=ENTRY_COLOURS[y], alpha=0.75, lw=0)
        ax_a.text(-Z - 0.25, 2.6 - row, f"$\\it{{{y}}}$", ha="right", va="center", fontsize=7.5)
    ax_a.set_xlim(-Z, Z)
    ax_a.set_ylim(-0.2, 4.3)
    ax_a.set_yticks([])
    ax_a.spines["left"].set_visible(False)
    ax_a.set_xlabel(r"$\zeta$ on $[-Z, Z]$  (top: $s$)")
    ax_a.set_title("(a)", loc="left")
    C.add_s_axis(ax_a, ticks=(0.01, 0.05, 0.2, 0.5, 0.8, 0.95, 0.99)).set_xlabel("")
    ax_a.legend(handles=[
        Patch(facecolor="0.55", alpha=0.75, label=r"region the entry excludes ($\chi_y=1$)"),
        Line2D([], [], color="k", lw=0.9, ls="--", label=r"$\pm\theta_L=\pm\log(2n-1)$"),
        Line2D([], [], color="0.75", lw=0.6, label=f"boundaries between counts $k/n$, $n={n}$"),
        Line2D([], [], color="0.35", ls="", marker="|", ms=5, label="counts $k/n$"),
    ], loc="upper left", bbox_to_anchor=(1.01, 1.0), frameon=False, fontsize=6.5)

    # (b) the utility basis
    B = np.asarray(net.basis)
    odd = [j for j in range(B.shape[1]) if np.allclose(B[:, j], -B[::-1, j], atol=1e-9)]
    even = [j for j in range(B.shape[1]) if np.allclose(B[:, j], B[::-1, j], atol=1e-9)]
    for j in range(B.shape[1]):
        kind = "odd: tilt" if j in odd else "even: width" if j in even else "mixed parity"
        ax_b.plot(z, B[:, j], lw=1.3, ls="-" if j in odd else "--", label=f"column {j + 1} ({kind})")
    ax_b.axhline(0, color="0.7", lw=0.6)
    ax_b.set_xlim(-Z, Z)
    ax_b.set_xlabel(r"$\zeta$")
    ax_b.set_ylabel(r"$B_{kj}$")
    ax_b.set_title("(b)", loc="left")
    ax_b.legend(frameon=False, loc="upper left", bbox_to_anchor=(1.01, 1.0), fontsize=6.5,
                title=r"utility basis $B$, $m=2$" + "\n" + r"$B^{\mathsf{T}}WB=I$, $B^{\mathsf{T}}W\mathbf{1}=0$",
                title_fontsize=6.5, alignment="left")
    return C.save(fig, "fig06_scale")


if __name__ == "__main__":
    print(make())
