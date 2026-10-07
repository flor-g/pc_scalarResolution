# Moves M1 (§2.2 -> nbtc 2) and M2 (§1.4.3 -> nb appdx. D §6). Dry by default for the outline; the notebook texts are built from
# the outline's own lines so that the moved content is verbatim. --write applies the outline; --nb writes the notebook texts to files.
import sys, re
P = "thesis_outline/integrated_outline.md"
T0 = open(P, encoding="utf-8").read(); L = T0.split("\n")
def idx(prefix, start=0):
    hits = [k for k, l in enumerate(L) if k >= start and l.startswith(prefix)]; assert hits, prefix; return hits[0]
def tex(s):   # outline maths -> notebook maths
    return s.replace("\\(", "$").replace("\\)", "$").replace("\\[", "$$").replace("\\]", "$$")

# ------------------------------------------------------------------ M1
a, b = idx("## 2.2 "), idx("## 2.3 ")
old22 = L[a:b]
steps = [l for l in old22 if re.match(r"  \d+\. \*\*", l)]; assert len(steps) == 10
step8 = steps[7][len("  8. "):]
dec_a = idx("- Present both standard decompositions", a); gauss_a = idx("- State what the construction assumes to be Gaussian", a)
decomp = old22[dec_a - a: dec_a - a + 8]; gauss = [l for l in old22[gauss_a - a:] if l.strip()]
new22 = [
 "## 2.2 Bogacz's construction in one dimension", "",
 "- Follow Bogacz's (2017) own sequence, in his scalar notation. Notebook text cell 2 of main.ipynb (hereafter nbtc 2) sets out the sequence step by step, with his equation numbers; the steps below keep what the later sections use.",
 steps[0],
 "  2. **The problem, and exact inference** (§§2 and 2.1). An organism infers the size \\(v\\) of a food item from a light intensity \\(u\\), with a Gaussian likelihood and a Gaussian prior. The exact posterior requires the normalizing integral \\(p(u)\\), which is what makes exact inference hard. For a discrete distribution, circuits in the basal ganglia have been proposed to compute the normalization (Bogacz & Gurney, 2007, as reported by Bogacz, 2017, §2.1).",
 "  3. **Prediction errors** (§§2.2 and 2.3). The estimate \\(\\phi\\) is found by gradient ascent on \\(F=\\ln p(\\phi)+\\ln p(u\\mid\\phi)\\). The gradient is a sum of two terms, weighted by the reliabilities of the prior and of the input. The two terms are prediction errors, and a network of nodes computes the two errors with local operations. In that network the prior mean \\(v_p\\) is the weight of a connection from a tonically active neuron.",
 "  4. **Learning** (§§2.4 and 2.5). The parameters are learned by ascending \\(F\\), with rules of Hebbian form: in the linear case, \\(g(v)=\\theta v\\), the rule for \\(\\theta\\) is the product of an error and a state activity (Eq. 25). The parameters are updated after each observation and, the observations differing, never converge. The variances are where precision learning enters.",
 "  5. " + step8.replace("the \\(F\\) of step 4", "the \\(F\\) of step 3"),
 "  6. **A hierarchy, and local plasticity for the variances** (§§4.2 and 5). Each level predicts the level below. In the vector form the weights between two levels are a matrix, each entry learned by its own product of an error and a state activity (Eq. 56), and the same matrix carries the prediction down and, transposed, the error up (Eqs. 53–54). The rules that learn the variances then contain a matrix inverse, which Bogacz removes by adding to each prediction-error node an interneuron, on the assumption that the error nodes settle much faster than the rest of the network (§§5.1, 6).",
 "- Clarify the sign convention. The free energy of the variational literature is minimized and upper-bounds surprisal; Bogacz's \\(F\\) is the negative of that quantity and is maximized (his Eqs. 32–35). This paper follows his sign (nbtc 3, preamble item 4). nbtc 2 gives the two standard decompositions.",
] + [l for l in old22 if l.startswith("- Distinguish prediction error") or l.startswith("- Note that the delta is") or l.startswith("- Note that Bogacz's model has no separate read-out")] + [
 "- State what the construction assumes to be Gaussian. The densities of the generative model are Gaussian: the prior over the hidden variable and the likelihood of the input. The posterior need not be Gaussian. A Gaussian log-density is quadratic in the difference between an activity and its prediction, so each term of the gradient is a difference that an error node computes by subtraction, and each update reads only its own afferents. Under another family Bogacz's displayed equations would have to be re-derived (nbtc 2 gives the detail).",
 "", ""]
