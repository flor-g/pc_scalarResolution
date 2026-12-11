"""Shared style, helpers and the Lambda x alpha plane for the paper's figures.

Every model quantity comes from the package `pcsr` (src/pcsr/): the network, the priors, the
criteria's read-outs and Appendix F's readers and fits. The located full-network fits are read
from results/numbers.json, which `python -m pcsr run appf` writes.

Visual encoding (kept from the diagnostic plots, pcsr.plots, and used in every figure):
    base world prior      grey, thin
    literal listener      blue, dashed
    tempered control      green, dotted
    full network          orange, solid
    data (Xiang et al.)   black markers
    cell of *all*         light red shading
"""

import functools
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from pcsr import numbers  # noqa: E402
from pcsr.grid import exclusion_indicator  # noqa: E402
from pcsr.network import default_network  # noqa: E402
from pcsr.priors import beta_world_prior  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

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


@functools.cache
def network():
    """The evaluation network, as `python -m pcsr run` builds it."""
    return default_network()


@functools.cache
def appf():
    """Appendix F's module, set on `network()`; None if its two data files are absent.

    The module reads data/xiang_2022/xiang_items.csv when it is imported, from the repository
    root or from PCSR_DATA_ROOT (make_figures.py --data-root).
    """
    try:
        from pcsr.reports import appf_xiang
    except FileNotFoundError:
        return None
    if not (appf_xiang.xiang_items and os.path.exists(appf_xiang.EXPT2_CSV)):
        return None
    appf_xiang.evaluation_network = network()      # as `appf_xiang.run` sets it
    return appf_xiang


def located_fits():
    """Each class's located full-network fit (n, Lambda), Appendix F's block F.3 (Sec. 4.2.2).

    Read from results/numbers.json; make_figures.py --refit recomputes them instead.
    """
    data = numbers.load()
    if "appf_xiang" not in data:
        raise SystemExit("results/numbers.json holds no Appendix F numbers: "
                         "run `python -m pcsr run appf`, or pass --refit")
    return {cls: (int(fit["model"]["n"]), fit["model"]["lam"])
            for cls, fit in data["appf_xiang"]["F.3"].items()}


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
        # No creation date in the PDF, so that an unchanged figure is saved byte for byte the
        # same and does not show as modified in git (refactoring.md R31). The PNG has none.
        fig.savefig(path, metadata={"CreationDate": None} if ext == "pdf" else None)
        paths.append(path)
    plt.close(fig)
    return paths


# ------------------------------------------------------------------ small helpers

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
    return (net.zeta >= net.theta_L).astype(net.dtype)


def mass(net, q, region):
    return float((net.weights * q * region).sum())


def readouts(net, utterance="some", theta_u=None):
    """Densities in zeta: base world prior, literal listener, tempered control, full network."""
    prior = np.exp(net.base_log_prior)
    literal = net.read_out(net.literal_fixed_point(utterance))
    tempered = net.read_out(net.closed_form_fixed_point(utterance, theta_u=0.0)[0])
    phi_S = net.closed_form_fixed_point(utterance, theta_u=theta_u)[0]
    full = net.read_out(phi_S)
    return {"prior": prior, "literal": literal, "tempered": tempered, "full": full,
            "phi_S": phi_S, "literal_field": net.literal_fixed_point(utterance)}


def leak(net, utterance):
    """Mass of the settled belief on the region the entry excludes (Eq. 40)."""
    q = net.read_out(net.closed_form_fixed_point(utterance)[0])
    excluded = exclusion_indicator(utterance, net.zeta, net.theta_L)
    return float((net.weights * q * excluded).sum())


# ------------------------------------------------------------------ the Lambda x alpha plane

ALPHAS = [2.0 ** k for k in range(11)]          # 1 ... 1024   (Text cell 6)
LAMBDAS = [2.0 ** k for k in range(1, 12)]      # 2 ... 2048
ROUNDOFF = 1e-12                                # the reports' zero band for shifts
SPACING = 0.12                                  # the default grid's node spacing


def plane(Z=6.0, alphas=ALPHAS, lambdas=LAMBDAS):
    """The quantities Sec. 4.1.5 reads off the plane, cell by cell, each at its own theta_u*.

    Uses the package's definitions: mode nodes of phi_S*, ell_0 and ell_0 - phi_L; mode
    position zeta_{k*} < theta_L; mode shift k* < k0; mass shift and mass position on the
    all-region under "some"; the domain is where the entry for "no" holds (leak < 1/2).
    Computed on each call: about 0.02 s a plane, so nothing is cached.
    """
    base = network()
    K = int(round(2 * Z / SPACING)) + 1
    shape = (len(alphas), len(lambdas))
    fields = ("theta_u", "mode_model", "mode_prior", "mode_literal", "zeta_model", "zeta_prior",
              "zeta_literal",
              "theta_L", "upper_full", "upper_literal", "leak_no", "stiffness")
    out = {f: np.full(shape, np.nan) for f in fields}
    for i, a in enumerate(alphas):
        prior = beta_world_prior(a, 1.0)
        for j, lam in enumerate(lambdas):
            net = base.respawn(base_prior=prior, lexical_strength=lam,
                               grid_half_width=Z, num_nodes=K)
            r = readouts(net)
            region = all_region(net)
            nodes = [int(np.argmax(f)) for f in (r["phi_S"], net.base_log_prior, r["literal_field"])]
            out["theta_u"][i, j] = net.theta_u
            out["mode_model"][i, j], out["mode_prior"][i, j], out["mode_literal"][i, j] = nodes
            out["zeta_model"][i, j] = float(net.zeta[nodes[0]])
            out["zeta_prior"][i, j] = float(net.zeta[nodes[1]])
            out["zeta_literal"][i, j] = float(net.zeta[nodes[2]])
            out["theta_L"][i, j] = net.theta_L
            out["upper_full"][i, j] = mass(net, r["full"], region)
            out["upper_literal"][i, j] = mass(net, r["literal"], region)
            out["leak_no"][i, j] = leak(net, "no")
            out["stiffness"][i, j] = net.stiffest_state_rate()
    out["alphas"] = np.array(alphas)
    out["lambdas"] = np.array(lambdas)
    out["Z"] = np.array(Z)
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
