"""Baseline RSA (outline §1.2) with the inventory <no, some, all>, equal costs, on n = 10 counts.

Checks three analytic statements for every prior and speaker optimality tried:
  (1) L1(all | some) < L0(all | some): the mass on the all-state always falls.
  (2) Among the states 1..n-1, L1(. | some) is proportional to the prior: the interior is not reshaped.
  (3) The mode of L1(. | some) never lies above the mode of L0(. | some).
Analytic reason: at every state 1..n-1 only "some" is true, so S1(some | k) = 1 there, and
S1(some | n) = L0(n|some)^a / (L0(n|some)^a + 1) < 1.
"""
import math, itertools

n = 10
def beta_binned(a, b):
    # mass of Beta(a, b) in the Voronoi cell of each count k/n, by midpoint quadrature
    edges = [0.0] + [(k + 0.5) / n for k in range(n)] + [1.0]
    out = []
    for k in range(n + 1):
        lo, hi = edges[k], edges[k + 1]; m = 2000; tot = 0.0
        for i in range(m):
            x = lo + (i + 0.5) * (hi - lo) / m
            tot += x ** (a - 1) * (1 - x) ** (b - 1)
        out.append(tot * (hi - lo) / m)
    z = sum(out); return [x / z for x in out]

truth = {"no": lambda k: k == 0, "some": lambda k: k >= 1, "all": lambda k: k == n}
def L0(u, P):
    w = [P[k] if truth[u](k) else 0.0 for k in range(n + 1)]; z = sum(w); return [x / z for x in w]
def S1(k, P, a):
    # in logs, so that a very small L0 raised to a large power does not underflow
    logs = {u: a * math.log(L0(u, P)[k]) for u in truth if truth[u](k) and L0(u, P)[k] > 0}
    top = max(logs.values()); z = sum(math.exp(v - top) for v in logs.values())
    return {u: (math.exp(logs[u] - top) / z if u in logs else 0.0) for u in truth}
def L1(u, P, a):
    w = [P[k] * S1(k, P, a)[u] if P[k] > 0 else 0.0 for k in range(n + 1)]; z = sum(w); return [x / z for x in w]

priors = {"Beta(1,1)": (1, 1), "Beta(1,3)": (1, 3), "Beta(3,1)": (3, 1), "Beta(8,1)": (8, 1), "Beta(64,1)": (64, 1)}
print(f"{'prior':<11}{'a_rsa':>6}{'L0(all|some)':>14}{'L1(all|some)':>14}{'L1-L0':>10}{'mode L0':>9}{'mode L1':>9}{'interior ratio spread':>24}")
worst = (0.0, None)
for (name, (a, b)), ar in itertools.product(priors.items(), (0.5, 1.0, 3.0, 10.0)):
    P = beta_binned(a, b); l0 = L0("some", P); l1 = L1("some", P, ar)
    ratios = [l1[k] / P[k] for k in range(1, n)]
    spread = max(ratios) / min(ratios) - 1.0
    m0 = max(range(n + 1), key=lambda k: l0[k]); m1 = max(range(n + 1), key=lambda k: l1[k])
    assert l1[n] < l0[n] and m1 <= m0 and spread < 1e-9
    print(f"{name:<11}{ar:>6}{l0[n]:>14.4f}{l1[n]:>14.4f}{l1[n]-l0[n]:>+10.4f}{m0:>9}{m1:>9}{spread:>24.1e}")
print("\nAll three statements hold in every row.")
