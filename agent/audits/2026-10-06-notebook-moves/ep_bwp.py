# Round EP: the coined term "base world prior" aligned (TA-1..), and the third stage of drops (D24). Dry by default; --write applies; --spec prints.
import sys, re
P = "thesis_outline/integrated_outline.md"
T0 = open(P, encoding="utf-8").read(); T = T0
SPEC = []
def sub(i, place, was, now, n=1):
    global T
    assert T0.count(was) == n, (i, was[:70], T0.count(was)); assert T.count(was) == n, ("overlap", i)
    T = T.replace(was, now); SPEC.append((i, place, was, now))
B = "base world prior"
# --- references to the architecture's base world prior
sub("TA-1", "§1.2", "reserve \\(\\alpha\\) for the concentration of the \\(\\mathrm{Beta}(\\alpha,1)\\) prior used later.", "reserve \\(\\alpha\\) for the concentration of the \\(\\mathrm{Beta}(\\alpha,1)\\) base world prior used later (§4.1.1).")
sub("TA-2", "§1.3.1", "retaining a not-all majority under a concentrated prior requires a minimum lexical strength, and that minimum rises with prior concentration", "retaining a not-all majority under a concentrated base world prior requires a minimum lexical strength, and that minimum rises with the concentration of the base world prior")
sub("TA-3", "footnote contextblind", "where the lexical entry meets the world prior in one residual", "where the lexical entry meets the base world prior in one residual")
sub("TA-4", "§3.2, the coordinate", "and in \\(\\zeta\\) every Beta prior has a mode inside the scale", "and in \\(\\zeta\\) every Beta base world prior has a mode inside the scale")
sub("TA-5", "§3.6, the coordinate of the mode", "every \\(\\mathrm{Beta}(\\alpha,\\beta)\\) prior has a mode inside the scale, at the point where \\(s\\) equals the mean of the prior,", "every \\(\\mathrm{Beta}(\\alpha,\\beta)\\) base world prior has a mode inside the scale, at the point where \\(s\\) equals the mean of that base world prior,")
sub("TA-6", "§3.7, where the prior enters", "The architecture makes the lexical entry defeasible against the prior, through", "The architecture makes the lexical entry defeasible against the base world prior, through")
sub("TA-7", "§4.1.1, the baseline against the base world prior", "Measured from the prior, a shift would include", "Measured from the base world prior, a shift would include")
sub("TA-8", "§4.1.1, the same bullet", "nearly agree under all five priors (§4.1.4,", "nearly agree under all five base world priors (§4.1.4,")
sub("TA-9", "§4.1.1, what the name entails", "\"Literal\" means the entry applied to the prior at finite", "\"Literal\" means the entry applied to the base world prior at finite")
sub("TA-10", "§4.1.1, what the name entails", "a sufficiently concentrated prior overrides the entry (§3.2; §4.1.5).", "a sufficiently concentrated base world prior overrides the entry (§3.2; §4.1.5).")
sub("TA-11", "§4.1.1, the contrast", "the entry is defeasible against a fixed prior, and nothing in the network revises the prior.", "the entry is defeasible against a fixed base world prior, and nothing in the network revises the base world prior.")
sub("TA-12", "§4.1.1, the five base world priors", "a pair of skewed priors, low and high,", "a pair of skewed base world priors, low and high,")
sub("TA-13", "§4.1.1, the delta-like base world prior", "with 95.7 percent of the prior mass in the all-region;", "with 95.7 percent of the mass of the base world prior in the all-region;")
sub("TA-14", "§4.1.1, the same bullet", "This prior is the case in which the literal listener's mode lies inside the cell of *all*.", "This base world prior is the case in which the literal listener's mode lies inside the cell of *all*.")
sub("TA-15", "§4.1.1, the same bullet", "This prior also gives the only row", "This base world prior also gives the only row")
sub("TA-16", "§4.1.1, no elicited prior", "This evaluation is model-primitive: its priors are defined in the architecture's own terms,", "This evaluation is model-primitive: its base world priors are defined in the architecture's own terms,")
sub("TA-17", "§4.1.1, no elicited prior", "can be tested over families of priors.", "can be tested over families of base world priors.")
sub("TA-18", "§4.1.1, no elicited prior", "H1 is not tested on priors outside the families above.", "H1 is not tested on base world priors outside the families above.")
sub("TA-19", "§4.2.1, stipulation (a)", "H1 is a direction of movement that holds for any prior with mass on the entry's excluded region", "H1 is a direction of movement that holds for any base world prior with mass on the entry's excluded region")
sub("TA-20", "§4.2.1, stipulation (a)", "every item is given one prior, uniform over the five positions,", "every item is given one base world prior, uniform over the five positions,")
sub("TA-21", "§4.2.5, heading of the second bullet", "- **The sign follows the prior, item by item.**", "- **The sign follows the base world prior, item by item.**")
sub("TA-22", "§5.3.2, what places the cut", "\\(\\theta_A\\) rests in the interior and moves with the prior, as a relative standard", "\\(\\theta_A\\) rests in the interior and moves with the base world prior, as a relative standard")
# --- "the prior" that is the elicited prior of §4.2 (the elicited prior is taken as the base world prior by stipulation (a))
sub("TA-23", "§4.2.1, why this mapping", "so how the prior spreads within a cell does not decide", "so how the elicited prior spreads within a cell does not decide")
sub("TA-24", "§4.2.1, stipulation (a)", "§4.2 takes the prior as \\(\\ell_0\\) nevertheless,", "§4.2 takes the elicited prior as the base world prior, \\(\\ell_0=\\log p_0\\), nevertheless,")
sub("TA-25", "§4.2.1, stipulation (a)", "The fits and the mismatches could depend on the prior's shape,", "The fits and the mismatches could depend on the shape of the elicited prior,")
sub("TA-26", "§4.2.3, the outcome of H1", "so its mean position rises wherever the prior puts mass there.", "so its mean position rises wherever the elicited prior puts mass there.")
sub("TA-27", "§4.2.4, heading", "- **The minimum class's displacement from the prior.**", "- **The minimum class's displacement from the elicited prior.**")
sub("TA-28", "§4.2.6, the flip", "each minimum item's prior is its antonym's in reverse order", "each minimum item's elicited prior is its antonym's in reverse order")
sub("TA-29", "§4.2.6, each class against its own truth judgements", "the prior times the mean truth judgement at each position,", "the elicited prior times the mean truth judgement at each position,")
sub("TA-30", "§6.1, the minimum class",
    "A prior pooled from single choices would overstate such a concentration if each choice tends to the mode of the participant's belief (§2.5). A truer prior would then be less concentrated. A uniform prior, the case Xiang et al.'s slider task points to, does not improve the fit under shapes.",
    "An elicited prior pooled from single choices would overstate such a concentration if each choice tends to the mode of the participant's belief (§2.5). A truer base world prior would then be less concentrated. A uniform base world prior, the case Xiang et al.'s slider task points to, does not improve the fit under shapes.")
