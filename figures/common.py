"""Shared style, helpers and cached computations for the paper's figures.

Visual encoding (kept from the notebook's own figures, and used in every figure):
    base world prior      grey, thin
    literal listener      blue, dashed
    tempered control      green, dotted
    full network          orange, solid
    data (Xiang et al.)   black markers
    cell of *all*         light red shading
"""

import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import torch  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CACHE = os.path.join(OUT, "cache")

PRIOR = dict(color="0.55", lw=0.9, label="base world prior")
LITERAL = dict(color="#1f5fa8", lw=1.2, ls="--", label=r"literal listener $q_{\mathrm{lit}}$")
TEMPERED = dict(color="#2a8a3e", lw=1.1, ls=":", label="tempered control")
FULL = dict(color="#e07b00", lw=1.5, label=r"full network $q_H$")
DATA = dict(color="black", marker="o", ms=3.5, lw=0.8, label="data")
ALL_SHADE = dict(color="#e8a0a0", alpha=0.35, lw=0)

SINGLE = 3.5     # inches, one journal column
DOUBLE = 7.2     # inches, two columns

PRIOR_LABELS = {
    "gaussian": r"$\mathcal{N}(0,1)$ in $\zeta$",
    "flat": "Beta(1, 1)",
    "skewed low": "Beta(1, 3)",
    "skewed high": "Beta(3, 1)",
    "delta (all)": "Beta(64, 1)",
}
CLASS_LABELS = {"absolute_max": "maximum standard", "absolute_min": "minimum standard"}
IMG_LABELS = {"shape": "shapes", "artifact": "artefacts"}

# Located full-network fits (paper, Sec. 4.2.2). Appendix F computes these inside
# `appendix_f_report` without storing them; pass --refit to make_figures.py to
# recompute them with the notebook's `locate_fit`.
FIT = {"absolute_max": (16, 7.22), "absolute_min": (4, 23.11)}


def style():
    plt.rcParams.update({
        "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
        "xtick.labelsize": 7, "ytick.labelsize": 7, "legend.fontsize": 7,
        "axes.spines.top": False, "axes.spines.right": False,
        "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight",
        "mathtext.fontset": "stix", "font.family": "STIXGeneral",
    })


def save(fig, name):
    os.makedirs(OUT, exist_ok=True)
    paths = []
    for ext in ("pdf", "png"):
        path = os.path.join(OUT, f"{name}.{ext}")
        fig.savefig(path)
        paths.append(path)
    plt.close(fig)
    return paths


# ------------------------------------------------------------------ small helpers

def np_(t):
    return t.detach().cpu().numpy() if isinstance(t, torch.Tensor) else np.asarray(t)


def logistic(z):
    return 1.0 / (1.0 + np.exp(-np.asarray(z, dtype=float)))


def logit(s):
    s = np.clip(np.asarray(s, dtype=float), 1e-15, 1 - 1e-15)
    return np.log(s / (1.0 - s))


def add_s_axis(ax, ticks=(0.01, 0.1, 0.5, 0.9, 0.99)):
    """A secondary x-axis in the proportion s above a zeta axis."""
    top = ax.secondary_xaxis("top", functions=(logistic, logit))
    top.set_xticks(list(ticks))
    top.set_xticklabels([f"{t:g}" for t in ticks])
    top.set_xlabel(r"proportion $s$")
    return top


def shade_all_cell(ax, net):
    ax.axvspan(net.theta_L, float(net.zeta[-1]), **ALL_SHADE)


def all_region(net):
    return (net.zeta >= net.theta_L).to(net.dtype)


def mass(net, q, region):
    return float((net.weights * q * region).sum())


def readouts(net, utterance="some", theta_u=None):
    """Densities in zeta: base world prior, literal listener, tempered control, full network."""
    prior = torch.exp(net.base_log_prior)
    literal = net.read_out(net.literal_fixed_point(utterance))
    tempered = net.read_out(net.closed_form_fixed_point(utterance, theta_u=0.0)[0])
    phi_S = net.closed_form_fixed_point(utterance, theta_u=theta_u)[0]
    full = net.read_out(phi_S)
    return {"prior": prior, "literal": literal, "tempered": tempered, "full": full,
            "phi_S": phi_S, "literal_field": net.literal_fixed_point(utterance)}


