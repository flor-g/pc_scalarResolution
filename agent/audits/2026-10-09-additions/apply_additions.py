"""Apply the additions of revision 2, section 22.53, to the outline.

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-09-additions/apply_additions.py check
    .venv/bin/python agent/audits/2026-10-09-additions/apply_additions.py apply

Each edit is (identifier, mode, anchor, text). The anchor must occur exactly once.
Modes: "before" inserts the text before the anchor, "after" inserts the text after the
anchor, "replace" replaces the anchor by the text.
"""
import pathlib
import re
import sys

OUTLINE = pathlib.Path("thesis_outline/integrated_outline.md")

A2 = (r"""- Report how the form of *some* bears on the implicature. Contrastive stress on *some* forces the implicature (Degen & Tanenhaus, 2015, §1.5, n. 3). Utterances with the partitive *some of the* receive higher ratings of implicature strength than utterances with the bare *some* (Degen, 2015, p. 22), although the partitive "does not categorically force the proper part reading" (Degen, 2015, p. 21). A partitive with a numeral is deviant when the numeral equals the size of the set, as in *two of my parents* (Barker, 1998, p. 703). Barker argues that the part–whole interpretation is achieved by entailment: the partitive *of* denotes the proper-part relation, so a partitive entails that the whole is larger than the part that the partitive names (Barker, 1998, pp. 703–704). Marty (2019, pp. 143, 150–152, 154) argues that the partitive *of* denotes the part-of relation, under which a whole is a part of that whole, and that the proper-part interpretation arises by competition with a definite alternative and behaves as a presupposition. Under negation, the enriched reading of a scalar item appears to require focal stress on the scalar item or a strong contextual bias (Chierchia et al., 2012, p. 2305).
""")

A3 = (r"""- In the comprehension experiment of Degen et al. (2015), the utterance is a partitive, *Some of the marbles sank*, and the participant judges how many of the fifteen objects showed the effect (Degen, 2019, the code of the experiment). The finding of §1.3.1 is therefore a finding about *some of the* (§1.1).
""")

A5 = (r"""- **What selects between the two interpretations.** The proposal is that affirmability selects. Affirmability is taken in Vickers's sense (§§1.8, 5.1.4) and is a property of an opposition: an entry and the kernel of the entry (§3.4) are defined by one cut, so the entry is affirmable if and only if the kernel is affirmable, and the entry is non-affirmable if and only if the kernel is non-affirmable. An opposition is affirmable where one of the two members can be affirmed, that is, where ignorance is absent. Exhaustification holds if and only if affirmability holds. Focus on *some*, and the partitive *some of the*, each entail that the content of the predicate is affirmed (§1.1). For a partitive, the whole that the definite of the partitive denotes defines the scale, and exhaustification and affirmation are both defined within that scale. An affirmed *some* therefore takes the exhaustive interpretation \([-\theta_L,(\theta_A<\theta_L)]\), in which the opposition between *all* and *not all* is affirmable and *not all* is the member that is affirmed. The affirmation of *not all* is a consequence of the exhaustive interpretation and is not a condition on the exhaustive interpretation; in the grammatical account, likewise, the negation of the alternative is an entailment of the exhaustified sentence (Chierchia et al., 2012, pp. 2300, 2304; §1.4.1). Where *some* carries neither focus nor the partitive, the content need not be affirmed, and the interpretation \([-\theta_L,(\theta_A=\theta_L)]\) remains available. In the interpretation \([-\theta_L,(\theta_A=\theta_L)]\), *all* and *not all* are alike non-affirmable, and the interpretation is the reading of ignorance. One objection is that *my sister ate some of the apples, and maybe all of them* is acceptable: if the partitive entails that the content is affirmed, the sentence entails *not all*, and the continuation *and maybe all of them* would contradict the entailment. We can reasonably stipulate that affirmability is evaluated at the level of the predicate: in *[My sister ate [some of the apples, and maybe all of them]]*, read as one coordinated argument of the verb, the ignorance is stated inside the argument of the verb, and ignorance is therefore present when affirmability is evaluated. Affirmability is then absent, and no contradiction arises. The proposal names what selects the interpretation; how the dynamics of the cut realize the selection is yet to be derived (§5.4, item 7).
- **Affirmed, presupposed and inferred content.** A presupposition belongs to the common ground, which the base world prior arguably represents,[^commonground] and we may reasonably stipulate that a statement must have been affirmed to belong to the common ground. It follows that exhaustivity must be assumed over a presupposed statement. Unlike a presupposed statement, an asserted statement need not be affirmed, so exhaustivity is not mandatory for a posterior inference. Three observations agree with the distinction. First, negation can target the exhaustive reading of an affirmed *some* without a connective (*my sister did not eat SOME of the apples*; cf. Chierchia et al., 2012, p. 2305), whereas a negation that denies a presupposition is felicitous only with the connective *because* (*my sister did not eat some of the apples, because I have no sister*). Second, the withdrawal of an affirmed exhaustive reading requires a marker of revision (*some of the students passed; in fact all of the students passed*). Third, a partitive presupposes a scale, and the scale can be affirmed where the resolution of the scale is not affirmed: after *I don't know if John has three or four lawyers*, the partitive *three of John's lawyers* is felicitous (the example is Marty's, 2019, p. 152), because the presupposed scale takes the larger number given that the definite (*John's lawyers*) denotes the maximal individual (Chierchia, 2010, p. 135). On this proposal, the proper-part interpretation of a partitive is an entailment, as Barker (1998) holds, and Marty's observation requires exhaustification over presupposition rather than exhaustification over assertion. The three observations are judgements of the author and are not tested.
""")

