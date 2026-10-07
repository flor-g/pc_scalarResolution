"""The notebook's text cells aligned with the coined term "base world prior" (revision 2 §22.19).
Markdown cells only; no code cell and no output is touched. Dry by default; --write applies.
Rule: every reference to the architecture's p_0 reads "base world prior" or the symbol ell_0; no bare
"the prior" remains; other priors are named (Bayesian, elicited, terminating, Bogacz's, over v)."""
import sys, re, json, copy
import nbformat
P = "main.ipynb"
nb = nbformat.read(P, as_version=4); before = copy.deepcopy(nb)
LOG = []
def ws(s): return r"\s+".join(re.escape(w) for w in s.split(" "))
def sub(i, was, now, count=1):
    t = nb.cells[i].source; pat = ws(was); n = len(re.findall(pat, t))
    assert n == count, (i, was, n)
    nb.cells[i].source = re.sub(pat, lambda m: now, t); LOG.append((i, was, now))

# ---------------- cells where every use is the base world prior, bar named exceptions: Text cells 4, 4b, 6
for i in (6, 8, 12):
    if i == 12: sub(i, "**Prior concentration $\\alpha$.**", "**Concentration $\\alpha$ of the base world prior.**")
    if i == 12: sub(i, "exceeds the log-prior gap between the two", "exceeds the gap in $\\ell_0$ between the two")
    if i == 8: sub(i, "of its prior mass in the all-region", "of its mass in the all-region")
    if i == 12: sub(i, "is a world prior certain of the top state", "is a base world prior certain of the top state")
    if i == 8: sub(i, "the priors with the most prior mass on the all-region", "the base world priors with the most mass on the all-region")
    t = nb.cells[i].source; out = []; last = 0; n = 0
    for m in re.finditer(r"\b[Pp]riors?\b", t):
        pre = re.sub(r"\s+", " ", t[max(0, m.start() - 20): m.start()]); post = re.sub(r"\s+", " ", t[m.end(): m.end() + 14])
        if pre.endswith("base world ") or pre.endswith("terminating ") or (pre.endswith("keeps no ") and post.startswith(" of its own")):
            continue
        if re.search(r"base\s$", pre):
            k = t.rfind("base", 0, m.start()); out.append(t[last:k] + "base world " + m.group(0)); last = m.end(); n += 1; continue
        out.append(t[last:m.start()] + "base world " + m.group(0)); last = m.end(); n += 1
    nb.cells[i].source = "".join(out) + t[last:]; LOG.append((i, f"[{n} uses of 'prior']", "'base world prior'"))