assert "the \\(F\\) of step 4" in step8 and len([l for l in new22 if l.startswith("- Distinguish") or l.startswith("- Note that")]) == 3
PTR1 = [("(§2.2, steps 6 and 10)", "(§2.2, steps 4 and 6)"), ("(§2.2, step 8; nbtc 3 §§5, 7)", "(§2.2, step 5; nbtc 3 §§5, 7)"), ("(cf. §2.2, step 3, on a circuit", "(cf. §2.2, step 2, on a circuit")]
NB1 = ["### <a id=\"tc2-bogacz\" name=\"tc2-bogacz\"></a>Bogacz's construction in one dimension, step by step", "",
       "The accompanying paper (§2.2) keeps what its later sections use of Bogacz (2017). This section sets the construction out step by step, in his scalar notation, with his section and equation numbers.", "",
       "1. **Two constraints** (his §1). Bogacz states two constraints that a model would need to satisfy to be considered biologically plausible: local computation, in which a neuron computes only from the activity of its inputs and the weights of those inputs, and local plasticity, in which a synapse changes only on the basis of its pre-synaptic and post-synaptic activity."]
NB1 += [tex(re.sub(r"^  (\d+)\. ", r"\1. ", s)) for s in steps[1:]]
NB1 += ["", "**The two standard decompositions of the free energy.** The second is Bogacz's Eq. (33) rearranged:", ""] + [tex(l.strip()) for l in decomp[1:7]] + ["", "Free energy therefore upper-bounds surprisal. The quantity above is minimized; Bogacz's $F$ is its negative and is maximized (his Eqs. 32–35), and this notebook follows his sign (Text cell 3, preamble item 4).", "",
        "**What the construction assumes to be Gaussian, and why it breaks without it.**", ""] + [tex(l.strip()) for l in gauss[1:]]

# ------------------------------------------------------------------ M2
c, d = idx("### 1.4.3 "), idx("### 1.4.4 ")
old143 = L[c:d]
k_map = next(l for l in old143 if l.startswith("  - They are related by a many-to-one map.")); k_upd = next(l for l in old143 if l.startswith("  - On a finite \\(W\\), update commutes"))
k_grade = next(l for l in old143 if l.startswith("  - What the measure supplies beyond the set is grading.")); k_lit = next(l for l in old143 if l.startswith("  - Literature that joins the two:"))
k_ker = next(l for l in old143 if l.startswith("  - The context set and the Bayesian prior share the same kernel.")); k_obj = next(l for l in old143 if l.startswith("  - A context set is a set of worlds"))
fn = next(l for l in L if l.startswith("[^linear]:"))
new143 = [old143[0], old143[1], old143[2], k_obj,
 "  - The two objects are related by a many-to-one map. Every prior determines a set, the support of the prior, and a set determines only the family of priors that are supported on the set. On a finite \\(W\\), the update of a context set by intersection is the support of Bayesian conditioning (main.ipynb appendix D, hereafter nb appdx. D, §6).",
 k_grade,
 "  - The literature joins the two objects in two ways. RSA's literal listener, \\(L_0(s\\mid u)\\propto[\\![u]\\!](s)\\,P(s)\\) (§1.2), is an intersection with a truth set followed by a measure (Goodman & Frank, 2016). Probabilistic treatments of context add probabilistic structure to the common ground: Yalcin (2012, pp. 131, 135–136) represents a conversational state by sets of probability spaces, where the elementary picture has a set of propositions.",
 "  - The context set and the Bayesian prior share the same kernel when the context set is the support of the prior. The kernel of a homomorphism is the part of the domain that the homomorphism sends to zero. The context set acts on propositions by restriction, and the propositions that the restriction sends to the empty set are the propositions incompatible with the context set. The propositions to which a probability measure assigns zero form the kernel of a homomorphism as well (Givant & Halmos, 2009, pp. 153, 178, 291–292). When the context set is the support of the prior, the two kernels coincide: the context set and the prior exclude the same propositions and differ only on the worlds that both admit, which the prior grades and the context set does not. The comparison is stated for a finite \\(W\\); nb appdx. D §6 gives the construction and the case of a continuous space.",
 ""]
