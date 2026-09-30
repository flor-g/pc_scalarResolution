# Degen, Tessler & Goodman (2015): do their two prior-elicitation tasks agree item by item?
# revision 2 §16.19. Reads the smoothed priors from github.com/thegricean/wonky_worlds (master,
# commit 827ba46) at run time; nothing is vendored. States s0..s15, the count of 15 objects.
# give-a-number (gan) is the prior the paper reports and fits; four-step is in the repository only.
import csv, io, statistics as st, urllib.request
B = "https://raw.githubusercontent.com/thegricean/wonky_worlds/827ba46f58f18a62d67bbf8c05835bfe590a7b8c/data/"
def load(f):
    t = urllib.request.urlopen(B + f, timeout=30).read().decode()
    return {r['Item']: [float(r[str(k)]) for k in range(16)] for r in csv.DictReader(io.StringIO(t))}
g, f = load('priors_gan_smoothed.csv'), load('priors_fourstep_smoothed.csv')
items = sorted(set(g) & set(f))
E = lambda p: sum(k * x for k, x in enumerate(p)) / sum(p)
print("items: gan %d, four-step %d, common %d" % (len(g), len(f), len(items)))
dE = [abs(E(g[i]) - E(f[i])) for i in items]
print("expected count: mean gan %.2f, four-step %.2f; |difference| median %.2f, max %.2f (of 15)"
      % (st.mean(E(g[i]) for i in items), st.mean(E(f[i]) for i in items), st.median(dE), max(dE)))
print("P(all 15): gan median %.3f max %.3f; four-step median %.3f max %.3f"
      % (st.median(g[i][15] for i in items), max(g[i][15] for i in items),
         st.median(f[i][15] for i in items), max(f[i][15] for i in items)))
print("items with P(all 15) > 0.5: gan %d, four-step %d"
      % (sum(g[i][15] > 0.5 for i in items), sum(f[i][15] > 0.5 for i in items)))
