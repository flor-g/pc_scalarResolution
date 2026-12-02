"""Fig. 11 (short version, Sec. 3.3): the network in Bogacz's (2017, Fig. 5) convention.

Drawn after the user's sketch of 2026-12-02. State units sit on the bottom row and error units
above them. Each circle is a group of units (K for the lexical and situation levels and their
errors, m for utility and its errors, one tonic unit), and each line a matrix of connections,
one-to-one except the g_S pair (theta_u B, K x m). A pair of parallel lines is a pair of reciprocal connections; a single line is a
one-way connection. An arrowhead marks an excitatory connection and a filled dot an inhibitory
one, read as the sign of the term in the dynamics (nbtc 3 §7):

    eps_L = phi_L + phi_S - ell_0          (g_L = ell_0 - phi_S, so phi_S excites eps_L)
    eps_S = phi_S - theta_u B phi_u
    eps_u = phi_u - mu_u
    d phi_S ~ -eps_S - eps_L               (eps_L inhibits phi_S)
    d phi_u ~ -eps_u + theta_u B^T W eps_S

As in Bogacz (2017), each direction of a prediction pair has its own label: the descending
prediction carries the generative function, g_L(phi_S) = ell_0 - phi_S or g_S(phi_u) = theta_u B phi_u,
and the ascending error carries its derivative, g'_L = -I or g'_S = theta_u B. The legend, on the
right, gives these definitions; that g' is the derivative of g in its argument belongs in the caption. The utility prior's constant mu_u labels the tonic line.
phi_L is clamped by the utterance, so it only excites eps_L. ell_0 is a constant of the
generative function g_L and, by Bogacz's convention, is not drawn. The signs on the g_S pair
are those of the terms; theta_u itself can be negative.
"""

import math

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch

import common as C

R = 0.34            # unit radius
GAP = 0.075         # half the spacing of a reciprocal pair
LW = 0.9
INK = "0.12"


def unit(ax, x, y, text):
    ax.add_patch(Circle((x, y), R, facecolor="white", edgecolor=INK, lw=LW, zorder=3))
    ax.text(x, y, text, ha="center", va="center", fontsize=10, zorder=4)


def one_way(ax, a, b, kind, offset=0.0, r_a=R, r_b=R):
    """A connection from a to b, shifted sideways by offset; kind 'exc' or 'inh'."""
    (xa, ya), (xb, yb) = a, b
    d = math.hypot(xb - xa, yb - ya)
    ux, uy = (xb - xa) / d, (yb - ya) / d
    nx, ny = -uy, ux
    # start and end on the circles, allowing for the sideways shift
    sa = math.sqrt(max(r_a ** 2 - offset ** 2, 0.0)) if r_a else 0.0
    sb = math.sqrt(max(r_b ** 2 - offset ** 2, 0.0)) if r_b else 0.0
    p0 = (xa + ux * sa + nx * offset, ya + uy * sa + ny * offset)
    p1 = (xb - ux * sb + nx * offset, yb - uy * sb + ny * offset)
    if kind == "exc":
        ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=9,
                                     color=INK, lw=LW, shrinkA=0, shrinkB=0, zorder=2))
    else:
        dot = 0.055
        q1 = (p1[0] - ux * dot, p1[1] - uy * dot)
        ax.plot([p0[0], q1[0]], [p0[1], q1[1]], color=INK, lw=LW, zorder=2,
                solid_capstyle="butt")
        ax.add_patch(Circle(q1, dot, facecolor=INK, edgecolor=INK, lw=0, zorder=2))


def reciprocal(ax, a, b, kind_ab, kind_ba):
    """A pair: a -> b drawn on one side, b -> a on the other."""
    one_way(ax, a, b, kind_ab, offset=GAP)
    one_way(ax, b, a, kind_ba, offset=GAP)


