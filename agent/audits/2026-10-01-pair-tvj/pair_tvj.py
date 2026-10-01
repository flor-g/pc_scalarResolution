"""Audit 2026-10-01: mean truth-value judgements (Experiment 2) for two antonym pairs, by position.

Class (e) under agent.md Sec. 3.3: nothing here is quoted in the paper. It answers a question raised in
revision 2 §17.22: whether closed/open and full/empty partition the five positions.

Run from the repository root:
    .venv/bin/python agent/audits/2026-10-01-pair-tvj/pair_tvj.py

Data: data/xiang_2022/xiang_items.csv (Xiang et al., 2022; see that directory's README). Positions are
stored in each adjective's own orientation; the second adjective of a pair is read in the first's.
"""
import collections
import csv

rows = list(csv.DictReader(open("data/xiang_2022/xiang_items.csv")))
for first, second in (("closed", "open"), ("full", "empty")):
    for img in ("shape", "artifact"):
        a, b = collections.defaultdict(list), collections.defaultdict(list)
        for r in rows:
            if r["img_type"] != img:
                continue
            if r["adj"] == first:
                a[int(r["pos"])].append(float(r["tvj"]))
            if r["adj"] == second:
                b[6 - int(r["pos"])].append(float(r["tvj"]))
        mean = lambda d, k: sum(d[k]) / len(d[k])
        print(f"{first} + {second}, {img}: {len(a[1])} and {len(b[1])} items; positions 1..5 in {first}'s orientation")
        print(f"   {first:<7}" + "".join(f"{mean(a, k):6.2f}" for k in range(1, 6)))
        print(f"   {second:<7}" + "".join(f"{mean(b, k):6.2f}" for k in range(1, 6)))
        print(f"   {'sum':<7}" + "".join(f"{mean(a, k) + mean(b, k):6.2f}" for k in range(1, 6)))
