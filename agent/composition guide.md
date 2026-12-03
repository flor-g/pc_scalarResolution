# Composition guide

Working rules for prose in `main.ipynb` (text cells, appendices, and in-code comments), the paper (`thesis_outline/draft2.md` and `thesis_outline/short_version.md`), and the outlines it was drafted from (archived in `archive/thesis_outline/` on 2026-12-03). *(Filenames corrected at BG8–BG12, 2026-09-22; the two named before were the 2026-09-01 Desktop drafts, which `agent/agent.md` §1 lists as not maintained. `integrated_outline.md` added 2026-09-27.)*

The guide has two sections. **Section 1, General** (Entries 1–6), governs how any sentence is
written. **Section 2, Dissertation content organization** (Entries 7–10), governs where content
belongs in the dissertation and how a section refers to content it does not elaborate. Entry
numbers run on across the two sections, so a citation such as "Entry 3b" written before
2026-09-27 keeps its meaning. *(Sectioned 2026-09-27 at the user's instruction; the record is
`revision 2.md` §2, now in `agent/history.md` §26.)*

---

# Section 1. General

**How to use it.** Entry 1 is a drafting rule: hold it in mind while the first draft is
written, because a claim that violates it is not repaired by editing. Entries 2, 3, and 4
are editing rules: on revision, assess and apply them **in the order listed** — significance
first, then necessity, then language. The order matters, since a sentence cut under Entry 3
never needs Entry 4, and a claim recalibrated under Entry 2 often changes what Entry 3
judges essential. Entry 5 was given without a stage assignment; it is placed last here but
runs at both stages, since a name introduced in the first draft is the one later edits inherit.
Entry 6 also runs at both stages: write to it from the first draft, and re-check it last,
since every earlier edit can introduce a new sentence or citation.

---

## 1. Awareness of construction constraints

