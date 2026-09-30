# What partition R1 (revision 2 §16.15, Q64) does to Appendix F's results at n = 4.
# Loads Code Cell 1 and Code Cell F of main.ipynb unmodified (cell indices 5 and 23), without the
# final `appendix_f_report()` call; the notebook is not executed. Run from the project root:
#   .venv/bin/python agent/audits/2026-09-30-r1-partition/r1.py
#
# Two partitions of the five positions, each in the adjective's own orientation:
#   present  the five Voronoi cells of n = 4 for both classes: [0,1/8], three of width 1/4, [7/8,1]
#   R1       the degree-zero endpoint image takes its endpoint count's Voronoi cell at n = 4, and
#            the other four cells are of equal width over the rest of the scale:
#              maximum class (endpoint at position 5): [0,7/32), ..., [21/32,7/8), [7/8,1]
#              minimum class (endpoint at position 1): [0,1/8], (1/8,11/32], ..., (25/32,1]
# The partition carries both of its roles: the support of the elicited prior (constant in s on
# each cell, times the Jacobian) and the bins of the read-out. theta_L = log 7 is unchanged.
import json, io, math, contextlib, torch

_nb = json.load(open("main.ipynb"))
g = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile("".join(_nb["cells"][5]["source"]), "cell1", "exec"), g)
    g["evaluation_network"] = g["LexicalPredictiveCodingNetwork"]()
    src_f = "".join(_nb["cells"][23]["source"])
    assert src_f.rstrip().endswith("appendix_f_report()")
    exec(compile(src_f.rstrip()[: -len("appendix_f_report()")], "cellF", "exec"), g)

net0 = g["appendix_f_network"]; zeta = net0.zeta
entry_fields, fixed_point = g["entry_fields"], g["field_fixed_point"]
maximizer, r_squared = g["field_stationary_maximizer"], g["r_squared"]
SCORED, by_class, items = g["SCORED"], g["by_class"], g["xiang_items"]
ENTRY = g["ENTRY_OF_CLASS"]; CLASSES = g["CLASSES_F"]


def partition(s_edges):
    z = [-math.inf] + [math.log(x / (1 - x)) for x in s_edges[1:-1]] + [math.inf]
    masks = [(zeta > z[i]) & (zeta <= z[i + 1]) for i in range(5)]
    widths = [s_edges[i + 1] - s_edges[i] for i in range(5)]
    return masks, widths


PRESENT = partition([0, 1 / 8, 3 / 8, 5 / 8, 7 / 8, 1])
R1 = {"absolute_max": partition([0, 7 / 32, 7 / 16, 21 / 32, 7 / 8, 1]),
      "absolute_min": partition([0, 1 / 8, 11 / 32, 9 / 16, 25 / 32, 1])}
SCHEMES = {"present": {c: PRESENT for c in CLASSES}, "R1": R1}


def prior_from(cells, masks, widths):
    def log_density(z):
        s = torch.sigmoid(z); d = torch.zeros_like(z)
        for i, m in enumerate(masks):
            d[m] = cells[i] / widths[i]
        return torch.log(d) + torch.log(s) + torch.log1p(-s)
    return log_density


def profile(cls, cells, lam, level, scheme):
    masks, widths = SCHEMES[scheme][cls]
    net = net0.respawn(base_prior=prior_from(cells, masks, widths), lexical_strength=lam)
    phi_L, comp = entry_fields(net, ENTRY[cls])
    if level == "q_lit":
        phi = net.base_log_prior - phi_L
    elif level == "tempered":
        phi = fixed_point(net, phi_L, 0.0)
    else:
        phi = fixed_point(net, phi_L, maximizer(net, [phi_L, comp]))
    q = net.read_out(phi) * net.weights
    return [float(q[m].sum()) for m in masks]


def score(cls, lam, level, scheme, img=None):
    P, O = [], []
    for k in by_class(cls, img):
        it = items[k]; p = profile(cls, it["prior"], lam, level, scheme)
        for i in range(5):
            if it["observed"][i]:
                P.append(p[i]); O.append(it["data"][i])
    return r_squared(P, O)


def means(cls, img, lam, scheme):
    ks = by_class(cls, img); mp = lambda v: sum((i + 1) * x for i, x in enumerate(v))
    out = {"prior": sum(mp(items[k]["prior"]) for k in ks) / len(ks),
           "data": sum(mp(items[k]["data"]) for k in ks) / len(ks)}
    for lv in ("q_lit", "tempered", "model"):
        out[lv] = sum(mp(profile(cls, items[k]["prior"], lam, lv, scheme)) for k in ks) / len(ks)
    return out


FIT = {"absolute_max": 8.0, "absolute_min": 48.0}
for scheme in ("present", "R1"):
    print("=" * 96); print(f"PARTITION: {scheme}   (n = 4, theta_L = log 7, Lambda at the present fit: max 8, min 48)")
    print("  R^2 against Experiment 3        model   tempered   q_lit")
    for cls in CLASSES:
        print(f"    {cls:14s}               {score(cls, FIT[cls], 'model', scheme):>7.3f} {score(cls, FIT[cls], 'tempered', scheme):>9.3f} {score(cls, FIT[cls], 'q_lit', scheme):>7.3f}")
    print("  mean scale position            prior   q_lit  tempered  model    data   model-prior  q_lit-prior  data-prior")
    for cls in CLASSES:
        for img in ("shape", "artifact"):
            m = means(cls, img, FIT[cls], scheme)
            print(f"    {cls:14s} {img:9s}  {m['prior']:>6.2f} {m['q_lit']:>7.2f} {m['tempered']:>8.2f} {m['model']:>6.2f} {m['data']:>7.2f}"
                  f" {m['model']-m['prior']:>+12.2f} {m['q_lit']-m['prior']:>+12.2f} {m['data']-m['prior']:>+11.2f}")
    print("  Lambda scan (model R^2), the present ladder")
    lad = (2, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 256, 512, 2048)
    for cls in CLASSES:
        sc = [score(cls, float(l), "model", scheme) for l in lad]
        best = max(sc); band = [l for l, x in zip(lad, sc) if x >= best - 0.005]
        print(f"    {cls:14s} " + " ".join(f"{x:.3f}" for x in sc) + f"   best {best:.3f}, within 0.005: Lambda {band[0]}-{band[-1]}")
    print("  Lambda scan (q_lit R^2)")
    for cls in CLASSES:
        sc = [score(cls, float(l), "q_lit", scheme) for l in lad]
        best = max(sc); band = [l for l, x in zip(lad, sc) if x >= best - 0.005]
        print(f"    {cls:14s} " + " ".join(f"{x:.3f}" for x in sc) + f"   best {best:.3f}, within 0.005: Lambda {band[0]}-{band[-1]}")
