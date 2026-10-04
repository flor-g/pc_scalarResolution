"""The antonym gap of §4.2.1 (sum of a maximum adjective's and its minimum antonym's mean truth
judgements, in the maximum adjective's orientation), with and without the top-only participants."""
import collections, importlib.util, io, contextlib
from pathlib import Path
HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("wt", HERE / "without_top_only.py")
wt = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(wt)
top, cell = wt.top, wt.ic.cell
def means(exclude):
    acc = collections.defaultdict(list)
    for (s, img, adj), v in cell.items():
        if len(v) != 5 or s in exclude: continue
        for r in v:
            acc[(img, adj, v[0]["adj_type"], v[0]["img_type"], int(r["scale_updated"]))].append(int(r["response2"]))
    return {k: sum(x) / len(x) for k, x in acc.items()}
for label, ex in (("all participants", set()), ("without the 23", top)):
    m = means(ex)
    byset = collections.defaultdict(dict)
    for (img, adj, cls, typ, pos), val in m.items():
        byset[(img, typ)].setdefault((adj, cls), {})[pos] = val
    sums = collections.defaultdict(lambda: collections.defaultdict(list))
    for (img, typ), d in byset.items():
        mx = [a for a in d if a[1] == "Maximum"]; mn = [a for a in d if a[1] == "Minimum"]
        if len(mx) != 1 or len(mn) != 1: continue
        for k in range(1, 6):     # max orientation position k = min orientation position 6-k
            if k in d[mx[0]] and (6 - k) in d[mn[0]]:
                sums[typ][k].append(d[mx[0]][k] + d[mn[0]][6 - k])
    print(label)
    for typ in ("shape", "artifact"):
        print(f"  {typ:8s} pairs={len(sums[typ][1])}: " + " ".join(f"{sum(sums[typ][k])/len(sums[typ][k]):.2f}" for k in range(1, 6)))