NB2 = ["---", "", "### <a id=\"appd-6\" name=\"appd-6\"></a>6. A context set and a prior as kernels", "",
       "The accompanying paper (§1.4.3) compares the context set of the grammatical accounts with the prior of the probabilistic accounts. This section gives the construction that the comparison rests on. It concerns the two objects of the literature and no quantity of the model.", "",
       "**The two objects.** " + tex(k_obj[4:]), "",
       "**A many-to-one map.** " + tex(k_map[len("  - They are related by a many-to-one map. "):]), "",
       "**Update commutes with the map.** " + tex(k_upd[len("  - "):]), "",
       "**One kernel.** " + tex(k_ker[len("  - "):]).replace("[^linear]", ""), "",
       "**The same in linear algebra.** " + tex(fn[len("[^linear]: The same holds in linear algebra. "):])]
PTR2 = []
# first declaration of "nb appdx." now falls in §1.4.3 (before Section 0's? no: Section 0 declares 'nb appdx. C' first) -> keep plain form
new143[4] = new143[4].replace("(main.ipynb appendix D, hereafter nb appdx. D, §6)", "(nb appdx. D §6)")

# ------------------------------------------------------------------ assemble the outline
out = L[:c] + new143 + L[d:a] + new22 + L[b:]
T1 = "\n".join(out)
assert T1.count(fn) == 1; T1 = T1.replace(fn + "\n\n", "") if (fn + "\n\n") in T1 else T1.replace(fn + "\n", "")
for w, n in PTR1:
    assert T1.count(w) == 1, w; T1 = T1.replace(w, n)
defs = re.findall(r"^\[\^(\w+)\]:", T1, flags=re.M); uses = re.findall(r"\[\^(\w+)\](?!:)", T1)
assert len(defs) == 23 and sorted(defs) == sorted(uses), (len(defs), set(uses) ^ set(defs))
body0, body1 = T0[:T0.index("# Reference list")], T1[:T1.index("# Reference list")]
i_decl = body1.index("hereafter nbtc 3"); assert "nbtc 2" not in body1[:body1.index("hereafter nbtc 2")] if "hereafter nbtc 2" in body1 else True
print("first 'nb appdx.' declaration before §1.4.3:", body1.index("hereafter nb appdx.") < body1.index("### 1.4.3"))
w = lambda xs: sum(len(x.split()) for x in xs)
print(f"M1 paper {w(old22)} -> {w(new22)} words; notebook receives {w(NB1)} words")
print(f"M2 paper {w(old143) + len(fn.split())} -> {w(new143)} words; notebook receives {w(NB2)} words")
print(f"outline {len(body0.split())} -> {len(body1.split())} ({len(body1.split()) - len(body0.split()):+d})")
print("pronouns in the new paper text:", re.findall(r"\b(it|its|they|them|their)\b", " ".join(new22[2:3] + new22[4:8] + new22[9:10] + new22[-3:-2] + [new143[4], new143[6], new143[7]]), flags=re.I))
if "--nb" in sys.argv:
    open(sys.argv[sys.argv.index("--nb") + 1] + "/nb_m1.md", "w", encoding="utf-8").write("\n".join(NB1) + "\n")
    open(sys.argv[sys.argv.index("--nb") + 1] + "/nb_m2.md", "w", encoding="utf-8").write("\n".join(NB2) + "\n")
    open(sys.argv[sys.argv.index("--nb") + 1] + "/paper_m1.md", "w", encoding="utf-8").write("\n".join(new22) + "\n")
    open(sys.argv[sys.argv.index("--nb") + 1] + "/paper_m2.md", "w", encoding="utf-8").write("\n".join(new143) + "\n")
if "--write" in sys.argv:
    open(P, "w", encoding="utf-8").write(T1); assert open(P, encoding="utf-8").read() == T1; print("written")
else: print("DRY RUN: nothing written")