FN = (r"""[^commonground]: The argument takes the context set, which represents the common ground, as the support of the base world prior (§1.4.3).

""")

REF_BARKER = ("Barker, C. (1998). Partitives, double genitives and anti-uniqueness. *Natural Language & Linguistic Theory, 16*(4), 679-717. https://www.jstor.org/stable/4047919\n \n")
REF_DEGEN = ("Degen, J. (2015). Investigating the distribution of *some* (but not *all*) implicatures using corpora and web-based methods. *Semantics and Pragmatics, 8*(11), 1-55. https://doi.org/10.3765/sp.8.11\n \n")
REF_MARTY = ("Marty, P. (2019). On the source of proper partitivity. In M. T. Espinal et al. (Eds.), *Proceedings of Sinn und Bedeutung 23* (Vol. 2, pp. 143-160). Universitat Autònoma de Barcelona.\n \n")

EDITS = [
    ("A2 §1.1 bullet", "before",
     "- How the paper tests for the implicature, and for strengthening as a mechanism that would produce it, is stated in §4.1.2", A2),
    ("A3 §1.3.2 bullet", "before",
     "- How our present architecture relates to wonky-world RSA, to RSA's literal listener and to the quantity that RSA's speaker model reads is stated in §3.7.", A3),
    ("A5 §5.2.3 bullets", "after",
     "The cut as a state is the subject of Conjecture II (§5.3.2).\n", A5),
    ("A5 footnote", "before", "[^attractor]:", FN),
    ("A6 §5.1.4", "after",
     "Negation is a dual isomorphism only if truth and falsity are treated alike, and on this view truth and falsity are not treated alike.",
     " §5.2.3 uses affirmability to select between the two interpretations of *some*."),
    ("A6 §5.2.6", "replace", "This answer is stated and not derived.",
     "This answer is stated and not derived (§5.2.3)."),
    ("A6 §5.4 item 7", "after",
     "     - whether the utility level resists the solution in which \\(\\theta_A\\) sits at \\(-\\theta_L\\) and the resolved region is empty (§5.2.3);\n",
     "     - how the dynamics of the cut realize the selection by affirmability (§5.2.3);\n"),
    ("A9 Barker", "before", "Bastos, A. M., Usrey, W. M., Adams, R. A.,", REF_BARKER),
    ("A9 Degen 2015", "before", "Degen, J. (2019). *wonky_worlds*", REF_DEGEN),
    ("A9 Marty", "before", "MICrONS Consortium. (2025).", REF_MARTY),
]


def main():
    mode = sys.argv[1]
    text = OUTLINE.read_text()
    ok = True
    for ident, how, anchor, new in EDITS:
        n = text.count(anchor)
        if n != 1:
            print(f"{ident}: anchor occurs {n} times")
            ok = False
    print("check:", "passed" if ok else "FAILED", f"({len(EDITS)} anchors)")
    if mode != "apply" or not ok:
        sys.exit(0 if ok else 1)
    out = text
    for ident, how, anchor, new in EDITS:
        if how == "before":
            out = out.replace(anchor, new + anchor)
        elif how == "after":
            out = out.replace(anchor, anchor + new)
        else:
            out = out.replace(anchor, new)
    OUTLINE.write_text(out)
    w = lambda s: len(re.findall(r"\S+", s))
    print(f"applied {len(EDITS)} edits; words {w(text):,} -> {w(out):,}")


if __name__ == "__main__":
    main()
