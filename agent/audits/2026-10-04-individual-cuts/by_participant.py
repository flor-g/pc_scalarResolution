"""Is the minimum class's second mode (cut at 5) a split between participants or within them?"""
import csv, collections
from pathlib import Path
HERE = Path(__file__).parent
R = list(csv.DictReader(open(HERE / "Expt2.adjTVJ.csv")))
cell = collections.defaultdict(list)
for r in R:
    cell[(r["subj"], r["img_set"], r["adj"])].append(r)
cuts = collections.defaultdict(lambda: collections.defaultdict(list))   # subj -> cls -> cuts
typ = {}
for (s, _, _), v in cell.items():
    if len(v) != 5: continue
    y = [dict((int(r["scale_updated"]), int(r["response2"])) for r in v)[i] for i in range(1, 6)]
    if sum(y) == 0: c = 6
    else:
        k = y.index(1) + 1; c = k if all(y[k - 1:]) else "X"
    cuts[s][v[0]["adj_type"]].append(c); typ[s] = v[0]["img_type"]
print("Per participant: minimum items with cut 5 / minimum items with an interval response")
dist = collections.defaultdict(collections.Counter)
rows = []
for s, d in cuts.items():
    m = [c for c in d["Minimum"] if c != "X"]
    if not m: continue
    f5 = sum(c == 5 for c in m) / len(m)
    rel = [c for c in d["Relative"] if c != "X"]
    rows.append((typ[s], f5, len(m), sum(c == 5 for c in rel) / len(rel) if rel else None,
                 sum(c == 2 for c in m) / len(m)))
    dist[typ[s]][round(f5, 1)] += 1
for t in sorted(dist):
    print(" ", t, "share of a participant's minimum items cut at 5 -> number of participants:",
          dict(sorted(dist[t].items())))
print("\nRelative items cut at 5, by whether the participant cuts minimum items at 5 on at least half of them:")
for t in ("shape", "artifact"):
    hi = [r[3] for r in rows if r[0] == t and r[1] >= 0.5 and r[3] is not None]
    lo = [r[3] for r in rows if r[0] == t and r[1] < 0.5 and r[3] is not None]
    print(f"  {t:8s} min-at-5 participants n={len(hi)}: mean share of relative cut at 5 = {sum(hi)/len(hi):.2f};"
          f"  others n={len(lo)}: {sum(lo)/len(lo):.2f}")
print("\nShare of minimum-class cut-5 responses given by participants who cut at 5 on at least half their minimum items:")
for t in ("shape", "artifact"):
    tot5 = sum(r[1] * r[2] for r in rows if r[0] == t)
    hi5 = sum(r[1] * r[2] for r in rows if r[0] == t and r[1] >= 0.5)
    print(f"  {t:8s} {hi5:.0f}/{tot5:.0f} = {hi5/tot5:.2f}")
