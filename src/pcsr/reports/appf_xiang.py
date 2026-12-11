"""Code cell F: the scale classes against Xiang et al. (2022), Appendix F (docs/appf_xiang.md).

Run: python -m pcsr run appf
"""

# === Code Cell F: the scale classes against Xiang, Kennedy, Xu & Leffel (2022) ===
#
# Prints every number Appendix F and Sec. 4.2 quote about these data, and nothing else. The
# published statistics of that paper are printed by no cell (decision S-5): what is below is
# this model's own predictions, and our own statistics of them against the authors'
# measurements.
#
# SCOPE. The relative class is NOT modelled (decision O14). A relative adjective's cut is
# a context threshold that neither endpoint supplies, and this phase fixes both endpoints
# with the one theta_L; its items stay in the data file but take no model prediction here.
#
# n IS SWEPT, NOT SET (Appendix F Sec. 2). n is the predicate's atomicity, which the
# five-point measurement does not fix; the architecture clamps phi_L and cannot yet vary n
# within the model, so n and Lambda are swept together on powers of two. n stops at 2^7:
# theta_L = log(2n - 1) must stay below the grid half-width Z = 6 (Eq. A5).
#
# THE FIVE POSITIONS (Appendix F Sec. 2, partition R1). The degree-zero image takes the
# Voronoi cell of its endpoint count at the given n; the other four cells are of equal
# width over the rest of the scale. In the maximum class's orientation the endpoint is
# position 5, in the minimum class's position 1. The partition carries the elicited prior
# (constant in s within each cell) and the read-out's bins.
#
# THE PRIOR IS VARIED ONCE (Appendix F Sec. 10, block F.14). Every block but F.14 runs on
# Experiment 1's elicited prior. F.14 is a control: it gives every item the same base world prior,
# uniform over the five positions, and repeats the fits and the movement from the base world prior.
#
# INDIVIDUAL RESPONSES (Appendix F Sec. 11, block F.15). Every block but F.15 reads the item
# aggregate. F.15 reads Experiment 2 participant by participant, from the authors' own file
# (decision B17), and runs no model.
#
# Every helper is local to this cell, so `code cell 1` is untouched.

import csv
import math
import os
import numpy as np
from pcsr.core import nearest_unimodal
from pcsr.numbers import record
from pcsr.grid import UTTERANCES, exclusion_indicator, logistic
from pcsr.reports.tc4_evaluation import HALF_WIDTHS
from pcsr.reports.appa_threshold import NODE_SPACING

# The folder that holds data/xiang_2022/: the repository root, found from this file, unless
# PCSR_DATA_ROOT names another (figures/make_figures.py --data-root sets it).
DATA_ROOT = os.environ.get("PCSR_DATA_ROOT") or os.path.join(
    os.path.dirname(os.path.abspath(__file__)), os.pardir, os.pardir, os.pardir)
XIANG_CSV = os.path.join(DATA_ROOT, "data", "xiang_2022", "xiang_items.csv")
EXPT2_CSV = os.path.join(DATA_ROOT, "data", "xiang_2022", "Expt2.adjTVJ.csv")   # block F.15 only
# Block F.16 only: Degen, Tessler & Goodman (2015), the authors' repository at a pinned commit.
# The repository carries no licence, so the files are read when the cell runs and are not kept here.
DEGEN_PRIORS_URL = ("https://raw.githubusercontent.com/thegricean/wonky_worlds/"
                    "827ba46f58f18a62d67bbf8c05835bfe590a7b8c/data/")
DEGEN_PRIOR_FILES = (("give-a-number", "priors_gan_smoothed.csv"), ("four-step", "priors_fourstep_smoothed.csv"))

N_LADDER_F = tuple(2 ** k for k in range(2, 8))          # 4 ... 128
LAMBDA_LADDER_F = tuple(2.0 ** k for k in range(2, 11))  # 4 ... 1024
CLASSES_F = ("absolute_max", "absolute_min")
ENTRY_OF_CLASS = {"absolute_max": "all", "absolute_min": "some"}
LEVELS_F = ("q_lit", "model")          # reported side by side (Appendix F Sec. 3)
RESOLUTION_F = 0.005                   # R^2 differences below this are not read
PRIORS_F = ("elicited", "uniform")    # "uniform" is block F.14's control
UNIFORM_PRIOR_F = [0.2] * 5            # the same mass at each of the five positions

_networks_F = {}


def appendix_f_network(n):
    """The evaluation network at n atoms, so theta_L = log(2n - 1) (Eq. A5)."""
    if n not in _networks_F:
        _networks_F[n] = evaluation_network.respawn(num_atoms=n)
    return _networks_F[n]


def partition_edges(cls, n):
    """Partition R1 in s, in the class's own orientation: the endpoint image's cell is
    the Voronoi cell of its endpoint count at n, the other four are of equal width."""
    end = 1.0 / (2 * n)
    width = (1.0 - end) / 4.0
    if cls == "absolute_max":
        return [0.0, width, 2 * width, 3 * width, 1.0 - end, 1.0]
    return [0.0, end, end + width, end + 2 * width, end + 3 * width, 1.0]


def partition_masks(cls, n, zeta):
    """The five cells as node masks on a grid over zeta, with their widths in s."""
    s_edges = partition_edges(cls, n)
    z_edges = ([-math.inf] + [math.log(s / (1.0 - s)) for s in s_edges[1:-1]]
               + [math.inf])
    masks = [(zeta > z_edges[i]) & (zeta <= z_edges[i + 1]) for i in range(5)]
    widths = [s_edges[i + 1] - s_edges[i] for i in range(5)]
    return masks, widths


def elicited_prior(cells, masks, widths, description="elicited (Xiang et al. 2022, Experiment 1)"):
    """A five-cell probability vector as a log-density in zeta: constant in s on each
    cell, times the Jacobian ds/dzeta = s(1 - s) of Eq. (1)."""
    def log_density(zeta):
        s = logistic(zeta)
        density = np.zeros_like(zeta)
        for i, mask in enumerate(masks):
            density[mask] = cells[i] / widths[i]
        return np.log(density) + np.log(s) + np.log1p(-s)
    log_density.description = description
    return log_density


def field_fixed_point(net, phi_L, theta_u):
    """Eqs. (15)-(16) for an arbitrary clamped field, rather than for a named utterance.
    Checked against `closed_form_fixed_point` in block 1."""
    total_sigma = net.sigma_lexical + net.sigma_state
    gram = net.basis.T @ (net.weights[:, None] * net.basis)
    coupling = net.project(net.base_log_prior - phi_L)
    matrix = (np.eye(net.num_basis, dtype=net.dtype)
              + net.sigma_utility * theta_u ** 2 * gram / total_sigma)
    phi_u = np.linalg.solve(matrix, net.mu_u + net.sigma_utility * theta_u * coupling
                               / total_sigma)
    phi_S = (net.sigma_lexical * theta_u * (net.basis @ phi_u)
             + net.sigma_state * (net.base_log_prior - phi_L)) / total_sigma
    return phi_S


def field_stationary_maximizer(net, fields):
    """Eq. (B2)'s maximizing root for an arbitrary ensemble of clamped fields.
    Checked against `theta_u_stationary_points` in block 1."""
    couplings = [net.project(net.base_log_prior - f) for f in fields]
    total = np.stack(couplings).sum(axis=0)
    total_sigma = net.sigma_lexical + net.sigma_state
    a = net.sigma_utility * float(net.dot(net.mu_u, total))
    b = (len(fields) * total_sigma * float(net.dot(net.mu_u, net.mu_u))
         - net.sigma_utility * sum(float(net.dot(c, c)) for c in couplings))
    c0 = -total_sigma * float(net.dot(net.mu_u, total))
    if a == 0.0:
        raise ZeroDivisionError("<mu_u, sum c> = 0: Appendix B's degenerate ray")
    q = -0.5 * (b + math.copysign(math.sqrt(b * b - 4.0 * a * c0), b))
    roots = (q / a, c0 / q)
    return roots[0] if (roots[0] > 0) == (a > 0) else roots[1]


def r_squared(predicted, observed):
    """Squared Pearson correlation over item x position rows, which is how the authors
    compute theirs (`LG&QF.model.predictions.R`)."""
    n = len(predicted)
    mx = sum(predicted) / n
    my = sum(observed) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(predicted, observed))
    sxx = sum((a - mx) ** 2 for a in predicted)
    syy = sum((b - my) ** 2 for b in observed)
    return (sxy * sxy) / (sxx * syy) if sxx > 0.0 and syy > 0.0 else float("nan")


def mean_position(profile):
    return sum((i + 1) * x for i, x in enumerate(profile))


# ---------------------------------------------------------------- the items
xiang_items = {}
with open(XIANG_CSV, newline="") as handle:
    for row in csv.DictReader(handle):
        key = (row["adj"], row["img_set"], row["img_type"], row["cls"])
        item = xiang_items.setdefault(key, {"prior": [0.0] * 5, "data": [0.0] * 5,
                                            "observed": [True] * 5, "tvj": [None] * 5})
        i = int(row["pos"]) - 1
        item["prior"][i] = float(row["prior"])
        if row["tvj"]:
            item["tvj"][i] = float(row["tvj"])     # Experiment 2, read by blocks F.12, F.13 and F.15
        if row["posterior"]:
            item["data"][i] = float(row["posterior"])
        else:
            item["observed"][i] = False

