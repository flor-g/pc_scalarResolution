# Loads Code Cell 1 of main.ipynb (cell index 5) unmodified and uses its closed form
# (Eqs. 15-16, B2). The notebook is not executed. Run from the project root:
#   .venv/bin/python agent/audits/2026-09-30-h1-domain-z/check.py
import json as _json
_nb = _json.load(open("main.ipynb"))
_CELL1 = "".join(_nb["cells"][5]["source"])
import math, torch, sys, io, contextlib
src=_CELL1
g={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(src,'cell1','exec'),g)
Net=g['LexicalPredictiveCodingNetwork']; beta=g['beta_world_prior']; excl=g['exclusion_indicator']
def run(alpha,lam,Z=6.0,K=101):
    net=Net(num_nodes=K,grid_half_width=Z,base_prior=beta(alpha,1.0),lexical_strength=lam)
    phi,_=net.closed_form_fixed_point("some")
    z=net.zeta; tl=net.theta_L
    k=int(torch.argmax(phi)); zk=float(z[k])
    inside=z>=tl
    gap=float(phi[~inside].max()-phi[inside].max())   # >0: mode outside the cell
    k0=int(torch.argmax(net.base_log_prior))
    q=net.read_out(phi); mass_all=float((net.weights*q*inside).sum())
    leaks={}
    for y in ("no","all"):
        b=net.read_out(net.closed_form_fixed_point(y)[0])
        leaks[y]=float((net.weights*b*excl(y,z,tl)).sum())
    s=lambda x: float(torch.sigmoid(torch.tensor(x)))
    return dict(theta=net.theta_u,mode_s=s(zk),steps_below_theta=(tl-zk)/float(z[1]-z[0]),ell0_mode_s=s(float(z[k0])),
                mode_pos=zk<tl,gap=gap,mass_all=mass_all,leak_no=leaks["no"],leak_all=leaks["all"])
print(f"{'alpha':>5} {'Lam':>5} {'Z':>4} {'K':>4} {'theta_u*':>10} {'ell0 mode s':>11} {'mode s':>7} {'mode pos':>8} {'gap out-in':>10} {'P(all|some)':>11} {'leak no':>8} {'leak all':>8}")
cases=[(256,2048,6,101),(256,2048,6,201),(256,2048,6,401),(256,2048,6,801),
       (256,2048,5,84),(256,2048,7,118),(256,2048,8,134),(256,2048,10,168),(256,2048,12,201),
       (256,4096,6,101),(256,8192,6,101),
       (128,1024,6,101),(128,2048,6,101),(128,1024,6,801),(128,1024,8,134),(128,1024,10,168)]
for a,l,Z,K in cases:
    r=run(a,l,Z,K)
    print(f"{a:>5} {l:>5} {Z:>4} {K:>4} {r['theta']:>10.2f} {r['ell0_mode_s']:>11.4f} {r['mode_s']:>7.4f} {str(r['mode_pos']):>8} {r['gap']:>+10.4f} {r['mass_all']:>11.4f} {r['leak_no']:>8.4f} {r['leak_all']:>8.4f}")