def side_label(ax, a, b, text, side, dist=0.36, along=0.5):
    """Label the line of the pair a -> b on the given side (+1: the side one_way(a, b) is drawn on)."""
    (xa, ya), (xb, yb) = a, b
    d = math.hypot(xb - xa, yb - ya)
    ux, uy = (xb - xa) / d, (yb - ya) / d
    nx, ny = -uy, ux
    px, py = xa + (xb - xa) * along, ya + (yb - ya) * along
    ax.text(px + side * nx * dist, py + side * ny * dist, text, ha="center", va="center", fontsize=9)


def make(ns=None, args=None):
    C.style()
    fig, ax = plt.subplots(figsize=(C.DOUBLE, 2.35))
    ax.set_xlim(-0.9, 12.4)
    ax.set_ylim(-0.55, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")

    bot, top = 0.0, 1.75
    x = {"L": 1.0, "S": 3.0, "u": 5.0, "1": 7.0}
    phi = {k: (x[k], bot) for k in ("L", "S", "u")}
    eps = {k: (x[k], top) for k in ("L", "S", "u")}
    tonic = (x["1"], bot)

    for k, sub in (("L", "L"), ("S", "S"), ("u", "u")):
        unit(ax, *phi[k], rf"$\varphi_{sub}$")
        unit(ax, *eps[k], rf"$\varepsilon_{sub}$")
    unit(ax, *tonic, "1")

    # the utterance clamps the lexical field
    ax.add_patch(FancyArrowPatch((-0.55, bot), (x["L"] - R - 0.04, bot), arrowstyle="-|>",
                                 mutation_scale=9, color=INK, lw=LW, shrinkA=0, shrinkB=0))
    ax.text(-0.72, bot, r"$y$", ha="center", va="center", fontsize=11)

    # lexical level: the clamped field only excites its error unit
    one_way(ax, phi["L"], eps["L"], "exc")

    # situation level
    reciprocal(ax, phi["S"], eps["L"], "exc", "inh")   # phi_S excites eps_L; eps_L inhibits phi_S
    reciprocal(ax, phi["S"], eps["S"], "exc", "inh")   # phi_S excites eps_S; eps_S inhibits phi_S

    # utility level
    reciprocal(ax, phi["u"], eps["S"], "inh", "exc")   # prediction theta_u B phi_u; error back up
    reciprocal(ax, phi["u"], eps["u"], "exc", "inh")

    # each direction of a prediction pair carries its own label, as in Bogacz (2017):
    # the descending prediction g, the ascending error through the derivative g'
    side_label(ax, phi["S"], eps["L"], r"$g_L$", +1)
    side_label(ax, phi["S"], eps["L"], r"$g′_L$", -1)
    side_label(ax, phi["u"], eps["S"], r"$g_S$", +1)
    side_label(ax, phi["u"], eps["S"], r"$g′_S$", -1)

    # terminating prior: one-way from the tonic unit
    one_way(ax, tonic, eps["u"], "inh")
    side_label(ax, tonic, eps["u"], r"$\mu_u$", -1, dist=0.3)

    # legend, on the right
    lx, ty = 8.2, 2.0
    step = 0.48
    ax.add_patch(FancyArrowPatch((lx, ty), (lx + 0.7, ty), arrowstyle="-|>", mutation_scale=9,
                                 color=INK, lw=LW, shrinkA=0, shrinkB=0))
    ax.text(lx + 0.85, ty, "excitatory", ha="left", va="center", fontsize=8)
    ax.plot([lx, lx + 0.64], [ty - step, ty - step], color=INK, lw=LW, solid_capstyle="butt")
    ax.add_patch(Circle((lx + 0.7, ty - step), 0.055, facecolor=INK, edgecolor=INK, lw=0))
    ax.text(lx + 0.85, ty - step, "inhibitory", ha="left", va="center", fontsize=8)
    defs = [
        r"$g_L(\varphi_S)=\ell_0-\varphi_S,\quad g′_L=-I$",
        r"$g_S(\varphi_u)=\theta_u B\varphi_u,\quad g′_S=\theta_u B$",
    ]
    for i, d in enumerate(defs):
        ax.text(lx, ty - (2.25 + i) * step, d, ha="left", va="center", fontsize=8)
    return C.save(fig, "fig11_network")


if __name__ == "__main__":
    print(make())