MODELLED = {k: v for k, v in xiang_items.items() if k[3] in CLASSES_F}
SCORED = {k: v for k, v in MODELLED.items() if any(v["observed"])}


def by_class(cls, img_type=None):
    return [k for k in SCORED if k[3] == cls and (img_type is None or k[2] == img_type)]


# ---------------------------------------------------------------- one item at (n, Lambda)
_item_nets_F = {}


def item_prior(key, prior="elicited"):
    """The five-position base world prior an item is run on: Experiment 1's, or block F.14's control."""
    return xiang_items[key]["prior"] if prior == "elicited" else UNIFORM_PRIOR_F


def item_network(key, n, prior="elicited"):
    """The network for one item at n: its base world prior on partition R1, its entry's indicator,
    and the partition's node masks. Lambda enters only as a scale on chi."""
    if (key, n, prior) not in _item_nets_F:
        cls = key[3]
        base = appendix_f_network(n)
        masks, widths = partition_masks(cls, n, base.zeta)
        if prior == "elicited":
            log_prior = elicited_prior(item_prior(key), masks, widths)
        else:
            log_prior = elicited_prior(item_prior(key, prior), masks, widths,
                                       description="uniform over the five positions (control)")
        net = base.respawn(base_prior=log_prior)
        chi = exclusion_indicator(ENTRY_OF_CLASS[cls], net.zeta, net.theta_L)
        _item_nets_F[(key, n, prior)] = (net, chi, masks)
    return _item_nets_F[(key, n, prior)]


def settled(key, n, lam, level="model", prior="elicited"):
    """The settled phi_S of one item at (n, Lambda): "q_lit", the literal listener
    ell_0 - phi_L; "tempered", theta_u = 0 at the model's sigma, (1/2)(ell_0 - phi_L); or
    "model", this network at its own theta_u*, learned over the ensemble {chi, ker chi}."""
    net, chi, masks = item_network(key, n, prior)
    phi_L = lam * chi
    if level == "q_lit":
        return net, net.base_log_prior - phi_L, None, phi_L
    if level == "tempered":
        return net, field_fixed_point(net, phi_L, 0.0), 0.0, phi_L
    theta_u = field_stationary_maximizer(net, [phi_L, lam * (1.0 - chi)])
    return net, field_fixed_point(net, phi_L, theta_u), theta_u, phi_L


def profile_of(key, n, lam, level="model", prior="elicited"):
    net, phi_S, _, _ = settled(key, n, lam, level, prior)
    _, _, masks = item_network(key, n, prior)
    q = net.read_out(phi_S) * net.weights
    return [float(q[m].sum()) for m in masks]


# ---------------------------------------------------------------- one class at (n, Lambda)
_class_batches_F = {}


def class_batch(cls, n, img_type=None, prior="elicited"):
    """What `class_profiles` needs for the items `by_class(cls, img_type)` at n: their
    networks, which differ only in ell_0, so one network stands for the rest; ell_0 stacked,
    one row per item; the class's indicator and masks; and G = B^T W B."""
    if (cls, n, img_type, prior) not in _class_batches_F:
        keys = by_class(cls, img_type)
        nets = [item_network(k, n, prior) for k in keys]
        net, chi, masks = nets[0]
        for other, other_chi, other_masks in nets[1:]:
            if not (np.array_equal(other.basis, net.basis)
                    and np.array_equal(other.weights, net.weights)
                    and np.array_equal(other.mu_u, net.mu_u)
                    and np.array_equal(other_chi, chi)
                    and all(np.array_equal(a, b) for a, b in zip(other_masks, masks))
                    and (other.sigma_lexical, other.sigma_state, other.sigma_utility)
                    == (net.sigma_lexical, net.sigma_state, net.sigma_utility)):
                raise AssertionError(f"{cls}: the items' networks differ beyond ell_0")
        base_log_prior = np.stack([item_net.base_log_prior for item_net, _, _ in nets])
        gram = net.basis.T @ (net.weights[:, None] * net.basis)
        _class_batches_F[(cls, n, img_type, prior)] = (keys, net, chi, masks, base_log_prior,
                                                       gram)
    return _class_batches_F[(cls, n, img_type, prior)]


def class_profiles(cls, n, lam, level="model", img_type=None, prior="elicited"):
    """`profile_of` for every item of `by_class(cls, img_type)` at once, as {key: profile}.

    Bit for bit the same as calling `profile_of` item by item (tests/test_appf_fits.py): each
    array operation is `settled`'s, `field_stationary_maximizer`'s, `field_fixed_point`'s and
    `read_out`'s on a stack of rows, and each scalar of Eq. (B2) is computed per item in
    Python floats, as those functions compute it. Phase 4 added it for speed only: the
    per-item path spends its time on NumPy's overhead for arrays of 101 nodes."""
    keys, net, chi, masks, base_log_prior, gram = class_batch(cls, n, img_type, prior)
    phi_L = lam * chi
    if level == "q_lit":
        phi_S = base_log_prior - phi_L
    else:
        total_sigma = net.sigma_lexical + net.sigma_state
        coupling = (net.weights * (base_log_prior - phi_L)) @ net.basis      # c, per row
        if level == "tempered":
            thetas = [0.0] * len(keys)
        else:
            # field_stationary_maximizer over the ensemble {phi_L, Lambda (1 - chi)}
            coupling_ker = (net.weights * (base_log_prior - lam * (1.0 - chi))) @ net.basis
            total = np.ascontiguousarray(np.stack([coupling, coupling_ker]).sum(axis=0))
            mu_total = np.sum(net.mu_u * total, axis=1).tolist()
            cc = np.sum(coupling * coupling, axis=1).tolist()
            cc_ker = np.sum(coupling_ker * coupling_ker, axis=1).tolist()
            mu_mu = float(net.dot(net.mu_u, net.mu_u))
            thetas = []
            for t_mu, t_cc, t_cc_ker in zip(mu_total, cc, cc_ker):
                a = net.sigma_utility * t_mu
                b = 2 * total_sigma * mu_mu - net.sigma_utility * sum((t_cc, t_cc_ker))
                c0 = -total_sigma * t_mu
                if a == 0.0:
                    raise ZeroDivisionError("<mu_u, sum c> = 0: Appendix B's degenerate ray")
                q = -0.5 * (b + math.copysign(math.sqrt(b * b - 4.0 * a * c0), b))
                roots = (q / a, c0 / q)
                thetas.append(roots[0] if (roots[0] > 0) == (a > 0) else roots[1])
        # field_fixed_point at each row's theta_u
        scale = np.array([net.sigma_utility * t ** 2 for t in thetas])
        matrix = np.eye(net.num_basis) + scale[:, None, None] * gram / total_sigma
        rhs = net.mu_u + np.array([net.sigma_utility * t for t in thetas])[:, None] \
            * coupling / total_sigma
        phi_u = np.linalg.solve(matrix, rhs[:, :, None])[:, :, 0]
        # B phi_u row by row, summed over the m directions left to right and unfused: the
        # order `basis @ phi_u` takes on one vector (refactoring.md, P3 process step 1), which
        # `phi_u @ basis.T` on the stack does not
        b_phi_u = phi_u[:, 0:1] * net.basis[:, 0]
        for j in range(1, net.num_basis):
            b_phi_u = b_phi_u + phi_u[:, j:j + 1] * net.basis[:, j]
        phi_S = (np.array([net.sigma_lexical * t for t in thetas])[:, None] * b_phi_u
                 + net.sigma_state * (base_log_prior - phi_L)) / total_sigma
    # read_out, then each cell's mass
    shifted = phi_S - phi_S.max(axis=1, keepdims=True)
    unnormalized = np.exp(shifted)
    q = unnormalized / np.sum(net.weights * unnormalized, axis=1, keepdims=True) * net.weights
    cells = np.stack([np.ascontiguousarray(q[:, m]).sum(axis=1) for m in masks], axis=1)
    return dict(zip(keys, cells.tolist()))


def class_r_squared(cls, n, lam, level="model", img_type=None, prior="elicited"):
    predicted, observed = [], []
    profiles = class_profiles(cls, n, lam, level, img_type, prior)
    for k in by_class(cls, img_type):
        item = xiang_items[k]
        p = profiles[k]
        for i in range(5):
            if item["observed"][i]:
                predicted.append(p[i])
                observed.append(item["data"][i])
    return r_squared(predicted, observed), (predicted, observed)


