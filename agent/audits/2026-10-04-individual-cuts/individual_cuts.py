"""Option (a) of §5.3.2 against Experiment 2's individual responses (Xiang et al., 2022).

Each participant judged all five images of an item. In the adjective's own ordering a response vector
is an upward-closed interval [k,5] (cut k = 1..5), all "no" (cut 6), or not an interval. Option (a)
predicts that, for each item, the individual cuts cluster about one place. Test: a discrete dip
statistic, the least total-variation distance from the item's cut distribution to a unimodal one,
calibrated by a parametric bootstrap from that nearest unimodal distribution.
"""
import csv, collections, random
from pathlib import Path

HERE = Path(__file__).parent
R = list(csv.DictReader(open(HERE / "Expt2.adjTVJ.csv")))
cell = collections.defaultdict(list)
for r in R:
    cell[(r["subj"], r["img_set"], r["adj"])].append(r)
dup = [k for k, v in cell.items() if len(v) != 5]
print(f"rows {len(R)}; subject-items {len(cell)}; excluded (not 5 rows, repeated subject ids) {len(dup)}")

CLS = {}
items = collections.defaultdict(list)          # (cls, type, adj, img_set) -> list of cuts (or 'X')
for k, v in cell.items():
    if len(v) != 5:
        continue
    vec = {int(r["scale_updated"]): int(r["response2"]) for r in v}
    if sorted(vec) != [1, 2, 3, 4, 5]:
        dup.append(k); continue
    y = [vec[i] for i in range(1, 6)]
    key = (v[0]["adj_type"], v[0]["img_type"], v[0]["adj"], v[0]["img_set"])
    if sum(y) == 0:
        items[key].append(6)
    else:
        k0 = y.index(1) + 1
        items[key].append(k0 if all(y[k0 - 1:]) else "X")

def unimodal_fit(p):
    """Nearest unimodal distribution (L1 on counts) by isotonic fits on each side of each mode."""
    def iso(xs, inc=True):
        # pool-adjacent-violators, L2; adequate for 6 cells
        blocks = [[x, 1] for x in (xs if inc else xs[::-1])]
        i = 0
        while i < len(blocks) - 1:
            if blocks[i][0] / blocks[i][1] > blocks[i + 1][0] / blocks[i + 1][1]:
                blocks[i] = [blocks[i][0] + blocks[i + 1][0], blocks[i][1] + blocks[i + 1][1]]
                del blocks[i + 1]; i = max(i - 1, 0)
            else:
                i += 1
        out = [b[0] / b[1] for b in blocks for _ in range(b[1])]
        return out if inc else out[::-1]
    best = None
    for m in range(len(p)):
        q = iso(p[:m + 1], True) + iso(p[m:], False)[1:]
        q[m] = max(q[m], p[m])
        s = sum(q); q = [x / s for x in q]
        d = 0.5 * sum(abs(a - b) for a, b in zip(p, q))
        if best is None or d < best[0]:
            best = (d, q)
    return best

def dip_test(cuts, B=2000, rng=random.Random(500)):
    n = len(cuts)
    cnt = [cuts.count(k) for k in range(1, 7)]
    p = [c / n for c in cnt]
    d, q = unimodal_fit(p)
    ge = 0
    for _ in range(B):
        sim = rng.choices(range(6), weights=q, k=n)
        ps = [sim.count(k) / n for k in range(6)]
        if unimodal_fit(ps)[0] >= d - 1e-12:
            ge += 1
    return cnt, d, (ge + 1) / (B + 1)

rows = []
for key in sorted(items):
    cuts = [c for c in items[key] if c != "X"]
    nX = len(items[key]) - len(cuts)
    cnt, d, pv = dip_test(cuts)
    rows.append((key, len(items[key]), nX, cnt, d, pv))

print("\nShare of response vectors that are upward-closed intervals (incl. all-no), by class and type:")
agg = collections.defaultdict(lambda: [0, 0])
for key, n, nX, *_ in rows:
    agg[key[:2]][0] += n - nX; agg[key[:2]][1] += n
for k in sorted(agg):
    print(f"  {k[0]:9s} {k[1]:9s} {agg[k][0]}/{agg[k][1]} = {agg[k][0]/agg[k][1]:.3f}")

print("\nPooled cut distribution (cuts 1..5, 6 = all no), by class and type:")
pool = collections.defaultdict(lambda: [0] * 6)
for key, n, nX, cnt, d, pv in rows:
    pool[key[:2]] = [a + b for a, b in zip(pool[key[:2]], cnt)]
for k in sorted(pool):
    t = sum(pool[k]); print(f"  {k[0]:9s} {k[1]:9s} " + " ".join(f"{c/t:.2f}" for c in pool[k]), f"(n={t})")

print("\nPer item: n, non-intervals, cut counts 1..6, dip (TV to nearest unimodal), bootstrap p:")
for key, n, nX, cnt, d, pv in rows:
    flag = " *" if pv < 0.05 else ""
    print(f"  {key[0]:8s} {key[1]:8s} {key[2]:9s} {key[3]:24s} n={n:2d} X={nX:2d} {cnt} dip={d:.3f} p={pv:.3f}{flag}")

print("\nItems with p < 0.05, by class and type (of items):")
sig = collections.defaultdict(lambda: [0, 0])
for key, n, nX, cnt, d, pv in rows:
    sig[key[:2]][1] += 1; sig[key[:2]][0] += pv < 0.05
for k in sorted(sig):
    print(f"  {k[0]:9s} {k[1]:9s} {sig[k][0]}/{sig[k][1]}")
tot = sum(v[1] for v in sig.values()); s = sum(v[0] for v in sig.values())
print(f"  all: {s}/{tot}; expected under (a) at the 0.05 level: about {0.05*tot:.1f}")
