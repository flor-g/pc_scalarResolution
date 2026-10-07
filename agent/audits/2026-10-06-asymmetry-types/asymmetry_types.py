"""Two asymmetries in Experiment 2 of Xiang et al. (2022), with and without the 23 top-only participants.

(1) Between the two ends of a scale, under the reflection R alone: *full* against *empty*. Both are
    maximum-standard, so no negation and no antonym kernel is involved.
(2) Between antonyms, under the flip: for each image set that carries a maximum adjective and a minimum
    adjective, the minimum adjective's cut distribution against the mirror image (cut k -> 7 - k) of the
    maximum adjective's. If the pair were each other's kernel, the two distributions would coincide.
Cuts are in each adjective's own ordering, as in ../2026-10-04-individual-cuts/individual_cuts.py.
"""
import collections, importlib.util, io, contextlib
from pathlib import Path
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("ic", HERE.parent / "2026-10-04-individual-cuts" / "individual_cuts.py")
ic = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(ic)

def vec(v):
    d = {int(r["scale_updated"]): int(r["response2"]) for r in v}
    return [d[i] for i in range(1, 6)]
def cut(y):
    if sum(y) == 0: return 6
    k = y.index(1) + 1
    return k if all(y[k - 1:]) else "X"

per = collections.defaultdict(list)
for (s, img, adj), v in ic.cell.items():
    if len(v) != 5 or v[0]["adj_type"] != "Minimum": continue
    c = cut(vec(v))
    if c not in ("X", 6): per[s].append(c == 5)
TOP = {s for s, l in per.items() if l and sum(l) / len(l) >= 0.5}

def collect(exclude):
    cuts = collections.defaultdict(list); tvj = collections.defaultdict(lambda: [[0, 0] for _ in range(5)])
    for (s, img, adj), v in ic.cell.items():
        if len(v) != 5 or (exclude and s in TOP): continue
        y = vec(v); key = (v[0]["adj_type"], v[0]["img_type"], adj, img.replace("-", "_"))
        c = cut(y)
        if c != "X": cuts[key].append(c)
        for i in range(5): tvj[key][i][0] += y[i]; tvj[key][i][1] += 1
    return cuts, tvj
def dist(cs): return [cs.count(k) / len(cs) for k in range(1, 7)]
def fmt(p): return " ".join(f"{x:.2f}" for x in p)

for label, ex in (("all participants", False), (f"without the {len(TOP)} top-only participants", True)):
    cuts, tvj = collect(ex)
    print(f"\n===== {label} =====")
    print("(1) full against empty: cut distribution (cuts 1..5, 6 = all no), pooled by image type")
    for typ in ("shape", "artifact"):
        for adj in ("full", "empty"):
            cs = [c for k, v in cuts.items() if k[1] == typ and k[2] == adj for c in v]
            m = [sum(tvj[k][i][0] for k in tvj if k[1] == typ and k[2] == adj) / sum(tvj[k][i][1] for k in tvj if k[1] == typ and k[2] == adj) for i in range(5)]
            print(f"  {typ:8s} {adj:5s} n={len(cs):3d}  cuts {fmt(dist(cs))}   mean judgement at positions 1..5: {fmt(m)}")
    print("(2) antonym pairs (maximum and minimum adjective on one image set): minimum cuts against the mirror of the maximum cuts")
    pooled = collections.defaultdict(lambda: [[0] * 6, [0] * 6])
    by_set = collections.defaultdict(dict)
    for k, v in cuts.items():
        if k[0] in ("Maximum", "Minimum"): by_set[(k[1], k[3])][k[0]] = (k[2], v)
    for (typ, img), d in sorted(by_set.items()):
        if len(d) != 2: continue
        (amax, cmax), (amin, cmin) = d["Maximum"], d["Minimum"]
        pmax, pmin = dist(cmax), dist(cmin)
        mirror = [0.0] * 6
        for k in range(1, 6): mirror[(7 - k) - 1 if 1 <= 7 - k <= 6 else 5] += pmax[k - 1]
        mirror[0] += pmax[5]          # a maximum adjective judged true nowhere mirrors a minimum adjective true everywhere
        tv = 0.5 * sum(abs(a - b) for a, b in zip(pmin, mirror))
        for k in range(6): pooled[typ][0][k] += pmin[k]; pooled[typ][1][k] += mirror[k]
        pooled[typ].append(tv)
        print(f"  {typ:8s} {img:22s} {amax:8s}/{amin:8s} min {fmt(pmin)} | mirror of max {fmt(mirror)} | TV {tv:.2f}")
    for typ in ("shape", "artifact"):
        n = len(pooled[typ]) - 2
        print(f"  {typ:8s} mean over {n} pairs: min {fmt([x / n for x in pooled[typ][0]])} | mirror of max {fmt([x / n for x in pooled[typ][1]])} | mean TV {sum(pooled[typ][2:]) / n:.2f}")
    print("(3) share of cuts at the modal position, by class and image type (sharpness)")
    for cls in ("Maximum", "Minimum"):
        for typ in ("shape", "artifact"):
            sh = []
            for k, v in cuts.items():
                if k[0] == cls and k[1] == typ and k[2] not in ("full", "empty"): sh.append(max(dist(v)))
            print(f"  {cls:8s} {typ:8s} items={len(sh):2d} mean modal share {sum(sh) / len(sh):.2f}  min {min(sh):.2f}")