def locate_fit(cls, level, n_best, lam_best, prior="elicited"):
    """Search between the plane's neighbouring points of its best cell (Appendix F Sec. 3):
    every integer n from half to twice n_best, within the ladder, and for each a golden-
    section search in log Lambda over half to twice lam_best, within the ladder."""
    n_lo, n_hi = max(N_LADDER_F[0], n_best // 2), min(N_LADDER_F[-1], 2 * n_best)
    l_lo = math.log(max(LAMBDA_LADDER_F[0], lam_best / 2.0))
    l_hi = math.log(min(LAMBDA_LADDER_F[-1], lam_best * 2.0))
    seen = {}

    def value(n, loglam):
        key = (n, round(loglam, 12))
        if key not in seen:
            seen[key] = class_r_squared(cls, n, math.exp(loglam), level, prior=prior)[0]
        return seen[key]

    best = (-1.0, None, None)
    for n in range(n_lo, n_hi + 1):
        grid = [l_lo + (l_hi - l_lo) * j / 8 for j in range(9)]
        vals = [value(n, x) for x in grid]
        j = max(range(9), key=lambda i: vals[i])
        a, b = grid[max(0, j - 1)], grid[min(8, j + 1)]
        g = (math.sqrt(5.0) - 1.0) / 2.0
        c, d = b - g * (b - a), a + g * (b - a)
        for _ in range(24):
            if value(n, c) >= value(n, d):
                b, d = d, c
                c = b - g * (b - a)
            else:
                a, c = c, d
                d = a + g * (b - a)
        for x in (a, b, c, d, grid[j]):
            if value(n, x) > best[0]:
                best = (value(n, x), n, math.exp(x))
    near = [(n, math.exp(x)) for (n, x), v in seen.items() if best[0] - v <= RESOLUTION_F]
    n_band = (min(p[0] for p in near), max(p[0] for p in near))
    lam_band = (min(p[1] for p in near), max(p[1] for p in near))

    def reading(band, bracket, ladder_ends, located):
        if band[0] <= bracket[0] * (1 + 1e-9) and band[1] >= bracket[1] * (1 - 1e-9):
            return "flat over the searched range"
        if located in ladder_ends:
            return "at the ladder's end"
        if band[0] <= bracket[0] * (1 + 1e-9) or band[1] >= bracket[1] * (1 - 1e-9):
            return "band reaches the searched range's edge"
        return "interior"

    n_reading = reading(n_band, (n_lo, n_hi), (N_LADDER_F[0], N_LADDER_F[-1]), best[1])
    lam_ends = (LAMBDA_LADDER_F[0], LAMBDA_LADDER_F[-1])
    lam_reading = reading(lam_band, (math.exp(l_lo), math.exp(l_hi)), lam_ends,
                          min(lam_ends, key=lambda e: abs(e - best[2]))
                          if min(abs(e - best[2]) for e in lam_ends) < 1e-6 else None)
    return {"r2": best[0], "n": best[1], "lam": best[2],
            "n_reading": n_reading, "lam_reading": lam_reading,
            "n_band": n_band, "lam_band": lam_band,
            "n_bracket": (n_lo, n_hi), "lam_bracket": (math.exp(l_lo), math.exp(l_hi)),
            "evaluations": len(seen)}


def amplification_limit(net, phi_L):
    """Eq. (24): phi_S* -> (1/2)(I + B B^T W)(ell_0 - phi_L) as |theta_u| -> infinity.

    The limit is the SAME from either sign of theta_u (Appendix B), so where the settled field
    has reached it, theta_u*'s sign cannot reach the read-out."""
    f = net.base_log_prior - phi_L
    return 0.5 * (f + (net.basis @ net.project(f)))


def kept_share(cls, n, masks):
    """The share of each of the five cells that the class's entry keeps (1 - chi), by
    quadrature: the entry's truth value at each position, read off the architecture."""
    net = appendix_f_network(n)
    chi = exclusion_indicator(ENTRY_OF_CLASS[cls], net.zeta, net.theta_L)
    return [float(((1.0 - chi) * net.weights)[m].sum() / net.weights[m].sum()) for m in masks]


def antonym_report():
    """F.12: the relation the architecture's entries predict between the two adjectives of
    one image set, and Experiment 2's truth-value judgements of it."""
    print()
    print("=" * 100)
    print("F.12 THE ANTONYM RELATION: what the entries predict for the two adjectives of one image")
    print("     set, and Experiment 2's truth-value judgements. Positions are put in one physical")
    print("     orientation, the first adjective's: position k of the first is 6 - k of the second.")
    print("=" * 100)
    worst = 0.0
    for n in N_LADDER_F:
        net = appendix_f_network(n)
        chi_all = exclusion_indicator("all", net.zeta, net.theta_L)
        chi_some = exclusion_indicator("some", net.zeta, net.theta_L)
        worst = max(worst, float(np.abs(chi_some - (1.0 - np.flip(chi_all, 0))).max()))
    print("  (a) The architecture. chi_some is the reflection s -> 1 - s of ker chi_all, node for")
    print(f"      node, at every n of the ladder: largest difference {worst:.1e}. In one physical")
    print("      orientation the minimum entry's truth region is the maximum entry's excluded region:")
    print("      the two regions are complementary, and every degree falls in exactly one.")
    print()
    print("  (b) What that predicts at the five positions: each entry's truth value per cell of R1")
    print("      (the share of the cell the entry keeps), summed across the pair.")
    print(f"      {'n':>5}  {'maximum + minimum':<32}{'full + empty (both maximum)'}")
    for n in N_LADDER_F:
        zeta = appendix_f_network(n).zeta
        k_max = kept_share("absolute_max", n, partition_masks("absolute_max", n, zeta)[0])
        k_min = kept_share("absolute_min", n, partition_masks("absolute_min", n, zeta)[0])
        mm = [k_max[k] + k_min[4 - k] for k in range(5)]
        xx = [k_max[k] + k_max[4 - k] for k in range(5)]
        print(f"      {n:>5}  " + " ".join(f"{v:.3f}" for v in mm) + "   "
              + " ".join(f"{v:.3f}" for v in xx))
    print()
    print("  (c) Experiment 2: the mean over image sets with both adjectives' judgements.")
    sets = {}
    for key in MODELLED:
        sets.setdefault((key[1], key[2]), []).append(key)
    groups = {}
    for (img_set, img), keys in sets.items():
        if any(None in xiang_items[k]["tvj"] for k in keys) or len(keys) != 2:
            continue
        classes = sorted(k[3] for k in keys)
        if classes == ["absolute_max", "absolute_min"]:
            a = next(k for k in keys if k[3] == "absolute_max")
            b = next(k for k in keys if k[3] == "absolute_min")
            groups.setdefault(("maximum + minimum", img), []).append((a, b))
        elif classes == ["absolute_max", "absolute_max"]:
            a, b = sorted(keys, key=lambda k: k[0], reverse=True)
            groups.setdefault(("full + empty", img), []).append((a, b))
    print(f"      {'pair':<19}{'image':<10}{'sets':>5}  {'row':<18}"
          + "".join(f"{k:>7}" for k in range(1, 6)))
    for (label, img), pairs in sorted(groups.items(), key=lambda g: (g[0][0] != "maximum + minimum",
                                                                    g[0][1] != "shape")):
        first = [sum(xiang_items[a]["tvj"][k] for a, _ in pairs) / len(pairs) for k in range(5)]
        second = [sum(xiang_items[b]["tvj"][4 - k] for _, b in pairs) / len(pairs)
                  for k in range(5)]
        rows = (("TVJ first (k)", first), ("TVJ second (6-k)", second),
                ("sum", [x + y for x, y in zip(first, second)]))
        for j, (name, vals) in enumerate(rows):
            head = f"{label:<19}{img:<10}{len(pairs):>5}" if j == 0 else " " * 34
            print(f"      {head}  {name:<18}" + "".join(f"{v:>7.2f}" for v in vals))
    print("      first adjective: the maximum one of each pair; full, of full + empty.")


def empirical_literal_listener(prior, truth):
    """Experiment 1's elicited prior times Experiment 2's mean judgements, normalized over the five
    positions: a literal listener built from the data alone, no model."""
    w = [p * t for p, t in zip(prior, truth)]
    total = sum(w)
    return [x / total for x in w]


def flip_report():
    """F.13: each absolute class's Experiment 3 posterior against the literal listener built
    from its own Experiment 2 judgements, and against the one built from its antonym's
    judgements through the flip. Data against data; no model enters this block."""
    print()
    print("=" * 100)
    print("F.13 THE ANTONYM FLIP: each class's posterior against a literal listener built from the")
    print("     data alone, the elicited prior times the mean truth judgements, normalized (L0_emp).")
    print("     Positions are in each adjective's own orientation.")
    print("=" * 100)
    sets = {}
    for key in MODELLED:
        sets.setdefault((key[1], key[2]), []).append(key)
    pairs = []
    for keys in sets.values():
        maxi = [k for k in keys if k[3] == "absolute_max"]
        mini = [k for k in keys if k[3] == "absolute_min"]
        if len(maxi) == 1 and len(mini) == 1:
            pairs.append((maxi[0], mini[0]))
    mirror = max(abs(xiang_items[a]["prior"][k] - xiang_items[b]["prior"][4 - k])
                 for a, b in pairs for k in range(5))
    print(f"  (a) The flip. {len(pairs)} image sets carry a maximum adjective and its minimum antonym;")
    print(f"      the minimum item's elicited prior is the maximum item's reversed: largest difference"
          f" {mirror:.3f}.")
    print()
    print("  (b) L0_emp against Experiment 3, over item x position rows; mean scale positions.")
    print(f"      {'':<13}{'image':<10}{'items':>6}{'R2':>8}{'L0_emp':>9}{'data':>8}"
          f"{'data - L0_emp':>16}")

    def row(label, img, keys):
        own = [empirical_literal_listener(xiang_items[k]["prior"], xiang_items[k]["tvj"])
               for k in keys]
        r2 = r_squared([x for q in own for x in q],
                       [x for k in keys for x in xiang_items[k]["data"]])
        l0 = sum(mean_position(q) for q in own) / len(keys)
        data = sum(mean_position(xiang_items[k]["data"]) for k in keys) / len(keys)
        print(f"      {label:<13}{img:<10}{len(keys):>6}{r2:>8.3f}{l0:>9.2f}{data:>8.2f}"
              f"{data - l0:>+16.2f}")

    for cls in CLASSES_F:
        for img in ("shape", "artifact"):
            row(cls, img, by_class(cls, img))
    print("      by adjective, both image types:")
    for cls in CLASSES_F:
        for adj in sorted({k[0] for k in by_class(cls)}):
            row(adj, "", [k for k in by_class(cls) if k[0] == adj])
    print()
    print("  (c) Through the flip: L0_emp built from the antonym's judgements, 1 - TVJ(6 - k), beside")
    print("      the one built from the item's own; R2 against the item's Experiment 3 posterior,")
    print("      over the antonym pairs with both items scored (full and empty are not among them).")
    print(f"      {'image':<10}{'pairs':>6}{'minimum: own':>15}{'flipped':>9}"
          f"{'maximum: own':>15}{'flipped':>9}")
    for img in ("shape", "artifact"):
        sel = [(a, b) for a, b in pairs if a[2] == img and a in SCORED and b in SCORED]
        cells = []
        for item, antonym in ((1, 0), (0, 1)):
            own, flipped, observed = [], [], []
            for pair in sel:
                k, j = pair[item], pair[antonym]
                prior = xiang_items[k]["prior"]
                through = [1.0 - xiang_items[j]["tvj"][4 - i] for i in range(5)]
                own += empirical_literal_listener(prior, xiang_items[k]["tvj"])
                flipped += empirical_literal_listener(prior, through)
                observed += xiang_items[k]["data"]
            cells += [r_squared(own, observed), r_squared(flipped, observed)]
        print(f"      {img:<10}{len(sel):>6}{cells[0]:>15.3f}{cells[1]:>9.3f}"
              f"{cells[2]:>15.3f}{cells[3]:>9.3f}")


def prior_variation_report(fit):
    """F.14: the comparison repeated with every item on one base world prior, uniform over the five
    positions, in place of Experiment 1's. A control on the base world prior, which no other block
    varies. `fit` is each class's located (n, Lambda) under the elicited prior (F.3)."""
    print()
    print("=" * 100)
    print("F.14 THE PRIOR VARIED (a control): every item given the same base world prior, uniform over the five")
    print("     positions, in place of Experiment 1's elicited prior. Entries, partition, ladders and")
    print("     read-outs as above. Under this base world prior a class's items differ only in their data.")
    print("=" * 100)
    print("  (a) R^2 against Experiment 3 at the located fit of F.3 (n and Lambda as fitted on the")
    print("      elicited prior), under each base world prior, over item x position rows.")
    print(f"      {'class':<14}{'image':<10}{'rows':>6}   {'elicited:':<10}{'q_lit':>7}{'tempered':>10}{'model':>8}"
          f"   {'uniform:':<9}{'q_lit':>7}{'tempered':>10}{'model':>8}")
    for cls in CLASSES_F:
        n, lam = fit[cls]
        for img in ("shape", "artifact", None):
            rows = sum(sum(xiang_items[k]["observed"]) for k in by_class(cls, img))
            line = f"      {cls:<14}{img or 'both':<10}{rows:>6}"
            for prior in PRIORS_F:
                line += f"   {'':<10}" if prior == "elicited" else f"   {'':<9}"
                for level in ("q_lit", "tempered", "model"):
                    width = 10 if level == "tempered" else (7 if level == "q_lit" else 8)
                    value = class_r_squared(cls, n, lam, level, img, prior)[0]
                    record("F.14", "a", cls, img or "both", prior, level, value=value)
                    line += f"{value:>{width}.3f}"
            print(line)
    print()
    print("  (b) The fit located again under the uniform base world prior, by F.2's plane and F.3's search.")
    print(f"      {'class':<14}{'read-out':<9}{'n':>5}{'Lambda':>10}{'R^2':>8}   {'n band':>12}"
          f"{'Lambda band':>20}   n: reading;  Lambda: reading")
    for cls in CLASSES_F:
        for level in LEVELS_F:
            best = (-1.0, None, None)
            for n in N_LADDER_F:
                for lam in LAMBDA_LADDER_F:
                    v = class_r_squared(cls, n, lam, level, prior="uniform")[0]
                    if v > best[0]:
                        best = (v, n, lam)
            f = locate_fit(cls, level, best[1], best[2], prior="uniform")
            record("F.14", "b", cls, level, value={k: f[k] for k in (
                "r2", "n", "lam", "n_band", "lam_band", "n_reading", "lam_reading")})
            print(f"      {cls:<14}{level:<9}{f['n']:>5}{f['lam']:>10.2f}{f['r2']:>8.3f}   "
                  f"{f['n_band'][0]:>5} to {f['n_band'][1]:<4}{f['lam_band'][0]:>9.2f} to "
                  f"{f['lam_band'][1]:<8.2f}   {f['n_reading']};  {f['lam_reading']}")
    print()
    print("  (c) Movement from the uniform base world prior, whose mean scale position is "
          f"{mean_position(UNIFORM_PRIOR_F):.2f}, at the located fit of F.3.")
    print(f"      {'class':<14}{'condition':<10}{'q_lit':>8}{'model':>8}{'data':>8}"
          f"{'q_lit-p_0':>13}{'model-p_0':>13}{'data-p_0':>12}")
    p = mean_position(UNIFORM_PRIOR_F)
    for cls in CLASSES_F:
        n, lam = fit[cls]
        for img in ("shape", "artifact"):
            keys = by_class(cls, img)
            d = sum(mean_position(xiang_items[k]["data"]) for k in keys) / len(keys)
            ql = sum(mean_position(profile_of(k, n, lam, "q_lit", "uniform")) for k in keys) / len(keys)
            m = sum(mean_position(profile_of(k, n, lam, "model", "uniform")) for k in keys) / len(keys)
            record("F.14", "c", cls, img, value={"q_lit": ql, "model": m, "data": d,
                                                 "q_lit - p_0": ql - p, "model - p_0": m - p,
                                                 "data - p_0": d - p})
            print(f"      {cls:<14}{img:<10}{ql:>8.2f}{m:>8.2f}{d:>8.2f}"
                  f"{ql - p:>+13.2f}{m - p:>+13.2f}{d - p:>+12.2f}")
    print("      the same, for the literal listener at every n of the ladder, each class at its located Lambda:")
    print(f"      {'class':<14}" + "".join(f"{'n=' + str(n):>9}" for n in N_LADDER_F))
    for cls in CLASSES_F:
        lam = fit[cls][1]
        key = by_class(cls)[0]
        print(f"      {cls:<14}" + "".join(
            f"{mean_position(profile_of(key, n, lam, 'q_lit', 'uniform')) - p:>+9.2f}"
            for n in N_LADDER_F))


# ---------------------------------------------------------------- F.15: individual responses
CLASS_OF_ADJ_TYPE = {"Maximum": "absolute_max", "Minimum": "absolute_min", "Relative": "relative"}


def read_individual_responses():
    """Experiment 2, one row per participant and image, keyed as `xiang_items` is. Returns
    {(subj, key): {position: [responses]}}; a cell with more than one response at a position
    comes from a participant id that recurs (data README)."""
    cells = {}
    with open(EXPT2_CSV, newline="") as handle:
        for row in csv.DictReader(handle):
            key = (row["adj"], row["img_set"].replace("-", "_"), row["img_type"],
                   CLASS_OF_ADJ_TYPE[row["adj_type"]])
            cells.setdefault((row["subj"], key), {}).setdefault(
                int(row["scale_updated"]), []).append(int(row["response2"]))
    return cells


def cut_of(responses):
    """A participant's five responses to an item, in the adjective's own orientation: the
    cut k if the sentence is judged true from position k up to 5 (6 if of no image), and
    None if the judgements are not of that form."""
    y = [responses[k][0] for k in range(1, 6)]
    if not any(y):
        return 6
    k = y.index(1) + 1
    return k if all(y[k - 1:]) else None


def unimodality_test(counts, rng, draws=2000):
    """The distance of `nearest_unimodal` and its p: the share of `draws` samples of the same
    size from the nearest unimodal distribution that lie at least as far from unimodal."""
    n = sum(counts)
    d, q = nearest_unimodal([c / n for c in counts])
    at_least = 0
    for _ in range(draws):
        sample = rng.choices(range(6), weights=q, k=n)
        if nearest_unimodal([sample.count(k) / n for k in range(6)])[0] >= d - 1e-12:
            at_least += 1
    return d, (at_least + 1) / (draws + 1)


def individual_responses_report():
    """F.15: Experiment 2 read response by response. Data alone; no model enters the block."""
    import random
    print()
    print("=" * 100)
    print("F.15 INDIVIDUAL RESPONSES: Experiment 2 read participant by participant. Each participant")
    print("     judged all five images of an item; in the adjective's own orientation a response is an")
    print("     INTERVAL if it is true from a cut k up to position 5 (k = 6: true of no image).")
    print("=" * 100)
    cells = read_individual_responses()
    complete = {c: r for c, r in cells.items()
                if sorted(r) == [1, 2, 3, 4, 5] and all(len(v) == 1 for v in r.values())}
    print(f"  {len({s for s, _ in cells})} participant ids, {len(cells)} participant x item cells;"
          f" {len(cells) - len(complete)} cells with a recurring id are set aside below,")
    print("  and kept in the mean judgements.")

    def mean_tvj(exclude):
        sums = {}
        for (subj, key), r in cells.items():
            if subj in exclude:
                continue
            for k, v in r.items():
                acc = sums.setdefault((key, k), [0, 0])
                acc[0] += sum(v)
                acc[1] += len(v)
        return {kk: v[0] / v[1] for kk, v in sums.items()}

    every = mean_tvj(set())
    gap = max(abs(every[(key, k + 1)] - xiang_items[key]["tvj"][k])
              for key in xiang_items for k in range(5) if xiang_items[key]["tvj"][k] is not None)
    print(f"  check: these responses' means against the aggregate's tvj column, largest difference {gap:.1e}")

    cuts = {}
    for (subj, key), r in complete.items():
        cuts.setdefault(key, []).append((subj, cut_of(r)))
    groups = [(cls, img) for cls in ("absolute_max", "absolute_min", "relative")
              for img in ("shape", "artifact")]
    print()
    print("  (a) Responses that are intervals, by class and image type.")
    for cls, img in groups:
        got = [c for key, v in cuts.items() if key[3] == cls and key[2] == img for _, c in v]
        inside = sum(c is not None for c in got)
        print(f"      {cls:<14}{img:<10}{inside:>5} / {len(got):<5}= {inside / len(got):.3f}")

    def one_place(exclude, label):
        rng = random.Random(500)
        tested = {}
        for key in sorted(cuts):
            got = [c for subj, c in cuts[key] if c is not None and subj not in exclude]
            if not got:
                continue
            counts = [got.count(k) for k in range(1, 7)]
            tested[key] = (counts,) + unimodality_test(counts, rng)
        print(f"      {label}: items whose cuts are not unimodal at p < 0.05, and the pooled cuts")
        print(f"      {'':<24}{'items':>9}   " + "".join(f"{'k=' + str(k):>7}" for k in range(1, 7))
              + "   responses")
        for cls, img in groups:
            keys = [k for k in tested if k[3] == cls and k[2] == img]
            below = sum(tested[k][2] < 0.05 for k in keys)
            pooled = [sum(tested[k][0][j] for k in keys) for j in range(6)]
            total = sum(pooled)
            print(f"      {cls:<14}{img:<10}{below:>4} / {len(keys):<3}  "
                  + "".join(f"{x / total:>7.2f}" for x in pooled) + f"   {total:>6}")
        return tested

    print()
    print("  (b) One place or several. Per item, the total-variation distance from the distribution of")
    print("      its cuts (interval responses only) to the nearest unimodal one on k = 1..6, and its p by")
    print("      2,000 draws of the item's size from that unimodal distribution (seed 500).")
    tested = one_place(set(), "all participants")
    print("      minimum items with p < 0.05 (counts at k = 1..6, distance, p):")
    for key, (counts, d, pv) in tested.items():
        if key[3] == "absolute_min" and pv < 0.05:
            print(f"        {key[0]:<9}{key[1]:<24}{key[2]:<10}{counts}  {d:.3f}  {pv:.3f}")

    print()
    print("  (c) The participants who cut at k = 5 on at least half the minimum items they answered with")
    print("      an interval: only the top image marked.")
    share = {}
    for key, v in cuts.items():
        if key[3] != "absolute_min":
            continue
        for subj, c in v:
            if c is not None:
                share.setdefault(subj, []).append(c == 5)
    top = {s for s, v in share.items() if sum(v) / len(v) >= 0.5}
    image_of = {subj: key[2] for subj, key in complete}
    for img in ("shape", "artifact"):
        everyone = {s for s in share if image_of[s] == img}
        mine = top & everyone
        always = sum(all(share[s]) for s in mine)
        min5 = [(s, c) for key, v in cuts.items() if key[3] == "absolute_min" and key[2] == img
                for s, c in v if c == 5]
        theirs = sum(s in top for s, _ in min5)
        rel = {flag: [c == 5 for key, v in cuts.items() if key[3] == "relative" and key[2] == img
                      for s, c in v if c is not None and (s in top) == flag] for flag in (True, False)}
        record("F.15", "c", img, value={"participants": len(mine), "of": len(everyone),
                                        "always": always, "their cuts at 5": theirs,
                                        "cuts at 5": len(min5)})
        print(f"      {img:<9}{len(mine):>3} of {len(everyone)} participants ({always} at k = 5 on every"
              f" minimum item); their share of the minimum class's cuts at 5: {theirs} / {len(min5)}"
              f" = {theirs / len(min5):.2f}")
        print(f"      {'':<9}relative items cut at 5: theirs {sum(rel[True])} / {len(rel[True])}"
              f" = {sum(rel[True]) / len(rel[True]):.2f}; the others' {sum(rel[False])} / {len(rel[False])}"
              f" = {sum(rel[False]) / len(rel[False]):.2f}")

    print()
    print("  (d) (b) without the participants of (c).")
    without = one_place(top, "without them")
    print("      minimum items, counts at k = 1..6 without them, and the item's elicited prior's mean position:")
    for key, (counts, d, pv) in without.items():
        if key[3] == "absolute_min":
            print(f"        {key[0]:<9}{key[1]:<24}{key[2]:<10}{counts}  p {pv:.3f}"
                  f"   elicited prior mean {mean_position(xiang_items[key]['prior']):.2f}")

    print()
    print("  (e) F.12 (c)'s sums, maximum adjective + minimum antonym, in the maximum adjective's")
    print("      orientation, with and without the participants of (c).")
    pairs = {}
    for key in xiang_items:
        if key[3] in CLASSES_F:
            pairs.setdefault((key[1], key[2]), []).append(key)
    print(f"      {'':<18}{'image':<10}{'sets':>5}  " + "".join(f"{k:>7}" for k in range(1, 6)))
    for label, exclude in (("all participants", set()), ("without them", top)):
        tvj = mean_tvj(exclude)
        for img in ("shape", "artifact"):
            sel = [(next(k for k in v if k[3] == "absolute_max"), next(k for k in v if k[3] == "absolute_min"))
                   for (s, i), v in pairs.items() if i == img and sorted(k[3] for k in v) == list(CLASSES_F)
                   and all(None not in xiang_items[k]["tvj"] for k in v)]
            sums = [sum(tvj[(a, k)] + tvj[(b, 6 - k)] for a, b in sel) / len(sel) for k in range(1, 6)]
            print(f"      {label:<18}{img:<10}{len(sel):>5}  " + "".join(f"{x:>7.2f}" for x in sums))
    print("      The image sets are F.12 (c)'s, and the rows for all participants are its sums, recomputed")
    print("      here as this block's check.")

    print()
    print("  (f) F.13 (b)'s L0_emp against Experiment 3, with and without the participants of (c).")
    print(f"      {'':<18}{'class':<14}{'image':<10}{'R2':>8}{'L0_emp':>9}{'data':>8}{'data - L0_emp':>16}")
    for label, exclude in (("all participants", set()), ("without them", top)):
        tvj = mean_tvj(exclude)
        for cls in CLASSES_F:
            for img in ("shape", "artifact"):
                keys = by_class(cls, img)
                own = [empirical_literal_listener(xiang_items[k]["prior"],
                                                  [tvj[(k, i)] for i in range(1, 6)]) for k in keys]
                r2 = r_squared([x for q in own for x in q],
                               [x for k in keys for x in xiang_items[k]["data"]])
                l0 = sum(mean_position(q) for q in own) / len(keys)
                data = sum(mean_position(xiang_items[k]["data"]) for k in keys) / len(keys)
                print(f"      {label:<18}{cls:<14}{img:<10}{r2:>8.3f}{l0:>9.2f}{data:>8.2f}{data - l0:>+16.2f}")
    print("      The rows for all participants are F.13 (b)'s, recomputed here as this block's check.")

    print()
    print("  (g) (e)'s pairs cut by cut, with and without the participants of (c). If a minimum adjective's")
    print("      truth region were the complement of its maximum antonym's on the same images, a maximum")
    print("      cut at k would be a minimum cut at 7 - k. Per image set: the total-variation distance")
    print("      between the minimum adjective's cuts and the maximum adjective's cuts so mapped; the share")
    print("      of each adjective's cuts at its modal cut (the smallest k, if several); and whether the")
    print("      two modal cuts differ ('displaced'). Means over the sets of (e).")
    print(f"      {'':<18}{'image':<10}{'sets':>5}{'distance':>10}{'modal share: min':>18}{'max':>6}"
          f"{'displaced':>12}")
    listed = []
    for label, exclude in (("all participants", set()), ("without them", top)):
        for img in ("shape", "artifact"):
            sel = [(next(k for k in v if k[3] == "absolute_max"), next(k for k in v if k[3] == "absolute_min"))
                   for (s, i), v in pairs.items() if i == img and sorted(k[3] for k in v) == list(CLASSES_F)
                   and all(None not in xiang_items[k]["tvj"] for k in v)]
            rows = []
            for a, b in sel:
                got = {key: [c for subj, c in cuts[key] if c is not None and subj not in exclude]
                       for key in (a, b)}
                low = [got[b].count(k) for k in range(1, 7)]
                high = [got[a].count(k) for k in range(1, 7)][::-1]          # k -> 7 - k
                p, q = [x / sum(low) for x in low], [x / sum(high) for x in high]
                distance = 0.5 * sum(abs(x - y) for x, y in zip(p, q))
                rows.append((b, low, high, distance, max(p), max(q), p.index(max(p)) != q.index(max(q))))
            n = len(rows)
            print(f"      {label:<18}{img:<10}{n:>5}{sum(r[3] for r in rows) / n:>10.2f}"
                  f"{sum(r[4] for r in rows) / n:>18.2f}{sum(r[5] for r in rows) / n:>6.2f}"
                  f"{sum(r[6] for r in rows):>8} / {n}")
            if exclude:
                listed += [r for r in rows if r[3] >= 0.40]
    print("      sets at a distance of at least 0.40 without them (minimum adjective, image set, its cuts")
    print("      at k = 1..6; the maximum adjective's cuts so mapped; distance):")
    for key, low, high, distance, *_ in listed:
        print(f"        {key[0]:<9}{key[1]:<24}{key[2]:<10}{low}  {high}  {distance:.2f}")


def degen_priors_report():
    """F.16: the two elicited priors of Degen, Tessler & Goodman (2015), item by item. Data alone; no
    model enters the block. Without a connection the block prints a notice and returns."""
    import io
    import statistics
    import urllib.request
    print()
    print("=" * 100)
    print("F.16 TWO ELICITATIONS OF ONE PRIOR: Degen, Tessler & Goodman (2015). The smoothed elicited priors of the")
    print("     give-a-number task (the elicited prior their paper reports) and of the four-step task (in their")
    print("     repository only), over the counts 0..15, read from the repository at a pinned commit.")
    print("=" * 100)
    priors = {}
    try:
        for task, name in DEGEN_PRIOR_FILES:
            with urllib.request.urlopen(DEGEN_PRIORS_URL + name, timeout=30) as handle:
                rows = csv.DictReader(io.StringIO(handle.read().decode()))
                priors[task] = {row["Item"]: [float(row[str(k)]) for k in range(16)] for row in rows}
    except Exception as error:
        print(f"  NOT RUN: the files could not be read ({type(error).__name__}). The block needs a connection;")
        print("  the files are not kept here because the repository carries no licence.")
        return
    first, second = (priors[task] for task, _ in DEGEN_PRIOR_FILES)
    items = sorted(set(first) & set(second))
    print(f"  items: {len(first)} and {len(second)}, {len(items)} in common")

    def expected_count(p):
        return sum(k * x for k, x in enumerate(p)) / sum(p)

    gaps = [abs(expected_count(first[i]) - expected_count(second[i])) for i in items]
    print(f"  {'':<16}{'mean expected count':>21}{'median P(15 of 15)':>21}{'largest':>10}{'items with P > 1/2':>21}")
    for (task, _), table in zip(DEGEN_PRIOR_FILES, (first, second)):
        top = [table[i][15] for i in items]
        print(f"  {task:<16}{statistics.mean(expected_count(table[i]) for i in items):>21.2f}"
              f"{statistics.median(top):>21.3f}{max(top):>10.3f}{sum(x > 0.5 for x in top):>21}")
    print(f"  expected count, item by item: |difference| median {statistics.median(gaps):.2f},"
          f" largest {max(gaps):.2f} (of 15)")


def appendix_f_report():
    """Every number Appendix F and Sec. 4.2 quote about these data, in sixteen blocks."""
    print("=" * 100)
    print("F.1  CONFIGURATION, AND THE CHECKS THAT IT IS THE SAME MODEL")
    print("=" * 100)
    print(f"  n swept over {list(N_LADDER_F)}; Lambda over {[int(x) for x in LAMBDA_LADDER_F]};"
          f" Z = {evaluation_network.zeta[-1].item():.1f}, K = {len(evaluation_network.zeta)}")
    for n in (256, 512, 1024):
        print(f"    n = {n}: theta_L = log(2n - 1) = {math.log(2 * n - 1):.4f} >= Z, outside the ladder")
    print("  partition R1 in s, each class in its own orientation (endpoint image's cell first named):")
    for n in N_LADDER_F:
        cells = {c: ", ".join(f"{x:.4f}" for x in partition_edges(c, n)[1:-1]) for c in CLASSES_F}
        print(f"    n = {n:>3}  theta_L = {appendix_f_network(n).theta_L:.4f}   "
              f"max edges [{cells['absolute_max']}]   min edges [{cells['absolute_min']}]")
    for cls in CLASSES_F:
        y = ENTRY_OF_CLASS[cls]
        print(f"  {cls:<13} -> the model's \"{y}\" (Eq. A1); its complement ker chi completes the ensemble")
    _probe = appendix_f_network(4).respawn(lexical_strength=8.0)
    _gap_fp = max(float(np.abs(field_fixed_point(_probe, _probe.lexical_field(y),
                                           _probe.learned_theta_u())
                         - _probe.closed_form_fixed_point(
                             y, theta_u=_probe.learned_theta_u())[0]
                         ).max()) for y in UTTERANCES)
    _gap_th = abs(field_stationary_maximizer(_probe, [_probe.lexical_field(y)
                                                      for y in UTTERANCES])
                  - _probe.learned_theta_u())
    print(f"  this cell's field-valued closed form against `closed_form_fixed_point`: "
          f"{_gap_fp:.1e}")
    print(f"  this cell's field-valued maximizer against `theta_u_stationary_points`: "
          f"{_gap_th:.1e}")
    print(f"  the default n = 10 inventory still learns theta_u* = "
          f"{evaluation_network.learned_theta_u():.4f}")
    _worst_part = 0.0
    _worst_chi = 0.0
    for n in N_LADDER_F:
        z = appendix_f_network(n).zeta
        w = appendix_f_network(n).weights
        for cls in CLASSES_F:
            masks, _ = partition_masks(cls, n, z)
            _worst_part = max(_worst_part, abs(sum(float(w[m].sum()) for m in masks)
                                               - float(w.sum())))
            chi = exclusion_indicator(ENTRY_OF_CLASS[cls], z, appendix_f_network(n).theta_L)
            end_cell = masks[4] if cls == "absolute_max" else masks[0]
            kept = (chi == 0) if cls == "absolute_max" else (chi == 1)
            _worst_chi = max(_worst_chi, float((end_cell != kept).sum()))
    print(f"  the five cells partition the grid at every n, to {_worst_part:.1e}")
    print(f"  the endpoint cell is the entry's own region (all: kept; some: excluded) at every n:"
          f" {int(_worst_chi)} nodes differ")
    print()
    print(f"  {len(xiang_items)} items in the file; {len(MODELLED)} in the two modelled "
          f"classes; {len(xiang_items) - len(MODELLED)} relative items carry no prediction")
    _absent = sorted({k[1] for k in MODELLED if not all(xiang_items[k]["observed"])})
    if len(MODELLED) > len(SCORED):
        print(f"  {len(MODELLED) - len(SCORED)} modelled item(s) drew no Experiment 3 response "
              f"at all and are scored nowhere below: image set(s) {', '.join(_absent)}")
    print(f"  scored rows: " + ", ".join(
        f"{cls.split('_')[-1]} {sum(sum(xiang_items[k]['observed']) for k in by_class(cls))}"
        for cls in CLASSES_F))

    print()
    print("=" * 100)
    print("F.2  THE PLANE: R^2 AGAINST EXPERIMENT 3 over item x position rows, at every (n, Lambda).")
    print("     'q_lit' is the literal listener ell_0 - phi_L; 'model' this network at its own theta_u*.")
    print("=" * 100)
    plane_best = {}
    for cls in CLASSES_F:
        for level in LEVELS_F:
            print(f"\n  {cls}, {level}")
            print("    " + "n | Lambda".rjust(10) + "".join(f"{int(l):>8}" for l in LAMBDA_LADDER_F))
            best = (-1.0, None, None)
            for n in N_LADDER_F:
                line = f"    {n:>10}"
                for lam in LAMBDA_LADDER_F:
                    v = class_r_squared(cls, n, lam, level)[0]
                    if v > best[0]:
                        best = (v, n, lam)
                    line += f"{v:>8.3f}"
                print(line)
            plane_best[(cls, level)] = best
            record("F.2", cls, level, "best", value={"r2": best[0], "n": best[1], "lam": best[2]})
            print(f"    best cell: n = {best[1]}, Lambda = {int(best[2])}, R^2 = {best[0]:.3f}")

    print()
    print("=" * 100)
    print("F.3  THE FIT, LOCATED APART FROM THE PLANE. For each class and read-out, every integer n")
    print("     from half to twice the best cell's, and for each a golden-section search in log Lambda")
    print(f"     from half to twice its Lambda, both kept within the ladders. The bands are the points")
    print(f"     evaluated within {RESOLUTION_F} of the located maximum, the width the search resolves.")
    print("=" * 100)
    fits = {}
    print(f"  {'class':<14}{'read-out':<9}{'n':>5}{'Lambda':>10}{'R^2':>8}   {'n band':>12}"
          f"{'Lambda band':>20}   searched: n, Lambda")
    for cls in CLASSES_F:
        for level in LEVELS_F:
            _, nb_, lb_ = plane_best[(cls, level)]
            f = locate_fit(cls, level, nb_, lb_)
            fits[(cls, level)] = f
            record("F.3", cls, level, value={k: f[k] for k in (
                "r2", "n", "lam", "n_band", "lam_band", "n_bracket", "lam_bracket",
                "n_reading", "lam_reading")})
            print(f"  {cls:<14}{level:<9}{f['n']:>5}{f['lam']:>10.2f}{f['r2']:>8.3f}   "
                  f"{f['n_band'][0]:>5} to {f['n_band'][1]:<4}{f['lam_band'][0]:>9.2f} to "
                  f"{f['lam_band'][1]:<8.2f}   {f['n_bracket'][0]}-{f['n_bracket'][1]}, "
                  f"{f['lam_bracket'][0]:g}-{f['lam_bracket'][1]:g}")
    print("  What each located value is:")
    for cls in CLASSES_F:
        for level in LEVELS_F:
            f = fits[(cls, level)]
            print(f"    {cls:<14}{level:<9} n: {f['n_reading']};  Lambda: {f['lam_reading']}")
    FIT_F = {cls: (fits[(cls, "model")]["n"], fits[(cls, "model")]["lam"]) for cls in CLASSES_F}
    print("  The blocks below are read at each class's located fit for the full network:")
    for cls in CLASSES_F:
        print(f"    {cls:<14} n = {FIT_F[cls][0]}, Lambda = {FIT_F[cls][1]:.2f}")

    print()
    print("=" * 100)
    print("F.4  THE CLASS PROFILES, BY IMAGE TYPE, at the located fit. Mass in each of the five positions.")
    print("     'data' is the authors' Experiment 3; 'tempered' the tempered control, theta_u = 0 at the")
    print("     model's sigma, (1/2)(ell_0 - phi_L).")
    print("=" * 100)
    for cls in CLASSES_F:
        n, lam = FIT_F[cls]
        for img in ("shape", "artifact"):
            keys = by_class(cls, img)
            rows = {level: [0.0] * 5 for level in ("p_0", "q_lit", "tempered", "model", "data")}
            for k in keys:
                item = xiang_items[k]
                profiles = {"p_0": item["prior"], "data": item["data"]}
                for level in ("q_lit", "tempered", "model"):
                    profiles[level] = profile_of(k, n, lam, level)
                for level, p in profiles.items():
                    for i in range(5):
                        rows[level][i] += p[i] / len(keys)
            print(f"\n  {cls:<13}{img:<10}({len(keys)} items, n = {n}, Lambda = {lam:.2f})")
            record("F.4", cls, img, "items", value=len(keys))
            for level in ("p_0", "q_lit", "tempered", "model", "data"):
                v = rows[level]
                record("F.4", cls, img, level, value={"profile": v, "mean": mean_position(v)})
                print(f"    {level:<9}" + "".join(f"{x:>7.3f}" for x in v)
                      + f"   global maximum at {1 + max(range(5), key=lambda i: v[i])}"
                      + f"   mean position {mean_position(v):.2f}")

    print()
    print("=" * 100)
    print("F.5  R^2 AT THE LOCATED FIT, and the two steps between the literal listener and the model:")
    print("     'tempering' = tempered - q_lit, a finite sigma_S at theta_u = 0; 'utility' = model -")
    print("     tempered, theta_u* at the same sigma.")
    print("=" * 100)
    print(f"  {'class':<14}{'items':>7}{'rows':>7}{'n':>5}{'Lambda':>9}{'model':>9}{'tempered':>10}"
          f"{'q_lit':>9}{'tempering':>11}{'utility':>9}")
    pooled = {"model": [[], []], "tempered": [[], []], "q_lit": [[], []]}
    for cls in CLASSES_F:
        n, lam = FIT_F[cls]
        scores = {}
        for level in ("model", "tempered", "q_lit"):
            value, (p, o) = class_r_squared(cls, n, lam, level)
            scores[level] = value
            pooled[level][0].extend(p)
            pooled[level][1].extend(o)
        n_rows = sum(sum(xiang_items[k]["observed"]) for k in by_class(cls))
        record("F.5", cls, value={"items": len(by_class(cls)), "rows": n_rows, **scores})
        print(f"  {cls:<14}{len(by_class(cls)):>7}{n_rows:>7}{n:>5}{lam:>9.2f}"
              f"{scores['model']:>9.3f}{scores['tempered']:>10.3f}{scores['q_lit']:>9.3f}"
              f"{scores['tempered'] - scores['q_lit']:>+11.3f}"
              f"{scores['model'] - scores['tempered']:>+9.3f}")
    _pooled = {level: r_squared(*pooled[level]) for level in pooled}
    record("F.5", "both classes", value=_pooled)
    print(f"  {'both classes':<14}{len(SCORED):>7}{len(pooled['model'][0]):>7}{'(each)':>14}"
          f"{_pooled['model']:>9.3f}{_pooled['tempered']:>10.3f}{_pooled['q_lit']:>9.3f}"
          f"{_pooled['tempered'] - _pooled['q_lit']:>+11.3f}"
          f"{_pooled['model'] - _pooled['tempered']:>+9.3f}")

    print()
    print("=" * 100)
    print("F.6  THE IMAGE-TYPE DIFFERENCE, class by class: shape minus artifact in the mean")
    print("     scale position, in the elicited prior, in the data, in the literal listener and in the model.")
    print("=" * 100)
    print(f"  {'class':<14}{'':<8}" + "".join(f"{s:>12}" for s in ("shape", "artifact", "difference")))
    for cls in CLASSES_F:
        n, lam = FIT_F[cls]
        for source in ("p_0", "data", "q_lit", "model"):
            means = {}
            for img in ("shape", "artifact"):
                keys = by_class(cls, img)
                means[img] = sum(mean_position(
                    xiang_items[k]["prior"] if source == "p_0" else
                    xiang_items[k]["data"] if source == "data" else
                    profile_of(k, n, lam, source)) for k in keys) / len(keys)
            record("F.6", cls, source, value=means)
            print(f"  {cls:<14}{source:<8}{means['shape']:>12.2f}{means['artifact']:>12.2f}"
                  f"{means['shape'] - means['artifact']:>+12.2f}")

    print()
    print("=" * 100)
    print("F.7  THE GAP BETWEEN THE TWO CLASSES, by image condition: maximum minus minimum")
    print("     in the mean scale position.")
    print("=" * 100)
    print(f"  {'':<8}{'shape':>36}{'artifact':>36}")
    print(f"  {'source':<8}" + "".join(f"{s:>12}" for s in ("max", "min", "max - min") * 2))
    for source in ("p_0", "data", "q_lit", "model"):
        line = f"  {source:<8}"
        for img in ("shape", "artifact"):
            means = {}
            for cls in CLASSES_F:
                n, lam = FIT_F[cls]
                keys = by_class(cls, img)
                means[cls] = sum(mean_position(
                    xiang_items[k]["prior"] if source == "p_0" else
                    xiang_items[k]["data"] if source == "data" else
                    profile_of(k, n, lam, source)) for k in keys) / len(keys)
            record("F.7", source, img, value={**means,
                                              "max - min": means["absolute_max"] - means["absolute_min"]})
            line += (f"{means['absolute_max']:>12.2f}{means['absolute_min']:>12.2f}"
                     f"{means['absolute_max'] - means['absolute_min']:>+12.2f}")
        print(line)

    print()
    print("=" * 100)
    print("F.8  MOVEMENT FROM THE ELICITED PRIOR: the mean scale position of the literal listener,")
    print("     the model and the data, and each one's displacement from the elicited prior. Reported, not explained.")
    print("=" * 100)
    print(f"    {'class':<14}{'condition':<10}{'p_0':>8}{'q_lit':>8}{'model':>8}{'data':>8}"
          f"{'q_lit-p_0':>13}{'model-p_0':>13}{'data-p_0':>12}")
    for cls in CLASSES_F:
        n, lam = FIT_F[cls]
        for img in ("shape", "artifact"):
            keys = by_class(cls, img)
            p = sum(mean_position(xiang_items[k]["prior"]) for k in keys) / len(keys)
            d = sum(mean_position(xiang_items[k]["data"]) for k in keys) / len(keys)
            ql = sum(mean_position(profile_of(k, n, lam, "q_lit")) for k in keys) / len(keys)
            m = sum(mean_position(profile_of(k, n, lam, "model")) for k in keys) / len(keys)
            record("F.8", cls, img, value={"p_0": p, "q_lit": ql, "model": m, "data": d,
                                           "q_lit - p_0": ql - p, "model - p_0": m - p,
                                           "data - p_0": d - p})
            print(f"    {cls:<14}{img:<10}{p:>8.2f}{ql:>8.2f}{m:>8.2f}{d:>8.2f}"
                  f"{ql - p:>+13.2f}{m - p:>+13.2f}{d - p:>+12.2f}")
    print("  the same, for the literal listener at every n of the ladder, each class at its located Lambda:")
    print(f"    {'class':<14}{'condition':<10}" + "".join(f"{'n=' + str(n):>9}" for n in N_LADDER_F))
    for cls in CLASSES_F:
        lam = FIT_F[cls][1]
        for img in ("shape", "artifact"):
            keys = by_class(cls, img)
            p = sum(mean_position(xiang_items[k]["prior"]) for k in keys) / len(keys)
            moves = [sum(mean_position(profile_of(k, n, lam, 'q_lit')) for k in keys) / len(keys) - p
                     for n in N_LADDER_F]
            record("F.8", "q_lit - p_0 by n", cls, img, value=dict(zip(map(str, N_LADDER_F), moves)))
            print(f"    {cls:<14}{img:<10}" + "".join(f"{move:>+9.2f}" for move in moves))

    print()
    print("=" * 100)
    print("F.9  THE PARITY OF THE TWO ENTRIES' LOADINGS at every n (Appendix C's argument, at")
    print("     this cell's configuration). kappa_y = B^T W chi_y: the tilt (odd) and width")
    print("     (even) coordinates of each entry's indicator.")
    print("=" * 100)
    print(f"  {'n':>5}{'tilt all':>12}{'width all':>12}{'tilt some':>12}{'width some':>12}"
          f"{'tilt diff':>12}{'width sum':>12}")
    for n in N_LADDER_F:
        net = appendix_f_network(n)
        k_all = net.project(exclusion_indicator("all", net.zeta, net.theta_L))
        k_some = net.project(exclusion_indicator("some", net.zeta, net.theta_L))
        print(f"  {n:>5}{float(k_all[0]):>12.6f}{float(k_all[1]):>12.6f}{float(k_some[0]):>12.6f}"
              f"{float(k_some[1]):>12.6f}{float(k_all[0] - k_some[0]):>12.1e}"
              f"{float(k_all[1] + k_some[1]):>12.1e}")
    print("  at every n the maximum and minimum entries differ in the even (width) coordinate alone.")
    _net4 = appendix_f_network(4)
    _zeta4 = _net4.zeta
    _mid = (_zeta4 < 0.0).astype(_zeta4.dtype)
    _mid[np.abs(_zeta4) < 1e-12] = 0.5
    print(f"  a cut at the midpoint of the log-odds scale carries no even component at all: "
          f"width {float(_net4.project(_mid)[1]):.1e}")
    print("  (the node on the cut is half-weighted; left unweighted the grid reads it as "
          f"{float(_net4.project((_zeta4 < 0.0).astype(_zeta4.dtype))[1]):.4f}.)")

    print()
    print("=" * 100)
    print("F.10 HOW FAR THE UTILITY LEVEL REACHES, AND WHAT FIXES theta_u*'s SIGN, at the located fit.")
    print("=" * 100)
    print("  (a) The ensemble is {chi, ker chi} and chi + ker chi = 1, so sum_y phi_L,y = Lambda * 1")
    print("      and the Lambda term cancels against B^T W 1 = 0 (Appendix C Sec. 2):")
    print("          sum_y c_y = B^T W (2 ell_0 - Lambda * 1) = 2 B^T W ell_0.")
    print("      Eq. (B2) gives theta_u* the sign of <mu_u, sum_y c_y>, so THAT SIGN IS A PROPERTY")
    print("      OF THE PRIOR ALONE, independent of Lambda and of which entry was uttered.")
    worst = 0.0
    for cls in CLASSES_F:
        for n in N_LADDER_F:
            for lam in (4.0, 32.0, 256.0, 1024.0):
                for k in by_class(cls):
                    net, chi, _ = item_network(k, n)
                    total = (net.project(net.base_log_prior - lam * chi)
                             + net.project(net.base_log_prior - lam * (1.0 - chi)))
                    worst = max(worst, float(np.abs((total - 2.0 * net.project(net.base_log_prior))
                                             ).max()))
    print(f"      max |sum_y c_y - 2 B^T W ell_0| over {len(N_LADDER_F)} n x 4 Lambda x "
          f"{len(SCORED)} items: {worst:.1e}")
    print()
    print("  (b) theta_u* per condition. The SIGN VARIES ITEM BY ITEM and |theta_u*| diverges near")
    print("      Appendix B's degenerate ray, so a MEAN over items is not a usable statistic here;")
    print("      the median and the sign counts are reported instead.")
    print(f"    {'class':<14}{'image':<10}{'neg':>5}{'pos':>5}{'median':>12}"
          f"{'max |theta_u*|':>16}{'min |<mu,sum c>|':>18}")
    for cls in CLASSES_F:
        n, lam = FIT_F[cls]
        for img in ("shape", "artifact"):
            thetas, couplings_seen = [], []
            for k in by_class(cls, img):
                net, _, th, _ = settled(k, n, lam)
                thetas.append(th)
                couplings_seen.append(abs(2.0 * float(net.dot(net.mu_u,
                                                              net.project(net.base_log_prior)))))
            order = sorted(thetas)
            mid = (order[len(order) // 2] if len(order) % 2
                   else 0.5 * (order[len(order) // 2 - 1] + order[len(order) // 2]))
            record("F.10", "b", cls, img, value={"neg": sum(1 for t in thetas if t < 0),
                                                 "pos": sum(1 for t in thetas if t > 0),
                                                 "median": mid})
            print(f"    {cls:<14}{img:<10}{sum(1 for t in thetas if t < 0):>5}"
                  f"{sum(1 for t in thetas if t > 0):>5}{mid:>12.1f}"
                  f"{max(abs(t) for t in thetas):>16.1f}{min(couplings_seen):>18.4f}")
    print()
    print("  (c) Whether the sign reaches the belief. Eq. (24)'s limit is the same from either sign,")
    print("      and the gap to it falls as 1/|theta_u|.")
    print(f"    {'class':<14}{'image':<10}{'max |settled - Eq24|':>22}{'R2 settled':>13}"
          f"{'R2 at Eq24':>13}")
    for cls in CLASSES_F:
        n, lam = FIT_F[cls]
        for img in ("shape", "artifact"):
            gap, ps, pl, obs = 0.0, [], [], []
            for k in by_class(cls, img):
                item = xiang_items[k]
                net, phi_S, _, phi_L = settled(k, n, lam)
                _, _, masks = item_network(k, n)
                lim = amplification_limit(net, phi_L)
                gap = max(gap, float(np.abs(phi_S - lim).max()))
                qs = net.read_out(phi_S) * net.weights
                ql = net.read_out(lim) * net.weights
                for i in range(5):
                    if item["observed"][i]:
                        ps.append(float(qs[masks[i]].sum()))
                        pl.append(float(ql[masks[i]].sum()))
                        obs.append(item["data"][i])
            record("F.10", "c", cls, img, value={"r2 settled": r_squared(ps, obs),
                                            "r2 at Eq24": r_squared(pl, obs)})
            print(f"    {cls:<14}{img:<10}{gap:>22.1e}{r_squared(ps, obs):>13.3f}"
                  f"{r_squared(pl, obs):>13.3f}")
    print()
    print("  (d) What the amplification does, in mean scale position. Eq. (24) doubles the span(B)")
    print("      component of the tempered control, so the utility level's displacement is measured")
    print("      from that control; 'tempered - q_lit' is the tempering's own share.")
    print(f"    {'class':<14}{'image':<10}{'tempered - q_lit':>18}{'model - tempered':>18}"
          f"{'data - tempered':>17}{'model - data':>14}")
    for cls in CLASSES_F:
        n, lam = FIT_F[cls]
        for img in ("shape", "artifact"):
            keys = by_class(cls, img)
            q = sum(mean_position(profile_of(k, n, lam, "q_lit")) for k in keys) / len(keys)
            t = sum(mean_position(profile_of(k, n, lam, "tempered")) for k in keys) / len(keys)
            m = sum(mean_position(profile_of(k, n, lam, "model")) for k in keys) / len(keys)
            d = sum(mean_position(xiang_items[k]["data"]) for k in keys) / len(keys)
            record("F.10", "d", cls, img, value={"tempered - q_lit": t - q, "model - tempered": m - t,
                                            "data - tempered": d - t, "model - data": m - d})
            print(f"    {cls:<14}{img:<10}{t - q:>+18.2f}{m - t:>+18.2f}{d - t:>+17.2f}"
                  f"{m - d:>+14.2f}")

    # F.11 is the control for Appendix A's half-width ladder: Appendix A varies Z and
    # reports the four criteria, which are masses above a fixed cut and the mode's own
    # place; this block varies Z and reports R^2, which scores AGREEMENT OF SHAPE across
    # items. The partition is fixed in s, so only its node masks are rebuilt per grid; the
    # Z = 6.0 row must reproduce F.5's model column exactly, which is this block's check.
    print()
    print("=" * 100)
    print("F.11 R^2 AT EVERY HALF-WIDTH Z, at the located fit, against Appendix A's ladder of the")
    print("     same Z. Nodes scaled with Z to hold the spacing, as in Appendix A. A class whose")
    print("     theta_L is not below Z has no row there (Eq. A5).")
    print("=" * 100)
    print(f"  {'Z':>6}{'K':>5}" + "".join(f"{c:>16}" for c in CLASSES_F))
    for half_width in HALF_WIDTHS:
        nodes = int(round(2 * half_width / NODE_SPACING)) + 1
        line = f"  {half_width:>6.1f}{nodes:>5}"
        for cls in CLASSES_F:
            n, lam = FIT_F[cls]
            if math.log(2 * n - 1) >= half_width:
                line += f"{'theta_L >= Z':>16}"
                continue
            probe = appendix_f_network(n).respawn(grid_half_width=half_width, num_nodes=nodes)
            masks, widths = partition_masks(cls, n, probe.zeta)
            predicted, observed = [], []
            for key in by_class(cls):
                item = xiang_items[key]
                grid = probe.respawn(base_prior=elicited_prior(item["prior"], masks, widths))
                chi = exclusion_indicator(ENTRY_OF_CLASS[cls], grid.zeta, grid.theta_L)
                theta_u = field_stationary_maximizer(grid, [lam * chi, lam * (1.0 - chi)])
                q = grid.read_out(field_fixed_point(grid, lam * chi, theta_u)) * grid.weights
                profile = [float(q[m].sum()) for m in masks]
                for i in range(5):
                    if item["observed"][i]:
                        predicted.append(profile[i])
                        observed.append(item["data"][i])
            value = r_squared(predicted, observed)
            record("F.11", cls, f"{half_width:g}", value=value)
            line += f"{value:>16.3f}"
        print(line)
    print("     The Z = 6.0 row is F.5's model column, recomputed here as this block's check.")

    antonym_report()
    flip_report()
    prior_variation_report(FIT_F)
    individual_responses_report()
    degen_priors_report()


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global evaluation_network
    evaluation_network = network
    appendix_f_report()