E = [  # bare "the base world prior" in the sense of the log field -> ell_0
 (6, "the shift is relative to the base world prior and to the strength", "the shift is relative to $\\ell_0$ and to the strength"),
 (6, "its sign follows the base world prior:", "its sign follows $\\ell_0$:"),
 (6, "exactly where the base world prior most favours", "exactly where $\\ell_0$ most favours"),
 (6, "depends on the base world prior even where its sign does not", "depends on $\\ell_0$ even where its sign does not"),
 (6, "the sign follows the base world prior as well", "the sign follows $\\ell_0$ as well"),
 (6, "depends on the base world prior and on $\\Lambda$ together", "depends on $\\ell_0$ and on $\\Lambda$ together"),
 (6, "nearer the cell than the base world prior's.", "nearer the cell than the mode of $\\ell_0$."),
 (6, "the mass the entry and base world prior already assign", "the mass the entry and the base world prior already assign"),
 (8, "measure the base world prior overriding the entry", "measure $\\ell_0$ overriding the entry"),
 (8, "or the base world prior simply overrides the entry", "or $\\ell_0$ simply overrides the entry"),
 (8, "**The base world prior matters less at this $\\Lambda$.**", "**$\\ell_0$ matters less at this $\\Lambda$.**"),
 (12, "beaten outright by the base world prior", "beaten outright by $\\ell_0$"),
 (12, "still holds against the base world prior.", "still holds against $\\ell_0$."),
 (12, "So the diagonal is the base world prior gap and nothing else", "So the diagonal is the gap in $\\ell_0$ and nothing else"),
 (12, "reinforces the base world prior against the entry", "reinforces $\\ell_0$ against the entry"),
 (12, "dominated by the base world prior's tilt", "dominated by the tilt of $\\ell_0$"),
 (12, "pushes the base world prior harder against the entry", "pushes $\\ell_0$ harder against the entry"),
 (12, "there the base world prior has overridden every entry", "there $\\ell_0$ has overridden every entry"),
 (12, "says the base world prior has already beaten the entry", "says $\\ell_0$ has already beaten the entry"),
 (12, "the base world prior overrides the entry for *no*", "$\\ell_0$ overrides the entry for *no*"),
 # ---------------- the other text cells, one by one
 (0, "Part D's evaluations with every prior at", "Part D's evaluations with every base world prior at"),
 (0, "6. A context set and a prior as kernels", "6. A context set and a Bayesian prior as kernels"),
 (0, "10. The prior varied", "10. The base world prior varied"),
 (1, "a base prior over $s$", "a base world prior over $s$"), (1, "the base prior is sampled", "the base world prior is sampled"),
 (2, "controlling the prior over $s$.", "controlling the base world prior over $s$."),
 (2, "weighted by the reliabilities of the prior and of the input", "weighted by the reliabilities of the prior over $v$ and of the input"),
 (4, "every $\\mathrm{Beta}(\\alpha,\\beta)$ prior has its mode inside the scale", "every $\\mathrm{Beta}(\\alpha,\\beta)$ base world prior has its mode inside the scale"),
 (4, "Added to the prior's, it leaves", "Added to the log-density of the base world prior, it leaves"),
 (4, "holds the prior's mode (one at that mode", "holds the mode of the base world prior (one at that mode"),
 (4, "log of base-world-prior", "log of the base world prior"),
 (4, "| $\\mu_u$ | prior mean on $\\varphi_u$ |", "| $\\mu_u$ | mean of the terminating prior on $\\varphi_u$ |"),
 (4, "samples a base prior $p_0$", "samples a base world prior $p_0$"), (4, "one of the base priors Text cell 4", "one of the base world priors Text cell 4"),
 (4, "by placing the base-world-prior in $g_L$", "by placing the base world prior in $g_L$"),
 (4, "when the base-world-prior is subtracted", "when the base world prior is subtracted"),
 (4, "the belief at the base prior $\\ell_0$", "the belief at the base world prior $\\ell_0$"),
 (4, "under the Gaussian prior and $10^{8}$ under the flat one", "under the Gaussian base world prior and $10^{8}$ under the flat one"),
 (10, "Gaussian base prior,", "Gaussian base world prior,"), (10, "The base prior is grid-renormalized", "The base world prior is grid-renormalized"),
 (10, "sits some $21\\times$ below the prior it anchors,", "sits some $21\\times$ below $\\ell_0$ in norm,"),
 (10, "$1.33\\times$ the prior it anchors rather than a twenty-first of it", "$1.33\\times$ the norm of $\\ell_0$ rather than a twenty-first of it"),
 (14, "all four base priors,", "all four base world priors,"), (14, "Under the default $N(0,1)$ prior at", "Under the default $N(0,1)$ base world prior at"),
 (14, "under three of the priors at", "under three of the base world priors at"), (14, "under the flat prior at $\\Lambda=8$ it is not even bounded", "under the flat base world prior at $\\Lambda=8$ it is not even bounded"),
 (14, "Under the flat prior at $\\Lambda=512$ it crosses", "Under the flat base world prior at $\\Lambda=512$ it crosses"),
 (14, "(the four base priors at", "(the four base world priors at"), (14, "Text cell 4b's delta-like prior)", "Text cell 4b's delta-like base world prior)"),
 (14, "$\\mathrm{Beta}(1,\\beta)$ priors, which the evaluation does not use", "$\\mathrm{Beta}(1,\\beta)$ base world priors, which the evaluation does not use"),
 (14, "$\\mathrm{Beta}(1,256)$ priors give two local maxima", "$\\mathrm{Beta}(1,256)$ base world priors give two local maxima"),
 (16, "under a flat prior at", "under a flat base world prior at"), (16, "under the default prior,", "under the default base world prior,"),
 (16, "is the *default* prior's margin", "is the *default* base world prior's margin"), (16, "moves with the base prior and with $n$", "moves with the base world prior and with $n$"),
 (16, "Under the **flat** prior at", "Under the **flat** base world prior at"),
 (16, "trades fit against the prior cost", "trades fit against the cost of the terminating prior,"),
 (16, "a prior cost that $\\theta_u$ has something to trade", "a cost of the terminating prior that $\\theta_u$ has something to trade"),
 (16, "and the prior cost $\\lVert\\varphi_u-\\mu_u\\rVert^{2}$. For", "and the cost of the terminating prior, $\\lVert\\varphi_u-\\mu_u\\rVert^{2}$. For"),
 (16, "turns the prior cost into", "turns the cost of the terminating prior into"), (16, "as $c\\to0$ the prior cost falls", "as $c\\to0$ the cost of the terminating prior falls"),
 (18, "**Part D's priors at $\\Lambda=8$.**", "**Part D's base world priors at $\\Lambda=8$.**"), (18, "negative under all four priors,", "negative under all four base world priors,"),
 (18, "Under the Gaussian and flat priors the tempered", "Under the Gaussian and flat base world priors the tempered"), (18, "under Part D's four priors.", "under Part D's four base world priors."),
 (20, "the first says the residue is the prior alone,", "the first says the residue is $\\ell_0$ alone,"), (20, "Code Cell D repeats Part D's five priors under", "Code Cell D repeats Part D's five base world priors under"),
 (20, "6. A context set and a prior as kernels", "6. A context set and a Bayesian prior as kernels"),
 (20, "with the prior of the probabilistic accounts", "with the Bayesian prior of the probabilistic accounts"),
 (20, "**A many-to-one map.** Every prior determines a set,", "**A many-to-one map.** Every Bayesian prior determines a set,"),
 (20, "only the family of priors supported on it", "only the family of Bayesian priors supported on it"),
 (20, "coarsening of a prior, and a prior is a refinement of a context set by a measure. A uniform prior over $C$", "coarsening of a Bayesian prior, and a Bayesian prior is a refinement of a context set by a measure. A uniform Bayesian prior over $C$"),
 (20, "When the context set is the support of the prior,", "When the context set is the support of the Bayesian prior,"),
 (20, "The context set and the prior then exclude", "The context set and the Bayesian prior then exclude"),
 (20, "which the prior grades and the context set does not", "which the Bayesian prior grades and the context set does not"),
 (20, "and the prior as multiplication by its mass function", "and the Bayesian prior as multiplication by its mass function"),
 (22, "**Displacement from the prior, in the minimum class.**", "**Displacement from the elicited prior, in the minimum class.**"),
 (22, "**Its sign is a property of the prior alone.**", "**Its sign is a property of $\\ell_0$ alone.**"),
 (22, "**The sign follows the prior, and a mean over items does not report it.**", "**The sign follows $\\ell_0$, and a mean over items does not report it.**"),
 (22, "the minimum item's prior is the maximum item's reversed", "the minimum item's elicited prior is the maximum item's reversed"),
 (22, "10. The prior varied", "10. The base world prior varied"),
 (22, "It gives every item the same prior, mass", "It gives every item the same base world prior, mass"), (22, "Under this prior the items of a class", "Under this base world prior the items of a class"),
 (22, "under the uniform prior beside the elicited one", "under the uniform base world prior beside the elicited one"),
 (22, "search of §3 under the uniform prior.", "search of §3 under the uniform base world prior."),
 (22, "**Movement from the prior.** The uniform prior's mean scale position", "**Movement from the base world prior.** The uniform base world prior's mean scale position"),
 (22, "reads the two smoothed priors of Degen,", "reads the two smoothed elicited priors of Degen,"),
 (22, "when the cell runs: the prior of the give-a-number task", "when the cell runs: the elicited prior of the give-a-number task"),
 (22, "and the prior of the four-step task", "and the elicited prior of the four-step task"), (22, "Each prior is a distribution over the sixteen counts", "Each elicited prior is a distribution over the sixteen counts"),
 (22, "**The two priors.**", "**The two elicited priors.**"),
 (24, "Grid, base prior and its normalization", "Grid, base world prior and its normalization"),
]
for i, was, now in E: sub(i, was, now)