sub("TA-31", "§6.1, the minimum class",
    "The control therefore does not support the reading that a less concentrated prior would repair the fit. The comparison holds no evidence that establishes the prior as the cause. It rests on one contrast between two conditions, and the image types may differ in ways the prior does not record.",
    "The control therefore does not support the reading that a less concentrated base world prior would repair the fit. The comparison holds no evidence that establishes the elicited prior as the cause. It rests on one contrast between two conditions, and the image types may differ in ways the elicited prior does not record.")
# --- the stipulation that links the two terms, made explicit where the elicited prior is first taken as the base world prior
sub("TA-32", "§4.2.1, stipulation (a), first sentence", "(a) The elicited prior is \\(\\ell_0\\), a use that coincides with theirs", "(a) The elicited prior is taken as the base world prior, \\(\\ell_0=\\log p_0\\), a use that coincides with theirs")
# --- third stage of drops
sub("D24", "§6.2, last bullet (the figures are in §4.1.6)",
    "The empirical plausibility cost lies in the required timescale separation and the resulting integration steps: at \\(\\theta_u^\\ast=1407.77\\), a separation of \\(7.9\\times10^6\\) and approximately \\(3.98\\times10^8\\) steps for one inference (§4.1.6).",
    "The empirical plausibility cost lies in the required timescale separation and the resulting integration steps at \\(\\theta_u^\\ast\\) (§4.1.6; nbtc 4, *Integration cost and conditioning*, which give the figures).")
defs = re.findall(r"^\[\^(\w+)\]:", T, flags=re.M); uses = re.findall(r"\[\^(\w+)\](?!:)", T)
assert len(defs) == 23 and sorted(defs) == sorted(uses)
body0, body1 = T0[:T0.index("# Reference list")], T[:T.index("# Reference list")]
print(f"edits {len(SPEC)} | words {len(body0.split())} -> {len(body1.split())} ({len(body1.split()) - len(body0.split()):+d}) | 'base world prior' {len(re.findall('base world priors?', body0))} -> {len(re.findall('base world priors?', body1))}")
if "--spec" in sys.argv:
    for i, p, w, n in SPEC: print(f"- **{i}** ({p}). *Was:* \"{w}\" *Now:* \"{n}\"")
if "--write" in sys.argv:
    open(P, "w", encoding="utf-8").write(T); assert open(P, encoding="utf-8").read() == T; print("written")
else: print("DRY RUN: nothing written")
