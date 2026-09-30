# Antonym flip in Xiang, Kennedy, Xu & Leffel (2022), from the data alone; no model.
# revision 2 §16.9. Reads data/xiang_2022/xiang_items.csv (prior = Exp 1, tvj = Exp 2,
# posterior = Exp 3, each in the adjective's own orientation). Run from the project root:
#   python3 agent/audits/2026-09-30-antonym-flip/flip.py
# 1. whether a minimum item's prior is its maximum antonym's, reversed (same images);
# 2. truth-value complementarity: TVJ_max(k) + TVJ_min(6-k), against full/empty as a control;
# 3. the empirical literal listener, prior x own TVJ normalized, against the posterior;
# 4. the same built from the antonym's TVJ through the flip, 1 - TVJ_antonym(6-k).
import csv, collections, numpy as np
rows=list(csv.DictReader(open('data/xiang_2022/xiang_items.csv')))
it=collections.defaultdict(dict)
for r in rows:
    k=(r['img_set'],r['img_type'],r['adj'],r['cls'])
    f=lambda x: float(x) if x!='' else np.nan
    it[k][int(r['pos'])]=(f(r['prior']),f(r['posterior']),f(r['tvj']),int(r['n_post']) if r['n_post'] else 0)
def arr(k,j): return np.array([it[k][p][j] for p in range(1,6)])
pairs=collections.defaultdict(list)
for k in it:
    if k[3]!='relative': pairs[(k[0],k[1])].append(k)
mm=[];ff=[]
for s,v in pairs.items():
    mx=[k for k in v if k[3]=='absolute_max']; mn=[k for k in v if k[3]=='absolute_min']
    if len(mn)==1 and len(mx)==1: mm.append((mx[0],mn[0]))
    elif len(mn)==0 and len(mx)==2: ff.append(tuple(sorted(mx,key=lambda k:k[2])))
print("antonym pairs max-min on shared images:",len(mm),"; max-max (full/empty):",len(ff))
# 1. prior mirror
d=[np.abs(arr(a,0)-arr(b,0)[::-1]).max() for a,b in mm]
print("prior mirror max|prior_max(k)-prior_min(6-k)| over max-min pairs: median %.3f max %.3f"%(np.median(d),max(d)))
# 2. TVJ complementarity
def comp(pairs_):
    S=np.array([arr(a,2)+arr(b,2)[::-1] for a,b in pairs_])   # tvj_a(k)+tvj_b(6-k), in a's orientation
    return S
for name,P in (("max+min (straight vs bent, reflected)",mm),("full+empty (reflected)",ff)):
    for t in ("shape","artifact"):
        S=comp([p for p in P if p[0][1]==t])
        if len(S)==0: continue
        print(f"{name:40s} {t:8s} n={len(S):2d}  mean TVJ_a(k)+TVJ_b(6-k) by position of a: "+" ".join("%.2f"%x for x in np.nanmean(S,0)))
# 3. empirical literal listener: prior x own TVJ, vs posterior
def r2(p,q):
    m=~np.isnan(q); p=p[m]; q=q[m]
    return np.corrcoef(p,q)[0,1]**2
def L0(prior,truth):
    w=prior*truth; return w/w.sum()
for cls in ("absolute_max","absolute_min"):
    for t in ("shape","artifact","both"):
        ks=[k for k in it if k[3]==cls and (t=="both" or k[1]==t)]
        ks=[k for k in ks if not np.all(np.isnan(arr(k,1))) and np.nansum(arr(k,1))>0]
        P=np.concatenate([L0(arr(k,0),arr(k,2)) for k in ks]); O=np.concatenate([arr(k,1) for k in ks])
        pr=np.concatenate([arr(k,0) for k in ks])
        mp=np.mean([np.sum(np.arange(1,6)*L0(arr(k,0),arr(k,2))) for k in ks]); mo=np.mean([np.nansum(np.arange(1,6)*arr(k,1)) for k in ks]); mpr=np.mean([np.sum(np.arange(1,6)*arr(k,0)) for k in ks])
        print(f"L0_emp = prior x own TVJ   {cls:13s} {t:8s} items={len(ks):2d}  R2 vs posterior {r2(P,O):.3f}   mean pos: prior {mpr:.2f}  L0_emp {mp:.2f}  data {mo:.2f}")
# 4. min class built from the max antonym's TVJ through the flip
for t in ("shape","artifact","both"):
    sel=[(a,b) for a,b in mm if (t=="both" or a[1]==t) and np.nansum(arr(b,1))>0]
    P1=np.concatenate([L0(arr(b,0),arr(b,2)) for a,b in sel])
    P2=np.concatenate([L0(arr(b,0),1-arr(a,2)[::-1]) for a,b in sel])
    O=np.concatenate([arr(b,1) for a,b in sel])
    Q1=np.concatenate([L0(arr(a,0),arr(a,2)) for a,b in sel]); Q2=np.concatenate([L0(arr(a,0),1-arr(b,2)[::-1]) for a,b in sel]); Oa=np.concatenate([arr(a,1) for a,b in sel])
    print(f"{t:8s} pairs={len(sel):2d}  min posterior: R2 own-TVJ L0 {r2(P1,O):.3f} | flipped max-TVJ L0 {r2(P2,O):.3f}     max posterior: own-TVJ L0 {r2(Q1,Oa):.3f} | flipped min-TVJ L0 {r2(Q2,Oa):.3f}")
# 5. the control pairs by adjective: full and empty are both maximum-standard, on reversed orientations
for adj in ("full","empty","straight","closed","plain","smooth","bent","curved","open","striped","spotted","bumpy"):
    ks=[k for k in it if k[2]==adj and np.nansum(arr(k,1))>0]
    P=np.concatenate([L0(arr(k,0),arr(k,2)) for k in ks]); O=np.concatenate([arr(k,1) for k in ks])
    mp=np.mean([np.sum(np.arange(1,6)*L0(arr(k,0),arr(k,2))) for k in ks]); mo=np.mean([np.nansum(np.arange(1,6)*arr(k,1)) for k in ks]); mpr=np.mean([np.sum(np.arange(1,6)*arr(k,0)) for k in ks])
    print(f"by adjective {adj:9s} items={len(ks):2d}  R2 L0_emp vs posterior {r2(P,O):.3f}   mean pos: prior {mpr:.2f}  L0_emp {mp:.2f}  data {mo:.2f}")