# ---------------- checks
for a, b in zip(before.cells, nb.cells):
    if a.cell_type == "code": assert a == b
rest = []
names = {0:"toc",1:"tc1",2:"tc2",3:"pseudo",4:"nbtc3",6:"nbtc4",8:"nbtc4b",10:"nbtc5",12:"nbtc6",14:"A",16:"B",18:"C",20:"D",22:"F",24:"G",26:"refs"}
import collections
kinds = collections.Counter()
for i, c in enumerate(nb.cells):
    if c.cell_type != "markdown": continue
    t = re.sub(r"\s+", " ", c.source)
    for m in re.finditer(r"\b[Pp]riors?\b", t):
        pre, post = t[max(0, m.start() - 34): m.start()], t[m.end(): m.end() + 26]
        for kind, pat in (("base world prior", r"base world $"), ("elicited prior", r"[Ee]licited $|elicit $"), ("terminating prior", r"terminating $"), ("Bayesian prior", r"Bayesian $"),
                          ("utility prior mean / Bogacz's v_p prior", r"Utility $|\$v_p\$ $")):
            if re.search(pat, pre): kinds[kind] += 1; break
        else:
            rest.append(f"{names[i]} | …{pre}[{m.group(0)}]{post}…")
bare = [r for r in rest if re.search(r"\b[Tt]he \[priors?\](?! (over|\$p\(v\)|mean \$v_p|elicited))", r)]
print(dict(kinds)); print("other uses:", len(rest)); print("\n".join(rest)); print("BARE 'the prior':", bare)
if "--write" in sys.argv:
    assert not bare
    nbformat.write(nb, P); chk = nbformat.read(P, as_version=4); assert chk == nb and chk.nbformat_minor == 5; print("written:", len(LOG), "edits")
else: print("DRY RUN:", len(LOG), "edits; nothing written")
