"""Apply the additions of revision 2, section 22.58: the bullet "Stress and the input" of
section 5.2.3, the bullet "A least number of atoms" of section 6.6, the two sentences that
waited for that bullet, and four reference entries.

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-09-additions/apply_additions_3.py check
    .venv/bin/python agent/audits/2026-10-09-additions/apply_additions_3.py apply
"""
import pathlib
import re
import sys

OUTLINE = pathlib.Path("thesis_outline/integrated_outline.md")

STRESS = (r"""- **Stress and the input.** The present architecture takes the utterance as text, so whether *some* is stressed is not known to the architecture. The present architecture does not implement any mechanism that represents exhaustification, so the distinction between a stressed and an unstressed *some* has no consequence in the present architecture, and stress need not be inferred. Once the alternatives level is implemented, the stress on *some* has to be stipulated at the input, because the inference of prosody from text is outside the scope of this paper.
""")

ATOMS = (r"""- **A least number of atoms.** The present architecture predicts that the implicature of *some* is absent below a least number of atoms and present from the least number of atoms upward (§4.1.7). The present architecture does not implement any mechanism that represents exhaustification, so the implicature in question holds independent of exhaustivity (§5.2.3). The least number of atoms is not a constant of the architecture: at \(\Lambda=512\) and \(Z=6\) the least number lies between 7 and 10, according to the base world prior, and under the four diffuse base world priors the least number does not rise as the lexical strength falls. This paper offers two grounds on which a prediction of this kind may be desirable.
  - *The scale ⟨*some*, *all*⟩ presumes more than two atoms.* The sentence *John blinked all his eyes* is odd. The oddness can be understood as a contradiction between two presuppositions: the presupposition, from world knowledge, that a person has two eyes, and a presupposition of *all* that the scale has more than two atoms.
  - *With few atoms the implicature is unstable.* After the written sentences *John threw three marbles into the water. Some marbles sank*, in which the stress on *some* is not given, the inference that fewer than three marbles sank is not confidently available. This judgement is the introspective judgement of the author. By the same judgement the implicature is still unstable at five atoms and first holds stably at six atoms, where the listener holds no strong prior belief about the number of marbles that sank. Whether the judgement is general requires an empirical study.
  - *What the literature reports.* The oddness of *all* with a domain of two is attributed in the literature to competition with *both*, and not to a presupposition of *all*. A sentence with *all* requires that a domain of exactly two not be taken for granted, because the parallel sentence with *both* presupposes more (Percus, 2006, §§2–4; Sauerland, 2008, pp. 590–591, 595, for *every*), under a maxim to presuppose as much as possible (Heim, 1991, p. 515). Experiments report an implicature in small domains. With three objects, all of which the speaker had looked at, participants bet less on three than on two (Goodman & Stuhlmüller, 2013, p. 179). With four marbles the implicature was at least as strong as with sixteen marbles, and the authors attribute the effect of the smaller set to the effort of establishing the size of a larger set (Degen & Goodman, 2014, pp. 398–400). *Some* is rated less natural for sets of one to three of thirteen objects, the more so when number terms are available, and with three objects a number term is the more natural description (Degen & Tanenhaus, 2015, §§1.4, 2.2, 3.2).
  - *The position of this paper.* The two experiments that report an implicature in small domains use the partitive *some of the* (§1.1). An entailed exhaustive reading is expected at any number of atoms above 1 (§5.2.3). Those reports therefore do not bear on a least number of atoms at which implicature holds independent of exhaustivity. The author's least number of six lies between the least numbers that the architecture gives under the default base world prior at \(\Lambda=128\) and at \(\Lambda=512\), which are 5 and 7; the lexical strength is not fitted to the judgement. For \(n\le4\) the architecture places the settled belief wholly on the cell of *all* (§4.1.7), which is a stronger outcome than an unstable implicature. A study that varies the number of atoms from two upward, with the bare *some* in written sentences and without a stated base rate, would test the prediction.
""")

REF_DG = ("Degen, J., & Goodman, N. D. (2014). Lost your marbles? The puzzle of dependent measures in experimental pragmatics. *Proceedings of the Annual Meeting of the Cognitive Science Society, 36*, 397-402. https://escholarship.org/uc/item/97t2w1f3\n \n")
REF_HEIM = ("Heim, I. (1991). Artikel und Definitheit. In A. von Stechow & D. Wunderlich (Eds.), *Semantik: Ein internationales Handbuch der zeitgenössischen Forschung* (pp. 487-535). de Gruyter.\n \n")
REF_PERCUS = ("Percus, O. (2006). Antipresuppositions. In A. Ueyama (Ed.), *Theoretical and empirical studies of reference and anaphora: Toward the establishment of generative grammar as an empirical science* (pp. 52-73). Japan Society for the Promotion of Science. **[The held copy is the author's version, with pages 1 to 28; the paper cites the work by section.]**\n \n")
REF_SAUERLAND = ("Sauerland, U. (2008). Implicated presuppositions. In A. Steube (Ed.), *Sentence and context* (pp. 581-600). Mouton de Gruyter. **[verify: the title of the volume, which the held copy does not show; the entry follows Marty (2019).]**\n \n")

EDITS = [
    ("§5.2.3 Stress and the input", "before", "[^ignorance]: ", None),   # placeholder, replaced below
    ("§6.6 bullet", "before", "- Scales with interior cuts should partition log-odds space approximately uniformly.", ATOMS),
    ("§1.3.2 cf. §6.6", "replace",
     "The finding of §1.3.1 is therefore a finding about *some of the* (§1.1).",
     "The finding of §1.3.1 is therefore a finding about *some of the* (§1.1; cf. §6.6)."),
    ("§4.1.7 last sentence", "replace",
     "so the least number of atoms is the number from which the implicature holds independent of exhaustivity (§5.2.3).\n",
     "so the least number of atoms is the number from which the implicature holds independent of exhaustivity (§5.2.3). Whether a least number of atoms may be a desirable prediction is discussed in §6.6.\n"),
    ("ref Degen & Goodman", "before", "Degen, J., & Tanenhaus, M. K. (2015).", REF_DG),
    ("ref Heim", "before", "Hertwig, R., Barron, G., Weber, E. U., & Erev, I. (2004).", REF_HEIM),
    ("ref Percus", "before", "Pitt, M. A., & Myung, I. J. (2002).", REF_PERCUS),
    ("ref Sauerland", "before", "Sauerland, U. (2012).", REF_SAUERLAND),
]
# the bullet on stress goes after the bullet "Affirmed, presupposed and inferred content"
EDITS[0] = ("§5.2.3 Stress and the input", "after",
            "The three observations are judgements of the author and are not tested.\n", STRESS)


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
