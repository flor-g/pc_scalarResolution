# Loads Code Cell 1 of main.ipynb (cell index 5) unmodified and uses its closed form
# (Eqs. 15-16, B2). The notebook is not executed. Run from the project root:
#   .venv/bin/python agent/audits/2026-09-30-h1-domain-z/plane.py
import json as _json
_nb = _json.load(open("main.ipynb"))
_CELL1 = "".join(_nb["cells"][5]["source"])
import sys, io, contextlib, torch
g = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(_CELL1, 'cell1', 'exec'), g)
Net = g['LexicalPredictiveCodingNetwork']; beta = g['beta_world_prior']; excl = g['exclusion_indicator']
alphas = [2.0 ** i for i in range(11)]; lams = [2.0 ** i for i in range(1, 12)]
for Z, K in [(5, 84), (6, 101), (6, 201), (6, 401), (7, 118), (8, 134), (10, 168)]:
    dom = ok = litin = moved = 0; fails = []
    for a in alphas:
        for l in lams:
            net = Net(num_nodes=K, grid_half_width=float(Z), base_prior=beta(a, 1.0), lexical_strength=l)
            z = net.zeta; tl = net.theta_L
            b = net.read_out(net.closed_form_fixed_point("no")[0])
            leak = float((net.weights * b * excl("no", z, tl)).sum())
            if leak >= 0.5:
                continue
            dom += 1
            phi = net.closed_form_fixed_point("some")[0]
            out = float(z[int(torch.argmax(phi))]) < tl
            lit_in = float(z[int(torch.argmax(net.literal_fixed_point("some")))]) >= tl
            litin += lit_in; moved += (lit_in and out); ok += out
            if not out:
                fails.append((int(a), int(l)))
    f = fails if len(fails) <= 12 else f"{len(fails)} cells, e.g. {fails[:8]}"
    print(f"Z={Z:>2} K={K:>3}: domain {dom:>3}; mode outside in {ok:>3}; literal mode inside in {litin:>2}, moved out in {moved:>2}; failures {f}", flush=True)