The model is built under the **locality constraint** of Bogacz (2017): computation is local
(a unit's update uses only quantities available at that unit) and plasticity is local
(a weight's update uses only the activities it connects).

Before a claim goes into the draft, run it through three steps:

1. **Does the claim satisfy the constraint?** If it does not, the claim is not about this
   model, and either the claim or the construction has to change.
2. **If it does, is that immediate to a reader?** Ask whether a reader who knows Bogacz
   (2017) would see the locality of the claim without being told.
3. **If it is not immediate, clarify with proper reasoning.** Show which quantities the
   update actually uses, and where they sit.

A claim can be true of the mathematics and still fail step 1 — a quantity that a global
computation would furnish is not available to a unit that cannot see it. Step 3 is where
most of the work falls: the reasoning is usually short, but it has to name the quantities,
not gesture at them.

---

## 2. Calibrating the significance of a result

When attributing significance, err in neither direction. Both failures are failures of
bookkeeping about what the model assumes.

**a. Overstating.** The claim asserts what the evidence or reasoning does not support,
because it silently borrows an intermediate assumption from a theoretical framework outside
this model's foundation. Test: name every assumption the claim needs. If one of them is not
in the model, either state it as an assumption or weaken the claim to what the model gives.

**b. Understating.** The claim credits the result with less than it establishes, because the
model's own foundational assumptions were not brought to bear. Test: ask what the model
already grants. A result that looks narrow in isolation may be general once the standing
assumptions are counted, and the reader should not be left to discover that.

Both directions are corrected the same way — by making the assumption ledger explicit — so
when a claim's strength is in doubt, write out what it rests on before choosing the verb.

**c. Status of a statement.** *(Added 2026-09-30, the user's rule; `revision 2.md`
§16, S4-9, now in `agent/history.md` §26.)* For every statement about the model, make clear which of three kinds it is:

1. **a commitment or stipulation**: what the construction is built on or chooses (forced or
   stipulated);
2. **a prediction apparent without simulation**: what follows from the commitments by derivation
   or inspection, so that a reader could state it before any run;
3. **a model behaviour that becomes clear only through simulation results**: what the runs show
   and no available derivation gives. Mark it as such, with "empirically". The paper's footnote
   gives the sense: "empirical" qualifies what could not have been known by reasoning alone, and
   human data and simulation results are empirical alike; where the difference matters, the text
   says which.

A behaviour of the third kind is what is sometimes called emergent. This guide's position is that
"emergent" is stated against the present bound of what is knowable, not as a known absence of
predictability in fact: a behaviour of the third kind is one no derivation yet gives, and one that
a later derivation reaches moves to the second kind.

*Examples.*
- The override law \(\Lambda_{\mathrm{crit}}\approx\alpha\log2n\) is of the second kind. It is
  derived with the utility level severed and confirmed within 4 percent (nbtc 6, Eq. 41).
- That re-learning \(\theta_u^\ast\) raises its slope by 36–45 percent is of the third kind.
- That failure of the mode position criterion entails failure of the mode conjunction is of the
  second kind. That it coincides with failure of the mass conjunction is of the third.

---

## 3. Necessity of statements

Do not make unnecessary statements.

**a. Statements that do not serve the argument being pursued.** Cut them. A true, even
interesting, remark that the argument does not use is a cost to the reader with no return.

**b. Statements that are not essential to the argument but that a reader should weigh.**
These are not cut and not asserted. They belong to the reader's own judgment, so **note the
relevant fact and mark our position as reserved.** State the fact plainly; do not argue
either way from it.

The distinction is between what the argument needs (keep and use), what it does not need and
the reader does not need (cut), and what the argument does not need but the reader does
(record, without a verdict).

---

## 4. Abuse of language

**a. Reference words.** Do not lean on demonstratives and pronouns — *this*, *that*, *it*,
*these* — where the preceding phrase offers more than one candidate antecedent. When there
are several, replace the reference word with the referent named outright, so that the
reference is indexed rather than inferred.

**b. Negation phrases.** Before writing *is … rather than …*, *is … not …*, or
*is … instead of …*, run three checks in order:

1. Is the negated statement already recoverable from the preceding context? If it is, the
   negation is telling the reader something they have; drop it and assert the positive.
2. Is the asserted half an overstatement or an understatement, by Entry 2? A contrast frame
   makes a claim feel sharper than its evidence, so it invites overstatement in particular.
3. Is the whole construction too loose against the result it is attributed to? A contrast
   pitched more broadly than the measurement or derivation behind it is redundant for a
   reader, who cannot use the extra breadth.

**c. Parallel constructions.** Before setting two statements in parallel, ask first whether
the paralleled statement is already immediate to the reader — if it is, the parallel is
padding. If it is not immediate, ask whether a **connecting phrase** would do better, by
carrying the reader through the logical progression of the argument instead of leaving the
relation between the two halves to be inferred from their shape.

**d. Flow between sentences and paragraphs.** *(Added 2026-10-30, the user's rule;
recorded in `render_paragraphs.md`, flow inspection after R4, now in `agent/history.md` §28.)* Review the
argument in continuous prose, not only sentence by sentence. A paragraph should develop
an identifiable claim or question, and its successor should make clear what is being
carried forward, qualified, contrasted or left unresolved. Use that substantive relationship
to organize the prose before adding a connector.

For each transition:

1. Name the relationship between the statements: consequence, explanation, reformulation,
   contrast, concession, condition, example or a change of question. Check that the premises
   and the source support it. A connector can introduce a claim even when no other words change.
2. Ask whether the relationship is already apparent from the subjects, sentence structure,
   paragraph order or existing wording. If it is, leave it unmarked. Do not add a connector
   merely to make the prose sound more academic or to begin every paragraph consistently.
3. If the relationship is unclear, first consider reordering, combining or dividing sentences,
   resolving an antecedent, or carrying a specific term from the preceding paragraph into the
   next. A generic transition cannot repair a missing premise or a paragraph with no clear purpose.
4. Add a connector only if it helps the reader identify the supported relationship. Read the
   passage again, including the preceding and following paragraphs. Remove the connector if
   it merely repeats a relation already expressed or makes a stronger claim than intended.

Connectors with similar positions in a sentence are not interchangeable:

| Expression | Relationship and check |
|---|---|
| *Therefore*, *hence*, *thus* | Mark an inference from stated premises. Identify what follows and under which assumptions; sequence alone is insufficient. *Thus* may also introduce a manner or reformulation, so make its intended function clear. |
| *Consequently*, *as a result* | Emphasize a consequence or outcome. Check whether the sentence claims a causal effect, a model prediction or an inferential consequence; do not turn an association into causation. |
| *Because* | Supplies a reason or explanation. Distinguish a cause from evidence for a claim and from a reason for adopting a modelling choice. |
| *Given …*; *if we assume …, then …* | Identify a premise or condition. Make clear whether it is established, stipulated or hypothetical, and retain it when drawing the conclusion. |
| *That is*; *in other words* | Reformulate or clarify the same claim. Do not add a stronger condition, a new mechanism or a wider scope under the guise of paraphrase. |
| *Equivalently* | Claims equivalence under the stated conditions, not resemblance or a one-way implication. Check both directions. |
| *Whereas* | Places two claims in contrast along an identifiable dimension. Both claims may remain true; opposition need not mean contradiction. |
| *However* | Marks a contrast, qualification or departure from an expectation established by the preceding passage. Identify that expectation or claim; do not use it merely to change topics. |
| *Nevertheless*, *nonetheless* | Retain the preceding point while asserting something that holds despite it. The apparent obstacle must be identifiable; these words do not introduce a refutation of the preceding statement. |
| *Note that* | Directs attention rather than expressing a logical relationship. Use sparingly when a detail is necessary to interpreting the argument; usually state the detail directly. |
| *Is not to be confused with* | Distinguishes objects the reader has a specific reason to conflate. Name the difference; do not substitute a warning for a definition or repeat an already clear distinction. |

The aim is readable argumentative progression, not a prescribed density or variety of
connectors. Record any newly supplied substantive connection in the working record and
inspect it against the source. When the source does not establish a relation, use neutral
sequencing or flag the gap rather than manufacturing an inference.

---

## 5. Alignment of names

Assess every name and variable that plays a significant role in a statement.

**a. Unsourced convention.** A name taken from convention, with no source behind it, must be
**defined explicitly in our own composition before it is used**.

**b. Sourced.** A name or variable that the preceding context has not defined and that comes
from a specific source or line of thought must be **properly cited** — `("work")`,
`(cf. "work")`, or `(as in "work")`.

**c. Unsourced notation.** Every variable or piece of notation that is not sourced must be
**defined explicitly, in a proper place, before any statement incurs it**.

"Proper place" means the place a reader will already be looking when the notation first
does work, not merely somewhere earlier in the document.

---

## 6. Register, spelling, and citation

*(Added 2026-09-27, the user's rule.)* The dissertation and its outline use **academic
English** and the **APA 7th edition in-text citation standard** throughout. Use **complete
and grammatical sentences**. Spelling and punctuation adhere to **standard British English**.

- **"This paper", never "this dissertation"** (the user's rule, 2026-09-27). The paper refers to
  itself as *this paper* (or *the paper*), in the outline and in the prose drafted from it.
- **Oxford spelling** (the user's choice, 2026-09-27): *-ize* in verbs and their derivatives
  (*normalize*, *maximizer*), with British *-our*, *-re* and *-yse* (*behaviour*, *centre*,
  *analyse*).

- A bullet of the outline is written as a sentence, not as a fragment. A heading is not a
  sentence and is exempt.
- APA 7th in-text form: a work by one or two authors names both every time ("Whittington and
  Bogacz (2017)" in narrative, "(Whittington & Bogacz, 2017)" in parentheses); a work by three
  or more authors is cited as "First author et al." from its first citation onward; every
  citation carries its year.
- **Academic voice and independent phrasing** (the user's rule, 2026-10-30). Use precise,
  idiomatic academic prose. Recast the outline's bullet syntax and source phrasing into an
  argument with a clear purpose for each paragraph; avoid overly verbatim rendering, repeated
  announcements of what the next sentence will explain, and inflated formality. Preserve
  technical names, distinctions, qualifications and attributions. Do not vary a technical term
  merely to avoid repetition or paraphrase a source so freely that its claim changes. Use a
  direct quotation when the exact wording is itself being discussed.

---

# Section 2. Dissertation content organization

**How to use it.** These entries decide where a statement belongs, so they are applied when a
section is planned and whenever content is moved between sections. Re-check them on editing
after Entry 3, because a cut or a move can leave a statement in a section whose scope it
exceeds, or a reference whose target is no longer elaborated where it points.

---

## 7. The introduction states the thesis

*(Added 2026-09-27, the user's rule.)* **An introduction always explicitly states the thesis.**

The thesis is stated as a claim in the introduction's own words, so a reader does not have to
assemble it from the questions the introduction poses or from a later section.

---

## 8. What a background section concerns

*(Added 2026-09-27, the user's rule.)* **A background section only concerns how existing
literature establishes the motivations of the undertaken proposal.**

A description of the proposal's own design (its architecture, its choices, its results) belongs
to the section that proposes or evaluates it. Where a background section has to mention the
design, the mention is brief and carries a pointer under Entry 9.

**A background section is faithful to the literature it reports.** Any divergence of the
proposal from that literature is dealt with in Section 3, not in the background, so a background
section neither qualifies a source's claim on the proposal's behalf nor defends the proposal
against it. *(The user's ruling, 2026-09-27; `revision 2.md`, R2-1, now in `agent/history.md` §26.)*

---

## 9. Pointers

*(Added 2026-09-27, the user's rule.)* **Always add a pointer when referencing contents that
are not elaborated in the present subsection.** A pointer takes a form such as *(see §x;
nbtc x)*, *(cf. §x)*, or *(§x)*. A pointer can point to a preceding section, a subsequent
section, a notebook text cell, or a notebook appendix.

In a background section, a pointer to the proposal names the subsequent section, or the
notebook text cell, that **first formally describes** the design mentioned. A pointer is a
claim about where something is, and it goes stale when that content moves: re-check every
pointer after any move of content (see the Section 2 note above).

**Section references use the section symbol** (the user's rule, 2026-09-28). Every reference to a
section of the paper, in a pointer or inside a sentence, is written with "§": *(see §3.4)*,
*(cf. §§1.2 and 1.4)*, "§4.2, not §4.1, compares …". Headings are not references.

**Notebook pointers use two declared acronyms** (the user's rule, 2026-09-28). The first pointer
to a text cell of `main.ipynb` declares *nbtc* ("notebook text cell 3 of main.ipynb, hereafter
nbtc 3"), and the first pointer to one of its appendices declares *nbax* ("main.ipynb
appendix C, hereafter nbax C"). Every later pointer uses them: *(nbtc 4, Part C)*, *(nbax
B, Locality)*. *(Acronym changed from *nb appdx.* to *nbax*, 2026-11-30, the user's rule.)* (`appendix_E.ipynb`, once named by its file name, was retired to `archive/` on 2026-09-29 and is not cited.)

---

## 10. The notebook and the paper carry different information

*(Added 2026-10-01, the user's rule; `revision 2.md` §17.53, R2-134, now in `agent/history.md` §26.)* **The notebook
text carries different information than the paper.** The notebook focuses on implementation
specifications and the mathematical details that the paper leaves out. **A conjecture is stated in
the paper; in the notebook it is a pointer to the paper.**

- A pointer from the notebook to the paper names the paper: *the accompanying paper (§5.3.1)*. Inside
  a notebook cell a bare "§2" means a section of that cell.
- Where a stipulation rests on the literature, its ground and citation belong to the paper. The
  notebook states the stipulation, in the model's quantities, and points.
- What a conjecture amounts to in the model's quantities (which symbol, which equation, which cell
  varies it) is an implementation fact and stays in the notebook.

---

## Pass checklist

Planning and moving content:

- [ ] Entry 7 — the introduction states the thesis as a claim
- [ ] Entry 8 — each background statement concerns how the literature motivates the proposal;
      design descriptions moved to the proposal sections
- [ ] Entry 9 — every reference to content not elaborated in the present subsection carries a
      pointer, and every pointer resolves; section references use "§"; notebook pointers use
      nbtc / nbax after their declaration
- [ ] Entry 10 — the notebook states no conjecture: each is a pointer to the accompanying paper;
      the notebook holds the implementation and the mathematics the paper leaves out

Drafting:

- [ ] Every claim checked against locality; the non-immediate ones carry their reasoning (1)
- [ ] Every name and notation defined or cited before first use (5)
- [ ] Complete sentences, academic register, British spelling, APA 7th citations (6)

Editing, in order:

- [ ] Entry 2 — assumption ledger written out for each load-bearing claim; verbs matched to it
- [ ] Entry 2c — each statement's status clear: commitment or stipulation; prediction apparent
      without simulation; behaviour shown only by simulation (marked "empirically")
- [ ] Entry 3 — non-serving statements cut; reader-relevant non-essentials reduced to a
      noted fact with our position reserved
- [ ] Entry 4a — demonstratives and pronouns with competing antecedents replaced by referents
- [ ] Entry 4b — each negation frame passed through recoverability, calibration, looseness
- [ ] Entry 4c — each parallel passed through immediacy, then connective
- [ ] Entry 4d — sentence and paragraph progression inspected in continuous reading;
      connectors added only where needed, with their precise relation and assumptions checked
- [ ] Entry 5 — names re-checked, since Entries 2-4 move text across the first-use point
- [ ] Entry 6 — academic voice, independent phrasing, spelling and citations re-checked last
- [ ] Entries 8 and 9 — re-checked after any cut or move under Entry 3
