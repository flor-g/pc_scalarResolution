"""Fig. 1 (Sec. 3.3): the architecture as units and connections.

A schematic of the prediction chain y <- phi_L <- phi_S <- phi_u <- 1 (Eq. 3.4) with its error
units. Descending arrows carry predictions, ascending dashed arrows carry precision-weighted
errors. The lexical field is clamped by the utterance; ell_0 enters g_L as weights from a tonic
unit (Eq. 3.3); utility predicts the situation field through theta_u B and receives errors
through theta_u B^T W (Eq. 3.6); the terminating prior mu_u anchors utility (Eq. 3.7).
theta_u is the one plastic parameter: at m = 2 its update (Eq. 3.10) pools products formed at
two utility units, which is where local plasticity fails (Sec. 3.4).

This is a drafted diagram, not a data plot; it may be easier to finish in a vector editor
from the PDF this script writes.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

import common as C

PRED = dict(color="0.15", lw=1.0, arrowstyle="-|>", mutation_scale=7)
ERR = dict(color="#c0392b", lw=1.0, ls=(0, (3, 2)), arrowstyle="-|>", mutation_scale=7)


def arrow(ax, a, b, kind=PRED, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f"arc3,rad={rad}", **kind))


def units(ax, xs, y, r=0.11, face="white", edge="0.2", lw=0.9, hatch=None):
    for x in xs:
        ax.add_patch(Circle((x, y), r, facecolor=face, edgecolor=edge, lw=lw, hatch=hatch, zorder=3))


def label(ax, x, y, text, **kw):
    kw.setdefault("fontsize", 7.5)
    ax.text(x, y, text, ha=kw.pop("ha", "center"), va=kw.pop("va", "center"), **kw)


def make(ns=None, args=None):
    C.style()
    fig, ax = plt.subplots(figsize=(C.DOUBLE * 0.8, 4.75))
    ax.set_xlim(-0.2, 8.8)
    ax.set_ylim(-0.8, 6.2)
    ax.set_aspect("equal")
    ax.axis("off")

    field = [1.2 + 0.42 * k for k in range(9)]          # K grid nodes, drawn as nine
    X_ERR = 6.35

    # levels: y coordinates
    Y = {"tonic": 5.9, "u": 4.9, "S": 3.1, "L": 1.3, "y": 0.0}

    # tonic unit and terminating prior
    units(ax, [3.4], Y["tonic"], r=0.14, face="0.85")
    label(ax, 3.4, Y["tonic"], "1", fontsize=7)
    label(ax, 3.75, Y["tonic"] + 0.02, "tonic unit", ha="left", fontsize=6.5, color="0.35")

    # utility level: m = 2 units, error units
    ux = [2.95, 3.85]
    units(ax, ux, Y["u"], r=0.16, face="#fde3c2")
    label(ax, 1.35, Y["u"], r"$\varphi_u\in\mathbb{R}^m$" + "\n(utility, $m=2$)", fontsize=7)
    units(ax, [X_ERR, X_ERR + 0.4], Y["u"], r=0.1, face="#f6d5d1", edge="#c0392b")
    label(ax, X_ERR + 0.95, Y["u"], r"$\varepsilon_u$ ($m$ units)", ha="left")
    arrow(ax, (3.4, Y["tonic"] - 0.15), (3.4, Y["u"] + 0.2))
    label(ax, 3.48, (Y["tonic"] + Y["u"]) / 2 + 0.05, r"$\mu_u$ (fixed)", ha="left", fontsize=6.5)

    # situation level: field over K nodes
    units(ax, field, Y["S"], face="#dbe7f3")
    label(ax, 0.55, Y["S"], r"$\varphi_S\in\mathbb{R}^K$" + "\n(situation\nfield)", fontsize=7)
    units(ax, [X_ERR, X_ERR + 0.4], Y["S"], r=0.1, face="#f6d5d1", edge="#c0392b")
    label(ax, X_ERR + 0.95, Y["S"], r"$\varepsilon_S$ ($K$ units)", ha="left")

    # lexical level: clamped field
    units(ax, field, Y["L"], face="0.92", hatch="////")
    label(ax, 0.55, Y["L"], r"$\varphi_L=\Lambda\chi_y$" + "\n(clamped)", fontsize=7)
    units(ax, [X_ERR, X_ERR + 0.4], Y["L"], r=0.1, face="#f6d5d1", edge="#c0392b")
    label(ax, X_ERR + 0.95, Y["L"], r"$\varepsilon_L$ ($K$ units)", ha="left")

    # utterance
    ax.add_patch(FancyBboxPatch((2.75, Y["y"] - 0.2), 1.3, 0.4, boxstyle="round,pad=0.05",
                                facecolor="white", edgecolor="0.2", lw=0.9))
    label(ax, 3.4, Y["y"], r"utterance $y$")
    arrow(ax, (3.4, Y["y"] + 0.27), (3.4, Y["L"] - 0.16))
    label(ax, 3.5, (Y["y"] + Y["L"]) / 2, "clamps", ha="left", fontsize=6.5, color="0.35")

    # predictions (descending) and errors (ascending)
    arrow(ax, (2.6, Y["u"] - 0.18), (2.0, Y["S"] + 0.17))
    label(ax, 1.05, (Y["u"] + Y["S"]) / 2 - 0.05,
          r"$g_S=\theta_u B\varphi_u$" + "\n" + r"(fixed $B$," + "\n" + r"one gain $\theta_u$)", fontsize=6.5)
    arrow(ax, (4.9, Y["S"] + 0.17), (4.2, Y["u"] - 0.18), ERR)
    label(ax, 5.05, (Y["u"] + Y["S"]) / 2 + 0.12, r"$\theta_u B^{\mathsf{T}}W\varepsilon_S$", ha="left",
          fontsize=6.5, color="#c0392b")

    arrow(ax, (2.0, Y["S"] - 0.17), (2.0, Y["L"] + 0.17))
    label(ax, 2.1, (Y["S"] + Y["L"]) / 2, r"$g_L=\ell_0-\varphi_S$", ha="left", fontsize=6.5)
    arrow(ax, (4.6, Y["L"] + 0.17), (4.6, Y["S"] - 0.17), ERR)
    label(ax, 4.7, (Y["S"] + Y["L"]) / 2, r"$\varepsilon_L$ to each node", ha="left",
          fontsize=6.5, color="#c0392b")

    # ell_0 as weights from a tonic unit into the lexical prediction
    units(ax, [1.0], 2.2, r=0.12, face="0.85")
    label(ax, 1.0, 2.2, "1", fontsize=6.5)
    arrow(ax, (1.13, 2.17), (1.92, 2.0))
    label(ax, 1.0, 2.52, r"$\ell_0=\log p_0$ (fixed)", fontsize=6.3, color="0.3")

    # links from levels to their error units
    for key in ("u", "S", "L"):
        ax.plot([5.35 if key != "u" else 4.05, X_ERR - 0.12], [Y[key], Y[key]],
                color="#c0392b", lw=0.5, ls=":")

    # the plastic parameter and the locality failure
    ax.add_patch(FancyBboxPatch((4.75, -0.12), 3.95, 0.8, boxstyle="round,pad=0.06",
                                facecolor="#fff7e6", edgecolor="#e07b00", lw=0.8))
    label(ax, 4.85, 0.28,
          r"plastic: $\theta_u$ only.  $\tau_\theta\dot\theta_u=\sum_{j=1}^{m}\varphi_{u,j}\,b_j^{\mathsf{T}}W\varepsilon_S$"
          + "\n" + r"$m=1$: local at the unit;  $m=2$: pools two sites (§3.4)",
          ha="left", fontsize=6.0)

    # legend
    ax.add_patch(FancyArrowPatch((5.3, -0.5), (5.9, -0.5), **PRED))
    label(ax, 6.0, -0.5, "prediction", ha="left", fontsize=6.5)
    ax.add_patch(FancyArrowPatch((7.0, -0.5), (7.6, -0.5), **ERR))
    label(ax, 7.7, -0.5, "error", ha="left", fontsize=6.5)
    return C.save(fig, "fig01_architecture")


if __name__ == "__main__":
    print(make())
