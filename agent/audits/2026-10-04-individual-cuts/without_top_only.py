"""The dip test again, without the participants who cut at 5 on at least half their minimum items."""
import csv, collections, importlib.util, sys, io, contextlib
from pathlib import Path
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("ic", HERE / "individual_cuts.py")
ic = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(ic)
# participant-level share of minimum items cut at 5
per = collections.defaultdict(list)
for (s, img, adj), v in ic.cell.items():
    if len(v) != 5 or v[0]["adj_type"] != "Minimum": continue
    y = [dict((int(r["scale_updated"]), int(r["response2"])) for r in v)[i] for i in range(1, 6)]
    if sum(y) and all(y[y.index(1):]): per[s].append(y.index(1) + 1 == 5)
top = {s for s, l in per.items() if l and sum(l) / len(l) >= 0.5}
print(f"top-only participants excluded: {len(top)}")
items = collections.defaultdict(list)
for (s, img, adj), v in ic.cell.items():
    if len(v) != 5 or s in top: continue
    y = [dict((int(r["scale_updated"]), int(r["response2"])) for r in v)[i] for i in range(1, 6)]
    key = (v[0]["adj_type"], v[0]["img_type"], adj, img)
    if sum(y) == 0: items[key].append(6)
    else:
        k = y.index(1) + 1; items[key].append(k if all(y[k - 1:]) else "X")
prior = collections.defaultdict(float)
for r in csv.DictReader(open(HERE.parents[2] / "data/xiang_2022/xiang_items.csv")):
    prior[(r["adj"], r["img_set"])] += float(r["prior"]) * int(r["pos"])
sig = collections.defaultdict(lambda: [0, 0]); pool = collections.defaultdict(lambda: [0] * 6)
print("\nMinimum items: cut counts 1..6, dip, p, prior mean position")
for key in sorted(items):
    cuts = [c for c in items[key] if c != "X"]
    if not cuts:
        print(f"  (no responses left: {key})"); continue
    cnt, d, pv = ic.dip_test(cuts)
    sig[key[:2]][1] += 1; sig[key[:2]][0] += pv < 0.05
    pool[key[:2]] = [a + b for a, b in zip(pool[key[:2]], cnt)]
    if key[0] == "Minimum":
        pk = (key[2], key[3].replace("-", "_")) if (key[2], key[3]) not in prior else (key[2], key[3])
        pm = prior.get((key[2], key[3]), prior.get(pk))
        print(f"  {key[1]:8s} {key[2]:8s} {key[3]:22s} {cnt} dip={d:.3f} p={pv:.3f}{' *' if pv<0.05 else ''}  prior mean {pm if pm is None else round(pm,2)}")
print("\nPooled cut distribution without them:")
for k in sorted(pool):
    t = sum(pool[k]); print(f"  {k[0]:9s} {k[1]:9s} " + " ".join(f"{c/t:.2f}" for c in pool[k]), f"(n={t})")
print("\nItems with p < 0.05:")
for k in sorted(sig): print(f"  {k[0]:9s} {k[1]:9s} {sig[k][0]}/{sig[k][1]}")
