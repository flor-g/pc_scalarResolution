"""Rebuild the Xiang et al. (2022) item aggregate from the authors' four OSF files.

    .venv/bin/python agent/audits/2026-12-01-xiang-rebuild/rebuild_xiang_items.py SOURCES_DIR
        [--out PATH] [--underscore-join] [--compare CSV]

SOURCES_DIR holds the four files the README of this folder names, downloaded from
https://osf.io/nr6a4/. The output defaults to `xiang_items.rebuilt.csv` beside this script; the
script refuses to write to `data/xiang_2022/xiang_items.csv`, which is replaced only by hand.

The derivation is the one `data/xiang_2022/README.md` documents: the Experiment 1 prior in the
adjective's own orientation, zero cells smoothed by +1e-5 taken off the largest cell and the five
renormalized; Experiment 3 and Experiment 2 averaged per adjective, image set and `scale_updated`,
with `n_post` and `n_tvj` counting responses. Experiments 2 and 3 spell one image set
`curved-greenline` where Experiment 1 spells it `curved_greenline`; the names are joined with `-`
read as `_` (finding F1 of `agent/2026-12-01-draft2-and-figures.md`). `--underscore-join` joins
on the names as spelled, which reproduces the file shipped before 2026-12-01.
"""
import argparse
import csv
import hashlib
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PROTECTED = os.path.join(ROOT, "data", "xiang_2022", "xiang_items.csv")
SOURCES = ("expt1.priors.adjsplitted.byitem.csv", "adj_info.csv",
           "adj.posterior.judgment.results.csv", "Expt2.adjTVJ.csv")
FIELDS = ["adj", "img_set", "img_type", "cls", "pos", "prior", "posterior", "n_post", "tvj", "n_tvj"]


def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def smooth(p):
    p = dict(p)
    top = max(p, key=p.get)
    for i in p:
        if p[i] == 0:
            p[i] += 1e-5
            p[top] -= 1e-5
    s = sum(p.values())
    return {i: v / s for i, v in p.items()}


def aggregate(path, value_col, norm):
    acc = defaultdict(list)
    for r in read(path):
        acc[(r["adj"], norm(r["img_set"]), int(r["scale_updated"]))].append(float(r[value_col]))
    return {k: (sum(v) / len(v), len(v)) for k, v in acc.items()}


def build(src, underscore_join):
    norm = (lambda s: s) if underscore_join else (lambda s: s.replace("-", "_"))
    cls = {r["adj"]: r["adj_subtype"] for r in read(os.path.join(src, SOURCES[1]))}
    prior, img_type = defaultdict(dict), {}
    for r in read(os.path.join(src, SOURCES[0])):
        key = (r["adjs"], r["img_set"])
        prior[key][int(r["scale_pos"])] = float(r["A.prior"])
        img_type[key] = r["img_type"]
    post = aggregate(os.path.join(src, SOURCES[2]), "prop", norm)
    tvj = aggregate(os.path.join(src, SOURCES[3]), "response2", norm)
    out = []
    for adj, img_set in sorted(prior):
        p = smooth(prior[(adj, img_set)])
        for pos in range(1, 6):
            pm, pn = post.get((adj, img_set, pos), (None, None))
            tm, tn = tvj.get((adj, img_set, pos), (None, None))
            out.append([adj, img_set, img_type[(adj, img_set)], cls[adj], pos, f"{p[pos]:.6f}",
                        "" if pm is None else f"{pm:.6f}", "" if pn is None else pn,
                        "" if tm is None else f"{tm:.6f}", "" if tn is None else tn])
    return out


def compare(a_path, b_path):
    a, b = read(a_path), read(b_path)
    assert len(a) == len(b), (len(a), len(b))
    diff = []
    for ra, rb in zip(a, b):
        assert (ra["adj"], ra["img_set"], ra["pos"]) == (rb["adj"], rb["img_set"], rb["pos"])
        for c in FIELDS:
            x, y = ra[c], rb[c]
            try:
                same = abs(float(x) - float(y)) <= 1e-5
            except ValueError:
                same = x == y
            if not same:
                diff.append((ra["adj"], ra["img_set"], ra["pos"], c, x, y))
    return len(a), diff


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sources")
    ap.add_argument("--out", default=os.path.join(HERE, "xiang_items.rebuilt.csv"))
    ap.add_argument("--underscore-join", action="store_true")
    ap.add_argument("--compare", default=None, help="an item file to compare the output against")
    args = ap.parse_args()
    if os.path.abspath(args.out) == PROTECTED:
        sys.exit(f"refusing to write {PROTECTED}; write elsewhere and replace it by hand")
    for name in SOURCES:
        print(f"source  {sha256(os.path.join(args.sources, name))}  {name}")
    rows = build(args.sources, args.underscore_join)
    with open(args.out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n")  # CRLF, as the file shipped on 2026-09-17
        w.writerow(FIELDS)
        w.writerows(rows)
    blank = sum(1 for r in rows if r[6] == "")
    print(f"join    {'as spelled' if args.underscore_join else '- read as _'}")
    print(f"output  {sha256(args.out)}  {os.path.basename(args.out)}: {len(rows)} rows, "
          f"{blank} absent Experiment 3 cells")
    if args.compare:
        n, diff = compare(args.compare, args.out)
        print(f"compare {os.path.relpath(args.compare, ROOT)}: {n} rows, {len(diff)} differing cells")
        for d in diff:
            print("   ", *d, sep="  ")


if __name__ == "__main__":
    main()
