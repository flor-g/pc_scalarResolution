"""§4.2.6's empirical literal listener (prior x mean truth judgement, normalized), against Experiment 3,
with and without the top-only participants. R^2 is Eq. (F2), the squared Pearson correlation."""
import csv, collections, importlib.util, io, contextlib
from pathlib import Path
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("wt", HERE / "without_top_only.py")
wt = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(wt)
top, cell = wt.top, wt.ic.cell
items = {}
for r in csv.DictReader(open(HERE.parents[2] / "data/xiang_2022/xiang_items.csv")):
    items.setdefault((r["adj"], r["img_set"]), {"cls": r["cls"], "type": r["img_type"], "rows": {}})
    items[(r["adj"], r["img_set"])]["rows"][int(r["pos"])] = (float(r["prior"]), r["posterior"])
def tvj(exclude):
    acc = collections.defaultdict(list)
    for (s, img, adj), v in cell.items():
        if len(v) != 5 or s in exclude: continue
        for r in v:
            acc[(adj, img.replace("-", "_"), int(r["scale_updated"]))].append(int(r["response2"]))
            acc[(adj, img, int(r["scale_updated"]))].append(int(r["response2"]))
    return {k: sum(x) / len(x) for k, x in acc.items()}
def r2(pairs):
    """Squared Pearson correlation, Eq. (F2), as the notebook computes it."""
    xs = [x for x, _ in pairs]; ys = [y for _, y in pairs]; n = len(xs)
    mx = sum(xs) / n; my = sum(ys) / n
    sxy = sum((a - mx) * (b - my) for a, b in pairs)
    return sxy * sxy / (sum((a - mx) ** 2 for a in xs) * sum((b - my) ** 2 for b in ys))
for label, ex in (("all participants", set()), ("without the 23", top)):
    T = tvj(ex)
    out = collections.defaultdict(list); shift = collections.defaultdict(list)
    for (adj, img), it in items.items():
        if it["cls"] == "relative": continue
        rows = it["rows"]
        if all(rows[k][1] == "" for k in rows): continue
        t = [T.get((adj, img, k)) for k in range(1, 6)]
        if None in t: continue
        w = [rows[k][0] * t[k - 1] for k in range(1, 6)]; z = sum(w)
        if z == 0: continue
        L = [x / z for x in w]
        post = [float(rows[k][1]) if rows[k][1] != "" else 0.0 for k in range(1, 6)]
        key = (it["cls"], it["type"])
        out[key] += list(zip(L, post))
        shift[key].append(sum((k + 1) * post[k] for k in range(5)) - sum((k + 1) * L[k] for k in range(5)))
    print(label)
    for k in sorted(out):
        print(f"  {k[0]:13s} {k[1]:8s} R2 = {r2(out[k]):.3f}   posterior minus empirical listener, mean position {sum(shift[k])/len(shift[k]):+.2f}")
