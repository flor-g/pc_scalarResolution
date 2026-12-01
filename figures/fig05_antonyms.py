"""Fig. 5 (Sec. 4.2.6): the antonym relation in Experiment 2.

Top row: for each maximum-minimum pair on one image set, the mean truth judgement of the
maximum adjective at position k plus that of its minimum antonym at position 6 - k (the
same image), averaged over image sets, against complementarity (sum = 1). With all
participants, and without the participants who mark only the top image on at least half of
their interval-shaped minimum-item responses (the 23 participants of Sec. 4.2.6).

Bottom row: after that exclusion, the distribution of individual cuts for minimum adjectives
against the maximum adjectives' cuts mapped by complementarity (k -> 7 - k), pooled by image
type. A cut k means "true from position k up to 5"; k = 6 means "true of no image".

Definitions follow Appendix F (F.12 and F.15): `read_individual_responses`, `cut_of`, and the
participant rule in `individual_responses_report`. Means here are computed from the
individual responses for both rows, so the two lines are comparable; they can differ
slightly from the aggregate `tvj` column of xiang_items.csv.

Requires Appendix F's data (both CSV files).
"""

import matplotlib.pyplot as plt
import numpy as np

import common as C


def individual(ns):
    cells = ns["read_individual_responses"]()
    complete = {c: r for c, r in cells.items()
                if sorted(r) == [1, 2, 3, 4, 5] and all(len(v) == 1 for v in r.values())}
    cuts = {}
    for (subj, key), r in complete.items():
        cuts.setdefault(key, []).append((subj, ns["cut_of"](r)))
    share = {}
    for key, v in cuts.items():
        if key[3] != "absolute_min":
            continue
        for subj, c in v:
            if c is not None:
                share.setdefault(subj, []).append(c == 5)
    top = {s for s, v in share.items() if sum(v) / len(v) >= 0.5}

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

    return cuts, top, mean_tvj


def antonym_pairs(ns, img):
    sets = {}
    for key in ns["MODELLED"]:
        if key[2] == img:
            sets.setdefault(key[1], []).append(key)
    pairs = []
    for keys in sets.values():
        classes = sorted(k[3] for k in keys)
        complete = all(None not in ns["xiang_items"][k]["tvj"] for k in keys)   # as F.12 / F.15
        if len(keys) == 2 and classes == ["absolute_max", "absolute_min"] and complete:
            a = next(k for k in keys if k[3] == "absolute_max")
            b = next(k for k in keys if k[3] == "absolute_min")
            pairs.append((a, b))
    return pairs


def sums(pairs, m):
    out = []
    for k in range(1, 6):
        vals = [m[(a, k)] + m[(b, 6 - k)] for a, b in pairs if (a, k) in m and (b, 6 - k) in m]
        out.append(np.mean(vals) if vals else np.nan)
    return np.array(out)


def cut_distribution(cuts, keys, exclude, mapped=False):
    got = [c for key in keys for subj, c in cuts.get(key, []) if c is not None and subj not in exclude]
    if mapped:
        got = [7 - c for c in got]
    counts = np.array([got.count(k) for k in range(1, 7)], dtype=float)
    return counts / counts.sum() if counts.sum() else counts


def mean_tvd(cuts, pairs, exclude):
    tvds = []
    for a, b in pairs:
        p_min = cut_distribution(cuts, [b], exclude)
        p_max = cut_distribution(cuts, [a], exclude, mapped=True)
        if p_min.sum() and p_max.sum():
            tvds.append(0.5 * np.abs(p_min - p_max).sum())
    return np.mean(tvds) if tvds else np.nan


def make(ns, args=None):
    if not ns["DATA_AVAILABLE"]:
        print("  fig05 skipped: Appendix F data not found")
        return []
    C.style()
    cuts, top, mean_tvj = individual(ns)
    everyone, without = mean_tvj(set()), mean_tvj(top)
    fig, axes = plt.subplots(2, 2, figsize=(C.DOUBLE * 0.82, 4.1))
    x = np.arange(1, 6)
    for col, img in enumerate(("shape", "artifact")):
        pairs = antonym_pairs(ns, img)
        ax = axes[0, col]
        ax.axhline(1.0, color="0.6", lw=0.8, ls="--", label="complementarity")
        ax.plot(x, sums(pairs, everyone), color="k", marker="o", ms=3, lw=1.0, label="all participants")
        ax.plot(x, sums(pairs, without), color="#1f5fa8", marker="o", ms=3, lw=1.0,
                label=f"without the {len(top)} top-image participants")
        lo = np.nanmin([sums(pairs, everyone).min(), sums(pairs, without).min()])
        hi = np.nanmax([sums(pairs, everyone).max(), sums(pairs, without).max()])
        ax.set_ylim(min(0.4, lo - 0.05), max(1.1, hi + 0.05))
        ax.set_xticks(x)
        ax.set_xlabel("position in the maximum adjective's ordering")
        ax.set_title(C.IMG_LABELS[img], fontsize=7)
        if col == 0:
            ax.set_ylabel("TVJ(max at $k$) + TVJ(min at $6-k$)")
            ax.legend(frameon=False, fontsize=6, loc="lower left")

        ax = axes[1, col]
        mins = [b for _, b in pairs]
        maxs = [a for a, _ in pairs]
        p_min = cut_distribution(cuts, mins, top)
        p_max = cut_distribution(cuts, maxs, top, mapped=True)
        k = np.arange(1, 7)
        ax.bar(k - 0.19, p_min, width=0.36, color="#1b9e77", label="minimum adjectives")
        ax.bar(k + 0.19, p_max, width=0.36, color="#d95f02", label=r"maximum, mapped $k\to7-k$")
        ax.set_xticks(k)
        ax.set_xticklabels(["1", "2", "3", "4", "5", "6\n(none)"])
        ax.set_xlabel("cut $k$ (minimum adjective's ordering)")
        ax.legend(frameon=False, fontsize=6, loc="upper right", alignment="left",
                  title=f"without the {len(top)} participants\nmean TVD = {mean_tvd(cuts, pairs, top):.2f}",
                  title_fontsize=6)
        if col == 0:
            ax.set_ylabel("share of interval-shaped responses")
    fig.tight_layout()
    return C.save(fig, "fig05_antonyms")


if __name__ == "__main__":
    import nbenv
    print(make(nbenv.load()))
