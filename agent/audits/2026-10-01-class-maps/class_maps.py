"""Audit 2026-10-01: which truth-region forms fit each adjective class in Xiang et al. (2022).

Class (e) under agent.md Sec. 3.3: nothing here is quoted in the paper. It answers the question of
revision 2 §17.34: which class-to-form maps are available, and which fit.

A form is an interval [a, b] of the five scale positions, in the adjective's own orientation. There
are 15. Each is scored against the data alone, with no model:
  (1) Experiment 2: the mean squared distance between the form's indicator and the mean truth
      judgement, over item x position rows;
  (2) Experiment 3: R^2 (squared Pearson, as Code Cell F computes it) between the measured posterior
      and a literal listener built from the form, the elicited prior times the indicator, normalized.

Run from the repository root:
    .venv/bin/python agent/audits/2026-10-01-class-maps/class_maps.py
"""
import collections
import csv

rows = list(csv.DictReader(open("data/xiang_2022/xiang_items.csv")))
items = collections.OrderedDict()
for r in rows:
    k = (r["adj"], r["img_set"], r["img_type"], r["cls"])
    it = items.setdefault(k, {"prior": [0.0] * 5, "post": [None] * 5, "tvj": [None] * 5})
    p = int(r["pos"]) - 1
    it["prior"][p] = float(r["prior"])
    it["post"][p] = float(r["posterior"]) if r["posterior"] != "" else None
    it["tvj"][p] = float(r["tvj"]) if r["tvj"] != "" else None

CLASSES = ("absolute_max", "absolute_min", "relative")
IMGS = ("shape", "artifact")
FORMS = [(a, b) for a in range(1, 6) for b in range(a, 6)]


def r_squared(pred, obs):
    n = len(pred)
    mx, my = sum(pred) / n, sum(obs) / n
    sxy = sum((a - mx) * (b - my) for a, b in zip(pred, obs))
    sxx = sum((a - mx) ** 2 for a in pred)
    syy = sum((b - my) ** 2 for b in obs)
    return sxy * sxy / (sxx * syy) if sxx > 0 and syy > 0 else float("nan")


def name(form):
    a, b = form
    if (a, b) == (5, 5):
        return "all"
    if (a, b) == (2, 5):
        return "some (lexical); cut just above zero"
    if (a, b) == (1, 5):
        return "no cut"
    if (a, b) == (1, 1):
        return "no"
    if b == 5:
        return "cut in the interior, kept to the top" + (" (most-like)" if a in (3, 4) else "")
    if a == 2:
        return "some, with an upper cut (some but not all)"
    if a == 1:
        return "zero cell kept, with an upper cut"
    return "interior band"


def members(cls, img):
    return [it for k, it in items.items() if k[3] == cls and k[2] == img]


def judged(ms):
    """The items with Experiment 2 judgements (one image set, curved_greenline, has none)."""
    return [it for it in ms if None not in it["tvj"]]


def mean(xs):
    return sum(xs) / len(xs)


print("=" * 100)
print("1. MEAN PROFILES, positions 1..5 in each adjective's own orientation")
print("=" * 100)
for cls in CLASSES:
    for img in IMGS:
        ms = members(cls, img)
        tv = [mean([it["tvj"][p] for it in judged(ms)]) for p in range(5)]
        po = [mean([it["post"][p] or 0.0 for it in ms]) for p in range(5)]
        pr = [mean([it["prior"][p] for it in ms]) for p in range(5)]
        print(f"{cls:<13}{img:<9}{len(ms):>3} items, {len(judged(ms))} with truth judgements")
        print("    truth judgement " + "".join(f"{x:7.2f}" for x in tv))
        print("    posterior       " + "".join(f"{x:7.2f}" for x in po))
        print("    prior           " + "".join(f"{x:7.2f}" for x in pr))
        inc = [tv[0]] + [tv[p] - tv[p - 1] for p in range(1, 5)]
        print("    increments of the truth judgement (the share of judgements whose cut lies just below"
              " each position)")
        print("                    " + "".join(f"{x:7.2f}" for x in inc) + f"   never true {1 - tv[4]:.2f}")

print()
print("=" * 100)
print("2. THE 15 INTERVAL FORMS, per class and image type. tvj: mean squared distance to the mean truth")
print("   judgement (lower is better). L0: R^2 of prior x form against Experiment 3 (higher is better).")
print("=" * 100)
for cls in CLASSES:
    for img in IMGS:
        ms = members(cls, img)
        scored = []
        for a, b in FORMS:
            ind = [1.0 if a <= p + 1 <= b else 0.0 for p in range(5)]
            d = mean([(it["tvj"][p] - ind[p]) ** 2 for it in judged(ms) for p in range(5)])
            pred, obs = [], []
            for it in ms:
                w = [it["prior"][p] * ind[p] for p in range(5)]
                tot = sum(w)
                for p in range(5):
                    if it["post"][p] is not None:
                        pred.append(w[p] / tot)
                        obs.append(it["post"][p])
            scored.append(((a, b), d, r_squared(pred, obs)))
        print(f"\n{cls}, {img}")
        print("   by truth judgement:")
        for f, d, r in sorted(scored, key=lambda x: x[1])[:4]:
            print(f"      [{f[0]},{f[1]}]  tvj {d:.3f}   L0 {r:.3f}   {name(f)}")
        print("   by posterior:")
        for f, d, r in sorted(scored, key=lambda x: -x[2])[:4]:
            print(f"      [{f[0]},{f[1]}]  tvj {d:.3f}   L0 {r:.3f}   {name(f)}")
        named = [(5, 5), (2, 5), (3, 5), (4, 5), (2, 4), (1, 1)]
        print("   named forms: " + "   ".join(
            f"[{f[0]},{f[1]}] tvj {d:.3f} L0 {r:.3f}" for f, d, r in scored if f in named))

print()
print("=" * 100)
print("3. THE EMPIRICAL LITERAL LISTENER (prior x mean truth judgement, as block F.13 builds it),")
print("   for all three classes. F.13 prints the two absolute classes; the relative class is new here.")
print("=" * 100)
for cls in CLASSES:
    for img in IMGS:
        pred, obs = [], []
        for it in judged(members(cls, img)):
            w = [it["prior"][p] * it["tvj"][p] for p in range(5)]
            tot = sum(w)
            for p in range(5):
                if it["post"][p] is not None:
                    pred.append(w[p] / tot)
                    obs.append(it["post"][p])
        print(f"   {cls:<13}{img:<9} R^2 {r_squared(pred, obs):.3f}")

print()
print("=" * 100)
print("4. BY ADJECTIVE: the best interval form by truth judgement, and the mean truth judgement.")
print("=" * 100)
by_adj = collections.OrderedDict()
for k, it in items.items():
    by_adj.setdefault((k[3], k[0]), []).append(it)
for (cls, adj), ms in sorted(by_adj.items()):
    ms = judged(ms)
    tv = [mean([it["tvj"][p] for it in ms]) for p in range(5)]
    best = min(FORMS, key=lambda f: mean([(it["tvj"][p] - (1.0 if f[0] <= p + 1 <= f[1] else 0.0)) ** 2
                                          for it in ms for p in range(5)]))
    print(f"   {cls:<13}{adj:<9}" + "".join(f"{x:6.2f}" for x in tv) + f"   best [{best[0]},{best[1]}]")