def leak(ns, net, utterance):
    """Mass of the settled belief on the region the entry excludes (Eq. 40)."""
    q = net.read_out(net.closed_form_fixed_point(utterance)[0])
    excluded = ns["exclusion_indicator"](utterance, net.zeta, net.theta_L)
    return float((net.weights * q * excluded).sum())


# ------------------------------------------------------------------ the Lambda x alpha plane

ALPHAS = [2.0 ** k for k in range(11)]          # 1 ... 1024   (Text cell 6)
LAMBDAS = [2.0 ** k for k in range(1, 12)]      # 2 ... 2048
ROUNDOFF = 1e-12                                # the notebook's zero band for shifts
SPACING = 0.12                                  # the default grid's node spacing


def plane(ns, Z=6.0, alphas=ALPHAS, lambdas=LAMBDAS, refresh=False):
    """The quantities Sec. 4.1.5 reads off the plane, cell by cell, each at its own theta_u*.

    Uses the notebook's definitions: mode nodes of phi_S*, ell_0 and ell_0 - phi_L; mode
    position zeta_{k*} < theta_L; mode shift k* < k0; mass shift and mass position on the
    all-region under "some"; the domain is where the entry for "no" holds (leak < 1/2).
    Cached in out/cache/plane_Z{Z}.npz.
    """
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"plane_Z{Z:g}.npz")
    if os.path.exists(path) and not refresh:
        data = np.load(path)
        return {k: data[k] for k in data.files}
    base = ns["evaluation_network"]
    K = int(round(2 * Z / SPACING)) + 1
    shape = (len(alphas), len(lambdas))
    fields = ("theta_u", "mode_model", "mode_prior", "mode_literal", "zeta_model", "zeta_prior",
              "zeta_literal",
              "theta_L", "upper_full", "upper_literal", "leak_no", "stiffness")
    out = {f: np.full(shape, np.nan) for f in fields}
    for i, a in enumerate(alphas):
        prior = ns["beta_world_prior"](a, 1.0)
        for j, lam in enumerate(lambdas):
            net = base.respawn(base_prior=prior, lexical_strength=lam,
                               grid_half_width=Z, num_nodes=K)
            r = readouts(net)
            region = all_region(net)
            nodes = [int(torch.argmax(f)) for f in (r["phi_S"], net.base_log_prior, r["literal_field"])]
            out["theta_u"][i, j] = net.theta_u
            out["mode_model"][i, j], out["mode_prior"][i, j], out["mode_literal"][i, j] = nodes
            out["zeta_model"][i, j] = float(net.zeta[nodes[0]])
            out["zeta_prior"][i, j] = float(net.zeta[nodes[1]])
            out["zeta_literal"][i, j] = float(net.zeta[nodes[2]])
            out["theta_L"][i, j] = net.theta_L
            out["upper_full"][i, j] = mass(net, r["full"], region)
            out["upper_literal"][i, j] = mass(net, r["literal"], region)
            out["leak_no"][i, j] = leak(ns, net, "no")
            out["stiffness"][i, j] = net.stiffest_state_rate()
    out["alphas"] = np.array(alphas)
    out["lambdas"] = np.array(lambdas)
    out["Z"] = np.array(Z)
    np.savez(path, **out)
    return out


def criteria(p):
    """Boolean maps of the four criteria, the two conjunctions and the domain."""
    shift = p["upper_full"] - p["upper_literal"]
    c = {
        "mode position": p["zeta_model"] < p["theta_L"],
        "mode shift": p["mode_model"] < p["mode_prior"],
        "mass position": p["upper_full"] < 0.5,
        "mass shift": np.where(np.abs(shift) < ROUNDOFF, 0.0, np.sign(shift)) < 0,
        "domain": p["leak_no"] < 0.5,
        "prior mode inside all": p["zeta_prior"] >= p["theta_L"],
    }
    c["mode conjunction"] = c["mode position"] & c["mode shift"]
    c["mass conjunction"] = c["mass position"] & c["mass shift"]
    return c


def floor(holds, lambdas):
    """Least sampled Lambda from which a criterion holds at every larger Lambda (Text cell 6)."""
    out = []
    for row in holds:
        value = np.nan
        for j in reversed(range(len(lambdas))):
            if not row[j]:
                break
            value = lambdas[j]
        out.append(value)
    return np.array(out)
