"""Fig. 8 (Sec. 4.1.7): the least number of atoms.

(a) Under "some" at Lambda = 512, Z = 6, the full network's mass on the cell of "all" against
    the number of atoms n (every admissible n from 2 to 40), for the five base world priors.
    Filled markers: the mode position criterion holds. The vertical tick marks each prior's
    least n (Sec. 4.1.7 table, first row).
(b) The least n against Lambda at Z = 6 (rows 1-4 of the Sec. 4.1.7 table). Open markers: at
    least one lexical entry fails to hold at that n (the table's asterisk), i.e. the
    configuration lies outside H1's domain.

Definitions follow Appendix A's `atoms_threshold_report`: node spacing 0.12, n admitted while
theta_L = log(2n - 1) < Z, an entry holds where its leak is below 1/2.
"""

import math

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np

from pcsr.grid import UTTERANCES
from pcsr.reports.tc4b_strong_lambda import strong_lambda_priors

import common as C

ORDER = ["gaussian", "flat", "skewed low", "skewed high", "delta (all)"]
COLOURS = {"gaussian": "#444444", "flat": "#1b9e77", "skewed low": "#7570b3",
           "skewed high": "#e7298a", "delta (all)": "#e07b00"}
TOP = 40


def probe(prior, n, lam, Z):
    K = int(round(2 * Z / C.SPACING)) + 1
    return C.network().respawn(num_atoms=n, lexical_strength=lam, base_prior=prior,
                                            grid_half_width=Z, num_nodes=K)


def entries_hold(net):
    return max(C.leak(net, y) for y in UTTERANCES) < 0.5


def scan(prior, lam, Z=6.0):
    admitted = [n for n in range(2, TOP + 1) if math.log(2 * n - 1) < Z]
    rows = []
    for n in admitted:
        net = probe(prior, n, lam, Z)
        r = C.readouts(net)
        k = int(r["phi_S"].argmax())
        rows.append((n, C.mass(net, r["full"], C.all_region(net)), float(net.zeta[k]) < net.theta_L))
    return rows


def least(rows):
    for n, _, ok in rows:
        if ok:
            return n
    return None


def make(args=None):
    C.style()
    priors = {name: p for name, (p, _) in strong_lambda_priors().items()}
    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(C.DOUBLE, 2.6),
                                     gridspec_kw={"width_ratios": [1.3, 1], "wspace": 0.75})
    report = {}
    for name in ORDER:
        rows = scan(priors[name], 512.0)
        n = np.array([r[0] for r in rows])
        m = np.array([r[1] for r in rows])
        ok = np.array([r[2] for r in rows])
        col = COLOURS[name]
        ax_a.plot(n, m, color=col, lw=1.0, label=C.PRIOR_LABELS[name])
        ax_a.scatter(n[ok], m[ok], s=9, color=col, zorder=3)
        ax_a.scatter(n[~ok], m[~ok], s=9, facecolor="white", edgecolor=col, zorder=3, lw=0.7)
        first = least(rows)
        report[name] = first
        if first is not None:
            ax_a.axvline(first, ymin=0.0, ymax=0.06, color=col, lw=2)
    ax_a.axhline(0.5, color="0.6", lw=0.6, ls="--")
    ax_a.axvline(10, color="0.8", lw=0.6)
    ax_a.set_xscale("log", base=2)
    ax_a.set_xticks([2, 4, 8, 16, 32])
    ax_a.set_xticklabels(["2", "4", "8", "16", "32"])
    ax_a.set_xlabel("number of atoms $n$")
    ax_a.set_ylabel(r"$q_H$(all-region $\mid$ $\it{some}$)")
    ax_a.set_ylim(-0.02, 1.02)
    ax_a.set_title("(a)", loc="left")
    prior_handles, _ = ax_a.get_legend_handles_labels()
    ax_a.legend(handles=prior_handles + [
        Line2D([], [], ls="", marker="o", ms=3.5, color="0.3", label="mode position holds"),
        Line2D([], [], ls="", marker="o", ms=3.5, mfc="white", mec="0.3", label="mode position fails"),
        Line2D([], [], color="0.3", lw=2, label="least $n$"),
        Line2D([], [], color="0.6", lw=0.6, ls="--", label="mass = 1/2"),
        Line2D([], [], color="0.8", lw=0.6, label="stipulated $n=10$"),
    ], frameon=False, fontsize=5.8, loc="upper left", bbox_to_anchor=(1.0, 1.0),
        title=r"$\Lambda=512$, $Z=6$" + "\n" + r"($\mathcal{N}$ and Beta(1, 3) coincide)",
        title_fontsize=5.8, alignment="left")

    lams = [8.0, 32.0, 128.0, 512.0]
    for k, name in enumerate(ORDER):
        xs, ys, holds = [], [], []
        for lam in lams:
            first = least(scan(priors[name], lam))
            if first is None:
                continue
            xs.append(lam)
            ys.append(first)
            holds.append(entries_hold(probe(priors[name], first, lam, 6.0)))
        xs = np.array(xs) * (1 + 0.04 * (k - 2))           # small dodge
        holds = np.array(holds, dtype=bool)
        ax_b.plot(xs, ys, color=COLOURS[name], lw=0.9)
        ax_b.scatter(xs[holds], np.array(ys)[holds], s=14, color=COLOURS[name], zorder=3)
        ax_b.scatter(xs[~holds], np.array(ys)[~holds], s=14, facecolor="white",
                     edgecolor=COLOURS[name], lw=0.9, zorder=3)
    ax_b.set_xscale("log", base=2)
    ax_b.set_xticks(lams)
    ax_b.set_xticklabels([f"{x:g}" for x in lams])
    ax_b.set_xlabel(r"lexical strength $\Lambda$")
    ax_b.set_ylabel("least $n$ for mode position")
    ax_b.yaxis.set_major_locator(plt.MaxNLocator(integer=True))
    ax_b.set_title("(b)", loc="left")
    ax_b.legend(handles=[
        Line2D([], [], ls="", marker="o", ms=4, color="0.3", label="entries hold"),
        Line2D([], [], ls="", marker="o", ms=4, mfc="white", mec="0.3", label="an entry fails to hold"),
    ], frameon=False, fontsize=5.8, loc="upper left", bbox_to_anchor=(1.0, 1.0),
        title="$Z=6$; colours as in (a)", title_fontsize=5.8,
        alignment="left")
    paths = C.save(fig, "fig08_atoms")
    if args is not None and getattr(args, "verbose", False):
        print("  fig08 least n at Lambda=512, Z=6:", report)
    return paths


if __name__ == "__main__":
    import types
    print(make(types.SimpleNamespace(verbose=True)))
