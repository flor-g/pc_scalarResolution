# Rendering the integrated outline into paragraphs

## Status and resumption point

**Opened:** 2026-10-29, America/New_York. **Current stage:** R15 complete, 2026-11-01: the draft extends through §6.7 and the reference list. R14a, R14b and R14c applied the user's rulings to §§5–6.1 the same day. The draft extends through §6.4, including the §6 opening and the selfref footnote. The reviewed §§0–5 remain an exact prefix. Labels end at (6.2). The overall rendering workflow remains open.

**Next task:** none scheduled. The flow and demonstrative pass (R18) was completed and committed on 2026-11-01. The editing pass (R17) is committed at `8bcb101`. The alignment check (R16) was completed the same day, and the user reverted its restorations as intended omissions (R16a; commit `e6951cf`).

Apply D7–D17 and the R9b concise-condition direction throughout; carry MC25–MC98 forward. F6 is resolved for rendering by A22's later user ruling: deterministic trajectory cost is fixed in advance; the present network lacks an internal mechanism for computing or anticipating that cost. F11 is resolved for rendering: established symmetry is limited to lexical regions and cuts. F12 is resolved for rendering (R14a): the positive width is withdrawn from the first candidate. F14 is resolved for rendering (R14b): each illustration is a complement in a stated domain. No provisional marker remains in the draft. F13 is resolved for rendering (R12a): Eq. (5.5) uses half-open intervals and a cut at \(+\theta_L\) retains the cell of *all*. F18 is resolved for rendering (R12b): the second reading leaves the opposition unresolved. R13 addresses F19 by distinguishing the top-inclusive adjective region from the O-corner region, which excludes the all-cell; their common lower-cut orientation does not make their full regions identical. F15 and F20 are resolved for rendering (R14a): the larger cardinality bounds the scale, and the alternative at an interior cut is the region above the cut; F16 is resolved for rendering (R14b): the extension's claim is limited to the mass-shift floor under the exhaustive reading. F17 is resolved for rendering (R14b): cardinality and the kernel relation answer the symmetry problem, the empty region is not a reading, and the orientation of Eq. (5.5) is stipulated. F10's assertion/opposition distinction is retained in §5.4, item 7. F5 bears on the later discussion of partitives; F8 requires preserving the individual-response exception and auditing the introduction. F20 flags the unresolved use of *all* for an alternative selected by an interior cut; preserve the current wording pending a theoretical clarification. Add the NASA reference identified in R13 when compiling the R15 bibliography. The outline is unchanged. Use the latest checkpoint hashes for resumption.

**Version-control status:** R13a was published through `3b4644b`. The user has requested a commit and push of R14 after this round; the verified batch is ready for that checkpoint. Record the resulting commit below. The broader rendering workflow remains open, and the three unrelated untracked baseline files remain excluded.

## User instruction

> Compile the intergrated_outline.md bullet-points into paragraphs-style and put your result in a draft1.md. Refer to the composition guide.md and to Bogacz.md for writing/composition style. Be careful when you add a connecting-claim that was not in the bulletpoints. Document your work progress in a render_paragraphs.md. In this md, you can flag things/decisions that you are uncertain about to the user. You can also flag things in the bullet-points that you find problematic. You can fix the problems in the draft if you think they are minor and does not require the user' ruling; document any of these changes in render_paragraphs.md; remember do not change the integrated_outline.md file.
>
> To start, plan your rendering process in the render_paragraphs.md and include checkpoints and tasks for alignment inspection. This is a multi-step workflow because of hourly token limit, so you will want to plan your work as such.

## Sources, destinations and baseline

Paths in this record are relative to the repository root, `/Users/flog/Desktop/predictive coding`.

| Role | File | Treatment |
|---|---|---|
| Outline | `thesis_outline/integrated_outline.md` | Read-only source. This is the existing file corresponding to the user's `intergrated_outline.md`. |
| Composition rules | `agent/composition guide.md` | Apply all ten entries, including their prescribed editing order. |
| Style reference | `agent/Bogacz_2017_Free_Energy_Tutorial.md` | Existing file corresponding to `Bogacz.md`; use its explanatory progression, with the composition guide governing spelling and citation form. |
| New prose | `thesis_outline/draft1.md` | Create and extend in inspected batches. |
| Progress and concerns | `thesis_outline/render_paragraphs.md` | Keep the plan, alignment evidence, connecting-claim ledger, corrections and unresolved questions here. |
| Project constraints | `agent/agent.md`; `agent/decisions.md` | Read relevant settled decisions before rendering a technical claim. Historical entries must be read with their subsequent rulings. |
| Technical verification | `main.ipynb` and relevant existing audits | Consult specification, derivations and stored outputs where needed; do not change or execute the notebook merely to render prose. |

The requested standalone progress file is retained here beside the draft's destination. It will not be folded into another history file or used to alter the outline. This follows the user's requested deliverables rather than the general change-record location in `agent/agent.md` §5.3.

Baseline commit: `422ce72`. The working tree already contained these untracked files before this work; leave them untouched and outside any future task commit:

- `agent/audits/2026-10-04-individual-cuts/Expt2.adjTVJ.csv`
- `agent/audits/2026-10-04-individual-cuts/TVJ.judgmentresult.R`
- `thesis_outline/progress_report/SG_longEssay_outline.pdf`

Baseline SHA-256 values:

```text
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
f2de2d94fb55cd5d6e61d72563447271d8efa808ef11aa1a74144e592de212a7  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

Check the outline hash at every saved batch. If a later session finds a changed source, inspect the change and update the alignment inventory; do not overwrite the user's revision or silently continue against the old source.

## Rendering decisions

**D1. Preserve the argument before optimizing length.** The outline's §§0–6 contain 40,170 whitespace-delimited words, including headings and footnotes. The whole file contains 43,987 words, including front matter and references. The outline's table accurately reports the section totals and gives an indicative 20,000-word target. Treat that target as a working aim, not permission to remove distinct claims, counterevidence, assumptions or qualifications. Cut drafting instructions and repeated exposition, combine genuine repetitions, and record substantive consolidation. If fidelity requires exceeding the target, report the actual length and remaining compression options.

**D2. Preserve section numbering and argumentative order.** Keep §§0–6 and their subsection numbers initially so that pointers remain traceable. Turn exposition, numbered arguments and glossary bullets into paragraphs. Retain displayed mathematics and useful numerical or comparison tables where prose would obscure the information. Explain tables in prose; do not use them to retain an outline of unfinished arguments. Keep the reference list and necessary footnotes. Exclude the outline's provenance paragraph, word-allocation table and drafting imperatives from the paper.

**D3. Give each paragraph an argumentative purpose.** Start with the question, claim or object the paragraph develops. Explain its premises, definitions or evidence, then state only the consequence those premises support. Several bullets may form one paragraph, and a long bullet may need several paragraphs. Paragraph boundaries follow the argument rather than the source's list formatting.

**D4. Follow Bogacz's explanatory method without importing content.** The initial style reading covered the tutorial's introduction, §§2–2.3 and discussion. Useful features are the introduction of a problem before its formalization; explicit definition of a symbol where it starts doing work; explanation immediately around equations; progression from a simple case to a more general construction; and stated limits on what an implementation or demonstration establishes. Do not import the tutorial's examples, exercises, neural claims or assumptions into this paper. Consult further tutorial sections when the corresponding architecture material is rendered.

**D5. Keep editorial decisions separate from scientific decisions.** Grammar, antecedents, punctuation, paragraph division and unambiguous pointer repairs are within the authorized minor corrections. A changed premise, interpretation, scope, result, mechanism or theoretical commitment is not merely a copy-edit. Flag such a problem here with its exact site and options; do not silently resolve it. Continue independent sections when one passage needs a ruling. Leave a clearly identified provisional passage or a local unresolved marker rather than inventing a missing argument, and record its status here.

**D6. Preserve the project's naming and claim conventions.** Use “this paper”, academic English with Oxford spelling, APA 7 in-text citations and § references. Keep scalar resolution, scalar implicature and scalar strengthening distinct (decisions C11); distinguish the literal listener, tempered control and learned model (C3); name each prior unambiguously (C12); and preserve the negative-free-energy/ascent convention (C4). Apply the no-sentence-dashes convention (C5). Read later findings in a decision entry before using its older terminology.

These are rendering choices made for this task, not new settled architectural decisions.

**D7. Phenomena and generalization, not ranked demonstrations (user, R1a; terminology corrected by user, R1b).** Do not call the scalar-implicature and adjective comparisons “main” and “secondary” demonstrations or tests. Present them as phenomena to which a model of **scalar resolution** aims to generalize. The broader target is resolution, not implicature. This instruction supersedes the hierarchy in the source's §0 and the older C10 framing for this draft. It does not authorize editing the outline or historical decisions. Generalization is the aim; a shared mechanism is not presumed or claimed merely because the phenomena are discussed together.

**D8. Develop the problem before giving the answer; connect paragraphs by their reasoning (user, R1a).** Introductions should lead from the phenomenon to the explanatory issue, then to the questions that the thesis answers. Do not present the architecture's answers under each question and repeat them as the thesis. Use paragraphs to develop successive steps of the discussion, carrying a specific unresolved issue or established point into the next paragraph. Make the relation explicit when needed: a question about outcomes leaves a question about processing; a process specification raises issues of information access and interaction; limits of a proposal motivate further development. These are different relations, not interchangeable uses of “therefore”. Integrate definitions where they help the argument rather than collecting a second glossary that interrupts it. This supersedes D2's initial retention of the introduction's unnumbered Core terminology and Roadmap subheadings; numbered paper sections remain unchanged.

**D9. Word choice carries theoretical scope (user, R1b).** Scalar resolution is the general process; scalar implicature is one pattern; scalar strengthening is a proposed mechanism. Audit the object of each claim, including broad claims about a model's intended generalization. Correct wording locally rather than replacing these terms globally. D7's earlier “model of scalar implicature” was a scope error and is superseded.

**D10. Introduce locality generally; state the implementation boundary as work still needed (user, R1b).** Introduce locality as a general restriction on the reach of computation, with a pointer to §2.3's comparison of different notions. Leave Bogacz's particular definitions and unit/synapse details to the background. The proposal concerns the free-energy objective and the predictive-coding algorithm; extending its particular specifications to neural circuits requires further empirical work and more detailed implementation specifications. Do not turn the present specification's scope into a claim that neural realization is irrelevant or outside the proposal's scientific purpose.

**D11. Calibrate a qualification to the inference it actually limits (user, R1b).** The account attributes implicature to recurrent settling under local computation. Do not replace that claim with the weaker observation that an architecture happens to satisfy locality and happens to predict implicature. The separate identification issue is that different representations and processes may yield the same pattern: predictive success alone does not establish fidelity to the brain's internal architecture. State the positive explanatory claim first, then identify this many-to-one relation and the empirical discrimination needed. A disclaimer about local computation alone addresses a claim the thesis is not making. Retain boundary conditions and genuine unresolved architectural constraints, but omit or relocate defensive statements that do no work in the current argument.

**D12. Scope limitations to the specified architecture (user, R1c).** The lexical representation is fixed rather than jointly inferred in the present architecture. The relation of the process to the semantic–pragmatic boundary is therefore outside this architecture's present scope. Do not attribute this limitation to joint settlement in general. In later batches, distinguish a property of the implemented form of joint settlement from a claim about every architecture that could use joint settlement.

## Connecting-claim protocol

A conjunction can change the argument even when it adds no technical vocabulary. In particular, “therefore”, “because”, “so”, “explains”, “requires”, “only”, “equivalently”, “demonstrates” and “rules out” need an identifiable justification.

For every paragraph:

1. Identify the source bullets, nested items, footnotes and table rows that it renders. Record the subsection, local item number and opening words; line numbers alone are insufficient after edits elsewhere.
2. Distinguish direct restatement, a relation already explicit in the source, and a newly supplied relation. A neutral transition such as “The next question concerns…” is navigation; saying that one result explains another is a claim.
3. For any new substantive relation, write down both premises and the inference connecting them in the ledger below. Check whether the inference needs an assumption the source does not supply.
4. Include a new connection only when its support is available and its scope is preserved. If the relation is merely plausible, use neutral sequencing, retain it as an explicit open question where appropriate, or flag it for a ruling. Fluent prose is not evidence.
5. Check that a citation still supports the particular sentence attached to it after consolidation. Do not place a citation at the end of a combined paragraph as though it supported every claim in the paragraph.

Routine grammatical joins need not each generate a ledger entry. Every added causal, inferential, explanatory or exclusivity claim does. An existing questionable connection must also be flagged; its presence in a source bullet is not a reason to strengthen it.

### Connecting-claim ledger

R1 introduces no new causal derivation. The following additions or explanatory restatements were checked, including two brief background summaries drawn from elsewhere in the outline rather than from §0's bullets alone.

Use one row per substantive added connection:

| ID | Draft subsection and paragraph opening | Source premises | Proposed connection and any additional assumption | Disposition and inspection |
|---|---|---|---|---|
| J1 | §0, “Scalar interpretation brings together…” | §0's instruction to cite Grice and Chierchia; §§1.1 and 1.4 describe pragmatic and grammatical explanations. | “Pragmatic and grammatical accounts offer different explanations…” makes the citation's role explicit. No claim that these exhaust the available accounts. | Included as a source-supported orientation sentence, with pointers to §§1.1 and 1.4. |
| J2 | §0, “The Rational Speech Act framework…” | §0's citation instruction; §2.1 separates Bayesian inference from predictive coding; §2.4 identifies the theory/implementation gap. | Two brief background summaries provide explicit subjects for Aitchison and Lengyel (2017) and Spratling (2013). | Included with pointers. During revision, removed wording that could imply that these distinctions are identical to Marr's levels. No new inference from those sources to the thesis. |
| J3 | §0, “Three questions organize…” | §3.4 explains that the scalar gradient at m=2 pools products formed at two units; nb appdx. B, Locality, identifies the missing access to their sum. | The parameter update draws on products formed at two units and is not local. | Included as the existing explanation of the existing exception, not a new locality argument. |
| J4 | Core terminology, “Within scalar resolution…” | The source defines implicature as a pattern and strengthening as a proposed mechanism; decision C11 explicitly distinguishes them. | “The distinction keeps the interpretive outcome separate from the proposed mechanism.” | Included as an explanation of the two definitions, with no additional premise. |

## Ordered tasks and checkpoints

The indicative targets below are copied from the outline and are not acceptance requirements. Each rendering batch may be split at a subsection boundary if an hourly allowance becomes tight. Complete the local alignment inspection and save the resumption point before starting another batch. Do not wait for a forced interruption to save work, and do not claim a whole batch complete when only part has been inspected.

| Task | Scope | Current status | Main inspection focus |
|---|---|---|---|
| R0 | Source identification, style reading, baseline and plan | Complete, 2026-10-29 | Correct files; read-only outline; explicit resumable process. |
| R1 | §0, terminology, roadmap and footnote | Complete and revised as R1c, 2026-10-29; F8 retained | Questions before thesis; scalar resolution as general target; general locality; explanatory mechanism versus architectural identification; scoped thesis. Indicative §0 target: 870 words. |
| R2 | §§1.0–1.3 | Complete, 2026-10-29 | Explananda; literal and strengthened meanings; RSA equations and notation; prior sensitivity and the inverse comparison. |
| R3 | §§1.4–1.6 | Complete, 2026-10-30 | Grammatical locality versus neural locality; support/kernel qualifications; alternatives and the symmetry problem. |
| R4 | §§1.7–1.9 | Complete, 2026-10-30; F10 carried forward | Different objects called scales; source attribution; empirical disagreement; synthesis motivating the proposal. Indicative §1 total: 3,620 words. |
| R5 | §§2.1–2.5 | Complete, 2026-10-30 | Stepwise mathematical explanation; correct Bogacz equation references; distinctions among locality conditions; empirical status of framework claims. Indicative §2 target: 1,830 words. |
| R6 | §§3.0–3.3 and attached footnotes | Complete | Forced versus stipulated choices; field domain versus state amplitudes; base world prior; clamp and threshold definitions. |
| R7 | §§3.4–3.7 and remaining §3 footnotes | Complete; §§2–3 reviewed as R7a, 2026-10-31 | Fixed-parameter convergence versus learning; locality exception at m=2; read-outs; precisely scoped comparison with RSA. Indicative §3 total: 2,690 words. |
| R8 | §4 opening; §§4.1.0–4.1.3 | Complete, 2026-10-31 | Hypotheses, baselines, four criteria, specification checks and two footnotes; evidence and flow inspected; MC46–MC52. |
| R9 | §§4.1.4–4.1.7 | Complete, 2026-10-31 | Results, criterion comparisons, gain onset/cost, domain and atom dependence checked; four tables, equations (4.4)–(4.6); MC53–MC58. |
| R10 | §4.2 opening and §§4.2.0–4.2.6 | Complete, 2026-11-01 | Prior translation, fits, matches/mismatches, utility and antonym comparisons verified. Equations (4.7)–(4.10); MC59–MC65 recorded. |
| R11 | §5 opening and §§5.0–5.1.5 | Rendered and inspected; R11a rulings and R11b prose review complete, 2026-11-01 | Scale identity, reversals, symmetry limited to regions/cuts (F11), and two candidates; finite-resolution gap provisional (F12); equations (5.1)–(5.2); MC66–MC71. |
| R12 | §5.2 opening and §§5.2.1–5.2.7 | Rendered and inspected, 2026-11-01 | Equations (5.3)–(5.5); MC72–MC77; user-directed provisional F13/F14 and additional review findings F15–F17. |
| R13 | §§5.3.1–5.4 | Complete, 2026-11-01; checkpoint `f1b3fcb` | Reviewed R12a/R12b; rendered four conjectures, three footnotes and eight derivational tasks. F19 endpoint distinction applied; F12 remains provisional. See R13 alignment and verification below. |
| R14 | §6 opening and §§6.1–6.4 | Complete, 2026-11-01 | Class comparison, halting, cost and algorithmic specification rendered; A22 correction applied; labels (6.1)–(6.2) and selfref footnote checked. |
| R15 | §§6.5–6.7, footnotes and reference list | Complete, 2026-11-01 (R15 entry below) | Limitations and predictions retain their conditions; introspection distinguished from experiments; conclusion aligned with actual results and rulings R14a–R14c. |
| R16 | Whole-draft alignment inspection | Pending | Both-direction coverage; §0/§4/§5/§6 agreement; no new unsupported bridges; no unresolved material issue hidden by polish. |
| R17 | Final composition and mechanical inspection | Pending | Guide's editing order; citations, notation, pointers, footnotes, length, Markdown and immutable-source checks. |

### Mandatory inspection at the end of each rendering batch

**Checkpoint A, forward alignment:** read the source and draft side by side. For every distinct source claim, condition, counterexample, qualification, figure, equation and citation, locate the rendered counterpart. Record intentional mergers or omissions with a reason. A section-level “covered” label alone is insufficient.

**Checkpoint B, reverse alignment:** read every draft sentence back against its source. Classify its content as restatement, supported connection, grammatical repair or unresolved addition. Enter substantive connections in the ledger. Check that possibility has not become necessity, an example has not become a universal result, and a methodological preference has not become empirical evidence.

**Checkpoint C, technical and evidential alignment:** keep an assumption ledger for load-bearing claims. Distinguish commitments, predictions available by derivation, and behaviour established only by simulation; mark the last “empirically” as required by the guide. For a locality claim name the quantities used and where they are available when that is not immediate. Check numerical reports against the relevant stored outputs or recorded audit, not just against a repeated number elsewhere in the outline. If verification is unavailable, record that limit rather than certifying the result.

**Checkpoint D, composition:** edit in the guide's order: significance, necessity, then language. Recheck names and definitions, citation placement and spelling afterwards. Check background boundaries and pointers after any cut or move. Remove residual imperatives such as “Introduce”, “State”, “Report” and “Cite” only after their intended content has been rendered.

**Checkpoint E, handover:** save both files, read back the edited draft, verify the source hash, and append a dated progress entry giving the inspected range, outstanding findings, actual word count and exact next task. Check the boundary paragraph with the preceding batch for repetition and unsupported causality.

### Batch alignment record

The following is the **historical R1 source-to-draft map**, retained to document the first rendering. It is superseded for locating text by the R1a map at the end of this record. Paragraph numbers P1–P9 refer to the original nine paragraphs before Core terminology, T1–T2 to its two paragraphs, and M1–M3 to the original Roadmap's three paragraphs. These labels are audit aids here, not additions to the paper.

| Source subsection and item/opening words | Draft paragraph opening or retained display/table | Treatment: preserved/merged/minor fix/held | Inspection evidence or finding ID |
|---|---|---|---|
| §0 opening bullet 1, “Scalar interpretation requires…” | P1, “Scalar interpretation brings together…” | Preserved | Integration of the four sources of information and inference-test motivation retained. |
| Opening bullet 2, “Introduce the scale…” | P1 | Preserved | Scale, weak compatibility and frequent enriched interpretation retained; imperative removed. |
| Opening bullet 3, “Introduce Marr's distinction…” | P2, “The Rational Speech Act framework…” | Preserved, definitions moved forward | RSA goal and unit-level underspecification; normative/algorithmic scope and exclusion of neural-circuit claim retained; footnote marker retained. |
| Opening bullet 4, “Call the reader's attention…” | P3, “This paper adopts Marr's…” | Preserved | Dependence of each higher level on the lower, observability qualification, boundary claim and adoption despite qualification all remain. F2 checked against revision history. |
| Opening bullet 5, “Clarify how the results…” | P4, “Because that boundary…” | Preserved, condensed | Function difference, non-implementation/non-refutation, no causal demonstration from locality, and the extension's suggested resource account all remain. Inherited connection flagged as F7. |
| Opening bullet 6, “Cite Marr…” | P1–P3 | Rendered as attributed sentences | All six requested works appear; J1–J2 document the added orientation material. No citation-only paragraph. |
| Unbulleted “This paper asks three questions…” | P1 and P5, “Three questions organize…” | Merged | Three-question organization, main demonstration and secondary adjective test retained. |
| Question 1, “What computational constraint…” | P5 | Preserved, explained | Both definitions of locality; local computation's role; one-dimensional counterfactual; two-dimensional exception. J3 supplies the source's brief reason. |
| Question 2, “Is scalar resolution…” | P6, “The second question asks…” | Preserved, qualified | Feedforward definition, clamp, joint solution, no literal-then-pragmatic staging, architectural scope and unresolved boundary retained. MC2 makes the fixed-parameter condition explicit. |
| Question 3, “Can patterns…” | P7, “The third question asks…” | Preserved, pointer corrected | Both pattern claims, parity statement and representation/time/halting questions retained. MC3 corrects the notebook destination. |
| Thesis, first sentence | P8, “The thesis of this paper…” | Preserved, split into sentences | All four components retained: constrained construction, joint settlement, implicature without within-trial competition, and scale-based adjective orientation. |
| Thesis, “Both patterns can arguably…” | P8 | Preserved | Qualified significance and both unbounded-inference motivations retained; no claim that bounded scale proves tractability. |
| Thesis, locality repetition and final implicature condition | P5 and P8 | Merged | Full one-/two-dimensional distinction and unrepaired departure in P5; P8 repeats the exception and keeps the atom and boundary qualifications. |
| “The claims bear on what human…” | P9, “These claims bear…” | Preserved | Need not / would if / might / does not establish what actually occurs all retained. |
| Core terminology, scalar resolution | P1 | Moved to first use | Definition retained before the questions use it. |
| Core terminology, scalar implicature and scalar strengthening | T1, “Within scalar resolution…” | Preserved, joined | Pattern versus proposed mechanism, outside-all criterion and pointers retained; J4 explains their relation. |
| Core terminology, computational-/algorithmic-level theories | P2 | Moved to first use | Both definitions retained beside the RSA example. |
| Core terminology, algorithmic-level peculiarity | P7 and T2, “An algorithmic-level peculiarity…” | Preserved | Definition introduced at first argumentative use; non-causation and unspecified algorithmic questions made explicit in T2. |
| Roadmap bullets 1–3, “§§1 and 2”, “§3”, “§4” | M1, “The background occupies…” | Merged | Each section's role and both evaluation targets retained. |
| Roadmap bullet 4, “§5 proposes…” | M2, “Every claim of the thesis…” | Preserved, clarified | Both motivating findings; additional level; four conjectures; completion of model but outside thesis; Lakatos heuristic; premises and remaining derivations retained. MC4 and F8 record the qualifications. |
| Roadmap bullet 5, “§6 discusses…” | M3, “Finally, §6 discusses…” | Preserved | All seven destinations retained. |
| Footnote `terms`, all definitions and final representation claims | Footnote, “The terms used for the proposal…” | Preserved, condensed | Seven terms, four-level instantiation sequence, process external to proposal, indirect simulation representation and both non-uniqueness claims retained. Notebook pointer uses the declared acronym. |

### Final alignment tasks

- [ ] Every substantive source item has an accounted-for destination or a documented disposition.
- [ ] Every substantive draft addition has support or is clearly flagged as unresolved.
- [ ] §0 and §6 state the same qualified thesis; §4 supplies the cited evidence and §5 remains distinct from implemented results.
- [ ] Local computation is never silently broadened to local plasticity at m=2.
- [ ] State convergence at fixed parameters is never promoted into unconditional learning convergence.
- [ ] Implicature, directional strengthening, mass criteria and mode criteria remain distinct.
- [ ] The closed scale, unbounded logit coordinate and finite grid have their separate roles and limitations.
- [ ] All paper-section and notebook pointers resolve to the stated content; first-use acronym declarations and all footnotes survive.
- [ ] Every in-text work has a reference-list entry; inherited quotations and page numbers remain attached to their original claims.
- [ ] Numerical values, inequalities, signs, parameter settings and qualifications agree with inspected evidence.
- [ ] Paragraphs are complete prose; equations and retained tables are introduced and interpreted.
- [ ] Final length is reported using a stated counting method; any departure from the indicative target is explained.
- [ ] No source, notebook, data, historical record or unrelated working file was changed.

## Findings and questions for the user

These are initial inspection flags, not adjudicated errors. They do not block preparing the draft around them. Add precise findings as the corresponding sections receive their full inspection.

**F1. Length versus coverage.** The 20,000-word target requires approximately halving the substantive outline. A pure paragraph conversion will not itself achieve that. Decision D1 prioritizes faithful rendering and removes repetition before considering omissions. No content has been cut.

**F2. Status of Marr's distinction (§0).** The outline says the three levels are “at best a conjecture”, that “no principled way is known” of drawing one boundary, and that “no better alternative is available”. Those are broad epistemic claims, not just transitions. The roadmap also reserves “conjectures” for the four proposals of §5. Inspect the relevant decisions and source context before rendering this passage. Do not turn the paper's methodological stance into an established literature consensus, or silently change its intended stance. No correction has been made.

**F3. Global locality wording (§§0, 3.1, 3.4, 6.7).** The source explicitly distinguishes local computation from the departure from local plasticity at m=2. Shortening this to “a local predictive-coding model” could conceal the exception. This is a preservation requirement, not an error requiring a new model decision.

**F4. Bounded-scale motivation (§3.2).** The source motivates the closed world scale by avoidance of unbounded inference, but also states that the logit coordinate is unbounded and that grid half-width is stipulated. The rendering must not infer that a bounded domain alone guarantees finite computation or explains the selected truncation. Inspect the exact scope of the motivation in R6 and compare with the limitations in R15.

**F5. Small-domain evidence and the partitive (§§1.1, 6.6).** §1.1 reports competing analyses of the partitive; §6.6 excludes two small-domain experiments from bearing on the least-atom prediction because they use the partitive. The step from partitive form to an entailed exhaustive reading is potentially load-bearing. Inspect its argument and source support before connecting the two passages. Do not silently endorse one reported analysis as settled or describe the author's judgement as experimental validation. No interpretive change has been made.

**F6. Self-inference and cost (§6.3), resolved for rendering in R14.** The source footnote invokes temporal unavailability of completed-trajectory cost. A22’s later user-confirmed ruling rejects that premise for a deterministic system: the cost is fixed in advance, while this architecture lacks an internal mechanism that computes, reads or anticipates it. R14 applies the ruling in the text and footnote, without claiming that Turing, Wolpert or Gödel rules out every internal cost estimate. See MC94 and the R14 source inspection below; the outline remains unchanged.

### Minor-correction log

| ID | Source wording/site | Draft treatment | Reason and effect |
|---|---|---|---|
| MC1 | §0's “Introduce”, “Call the reader's attention”, “Clarify” and “Cite”; glossary bullets | Removed drafting imperatives; turned the questions and answers into paragraphs; moved three definitions to their first use. | Presentation only. Source contents mapped above; no distinct substantive claim omitted. |
| MC2 | Question 2: states “settle jointly as the unique maximizer of one objective” | Added “At a fixed value of the learned parameter”. | Restores the condition explicitly stated in §3.4 and nbtc 3 §§8.1–8.5. Does not change the theorem or imply unconditional learning convergence. |
| MC3 | Question 3: “main.ipynb appendix C … §8” after the maximum/minimum parity claim | Replaced with “main.ipynb appendix F … §7”. | Checked both notebook destinations. C §8 concerns the mode displacement under *some*; F §7 states the exact maximum/minimum parity result and points to C §5 for the parity argument. First declaration of nb appdx. now uses F. Claim unchanged. |
| MC4 | Roadmap: “Two findings go beyond the present architecture”; “Among the statements of this paper…” | “§5 proposes its further development, motivated by two findings”; “Among the paper's own proposals…” | Clarifies that the locality failure is a finding about the present architecture and that the word reservation concerns its own proposals. The existing decision explicitly exempts the discussion of Marr's levels; no new exemption is invented. |
| MC5 | Footnote: “the architecture comprises the simulation together with every convergence and identifiability claim…” and repeated representation wording | Condensed to one sentence per definition and a final pair of representation sentences. | Preserves the source's taxonomy, including its potentially unusual use of “comprising”; no ontological reinterpretation introduced. |

### R1 findings and their disposition

**F2, resolved for rendering.** `thesis_outline/revision 2.md` §21.2 (R2-201, MR-1) records the user's intended position on the boundary between Marr's levels. §22.2's EP-5 explanation explicitly keeps the Marr “conjecture” wording outside the reservation for the paper's four conjectures; §22.5 (R2-212) records application. The draft therefore preserves the position and introduces it as the paper's position. It does not attribute that critical position to Marr. This resolves the apparent terminology conflict, not the wider philosophical question.

**F7, inherited argumentative connection, retained for review.** §0 opening bullet 5 uses the absence of a principled computational/algorithmic boundary as the reason a resource-constrained model need not compute a computational theory's function. The absence of an agreed boundary alone does not specify which functional difference follows. The concrete difference is separately identified in §3.7. P4 preserves the source's connection, which the revision history records deliberately, rather than silently replacing its rationale. A possible future clarification would distinguish the methodological caution from the independent functional comparison. No new causal support has been added, and no ruling is required to continue other sections.

**F8, inherited scope of “not yet … checked quantitatively”.** The §0 roadmap's wording is retained in M2. §5.0 says one prediction of Conjecture II has already been checked against individual responses. `thesis_outline/revision 2.md` §22.5 explicitly notes that the two statements are compatible when the isolated data check is distinguished from an implemented alternatives level. R11/R13 must preserve that exception, and the final audit must ensure the introduction is not read as saying no prediction has ever been checked. No new experiment or quantitative claim was added in R1.

**F9, source pointer repaired.** The Appendix C §8 pointer in question 3 did not target the stated adjective-parity result. MC3 fixes only the draft. The original outline remains unchanged.

### R1 assumption and evidence ledger

| Claim | Status and premises kept | Inspection and limits |
|---|---|---|
| Architecture generated under local computation; no neural-circuit claim | Construction/design commitment, not an empirical discovery | §0, §3.4 and C10; the m=2 plasticity exception is explicit. |
| One utility dimension would meet plasticity constraint; two do not | Derived within the stipulated single-projection reading | Read nb appdx. B, Locality, including “What fails at m>1”; not asserted as a demonstrated biological implementation. |
| Unique jointly settled state | Fixed parameter, clamped lexical field; inference is distinct from parameter learning | Read nbtc 3 §§8.1–8.2 and §8.5; MC2 avoids broadening state concavity to joint learning concavity. |
| Scalar implicature without explicit within-trial competition | Result conditional on atoms and boundary conditions; no inference that locality itself causes implicature | §0 and C10/C11 retain this scope. Detailed §4 numerical/result audit remains R8–R9; no quantitative evidence was newly reported here. |
| Extreme-favouring orientation and entry parity | Orientation available without settlement; parity is a structural relation | Compared §4.2.3's derivation with §4.2.5 and nb appdx. F §7. No claim that parity alone proves the human effect or all network behaviour. No simulation-only magnitude added. |
| Model's significance for human processing | Conditional and possibility claims | All three positive forms and the limit on actual human-processing inference remain. |
| Alternatives level and conjectures | Proposed extension, outside implemented thesis | Compared §5.0 and the roadmap; isolated prediction check distinguished in F8. |

## Progress log

### 2026-10-29 — R0, initial planning

- Located the requested outline and references under their actual filenames. No exact `Bogacz.md` or `intergrated_outline.md` was found in the workspace file inventory.
- Read the composition guide and project working standard; reviewed selected conventions in `agent/decisions.md`, the outline's structure, introduction, selected architecture and discussion passages, and the Bogacz style passages specified in D4.
- Inspected the notebook's cell inventory and architecture preamble. Its 27-cell structure matches the project map. This is not a full notebook verification or a numerical audit.
- Recounted §§0–6; all seven counts agree with the outline's allocation table: 1,747; 7,262; 3,673; 5,406; 9,390; 8,712; 3,980. Total: 40,170, including headings and footnotes, excluding front matter and references.
- Recorded source hashes, the current commit and pre-existing untracked files. Prepared tasks R1–R17 and the per-batch alignment procedure.
- **Acceptance:** the initial planning deliverable is written; no section has yet passed a rendering checkpoint. The full outline, full decision register and numerical evidence have not yet received the planned batch inspections.
- **Next:** R1, beginning with §0 and its relevant settled decisions. Draft words written: 0. Notebook execution: not required or performed. Commit: none; the rendering workflow remains open.

### 2026-10-29 — R1, introduction rendered and inspected

**Instruction:** “good. continue to the next batch.”

- Created `thesis_outline/draft1.md` with §0, Core terminology, Roadmap and footnote `terms`. The draft has nine introductory paragraphs, two terminology paragraphs and three roadmap paragraphs. All argumentative bullets and numbered questions in this batch are now prose.
- Read §0 in full and reviewed the relevant C10/C11 conventions and the explicit rulings on Marr's levels, the thesis and the conjecture reservation. Checked the fixed-parameter theorem, the plasticity exception and the parity pointer against the notebook. Source-paper literature claims were rendered from the supplied outline; this batch did not independently re-audit the external literature.
- **Checkpoint A:** completed the item-level map above, including the opening instructions, all three questions, each part of the thesis, all six terminology items, all five roadmap items and the full footnote. Consolidation removed repeated exposition, not distinct substantive content.
- **Checkpoint B:** reviewed all draft sentences against their source. J1–J4 record the explanatory additions. The inherited causal bridge in P4 is retained and explicitly flagged as F7; the conjecture-check qualification is F8. Neither has been silently settled.
- **Checkpoint C:** recorded the assumption/evidence ledger. The unique maximizer is explicitly conditional on a fixed learned parameter; the plasticity exception is visible; no new simulation magnitude or new empirical result is reported. Detailed evaluation audits remain scheduled for their own batches.
- **Checkpoint D:** completed the significance, necessity and language passes. Definitions were moved to first use where needed; ambiguous references were resolved; APA ordering in the opening multi-work citation was corrected. The six citations requested in §0 and the additional Bogacz, Xiang and Lakatos citations all have entries in the source bibliography. The draft's bibliography is still pending R15.
- **Checkpoint E:** read the draft back and checked its structure, footnote, pointers and source hashes. There are no remaining list markers or drafting imperatives in the draft, no sentence em dashes, and the inline mathematics has matched delimiters. The footnote has one marker and one definition. All forward paper destinations exist in the source outline; final in-draft resolution must wait until those sections are rendered. Notebook destinations used in §0 were inspected, including the corrected F §7 pointer.
- **Length:** 1,477 words including headings and footnote, using whitespace splitting as for the source's 1,747 words. The reduction is 270 words. Body paragraphs alone contain 1,299 words. The batch remains 607 words above the indicative 870-word allocation; further compression is deferred to the whole-draft pass because the introduction retains the thesis's qualifications and the requested terminology and roadmap.
- **Preservation:** outline, composition guide and Bogacz reference match their baseline SHA-256 values. No tracked source file was changed. The notebook and pre-existing untracked files were left untouched. No notebook execution was needed or performed.
- **Draft checkpoint:** SHA-256 `34325fe7f0346c3414ae86ed2576dc7c37d373e0bfdc39b539f8c973587be867`. Commit: none; the overall rendering workflow remains open.
- **Acceptance:** R1 complete as a source-aligned prose rendering, with F7–F8 retained as explicit concerns rather than resolved arguments. R2–R17 remain pending. **Next:** R2, §§1.0–1.3, beginning with the explananda and continuing through anti-exhaustivity.

### 2026-10-29 — R1a, revision following composition feedback

**User instruction:**

> Before proceeding to the next batch, here are some issues:
> there is no need to call demonstrations "main" or "secondary". They are phenomenons that a model of scalar implicature aims to generalize to. Also, in the introduction, direct the discussion to the question itself before reaching the thesis. You can refer to how papers in the literature open their introductions. Secondly, your paragraphs are too fractured and there is not enough language to indicate the progression of issues and/or arguments. Again, look at papers in the literature and optimize your composition style accordingly.

**Diagnosis.** R1 converted the lists into grammatical paragraphs but retained too much of the outline's presentation order. It introduced the architecture in the opening, gave an answer after each question, repeated the answers in the thesis, and then returned to definitions. The paragraph boundaries therefore often separated items without developing the reason for moving from one issue to another. This is a composition problem that the earlier claim-coverage inspection did not detect. Future inspections must assess the progression across paragraphs as well as coverage within them (D8).

**Style sources inspected.** Used the PDF reading skill for read-only text extraction of the two local papers; no PDF was edited or produced. The task concerns prose organization, not page-layout fidelity.

| Source and inspected passage | Composition observation | Use in this revision |
|---|---|---|
| `agent/literature/xiang-kennedy-xu-leffel-2022.pdf`, introduction §§1.1–1.2, printed pp. 9:2–9:7 | Develops threshold determination through examples, explains why the positive form raises uncertainty, then states the truth-condition and communicated-information questions. Each qualification changes the question the reader is considering. | Begin with the interpretive problem and develop its scope before introducing the architecture. Use the adjective phenomenon to broaden the generalization question, not to announce a lesser test. |
| `agent/literature/Chierchia_scalarimplicature_2012.pdf`, introduction, printed pp. 2297–2299 | Announces its aim early, then explains why the empirical issue matters to the semantics/pragmatics division. Successive paragraphs refine the distinction and return to the question it leaves open. Its opening is not identical to Xiang et al.'s. | Make the move from existing explanations to the still-open processing question explicit. Do not copy its ranking of goals or its argumentative conclusions into this paper. |
| `agent/Bogacz_2017_Free_Energy_Tutorial.md`, §1 | Moves from the existing framework to the problem the tutorial addresses, then introduces implementation constraints and explains why they matter. | Introduce locality as a way to formulate a processing question before stating the architecture's answer; keep the distinction between a possible implementation and actual neural realization. |

These are observations about the inspected passages, not claims that the papers follow one mandatory introduction template. No examples or sentences from the papers were copied into the draft. Their terminology and empirical claims are used only where already supported by the outline.

**Changes made.** Removed the main/secondary ranking as explicitly instructed, overriding the older source/C10 hierarchy for the draft. Reorganized §0 into eight connected paragraphs followed by the unchanged terminology footnote. Integrated the short terminology definitions at their points of use and folded the roadmap into the final paragraph. The first four paragraphs now develop the phenomena, existing explanations, processing questions and level-of-description qualification. The fifth introduces the thesis and gives the architecture's answers; subsequent paragraphs develop their significance, limitations and proposed extension. R2 has not begun.

#### Current R1a alignment and progression map

The paragraph numbers below supersede R1's P/T/M labels for the current file. The numbered §0 heading and the `terms` footnote remain; the two unnumbered subheadings are removed under D8.

| Paragraph opening | Source material retained or explicitly revised | Relation to the next paragraph |
|---|---|---|
| 1. “Although *some* is compatible…” | §0's example and scalar terminology; §1.7.4's endpoint-orientation question; user's instruction to frame the phenomena as generalization targets. Removes, rather than euphemistically renames, the main/secondary hierarchy. | Having posed what produces the interpretation, turns to the available explanations. |
| 2. “Existing explanations…” | §0's integration of meaning, alternatives, speakers and world knowledge; Grice/grammatical distinction from §§1.1 and 1.4; RSA goal from §1.2; §1.5.2's separation of content classification from processing architecture. | Identifies the processing question left open by specifying an interpretive outcome. |
| 3. “To address that process…” | Both locality definitions; all three original questions; feedforward-pass definition; algorithmic-peculiarity definition and its non-causal qualification; representation/time/halting issues. The architecture's answers have moved to paragraph 5. | Having formulated the questions, clarifies the status of the levels used to ask them. |
| 4. “These questions use Marr's…” | Computational/algorithmic definitions; all parts of the Marr qualification; Aitchison–Lengyel and Spratling distinctions. | Establishes the need to state the scope of the proposal, then leads to the thesis. |
| 5. “The thesis of this paper…” | All components of the thesis; normative/algorithmic scope without a neural-circuit claim; clamping and fixed-parameter unique maximizer; within-trial competition qualification; scale-based adjective result and parity. Retains MC2 and corrected pointer MC3. | Having stated the answer, examines what its architectural motivations and results establish. |
| 6. “The architectural choices…” | Both unbounded-inference motivations; qualified algorithmic significance; no claim that locality causes implicature; different function from RSA and non-refutation; all three forms of conditional significance for human processing and limit on actual-process claims. | Moves from the reach of the claims to the limits of the present architecture. |
| 7. “The scope of the proposed account…” | Atom/boundary qualifications; unresolved semantic–pragmatic boundary; one-dimensional conditional and two-dimensional failure of plasticity; unrepaired departure; adjective asymmetry; additional level and four conjectures; suggested resource explanation; outside-thesis status, model completion, Lakatos heuristic and derivations still owed. | Uses the two source-stated limitations to motivate further development, then gives the route through the paper. |
| 8. “The paper develops…” | All five original roadmap items' section roles, including §2's elicitation/stipulations and all seven §6 destinations. Detailed §5 status is in paragraph 7. | Closes the introduction with the organization of the argument. |
| Footnote `terms` | Unchanged from R1: seven definitions, the instantiation sequence, the process outside the proposal and both non-uniqueness claims. | Reference only; no new premise. |

All prior source-map items are accounted for by this map. The hierarchy is the intentional substantive departure requested by the user. The new adjective setup and processing bridge are drawn from the existing outline, not invented to make the paragraphs flow.

#### R1a connecting claims and corrections

| ID | Connection or edit | Basis and disposition |
|---|---|---|
| J5 | The opening extends the interpretive question from *some* to gradable adjectives and calls both generalization targets. | User's instruction plus §1.7.4's explicit open question about endpoint orientation. This is an aim for the account, not an assertion that the same mechanism has been established for both phenomena. |
| J6 | Existing explanations lead to a further question about processing. | §1.5.2 states that content classification does not determine processing architecture; §0 and §1.2 state what RSA leaves unspecified. The transition does not say that no account in the literature has an algorithm. |
| J7 | Information access, interaction/order, and patterns produced under those choices form a sequence of questions. | Reorganization of §0's three questions. “Also leaves a question” and “Considering these choices together” mark open issues; they do not claim that locality entails recurrence or a particular pattern. |
| J8 | The qualified level distinction leads to an explicit statement of the proposal's scope. | §0's qualification and its normative/algorithmic/no-neural-circuit scope. This is an expository requirement, not a new result about the model. |
| MC6 | Removed “main demonstration” and “secondary test”. | Explicit user correction, D7. Preserved both phenomena and their evaluation destinations. |
| MC7 | Removed the question-by-question answers before the thesis and integrated Core terminology and Roadmap. | Explicit user correction, D8. Claims are relocated, not omitted; the source-to-draft map above locates them. |
| MC8 / F7 | Removed the causal “Because that boundary cannot be drawn…” bridge. The Marr qualification remains in paragraph 4; the function comparison with RSA is in paragraph 6 and supported by §3.7. | Corrects the relation between two preserved claims under the user's instruction to improve argumentative progression. Does not decide that Marr's boundary can be drawn or that the architecture implements RSA. F7 is resolved as a composition issue in the draft; its prior wording remains recorded above. |
| MC9 | Separated Grice and Chierchia citations so each is attached to the account it supports. | Citation placement only. No new author or theoretical attribution. |
| MC10 | In revision, replaced “a belief that excludes all” with the question of arriving at *some but not all*. | Avoids importing a zero-probability/kernel-exclusion claim into the opening. The paper's operational definition remains the interpretation lying outside the all-region. |

The relation from limitations to the alternatives-level proposal is already explicit in the source roadmap; it is retained in paragraph 7 rather than treated as a newly derived motivation. F8 remains open in the limited sense previously documented: the later treatment must distinguish an isolated checked prediction from a quantitatively implemented alternatives level.

**Acceptance checks.** Read the revised paragraphs in order for progression, then compared them with the original §0 and R1's coverage map. All three questions precede the thesis; descriptions of what the proposed architecture does begin with that thesis. The fixed-parameter qualification, one-/two-dimensional distinction, conditional significance, number-of-atoms qualification and correct parity pointer survive. Definitions are available where used; the nbtc/nb appdx. declarations and footnote still resolve. No new numerical report, mechanism or literature conclusion was introduced. Source-level paragraph order and unnumbered subheadings are intentionally changed; the outline itself is untouched.

**Next:** retain this revised §0 and apply D7–D8 to R2 when proceeding. No work on R2 was performed during this revision.

**Saved checkpoint and preservation.** The revised draft contains 1,559 words including the heading and footnote, or 1,386 words in the eight body paragraphs. It is 82 words longer than R1: this pass adds the development and transitions the user requested rather than treating compression as its aim. Mechanical checks confirm eight body paragraphs, no main/secondary ranking (the filename `main.ipynb` is unchanged), no remaining body lists, matched inline-math delimiters, and one footnote marker/definition pair. The footnote is byte-identical to R1. The draft's SHA-256 is `261c3f77dd427f241ac78f6a2d34d2b545e9cdd86e1b48b8a04ba3e9d70202fd`. The outline remains at its baseline hash; the composition guide, Bogacz reference, PDFs and notebook were not modified. A temporary before-revision copy is at `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r1-revision-h4yd2lqs/draft1-before-revision.md`; it is a session recovery copy, not a permanent repository backup. No notebook execution or commit was performed.

### 2026-10-29 — R1b, terminology, locality and explanatory significance

**User instruction:**

> These are phenomena to which a model of scalar "resolution"(not implicature) should aim to generalize.
> Note that the word choice is very important here. Also, mentioning Bogacz is a bit more specific than needed here (since we haven't even introduced what is a unit), so leave him to the background sections. Frame locality as a general idea, since we will later develop in the background sections how different ideas of locality relate/differ from each other.
> also, this is bad writing style: "The proposal concerns the free-energy objective and the predictive-coding algorithm; it makes no claim at the neural-circuit level." this is an example of understatement because if we don't care about the circuit-level, what is the point? A better way to frame this is that "The present proposal concerns the free-energy objective and the predictive-coding algorithm and does not aim to extend its particular specifications to the implementation level of neural circuits. (in a brief sentence say that making claims about neural-circuits would demand more empirical work and a greater depth of specifications)"
>
> That being said, you should really go about defensive writing carefully, because abuse of it defeats the purpose of the argument. In particular, the sixth paragraph should be reworked given this caveat. You should be more specific about what you are trying to hinge, or whether you should hinge at all. This is a confusing sentence : "The results do not establish that scalar implicature follows from local computation itself; the constraint is adopted, and the architecture satisfying it predicts the pattern." Always think about how a sentence serve our thesis/argument. Also, we were attributing the production of scalar implicature to recurrent settling under the constraint of local computation, not to local computation itself. Of course, other representations (not using recurrent settling or using recurrent settling without local computation) may also predict scalar implicature, so this is a classic many-to-one problem: the predictiveness of a model does not per se prove its fidelity to the internal architecture of the brain. So it would be irresponsible to claim the entailment when the entailment does not hold logically. With this, give more thought to the structure and claims of paragraph 6.

**Diagnosis and governing change.** R1a's defensive sentence in paragraph 6 addressed locality alone, which is not the proposed mechanism. It consequently weakened the account's explanatory claim while failing to state precisely why a prediction cannot identify the brain's architecture. The revision distinguishes production of the pattern within the account from identification of the corresponding process in the brain. D9–D11 record this correction for subsequent batches. The user's instruction is the authority for these changes; they are not presented as mere punctuation fixes or as new empirical findings.

#### R1b change and alignment map

| Site | Change | Source and effect |
|---|---|---|
| Paragraph 1, final sentence | “A model of scalar resolution” replaces “a model of scalar implicature”. | Exact user correction. Preserves the broader explanandum and the distinction among resolution, implicature and strengthening. D7 corrected as well. |
| Paragraph 2, RSA's underspecification | “Individual operations” replaces “individual units”. | Removes premature circuit vocabulary while retaining the claim about what RSA leaves unspecified. |
| Paragraph 3, introduction of locality | General restriction on the reach of computation, with an explicit pointer to §2.3's different notions, replaces the Bogacz/unit/synapse definitions. | User instruction and §§2.3.1–2.3.2. No claim that the different notions are equivalent. Particular definitions remain for R5, where the source develops them. |
| Paragraph 3, algorithmic-level peculiarity | Described positively through representations and operations producing a pattern under resource constraints. | User's mechanism-based framing. Removes the repeated warning about constraints themselves causing the pattern; paragraph 6 now states the relevant inferential limit precisely. |
| Paragraph 5, implementation scope | Uses the user's requested framing and adds the need for empirical work and more detailed neural-realization specifications. | Explicit user addition. Current scope is distinguished from irrelevance of neural circuits. No particular neural implementation or supporting experiment is asserted. |
| Paragraph 6, opening and resource motivation | Attributes implicature to recurrent settling under local computation, then connects the architectural choices to their stated resource motivations. | User's attribution; §§3.1–3.2. The closed scale is described as a bounded domain for scalar values, without implying that its logit coordinate or all computation is bounded. |
| Paragraph 6, architectural identification | Gives the many-to-one relation between architectures and predicted behaviour, followed by the need for discriminating evidence. | Explicit user reasoning, also developed in §2.5 through representation/process mimicry and identifiability. Alternative processes are possible; none is claimed here to have been implemented or evaluated in this work. |
| Paragraph 6, former RSA disclaimers and generic human-processing caveats | Removed from this paragraph. The functional comparison is now pointed to in paragraph 8; the detailed account remains scheduled for §3.7/R7. | Composition decision under the user's request to examine whether a qualification serves the argument. The draft still says the functions differ. It neither calls the architecture an RSA implementation nor claims that the result refutes RSA. The former catalogue of human-processing caveats is replaced by the specific distinction between an explanatory candidate and its empirical identification. |
| Paragraph 7, plasticity exception | Retains the one-dimensional conditional and two-dimensional failure; defines plasticity at the level of parameter learning and defers the unit-level reason to §3.4. | User's request to defer premature unit terminology. Actual limitation retained. “This unresolved departure” connects it directly to the proposed extension instead of adding a separate defensive sentence. |
| Footnote `terms` | “Set out in §2.2” replaces the direct Bogacz citation. | Leaves the particular construction to the background as requested. The taxonomy and notebook pointer are preserved. |

#### Paragraph 6: sentence functions and connecting claims

1. **Explanatory claim:** states the process to which the account attributes implicature, recurrent settling under local computation. It does not claim that every locally computed process produces implicature.
2. **Motivation:** recalls why joint settlement and the closed scale were chosen, with pointers. This is a design motivation, not evidence that the brain adopts those choices.
3. **Significance:** connects “algorithmic-level peculiarity” to identifiable choices of representation and process, keeping the term useful to the thesis.
4. **Empirical question:** identifies the distinct question of whether the architecture represents the brain's internal architecture.
5. **Alternative explanations:** states that other representations/processes may predict the same implicature, including different commitments to recurrence and locality.
6. **Inference limit:** states the many-to-one mapping in the correct direction, from architectures to predicted behaviour. Agreement on a pattern is insufficient to identify which architecture produced human behaviour.
7. **Consequence for inquiry:** gives the constructive task, assessing fidelity through evidence that discriminates among competing commitments.

**J9, implementation extension.** The sentence about empirical work and more detailed neural specifications is a requested addition from the user. It does not assert that a particular empirical programme has already validated the model.

**J10, prediction and identification.** The inference from multiple possible representations/processes to insufficient identification by their shared prediction follows the user's argument and §2.5. The revision does not infer that predictive success is worthless, that the model is unfalsifiable, or that recurrence/locality are necessary in every account. Its boundary conditions still appear in paragraph 7. This replaces the misleading locality-alone disclaimer rather than adding another warning beside it.

**Inspection.** Read all eight paragraphs in sequence and checked the altered claims against §§2.3, 2.5 and 3.7 and the user's correction. Questions still precede the thesis. The intro has no direct Bogacz citation and no unit/synapse terminology in its body; the footnote uses “units and connections” only to define the term network. Local plasticity's actual exception is preserved. The neural-circuit sentence now names the work required for extension. Paragraph 6 has no RSA digression and explicitly supplies the many-to-one reason for its qualification. The fixed-parameter condition, clamped lexical representation, atom/boundary qualifications and corrected Appendix F §7 pointer remain.

**Saved checkpoint.** Eight body paragraphs; 1,571 words including heading and footnote, 1,399 in the body. Draft SHA-256: `ecfc75cb9d1e42e87b7cac2ad6e28e37683de203b510d8f53a0093d79caeecca`. Before-revision session copy: `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r1b-c2yjk0ak/draft1-before-revision.md`. Footnote marker/definition, inline mathematics and declaration-order checks pass. The outline, composition guide and Bogacz reference retain their baseline hashes; the notebook and other source materials were not edited or executed. No commit was made.

**Next:** R2 remains pending. Preserve R1b and apply D7–D11 when rendering later batches; in R5 introduce the particular locality definitions and in R7 develop the functional comparison with RSA where its substance is specified. F8 remains as previously documented.


### 2026-10-29 — R1c, scope of the semantic–pragmatic question

**User correction:**

> This is problematic: The lexical representation is supplied rather than inferred, so joint settlement does not resolve how to draw the semantic–pragmatic boundary (§3.3; nbtc 3 §4).
> Again, it is not joint-settlement, but the joint-settlement implemented in the present architecture. The lexical representation is fixed rather than jointly-inferred, so it is outside the scope of the present architecture how the process relates to the semantic–pragmatic boundary (§3.3; nbtc 3 §4).

**Change:** Replaced the one sentence in paragraph 7 with:

> The lexical representation is fixed rather than jointly inferred, so how the process relates to the semantic–pragmatic boundary lies outside the scope of the present architecture (§3.3; nbtc 3 §4).

**Reason:** The earlier sentence incorrectly made joint settlement the subject of the limitation. The limitation follows from fixing the lexical representation in this particular architecture. The revised sentence also preserves the distinction between being inferred at all and being jointly inferred. This is an explicit user correction of claim scope; no property of other forms of joint settlement is asserted. D12 carries this distinction into subsequent batches.

**Verification:** The draft change is confined to this sentence, with its existing pointers retained. The paragraph 5 description of what settles jointly remains explicitly scoped to the proposed architecture. The outline remains unchanged. R2 has not started.

**Checkpoint:** 1577 words including heading and footnote. Draft SHA-256: `dfc94a84705aeb49c902064176dd7450da34b0aaa56497237a25e4728beaa0c3`. No notebook execution or commit.


### 2026-10-29 — R2, phenomena, scalar implicature and the probabilistic baseline

**Scope and sequence.** Rendered §§1.0–1.3, including all three subsections of §1.3. Followed the planned order: read the source and its later destinations; review the composition guide and Bogacz's problem-to-formalization progression; draft connected paragraphs; inspect source coverage; inspect added connections and assumptions; check notation, references, preservation and the resumption point. The source's headings are retained. The previously corrected introduction and its footnote are unchanged. No work on R3 has been performed.

**Composition.** §1.0 identifies the phenomena and the graded questions asked of them. §1.1 develops the weak/strong meaning contrast, the epistemic step, the behavioural distinction from ignorance, the effects of linguistic form, and the lexical alternative. §1.2 introduces each participant and quantity in the RSA equations as it becomes necessary. §1.3 moves from a mismatch in degree of prior sensitivity to the authors' response, then to the different problem of an incorrect direction of belief change. Longer paragraphs connect related claims rather than reproducing the source's bullet boundaries. “Primary” and “secondary” remain only as the literature's technical names for weak and strong epistemic inferences; they do not rank the phenomena or evaluations.

#### Forward alignment: source to draft

Paragraphs below are counted within their subsection; in §1.2, equation introductions are identified by their openings to avoid treating display breaks as independent arguments.

| Source location and items | Draft location | Inspection |
|---|---|---|
| §1.0, “State what §1 reports”, all four nested patterns, and evaluation destinations | Paragraph 1, “The object of explanation…” | Preserves scalar resolution, the prior-sensitivity qualification, endpoint orientation, disputed coverage by antonyms and the O corner. Explains O as the conventional label. Both evaluations and the conjectures retain their pointers; no demonstration hierarchy. |
| §1.0, graded explananda and remaining literature sequence | Paragraph 2, “These explananda are graded” | Preserves position versus movement and all subsequent topics and destinations. |
| §1.1, defeasibility and the two logical forms | Paragraph 1, “The inference from…” | Cancellation motivates retaining the weak meaning. Defines prejacent and predicate/domain before the logical expressions. Citations and both formulae retained. |
| §1.1, Gricean reasoning and weak/strong epistemic inferences | Paragraph 2, “The Gricean account…” | Preserves Quantity, assertability, ignorance compatibility, additional epistemic step and grammatical exhaustification. The latter is briefly explained and deferred to §1.4. |
| §1.1, ignorance/scalar comparison, all examples and grammatical options | Paragraph 3, “The need for this additional step…” | Retains selective opinionatedness, disjunction contradiction, quiz-host example, cancellation difference and coexistence. Fox remains a secondary citation through Chierchia. |
| §1.1, form of some, all nested contrasts; evaluation pointer | Paragraph 4, “The form in which…” | Retains stress, bare/partitive ratings, non-categorical proper partitivity, numeral example, Barker/Marty disagreement and negation qualification. Does not decide the source of partitivity. Preserves §4.1.2 and nbtc 4 Parts C/D. |
| §1.1, lexical ambiguity and common requirements | Paragraph 5, “A lexical account…” | Retains Gazdar's generalization objection, the same-facts condition on Modified Occam's Razor, weak meaning and embedded enrichment. |
| §1.2, three equations, cost refinement and alpha distinction | Equation sequence and immediate explanations | All three proportionalities preserved. Defines s, u, P(s), truth indicator, listener/speaker distributions, cost and optimality. Distinguishes RSA optimality from the later base-world-prior concentration. |
| §1.2, normalization, unobserved alternatives and scalar inference | Paragraph opening “The speaker distribution…” | States the route from speaker normalization to listener dependence. The proposal comparison is brief and points to §3.7/nb appdx. B. The decrease in all-state probability is qualified as possible, as explained under MC11 below. |
| §1.2, recursion depth and explanatory successes | Paragraph opening “The sequence from…” | Explicitly retains finite or indefinite recursion, the literal stopping point, possible greater depth, reference games and speaker-knowledge tasks. |
| §1.3.1, all four bullets | Both paragraphs | Retains concentrated-prior problem, independently elicited priors, high-prior items, fillers, post hoc flattening objection and task/baseline scope. Keeps the elicitation assumption in view and gives the proposed architecture's lexical-strength dependence only with its evaluation pointer. |
| §1.3.2, latent variable and equation | Paragraph 1 and display | Both settings, elicited/uniform conditional priors, speaker conditional and prior over settings are explicit. No equation term is omitted. |
| §1.3.2, original and repository-only elicitation | Paragraph 2, “The construction of the ordinary prior…” | Preserves one response per participant, 0–15 scale, 12–29 judgements per item, sixteen counts, smoothing, fitted quantities/MSE and all four responses in the second elicitation. Specifies that only best guesses build that second prior; retains 90 common items and the §4.1.1 comparison. |
| §1.3.2, partitive comprehension task and model comparison | Paragraph 3, “The wording…” | Preserves fifteen objects, count judgement, experiment-code attribution, some-of-the scope and §6.6/§3.7 destinations. |
| §1.3.3, anti-exhaustivity, comparison with Degen and experiment | Paragraph 1, “A different liability…” | Separates excessive residual all-state probability from an increase relative to the prior. Preserves conjunctive stimuli, absence of an anti-exhaustive effect, prior-sensitive message choice and encapsulated-model fit. |
| §1.3.3, inferential limit and architecture parallel | Paragraph 2, “The result supplies…” | Gives the positive motivation before the specific limit on identification of a covert operator. Preserves distinct mechanisms, and clarifies the architecture comparison's reference distribution using §4.1.4. |

#### Reverse alignment and connecting claims

| ID | Connection | Support and scope |
|---|---|---|
| R2-J1 | Cancellation raises the question of obtaining the strengthened interpretation while preserving the weak meaning; the lexical option is evaluated against the same requirement. | Directly combines §1.1's first, second and final bullets. Does not assume that cancellation uniquely selects a pragmatic mechanism. |
| R2-J2 | The ignorance comparison makes the epistemic-step issue more explicit. | §1.1 itself supplies selective opinionatedness and the contradiction under disjunction. The closing sentence names the two issues, derivation and distribution, without asserting that either rules out Gricean reasoning altogether. |
| R2-J3 | Differences of form and context matter to the interpretation of implicature evidence. | §1.1's form contrasts and §1.3.2's explicit restriction to some of the. No cross-task equality or new explanation of the partitive effect is assumed. |
| R2-J4 | An unexpected utterance can prompt reconsideration of the ordinary setting in wonky-world RSA. | §1.3.1's applicability claim plus §1.3.2's joint posterior over s and w. Uses “can”; neither arbitrary flattening nor a guaranteed switch to the uniform setting is asserted. |
| R2-J5 | Anti-exhaustivity is a question about direction, distinct from the degree of prior sensitivity. | Explicit distinction in §1.3.3. The architecture parallel is restricted to direction; it does not identify either the mechanism or the baseline distribution with RSA's. |

Other transitions mark the order of questions or restate the source's relations. No additional empirical finding, architectural mechanism, universal claim about joint settlement, or inference from predictive success to neural fidelity has been added. Technical notation for the cited RSA account is local to that account; u here denotes an utterance and must be reintroduced if used for utility later.

#### Minor corrections and points to carry forward

**MC11, RSA's probability decrease is conditional.** The outline's §1.2 says hearing some “consequently reduces” the probability of the all-state. An unconditional claim would conflict with the prior dependence and anti-exhaustivity discussed immediately afterwards. The draft says “can consequently lower”, retaining the familiar mechanism while acknowledging its dependence on the speaker model and world state prior. This is a local calibration supported by §§1.3.1 and 1.3.3, not a new claim that all RSA configurations give the same direction. §1.5.2 supplies further parameter/cost conditions for the later kernel argument; R3 must preserve them.

**MC12, reference distribution for the architecture parallel.** §1.3.3's phrase “a parallel direction” leaves its baseline implicit. §4.1.4 reports positive all-region mass shifts relative to the literal listener, whereas RSA anti-exhaustivity is described relative to the listener's prior. The draft makes the literal-listener reference explicit, restricts the observation to some base world priors, and marks it as empirical. It retains the source's attribution to tempering without claiming that the two models perform the same computation. Detailed controls, contributions and conditions remain for R9.

**MC13, notation and attribution.** Defines the quantities needed to read the four displays; identifies lambda as the optimality notation in the Degen study so it is not mistaken for a new parameter in the present architecture. Uses APA secondary-citation wording for Fox, Gazdar and the Goodman–Stuhlmüller report. The direct quotation about partitivity and the recursion quotations are paraphrased without changing their content. No bibliography entry is added at this stage.

**Length.** This batch expands the source because logical connections, notation and empirical qualifications are expressed in complete paragraphs. The indicative §1 target remains a later compression question; no claim was dropped to force this batch under a fraction of that target. The remaining §1 batches will provide the context for judging repetition.

**Outstanding decisions.** This batch creates no question requiring a user ruling. Barker's and Marty's competing accounts remain reported as competing accounts. The prior-elicitation assumptions and the limits of model identification remain visible in the prose. F8 remains open for the later conjectures batch. The private Goodman–Stuhlmüller reply, encountered during source discovery and marked as outside the paper, supplied no claims to this batch.

#### Acceptance checks and checkpoint

Read the finished subsections in order, then compared them with all R2 bullets and their nested qualifications. Inspected the consequential transitions and the assumptions they require, followed by necessity, antecedents, terminology and citation placement. All four mathematical displays match the source equations apart from spacing and delimiters. Later section destinations were checked in the outline; they remain future drafting work. In particular, checked the square-of-opposition destination (§1.7.2), the all-region mass comparison (§4.1.4), lexical-strength dependence (§4.1.5) and the forthcoming kernel conditions (§1.5.2). Reviewed the existing Degen-prior audit and stored output, which identify 90 common items and two distinct elicited distributions. The audit was not rerun, and this rendering inspection does not claim a fresh independent verification of every literature statement or numerical detail against the original publications. Citations and reported details otherwise follow the outline's supplied source record.

The saved draft contains **3,917 words**, including headings and the existing footnote; **2,340 words** belong to R2 (source R2: 1,925). Inline-math delimiters and all four display pairs are matched; the new batch has no body bullets or sentence em dashes. The R1c introduction and footnote remain byte-identical to the before-batch copy. Draft SHA-256: `ce08b0aafc0264a7ea635cddf4acb23fc3e0314e8ebeba4940c6bfdd23a9e1ad`. Recovery copy: `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r2-mugrpkk7/draft1-before-r2.md`.

The outline retains its baseline SHA-256, `48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9`. The composition guide and Bogacz reference also retain their baseline hashes. Only the draft and this progress record were edited; the notebook was neither changed nor executed, and no commit was made.

**Next:** R3, §§1.4–1.6. Start from the saved draft above and the source coverage plan at the top of this file. Preserve the distinction among resolution, implicature and strengthening and the user's instructions about connected prose and precisely scoped qualifications.


### 2026-10-30 — R3 opened; equation labels and §§1.4–1.6

**User instruction:** “label your equations and continue to the next batch.”

**Plan before rendering.** Add manuscript equation numbers to the four existing displays; render §§1.4–1.6 with both attached footnotes; then inspect source coverage, mathematical assumptions, connecting claims, notation and cross-references. In particular, check the operator/interpretation distinction, the finite-world kernel comparison, support preservation in RSA, and structural candidate generation versus selection. Apply D12 to the architecture's semantic–pragmatic limitation. Preserve existing prose except for the requested equation labels.

**Equation convention (D13).** Number displayed equations by major section and order of appearance: (1.1), (1.2), and so on in §1; restart as (2.1) in §2. Inline expressions remain inline and unnumbered. Use visible LaTeX tags and cite these manuscript numbers when referring back to a displayed formula. Keep source-equation numbers explicitly attributed to their publication or notebook; do not renumber the notebook. This convention implements the user's request and avoids collisions with the notebook's existing equation sequence.

**Initial checkpoint.** Before editing, confirmed the R2 draft hash `ce08b0aafc0264a7ea635cddf4acb23fc3e0314e8ebeba4940c6bfdd23a9e1ad` and the baseline outline hash. Saved the draft and progress record to `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r3-agp5056m/`. The existing unrelated untracked files remain untouched. The first four labels identify the literal listener, pragmatic speaker, pragmatic listener and wonky-world listener, respectively.

**Issues identified before drafting.** §1.6's “the answer is no, because the set exceeds the scale” conflates containing non-scale members with omitting scale members. The rendering will state the supported difference, structural generation rather than scale membership, and retain the distinct filters on use. §1.4.3's conditioning comparison requires a positive-probability event, and its kernel terminology needs the quotient homomorphism, not a claim that a probability measure is a Boolean homomorphism. Both qualifications are explicit in nb appdx. D §6 and will be carried into the prose. The §1.5.1 table's unconditional reduction of all-state probability must also follow R2's MC11: support preservation does not fix the direction of probability change.


#### R3 completion: coverage and progression

**Completed scope.** Rendered all four §1.4 subsections, both §1.5 subsections, §1.6 and the `local` and `contextblind` footnotes. Converted §1.5.1's comparison table to connected prose: its six dimensions now develop the distinction between the location of inference, its inputs and its output. The argument proceeds from exhaustification and its insertion sites to the selection of readings, the representations of world knowledge used for that selection, and what those representations explain about the semantic–pragmatic dispute. §1.6 then develops size, membership, selection and cost as distinct questions about alternatives.

| Source location and opening | Draft coverage | Alignment inspection |
|---|---|---|
| §1.4.1, grammatical accounts and “Define what grammatical names” | Paragraph 1 | Compositional/postcompositional distinction, automatic operations, covert operator akin to only, alternatives and embedded positions retained. Logical form is introduced before its role is used. |
| §1.4.1, mechanism; operator notation and application | Paragraph 2 | Initial non-entailed-alternative definition, symmetry contradiction, innocent exclusion, maximal-set condition, agreement where consistent and some/all example retained. O is explicitly renamed Exh. |
| §1.4.1, context-blindness and encapsulation | Paragraph 3 and contextblind footnote | Contextual variable assignment, grammatical/lexical constraints on alternatives and logical rather than context-relative entailment retained. Footnote preserves the fixed utility prior and residual analogy without inferring a classification of the architecture. |
| §1.4.1, insertion sites and conditional | Paragraph 4 and local footnote | Root/embedded difference, information preference, coherence exception and antecedent/consequent polarity retained. Footnote distinguishes embedded exhaustification, unit/synapse constraints and syntactic dependencies, and reserves judgement on the conceptual resemblance. |
| §1.4.2, all three answers and stated position | Both paragraphs | Strongest Meaning Hypothesis, its restricted comparison class, unresolved upward-entailing cases, plausibility and context-relative contradiction retained. Blindness is attributed to the operator; selection and assessment are distinguished from the operation. |
| §1.4.3, common ground and prior knowledge | Paragraph 1 | Stalnaker attribution, presupposed content resolved against prior knowledge and set/measure distinction retained. |
| §1.4.3, many-to-one mapping and update | Paragraph 2, Eq. (1.5), following explanation | Finite-world scope and support map retained; positive-probability condition and zero-probability exception supplied from the cited notebook construction. |
| §1.4.3, grading and literature connections | Paragraph opening “What the measure adds…” | No ranking from the set alone; probability and nonprobabilistic alternatives; additional rule for ranking readings; RSA literal listener and Yalcin's sets of probability spaces all retained. |
| §1.4.3, kernel | Paragraph opening “The shared exclusion structure…”, Eq. (1.6), following explanation | Restriction map and null propositions explicit. Quotient-homomorphism qualification follows nb appdx. D §6. Equality is restricted to finite W with C equal to support; continuous treatment is deferred. |
| §1.4.4, empirical record and lexical-uncertainty alternative | Whole subsection | All five empirical citations, Hurford/conditional evidence, mixed conclusions and non-unique mechanism retained. Adds a brief sourced explanation of the Hurford argument and places Potts/Bergen citations from §1.5.1 beside the lexical-uncertainty claim. |
| §1.5.1, classification and three criteria | Paragraph 1 | Cross-cutting criteria, stable/unstable classifications, scalar evidence on both sides and three live analyses retained. |
| §1.5.1, six-row comparison table | Paragraphs 2–3 | Locus, embedding, alternatives, world knowledge, kernel and output all rendered. Probability direction is calibrated to R2's MC11; kernel expansion is conditional on previously admitted all-worlds. |
| §1.5.2, derivation and limiting qualification | Opening derivation, Eqs. (1.7)–(1.8) and explanation | Positive finite optimality, finite costs and defined literal conditioning retained. Normalization assumptions made explicit. States outside prior support are separated from false-utterance states. The infinity/optimality statement holds the prior and costs fixed in the some–all comparison and remains a necessary-condition statement, not a sufficient-condition claim. |
| §1.5.2, three consequences of the kernel comparison | Paragraph opening “Reading the comparison…” | Common prior exclusions, regrading versus exclusion, and asymmetric need for a plausibility grading retained. Does not infer that the grammatical account requires probabilities specifically. |
| §1.5.2, combinations, classification and architecture | Final paragraph | Franke/Bergen and Champollion combinations retained; content dependency distinguished from processing stages. Applies the user's D12 correction to the scope of the present architecture. |
| §1.6, minimum/maximum cardinality | Paragraphs 1–2 | Minimal pair, absence of numerical maximum in reviewed proposals, both Katzir substitution sources, lost prejacent-size bound, symmetry argument, numeral competition and RSA's stipulated set retained. |
| §1.6, scale membership | Paragraph 3 | Horn membership, scalar diversity and alternative explanations of rate differences retained. Separates Katzir's generation rule from strength/assertability filtering. Repairs the inference from exceeding a scale to omitting its members. |
| §1.6, selection and cost | Paragraphs 4–5 | Context, structural candidates, competition, relevance, exposure-sensitive accessibility, all four motivations, defeasible alternative-keyed defaults, measured processing cost and §6.3 self-cost question retained. |

#### R3 connecting claims and corrections

**R3-J1, operation to selection.** Different insertion sites supply different readings; this raises the question of their selection and assessment. This connection is already present in §§1.4.1–1.4.2. The draft uses it to carry the argument forward rather than restating the operator's definition in each subsection.

**R3-J2, plausibility to representation.** The appeal to plausibility raises the question of what information a context set supplies. §1.4.3 explicitly answers that grading requires more than a set and a further rule is needed to rank readings. The transition does not infer that Bayesian probabilities are necessary.

**R3-J3, displayed mathematical statements.** Eqs. (1.5) and (1.6) express relations already stated in §1.4.3 and explicitly constructed in nb appdx. D §6. Eq. (1.7) summarizes §1.5.2's positivity derivation; Eq. (1.8) displays its existing truth-set equality using the manuscript's Exh notation. These are expository formalizations, not new model results. All new symbols are introduced at their first use.

**R3-J4, alternative generation versus use.** The progression from size to membership and then selection follows §1.6's four questions. The distinction is independently explicit on Katzir (2007), p. 679. The symmetry argument is scoped to the speaker-reasoning derivation; it is not represented as a general claim that every exhaustification procedure produces an ignorance inference.

**MC14, positive-probability condition.** Eq. (1.5) requires a positive-probability truth set. At zero probability, finite-world context intersection empties the set while ordinary Bayesian conditioning is undefined. The outline abbreviates this condition; nb appdx. D §6 states it explicitly. The draft includes it to prevent the displayed equality from being read outside its domain.

**MC15, the homomorphism associated with a prior.** The zero-probability propositions form the kernel of a quotient homomorphism; P itself is not a Boolean homomorphism. The draft names that map, as nb appdx. D §6 does, and preserves the finite-space restriction. This makes the outline's “kernel of a homomorphism as well” precise without changing its intended comparison.

**MC16, RSA normalizers and support.** The proof now states that candidate literal listeners are defined and that the speaker normalizer is finite and positive on prior support. A zero literal probability at an admitted state gives a zero speaker weight by the limiting exponential; a state outside prior support is excluded for both listeners without requiring a speaker distribution there. This avoids treating an undefined normalization as zero. No result about the architecture or simulation is changed. The comparison table's unconditional probability decrease is replaced by reweighting with preserved support, consistently with §§1.3.3 and 1.5.2; a decrease is not needed for the kernel proof.

**MC17, exceeding a scale does not establish missing scale members.** The source's answer “no, because the set exceeds the scale” is not a valid inference about whether every scale member belongs. The draft retains the supported statements: structural membership can include non-scale candidates; strength and weak assertability filter their use. It does not assert that all scale members must be present or that some must be absent. This is a local logical correction, not a decision between accounts. The outline is unchanged.

**MC18, architectural scope.** The last bullet of §1.5.2 says the full semantic–pragmatic question cannot be resolved until the lexical level is inferred. Following the user's D12 correction, the draft states the limitation of the present architecture: its lexical representation is fixed rather than jointly inferred, so how the process relates to the boundary is outside its present scope. It does not impose lexical inference as a universal prerequisite for answering that theoretical question. The contextblind footnote likewise leaves classification open rather than deriving compositional neutrality solely from a fixed parameter.

**MC19, sourced exposition and page precision.** A short explanation replaces the unexplained name “Hurford-type disjunctions”, using Chierchia et al. (2012), pp. 2309–2310. The Strongest Meaning discussion explains why the matrix and embedded sites are not directly compared, using p. 2327. Katzir's structural operations are cited to pp. 678–679: the discussion begins on p. 678, while definitions (19)–(20) occur on p. 679, rather than p. 678 as the outline says. These are checked exposition/citation repairs, not new empirical findings.

**Outstanding matters.** No new question needs a user ruling before R4. The unresolved classification, alternative-size questions and empirical disagreement remain open in the prose. The finite-world kernel result is not silently extended to continuous spaces. F8 remains for the later conjectures batch. The current length remains above the indicative compression trajectory; full alignment precedes any later reduction in detail.

#### R3 acceptance checks

Reviewed all source bullets, table rows and both footnotes against the finished prose, then reviewed the new connective claims and displayed relations in the reverse direction. Applied the composition guide's order: significance and assumptions, necessity, antecedents and contrasts, notation, citation/register, then placement and pointers. Kept claims about the present architecture brief and pointed to their establishing sections. No new empirical model result or numerical fit is introduced.

Read nb appdx. D §6 and decision A20's corrected proposition-level kernel definition. Checked local primary-source passages in Chierchia et al. (2012), pp. 2298, 2304, 2309–2310, 2314–2315 and 2327, and Katzir (2007), pp. 678–679 and 685. These checks cover the context-blindness distinction, two operator definitions, Hurford argument, parse comparison and structural alternatives. Other literature reports retain the outline's source record; this batch does not claim a fresh source-by-source replication of the entire empirical review. The notebook was read, not executed or edited.

**Saved checkpoint.** The draft contains **7,408 words**, including headings, labels and footnotes. R3 contributes **3,487 words** against 3,248 words in its source slice; the four added tags account for four additional whitespace-delimited items in earlier text. There are eight unique, consecutive equation labels, (1.1)–(1.8). Every displayed equation is labelled, all manuscript equation references resolve, and inline/display mathematics delimiters are paired. Each of the three footnotes has one marker and one definition. R3 contains no outline bullets or sentence em dashes.

Removing just the four equation tags from the previously written portion reproduces the R2 checkpoint byte-for-byte; the introduction is wholly unchanged. Draft SHA-256: `a41d1c9b0e4827bbd9094f4eb1a39b3ce5ad5f40090035a858cf0683a49704f9`. Before-batch draft and progress copies remain in `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r3-agp5056m/`.

The outline retains SHA-256 `48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9`. Only `draft1.md` and this progress record were edited. No notebook execution, source edit or commit was performed.

**Next:** R4, §§1.7–1.9. Continue from the current checkpoint, preserving the equation convention and the terminology/scope corrections. The next available §1 display number is (1.9).


### 2026-10-30 — R4 opened, scales, adjective evidence and borderline cases

**User instruction:** “continue to the next batch.”

**Plan and checkpoints.** Render §§1.7–1.9, retaining all six scale categories, the lexicalization explanation and its symmetry, the adjective-class disagreement, Xiang et al.'s models/materials/tasks/findings, and the distinction between supervaluation and finite-observation accounts. Inspect source-to-draft coverage, then added connections and mathematical or empirical assumptions. Check task-dependent quantities, terminology, citations, section pointers and equation labels. Preserve the existing draft as a prefix and save a resumption point for R5. Before editing, confirmed the R3 draft hash and baseline outline hash. Recovery copies are in `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r4-rwbotw0q/`.

**Source issues identified for inspection.** The scale table's “a scale is a chain” needs to be scoped to linearly ordered scales, since the preceding row allows partial orders. Xiang et al.'s six maximum, six minimum and nine relative adjectives count 21 distinct words per image type, not 24 distinct words: some words recur across the twelve pairs (source p. 21). Their threshold distributions are inferred from truth-value judgements under a linking hypothesis, not directly elicited. Vickers (1989), p. 8, explicitly retains classical truth conditions for connectives after simple assertions receive an interpretation; his distinction concerns affirmative/refutative status. The outline's suggestion that negation of an affirmative assertion cannot itself be affirmed needs qualification, since being refutative does not entail being non-affirmative. These points will be stated precisely and recorded in the completion notes; no architecture or source file will be changed.


#### R4 completion and alignment

**Completed scope.** Rendered §§1.7.1–1.7.4, §1.8 and §1.9. The six-row scale table becomes four paragraphs progressing from alternative generation and expression order to degree structure, measurement and the finite proportion scale. The adjective discussion distinguishes standards from the relation between antonyms, then introduces Xiang et al.'s models and experimental tasks before interpreting the findings. §1.8 distinguishes definite truth, stable atoms and finite-observation evidence. The synthesis brings the open questions back to the account of scalar resolution and points to §2 without claiming that the reviewed literature entails predictive coding.

| Source location | Draft coverage | Inspection |
|---|---|---|
| §1.7.1, opening questions and table rows 1–2 | Paragraph 1 | Identity and membership questions, compatible rather than uniformly rival proposals, Katzir's non-primitive scale and structural membership, Horn/Gazdar linear order, semantic-field condition and Matsumoto's scalarity condition retained. |
| §1.7.1, partial-order and Boolean rows | Paragraph 2 | Hirschberg, Davey/Priestley and entailment order retained. Defines linear/partial distinction and scopes the chain description to linear scales. |
| §1.7.1, degree and measurement rows | Paragraph 3 | Degree/order/dimension triple, tall/short reversal, four endpoint classes and interval notation, lexical membership, measurement types and no ordered-field requirement retained. |
| §1.7.1, final distinctions | Paragraph 4 | Expression/value distinction and finite proportions k/n retained; k and n are introduced. Dense scale remains an idealization. |
| §1.7.2, square and logical relations | Paragraph 1 | Both scales, A/E/I/O labels, none/no convention, contraries/contradictories and modal/connective comparison retained. Makes the domain assumption for contrariety explicit. |
| §1.7.2, lexicalization and explanation | Paragraph 2 | Attributes the generalization to Horn, retains English examples, implicature explanation, reversed-inventory symmetry, negation-count tie-break and Levinson's two steps. |
| §1.7.3, degree semantics and disputed antonym partition | Both paragraphs | Maximum/minimum/relative standards, Rotstein/Winter's total/partial account, moist-towel example and Kennedy/McNally's contrary position retained. No adjudication of the disagreement. |
| §1.7.4, LG/QF | Paragraph 1 | Joint threshold/degree inference and uniform threshold prior in LG; convention/communicative-success distribution in QF; elicited degree priors, rationality parameter and cost retained. |
| §1.7.4, materials | Paragraph 2 | 48 five-image sets, 24 per type, two adjectives per set, 96 items, six/six/nine classes and twelve pairs retained. Clarifies distinct-word count and reuse across pairs from the source. Adjective-relative orientation retained. |
| §1.7.4, experiments and object contrast | Paragraph 3 | Prior elicitation without adjectives, one-choice versus multiple-choice tasks, all three prompts, pooling, separate groups and counterbalancing retained. Object type is not equated with prior sharpness. |
| §1.7.4, findings and open question | Paragraph 4 | Maximum endpoint choices, minimum non-minimal choices, graded relative responses, model successes/limitations, reconstructed endpoint thresholds, semantic-convention conclusion and later evaluation pointers retained. Task and linking-assumption distinctions clarified. |
| §1.8, opening and supervaluation | Paragraph 1 | Positive/negative extensions and gap; truth across precisifications; absence of definite falsity insufficient for definite truth. The finite-observation question is introduced separately rather than identified with a truth-value gap. |
| §1.8, stable atoms | Paragraph 2 | Stability across precisifications, counting/numeral requirement, measurement contrast and scope to nouns retained. |
| §1.8, affirmative/refutative assertions | Paragraph 3 | Finite observations, definitions, open/closed truth sets, boundary inclusion/exclusion and exact-height example retained. Failure to refute is distinguished from affirmation. |
| §1.8, comparison | Paragraph 4 | Supervaluational tautologies and the affirmative/refutative exchange under negation retained. Source wording corrected to respect Vickers's explicit classical truth conditions and avoid an unwarranted universal non-affirmability claim; see F10. |
| §1.9, all five bullets | Both paragraphs | Alternative-based accounts, prior-effect liabilities, grammatical operator versus reading assessment, conditional kernel comparison, remaining questions about alternatives/scales, lexicalization, antonym coverage and unsettled assertions retained. Process-architecture question recalls §1.5.2. |

#### Connections, corrections and review flag

**R4-J1, compatible scale proposals.** The progression among the six categories follows the source's explicit statement that they answer different questions. No claim is made that all scales are measurement scales or that all alternative sets must be linearly ordered. The closing granularity point restates the source's finite k/n argument.

**R4-J2, standards and antonym coverage.** An endpoint convention for a predicate does not itself decide how two predicates' standards relate. This transition makes the existing Rotstein/Winter versus Kennedy/McNally disagreement explicit; it supplies no new explanation of that disagreement.

**R4-J3, borderline cases.** §1.8 opens a further question rather than deriving a truth-value gap from the fact that neither adjective applies. Two contrary predicates can both be false under classical truth conditions; that alone does not establish supervaluational indeterminacy. The draft keeps these claims separate.

**R4-J4, synthesis to §2.** The final sentence is a destination pointer to the framework the paper adopts. The review's unresolved questions motivate specifying representations and operations, but do not logically select the proposed architecture. No new argument from literature disagreement to the truth of the thesis is introduced.

**MC20, chains and partial orders.** The Boolean row describes a scale as a chain, while the preceding row allows partial orders. The draft scopes the chain claim to linearly ordered scales and retains the partial-order option. It does not discard either category.

**MC21, domain assumption in the square.** The all/none contrariety claim assumes a non-empty domain with an intermediate case. Without that assumption the claim that both can be false is not generally available. The draft adds the assumption locally; the inventory and lexicalization argument are unchanged.

**MC22, adjective counts.** The source's six maximum, six minimum and nine relative adjectives are 21 distinct words per image type, organized into twelve pairs with reuse of words. Xiang et al. (2022), p. 21, explicitly lists those words and pairs and states that each pair occurs with two image sets. The clarification reconciles the counts without changing any reported total.

**MC23, posterior judgements versus inferred thresholds.** The outline's “threshold judgements” can suggest a directly elicited threshold task. Xiang et al. (2022), pp. 40–42, distinguish posterior-degree predictions, truth-value judgements and threshold distributions reconstructed under a linking hypothesis. The draft preserves that distinction. For relative adjectives, the source's qualitative posterior description is concentration above the midpoint (p. 27). The outline's “approximately constant increase” is replaced by a graded distribution with that above-midpoint concentration, rather than introducing an unsupported linearity claim. This is a source-reporting correction, not a new model fit or reinterpretation of the architecture's evaluation.

**MC24 / F10, Vickers's negation and the scope of the comparison.** The outline's opening suggests both accounts deny that what is not false is true, and its final sentence says negation of what can be affirmed is not itself affirmable. Vickers (1989), pp. 6–8, distinguishes truth, affirmation and refutation. Page 8 explicitly states that compound assertions follow classical truth conditions once the simple assertions have an interpretation; it then asks whether compound assertions retain affirmative/refutative status. Negation exchanges those classes, but “refutative” does not mean “not affirmative”. The draft therefore preserves the supported contrast: failure to refute does not amount to affirmation, and negation need not preserve affirmative status. It does not attribute a non-classical truth table to Vickers or assert that every negated affirmative assertion is unaffirmable.

**Why F10 is carried forward.** This is a substantive clarification of a literature report, supported by the primary text, not merely punctuation. The proposal later uses affirmability in §§5.1.4 and 5.2.3. Those sections must distinguish the author's proposed interpretation from what follows directly from Vickers, and distinguish an assertion's truth from its finite observational affirmation. The present batch does not decide whether the later mechanism realizes Vickers's account, change the user's proposed opposition-level notion of affirmability, or revise the outline. At R11/R12, inspect the claims about negation, denial and the proposed asymmetry against this distinction; flag any additional premise instead of silently supplying it. No ruling is needed to continue with the independent predictive-coding background in R5.

**Synthesis calibration.** §1.9 preserves R3's finite-world scope and explicit assumption C = support(P), as well as the distinction between a context-blind operator and the contextual selection of readings. The grammatical change of kernel is expressed conditionally, since no further worlds are excluded if the relevant all-worlds were already absent. The semantic–pragmatic question remains open and is not treated as a test uniquely identifying an architecture.

#### R4 inspection and saved checkpoint

Checked every bullet and table row against the draft, then inspected the added transitions in the reverse direction. Reviewed significance/assumptions before necessity, antecedents, terminology, citation placement and section scope, following the composition guide. Kept the objects of the claims distinct: scalar resolution, scalar implicature, threshold distributions, posterior degrees, truth judgements and affirmation/refutation. Model design remains deferred to its establishing sections.

Read Xiang et al.'s local primary source for model differences (p. 11), materials and prior elicitation (pp. 15–17, 21–22), posterior task and qualitative findings (pp. 26–27), and model limitations/threshold reconstruction (pp. 40–43). Read Chierchia (2010), pp. 118–121, for gaps, precisification and stable atoms. Visually inspected the scanned pages 6–8 of Vickers (1989), including the exact-height example and the paragraph specifying classical truth conditions. Other literature attributions retain the outline's supplied record; this is not a fresh verification of every cited work. No notebook code was run and no empirical results were recalculated.

The saved draft contains **9,806 words**, including headings, labels and footnotes. R4 contributes **2,398 words**, against 2,089 words in the source slice. The completed §1 contains **8,229 words**, compared with its indicative 3,620-word target and 7,262-word source. The current rendering prioritizes complete claims and connected exposition; substantial later compression would require a separate whole-section pass rather than piecemeal omission during these batches.

The R3 draft is byte-identical to the new draft's prefix. The eight equation labels and their references remain intact; R4 adds only inline notation. Inline/display delimiters and footnote references are paired. The new batch contains no body bullets or sentence em dashes. Draft SHA-256: `1c23580c02ff95fe7fe9e3ca8b25c9af814eaa55a24c40bd24e9f6826e093238`. Recovery copies remain in `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r4-rwbotw0q/`.

The outline retains its baseline hash `48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9`. Only the draft and this progress file were edited. No notebook execution or commit was performed.

**Next:** R5, §§2.1–2.5; start §2 equation labels at (2.1). Retain F8 and F10 for their identified later batches.


### 2026-10-30 — Flow and academic-register inspection after R4

**User instruction:**

> good. before you continue to the next batch, inspect the flow between sentences and paragraphs. Also, make sure your voice is aligned with standard academic writing. There are certain places where adding logical connectors and "however"s would help guide the reader through the argument structure. Avoid overly verbatim expressions.
> Here are some connectors you might find helpful, but note that each word means slightly different things despite apparent similarity in function:
> consequently; as a result; therefore; hence; thus; that is, ; in other words; equivalently; given ...; because; ... whereas; however; nevertheless; nonetheless; note that; ... is not to be confused with; if we assume ..., then ...;
> ---
> only add connectors when you think the relation between the sentences/paragraphs would not be apparent to the reader without it. Update the composition_guide.md to address flow and the rationale for connectors

**Scope and checkpoint.** Inspected the existing §§0–1 before starting another rendering batch. Updated the existing maintained file, `agent/composition guide.md`, which is the composition guide identified at R0; no duplicate underscore-named file was created. Before editing, verified the R4 draft and original guide hashes and saved the draft, guide and progress record in `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-flow-vvl62kzg/`. This revision is authorized by the user's request to inspect flow and update the guide. It does not reopen the architecture, empirical findings or outline.

**D14, selective connectors and academic voice.** A connector is warranted when it makes a supported relationship clear to the reader, not simply because it is available or conventional in academic writing. Identify the relationship before choosing the expression; first repair order, paragraph purpose and antecedents where necessary. Read the surrounding passage and remove a connector if the relationship is already explicit or the connector implies more than the premises establish. Preserve technical terms rather than varying them for stylistic variety. Recast bullet syntax and repeated metacommentary into idiomatic academic prose without weakening or expanding the source claim.

#### Guide update

Added Entry 4d within the existing language section, preserving all entry numbers. It specifies a four-step inspection of sentence/paragraph progression and a connector table distinguishing inference, outcome, reason, condition, reformulation, equivalence, contrast, concession, attention and disambiguation. In particular, equivalence requires both directions; a condition must remain attached to the conclusion; a contrast is not necessarily a contradiction; and a concession retains the preceding point rather than refuting it. The table covers every expression suggested by the user without prescribing their frequency. Added an academic-voice rule under Entry 6 and corresponding checklist items. The significance → necessity → language editing order remains intact.

#### Draft inspection and edits

| Location | Revision | Relationship or reason |
|---|---|---|
| §0, opening and questions | Shortened the repeated question about some/all; recast the order-of-computation transition as a separate question. | The opening contrast already motivates the question, so an additional therefore and a second statement of the same question were unnecessary. Information access and processing order remain distinct. |
| §0, Marr and architectural identification | Recast “works around present bounds” in academic prose; marked qualified adoption with nevertheless and the move from explanatory claim to architectural identification with however. | Adoption despite the acknowledged qualification; distinction between explaining a pattern and identifying the brain's architecture. The user's sceptical stance and many-to-one argument remain. |
| §0, scope and locality | Replaced the generic scope announcement with a direct statement; connected local computation and the separate plasticity qualification, then the one- versus two-dimensional case. | Explicit contrasts supported by the existing boundary conditions. The lexical representation sentence and neural-implementation scope sentence are unchanged. |
| §1.1 | Clarified the epistemic distinction, marked disagreement over the source of proper partitivity, and combined the announcement of a lexical objection with the objection itself. | Evidence for a reading does not settle its source. The Gazdar argument and all attributions remain. |
| §§1.2–1.3.1 | Marked the distinction between the standard recursion depth and the unconstrained inferential goal; removed an unjustified nevertheless before RSA's explanatory successes; qualified the empirical mismatch more directly. | Recursion depth, explanatory success and scope of the mismatch are separate points. The success statement is not presented as surprising merely because depth is not fixed. |
| §§1.3.1–1.3.2 | Removed a duplicated description of wonky-world inference and replaced a generic paragraph announcement with the actual elicitation procedure. | Applicability of the ordinary prior is already identified as an inferred quantity; no distinct mechanism or result was removed. |
| §1.3.3 | Replaced “Its force is at that level” with the precise model-identification qualification and integrated the architecture pointer into the probability-change statement. | A preference among tested models supports the stated motivation without uniquely identifying a covert operator. The comparison still concerns direction, with different mechanisms and reference distributions. |
| §§1.4.1–1.4.2 | Marked the failure of the initial exhaustification definition under symmetry, the limit of the parse-comparison principle, and the difference between operator blindness and whole-process contextual dependence. Removed repeated question-signposting. | Each contrast has a specific antecedent. On readback, removed a further however from the context-blindness sentence because the sentence already states the distinction. |
| §§1.4.3–1.4.4 | Connected the non-a-priori claim to its existing rationale, made the grading transition explicit, and removed a premature mixed-evidence announcement that the paragraph repeated. | Explanation and evidence remain in their existing order. The mathematical assumptions and all empirical qualifications are intact. |
| §1.5.2 | Changed “These differences also allow combinations” to a concession acknowledging combined approaches. Separated the literature-combination paragraph from the paragraph about processing architecture. | Differences between accounts do not themselves entail that they can be combined; the cited examples establish the possibility. The paragraph break marks a change from combining explanations to what classification leaves unspecified. |
| §1.6 | Replaced “make alternatives do explanatory work” with a direct academic formulation; tied the symmetry paragraph to candidate restrictions; removed nevertheless from the scalar-diversity statement. | A shared membership rule does not predict equal implicature rates, so the variation need not be introduced as a concession. All candidate-generation and filtering distinctions survive. |
| §§1.7.1–1.7.3 | Clarified the shift from expression/proposition order to values, the scope of linearity, the contrast between the square's four corners and lexicalization, and the insufficiency of endpoint standards to settle antonym coverage. | These are existing contrasts or qualifications. Moved the endpoint/partition qualification to the paragraph opening and removed its duplicate at the end. |
| §1.7.4 | Removed the final consequently sentence from the model-description paragraph; marked the remaining mechanism question after the empirical conclusion. | The models' shared prior/parameter features do not establish their difference. Their distinct threshold treatments are already explained earlier in the paragraph. The empirical result still leaves the mechanism open. |
| §1.8 | Joined the measurement qualification to the counting requirement and used whereas to introduce Vickers's different object of analysis. | Stability across precisifications and finite observational evidence are distinct concerns; the sentence does not make the accounts incompatible or alter F10's distinction. |
| §§1.0 and 1.9; formal passages and footnotes | Read for continuity and retained where the relations were already clear. | Inspection does not require inserting a connector at every paragraph boundary. Definitions, formal derivations and the synthesis already provide explicit progression. |

#### Relation audit and preservation

The changes mark relations already present in the source and established draft: qualifications, concessions, contrasts, or the move to a different question. No new causal mechanism, empirical inference or equivalence was introduced. In particular, the revision removes rather than strengthens two potentially misleading connections: differences between accounts do not themselves enable their combination, and shared modelling features do not consequently establish different threshold accounts. The remaining therefore/so/thus claims in altered passages retain their previous premises and conditions. Numerical values and scope conditions have not been compressed away.

Read the revised passages with their adjacent paragraphs and then checked the changes against the before-revision copy. A second pass simplified the empirical qualification, removed one redundant contrast marker and improved the syntax of the context-set rationale. The exact before/after substitutions are retained in the session recovery folder's `edit-ledger.json`; the table above is the durable record of their argumentative purpose. No new literature review was required for this prose-only inspection. The Bogacz introduction was revisited for its progression from existing accounts through a specific limitation to the purpose of a proposal, without copying its wording.

**Verification.** All eight displayed equations, all inline mathematics, all headings and all footnote definitions are byte-identical to the R4 draft. Numeric-token and citation-bearing-parenthesis inventories are unchanged. Equation labels and references still resolve. The user's exact sentence scoping the semantic–pragmatic limitation to the present architecture is preserved, as is the requested neural-circuit scope statement. The draft now contains **9,727 words**, compared with 9,806 before this pass. The reduction removes repeated framing; it is not the deferred whole-section compression pass.

**Current hashes for resumption:**

```text
95bff96a5916f5c4f5af09a8e010cc587cf07f2a24c4563ac5f16f03db21c6af  thesis_outline/draft1.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

The new guide hash supersedes its original baseline for future preservation checks; the original value remains recorded as history. The outline and Bogacz reference are unchanged. Only the draft, the composition guide and this progress record were edited. No notebook execution or commit was performed. F8 and F10 remain open at their designated later checkpoints.

**Next:** R5, §§2.1–2.5, applying the revised guide from the outset. This turn completed the requested flow inspection and guide update; it did not append the next batch.


### 2026-10-30 — Merge §§1.7.3–1.7.4 around adjective-class findings

**User instruction:**

> combine subsections 1.7.3 and 1.7.4. You can consult how paper in the literature summarize preceding studies and use this to rework the content in 1.7.4. We should forefront Xiang et al.'s findings on adjective classes and their respective RSA fit (mention class asymmetry). Then discuss what this study leaves open and expose issues in their result analysis/experiment design (the different behavior of certain portion of subjects) that later becomes relevant to our paper. Do not talk about the problem on elicitation methods yet because that is for section 2. remove design details that does not serve the purpose of our discussion.

**Plan before editing.** This is a scoped revision of R4; R5 remains pending.

- [x] Check Xiang et al.'s primary text for class findings, the direction and task scope of the LG/QF fit asymmetry, reconstructed thresholds and counterbalancing. Consult its literature-review progression and the Bogacz introduction for composition.
- [x] Trace the participant subset to outline §4.2.6, the existing participant audits and the canonical stored Appendix F §11/F.15 results, distinguishing this paper's reanalysis from Xiang et al.'s reported findings.
- [x] Merge into §1.7.3: findings and model fits first, then unresolved threshold/antonym questions and the participant/design qualification. Retain only design facts needed to interpret those points; defer prior-elicitation concerns to §2.
- [x] Inspect every new connection and qualification against its source, especially population averages versus individual judgements and task interpretation versus substantive threshold differences.
- [x] Update existing draft pointers and record the mapping for later batches. Verify equations, footnotes, unrelated prose and the read-only outline; record the final checkpoint.

**Recovery copy:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-xiang-yvwaj1sx/`.


**D15, findings before methods and explicit attribution.** Merge the two outline subsections under draft §1.7.3, “Adjective classes, pragmatic model fits and unresolved questions”. The user's request authorizes removing irrelevant design details and briefly anticipating the participant analysis already established in the outline's §4.2.6 and Appendix F. This preview is explicitly this paper's reanalysis, not a finding attributed to Xiang et al. The two interpretations of the participant subset remain open, in accordance with decision B17 and outline §5.3.2. R5 has not begun.

#### Composition and source alignment

The six paragraphs progress from class findings, through the model comparison and threshold reconstruction, to the unresolved antonym relation and the participant/design qualifications relevant to that relation. Xiang et al.'s own review (§§1.2–1.2.2, pp. 9:6–9:7) distinguishes truth conditions from communicated information before comparing explanations; their discussion (§4, pp. 9:41–9:42) moves from model successes to class-specific weaknesses and the threshold question. These supplied a model for organizing the synthesis, without reproducing their prose. Bogacz's introduction was also consulted for the movement from an established contribution to a specific remaining question.

| Draft paragraph | Evidence and decision |
|---|---|
| 1: class findings and standards | Xiang et al. §2.3.2, p. 9:27, for maximum, non-minimal and above-midpoint choices; the original §1.7.3 and its Kennedy/Kennedy–McNally citations for standards. Preserve the distinction between communicated degrees and threshold locations. |
| 2: model fits and threshold treatment | Xiang et al. §4, p. 9:41, explicitly reports LG weaker for maximum adjectives and QF weaker for minimum adjectives in **truth-value judgements**. Do not extend that asymmetry to every task or claim either model fails an entire class. Model mechanisms remain as in the source outline and Xiang et al. §1.2.2. |
| 3: reconstructed thresholds and open mechanism question | Xiang et al. §4, p. 9:42: maximum thresholds at the maximum, minimum thresholds most often at position 2, stricter endpoint orientation for shapes. The distributions are reconstructed from mean truth judgements under a linking hypothesis. The authors' semantic-convention conclusion and the outline's remaining mechanism question are retained. No criticism of prior elicitation is introduced. |
| 4: antonym relation | Preserve both positions from source §1.7.3: Rotstein–Winter's default complementarity and Kennedy–McNally's entailment. Endpoint orientation alone does not resolve this disagreement. No new position on the disagreement is adopted. |
| 5: participant heterogeneity | Briefly preview source §4.2.6 and canonical Appendix F §11/F.15, with explicit attribution to this paper's reanalysis. The subset contains 9 of 56 retained participants under shapes and 14 of 57 under artefacts: 23/113, approximately one fifth. The selection criterion is a top-only response on at least half of their minimum items answered with an interval; the background summarizes this as “frequently”, leaving the exact criterion to §4.2.6. Their relative interval responses are top-only in 82/82 and 125/131 cases, hence “overwhelmingly”. The reanalysis distinguishes their concentration at the top from the concentration just above zero. Best-fitting-image task interpretation and different substantive thresholds remain alternative readings, not diagnoses. |
| 6: relevance and design limit | Appendix F §11/F.15(e) supports the sensitivity of the aggregate antonym gap: largely removed under shapes, partly retained under artefacts. Xiang et al. §2.2.1, p. 9:22, establishes that a participant never judged both antonyms on the same images. The inference is specifically that the design supplies no direct within-participant judgement of both members on one image; it does not invalidate comparisons of their population response distributions. Pointers identify where the paper evaluates and develops these issues. |

The older participant audit reports the relative-item share as 0.96 for artefacts; canonical F.15 prints 125/131 = 0.95 (rounded to two decimals). The draft uses the qualitative summary common to both and relies on the canonical notebook for the current record. No data or results were altered or recomputed.

#### Deliberate cuts and pointer routing

Removed the inventory of image sets, adjective counts, reuse across pairs and total items; the rationality parameter and utterance-cost inventory; the detailed Experiment 1 prompt/procedure; the full Experiment 3 prompt; and the prior-sharpness comparison. Those details did not advance this subsection's argument. Retained five-image scales to make the first non-zero position intelligible, shapes versus artefacts because the findings differ, multiple acceptance in Experiment 2 because it matters to the participant pattern, and antonym counterbalancing because it limits individual-level interpretation. The study's general elicitation-method concerns remain deferred to §2.5. The full methods inventory need not be reinstated elsewhere merely because it was cut here; later evaluation should introduce only what its argument needs.

Updated the two existing pointers, in §0 and §1.0, to merged §1.7.3. The draft contains no heading or reference to §1.7.4. The outline retains both original headings unchanged. For subsequent batches, source-outline §§1.7.3–1.7.4 map to draft §1.7.3 **only where the destination still covers the subject**. In particular, references to prior-elicitation caveats in source §§2.5 and 4.2.1 must point to §2.5 or to Xiang et al.'s own §2.1.2, not suggest that merged §1.7.3 discusses those caveats. Later methods pointers should be checked against the deliberately reduced background coverage.

#### Connecting claims, uncertainty and inspection

- The fit contrast separates posterior degree judgements from truth-value judgements and names the unequal weaknesses of the two models; it does not turn unequal fits into a unique architectural explanation.
- The transition from threshold orientation to antonymy retains the existing distinction between endpoint standards and complementary truth regions.
- The connection between participant variation and aggregate thresholds follows from the stored participant distributions. It does not assume that the subset misunderstood the task or that its exclusion is justified. Reporting the exclusion's effect is a sensitivity comparison.
- The counterbalancing qualification is newly made explicit here. It prevents the later aggregate gap from being presented as a directly observed judgement by the same individual that neither antonym applies. This is a clarification of the inference available from the design, not a new empirical finding.
- The summary of this paper's reanalysis is an authorized preview of later content. Detailed cut distributions, unimodality tests and model-dependent implications remain in their establishing sections.

Read the merged subsection continuously with the preceding square-of-opposition discussion and the following borderline-case discussion. Checked significance, necessity, then language against the guide. Removed an unnecessary first-paragraph summary connector on readback; made references to Xiang et al.'s own subsections explicit to avoid confusion with manuscript section numbers. The open interpretation of the participant subset is already recorded in B17 and §5.3.2; no new user ruling is required for this revision.

**Verification and checkpoint.** The merged subsection has **729 words**, replacing 810 words across the previous two subsections. The draft contains **9,646 words**. Outside the replaced subsection, only the two section pointers changed; the remainder is byte-identical to the recovery copy. All eight displayed equations, their labels, and all footnote definitions are unchanged. The removed inline rationality parameter belonged to the deliberately cut model-parameter inventory. The outline and composition guide match their prior hashes. Only `draft1.md` and this progress record were edited in this revision. No notebook was executed and no commit was made while the overall rendering workflow remains open.

```text
5e19958f77c018c04c0405f6f619b9c1d1962e0cb7a16bfa1a110ca332b37eeb  thesis_outline/draft1.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

**Next:** R5, §§2.1–2.5, with equation numbering starting at (2.1). Apply D15's pointer mapping and retain F8 and F10 for their designated later checkpoints.


### 2026-10-30 — R5: predictive-coding background, §§2.1–2.5

**User instruction:** “now continue to the next batch”.

**Plan before drafting.** Preserve the completed §§0–1 as an exact prefix and render the next planned batch, including §§2.3.1–2.3.3 and footnote `otherforms`.

- [x] Verify the saved draft, guide and outline hashes; save recovery copies.
- [x] Check the Gaussian definitions and Bogacz's scalar inference, learning, variational bound and local covariance construction against the tutorial and nbtc 2. Distinguish the finite variational bound from the point-estimate objective.
- [x] Inspect the literature passages needed for locality distinctions, weight sharing and elicitation; qualify any broader claim than its evidence supports and record the change.
- [x] Render connected academic paragraphs, preserving citations, contrasts, assumptions and the paper's positive argument. Begin displayed equation labels at (2.1), distinguish source equation numbers, and apply the merged-§1.7.3 pointer mapping.
- [x] Check every source bullet/table row against the draft and every added substantive connection back against its source. Inspect continuity, connectors and academic register in that order after significance and necessity.
- [x] Verify equation labels/references and footnotes, unchanged §§0–1 and outline, then save the checkpoint and R6 resumption instructions.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r5-icxwl_y1/`. The batch does not change the outline, guide, architecture, notebooks or empirical results.


#### Source-to-draft alignment

| Source scope | Draft coverage and inspection |
|---|---|
| §2.1, Gaussian definition and spaces | Eq. (2.1) defines the density and parameters. The prose distinguishes support from parameter space, retains the negative-light-intensity simplification, natural parameters and sufficient statistics, Fisher geometry and the quadratic log-density. All source citations retained. |
| §2.1, Bayesian brain hypothesis | The final paragraph introduces prior–likelihood inference and preserves Aitchison–Lengyel's separation of Bayesian inference from predictive coding. The transition motivates examining a specific construction. |
| §2.2, scalar problem, exact inference and prediction errors | The construction follows Bogacz's sequence. Eqs. (2.2)–(2.6) expose the likelihood/prior, normalization, point objective, gradient/errors and error-node dynamics that the outline describes verbally. The tonic-input weight, local information access and absence of a separate read-out are retained. The error-node fixed-point statement is scoped to a fixed estimate. |
| §2.2, learning, variational objective and approximations | Retains the Hebbian product, trial-dependent learning, variance/precision relation, two decompositions, sign convention, non-finite delta entropy, narrow-Gaussian gradient limit and Laplace alternative. Separates Gaussian generative densities from a possibly non-Gaussian posterior. The hierarchy, transposed weight matrix, covariance inverse and fast error-subsystem assumption remain explicit. |
| §2.3, historical development | Preserves Rao–Ballard's hierarchy/end-stopping, Friston's variational objective and extensions, precision/attention, dynamics, active inference, broader ambition, reception and Bogacz's particular place. No present-architecture design is imported beyond the source's brief pointer. |
| §2.3.1, motives for locality | Preserves both biological and computational motives and every example: subjacency, phase impenetrability, binary Merge, encapsulation, near-decomposability, probabilistic propagation and tractability. Adds the own-weight clarification under MC25. |
| §2.3.2, classification and violations | Converts all six table rows into connected prose. Preserves different motivations and access scopes, the special restriction on learning, misplaced parameters, covariance learning, shared updates and weight transport with later relaxation. Calibrates the comparison and attached footnote under MC26. |
| §2.3.3, weight sharing | Preserves both objections, developmental repetition, common modulation, the Ott and Pogodin alternatives, direction of dependence and the pointer to the architecture's departure. Distinguishes biological observations from simulation results and avoids a universal absence-of-evidence claim (MC27). |
| §2.4, criticisms and empirical scope | Preserves falsifiability/specification criticisms, signed errors, proposed circuit mappings, language oscillations, all three connectomic examples, wiring/computation underdetermination, required linguistic content, unconstrained precision and Gaussian/locality stipulations. Scope of absence claims and Furutachi–Hofer attribution clarified under MC28. |
| §2.5, elicitation and priors | Preserves offline/online measures and citations, response-time versus settlement distinction, three kinds of prior, task/response mapping, the Franke and Xiang evidence and the suspended question. Corrects the explicit/implicit comparison under MC29, qualifies Franke under MC30 and routes the study pointer to merged §1.7.3 while keeping elicitation issues here. |
| §2.5, falsifiability and stipulations | Preserves Popper, Quine, Anderson, model-fit/flexibility citations, Bacon/Duhem, the distinction between non-identifiability and untestability, the observability limit, Marr pointer, Lakatos and the three practices for stipulations. The closing paragraphs lead into §3's declared construction choices. |

#### Equation and connection ledger

| New label | Source and purpose |
|---|---|
| (2.1) | Outline §2.1; Bogacz Eq. (2). Gaussian density with positive variance. |
| (2.2) | Bogacz Eqs. (1) and (3), also nbtc 2. Makes the specified likelihood and prior explicit. |
| (2.3) | Bogacz Eqs. (4)–(5), also nbtc 2. Shows the normalization required by the exact posterior. |
| (2.4) | Bogacz Eq. (6). Names the point-estimate log-joint objective separately from the finite variational bound. |
| (2.5) | Bogacz Eqs. (8)–(12). Defines the errors and state gradient together, with derivative and time notation explained. |
| (2.6) | Bogacz Eqs. (13)–(14). Shows how error nodes recover the stated errors at a fixed estimate. |
| (2.7) | nbtc 2's two decompositions and Bogacz Eqs. (30)–(35). Uses the conventional minimized sign, then explicitly explains Bogacz's maximized negative. |

Only (2.1) was displayed in the outline; the other displays render the source's described operations from the named tutorial/notebook. They introduce no model choice. The learning gradient for the scalar generative weight remains inline, with explicit attribution to Bogacz Eq. (25). Existing source numbers are not renamed. The added local-maximum qualification is already in nbtc 2; the draft does not promise a global optimum for nonlinear mappings. The Gaussian-width limit is restricted to the smooth scalar example, not asserted for every posterior density. No new theorem about the proposed architecture is inferred from these exposition equations.

Connectors were checked by their relation: normalization independent of the estimate licenses dropping it for MAP optimization; Gaussian quadratic terms license linear residual gradients; non-negative KL licenses the variational bound; shared naming does not license equivalence between locality conditions; biological broadcast does not establish pooled shared-parameter learning; response differences do not directly establish belief differences; observational equivalence limits identification without precluding comparative tests. These are supported connections rather than new causal explanations. The neural-circuit paragraph retains the user's positive motivation for eventual implementation work.

#### Corrections, qualifications and concerns

**MC25, local plasticity and a synapse's own weight.** The outline's compact two-activity definition can be read as forbidding any dependence on the synapse's own weight, although Bogacz §2.4 expressly permits it in scalar variance learning. The draft restricts the *activity dependence* to pre- and post-synaptic activity, then states the own-weight allowance. The covariance violation remains dependence on other synaptic weights. This is a clarification of the reference construction, not a relaxation of the present architecture's shared-parameter violation. Apply the distinction when discussing §3.4.

**MC26, locality comparisons and tractability.** The outline says that none of the three violations breaches any other notion and that neither a sum nor matrix inversion affects tractability. Those formulations are too categorical: an access violation does not by itself settle the other restrictions, and computational cost still depends on representation and input size. The draft and `otherforms` footnote make this non-implication precise. The six classes are retained, but “four different forms” is replaced by “several forms”, since the table's information-access category also applies to propagation motivated by computational bounds. No argument relies on a numerical count of forms. Preserve this qualification in later complexity discussion.

**MC27, observed mechanisms versus universal non-observation.** The outline contrasts observed broadcast with a shared plastic weight that “has not” been observed. The cited examples establish the former and do not establish the latter; they do not supply an exhaustive survey of every biological mechanism. The draft states the supported directional distinction and continues to identify the architecture's pooled update as the locality departure. It does not assert a newly established biological impossibility or treat the simulation remedies as observed biological implementations.

**MC28, empirical absence claims and circuit evidence.** The three cited connectomes do not supply a reconstructed language circuit implementing scalar resolution. The draft states that bounded conclusion instead of claiming that no such circuit is known anywhere. Similarly, Gaussianity and locality are presented as stipulations of this construction rather than as a universal assertion that no relevant evidence exists. Furutachi and Hofer (2026) is cited for the unresolved interpretation of sensory prediction-error signals, consistent with its abstract, rather than grouped unqualifiedly among proposed circuit mappings. These changes preserve the argument for more empirical work and greater implementation specificity. A field-wide absence claim would require a dedicated review; it has not been established in this rendering batch.

**MC29, different meanings of explicit/implicit priors.** Direct source inspection found that the outline combines two distinct contrasts. Bévalot and Meyniel compare explicit environmental information with implicitly learned priors and find smaller weights for explicit priors as well as different computations. Thakur et al. classify learners by awareness of learned regularities and compare mechanisms of perceptual bias. The draft now states the two findings separately, preserving the first study's direction of weighting and avoiding the attribution of an explicitly supplied-prior manipulation to the second. Sources: [Bévalot and Meyniel (2024)](https://www.nature.com/articles/s44271-024-00162-w), [Thakur et al. (2021)](https://www.nature.com/articles/s41598-021-95833-7).

**MC30, consistency across elicitation tasks.** Franke et al.'s conclusion is conditional and their model criticism reports discrepancies. The draft uses “suggest broad consistency”, states dependence on link functions and mentions remaining unexplained patterns. It also makes explicit that a latent belief is indexed by participant *and item*. Xiang's prior concerns are verified against pp. 9:19–9:20, including the authors' continued confidence in the task; they are not presented as proof that the prior used in inference differs from the reported prior. The claim that the offline/online discrepancy has not been tested is limited to the studies considered, rather than an unverified field-wide negative.

**MC31, learning and convergence.** The outline's statement that differing observations mean parameters “never converge” is rendered as a description of Bogacz's trial-by-trial learning scheme: parameters fluctuate and expected-zero-update values provide reference points. It is not made a theorem that stochastic learning cannot converge under any learning-rate schedule. This does not alter the later architecture's equilibrated learning protocol or determinacy claims.

These are source-reporting and scope clarifications within the authorized rendering. They do not change the outline, decide among the open interpretations of the adjective data, or modify the architecture. No new user ruling is needed to continue with R6. F8 and F10 remain open for their previously designated sections.

#### Verification and saved checkpoint

Consulted Bogacz's introduction, scalar construction, learning, variational derivation, hierarchy, local covariance construction and discussion, together with nbtc 2. Read Pearl's local-processor passages (pp. 145–146), the Ott, Pogodin and Millidge (2020) abstracts, Franke's model criticism/conclusion and Xiang's elicitation discussion. Online primary-source checks confirmed the distinctions reported above and the cited modern evidence: [Aitchison and Lengyel](https://pmc.ncbi.nlm.nih.gov/articles/PMC5836998/), [Furutachi and Hofer](https://www.annualreviews.org/content/journals/10.1146/annurev-neuro-102124-031410?TRACK=RSS), [MICrONS](https://www.nature.com/articles/s41586-025-08790-w), [Schlegel et al.](https://doi.org/10.1038/s41586-024-07686-5) and [Shapson-Coe et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11718559/). Some direct publisher opens failed; accessible primary-source records/search text supplied the bounded checks. Other supplied citations remain at the outline's evidentiary status: this batch is not an exhaustive new literature review. R15 remains the bibliography/attribution checkpoint.

Read the added prose in sequence and checked it against every source bullet and table row, then inspected the added mathematical exposition and connecting claims in the reverse direction. All §§0–1 are byte-identical to the recovery copy. All fifteen displays carry one unique label, (1.1)–(1.8) and (2.1)–(2.7); the new references resolve, source numbers remain explicitly attributed, mathematical delimiters are paired and footnote references/definitions match. There are no body bullets or sentence em dashes in R5, no duplicate subsection heading, and no obsolete §1.7.4 pointer. No §3 prose has yet been appended.

R5 contains **4,076 words**, including headings, equations and footnote, against **3,673 words** in the source slice and the historical indicative target of 1,830. The additional length principally makes the described scalar construction explicit; this continues the agreed alignment-first rendering, with whole-section compression deferred. The full draft contains **13,722 words**. Only the draft and this progress record were edited; the outline, guide and Bogacz reference retain their saved hashes. No notebook was executed, empirical result recalculated or commit made while the multi-batch task remains open.

```text
560396a4d10fec2343101ab8833a4d85c806614e5a6e9584ff6cde1c5f473259  thesis_outline/draft1.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next:** R6, §§3.0–3.3 and attached footnotes. Start equation labels at (3.1), preserve the finished prefix and apply the R5 qualifications when technical concepts recur.


### 2026-10-30 — R6: proposed architecture, §§3.0–3.3

**User instruction:** “continue to the next batch.”

**Plan before drafting.** Render §§3.0–3.3 and the six attached footnotes (`sigma`, `field`, `ell0`, `gauss`, `neglight`, `muu`). Preserve §§0–2 as an exact prefix and leave §3.4 for R7.

- [x] Verify the saved draft and outline; save recovery copies.
- [x] Check nbtc 3, Appendices A/B/D and settled decisions for the state spaces, sign convention, generative maps, clamp, threshold, projection and learning condition.
- [x] Render connected paragraphs that distinguish construction requirements from methodological stipulations and consequences. Define notation before using it substantively; begin equations at (3.1).
- [x] Inspect source-to-draft coverage and draft-to-source support, including the Gaussian/world-prior distinction, finite-resolution endpoints, conditional locality at one utility dimension and the present two-dimensional departure.
- [x] Inspect flow, citations and pointers; verify numbered displays, footnotes, unchanged earlier prose and outline; record the R7 resumption point.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r6-ymseoe52/`. This batch changes no architecture, notebook, empirical result or source outline.


#### Source-to-draft alignment

| Source scope | Draft coverage and inspection |
|---|---|
| §3.0 | Preserves the methodological preference, three construction choices, conditional asymptote, non-joint-concavity, possibility of small-space exact Bayes, field cost, stiffness and absent halting rule. Explains the objective's sign and corrects the coercivity wording (MC32). |
| §3.1 | Preserves inherited versus additional commitments, listener-side inversion, distinction from RSA recursion, common objective, both locality constraints, Gaussian states, defeasibility, closed-form target and fixed variances. Retains the implemented two-dimensional locality departure. Separates limits on recursion from limits on settling time (MC33). |
| §3.2, representation | Distinguishes real-valued state amplitudes from the scale labelling them; retains the continuous scale, counted points, closed endpoints, Kennedy–McNally classification, logit, threshold as log-gain, Beta mode and grid choices. Defines quadrature before using it and scopes refinement to fixed half-width (MC34). |
| §3.2, field and lexical coding | Preserves all three reasons for the field, the unexamined scalar alternatives, exclusion sets, tautology-to-zero motivation, finite lexical strength, placement of the base world prior and softened literal-listener field. Explains local access separately at each grid node (MC36). |
| §3.2, prior and controls | Preserves the Gaussian distribution over field configurations, non-Gaussian world-prior allowance, positivity requirement, default Gaussian and its motivations. Keeps the literal-listener and tempered controls distinct, including the infinite-variance manipulation. Clarifies the evaluation's use of both Gaussian and non-Gaussian base world priors (MC35). |
| §3.3, chain and threshold | Preserves stipulated levels, fixed clamp, calibrated decoder, zero utterance error, conditional gradient, resolution, endpoint Voronoi cells, threshold formula, default resolution and open learning question. Separates absent exact endpoint coordinates from finite-cell indistinguishability; retains the untested natural-language hypothesis and possible asymmetry under a later alternatives level (MC37). |
| §3.3, utility and objective | Preserves fixed profile and shared gain, Bogacz comparison, conditional locality at one dimension, failure at two, reciprocity, orthonormality, lack of a constant basis component, fixed terminating mean, objective, coupling restriction and zero-coupling exceptions. Defines the projection before stating the coupling condition; scopes constant-shift invariance to that projection (MC38–MC39). |
| Attached footnotes | All six footnotes are rendered and attached to the relevant claims. The fixed versus learned quantities and world-coordinate versus state-amplitude distinctions remain explicit. |

#### Equation and connection ledger

| New label | Source and purpose |
|---|---|
| (3.1) | nbtc 3 §1, Eq. 1; defines logit, its inverse and both domains. |
| (3.2) | nbtc 3 §1, Eq. 2; defines the positive-weight quadrature norm and matrix. |
| (3.3) | nbtc 3 §§3–4, Eqs. 6 and 9; groups the lexical clamp, sampled log base world prior and affine lexical prediction. |
| (3.4) | Outline §3.3; nbtc 3 §4, Eq. 7; prediction chain. |
| (3.5) | nb appdx. A, Eq. A5; makes the half-cell boundary and equivalent threshold formula explicit. |
| (3.6) | nbtc 3 §4; utility-to-field prediction and dimensions. |
| (3.7) | Outline §3.3; nbtc 3 §5, Eq. 13; maximized objective at unit variances. |
| (3.8) | Outline §3.3; nb appdx. C; utility projection used in the learning condition. |

The extra displays expose definitions already supplied by the outline and notebook. They introduce no architectural choice. The connection audit checked that strict concavity and decay at infinity support a unique fixed-gain target; a bounded world scale does not establish bounded settling time; logit translation acts multiplicatively on odds; Gaussian state densities do not force a Gaussian world-coordinate density; finite lexical penalties permit override; and orthogonality to the constant field establishes projection invariance without establishing invariance of the whole architecture. Paragraph transitions follow these relations. No connector is used to infer a natural-language or neural-implementation claim from the mathematical construction alone.

#### Corrections, qualifications and concerns

**MC32, objective sign and coercivity.** Section 2 used conventional minimized variational free energy, whereas the architecture follows the notebook's maximized sign. Section 3.0 now states that transition explicitly, leaving the completed prefix intact. The outline calls the maximized strictly concave quadratic “coercive”. More precisely, the objective tends to negative infinity at large state norm and its negative is coercive. The draft states both facts; the intended existence and uniqueness argument is unchanged.

**MC33, bounds and dynamics.** The outline describes joint settlement and a closed scale as avoidances of unbounded inference. The draft identifies their respective consequences: avoiding recursion over agents and bounding the represented world quantity. Neither establishes a bound on recurrent settling time, particularly given the explicitly absent halting rule. State ascent is qualified by the instantaneous-error limit, consistent with nbtc 3, and fixed-gain state optimization is kept separate from learning. These qualifications prevent unsupported computational guarantees; they do not alter the proposed recurrent process.

**MC34, field truncation and transformed density.** The outline's statement that the grid half-width truncates “the state space” is ambiguous because field amplitudes remain real-valued and unbounded. The draft specifies truncation of the represented coordinate and distinguishes changes in half-width from refinement of node count at fixed half-width. The Beta-mode statement explicitly includes positive shape parameters and the change-of-variable factor. This agrees with the existing `beta_world_prior` definition; it does not assert that every transformed mode lies inside an arbitrarily truncated grid. No grid or prior was changed.

**MC35, base world prior and the literal control.** The outline says the evaluation's base world prior “is not Gaussian”, although the default Gaussian is among the evaluated cases. The draft says the evaluation *includes* non-Gaussian base world priors, preserving the intended independence from Gaussian state assumptions. The infinite-situation-variance literal-listener limit is identified as an algebraic control, since implemented variances remain one. Setting the utility gain to zero alone continues to yield the separate tempered control.

**MC36, lexical residuals.** The outline describes the entry and log base world prior meeting in “one error unit”. The draft states this componentwise: at each node, the corresponding lexical and base-prior values meet that node's situation activity in its lexical residual. This avoids suggesting a single global error unit or a global pooling operation. The same local information-access argument is retained.

**MC37, threshold gradient and clamp.** The vanishing gradient of Appendix A, Eq. A4, is explicitly conditioned on holding the lexical clamp fixed. It is not stated as a total derivative through the threshold-dependent lexical mask. Zero utterance error therefore does not determine the threshold value; the endpoint-cell relation remains a separate stipulation. The draft preserves both the mathematical consequence within the architecture and the additional, untested hypothesis required to extend its resolution limit to language users.

**MC38, conditional plasticity and reciprocity.** Section 3.1 now carries forward §3.3's qualification that locality at one utility dimension depends on treating the fixed profile as one projection with a gain applied at its utility unit. It does not state that reducing the dimension alone satisfies ordinary synaptic locality. Reciprocal fixed profiles require no transport of a learned profile; that observation does not resolve the implemented two-dimensional shared-gain violation. R7 must retain this distinction.

**MC39, definitions before the coupling restriction.** The terminating mean, objective and projection are introduced before the nonzero-coupling condition. The pairing in that condition is explicitly Euclidean in utility coordinates, while the field norm uses the quadrature matrix. Identity and ones-vector notation are defined. This reordering prevents an undefined projection and an ambiguous inner product without changing the restriction or its exceptions.

These are mathematical, source-reporting and scope clarifications within the rendering task. No architecture or result has been changed, and no new user ruling is required for R7. F8 and F10 remain open for their previously designated sections. The whole-draft compression checkpoint remains necessary: R6 alone exceeds the historical indicative target for all of §3, so the target is not being treated as an achieved constraint.

#### Verification and saved checkpoint

Source inspection covered nbtc 3's preamble, state/grid definitions, quantity inventory, fixed quantities, generative model, objective, targets and dynamics; Appendix A's clamp and threshold derivation; Appendix B's objective, coupling, learning protocol and locality discussion; and Appendix D's exclusion coding, constant component and placement of the base world prior. The transformed Beta-density implementation was inspected read-only. Relevant decisions included A4–A6, A21, C9 and C12. No external literature claim was added beyond the supplied references, and no notebook was executed.

The final readback checked every source bullet and attached footnote, then checked the draft's definitions, connections and qualifications in reverse. The earlier §§0–2 are byte-identical to the recovery copy. All 23 mathematical displays have exactly one unique label: (1.1)–(1.8), (2.1)–(2.7) and (3.1)–(3.8). Mathematical delimiters are paired, all ten footnote definitions match references, and R6 contains no body bullets or sentence em dashes. No obsolete §1.7.4 pointer or §3.4 prose is present. The outline, guide and Bogacz reference retain their saved hashes.

R6 contains **2,974 words**, including headings, equations and six footnotes, against **2,876 words** in the corresponding source. The full draft contains **16,696 words**. Only the draft and this progress record were edited in this batch. No empirical result was recalculated and no commit was made while the multi-batch workflow remains open.

```text
fd5c9601d2794b4a3b65365f687c0017750a0730ef2626089f19c1f6f1b2064e  thesis_outline/draft1.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next:** R7, §§3.4–3.7 and the five remaining §3 footnotes. Begin new equation labels at (3.9), preserve the completed prefix and apply MC32–MC39 when the definitions and locality claims recur.

### 2026-10-31 — R7: dynamics, utility basis, read-outs and RSA comparison

**User instruction:** “continue to the next batch”.

**Plan before drafting.** Render §§3.4–3.7 and the five remaining §3 footnotes (`timescale`, `converge`, `sharedgain`, `relay`, `q`). Preserve §§0–3.3 byte-for-byte; begin new equation labels at (3.9).

- [x] Verify the R6 draft and outline hashes, inspect the working tree and save recovery copies.
- [x] Check nbtc 3–5, Appendices B–D, the relevant decisions and Bogacz passages for convergence, shared-gain learning, basis dimensionality, read-outs and the RSA comparison.
- [x] Render developed paragraphs with a clear progression from fixed-gain inference to learning, representational choices and evaluation; distinguish derived claims from observed simulation behaviour.
- [x] Inspect source-to-draft coverage and reverse support, particularly the timescale bound, local-plasticity departure, parity restriction, coordinate-dependent modes and literal-listener limit.
- [x] Inspect sentence/paragraph flow and academic voice; verify equation labels, footnotes, pointers, unchanged prefix and source; record the next checkpoint.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r7-otij8uk7/`. Existing guide changes and unrelated untracked files are left intact. No notebook execution or architectural change is planned.


#### Source-to-draft alignment

| Source scope | Draft coverage and inspection |
|---|---|
| §3.4, dynamics and timescales | Retains error relaxation, the instantaneous-error qualification, slow learning, critical-damping bound, tightening with gain and relative learning rate. Defines the time constants, metric and Hessian before Eq. (3.9). Separates continuous-time convergence from the empirically checked monotonicity of the numerical trajectory (MC40). |
| §3.4, convergence and joint settlement | Preserves strict concavity for every fixed basis and utility dimension, the global fixed-gain target, independence of the Hessian from lexical shape, gain-dependent stiffness and joint inference under the lexical clamp. Retains the distinction between this process and a staged algorithm that could reach the same solution. |
| §3.4, learning and exposure | Preserves the zero-gain start, tempered control, asymptotic reporting, uniform exposure, complementary-pair requirement, some/no pair, additional all entry and proposed pairs at separate levels. Defines the grid kernel and distinguishes accumulation over presentations from simultaneous pooling across utility units (MC41). |
| §3.4, locality | Eq. (3.10) exposes the sum of Hebbian products. Preserves the conditional projection-gain interpretation at one dimension, both grounds for concern at two dimensions, free-matrix alternative and its rescaling problem, failed relay and proposed one-dimensional levels. The biological claim is bounded by the mechanisms reviewed, following MC27. |
| §3.5 | Retains independently adjustable tilt and width, odd ramp, even tail-raising profile, dependence of normalized variance on the coefficient and rest of the field, definite-parity restriction, two pairwise differences and the mixed-parity alternative. The two-column requirement is not generalized to all architectures. |
| §3.6, delta and mode | Distinguishes the posterior over configurations, its delta approximation and a density over the world coordinate. Preserves the field-versus-world-quantity distinction, unimplemented mode selection, single-local-maximum audit, required lateral access, threshold cell, coordinate choice and Beta/MacKay motivation. |
| §3.6, normalized read-out and evaluation | Eq. (3.11) defines the quadrature-normalized density. Retains its stipulated comparative role, local exponentiation/non-local normalization, common mode in the same coordinate, Jacobian dependence, tempering sensitivity, preferred mode position criterion, auxiliary mass criteria and absence of an independent evidential gain from agreement. |
| §3.7 | All seven comparison points remain: no trial-level speaker/alternatives calculation, placement and defeasibility of world knowledge, location of enrichment, tempered literal control, finite exclusion, utility projection versus RSA informativity, and the combined literal-listener limit. Groups them into connected paragraphs; moves the projection/normalizer discussion beside the explanation of enrichment. The RSA formulation and coordinate assumptions are explicit (MC44). |
| Five footnotes | Retains the timescale attribution, contrast with Bogacz's learning, two weight-sharing remedies, relay analogy and read-out convention. Applies the previously recorded correction to the categorical non-convergence wording and scopes the untested remedy to this architecture (MC45). |

#### Equation and connection ledger

| New label | Source and purpose |
|---|---|
| (3.9) | Outline §3.4; nbtc 3 §§7–8.3. Timescale commitment, with the metric definition supplied from nbtc 3 §8. |
| (3.10) | Outline §3.4's sum of Hebbian products; nb appdx. B, Eq. B4, and nbtc 3 Eq. 20. Makes the information required by one gain update explicit. Equality to the gradient is stated after error equilibration. |
| (3.11) | Outline §3.6; nbtc 3 §4, Eq. 12. Expands proportionality into the weighted normalization already used by the notebook; distinguishes density from quadrature mass. |
| (3.12) | Outline §3.7; stationarity of manuscript Eq. (3.7). Decomposes the settled field into the tempered literal component and utility contribution. |

No new inference or learning operation was introduced. The main added explanatory bridge is between the sum over exposure and the sum over utility units: Appendix B explicitly distinguishes them, and the distinction explains why the latter, rather than the inventory sum alone, creates the locality problem. The metric definition is needed to identify the Hessian in the bound accurately. The rescaling explanation is from Appendix B, not a new proof added to the architecture.

The flow inspection followed the guide's order: significance, necessity, then language. Paragraphs progress from the state/error dynamics to their guarantees, from learning to exposure and locality, from the representational motivation to the read-outs, and finally from trial-level alternatives to the differing transformations of a literal field. “However” marks the finite-error departure from instantaneous gradients and the two-unit departure from the one-unit locality argument. Consequence language is used for the explicit product/sum calculation, parity orthogonality, mode preservation and RSA's intermediate-state likelihood. Repetitive defensive sentences about reparameterization and learning were removed where the positive statement already fixes the scope.

#### Corrections, qualifications and concerns

**MC40, convergence, monotonicity and numerical steps.** The outline's convergence statement is rendered with the notebook's explicit domain: positive error/state time constants at a fixed gain. The damping restriction makes the modes non-oscillatory, while monotonic ascent under the implemented start is an empirical result of the audited inferences. The bound is not presented as sufficient by itself. The metric definition prevents interpreting H as the unweighted coordinate Hessian. The statement that no independent learning step size is introduced is restricted to the continuous-time architecture; it does not deny the numerical integrator's discretization. No timescale or integration choice changed.

**MC41, what is pooled, and when.** The gain equation is written for one presentation with equilibrated errors, and the situation residual is defined explicitly. The exposure sum and the utility-unit sum are distinguished using Appendix B's discussion. The grid kernel is defined as the complementary indicator rather than left as unexplained linear-algebra notation. Non-uniform exposure *can* change the asymptote; the draft does not claim that every possible reweighting must change it. These additions explain existing assumptions and preserve the two-dimensional plasticity violation.

**MC42, free-matrix degeneracy.** Appendix B supplies a rescaling that preserves predictions while improving the objective if a settled utility state has a component orthogonal to the terminating mean. The draft describes that unbounded direction of improvement and its obstruction to a finite maximizer, rather than claiming a theorem that every numerical learning trajectory must diverge. It uses the mean's *direction*, consistent with the derivation's span/orthogonal-complement decomposition, rather than treating “ray” as a restriction to positive multiples. The scalar restriction and conditional determinate target are unchanged.

**MC43, approximate posterior, density and modes.** The delta is stated as an approximation to the posterior over configurations, not the exact posterior. The normalized read-out is a separate density over the world coordinate. Consequently, the exclusion comparison uses positive *density* at a represented node, with quadrature mass explicitly defined, instead of assigning positive probability to a single point of a continuous variable. A coordinate change *can* move the mode; it need not do so for every density. The single-local-maximum claim stays limited to the audited configurations under some. No claim that the network already selects the mode has been introduced.

**MC44, scope of the RSA comparison and the prior's logarithm.** Claims about hard exclusion and absence of a lexical-strength parameter are scoped to the truth-conditional RSA formulation introduced in §1.2, rather than all possible RSA extensions. The intermediate-state comparison states positive speaker optimality and relevant prior support. The source's “not the product of Bayes' rule” is rendered as failure to equal the particular untempered literal conditioning under comparison; it is not a claim that the read-out cannot have any Bayesian interpretation. In the common limit, it is p0 = exp(ell0), expressed on the same coordinate and measure, that corresponds to RSA's world state prior; ell0 is its logarithm. **Carry this correction into §4.1.1**, where the source repeats the identification of ell0 with P(s).

**MC45, footnote scope and prior qualifications.** The `converge` footnote applies MC31: Bogacz's trial-by-trial updates and expected-zero-update values are described without a universal assertion that observation-driven learning never converges. The `sharedgain` footnote says the local-equalization remedy has not been tested *here* for the two profiles, rather than claiming an exhaustive absence of such tests. The `q` footnote points back to §2.2's limiting interpretation of the delta, retaining the distinct additional status of the normalized read-out.

These are clarifications of definitions, mathematical scope and source attribution within the authorized rendering. No new empirical result, model parameter or architectural decision was introduced. No new user ruling is required before R8; F8 and F10 remain open at their assigned later sections. Section 3's length still requires consideration at the full-draft compression pass: it now contains **5,705 words**, against the historical indicative target of 2,690.

#### Verification and saved checkpoint

Read the relevant parts of nbtc 3–5 and Appendices B–D, including the convergence metric and three distinct guarantees, the exposure protocol, shared-gain and relay arguments, parity result, coordinate-dependent mode and normalization. Revisited Bogacz's exact/approximate inference exposition, delta derivation and local-plasticity discussion as the composition and attribution reference. Checked the current decisions, including later qualifications and supersessions in A9–A13, A16, A18 and B13, and reread §1.2's RSA definitions before writing the comparison. The draft uses no new external literature finding; the named citations retain their source/earlier-batch evidentiary status.

Source-to-draft and reverse alignment are complete for every §3.4–§3.7 bullet and all five footnotes. The completed §§0–3.3 are byte-identical to the recovery copy. All **27** displays have one unique label, ending at (3.12), and their mathematical delimiters are paired. All **15** footnote definitions match their references. New prose has no body bullets or sentence em dashes; headings are unique, no obsolete §1.7.4 pointer remains, and §4 has not been appended. Source, guide and Bogacz hashes are unchanged.

R7 contains **2,732 words**, including headings, equations and footnotes, against **2,529 words** in the corresponding source slice. The complete draft contains **19,428 words**. Only `draft1.md` and this progress record were edited in this batch. Notebook source and outputs were read without execution or modification; no results were recalculated. The multi-batch workflow remains open, so no commit was made.

```text
44cd06fe448ce561af5247d353770fac24c9c88480bed27a9f1009e8fab52d55  thesis_outline/draft1.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next:** R8, the §4 opening and §§4.1.0–4.1.3 with their attached footnotes. Begin equation labels at (4.1). Verify quoted quantities against stored evidence; preserve distinctions among the literal listener, tempered control and learned model, and between mode position, mode shift, mass position and mass shift. Keep the finished prefix unchanged.


### 2026-10-31 — R7a: academic prose and caveat review of §§2–3

**User instruction:** Review §§2–3 against all earlier caveats, enforce academic English, replace abrupt contrasts such as “It is a restriction of this architecture, not of Bogacz's …” with a developed comparison, and apply the agent guidance against ambiguous or overused “it”.

**Plan before editing.** This review precedes R8 and does not extend the draft.

- [x] Locate the pronoun rule in composition guide Entry 4a and reread the prior caveats D7–D12; save recovery copies.
- [x] Read all of §§2–3 for claim scope, defensive qualifications, paragraph progression, academic voice and reference words.
- [x] Revise paragraphs and transitions where needed, naming the relevant quantities or claims instead of relying on ambiguous pronouns. Keep substantive qualifications and equations intact.
- [x] Compare against the saved prose and source to confirm that no technical condition or attribution was lost or strengthened.
- [x] Verify equation/footnote integrity, unchanged §§0–1 and outline, then record the current R8 checkpoint.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-review23-w0hv60ty/`. Only the draft and this review record are to change. The composition guide already states the requested rule and needs no amendment.


**D16, explicit referents and developed qualifications (user, R7a).** Apply composition guide Entry 4a throughout subsequent batches. When several quantities, statements or processes could be the referent of “it”, “its”, “this”, “that”, “these” or “the latter”, name the intended referent or restructure the sentence. A clear possessive remains acceptable; word substitution alone is not the objective. Present an architecture-specific restriction through its substantive comparison, for example “the restriction is specific to the reported optimum … whereas Bogacz's construction …”. Use “Note that” selectively to direct attention, not as a general replacement for “It is”. Preserve necessary qualifications, but integrate them into the argument they limit rather than adding repeated disclaimers.

#### Review findings and changes

The review covered every subsection and attached footnote in §§2–3. Entry 4a is the existing instruction on reference words; Entries 2, 3, 4b–d and 6 govern significance, necessity, contrast, flow and academic register. D7–D12 supplied the user's earlier terminology and scope requirements. The composition guide was read but not edited.

| Review concern | Revision and preserved scope |
|---|---|
| Unclear reference words | Named the estimate, objective, grid half-width, residual, gain update, projection, basis column and normalized field at the relevant sites. Recast sentences where inserting the noun alone would produce repetition. Also checked possessives and “the latter”; corrected an intermediate revision whose “latter operation” could incorrectly identify broadcast rather than pooled learning. |
| Abrupt negative contrasts | Replaced several “X, not Y” formulations with explanations using “whereas”, “while”, “although” or a conditional relation where the comparison warrants one. Preserved mathematical exclusions and definitions that require negation. The user's example in §3.3 now explicitly compares the present architecture's reported optimum with Bogacz's defined learning rule at zero prior mean. |
| Defensive writing and significance | Reframed determinacy as a methodological choice whose empirical adequacy remains to be assessed. Expressed the need for further circuit evidence and detailed specifications as a research task. Removed repetitive disclaimers where the preceding conditions already specify the claim's scope. |
| Argumentative progression | Clarified the movement from Bayesian inference to a particular implementation (§2.1), from hierarchy to the locality conditions (§§2.2–2.3), from elicitation to identification (§2.5), and from exposure to the shared-gain update and utility basis (§§3.4–3.5). Avoided adding connectors to relationships already clear from sentence structure. |
| Terminology and architecture-specific claims | Retained scalar resolution as the general target, with implicature and strengthening used for their distinct claims. Kept lexical representation fixed in the present architecture, the joint inference of situation and utility, and the distinction between an implemented process and other processes yielding the same solution. No limitation was generalized to joint settlement itself. |
| Technical qualifications | Preserved fixed-gain convergence, instantaneous-error gradient equality, empirically observed monotonicity, the nonzero-coupling condition, projection-gain interpretation at one dimension, plasticity violation at two dimensions, parity restriction, field/world-prior distinction and external read-out operations. |
| Neural implementation and generalization | Retained the scientific relevance of neural implementation and the need for empirical discrimination. Did not introduce a requirement for a complete connectome as a prerequisite for every circuit-level test. Did not rank the quantifier and adjective phenomena as main or secondary demonstrations. |

The §3.3 passage now reads:

> Note that the restriction is specific to the reported optimum of this architecture, whereas Bogacz's construction retains a defined learning rule at prior mean \(v_p=0\), even though his linear example has no finite optimum at that value (Bogacz, 2017, §2.5, Eq. 25).

The distinction between the learning rule and the existence of a finite optimum is unchanged. The expanded comparison identifies exactly what the restriction concerns, rather than attributing a blanket restriction to either construction.

All 49 standalone occurrences of “it” in the reviewed sections were resolved through targeted sentence edits; none remains. This count is a mechanical check, not a general ban on pronouns or a measure of prose quality. Clear possessives were retained after antecedent inspection. The review also removed redundant metacommentary and clarified noun phrases; no automatic global pronoun replacement was used.

#### Alignment and verification

Compared the revised passages with the recovery draft and the existing R5–R7 source-alignment records. The changes preserve the reported findings, attributions, construction choices and substantive qualifications. Added connectors express relations already present in the exposition: conditions on convergence, differences in the information required by updates, and the consequences of normalization or projection. No new empirical claim, model operation or result was introduced; no further user ruling is needed.

The completed §§0–1 are byte-identical to the recovery copy. All **27** displayed equations are byte-identical, including their labels, and all subsection headings are unchanged. Mathematical delimiters remain paired. All **15** footnotes remain present with the same reference sequence; only the relay footnote's prose was revised. Citation-year counts are unchanged, and the citations attached to edited passages were retained. There are no sentence em dashes or obsolete §1.7.4 references in the reviewed text. The outline, composition guide and Bogacz reference retain their hashes. Notebook files were neither modified nor executed.

The revised draft contains **19,372 words**: §2 contains **4,019** and §3 **5,706**, including headings, equations and attached footnotes. Only `draft1.md` and this progress record changed during R7a. Recovery files preserve the pre-review wording. No commit was made because the overall rendering workflow remains open.

```text
53e60374fcb04bd35a2585032535246f94c4ba9b58c9469843a19b386d1e835a  thesis_outline/draft1.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next:** R8 remains the §4 opening and §§4.1.0–4.1.3 with attached footnotes, beginning equation labels at (4.1). Preserve this revised §§0–3 prefix and apply D16 during drafting as well as final inspection. F8 and F10 remain open at their previously assigned later sections.

### 2026-10-31 — R8: evaluation opening and §§4.1.0–4.1.3

**User instruction:** “now continue to the next batch”.

**Plan before drafting.** Render the §4 opening, §4.1 heading, §§4.1.0–4.1.3 and the `qmass` and `empirical` footnotes. Preserve the reviewed §§0–3 as an exact prefix; begin new equations at (4.1).

- [x] Verify the saved draft and outline hashes, inspect the working tree, save recovery copies and extract stored notebook text for read-only inspection.
- [x] Check hypotheses and criteria against the current decisions, and every reported number or simulation finding against the stored notebook evidence.
- [x] Render connected academic paragraphs, defining the baselines and read-outs before using them in comparisons. Apply D16 and the prior scope corrections.
- [x] Inspect source-to-draft coverage and reverse support, including the hypothesis's domain, lexical override, elicited-prior comparison, coordinate/grid dependence and derived versus simulated claims.
- [x] Inspect flow and reference words; verify equations, footnotes, pointers, unchanged prefix and source, then save the R9 checkpoint.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r8-f30tnr4x/`. No notebook execution or change to the architecture is planned.

#### Evidence findings before drafting

The source and stored outputs support the planned evaluation, with several qualifications needed in the rendering. These are corrections to the scope or naming of existing claims; they do not change a criterion, configuration, result or architectural commitment.

- **MC46 — Literal baseline and read-out terminology.** Carry forward MC35 and MC44: the literal field is an algebraic limiting comparison at disconnected utility and \(\sigma_S\to\infty\); \(p_0=e^{\ell_0}\), rather than \(\ell_0\), corresponds to RSA's world state prior. Describe the factor one half as tempering of the field, avoiding the outline's ambiguous use of “temperature”. The `qmass` footnote must identify the normalized read-out over situations, without equating that convention with the delta approximation over inferred field variables. Scope agreement of literal and base-prior modes to the configurations under discussion.
- **MC47 — Prior and lexical-strength scope.** The claim that diffuse priors override entries at \(\Lambda=8\) does not apply to every diffuse prior: the stored flat-prior row retains the entries. Name the Gaussian and skewed cases. The outline's ratio \(512\approx2.7\Lambda_{\mathrm{crit}}\) uses the utility-disconnected approximation \(\alpha\log(2n)\), whereas the learned network has a different threshold (nbtc 6, Eqs. 40–41). Retain the ratio only with that explicit qualification. All five rows retain their entries at 512. The concentrated prior motivates an analogue of prior sensitivity; no claim will be made that Beta(64,1) is fitted to Degen et al.'s participants.
- **MC48 — Elicitation and analytic-comparison scope.** Restrict the outline's “every probabilistic account” statement to the accounts compared here. Pooled guesses do not directly measure an individual listener's distribution; they need not be categorically different from every possible individual's distribution. The Degen et al. figures are this paper's comparison of the authors' stored data, printed in Code Cell F.16 (nb appdx. F §12), not statistics attributed to Degen et al.'s article. Analytic prior families sample H1's domain and do not exhaust the universal hypothesis.
- **MC49 — Grid agreement.** The 121/121 agreement between mode and mass position is for the default \(K=101,Z=6\) plane, not every grid evaluated. Agreement through \(K=81\), with first departures at 61 on coarsening, concerns the nine Part D configurations and their 36 criterion statuses; the larger plane already exhibits discrepancies. The flat-prior claim “from \(Z=7\)” will name the tested values 7, 8 and 10 rather than imply a result for every larger real half-width.
- **MC50 — Mechanism controls and strength of evidence.** The stored `h1_domain_report` table gives identical mode-position counts for the learned model, gain held at its \(Z=6\) value, and the large-gain-limit field at each tested half-width. The table does not establish exact equality of fields or print cellwise equality of all modes. Extending the fixed \(Z=6\) utility field largely preserves the mode-position criterion but has exceptions (47/50 at \(Z=8\)); the outline's unqualified statement is too broad. Preserve the interpretation that re-projection matters while describing the printed count evidence precisely. The unchanged-basis control recomputes the projection with the general Gram matrix, so distinguish freezing the entire utility field from retaining only the basis polynomials. These are algebraic counterfactual manipulations, whereas fixing the gain is a network control.

The checked sources are nbtc 4 and 4b and Code Cells 2/2b; nbtc 6 and Code Cell 4; nb appdx. A and Code Cell A (`node_count_report`, `h1_domain_report`, half-width report); nb appdx. F §12 and Code Cell F.16; and settled decisions B12–B14. No new run or external analysis was performed.

#### Rendering and alignment inspection

**Completed scope:** the §4 opening, §4.1 heading, §§4.1.0–4.1.3 and both attached footnotes. The batch adds 2,383 words excluding the separating rule; the complete draft now contains 21,756 whitespace-delimited words, including headings, equations and footnotes. Three new displays are labelled (4.1)–(4.3).

| Source material | Draft treatment and inspection |
|---|---|
| §4 opening; §4.1.0; decision B14 | Kept the distinct quantifier and adjective evaluations, configuration-specific learned gain and the two-dimensional plasticity departure. H1 retains its universal scope over configurations where the entries hold; H0 remains an existential counterexample. Mode position tests H1; downward mode shift remains an additional directional finding. The counterexample sentence makes B14 explicit without introducing a significance test. |
| §4.1.1, two comparison states and two baseline choices | Defined the literal and full read-outs before comparing them. Developed the reason for measuring from the literal baseline, separating the tempering contribution from utility and literal exclusion from subsequent inference. The algebraic limiting baseline remains distinct from the implemented tempered control. |
| §4.1.1, literal-listener correspondence | Preserved the limiting RSA correspondence, finite lexical exclusion, defeasibility against a fixed base world prior and model-constructed status of the baseline. Applied MC46 and MC48 without claiming identity between the full architectures. |
| §4.1.1, lexical strength and prior families | Preserved all five priors, their coordinates and concentration interpretation, the 95.7% mass and mode near 4.16, and the link to the concentration sweep. Qualified the 2.7 ratio and the low-strength override claim under MC47. Preserved Degen et al.'s prior-sensitivity finding through the established §1.3.1 discussion, without equating the analytic prior to a fitted participant prior. |
| §4.1.1, elicited priors | Retained pooling, task dependence, the two-task numerical comparison and its attribution to this paper's computation. Explained the choice of analytic families while retaining the fact that they do not exhaust H1's domain. Kept the later adjective evaluation's separate rationale. |
| §4.1.1 close; §4.1.2 | Retained the two read-outs, analytic RSA comparisons, four exact inequalities, conjunctions, baseline guard, nonlinear mass dependence and stipulated cell boundaries. Preserved the flat-prior counterexample across tested half-widths and distinguished necessary conjunction failure from observed agreement on the default plane. |
| §4.1.3 | Retained all categories of numerical checks, tolerance-relative reporting, resolution versus truncation, utility re-projection and gain controls, and the limited node-count finding. Applied MC49–MC50 to avoid extending printed outcomes beyond their configurations or treating approximate fields as equal. |
| `qmass`, `empirical` | Defined masses as a normalized read-out, preserving the distinction from the delta approximation. Retained the paper's use of empirical evidence for both human observations and simulation findings, with the available-reasoning qualification. |

**MC51 — Mass-conjunction explanation.** The outline explains an insufficient mass shift by saying that *all* may remain “the most probable single state”. The criterion compares aggregate mass on the all-region with one half. The draft therefore uses the directly relevant claim that the all-region can retain a majority after a decrease. A plurality among individual states and a majority over a region are different comparisons; no criterion was changed.

**MC52 — Scope of integration checks.** Explicitly stated that the strong-lexicon results use closed-form fixed points, as every corresponding row is marked in Code Cell 2b. This applies the existing surrogate-reporting rule and does not add an integration claim. Avoided repeating the earlier blanket disclaimer about what checks “should not be read as”; the affirmative description supplies the necessary scope.

#### Connecting-claim and flow inspection

The argument moves from the hypothesis to the baseline needed to distinguish implicature from strengthening, then from baseline choices to prior families, read-outs, operational criteria and numerical checks. Paragraphs combine related bullets around those questions. The following connections were inspected explicitly:

- **Counterexample to H1:** licensed by the universal deterministic hypothesis (B14); no inferential-statistical claim added.
- **Literal baseline to combined change:** licensed by the source's tempering/utility decomposition. The connector does not claim that either contribution must have a particular sign.
- **Finite exclusion to defeasibility:** already derived and discussed in §§3.2 and 3.7; the base world prior remains fixed.
- **Similar means versus different endpoint masses:** “however” marks the contrast shown by the stored elicitation statistics; the following consequence is that similar means do not secure agreement in the criterion-relevant endpoint mass. No claim is made about which elicitation recovers a true mental prior.
- **Criterion agreement to conjunction failure:** one-way implication only, conditional on the observed default-grid agreement. The converse is neither stated nor implied.
- **Changing grid measure to changing utility projection:** licensed by the construction and counterfactual comparisons. The gain comparison is described at the level of printed counts and the projection interpretation is stated as supported by those comparisons, without asserting exact field equality.

Read the completed batch continuously and checked the transition into §4 from §3.7. Resolved reference words by explicit antecedents; no standalone “it” occurs in the new text, while clear possessives and demonstratives remain. Replaced a misplaced “in particular” with a progression from the mass conjunction to normalization and the example of tempering. Kept “however”, “whereas”, “consequently” and “therefore” only where the stated relation is supported. The prose uses scalar resolution for the general target, scalar implicature for H1, and strengthening for the additional shift finding. No main/secondary ranking or new claim about circuit implementation was introduced.

#### Numerical and structural verification

- Checked the strong-lexicon row values and baseline decomposition against Code Cell 2b, the 121-cell position agreement against Code Cell 4, the half-width and node-count claims against Code Cell A, and all elicitation statistics against Code Cell F.16. Existing stored outputs were read; notebooks were neither modified nor executed.
- The prior §§0–3 are byte-identical to the saved R7a draft. All 27 earlier display bodies and labels are unchanged; the draft now has 30 uniquely numbered displays, ending at (4.3).
- All 17 footnotes have matching references and definitions. Display and inline mathematical delimiters are paired. The new sections contain no sentence em dashes or obsolete §1.7.4 pointer. Forward section references resolve to the planned outline sections; notebook Eq. 40 remains clearly identified as a notebook equation.
- The outline, composition guide and Bogacz reference retain their saved hashes. Only `draft1.md` and this progress record were edited in R8; no architectural choice, evaluation criterion or stored numerical result was changed.
- MC46–MC52 are documented corrections within the user's authorization to fix minor source problems. No new user ruling is needed for this batch. F8 and F10 remain open for their previously assigned later sections. No commit was made because the full rendering workflow remains open.

```text
8e6b3e7ae98339136251d4a9f5e872030d2a7d8b510758c99259fa28d449795f  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next checkpoint: R9, §§4.1.4–4.1.7.** Preserve the completed draft as an exact prefix and begin any new equation labels at (4.4). Check the five-prior result table, concentration–strength plane, contrast invariance and H1 outcome against the stored outputs and current decisions. Carry forward MC46–MC52, especially the utility-disconnected threshold approximation, default-grid scope, baseline guard, nonlocal shared-gain learning at two dimensions, and distinction between closed-form asymptotes and the flow's attained stopping point. Apply D16 throughout. R9 has not started.

### 2026-10-31 — R9: §§4.1.4–4.1.7

**User instruction:** “continue to next batch”.

**Plan before drafting.** Preserve the completed draft through §4.1.3 as an exact prefix. Render the five-prior results, concentration–strength sweep, onset and integration-cost comparison, and hypothesis outcome. Begin equation labels at (4.4).

- [x] Verify the checkpoint, inspect the working tree and save recovery copies.
- [x] Check every numerical table and claim against stored notebook outputs and applicable decisions. Inspect universal versus sampled claims, override domain, amplification, gain thresholds and grid/atom dependence.
- [x] Draft connected academic prose and readable tables, preserving criteria and recording minor corrections.
- [x] Inspect source coverage, reverse support, connecting claims, paragraph flow, reference words and earlier user caveats.
- [x] Verify equations, numerical transcription, pointers, unchanged prefix and outline, then save the next checkpoint.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r9-53lu3p8c/`. Notebook sources and outputs are read only; no execution is planned.

#### Evidence findings before drafting

- **MC53 — Tempering and utility contributions.** The source's blanket “utility outweighs tempering” needs a sign qualification. For the flat and high-skew priors the negative utility contribution outweighs positive tempering; for Beta(64,1), both contributions are negative and reinforce each other. Under Beta(1,3), both are positive, so attributing that positive shift exclusively to tempering would omit the printed +0.0024 utility contribution. Preserve the directional comparison with RSA under MC12, including its different reference distribution (Code Cell 2b, decomposition table).
- **MC54 — Amplification is a limiting statement.** Doubling of the tempered field's component in the utility subspace holds as the gain magnitude tends to infinity (nbtc 4, Eqs. 23–24). Show the exact finite-gain identity separately from the limit; do not imply exact doubling at every learned gain or monotonic approach on either gain ray.
- **MC55 — Floors and override approximation.** The mode and mass conjunction floors agree on the ascending branch from alpha 32, but differ at alpha 16 (256 versus 64). The mass-shift floor has a saturation exception at alpha 1024, where only the final column clears the numerical zero band. Define a floor on the sampled lexical-strength ladder and mention absent floors. The utility-disconnected approximation differs by about 4% in the largest printed comparison (ratio 1.041), rather than strictly less than 4%. The 36–45% increase belongs to the reported threshold probes, not an established universal multiplier (Code Cell 4; nbtc 6).
- **MC56 — Sampled support and hypothesis logic.** The phrase “whole domain at Z=6” must mean the tested domain cells, not every admissible prior/configuration. Code Cell A confirms 50/50 at K=201 and 401, not every K>=201. Wider-grid domain sizes are 50, 50 and 46 at Z=7,8,10. H0 is existential; describe counterexamples in many domain cells rather than “H0 holds over most”. Preserve the settled universal hypothesis and conclude that the wider-grid counterexamples defeat its unrestricted claim.
- **MC57 — Atomicity range.** The least-n table is sampled over n=2..40 (decision B19), with no reversals on that range. Scope monotonicity to that range and the “n<=4” Gaussian mass report to n=2..4. Retain the six rows selected by the source outline; the notebook's additional Z=8 row is not needed here. The asterisks keep their existing domain-exclusion meaning. No pending implementation choice in B19 is treated as newly settled.
- **MC58 — Direction near the boundary.** The source's stationary claim at s=0.9405 is contradicted by nb appdx. C §8 and Code Cell C: the up and down sets both include that initial mode. At (alpha,Lambda)=(16,32), (16,64), (16,128), the initial mode is 0.9405 and the resulting modes are 0.9526, 0.9468, 0.9405; larger strengths also contribute downward shifts. Moreover, 0.9405 is not the grid node immediately below the all-cell boundary (0.9468 is closer). Report a transition near 0.9405, with lexical-strength dependence at that initial location, and distinguish the first-order slope explanation from exact finite displacement. This corrects a factual overstatement without changing the model or the strengthening criterion.

The numerical review also checked the 2.024/2.126 gain thresholds, seven-update halt at 34.695, integrated mass and mode outcomes there, and the projected asymptotic cost against Code Cell 2b. Persistence of a conjunction is reported at the sampled points along the gain ray, rather than asserted as an unproved continuous theorem.

#### Completed rendering and source alignment

R9 renders §§4.1.4–4.1.7 in **2,423 words**, including tables, headings and equations. The complete draft now contains **24,179 words**. The existing indicative length target remains subordinate to preserving distinct claims and qualifications under D1; this batch completes §4.1, with §4.2 still to render.

| Source scope | Rendering and evidence |
|---|---|
| §4.1.4, five-prior table and position/shift results | Split the wide source table into mode and mass tables. Retained every numerical entry, both mode flags and all mass-criterion outcomes in the accompanying prose. Checked gain, prior mode, settled mode, all-region masses, decomposition, node displacements and boundary refinement against Code Cell 2b. Explained that modes are defined in zeta and expressed in s. |
| §4.1.4, decomposition and amplification | Distinguished the signs of tempering and utility under all five priors (MC53). Kept the RSA directional comparison with the distinct baseline required by MC12. Labelled the finite-gain identity (4.4) and large-gain limit (4.5), defining the identity operator and retaining the negative-width explanation (MC54; nbtc 4 and nb appdx. C). |
| §4.1.5, plane and baseline-conditioned counts | Preserved 66/9, 59/13/33, and 77/15 counts and the subset relation from Code Cell 4. Converted the three count sequences across half-widths into a compact table checked against Code Cell A. Distinguished the full 121-cell plane from the restricted domain used to assess H1 in §4.1.7. |
| §4.1.5, floors and override law | Defined floors on the sampled strength ladder, retained the opposing mass floors and mode/mass asymmetry, and included the alpha-16 and saturation qualifications (MC55). Labelled the disconnected approximation (4.6), kept the approximately linear dependence on concentration and granularity-dependent slope, and separated the learned threshold probes. Retained the non-elicited status of lexical strength and the override stipulation licensing its variation. |
| §4.1.6, thresholds, halt and cost | Preserved the two onset thresholds and Hessian rates, first-update crossing, seven-update halt, integrated conjunctions, asymptotic gain and projected integration cost. Distinguished sampled persistence along the gain ray from a continuity proof and attained dynamics from the closed-form asymptote. Checked timescale reference against draft Eq. (3.9). |
| §4.1.7, H1 and H0 | Preserved the five-prior result, 50 domain cells, the default-grid exception and its resolution, the 40/10 literal/inference division, and wider-grid failures. Applied MC56 to distinguish tested agreement from universal support, identify the denominator at each half-width and express H0 correctly as existential. |
| §4.1.7, atomicity | Retained all six source-table rows and asterisks, n=10 as the least value covering the five priors at the specified strength and width, the n=3..6 reversal, the Gaussian mass sequence and the unestablished common-cause question. Scoped the threshold finding to the evaluated n range (MC57). Kept the absence of an implemented exhaustification mechanism and pointers to §§5.2.3 and 6.6. |
| §4.1.7, directional finding | Preserved the first-order slope explanation and broad movement towards the lower all-region boundary, while correcting the false stationary-node claim (MC58). Reported the printed 117/117 sign agreement for moving modes as simulation evidence, not a proof of exact finite displacement or a universal attractor. |

#### Connecting claims and academic-language review

Read the new sections continuously, including the preceding §4.1.3. The sequence now moves from the five-prior evidence to the difference between mode and mass, then to decomposition and amplification; the plane broadens that comparison before the gain-onset and cost question, and §4.1.7 assesses the hypothesis and dependencies. Tables are introduced by their interpretive purpose and followed by prose that distinguishes what the values establish.

- The position-versus-shift comparison follows directly from the printed criteria and retains the literal-baseline guard. No implicature already supplied by literal conditioning is attributed to utility.
- The explanation of an empty set of newly satisfied position criteria at wider half-widths is a deduction from the conjunction definitions plus the observed zero conjunction counts. The source already states that relation; the draft makes the premises readable.
- The V-shaped floor discussion follows the sampled floor table, with exceptions specified. No inference from increased available mass to a universal threshold law was added.
- The contrast between early conjunction onset and expensive asymptotic inference follows the stored gain thresholds, integrated runs and cost estimate. The estimate is labelled as such and remains specific to the implemented integrator.
- The global H1 conclusion follows from the hypothesis's universal quantification and the source's wider-grid counterexamples. This is the logical consequence of the stated hypothesis, not a new empirical result or a new hypothesis formulation.
- The last paragraph separates a first-order argument, a simulation check of signs, and an observed transition region. The transition is not treated as a unique stationary point at every lexical strength.

Reviewed the prose for ambiguous reference words, mechanical contrasts, excessive defensive qualifications and unsupported connectors. No standalone “it” occurs in the new batch; clear possessives and demonstratives remain. Removed a redundant closing qualification about the large-gain limit because the equation and its introduction already specify the limit. Used “however” at the directional boundary where the source's general pattern needs qualification. Preserved scalar resolution as the general target, scalar implicature for H1, and strengthening for the directional criterion. No assertion of unique neural implementation follows from predictive success.

#### Verification and resumption checkpoint

- The completed R8 draft is an exact byte prefix of the R9 draft. Its 30 displays, headings and 17 footnotes are unchanged. Three new displays have unique labels (4.4)–(4.6), bringing the total to 33.
- Checked both new result tables against the corresponding source-table columns; every value matches after normalizing the typographic minus sign. The six-row atom table matches the source exactly. The five-row half-width table matches the stored output. The first table-check attempt omitted indented source rows; the corrected reader accounted for indentation and all comparisons passed. No document change was needed for that check.
- Mathematical delimiters are paired; footnote references and definitions remain complete. Checked new equation references and subsection pointers, including the future §§5.2.3 and 6.6 targets. No sentence em dashes or obsolete §1.7.4 pointer occur in the batch.
- All numerical findings were checked against existing notebook text and stored outputs. No model execution, numerical reanalysis, external search or change to a source file was performed.
- MC53–MC58 correct factual scope and explanatory wording under the user's authorization for minor corrections. The source outline remains unchanged. F8 and F10 remain open for their designated later sections. The pre-existing pending implementation choices noted in B19 remain pending; reporting the already-authorized table does not settle those choices.
- No commit was made because the overall rendering workflow remains open.

```text
f459a77d9bcc49f4a1eaf27959aae2cbe5da1fe855eda66615ee7fe9d38419fb  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next: R10, §4.2 opening and §§4.2.0–4.2.6.** Preserve the current draft as an exact prefix. Continue equation labels from (4.7), because §4.2 belongs to the same major section. Check the adjective hypotheses, class-to-entry mapping, elicited-prior translation, fitted values, literal/network contributions and image-orientation comparison against nb appdx. F and Code Cell F. Remap outline §1.7.4 to draft §1.7.3 where appropriate. Carry forward D7–D16 and MC25–MC58. R10 has not started.

### 2026-11-01 — R9a: §4.1 flow and connector review

**User instruction:** Review §4.1 for flow and connector usage; introduce the fixed-field/fixed-basis qualification with “Note that” and define “algebraic counterfactual manipulations” if the paper has not already done so.

**Plan before editing.** This review precedes R10 and does not extend the draft.

- [x] Read §4.1 continuously and search the preceding paper for the technical term. The sole occurrence is the flagged sentence; no earlier definition exists.
- [x] Save recovery copies in `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-review41-7e1fl8e2/`.
- [x] Clarify the purpose and definition of the counterfactual comparisons, then review transitions throughout §§4.1.0–4.1.7.
- [x] Check every connector against the supported relationship; preserve numerical claims, equations, tables and hypothesis scope.
- [x] Read back the revision and verify the unchanged earlier text and outline; update the resumption checkpoint.

**D17 — Qualifications need an explicit role (user, R9a).** The user's instruction was:

> review section 4.1 for flow and connector usage. Sentences like "The fixed-field and fixed-basis comparisons are algebraic counterfactual manipulations of the settled expression, while the fixed-gain comparison is a control within the network." would read confusing to the reader because it is not clear what role it serves. Add conector "Note that" and define "algebraic counterfactual manipulations" if not previously defined in the paper.

A qualification should explain what the reader needs to do with the distinction, as well as naming the distinction. Use “Note that” when directing attention to an interpretively necessary qualification, and define an unfamiliar technical term at its first use. A connector by itself does not supply the missing purpose. Carry this principle into subsequent rendering alongside D16 and composition guide Entry 4d.

#### Changes and their rationale

Reviewed all of §§4.1.0–4.1.7, including the transitions between subsections. The term “algebraic counterfactual manipulations” occurred only in the flagged sentence and had no earlier definition in the paper. Consulted settled naming decision C8 and the existing R8/R9 evidence records; no new model operation or classification was introduced.

The revised §4.1.3 paragraph begins:

> Note that the fixed-field and fixed-basis comparisons are *algebraic counterfactual manipulations*: comparison fields are constructed by altering terms in the closed-form expression for the settled state, rather than by evaluating another admissible configuration of the specified network.

The paragraph then states the purpose of constructing those fields: to isolate how utility and its projection contribute to mode-position changes. “By contrast” introduces the fixed-gain comparison, which retains the specified network equations at a held gain. Only after that clarification does the paragraph draw the supported conclusion about re-projection. Also replaced the general “controls” label for the mixed set of comparisons, including its later §4.1.7 reference, with “comparisons”; “control” remains where the fixed-gain configuration is specifically intended.

| Location | Flow revision | Relationship expressed |
|---|---|---|
| §4.1.0 → §4.1.1 | Linked the literal baseline to the preceding distinction between position and strengthening. | Purpose of the baseline, already established by the criteria. |
| §4.1.1 | Identified the second baseline choice, connected the RSA correspondence to the first purpose of the baseline, and separated lexical strength from the paragraph introducing variable priors. | A second comparison, an additional role, and a change in the quantity varied. |
| §4.1.1 | Added “however” where a theoretically consequential baseline choice has only a small numerical effect under the reported *some* configurations; clarified the move from analytic families to elicitation and then to read-outs. | Qualification and scope, without generalizing beyond those priors. |
| §4.1.2 | Explained why the read-out distinction matters to the mass criteria and why mass-conjunction failure requires a further relation beyond mode-position failure. | Interpretive relevance; necessary implication distinguished from observed agreement. |
| §4.1.3 | Stated the purpose of the gain/field comparisons, defined the counterfactual term with “Note that”, explained the methodological contrast, and placed the conclusion after that explanation. | Attention, definition, contrast and evidential conclusion. |
| §4.1.3 → §4.1.4 | Distinguished node-count refinement from domain widening; made the mode/mass contrast explicit when introducing the mass results. | Contrast along a stated dimension, not a generic transition. |
| §4.1.4 → §4.1.5 | Connected the amplification equation to the question about utility's contribution, and the parameter sweep to joint dependence on concentration and lexical strength. | Explanatory purpose and extension of the question. |
| §4.1.5 | Put the premise about newly satisfied position criteria before the conclusion drawn from absent conjunctions; explicitly returned to the default half-width before discussing floors. | Logical consequence and change of configuration. |
| §4.1.6 | Introduced onset and cost as the question of how much learning the conjunctions require, following the asymptotic results. | Distinct question about the same outcomes. |
| §4.1.7 | Used “however” to qualify default-width support with wider-grid counterexamples, linked atomicity to the preceding boundary dependence, and reconnected strengthening to the literal baseline. | Qualification, additional dependence and separation of findings. |

No blanket insertion of connectors was made. Existing transitions were retained where their relationship was already clear. The new substantive explanation is the definition and purpose of the counterfactual comparisons, supported by C8 and the comparisons already described in nb appdx. A. Other added transitions state relations already present in the source and prior rendering. The numerical criterion agreement remains conditional, H1 retains its universal formulation and sampled support limits, and the directional-boundary correction from MC58 remains intact.

#### Verification and checkpoint

- The text preceding §4.1, including the §4 opening, is byte-identical to the recovery copy.
- All **33 displayed equations**, their labels through (4.6), all table lines and all subsection headings are unchanged. All **17 footnotes** retain their text and reference sequence. Mathematical delimiters remain paired.
- Inspected the revised paragraphs and their neighbours after editing. Clear possessives and demonstratives remain; no standalone “it” occurs in §4.1. No sentence em dashes were added.
- The outline, composition guide and Bogacz reference are unchanged. Notebook files were neither changed nor executed. Only the draft and this progress record changed during R9a.
- The draft now contains **24,415 words**, including **4,950** in §4.1, with headings, tables, equations and footnotes counted. The review adds explanation and transitions; no empirical finding, equation, criterion or numerical value was changed.
- No user ruling is needed for this review. F8 and F10 remain open for their designated later sections. No commit was made because the overall rendering task remains open.

```text
ed7445b58cdb8917e8db3c725738e7d23602f6244ac2b9830ccc0513cde8c1ee  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next:** R10 remains the §4.2 opening and §§4.2.0–4.2.6. Preserve this reviewed draft as an exact prefix and start new equation labels at (4.7). Apply D17 as well as D7–D16. R10 has not started.

### 2026-11-01 — R9b: concise absolute-zero condition

**User direction:** The condition linking the architecture's representation of absolute zero to human representation is correct but unnecessarily verbose. Use “if … then …” or scope the claim directly to this architecture.

Replaced the two-sentence qualification in §3.3 with:

> If humans use this architecture, then the same resolution limit applies to their representation of absolute zero (nb appdx. A).

This preserves the conditional human claim and removes the separate disclaimer. The preceding distinction between absent endpoint coordinates and indistinguishability within the finite-resolution endpoint cell remains intact. Carry the same economy into later qualifications: state the condition or architectural scope directly, without repeating a disclaimer that the condition already supplies.

**Verification:** Only the identified two sentences changed in the draft; all other text, equations and tables are identical to the recovery copy. The outline is unchanged. Recovery copies: `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-zero-wording-4wynut76/`. No notebook changes or execution. No commit while the rendering workflow remains open.

Current draft SHA-256: `34530b45dc43eb971c05413a5c99ea6ccd7699bf4542c805ab0d17e1a5e7693d`. Current total: **24,402 words**. R10 remains next, starting equations at (4.7); preserve this revised draft.

### 2026-11-01 — R10: §4.2 opening and §§4.2.0–4.2.6

**User instruction:** “now continue to the next batch.”

**Plan before drafting.** Preserve the R9b draft as an exact prefix. Render the adjective hypotheses, set-up, fits, matches and mismatches, utility contribution and antonym comparison. Begin equation labels at (4.7); apply D17 and the concise-condition direction from R9b.

- [x] Verify the checkpoint and outline hash, save recovery copies, and extract notebook text and stored outputs for read-only inspection.
- [x] Verify the source claims and numerical comparisons against nb appdx. F, Code Cell F and relevant decisions; identify scope or naming corrections.
- [x] Render academic paragraphs with definitions before use, readable comparisons, and explicit purposes for qualifications.
- [x] Inspect source coverage and reverse support; distinguish stipulated mappings, qualitative hypothesis, descriptive fits, and empirical comparisons.
- [x] Review paragraph flow and connectors, verify equations/tables/references and unchanged prefix/source, then save the next checkpoint.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r10-1tnwe0z1/`. No notebook execution or source changes are planned.

#### Evidence findings before drafting

- **MC59 — Strict upward movement.** Reweighting a lower excluded region strictly raises the mean only when lexical strength is positive and prior mass occurs both in the excluded and retained regions. Mass confined to the excluded region would be multiplied uniformly and renormalize unchanged. State both support conditions in the explanation of H1; the reported four conditions retain their positive movements.
- **MC60 — Fitted quantities and fit interpretation.** Both n and Lambda are fitted per class; the source's contrast sentence naming lexical strength alone omits n. Distinguish the separately located literal fit from the literal score at the full-network fit. Define R² as squared Pearson correlation, following nb appdx. F Eq. F2; describe the 0.005 band as a score band over evaluated points, not an inferential confidence interval. Replace “unchanged” for 0.992 versus 0.993 by “nearly unchanged”.
- **MC61 — Shared physical partition and exposure.** The mirrored R1 partitions and exact reflected-kernel identity are statements at a common n. The class-specific located fits use different n. Scope the common-partition statement accordingly. The reflected antonym coincides with the kernel for the mixed maximum/minimum pairs under that mapping; full–empty are both maximum-standard and must retain the separate contrary relation. The architectural exposure ensemble is not the participant's experimental trial list.
- **MC62 — Gain-sign cancellation.** Eq. F3 removes explicit lexical-entry and Lambda terms at a fixed represented prior. Changing n also changes R1 and hence the grid log-prior (`item_network` and `elicited_prior` in Code Cell F). The printed six-n/four-Lambda/54-item check verifies the aggregate-drive identity, not n-invariance of every item's gain sign. Therefore state independence from Lambda and entry conditional on the represented prior; do not claim that the identity proves independence from the entire n-dependent data translation. Keep the reported signs at the located fits and the unchanged third-decimal R² in the large-gain-limit comparison.
- **MC63 — Complementary regions versus finite-penalty read-outs.** The antonym prediction concerns regions retained/excluded by the entries and their binwise truth indicators. Finite Lambda gives soft penalties and positive read-out mass; avoid treating those read-outs as complementary truth functions. Describe the violation of the region prediction under the declared linking stipulation for aggregate truth judgements.
- **MC64 — Individual and population comparisons.** Only interval-shaped responses admit a cut; the 91–100% statement does not make every response a cut. The test concerns unimodality, not all participants sharing exactly one cut. Participants did not judge both antonyms of one image set, so aggregate truth sums do not establish an individual “neither” response to both. Likewise, the empirical literal listener is a construction from elicited priors and aggregate judgements; describing that comparison as using no predictive-coding network is more precise than saying no model enters. A mean truth judgement is an aggregate acceptance function, not itself a normalized literal listener. Preserve the linking assumptions without making an unsupported claim that aggregation commutes with individual Bayesian normalization.
- **MC65 — Size and attribution of departures.** Full and empty have strong empirical-literal-listener fits (0.987 and 0.997), but their observed means are slightly below that reference, so replace exact coincidence by close agreement. The concentration of upward departures in the minimum class is an association within this stimulus set; the design does not separately identify a causal effect of the minimum standard or of the flip. Preserve the source's explicit lack of minimum items without a maximum antonym.

Sources checked: nb appdx. F §§1–11, Code Cell F blocks F.1–F.15, the relevant prior-translation code, and settled decisions B15–B17. Numerical fit, profile, displacement, parity, antonym-sum, cut-distribution and uniform-prior results match the stored output. The separately located minimum literal fit is n=9, Lambda=40.78, R²=0.119, with a flat Lambda band 32–128; the paper will report the band, as the outline does. Prior literature summaries are already established in draft §§1.7.3 and 2.5; obsolete §1.7.4 pointers will be remapped.

#### Rendering and alignment inspection

Completed the §4.2 opening and all seven subsections in this batch. The opening identifies the three questions addressed by literal movement, profile fits and antonym comparisons. Paragraphs develop those questions through the relevant stipulations and results; the source's drafting instructions and repetitive caveats were consolidated.

| Source subsection and bullet group | Rendered coverage and alignment result |
|---|---|
| §4.2.0, H1/H0 and conditional scope | Defined extreme-favouring movement, retained the literal-listener test over four conditions and the n ladder, distinguished Xiang et al.'s endpoint-oriented thresholds, and kept Conjectures I/II separate from the tested hypothesis. |
| §4.2.1, scope through fitted quantities | Preserved the 96/56/40 item scope, two utility dimensions, stipulated map, endpoint threshold, atomicity motivation, joint sweep and one fitted pair per class. Distinguished threshold inference/distribution from the fixed boundary and finite penalty. |
| §4.2.1, five positions and elicitation | Explained R1 and its rationale, prior translation and binning, common-n reflection, missing image-set responses, all three elicitation stipulations, the uniform-prior control, and the methodological comparison with Xiang et al. Exposure alternatives remain distinct from experimental presentation. |
| §4.2.2, fit location and decomposition | Defined squared Pearson correlation and the descriptive score band. Two tables distinguish independently located fits from three read-outs at the full-network parameters. Preserved boundary/flat/interior classifications and the tested half-width results. The maximum-class n bands are now explicitly identified as local search ranges. |
| §4.2.3, matches | Retained profile proportions, H1 across the ladder, the source-supported explanation of upward movement with corrected support conditions, all four displacements, image-type differences and the full–empty pointer. |
| §4.2.4, mismatches | Retained class-specific and image-type fit asymmetries, peak positions, image-type differences, all four class gaps and excess movement. The transition to utility and antonym analyses names what those analyses can clarify. |
| §4.2.5, gain and utility | Displayed the cancellation, separated a fixed represented prior from n-dependent translation, retained gain-sign counts and the large-gain comparison, and reported utility and tempering displacements. The parity paragraph connects lexical orientation to the utility basis. |
| §4.2.6, antonyms through individual cuts | Distinguished complementary retained regions from finite-penalty read-outs, reported aggregate gaps and full–empty departures, then developed the cut-distribution analysis, participant exclusion and residual image-type differences. |
| §4.2.6, flip through caveats | Defined reversal/complementation, retained mirrored priors and full–empty as the orientation comparison, defined the empirical literal listener, and reported fits and directional departures using own and antonym truth judgements. Kept the open mechanism question and the residual departure after participant exclusion. |

No substantive source bullet was omitted. Repeated numerical findings were retained where they serve distinct match/mismatch comparisons; detailed notebook tables already referenced by the outline remain pointers rather than being copied wholesale. Equation (4.10) expresses the empirical-listener construction already stated verbally in the source; no new operation or inference mechanism was introduced.

#### Connecting claims and composition review

- The opening and subsection transitions organize existing questions and comparisons. They introduce no claim that one empirical discrepancy causes another.
- The H1 explanation uses lower-region reweighting plus positive prior support in both regions. Strict upward movement follows under those conditions; displacement magnitudes remain stored simulation findings (MC59).
- The fit comparisons distinguish locating each read-out's parameters from holding the full-network parameters fixed. The score band describes the evaluated search, not statistical uncertainty (MC60).
- “However” qualifies the shared physical partition with potentially different class resolutions. “Note that” identifies why the n-dependent prior translation matters to the gain-sign cancellation. Each qualification limits a specific inference rather than adding a general disclaimer (MC61–MC62).
- Utility's improvement is stated specifically for the artefact mean; the same change increases excess upward movement for shapes. The comparison follows the reported offsets from the tempered control, without attributing the class asymmetry to the gain sign.
- Complementary regions imply the binwise truth-indicator sums under the stipulated map. Aggregate judgement sums assess that prediction under the stated linking assumption; they do not demonstrate individual rejection of both antonyms (MC63–MC64).
- The 23 participants account for much of the aggregate gap, while their exclusion leaves the empirical-listener departure. Those are separate findings, with neither used as a causal explanation of the other.
- Full–empty's close agreement and the minimum class's upward departures motivate the subsequent asymmetry question. The stimulus design does not isolate a causal effect of the minimum standard or the flip; the draft preserves that open issue (MC65).

Read the new section continuously and inspected transitions within and between subsections. Defined TVJ notation before its use, removed a procedural opening sentence in favour of the actual research questions, and made the purpose of the parity comparison explicit. Connectors were retained only where they mark a supported inference, qualification or change of question. No standalone “it”, sentence em dash or obsolete §1.7.4 pointer occurs in the batch. Generalization remains framed as scalar resolution. No new neural-implementation or mechanistic-identification claim is made.

#### Verification and resumption checkpoint

- The R9b draft is an exact byte prefix of the completed R10 draft. All earlier prose, tables, equations and footnotes are unchanged.
- Four new displays have unique labels (4.7)–(4.10), bringing the total to **37**. Display and inline mathematical delimiters are paired. All **17** footnote definitions and their references remain complete and unchanged.
- Checked the four new result tables against the outline and stored Code Cell F outputs. Checked remaining numerical claims against the stored fit, profile, displacement, gain, parity, antonym, empirical-listener and individual-cut results. Rounded score differences are identified as computed before rounding where needed.
- Checked new equation references against their definitions and forward subsection pointers against the outline. References to the merged literature discussion use §1.7.3.
- MC59–MC65 are documented scope and wording corrections under the user's authorization for minor corrections. No new user ruling is required for this batch. F8 and F10 remain open for their designated later sections.
- The outline, composition guide and Bogacz reference retain their checkpoint hashes. No notebook was edited or executed; no new external search or numerical reanalysis was performed. This batch changed only the draft and this record. Existing unrelated working-tree files were left untouched.
- No commit was made because the overall rendering workflow remains open.

The batch contains **4,483 words**; the complete draft contains **28,885 words**, including headings, tables, equations and footnotes. The draft exceeds the indicative overall length target before the remaining sections are rendered; D1 continues to prioritize source fidelity. A later compression pass can address repetition across sections without dropping distinct evidence or qualifications.

```text
704cd8465b47052acdd07bdae30dc05a91140c50d986c4d5cb068f98929b74eb  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next: R11, §§5.0–5.1, including §§5.1.1–5.1.5.** Preserve the completed draft as an exact prefix. Begin new displayed-equation numbering at (5.1), if needed. Read the scale-identity distinctions and two reversals before rendering the elimination argument. Distinguish the proposed alternatives level from the implemented architecture. Apply F8 to the already-checked prediction of Conjecture II, and F10 to the use of Vickers in §5.1.4; consult the recorded primary-source evidence before supplying any connecting premise. Carry forward D7–D17, the R9b concise-condition direction and MC25–MC65. R11 has not started.

### 2026-11-01 — R10a: §4.2 defensive writing and connector review

**User instruction:** “check 4.2 for defensive writing and connector usage.”

**Plan before editing.** Review §4.2 continuously against the composition guide, D11/D17 and the concise-condition direction from R9b. Keep qualifications that limit an identifiable inference; remove repeated disclaimers and replace procedural narration with the purpose of each comparison. Inspect connectors for supported consequence, contrast and concession, especially at subsection boundaries. Preserve numerical findings, tables, equations and hypothesis scope. Verify the unchanged earlier draft and outline, then update the checkpoint. This review does not start R11.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-review42-k8j1y2m9/`.

#### Changes and rationale

Reviewed all of §4.2, including the subsection transitions. The main problem was repeated framing of what the evaluation does not establish, especially in the set-up and closing discussion. Replaced that framing with the purpose and outcome of each comparison while retaining the conditions needed to interpret the results.

| Location | Revision | Reason and support |
|---|---|---|
| §4.2.0 | Consolidated repeated statements that Conjectures I/II are not tested or accepted/rejected here; stated their motivating role and distinguished that role from H1's directional test. | Preserves the separation of hypothesis and conjectures without repeating the same disclaimer. F8 remains open for the later conjecture discussion. |
| §4.2.1, parameterization | Introduced n positively as atomicity, then stated its variation independently of response count. Replaced the disclaimer about ranking models with the purpose of the within-architecture fit comparisons. | The fixed threshold, finite penalty, absence of within-trial speaker reasoning and different fitted quantities remain explicit. No cross-model superiority claim was introduced. |
| §4.2.1, priors and linking | Connected R1 translation to the question of what responses measure. Put the adopted prior before its qualification, and used the slider result to motivate the uniform-prior control. Consolidated repeated explanations of the literal/full-network comparison. | The three elicitation stipulations and their substantive uncertainties remain. The qualification now leads to the comparison that addresses sensitivity. |
| §4.2.1, exposure ensemble | Used “Note that” and “whereas” to distinguish architectural exposure alternatives from the participant's trial experience, then stated why that distinction matters to learning. | Both premises were already present in the source and draft. No new learning rule or empirical inference was added. |
| §4.2.2 | Replaced the negative opening about non-interior coordinates with the positive description of the fit plateau. Removed the “Thus” conclusion about n/Lambda after the separate half-width comparison. | The parameter-bound findings remain in the paragraph reporting the corresponding parameter search. The half-width results do not themselves establish those bounds. |
| §§4.2.3–4.2.4 | Replaced the unnecessary contrast with uniform top concentration by the positive evidence for the class map. Made the concession from successful direction to mismatched profiles explicit. Named the questions addressed by the following analyses. | The connector separates agreement with H1 from quantitative fit, rather than treating one as evidence for the other. |
| §4.2.4 | Referred to the full network when reporting its total displacement, rather than attributing that displacement to utility alone. | The following subsection still isolates utility from tempering using the existing control. This is a referent correction, not a changed result. |
| §4.2.5 | Introduced the gain analysis by its role in understanding utility's effects. Shortened the n-dependent qualification to its fixed-prior condition. Replaced a vague qualification about sign effects with the explicit sign-independent large-gain limit. Removed the redundant assertion that parity is not a fitted trend. | The prior-remapping condition remains. Each settled field is compared with its corresponding limit; the text does not imply that different items share one field. |
| §4.2.6, antonym and cuts | Used “However” for the empirical departure from the predicted complementarity. Connected the cut comparison to the remaining gap and stated the observed agreement for shapes and discrepancy for artefacts directly. | The conclusion follows from the reported distances, modal shares and modal-cut agreement. The aggregate-versus-individual distinction remains explicit. |
| §4.2.6, empirical listener and ending | Moved sample and aggregation qualifications beside the empirical-listener definition. Put the participant-exclusion result before the interpretation. Separated the class/flip identification question from the architectural implications. | The final discussion now proceeds from evidence to interpretation and the next question. Preserved the common-threshold condition, aggregate linking assumption, non-identification of the source of the departure and directional scope of comparing the two literal listeners. |

#### Connector and claim inspection

- Added or retained “however” for a specific qualification: task-dependent elicitation, differing class resolutions, sign-independent limiting behaviour, empirical non-complementarity, and the unresolved distinction between minimum-standard status and the flip.
- Retained “therefore” for stated consequences of the entry map, exposure/trial distinction and parameter-search evidence. Removed the misplaced inference after the half-width results.
- Retained “nevertheless” in the final paragraph because the architectural entries miss the aggregate truth-region gap while the inferential adjustment moves in the observed direction. Those are distinct results, and the following sentence specifies the directional comparison.
- Kept “Note that” where the reader needs an interpretive condition, with the condition's role explained. No blanket insertion of connectors was made.
- The explicit conclusion about cut agreement summarizes the reported post-exclusion values. The review does not infer that exclusion changed every modal cut, assign a cause to participant behaviour, or identify the mechanism behind the class asymmetry.
- No new empirical claim, model operation or external literature claim was added. The truth-region/read-out distinction and fixed-representation scope remain as corrected in MC61–MC64. No substantive source premise was removed.

#### Verification and checkpoint

- Text before §4.2 is byte-identical to the recovery copy. All **37 displayed equations**, labels through (4.10), table lines, headings and **17 footnotes** are unchanged. Mathematical delimiters remain paired.
- Read back the revised paragraphs and their neighbours. Numerical results were preserved, with unchanged decimal values checked after excluding equation and section references. The initial comparison counted the newly spelled-out “Section 5.1” as a numerical result; the corrected reference filter passed without a document change.
- H1/H0, the class mapping, fitted values, controls and empirical findings retain their scope. No standalone “it”, sentence em dash or obsolete §1.7.4 reference occurs in §4.2.
- The outline, composition guide and Bogacz reference retain their checkpoint hashes. No notebook edits or execution, no new numerical analysis, and no external search. Only the draft and this progress record were edited in R10a.
- The reviewed §4.2 contains **4,495 words**, and the draft contains **28,897 words**, counting headings, equations, tables and footnotes. The review adds 12 words overall: repetition was removed, while the purpose of several comparisons was made explicit.
- No user ruling is required for this prose review. R11 has not started; F8 and F10 remain open. No commit while the overall rendering workflow remains open.

```text
78ca293ab8b87d39731765779073b0b09efd0e157e0bd0c581f914619fd27cf5  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next:** R11, §§5.0–5.1, including §§5.1.1–5.1.5. Preserve the R10a-reviewed draft as an exact prefix. New displays, if needed, begin at (5.1). Carry forward the R10 checkpoint's substantive conditions and the present review's treatment of qualifications and connectors.

### 2026-11-01 — R11: §§5.0–5.1

**User instruction:** “continue to the next batch.”

**Plan before drafting.** Render the §5 opening, §5.0 and §§5.1.1–5.1.5. Preserve the R10a draft as an exact prefix. Begin new equation labels at (5.1). Review source claims before adding connections, particularly the scope of the flip symmetry and the application of finite-observation affirmability to endpoints.

- [x] Read the source batch, latest checkpoint, composition rules and inherited F8/F10 findings; save recovery copies.
- [x] Check the relevant revision rulings, mathematical claims and primary literature passages. Separate routine corrections from substantive gaps requiring a ruling.
- [x] Render the supported argument in paragraphs, with any unresolved passage explicitly provisional and its premise recorded here.
- [x] Inspect coverage and support, including the distinction between conjectures, structural identities, empirical results and proposed mechanisms.
- [x] Review flow and defensive writing; verify equations, references, unchanged prefix and outline; save the next checkpoint.

**Recovery copies:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r11-l3oep7s9/`.

#### Evidence and scope findings before rendering

Read the source batch and the relevant revision rulings, including R2-100, the primary-source verification in §17.7, the later asymmetry revision in §22.9–§22.12, and the user's position on scale identity in R2-219. Checked Givant and Halmos (2009), pp. 20–22 and 100, in the local PDF text; Kennedy and McNally (2005), p. 351, in the local PDF text; and Vickers (1989), pp. 6–8, in the page images already generated during R4. A targeted web lookup also located the same Vickers primary text at https://pages.jh.edu/rrynasi1/FoundationsOFMath/Literature/Topology/Vickers1989TopologyViaLogic.pdf; the local pages are the basis of the textual check. No secondary-source account is being substituted for the primary literature.

- **MC66 — Scope of the partition claim.** The source's §5.0 and §5.1.3 generic “an antonym pair partitions the scale” must retain the maximum/minimum scope established in §4.2.6. Full–empty are both maximum-standard and are contraries in the present mapping. Render the partition claim for the mixed pair at a common threshold.
- **MC67 — Make the exclusion convention explicit at the O corner.** The initial concern about the source’s `{1}` notation was resolved by checking decisions A18/O9 and §3.2: `{1}` is the exclusion region of not-all, not its truth region. Some excludes `{0}`. Retain the endpoint-representability argument with the exclusion convention stated explicitly, and distinguish the abstract endpoint exclusions from their finite-resolution cell representations. No correction to the O-corner semantics or settled inventory is needed.
- **MC68 — Literal conditioning and empirical scope.** The source's “nothing further to settle” holds for five-bin position under hard conditioning on the single endpoint bin, not for all within-bin structure or finite lexical strength. The literal minimum listener retains several bins, which permits but does not logically force a later displacement. Preserve the reported direction of the network's displacement as an empirical finding. Likewise, the terminating-prior/sign comparison in §4.2.5 establishes a sign-independent large-gain limit and agreement in R² to three decimals; it does not establish exact invariance of the finite-gain dynamics or every read-out.
- **MC69 — Boolean and topological scope.** Vickers retains classical truth conditions (p. 8). Failure to refute is not affirmation; negation remains a Boolean dual isomorphism when an additional topology distinguishes affirmability. With the affirmative truth-value topology, `{true}` is the only non-empty proper open set, alongside the empty set and the whole truth-value set. The source's “only … an open set” omits those required sets. On the finite computational grid the usual subspace topology is discrete, so subsets are open and closed; this does not make the corresponding intervals of the underlying continuum open and closed. The exact lexical complement relation also uses the common threshold and kernel definition.
- **MC70 — Separate cuts permit a gap under an ordering condition.** Distinct cuts alone do not force an unassigned interval: depending on their order, the truth regions can overlap. State the candidate conditionally, with the truth regions ending on opposite sides of the proposed gap. No threshold-setting mechanism is supplied by this correction.

**F11 — Full inference equivariance remains unestablished.** §5.1.3 moves from preserved grid/measure/basis and complementary entries to a general claim that a model's output transforms with the flip. That inference requires the computation and its other inputs to respect the transformation. The outline itself says the terminating prior is not mirrored, and the fitted lexical parameters differ by class. A flip is defined for truth indicators; a corresponding action on normalized posterior fields is not specified here. The lexical identity and its cut-by-cut consequence are established; the stronger dynamical theorem is not established by the cited material. Requested the user's preference between restricting the established claim to regions/cuts and retaining a broader symmetry assumption. Pending that choice, do not claim a proved equivariance theorem for the full network.

**F12 — Boundary width and endpoint affirmability require further specification.** The first candidate combines (a) finite-observation affirmability, (b) omission of a topological boundary, (c) a finite-resolution gap of positive width, and (d) different behaviour near zero and one. Vickers supports (a); (b) follows for the interiors of complementary regions. Neither alone yields (c), and both exact endpoint singletons of an ordinary continuous interval have empty interior, so (d) needs an additional relation between assertion, orientation and resolution. The source already leaves candidate mechanisms and width predictions underived. Requested the user's preference for treating the positive-width gap as a modelling proposal or retaining a visibly provisional passage. Preserve the intended candidate and its connection to §5.3.2 without presenting the missing steps as theorems.

**F8/F10 carried forward.** §5.0 will explicitly distinguish the individual-response check of one Conjecture II prediction from an implemented alternatives-level model. The affirmability discussion will retain Vickers's truth/evidence distinction and identify the application to adjective endpoints as this paper's proposal. Neither closes the later question about the opposition-level use of affirmability in §5.2.3.

**MC71 — Truth versus exclusion notation in the flip.** Source §5.1.2 calls χ a truth-valued entry, but draft §3.2 and the architecture define χ as the indicator of exclusion. Define the truth indicator tχ = 1 − χ and state the flip for that indicator. Reversal and complementation give the same form of flip for exclusion indicators, so the architecture's identity is unchanged. Eq. (5.1) makes the code convention explicit rather than silently reusing χ with the opposite polarity.

**Provisional disposition of F11/F12:** No answer to the optional clarification has arrived during the independent drafting. The draft states the general symmetry argument conditionally and reports the established lexical relation separately; the finite-resolution positive-width gap is explicitly a proposed step whose construction remains to be specified. This preserves the source's intended candidates without certifying the missing derivations. F11/F12 remain open for the user's theoretical review and the later implementation discussion.

**F11 evidence refinement:** Decision O9 explicitly distinguishes exact representational reflection with the inventory, world prior and terminating prior all transformed from the finite-gain behaviour with the stipulated terminating prior held fixed. Its audit establishes the former and records a difference in the latter. This supports narrowing the present draft's established claim; it does not supply a general reversal-and-complement theorem for the normalized inference output. The draft reports the exact lexical relation, the held-fixed prior and class fits, and the large-gain comparison without implying that all reflection properties are unproved. No unprinted audit numbers are copied into the paper.

#### Alignment inspection

| Source subsection and bullet group | Rendering and inspection |
|---|---|
| §5.0, four conjectures and their status | All four claims are stated in prose with their targets. Their relation to the existing lexical level, complementary mixed pair and proposed alternatives level is retained. The individual-response check is separated from an implementation of the new level (F8). |
| §5.1.1, zero/one and shared scale | Preserved the common dimension/degrees, inverse orderings, shared physical endpoint, full–empty comparison and Conjecture III pointer. Checked the Kennedy/McNally attribution on p. 351. |
| §5.1.1, candidate identities | Preserved the user's position that one identity should ultimately define a scale while the choice remains open. Rendered bijections, undirected order, directed order and isometries as the four candidates, then related each to the structures the argument uses. No preferred definition was imposed. |
| §5.1.2, two reversals | Preserved Boolean duality, uniqueness on the two-element algebra, the interval's chain structure, metric reflection and the topology condition. Eq. (5.1) defines the flip with truth/exclusion polarity made explicit (MC71). |
| §5.1.3, architectural structure and elimination | Preserved grid/measure reflection, basis parity, the common threshold, mirrored priors, mixed-pair partition and O-corner representability. Kept the fixed terminating prior and class-specific parameters visible. The broader argument is conditional rather than presented as a derived full-network theorem (F11). |
| §5.1.3, differences carried by the flip | Preserved the region-measure change, narrow/broad profile comparison and room for movement, with the hard-entry/five-bin condition made explicit (MC68). Distinguished observed movement from a necessary consequence of region size. |
| §5.1.3, two observed departures | Retained cut concentration versus modal displacement, the shape/artefact contrast, persistence after participant exclusion and their partial empirical inseparability. Linking assumptions remain necessary when relating aggregate responses to lexical regions. |
| §5.1.4, affirmability and formal accounts | Preserved finite evidence, supervaluation/Vickers comparison, the maximum/minimum application and the later use for some. Boolean negation and affirmability topology are distinguished; Eq. (5.2) makes all open sets explicit (F10, MC69). |
| §5.1.4, boundary and grid | Preserved the candidate's omitted-boundary idea and its intended finite-resolution extension. Positive width is a proposed further step (F12). Discreteness is scoped to the computational grid, and exact lexical complementarity retains its threshold/kernel basis. |
| §5.1.5, separate cuts and candidate comparison | Preserved independent placement, the two types of asymmetry, the possibility of combining candidates, unresolved equivalence, the missing width/item predictions, full–empty and the design confound. Added the gap-producing ordering condition (MC70). The transition leads to the proposed alternatives level without selecting a candidate. |

The unsupported generalization that “few structures remain” is rendered as a motivation for examining further structure; the draft does not claim that the two candidates exhaust every possible explanation. The source's unqualified finite-gain symmetry and boundary-width inferences remain flagged in F11/F12 rather than silently certified. All other source claims have a rendered counterpart, with scope corrections documented above.

#### Connecting-claim and composition inspection

- The opening links the preceding antonym findings to the proposed extension; the extension remains a candidate response, not a consequence uniquely selected by those findings.
- Endpoint reversal, complementation and the cut correspondence follow from the declared mappings. A shared set of degrees alone does not imply mirrored cuts; the additional order/metric commitments are stated before the flip does argumentative work.
- The general symmetry argument explicitly assumes that processing and response rules respect the transformation. Preserved input geometry alone is not used as a proof of that assumption. Decision O9's fully transformed reflection result and held-fixed-prior exception informed the scope check.
- The hard-entry comparison explains available movement across image bins; it does not entail that every subsequent computation changes the minimum mean or leaves all aspects of the maximum field unchanged.
- Non-continuity of negation follows from the displayed topology. Boundary omission is conditional on identifying affirmative access with interiors. The positive-width extension is explicitly a proposal. The argument does not infer a changed Boolean truth table from Vickers.
- Separate cuts permit a gap when the resulting regions stop on opposite sides of an interval. Their independent placement alone is not used to infer that ordering or a particular width.
- Read the batch continuously for paragraph purpose and transitions. Kept qualifications next to the inference they limit. “Therefore” and “consequently” connect stated premises; “however” distinguishes truth from evidence; contrasts between representations and candidates identify the dimension of comparison. No generic neural disclaimer or claim of uniquely identifying a cognitive architecture was added.
- Two instances of “it” have single explicit antecedents: the shared scale in Conjecture III and the just-mentioned transformation. They are retained as ordinary unambiguous reference, rather than enforcing an indiscriminate word ban.

#### Verification and checkpoint

- The R10a draft is an exact byte prefix of the R11 draft. Earlier prose, equations, tables, headings and footnotes are unchanged.
- Two new displays carry unique labels (5.1)–(5.2), for **39** total. All mathematical delimiters are paired; all **17** footnote definitions and references are unchanged. The new major heading, §5.0, §5.1 and §§5.1.1–5.1.5 are present.
- New references were checked against existing draft headings and future outline targets. The new batch contains no sentence em dashes or obsolete §1.7.4 pointer. A later mechanical pass should also replace the two pre-existing R10a spellings of “Section 5.1” with the guide's § form; the exact-prefix constraint leaves them untouched here.
- Primary-source claims were checked against the local literature passages identified above. The empirical cut and large-gain statements were checked against the already-stored Code Cell F output and the R10 evidence record. No model was executed, no notebook was edited, and no new empirical analysis was performed.
- The batch contains **2,821 words**; the draft now contains **31,718 words**, including headings, equations, tables and footnotes. The source outline, guide and Bogacz reference retain their hashes. Existing unrelated files remain untouched.
- F11/F12 remain theoretical review questions, with explicitly conditional/proposed wording in the draft. F10 remains relevant to §5.2.3 and F8 to the final cross-section audit. The rendering workflow remains open; no commit was made.

```text
e7c7aab9bd9835c11e260b223eff714643df0c8262c1de0be667ef34fdc282fa  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next: R12, §5.2 opening and §§5.2.1–5.2.7.** Preserve the current draft as the starting point. If the user answers F11/F12, incorporate that direction and record any revision before appending the next batch. Read the proposed design against the current specification and the relevant revision rulings, especially the opposition-level use of affirmability (F10), the selection of the two readings of some, and the distinction between a proposed local plasticity mechanism and the implemented non-local update. Begin any new displays at (5.3). R12 has not started.


### 2026-11-01 — R11a: user rulings on F11/F12

**Plan before editing.** Apply the two answers to the R11 clarification questions: “Keep that passage provisional for my review” (the finite-resolution positive-width gap in §§5.1.4–5.1.5), and “Limit the established claim to regions and cuts” (§5.1.3). Remove the broader conditional inference-symmetry argument from the draft, retain the exact lexical relation and relevant evaluation conditions, and visibly mark the unresolved gap construction for review. Inspect the transition into the empirical cut comparison and the comparison of candidate explanations. Preserve all other prose, equations and footnotes; verify the outline hash and record the next checkpoint. R12 is not part of this revision.

**Recovery checkpoint:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r11a-x7hmpx99/` contains byte-identical copies of the draft and progress log before R11a. Baseline commit remains `422ce72`; pre-existing changes are left untouched.

**Rulings applied.**

- **F11 resolved for rendering, user (2026-11-01).** The established symmetry claim in §5.1.3 now concerns lexical regions and cuts. Removed the general conditional claim about transformed processing and response rules, together with the discussion of what a full dynamical proof would require. Retained the fixed terminating prior, separate class fits and large-gain comparison because these conditions explain how the lexical relation bears on fitted responses. The cut comparison retains its matched-condition and response assumptions. No new claim about full inference symmetry is adopted, and decision O9 is unchanged.
- **F12 remains provisional by user instruction (2026-11-01).** Added visible editorial markers to the positive-width extension in §5.1.4 and its use in §5.1.5. The omitted-boundary argument remains distinct from the proposed finite-resolution construction. Revised the comparison of candidates to avoid calling the omitted boundary itself a positive-width gap. The proposed endpoint dynamics remain contingent on a construction connecting those dynamics to affirmative access. No gap-width rule or mechanism has been supplied or approved.

**Alignment and flow inspection.** Read §§5.1.3–5.1.5 continuously after the edits. The lexical relation now leads through the evaluation conditions to profile differences and the cut test, without a detour through a broader dynamical theorem. The provisional markers identify editorial status and are not additional scientific premises. In §5.1.5, “whereas” contrasts the two locations of a possible failure of partition; the positive-width extension is stated separately and conditionally. The established topology discussion and separate-cut candidate remain unchanged. No new source, empirical result or equation was introduced.

**Verification.** The draft before §5.1.3 is byte-identical to the R11 checkpoint. The diff contains only the three intended sites in §§5.1.3–5.1.5. All headings, 39 displayed equations and their labels, and 17 footnote definitions are unchanged; mathematical delimiters remain paired. The outline hash is unchanged. The draft contains 31,635 whitespace-delimited words, including the provisional editorial markers. No notebook was edited or executed, and no commit was made while the rendering workflow remains open.

```text
b8aa74ed59c609be6b7b8665c2a2e9a9085a71e423b24c1de8e9aa26327fcb52  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next: R12, §5.2 opening and §§5.2.1–5.2.7.** Preserve the R11a draft as the starting prefix. Carry the user's F11 scope restriction forward and retain F12 as provisional pending review; an unanswered clarification is no longer the status of either finding. Apply F10 when rendering opposition-level affirmability. Begin new displays at (5.3). R12 has not started.


### 2026-11-01 — R11b: section 5 prose review

**User request:** “now review section 5 for defensive writing, use of connectors, and academic English standards.”

**Scope and plan before editing.** Review all of the drafted section 5, §§5.0–5.1.5; §§5.2 onward have not yet been rendered. Apply composition guide Entries 2–4 and 6, D11/D17, and the concise-condition direction from R9b. Identify the inference served by each qualification, remove repetition, and clarify transitions only where the relation needs marking. Preserve the user's R11a restriction of established symmetry to regions/cuts and the provisional status of the finite-resolution gap. Compare revised claims with the source and R11 corrections; preserve equations, evidence, citations and all preceding sections. Record changes and an alignment checkpoint before resuming R12.

**Recovery checkpoint:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-review5-4ukwpyvx/` contains byte-identical pre-review copies of the draft and progress log. The starting draft SHA-256 is `b8aa74ed59c609be6b7b8665c2a2e9a9085a71e423b24c1de8e9aa26327fcb52`.

#### Changes and alignment inspection

| Site | Revision | Preserved scope or supporting relation |
|---|---|---|
| §5.0 | Consolidated repetitive descriptions of what the conjectures concern and removed a redundant sentence about the individual-response check. | The alternatives level awaits implementation; the later check supports one prediction of Conjecture II. The four designated conjectures remain distinct from other proposed design elements (F8). |
| §5.1 opening | Stated the question that organizes the section, then distinguished differences in region extent from failures of complementarity. | The transition concerns the lexical relation and the cut comparison, not a theorem about full inference dynamics (F11). |
| §5.1.1 | Shortened the statement of the scale-identity position, moved the exposure-ensemble clarification beside the shared-set claim, and clarified the contrast between undirected order and naming zero. | One criterion should ultimately define a scale; the choice remains open. All four candidate identity criteria and their mathematical roles are retained. |
| §5.1.2 | Replaced a loose inferential summary with a direct distinction between the domains of the two reversals. | Boolean truth values and scalar degrees remain distinct; the definitions and Eq. (5.1) are unchanged. |
| §5.1.3 | Connected the O-corner paragraph to lexical representability and explicitly returned to the adjective comparison. Recast the repeated caveat about movement as the respective roles of region size and empirical evaluation. | Common-threshold complementarity, the unmirrored terminating prior, separate class fits and large-gain approximation remain explicit. The hard-entry/five-bin condition and finite-strength contrast are retained (MC68). |
| §5.1.3 | Organized the two empirical departures around concentration and the relation between antonyms; clarified why cuts provide the direct test. | The participant exclusion, artefact/shape contrast, matched-condition and response assumptions, and partial dependence of the two findings are unchanged. |
| §5.1.4 | Introduced affirmability by its explanatory role; used “Note that” to distinguish failure of continuity from failure of Boolean duality. Reorganized the finite-grid paragraph around the continuum/grid contrast and the representation required. | Classical Boolean truth conditions remain intact (F10/MC69). The affirmative/refutative definitions, topology and Eq. (5.2) are unchanged. |
| §§5.1.4–5.1.5 | Removed the repeated announcement that endpoint dynamics need another step from §5.1.4; retained the specific requirement in §5.1.5 to specify how affirmative access affects the cut's dynamics. | F12's derivational gap is retained once at the relevant comparison. Both provisional markers and the positive-width passage in §5.1.4 are verbatim. |
| §5.1.5 | Stated what a cut-placement mechanism must determine, consolidated the open empirical requirements, and clarified the contrast with full–empty. Replaced a repetitive concluding disclaimer with the transition to the proposed alternatives level. | Independent cuts permit a gap under the stated ordering condition (MC70); no widths or item-specific displacements are predicted. The choice between candidates and their possible equivalence remain open. |

**Connector audit.** Added “however” where finite lexical strength qualifies the hard-entry comparison and where the finite grid differs from the continuous scale. Used “whereas” for explicit contrasts in representational requirements and image types. Retained “therefore”/“thus” only where the stated premises support the inference, including the reason for comparing cuts and the additional representation required by the first candidate. Removed the earlier concluding “therefore” that appeared to derive a theoretical choice from unresolved questions. No connector supplies a new symmetry theorem, gap-width rule, causal mechanism or claim of unique explanation.

**Academic English and reference audit.** Replaced repeated negative caveats with the relevant positive claim or a specific requirement for derivation. Preserved substantive conditions rather than treating every limitation as defensive. Reviewed demonstratives and pronouns for identifiable antecedents; used named quantities and relations where several antecedents were available. Removed a generic reference to “the distinction” in the alternatives-level pointer. British/Oxford spelling, section-symbol references and existing author–date citations are retained. No sentence em dashes were introduced.

#### Verification and resumption checkpoint

- Read the revised section continuously and compared the changes with the outline and the R11/R11a corrections. No new scientific premise, literature attribution, result or architectural commitment was introduced.
- All prose before section 5 is byte-identical to the pre-review copy. All headings, inline mathematics, **39** displayed equations and their labels, and **17** footnote definitions are unchanged. Mathematical delimiters are paired.
- Both provisional editorial markers are unchanged, as is the full finite-resolution passage marked provisional in §5.1.4. The corresponding §5.1.5 statement remains conditional on that unresolved extension. F11 remains limited to established relations among lexical regions and cuts.
- Section pointers were checked against existing draft headings and the future outline targets. The outline, composition guide and Bogacz reference retain their checkpoint hashes. No notebook was edited or executed; unrelated files remain untouched.
- Section 5 decreased from **2,738 to 2,644 words**; the whole draft contains **31,541 words**, including headings, mathematics, tables, footnotes and editorial markers. These counts describe the saved files, not a new length target.
- No further user ruling is required for this prose review. F12 remains provisional by the user's direction; F8 and F10 retain their later audit tasks. The rendering workflow remains open; no commit was made.

```text
999602ad8db60152b1bb4a0384e37da6cec89d5522129c30efb828906023ef60  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next: R12, §5.2 opening and §§5.2.1–5.2.7.** Preserve the R11b-reviewed draft as an exact prefix. Continue equation labels at (5.3). Apply F10 to the opposition-level use of affirmability, carry the F11 scope restriction forward, and keep F12 provisional pending the user's review. R12 has not started.


### 2026-11-01 — R12: §5.2 opening and §§5.2.1–5.2.7

**Plan before drafting.** Preserve the R11b draft as an exact prefix. Read the outline and relevant revision rulings, then render the existing-gain motivation, binary design, alternative cut and affirmability, design/evaluation motivations, four questions, and Katzir comparison. Check literature attributions against primary sources and existing source audits; check locality against the fixed-pair m = 1 result. Carry the F11 regions/cuts restriction into §5.2.5 and F12's provisional status into proposed endpoint behaviour. Distinguish user-stipulated opposition-level affirmability from Vickers's assertion-level account (F10). Label any new displays from (5.3), retain source footnotes, and inspect source coverage, connecting claims, defensive writing and paragraph transitions before saving. No notebook execution or outline edit is authorized or needed.

**Recovery checkpoint:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r12-va4ygmb7/` contains byte-identical pre-R12 copies. Starting draft SHA-256: `999602ad8db60152b1bb4a0384e37da6cec89d5522129c30efb828906023ef60`.

**Early findings for review.**

- **F13 — Endpoint convention for the empty solution (§5.2.3).** The user explicitly made θ_A inclusive (revision 2, R2-117/§17.31), while the same ruling retains an empty solution at θ_A = −θ_L. As an ordinary closed interval, [−θ_L,−θ_L] is a singleton. The present lexical exclusion includes the lower boundary, so an intersection with that exclusion could explain the intended empty solution, but the proposed level's boundary/cell convention is not specified. Asked whether to use that convention or retain the passage as provisional. Do not silently change the inclusive upper endpoint or treat a singleton as empty.
- **F14 — Constituent alternatives and complementation (§5.2.3).** The Mary example is expressly user-directed (revision 2, §17.10). Mary left, someone else came and someone else did not come are not in general Boolean complements of Mary came; the underlying contrast domains and temporal conditions are unspecified. Preserve the illustrative purpose without presenting these examples as derived kernel identities. Asked whether to retain them provisionally or use only the ordinary sentential negation. Continue independent subsections while awaiting the optional answers.

**User rulings received during R12 (2026-11-01).** F13: “Keep the endpoint convention provisional.” F14: “Retain as provisional illustrations.” Both will be visibly marked in §5.2.3. No further choice is inferred from these answers.

**Source and claim checks before rendering.**

- **MC72 — Present gain and contextual relevance.** A14 and §3.7 establish the absence of a represented alternative inside a trial. The gain can carry exposure effects, but a world prior can still vary by context. Scope the missing contextual-relevance mechanism to alternative selection rather than claiming that the architecture is wholly context-insensitive.
- **MC73 — One opposition and locality.** Nb appdx. C §2 gives one separating column for a fixed complementary pair on a domain; nb appdx. B, Locality, and A4 give local gain plasticity at m = 1 under the single-projection interpretation. Neither result proves that one common column/gain serves changing cuts or a whole cascade. Keep that condition explicit. The binary restriction is a design choice; Bogacz's locality requirements do not entail binary branching.
- **MC74 — Coordinate, concavity and criterion.** Distinguish the alternatives unit's log-odds state from the scalar degree coordinate ζ. In the ordinary log-odds origin complementation sends x to −x; c−x permits a shifted origin, whose application to a restricted domain remains unspecified in §5.4. The affine/anchored concavity argument concerns the proposed state maps at fixed parameters, not arbitrary dynamics of θ_A. The one-unit sign reports mass position if aggregate odds are represented; forming those odds from a field still requires regional sums, and mass shift is a different comparison.
- **MC75 — Opposition-level affirmability (F10).** Revision 2 §§22.39–22.40 explicitly define and approve a property of the opposition: one member can be affirmed and ignorance is absent. State the common status of the two members at that level, separately from affirming the truth of either member. This is the paper's proposed extension, not a theorem of Vickers's assertion-level topology. The equivalence with exhaustification and the treatment of focus/partitives remain the paper's commitments.
- **F15 — Maximality and the lawyers example.** Marty (2019, p. 152, example 27c; local filename Marty_2009.pdf) gives felicity when it is not known whether John has three or four lawyers. Chierchia (2010, p. 135, Eq. 73b) defines the definite by the maximal individual within its predicate extension; that definition does not by itself choose the larger cardinality across epistemically possible worlds. Preserve the outline's larger-scale interpretation as a provisional proposal needing an additional account, not as a consequence attributed to Chierchia. The author's negation/revision judgements remain explicitly untested; no universal requirement for the connective because is established by those examples. This refines the earlier F5 warning about the partitive argument.
- **MC76 — Antonym evidence and H1 scope.** Apply F11 to §5.2.5: exact lexical complementarity rules out a gap in the lexical partition, not every response pattern of every symmetric model. Preserve the matched linking assumptions, 11/12 image-set scope and the 23-participant qualification for shapes. At Z = 6, H1 is supported over the tested configurations in its domain; the source's “whole domain” is stronger than §4.1.7 establishes.
- **F16 — Interior cut and consistent strengthening.** The inclusive solution θ_A = θ_L admits all (R2-117); retaining lexical cuts therefore cannot alone guarantee an exhaustive reading. More generally, a proposed internal cut does not yet establish downward mode/mass shift relative to q_lit for every prior. Preserve consistent strengthening as the proposed benefit to be derived from the cut dynamics and linking read-out. Do not turn domain restriction into a proved shift criterion.
- **F17 — Empty output and the symmetry problem.** In Boolean truth conditions, denying both all and not all leaves an empty domain, which is incompatible with a true existential some. Preventing readmission outside the lexical domain establishes containment, not non-emptiness or Boolean consistency. Render the two ordinary solutions as separate resolutions of one alternative; leave the proposed empty solution, utility avoidance and the move from denial to non-affirmation explicitly unresolved. This is connected to F13 and F10, not an implemented resolution of the logical problem.
- **MC77 — Katzir comparison.** Checked Katzir (2007), pp. 672–674, 678–679 and 685–686. Include contractions alongside deletions/substitutions; distinguish the initial lexical source from the final source including subtrees and the discussion of nearby structures. Candidate generation alone does not entail not most: use additionally requires the strength/weak-assertability conditions already stated in §1.6. No processing-cost measurement for Katzir's contextual alternatives is supplied. The proposed graded accessibility of cuts and the proposed extra effort for most are retained as this paper's commitments, not measured results.

**Primary-source evidence.** Re-read the cited Katzir passages; Chierchia et al. (2012), pp. 2304–2305, on exhaustification and embedded enriched readings; Marty (2019), p. 152, example 27c; Chierchia (2010), p. 135, Eq. (73b); and Barker (1998)'s proper-part treatment. Local extraction paths are `/private/tmp/r12_katzir07.txt`, `/private/tmp/r12_Chierchia_scalarimplicature_2012.txt`, `/private/tmp/r12_Marty_2009.txt`, `/private/tmp/r12_Chierchia_2010_massnoun.txt` and `/private/tmp/r12_Barker_Partitives_1998.txt`. Used the already-checked background for Ronai and Xiang, Levinson, and Kwisthout and van Rooij; this batch adds no new claims about their experiments or algorithms. No new external research was needed for these source-preserving edits.

#### Source-to-draft alignment

| Source site | Rendered content and scope |
|---|---|
| §5.2.1, three bullets | Shared exposure-dependent gain, no unobserved utterance in the within-trial objective, accessibility/relevance distinction, and Levinson's alternative-keyed defeasible defaults. Context sensitivity of the world prior is distinguished from selection of a current alternative (MC72). |
| §5.2.2, design and binary coordinate | Complementary pairs on each available domain; one separating direction for a fixed pair; proposed cascade and one utility dimension. Eq. (5.3) states the affine involution, defines its fixed reference point, and uses φ_a consistently with the upcoming §5.4. |
| §5.2.2, concavity and mass criteria | Conditional affine/anchored state concavity, possible non-concavity in θ_A, and the log-odds equivalent of mass position in Eq. (5.4). Regional aggregation and the distinct mass-shift comparison are retained (MC74). No alias was added for the existing q_H mass. |
| §5.2.2, tilt and width | Preserved the single-column loss/fixed-ratio issue and the proposed distributed realization across cuts. Within-trial width remains a design proposal requiring composed maps. |
| §5.2.3, binarity and Mary | Retained all user-provided illustrations under the visible F14 marker, as requested during this batch. They are not asserted as Boolean-complement identities. |
| §5.2.3, some and third solution | Eq. (5.5) retains the two intended readings and the inclusive upper cut. The endpoint/empty convention remains visibly provisional under F13; intended lexical containment and proposed utility resistance remain, with a pointer to the missing dynamics. |
| §5.2.3, accessible cuts | Retained arbitrary positions, lexicalized accessibility, the effortful most reading, exposure and within-trial anchoring. The mechanism remains unspecified. |
| §5.2.3, selection and continuation | Defined opposition-level affirmability using the user-approved formulation in revision 2 §§22.39–22.40, then retained its stipulated equivalence with exhaustification. Preserved focus, partitive domain, consequence/condition distinction, ignorance reading and the predicate-level response to the maybe-all continuation (F10/MC75). |
| §5.2.3, presupposition and input | Retained common-ground/affirmation assumptions, the three author judgements, Barker's entailment comparison, Marty's example and stress-at-input requirement. The larger-cardinality explanation is marked provisional (F15); the connective example is reported as the author's judgement without asserting a sourced universal necessity. |
| §5.2.4, locality | Retained the fixed-pair m = 1 result and its single-projection interpretation; binary restriction is distinguished from Bogacz's locality definition. Changing cuts, one column across domains, composed maps, alternative gains and untested local equalization remain explicit (MC73). |
| §5.2.4, complexity | Retained negative search, n + 1 states, binary branching, balanced cuts at every depth, bounded work, conditional logarithmic depth, failure of endpoint-only cuts to demonstrate it, and the proposed midpoint-most test. No empirical complexity saving is claimed. |
| §5.2.5, antonyms and placements | Preserved exact lexical complementarity, response-linking conditions, 11 shape/12 artefact image sets, the participant qualification, both cut placements, the endpoint-representability consequence and open choice. F11 replaces the broader full-model claim; F12 remains provisional (MC76). |
| §5.2.5, consistent strengthening | Retained tested mode-position support at Z = 6, extra mode-location operation, literal-baseline comparison, upward/downward shifts, opposite floor trends and the proposed alternative-specific suppression. Consistent shift remains a benefit to derive, not a consequence of cut containment alone (F16). |
| §5.2.6, four questions | Preserved cardinality, membership across levels, selection by cut position and both motivations. No additional restriction on the inventory was introduced. |
| §5.2.6, symmetry problem | Retained the two ordinary resolutions, the within-domain kernel, intended containment at high strength and possible crossing at low strength, and the proposed ignorance account. Distinguished containment from non-emptiness and non-affirmation from Boolean denial (F17). The source's unqualified “not a contradiction” is not silently certified. |
| §5.2.7, Katzir | Retained structural generation, contextual availability, fixed-pair versus variable-set contrast, kernel versus lexical antonym, most, graded accessibility and the unevaluated comparison. Primary-source checks require distinguishing candidate generation from use and structural availability from a measured processing cost (MC77). |
| Footnotes ignorance/commonground | Added both source footnotes in paragraph form, preserving the one-representation commitment and the context-set/support modelling assumption. |

The source's broad connective claim about the presupposition-denial example and default not-most attribution have been narrowed to the evidence available, with their rationale recorded in F15/MC77. The proposed meaning of the lawyers example, endpoint convention, and compound illustrations remain reviewable in the draft rather than being replaced with new mechanisms. The two claims that need a derivation, consistent shift and admissibility of the empty outcome, are retained as unresolved design requirements (F16/F17).

#### Connecting claims and composition inspection

- The opening links the missing within-trial alternative to the proposed level, without claiming that a particular extension is uniquely necessary. The current gain's exposure dependence comes from A14/§3.7.
- Eq. (5.3) expands the outline's c − x notation by defining the involution and its fixed point; c is an unspecified coordinate reference, not a newly fitted parameter. φ_a names the proposed alternatives state, while ζ remains the degree coordinate. Eq. (5.4) is the algebraic log-odds equivalence already asserted by the source, with its positive-mass condition explicit. Eq. (5.5) formats the two source readings and places the inequality outside the interval endpoint.
- The locality argument names the two factors physically available at m = 1, then states the separate requirements for extending the result. The complexity argument retains its own premises; neither argument is used to prove the other.
- The affirmability equivalence is attributed to the proposal, not to a derivation from Vickers. The common-ground inference is conditional on the stated modelling assumptions. The author's example judgements are not presented as experimental findings.
- “However” marks the contrast between saved read-out normalization and regional aggregation, and between default implicatures and the current learned gain. “Whereas” identifies the comparison dimension. “Therefore”/“consequently” are confined to the stated exposure, opposition-status or representation premises. New connective language does not establish the missing gap, dynamic or presupposition mechanism.
- Read the full batch continuously for paragraph purpose and flow, including §5.1.5 → §5.2 and the transition to §5.3. Retained substantive qualifications at the inference they limit. No generic circuit-level disclaimer was added. The single standalone “it” refers unambiguously to the immediately preceding inventory; technical terms are repeated where pronouns would obscure their referents.

#### Verification and checkpoint

- The full R11b draft remains an exact byte prefix. The added text is identical to the checked scratch prose at `/private/tmp/render_r12_prose.md`; previous sections, headings, equations, tables and footnotes are untouched.
- Three new displays carry unique labels **(5.3)–(5.5)**, for **42** total. All mathematical delimiters are paired. The **19** footnote definitions have matching references, including the two new definitions. All seven new subsection headings are present.
- New equation references resolve to existing labels; section pointers were checked against present draft headings and future outline targets. No obsolete §1.7.4 pointer, sentence em dash or residual outline bullet occurs in the batch.
- Source attributions were checked as recorded above; m = 1 was checked against the existing Appendix B/C derivations, and the evaluation claims against the reviewed §4 and its stored-evidence record. No new empirical result was calculated. No notebook was edited or executed.
- The batch contains **3,769 words** and the draft **35,310 words**, including headings, equations, tables, footnotes and editorial markers. The outline, guide and Bogacz reference retain their hashes; unrelated files remain untouched.
- F13/F14 have explicit user-directed provisional dispositions. F15–F17 remain visible review concerns in the argument/progress record; their missing premises are not adopted. F12 remains provisional, F11 remains resolved for rendering, and F5/F8/F10 carry forward as described above. No commit was made while the overall workflow remains open.

```text
3b3b97d206df821a6880dd1db4277503a09d270175eb407248d33e20528ace86  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Next: R13, §§5.3.1–5.4 and their associated footnotes.** Preserve the R12 draft as an exact prefix unless the user first requests revisions. Begin new displays at (5.6). Carry the provisional endpoint/affirmability questions into Conjectures II and IV, retain the F11 regions/cuts restriction, and distinguish the existing check of Conjecture II from implementation of the additional level. Inspect the mechanical analogy and any new claims about cut equilibria before rendering them. R13 has not started.


### 2026-11-01 — R12a: user ruling on F13

**User instruction:** “Yes, apply”, in reply to the F13 replacement text drafted in conversation. The outline is unchanged.

**Recovery checkpoint:** `/private/tmp/claude-501/-Users-flog-Desktop-predictive-coding/ed3d0344-dd4a-46be-871e-70c46d035575/scratchpad/r12a-recovery/` contains byte-identical pre-R12a copies. Starting draft SHA-256: `3b3b97d206df821a6880dd1db4277503a09d270175eb407248d33e20528ace86`, the R12 checkpoint.

**F13 resolved for rendering, user (2026-11-01).** The provisional marker is removed.

| Site | Was | Now |
|---|---|---|
| §5.2.3, lead-in to Eq. (5.5) | The cut is the inclusive upper endpoint; no statement of the boundaries | States the exclusion \(\zeta\le-\theta_L\) and the cell \([\theta_L,Z]\); stipulates that a cut at \(+\theta_L\) retains the whole cell of *all*, written as an inclusive bound at \(+\theta_L\) |
| Eq. (5.5) | \([-\theta_L,\theta_A]\), \(\theta_A<\theta_L\); \([-\theta_L,\theta_L]\), \(\theta_A=\theta_L\) | \((-\theta_L,\theta_A]\), \(-\theta_L<\theta_A<\theta_L\); \((-\theta_L,\theta_L]\), \(\theta_A=\theta_L\) |
| §5.2.3, third resolution | Marked provisional; singleton at \(\theta_A=-\theta_L\) left unresolved | \((-\theta_L,-\theta_L]\) is empty; adds the discontinuity at \(+\theta_L\) and the absence of an empty normalized read-out (3.11) |
| §5.2.6, third solution | “The unresolved endpoint convention and the proposed resistance from utility therefore matter …” | “The proposed resistance from utility therefore matters …” |

**MC78 — Lower bracket of Eq. (5.5).** The source and R2-117 write \([-\theta_L,\theta_A]\), but `main.ipynb`, cell 5, excludes \(\zeta\le-\theta_L\) under *some*. The bracket is changed in the draft only. R2-117's inclusive upper endpoint and the bound at \(+\theta_L\) are retained. \((-\theta_L,Z]\) was considered and not used, since R2-117 restored the bound at \(+\theta_L\).

**Grid check (101 nodes, \(Z=6\)).** No node lies on \(\pm\theta_L\) at any of \(n=2,3,4,6,8,10,16,32,64,128\). At each of those \(n\), the former \([-\theta_L,\theta_L]\) retains no node of the cell of *all*. At \(n=10\), the convention retains all 26 nodes and equals the truth region of *some* at \(+\theta_L\), and gives an empty region at \(-\theta_L\). The reflected region of *not all* at \(-\theta_L\) equals the truth region of \(\ker\chi_{\textit{all}}\). This check concerns regions only; no notebook was edited or executed, and the alternatives level has no dynamics to run.

**Points carried forward.**

- **F18 — Label of the second reading (§5.2.3), awaiting the user's ruling.** The draft says that in the second reading “the alternative is resolved as *not all*”. The complement of the retained region within the domain of *some* is then empty, whereas that complement contains *all* in the first reading and is the whole domain in the third. If the negation took in *not all*, the retained region would be the cell of *all*. The former notation also fails, since its complement is the cell of *all*. R2-113 describes this position as “nothing excluded”. The sentence is left unchanged. The reviewing agent recommended describing the reading as the opposition left unresolved, consistently with §5.2.6.
- **F19 — The form \([\theta_A,\theta_L]\) has two uses in the outline, for R13.** Conjecture II (§5.3.2) requires the upper end to retain the top cell, since the form coincides with *all* when the cut is at one. The O corner (§5.3.4) requires the upper end to exclude that cell, since *not all* is the kernel of *all*, which gives \([\theta_A,\theta_L)\). §5.2.5's use speaks of the adjective's own ordering and is unchanged. R13 must keep the two uses apart.

**Verification.** The diff contains exactly five changed lines (1099, 1103, 1105, 1113, 1157). All 76 headings, 42 displayed equations with unique labels, and 19 footnote definitions are unchanged, and mathematical delimiters remain paired. The F12, F14 and F15 markers are unchanged. The draft contains **35,451 words**. The outline, guide and Bogacz reference retain their hashes. No commit was made.

```text
a1ddda9d3453f1da478fee5a0d53cb576ab58bcb390dd7ce799c98a3658ab340  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

### 2026-11-01 — R12b: user ruling on F18

**User instruction:** “Yes, reword it”, in reply to the question whether the second reading should be described as the opposition left unresolved. The outline is unchanged.

**F18 resolved for rendering, user (2026-11-01).** The starting draft is the R12a checkpoint.

| Site | Was | Now |
|---|---|---|
| §5.2.3, after Eq. (5.5) | “in the second, the alternative is resolved as *not all*” | “In the second reading, the opposition between *all* and *not all* is left unresolved: the cut excludes no part of the domain, and neither member of the opposition is affirmed.” |
| §5.2.3, empty position | “a third resolution” | “a further resolution” |
| §5.2.6, symmetry problem | “Resolving the single alternative in either of the two ways in Eq. (5.5) yields an intended reading of *some*, one exhaustive and one admitting *all*.” | “The two positions of the single cut in Eq. (5.5) yield the intended readings of *some*: one position resolves the alternative as *all* and gives the exhaustive reading, and the other position leaves the opposition unresolved and admits *all*.” |
| §5.2.6, empty position | “The third, intended empty solution”; “this third solution” | “The further, intended empty resolution”; “this empty resolution” |

**MC79 — “Third” withdrawn in the draft.** With the second reading unresolved, the empty position is the second resolution rather than the third, so the ordinal is replaced by “further”. The outline keeps “third solution” in §§5.2.3 and 5.2.6.

**Point carried forward.** At \(\theta_A=\theta_L\) the kernel of the retained region is empty within the domain of *some*, so the statement that a level holds a resolved meaning and its kernel (§§5.2.2–5.2.3) describes the resolved positions only. §5.2.6 already requires the dynamical account to represent an unresolved opposition as well as a resolved one (§5.4, item 7). R13 should keep item 7 consistent with this wording, and should not reintroduce “the alternative is *not all*” or “third solution” when it refers to §§5.2.3 and 5.2.6.

**Verification.** Compared with the pre-R12a copy, the diff contains exactly seven changed lines (1099, 1103, 1105, 1111, 1113, 1155, 1157). All 76 headings, 42 displayed equations and 19 footnote definitions are unchanged, and mathematical delimiters remain paired. The F12, F14 and F15 markers are unchanged. The draft contains **35,485 words**. The outline retains its hash. No commit was made.

```text
3ea870c7d1925587806cf30f947a280037d17f76daa163e9c7e4ac35fb249785  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

**Next: R13, §§5.3.1–5.4 and their associated footnotes.** Preserve the R12b draft as an exact prefix unless the user first requests revisions. All other R13 instructions above stand; add F19 and the point carried forward from R12b.


### 2026-11-01 — R13: review of intervening changes and §§5.3–5.4

**User instruction:** “Another agent has made some changes. Review the changes and continue to the next batch.”

**Plan before editing.** Compare the current files with the reconstructable R12 checkpoint; review R12a/R12b and their recorded rulings against the lexical masks and read-out. Preserve the reviewed draft as an exact prefix, then render §§5.3.1–5.4 and the three remaining §5 footnotes. Distinguish the top-inclusive adjective region from the O-corner kernel (F19), maintain the unresolved-opposition reading (F18), and carry F10–F12/F16–F17 into the conjectures. Check numerical claims against stored outputs, the mechanical analogy against a primary source, and all eight derivational tasks against the outline. Review paragraph flow, connector implications and the role of every qualification. Do not edit or execute the notebook or change the outline. Label any new displays from (5.6).

**Recovery checkpoint:** `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r13-ff_ykbir/` contains byte-identical copies of the current draft and log. Starting draft SHA-256: `3ea870c7d1925587806cf30f947a280037d17f76daa163e9c7e4ac35fb249785`.

#### Review of the other agent's changes

Reconstructed the R12 draft from the pre-R12 copy plus `/private/tmp/render_r12_prose.md`; its SHA-256 is the recorded `3b3b97…ace86`. The current draft differs only at the seven lines recorded by R12a/R12b. The outline, guide and Bogacz reference are unchanged. The progress log carries the corresponding user rulings and updated resumption notes.

- The open lower bound agrees with the current lexical mask, which excludes ζ ≤ −θ_L. The equality case then gives an empty truth region. Retaining the whole all-cell at the inclusive upper bound is explicitly a convention, not ordinary point-interval notation. Preserve the stated discontinuity and the distinction between truth-region emptiness and normalized read-out. No additional numerical test is needed for these algebraic facts.
- The revised second reading appropriately leaves the opposition unresolved and excludes no part of the some-domain. The former “alternative is not all” wording is not to be reintroduced. The dynamics must still represent this unresolved state alongside resolved pairs.
- The changed text creates no unrecorded result or evidence of an implemented alternatives level. The earlier F12/F14/F15 review markers remain intact. F19 is a real distinction to carry into R13: the adjective region retains its own top cell, whereas the O-corner region excludes the cell of all. The review requires no reversal of R12a/R12b.

#### Alignment issues identified before drafting

- **MC80/F19 — Distinguish the two upper boundaries.** Conjecture II uses [θ_A,θ_L] in the adjective's own ordering, with the endpoint-cell retention convention of §5.2.3. The O corner is the kernel of all and therefore requires an open upper bound at θ_L in the shared quantifier coordinate. Reflection of an ordinary interval (−θ_L,a] gives [−a,θ_L), not [a,θ_L]; when θ_A denotes the lower cut in the reflected representation, its coordinate must be understood in that representation. State the reflection in words and make the role of θ_A explicit. At the literal O-corner position, the mirrored endpoint-cell convention includes the whole none-cell. This is a consequence of the already-adopted complement/reflection conventions, not a new dynamical claim.
- **MC81 — Atomicity and fit scope.** Conjecture I concerns stability in fixing n, which the across-run parameter sweep does not measure. Preserve the gain-only status of Eq. (A4) and the unlearned threshold/clamped lexical field. The maximum-class search gives no upper bound within the searched range; the minimum fit is n = 4, Λ = 23.11, R² = 0.456, while the literal listener's Λ fit is flat over 32–128. The H1 mentioned in this source paragraph is the adjective hypothesis of §4.2, not the quantifier hypothesis of §4.1; retain the local scope if named.
- **MC82 — Classes, equilibria and the individual-response check.** The proposed cut must be determined by the item's quantities, with no extra class label choosing a start or equilibrium. The existing implementation does use a stipulated class-to-entry map; avoid saying it has derived class membership. One cut per fixed set of quantities does not itself prove one mode in an aggregate over heterogeneous listeners. Preserve consistency after participant exclusion as a check of a prediction, not identification of a dynamical landscape; neither a failure to reject unimodality nor the top-image response pattern establishes a mechanism.
- **MC83 — Endpoint behaviour and gap.** Carry F12 forward: the distinction between exact endpoint equality and exceeding an endpoint does not derive an unattainable zero or a finite-width gap. Describe the near-zero cut as the proposed connection between the candidates. Under high lexical strength, crossing resistance remains proposed; it is not a hard bound already proved. Conjecture III retains the mixed maximum/minimum scope and the aggregate/individual-response distinction.
- **MC84 — Mechanical analogy.** The source calls a balance point between two attracting bodies L₁ and says any displacement falls to a body. In the three-body problem L₁ is an unstable equilibrium in the rotating frame; this is not a derivation of the model's gradient dynamics. Retain the analogy and the need to establish interior stability, with the rotating-frame qualification; do not claim that a rotating frame stabilizes L₁ or that every perturbation follows the one-dimensional picture. Checked [NASA's Planetary Orbits chapter](https://science.nasa.gov/learn/basics-of-space-flight/chapter5-1/); add its supporting reference in R15 without changing the outline bibliography.
- **MC85 — Derivational checklist.** Keep the eight numbered tasks identifiable because preceding paragraphs cite item 7. Expand that item to carry the resolved endpoint convention, its discontinuity, the distinction between empty truth region and normalized read-out, and the unresolved opposition from R12a/R12b. A nonzero μ_u is necessary but not sufficient for a finite learned gain: the relevant one-column prior projection must also be nonzero. Preserve the distinction between fixed-parameter affine-state concavity and possible non-concavity in the new cut.

**Sources checked.** Read revision 2 §19.3 and the consolidated §§5.3–5.4; nb appdx. A Eq. (A4) and its gain/threshold discussion; stored Code Cell F fit and individual-pattern outputs; the reviewed §4.2.2/§4.2.6; Kennedy and McNally (2005), p. 361, on context-dependent standards; and the NASA source identified above. The standard Python lacks pypdf, so the PDF read used the existing `.venv` environment. No dependency was installed and no model was run.

**MC86 — Reflection versus the defined flip.** The bounded-region transformation in §§5.3.2/5.3.4 is an order reflection: an upper alternative cut becomes a lower one. The defined flip in Eq. (5.1) also complements truth values. Use “reflected” for this interval transformation and reserve “flip” for the previously defined reversal-and-complement relation. This avoids silently applying Eq. (5.1) to obtain a region that ordinary reflection, rather than that equation, yields.


#### Completed rendering and alignment inspection

The R13 batch adds **2,733 words**, including headings and three footnotes, against **2,628 words** in the corresponding source content (excluding the two footnotes already rendered in R12 and the section divider). The full draft now contains **38,218 words**. The introductory paragraph of §5.3 connects the four conjectures by their explanatory roles without claiming that one follows from another.

| Source subsection and items | Rendering and inspection |
|---|---|
| §5.3.1: conjecture; θ_L proposal; suspended conclusion; sweep; endpoint observation | Three paragraphs distinguish atomic stability from the across-run n sweep, then connect the gain/threshold learning requirement to interpretation of the class fits. Retains the relative-class comparison still needed. The final redundant implementation disclaimer was removed because the required unclamping and threshold specification already identify the missing processes. MC81. |
| §5.3.2: form; state placement; hovering connection | Establishes lower-cut orientation and the top-cell convention, then places the cut as an inferred state under the second placement. Explicitly distinguishes the reflected some-region's excluded upper endpoint from the adjective's retained top cell. F19/MC80/MC86. Endpoint asymmetry and a positive-width gap remain proposed, with the F12 qualification attached to the inference concerned. |
| §5.3.2: item quantities; attraction; options (a)/(b); response patterns | Develops the candidate attraction/interior terms before comparing unique and multiple resting points. Retains both interpretations of the 23 participants and the limited consistency check. Heterogeneity is not treated as guaranteeing a unimodal aggregate. MC82. |
| §5.3.2: suspended candidate identity; crossing | Ends with boundary resistance and the derivation needed to relate affirmative access to cut placement. Distinguishes a representational endpoint convention from a dynamical force. MC83. |
| §5.3.3: partition; present architecture; observations; scale identity; remaining work | Two paragraphs distinguish antonymy from complementation, then connect the empirical motivation to the two proposed departures from a partition. Retains the condition on cut ordering and the provisional positive-width extension. |
| §5.3.4: lexical gap; representation; conjecture | Introduces the explanatory question before the conditional settling argument. The reflected region is [θ_A,θ_L), with θ_A explicitly interpreted as the reflected lower cut and the mirrored none-cell convention stated. The adjective comparison is limited to the movable lower cut and proposed endpoint behaviour. |
| §5.3.4: Horn comparison; six remaining requirements | Preserves the account's proposed endpoint asymmetry, independent orientation, type distinction, acquisition problem, availability of complex not all, and possible extension to connectives/modals. The acquisition and orientation requirements explain what a lexicalization account must supply rather than disclaiming explanatory relevance. |
| §5.4: notation; eight numbered requirements; implementation status | Eight numbered prose paragraphs retain existing item references. Item 7 has a continuation paragraph for unresolved oppositions, affirmability and the relation to Vickers. Integrates R12a/R12b requirements without claiming that they are derived. MC85. |
| Footnotes attractor, regions, countmeasure | All three retained. The mechanics analogy is corrected and sourced; the contrariety distinction and the scope of the Chierchia comparison remain explicit. Existing ignorance and commonground definitions are not duplicated. |

#### Connecting claims and composition review

- The reflection comparison supports a change from an upper to a lower cut, not identity of the full adjective and O-corner regions. The first paragraph of §5.3.2 was revised during inspection to make that scope explicit. F19 is addressed for rendering; no new claim about dynamics follows from the notation.
- The gain-only derivative does not establish boundary learning. The connective “therefore” in §5.3.1 links the two appearances of θ_L to the need to specify the missing threshold dependence; the source already states that distinction.
- The fitted contrast is introduced with “nevertheless” because the preceding discussion limits what the sweep measures. The fit remains relevant descriptive evidence without becoming a test of atomic stability.
- A single resting point for fixed quantities entails a common cut for listeners sharing those quantities. It does not entail a single concentration across arbitrary heterogeneous listeners. The empirical paragraph consequently reports consistency and leaves the two readings of the top-image responses open.
- The lexicalization conclusion remains an explicit if–then statement: endpoint settling asymmetry, together with the proposed lexicalization requirement, yields the predicted asymmetry. Neither premise is attributed to the existing evaluation. The adjective exception remains part of the conjecture requiring explanation.
- Read all new paragraphs continuously with the end of §5.2.7. Paragraphs proceed from representation to proposed dynamics, then empirical constraints and remaining derivations. Qualifications specify the inference they limit; generic defensive statements and a redundant disclaimer were removed. No vague standalone “it” was introduced. Technical terms and conditionals retain their scope.

#### Verification and handover

- The saved draft begins with the byte-identical R12b checkpoint. Only §§5.3–5.4 and their three footnotes were appended.
- **82 headings**, **42 displayed equations**, and **22 unique footnote definitions**. Every footnote reference has a definition and every definition is referenced. All display and inline mathematical delimiters are paired; all 42 equation labels are unique. No new display was introduced, so §5 labels still end at (5.5).
- No sentence em dash in the addition and no obsolete §1.7.4 reference in the draft. All eight numbered derivational tasks remain identifiable. F12/F14/F15 review markers in the earlier draft are unchanged.
- Numerical claims were checked against stored results; no notebook or data file was edited or executed. Outline, guide and Bogacz reference retain their pre-batch hashes. The guide's earlier authorized changes will be included in the requested commit.
- R14 is next. F12 and F14 remain under the user's provisional dispositions. R15 must include the supporting NASA reference alongside the outline bibliography and audit all citations and cross-section claims.

```text
3af62c489df182c588492df399ca4dcbd22783769cba92ba43408f78c0950c5b  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```

**Commit/push scope:** user-authorized checkpoint of the complete draft through R13, this progress record, and the existing composition-guide update. The three unrelated untracked baseline files remain excluded. The writing workflow remains open for R14–R15.

**Committed checkpoint:** `f1b3fcb` (`paper: render paragraph draft through section 5.4`) records the inspected R13 draft, preceding rendered batches, progress record and composition-guide changes. The staged whitespace check passed; only the three intended paths were committed. This receipt is saved separately so the checkpoint hash is recorded without rewriting history. Push to `origin/main` is the final action for this round; the outcome is reported in the chat.


### 2026-11-01 — R13a: whole-section review of §5

**User instruction:** “Review section 5 as a whole for flow, alignment, and style.”

**Checkpoint and scope.** Commit `fb85ce2` holds the complete starting files; recovery copies are at `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r13a-r55s7sp3`. Starting draft SHA-256: `3af62c489df182c588492df399ca4dcbd22783769cba92ba43408f78c0950c5b`. The only untracked files are the three previously recorded, unrelated baseline files. Review §5.0–§5.4 and its footnotes; preserve §§0–4 exactly, all equation displays and labels, and the user's provisional dispositions. Do not change the outline, notebooks, data or composition guide. The preceding round's commit/push request was fulfilled at `fb85ce2`; this review is part of the continuing rendering workflow.

**Plan before editing.**

1. Read §5 continuously and compare its progression with the outline: asymmetry → candidate explanations → alternatives design → conjectures → derivational requirements.
2. Check cross-section alignment against the prior rulings: mixed maximum–minimum scope; lexical-region/cut symmetry only; provisional finite-width extension; endpoint-cell conventions; unresolved second reading; distinction between adjective and O-corner regions.
3. Revise in the composition guide's order: calibrate scope, remove redundant qualifications and repeated navigation, then improve paragraph transitions, connectors and academic phrasing. Retain substantive open requirements and source-supported premises.
4. Re-read the revised section, including the transition from §4. Verify source coverage, the unchanged prefix/displays, footnotes and pointers. Record every substantive clarification and any issue requiring a later ruling.

**Initial findings.** The section's overall sequence is sound. The overview of Conjecture III needs the mixed-pair scope used in §5.3.3. Early descriptions of the binary design should describe a resolved opposition without implying that the ignorance reading is already resolved. Conjecture IV also needs to distinguish settlement of the cut from resolution of the opposition. These are consistency clarifications of claims already present, not new design choices. Several transitions repeat generic statements about derivations rather than carrying a specific unresolved question forward.


#### Findings and applied revisions

**MC87 — Scope and status in the overview.** Section 5.0 now names a minimum adjective and its maximum antonym in Conjecture III, matching §5.3.3 and the full/empty contrast. The opening attributes the two motivating questions to the preceding analysis rather than to the empirical evaluation alone, since local plasticity is an architectural motivation. The Conjecture II individual-response comparison remains a limited empirical check; the overview no longer lends that check more force than the discussion of heterogeneous listeners permits.

**MC88 — Resolved content versus the state of an opposition.** Sections 5.2.2, 5.2.3 and 5.2.6 now describe the membership of a *resolved opposition*. The two-member construction is preserved, while the wording no longer implies that every reading already resolves that opposition. In §5.3.4, settlement of the cut is explicitly distinguished from resolution of the opposition: the proposed cut could settle at the inclusive upper endpoint while all/not all remains unresolved. This follows the R12b ruling and the existing formulation of Conjecture IV; it does not specify a new state or derive a stable equilibrium.

**MC89 — Organize qualifications around the argument.** The transition from §5.1 to §5.2 now carries forward the question of how a cut is determined. Section 5.2.4 distinguishes learning/local plasticity from search/depth, and §5.2.5 identifies the two empirical motivations before discussing the alternative placements. Repeated general disclaimers about unimplemented dynamics and universally necessary alternatives were removed where the specific construction and remaining derivation already set the scope. Conditions on balanced search, fixed-pair locality, inference at fixed parameters, scalar strengthening and the literal baseline remain explicit. Section 5.4 ends with the evaluation that the derivation would enable.

**MC90 — Endpoint and terminology alignment.** The upper-boundary discontinuity now follows the two readings in §5.2.3, while the next paragraph develops the lower-boundary empty region and its distinction from the normalized read-out. Neither convention changes. The top-inclusive adjective region and the upper-open O-corner region remain distinct, as do reflection and the defined flip. Accessibility is phrased as how *readily* a cut is reached, preserving its graded character; affirmability supplies the separate proposed selection principle. The literal-listener sentence in §5.3.1 now says that the *fit*, rather than Λ itself, is flat over the reported range. The baseline in §5.2.5 is named the *base world prior* in accordance with C12.

**MC91 — Academic phrasing and evidential progression.** The unimodality result is expressed as failure to reject unimodality for any item. Its interpretation still requires an account of variation in listeners' quantities; no inference from non-rejection to a unique equilibrium is introduced. The two interpretations of top-image responses and both options for resting points remain. The orientation/acquisition transition in Conjecture IV distinguishes identifying an endpoint from explaining lexical acquisition; orientation alone is not said to derive the asymmetry. In Conjecture III, the requirement for additional evidence is scoped to an *independent* test. Minor idiomatic corrections include “For a compound expression” and “the upper endpoint of its own ordering”.

**F20 — Meaning of all at an interior cut (flagged; interpretation unchanged).** In §5.2.3, the first line of Eq. (5.5) permits any −θ_L < θ_A < θ_L, and the following sentence calls the resolved alternative *all*. For an interior cut, the excluded region contains degrees between θ_A and θ_L as well as the fixed lexical cell [θ_L,Z]. Excluding all therefore does not, by itself, identify the excluded region with that fixed lexical cell. Section 5.2.6 repeats the label, while §§5.2.3 and 5.2.7 also allow cuts associated with most. The wording may intend a resolved all with a movable threshold, or may use all as shorthand for the family of readings that exclude the lexical all-cell. These interpretations differ, and neither was selected in this style review. The approved endpoint convention, equation and first-reading wording are retained. A later theoretical clarification should specify what all denotes at these interior positions.

#### Whole-section alignment and flow inspection

| Range | Result of inspection |
|---|---|
| §5.0–§5.1.3 | The overview matches the mixed-pair scope. Scale identity, reversal, flip, region extent and the cut comparison retain their distinct roles. The transition to cuts now states the question being tested. Established symmetry remains limited to lexical regions and cuts. |
| §§5.1.4–5.1.5 | The truth/affirmability distinction, continuous/discrete distinction, and separate-cut account remain intact. F12's provisional markers and positive-width caveat are unchanged. The bridge identifies the process question that §5.2 takes up. |
| §§5.2.1–5.2.3 | Exposure-dependent gain leads to an inferred alternatives state. The binary representation, log-odds definitions and mass criterion are unchanged. Resolved membership is distinguished from the ignorance reading; accessibility and selection have separate roles. The upper-boundary and empty-region discussions are grouped by their respective questions. F14/F15 passages and the substantive focus, partitive, common-ground and stress claims remain. |
| §§5.2.4–5.2.5 | Architectural motivations precede empirical motivations. The fixed-pair locality result is not promoted to a cascade proof, and the logarithmic search estimate retains both conditions. Both cut placements and the conditional strengthening benefit remain, with F16 carried forward. |
| §§5.2.6–5.2.7 | The four questions lead to the symmetry problem and comparison with Katzir. The empty-domain consistency issue remains (F17), as does the need to represent an unresolved opposition (F18). The closing pointer now concerns Conjecture II specifically, avoiding the suggestion that all four conjectures are consequences of the cut mechanism. |
| §§5.3.1–5.3.4 | All four conjectures and their premises are preserved. The parameter sweep remains distinct from a measure of atomic stability. Conjecture II retains both dynamical options and the limited individual-response check. Conjecture III is mixed-pair-specific; Conjecture IV distinguishes cut settlement from opposition resolution and keeps the type/acquisition/orientation requirements. F19's endpoint distinction remains explicit. |
| §5.4 and footnotes | All eight derivational items remain identifiable, including the unresolved opposition, empty read-out issue, endpoint discontinuity, prior conditions and lexicalization requirements. Footnotes are byte-identical. The conclusion identifies what completing the construction would enable. |

**Connector inspection.** Added or revised connections identify their actual role: “however” qualifies fixed-parameter concavity when the cut also moves, and the apparent resolution of the symmetry problem when the empty outcome is considered; “if” states the aggregate-odds representation required for the one-unit mass criterion; the accessibility/affirmability transition distinguishes two tasks without treating graded accessibility as binary availability. The bridge between candidates and design is navigation grounded in the already stated cut-dynamics requirement. No connector converts an empirical fit into a proof of the proposed dynamics or of neural architecture. Re-read the final wording after tightening the preliminary revisions, removing an overstrong “would establish” from the concluding evaluation sentence and keeping non-rejection separate from proof of unimodality.

#### Verification and resumption

- Sections 0–4 are byte-identical to the checkpoint. All **82 headings**, **42 displayed equations**, their unique labels, and **22 footnote definitions** are unchanged. Footnote references and definitions match, mathematical delimiters are paired, and every § pointer in §5 resolves to an existing heading.
- All provisional review markers are unchanged. No sentence em dash or obsolete §1.7.4 pointer was introduced. The eight numbered derivational tasks retain their numbering. The saved changes passed the whitespace check.
- Section 5 contains **9,372 words**, compared with 9,321 before review; the complete draft contains **38,269 words**. The small net increase principally makes the unresolved-opposition and endpoint distinctions explicit; this pass improves organization and precision rather than imposing a new length target.
- The outline, composition guide and Bogacz reference retain their recorded hashes. No notebook or data file was changed or executed, no result was recalculated, and no new literature claim or citation was added. Only the draft and this progress record were edited. No further rendering batch was started.
- **Next:** R14, §§6.1–6.4. Preserve the reviewed draft unless a further revision is requested. F20 joins the carried review issues; F12/F14 retain the user's provisional dispositions. The R13a edits are saved locally, with the last published checkpoint at `fb85ce2`.

```text
88e00c949b96088e4c1fe8f12349a1170acc8b05d1aab148642a4a2182b3abc8  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```


**R13a publication instruction (2026-11-01):** The user requested resumption and a commit/push after this round. The review was already complete; verified the saved draft against the committed R13 checkpoint again, including the unchanged §§0–4 prefix, headings, equation displays, footnotes, provisional markers and outline hash. Publish only the reviewed draft and this progress file. R14 has not started.

**R13a committed checkpoint:** `a85247e` (`paper: review section 5 flow and claim alignment`) records the complete verified review and its findings. This separate receipt records the commit hash without rewriting history. Push the review and receipt to `origin/main`; R14 remains the next writing batch.


### 2026-11-01 — R14: discussion §§6.1–6.4

**User instruction:** “continue to the next batch.”

**Plan before rendering.** Preserve the reviewed draft as an exact prefix and render the §6 opening and §§6.1–6.4. Check the class-fit statistics and prior control against stored outputs; distinguish empirical pattern, fitted parameter and stipulated class mapping. Inspect slow-learning and fast-inference stopping separately against A19 and the current implementation. Read the cost/self-inference sources and apply the later user ruling in A22, which supersedes the source outline's temporal unavailability premise. Preserve the distinction between theorem, architectural limitation and proposed proxy, and between simulation cost and general architectural complexity. Use developed academic paragraphs, with connectors only for supported relations; label any new displays from (6.1). Include the selfref footnote with §6.3 rather than leaving its reference undefined until R15. Verify source coverage, equations, footnotes, the unchanged prefix and outline hash before updating the handover.

**Checkpoint:** `3b4644b`; byte-identical draft/log recovery copies at `/var/folders/nx/w3ywhj012rsbpmb538961mrr0000gn/T/render-r14-kgn2o0rs`. Starting draft SHA-256: `88e00c949b96088e4c1fe8f12349a1170acc8b05d1aab148642a4a2182b3abc8`. The known unrelated untracked files remain excluded. No notebook execution or modification is required.

**Initial alignment findings.**

- **MC92 — Class comparison.** The source's “no means” of image-type dependence is too broad: the utility contribution already changes through the represented prior. The missing mechanism is a separate image-type-dependent suppression of that contribution. Preserve the uniform-prior counterevidence and distinguish mean-position agreement from the full response profile. Restrict maximum-class plateau statements to the searched ladder and endpoint orientation to the stipulated R1/class mapping.
- **MC93 — Halting.** A19 retains the organism-level stopping question; Bogacz's differing observations do not dissolve that question. Distinguish the m=2 sum in slow plasticity from the global spectral quantity used to set the fast tolerance. The critical-damping bound tightens as gain grows; larger simulation cost is conditional on this instantiation. Restrict early criterion satisfaction to the configuration actually checked in §4.1.6.
- **MC94 / F6 — Cost inference.** A22's later user-confirmed ruling explicitly rejects the claim that no state before halting fixes deterministic trajectory cost. Render the architectural limitation: this network has no operation computing or anticipating its own trajectory cost. Wolpert's self-inference restriction does not rule out every internal cost estimate; Turing's general undecidability does not establish a failure to halt in this specific system. Correct the selfref footnote to the settled ruling and retain the outline unchanged.


**Resumption/publication instruction:** “The previous turn was cut short. Resume your work. After you are done with this round, commit and push to repo.” The interrupted turn had prepared the prose in a scratch file but had not appended it. Rechecked the starting draft hash, completed the source/style inspection, and appended only after confirming the unchanged baseline.

#### Additional alignment corrections

- **MC95 — Empirical comparator.** The source calls the +0.30/+0.78 departures departures from truth judgements. The reported quantity is the data's departure from the *empirical literal listener*. Use the latter name, as in §4.2.6 and the stored Appendix F output. Retain the uniform-prior comparison at the same fitted lexical parameters rather than implying a new fit.
- **MC96 — Literature and cost criteria.** Russell and Subramanian's bounded-optimality criterion assesses programs relative to resources and environments; that criterion does not entail that every agent lacks internal cost representation. Likewise, resource-rational analysis does not itself furnish an internal estimator. Render the methodological distinction without the outline's universal prohibition. Describe Rosen's model as generally imperfect, not as subject to a theorem that every anticipation is inexact. Retain Kauffman's fixed-point and possible-oscillation distinction, with the relevant page range extended to pp. 133–135; retain Hofstadter's loop across levels without treating incompleteness as a cost-estimation theorem.
- **MC97 — Conditional feedback proposal.** Define the candidate cost C before Eq. (6.1). State the unit-variance and orthonormal-basis assumptions of the condition number in Eq. (6.2). A generic slow update map need not have a fixed point satisfying the cost self-consistency equation: the contraction statement is conditional on iterating the map from a proposed cost to the cost of the resulting dynamics. Contraction is sufficient, not necessary. Neither proposed proxy is added to the model.
- **MC98 — Scope and continuity.** The §6 opening distinguishes empirical interpretation from process realizability. The literature discussion leads from existing stopping rules to the missing cost mechanism, then to possible feedback specifications; it does not use general impossibility results as a defence of the architecture. The closing §6.4 connects representation, trajectory, stopping and cost to the distinction between a goal and its algorithm. Replaced a comparative claim that the minimum class was “more informative” with a direct statement of the class-specific discrepancy. No new neural implementation claim, empirical result or explanatory mechanism is introduced.

#### Source inspection

Checked the numerical discussion against §§4.2.2–4.2.6 and the stored Code Cell F output, including the uniform-prior control. Checked halting against nbtc 3 §8.5, nbtc 4's integration-cost discussion, Appendix G, A19 and I14. Checked the cost argument against A22 including its later RVQ1/RVF1 ruling, rather than treating the entry's superseded first formulation as current. No notebook was executed or modified.

Consulted the local primary texts: Bogacz (2017, §2.4); Turing (1936, p. 248); Wolpert (2008, §3.3); Russell and Subramanian (1995, pp. 575–576, 578–579, 583); Griffiths et al. (2015, pp. 223–225); Rosen (1985, pp. 8–10, 13); Kauffman (2005, pp. 133–135); and Hofstadter (1979, Introduction, in the locally held edition). The Relevance Theory attribution remains a secondary citation through Bott and Noveck (2004, p. 439), which was checked directly. Lieder and Griffiths (2020) remains the outline's supplementary pointer, not a newly detailed source claim. Abramsky et al.'s temporal discussion was checked in [the primary text, §4.2](https://arxiv.org/html/2508.11423v2#S4.SS2); the 2026 journal record is available on [the author's publication page](https://www-users.york.ac.uk/~ss44/bib/ss/nonstd/roysoc26.htm). No new literature source was added beyond those already present in the outline.

#### Source-to-prose alignment

| Outline group | Rendered location and inspection |
|---|---|
| §6.1 maximum and minimum classes | First three paragraphs: searched plateau and stipulated endpoint; separate means and full-profile fits; prior hypothesis followed by the contrary uniform-prior result. |
| §6.1 semantic convention and inference limits | Fourth and fifth paragraphs: supplied class map, n-dependent boundary, non-comparable threshold specifications, fitted quantities, score band, search edges and Z sensitivity. |
| §6.1 antonym asymmetry | Final paragraph: common-threshold lexical relation, aggregate/individual evidence under linking assumptions, the 23-participant issue, and the proposed alternatives level. No full-dynamics symmetry claim. |
| §6.2 halting and plausibility | Four paragraphs: slow asymptote; separate slow and fast tolerance/locality questions; Bogacz exposure comparison; observed early criterion satisfaction and increasing cost. |
| §6.3 stopping, self-inference and bounded rationality | First four paragraphs: numerical stopping, pragmatic effort, scoped Turing/Wolpert results, architectural absence of cost access, and external assessment of programs/computations. |
| §6.3 self-reference and candidate proxies | Remaining paragraphs and Eqs. (6.1)–(6.2): self-consistency, the three literature accounts, configuration and cross-trial proxies with their required specifications. |
| §6.4 algorithmic specification | Two paragraphs: represented variables/read-outs, then trajectory, stopping and the computation whose cost is assessed. |
| selfref footnote | Included now beside its first reference, corrected to A22. No duplicate remains for R15 to add. |

#### Flow and connector inspection

Read the new section continuously, including the end of §5.4. Within §6.1, “therefore” relates the stipulated endpoint assignment to what the fit evaluates; “whereas” compares displacements measured from the same tempered control; “however” introduces the failed uniform-prior repair. None attributes the mismatch to elicitation alone. In §6.2, the timescale distinction organizes the paragraph sequence, “however” marks the m=2 information-access problem relative to m=1, and “meanwhile” makes the simultaneous growth of cost clear without inferring causation from early criterion satisfaction. In §6.3, “once” makes explicit that an added cost term changes the process whose cost is assessed, and the final “if … then …” carries both the specified feedback map and contraction assumptions. The §6.4 close draws the limited consequence that costing a computation requires identifying it. Other transitions carry a repeated subject or question rather than an added generic connector. Ambiguous reference words and unnecessary defensive contrasts were checked in the final prose.

#### Verification and handover

- [x] R14 rendering and alignment inspection completed. The addition contains **2,404 words**; the complete draft contains **40,673 words**. Earlier text is an exact byte prefix of the new draft.
- [x] The draft has **87 headings**, **44 uniquely labelled displays**, and **23 footnote definitions**. The two new labels are (6.1) and (6.2); mathematical delimiters are paired and footnote references and definitions match.
- [x] New paper-section pointers were checked against existing headings; citations to source sections and notebook sections retain their own scope. The section-symbol convention is retained. No sentence em dash or obsolete §1.7.4 pointer was introduced.
- [x] The outline, composition guide and Bogacz reference remain unchanged. All equations and footnotes in the completed prefix are unchanged. No notebook, data file or model parameter was changed, and no new result was computed.
- [x] F6 is resolved for rendering by the existing user-approved ruling. The other carried flags and provisional dispositions remain as recorded above. R15 has not started.
- [ ] Publish the verified R14 draft and this log, recording the commit below; exclude the three unrelated untracked files.

```text
8ff299c81922733bf32c6c582feba4ec8154885c8747916adf256b344b2fb860  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
9a3991dc9afc4dc1fd68bb5a983a957bff91859a13d5774ddef23a47f293f01c  agent/composition guide.md
06b5c7bfb8d94fa631daa63cf48c84db1ebddc1940c3715be5d40302be63019a  agent/Bogacz_2017_Free_Energy_Tutorial.md
```


### 2026-11-01 — R14a: six user rulings on §5

**User instruction:** “Accept all six”, accepting the recommended options to six questions put in conversation after the user asked for rulings before further rendering. The outline is unchanged, so the draft now departs from it at the sites below.

**Recovery checkpoint:** `/private/tmp/claude-501/-Users-flog-Desktop-predictive-coding/ed3d0344-dd4a-46be-871e-70c46d035575/scratchpad/r16-recovery/` contains byte-identical pre-R14a copies. Starting draft SHA-256: `8ff299c81922733bf32c6c582feba4ec8154885c8747916adf256b344b2fb860`, the R14 checkpoint.

| Ruling | Question | Decision | Sites changed |
|---|---|---|---|
| 1a | Can the cut rest at \(-\theta_L\)? | No. Only \(+\theta_L\) is a resting point; the empty region is a limit, not a settled reading; whether utility resistance and the inability to rest are one mechanism or two is open. | §§5.2.3, 5.2.6, 5.3.2, 5.4 item 7 |
| 2a | Does a minimum adjective's lexical entry exclude its zero? | No. The alternative cut excludes the zero cell, and the map of §4.2 is a fixed-entry approximation. Restates R2-121, keeps R2-123. | §§5.2.5, 5.3.2 |
| 3a | What grounds the asymmetry between zero and one? | An added premise in this paper's use of affirmability; Vickers's topology treats exact zero and exact one alike. | §§5.1.5, 5.2.5, 5.3.2 |
| 4a | Is the adjective's lower cut inclusive or open? | Open: \((\theta_A,\theta_L]\). R2-117 stays for the upper cut of *some*. | §§5.1.5, 5.2.5, 5.3.2, 5.3.4 |
| 5a | The finite-resolution gap (F12) | Positive width withdrawn from the first candidate; only separately placed cuts supply it. Both F12 markers removed. | §§5.1.4, 5.1.5, 5.3.3, 5.4 item 7, 6.1 |
| 6a | The lawyers example (F15) | The larger cardinality bounds the scale without a commitment that John has four lawyers; the proper part is relative to the scale, adapting Barker (1998). F15 marker removed. Departs from the wording of R2-257. | §5.2.3 |
| 6a | *All* at an interior cut (F20) | The alternative is the region above the cut, named *all* when the cut lies immediately below the cell of *all*. | §§5.2.3, 5.2.6 |

**Consequences of the rulings, recorded because they were not spelled out when the rulings were accepted.**

- **MC99 — The open cut at one.** Applied literally, an open cut at \(\theta_A=\theta_L\) would give an empty region for a maximum adjective. The endpoint-cell convention of §5.2.3 therefore applies there and retains \([\theta_L,Z]\), so the maximum adjective's region contains its boundary, as the closed region of §5.1.4 does. The minimum and relative forms are open at the cut.
- **MC100 — The adjective and the O corner differ at both ends.** The adjective region is \((\theta_A,\theta_L]\) and the O-corner region \([\theta_A,\theta_L)\). Conjecture IV's comparison concerns only the behaviour of the movable lower cut. An adjective region at \(-\theta_L\) would exclude the zero cell, whereas the O-corner region there retains the cell of *none*. This is a difference between the regions that R2-123 did not rest the lexicalization difference on; §5.3.4 keeps the quantifier/adjective type as the stated ground, and the type difference remains underived.
- **MC101 — Why the map is an approximation.** As \(\theta_A\) approaches \(-\theta_L\), \((\theta_A,\theta_L]\) approaches the region of \(\chi_{\textit{some}}\). The regions agree in the limit, whereas the exclusion is lexical in the map and belongs to the cut in the conjecture. §5.2.5 therefore says that the positions of the lexical cuts remain reflections, without claiming the flip relation between the entries.

**Connecting claims added.**

- **J — §5.1.4, finite resolution.** Formalization: affirmed at resolution means that a whole neighbourhood lies in the region; refutative reading is its dual. The maximum adjective's region then has no affirmable degree, and the dual pair partitions the scale exactly. Set-level results, checked in conversation. The value 1.00 is stored in block F.12(c) at the shared endpoint for shapes and artefacts. The formalization is this round's, not Vickers's.
- **J — §5.3.3, the ordering.** If the maximum antonym retains the cell of the minimum adjective's zero and the minimum cut lies above \(-\theta_L\), the interval between them falls under neither adjective. This follows by inspection from rulings 1a, 2a and 4a. It is a prediction about region form only: no width is predicted and no dynamics are claimed. The user has not seen this sentence separately from the rulings.

**Not addressed by these rulings.** F14 remains provisional. F16 and F17 keep their dispositions, with ruling 1a answering the settled-reading part of F17. Still unaddressed: §5.4 does not relate \(\varphi_a\) to \(\theta_A\), does not specify a soft form of the cut for ascent, and does not ask whether the update of \(\theta_A\) is local. §5.3.1 keeps the pointer to §5.1.5 for the decline in judged truth (the observation is in §4.2.6), and §4.2.1's statement that gradable predicates have unstable atoms sits uneasily with the unbounded maximum-class \(\Lambda\) under Conjecture I. Revision 2 and the outline carry the earlier wordings.

**Verification.** §§0–4 are byte-identical to the checkpoint. The changed lines are [1042, 1050, 1052, 1111, 1113, 1119, 1125, 1143, 1145, 1155, 1157, 1189, 1191, 1193, 1201, 1207, 1213, 1215, 1237, 1239, 1267]. All 87 headings, 44 displayed equations and 23 footnote definitions are unchanged in number, and mathematical delimiters remain paired. The only remaining provisional marker in the draft is F14's. The changed passages were read back. The draft contains **41,137 words**. The outline retains its hash. No notebook was edited or executed. No commit was made; R14 is also still uncommitted.

```text
3cfa635f283d74854e3ec047a4cb1458afdbf08e9ec118e9dfd593df21b2c5bb  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

**Next: R15, §§6.5–6.7, the remaining footnote and the reference list.** Preserve the R14a draft as the prefix. §6.6's partitive material must be read against ruling 6a, and the conclusion against rulings 1a, 3a and 5a.


### 2026-11-01 — R14b: user rulings on F14, F16 and F17

**User instruction:** “Accept all three”, accepting the resolutions put in conversation. The outline is unchanged, so the draft departs from it at these sites as well.

**Recovery checkpoint:** `/private/tmp/claude-501/-Users-flog-Desktop-predictive-coding/ed3d0344-dd4a-46be-871e-70c46d035575/scratchpad/r14b-recovery/`. Starting draft SHA-256: `3cfa635f283d74854e3ec047a4cb1458afdbf08e9ec118e9dfd593df21b2c5bb`, the R14a checkpoint.

| Finding | Decision | Sites |
|---|---|---|
| F14 | Each illustration is a complement in a stated domain, and \(u'\) changes between cases. Marker removed. The domains are the reviewing agent's, approved by the user. *Someone else did not come* is now the complement of *everyone else came*, so “negation on both” describes how the sentence is formed. | §5.2.3 |
| F16 | The claim is limited to the mass-shift floor under the exhaustive reading. The extension does not supply mode shift. The mass benefit is stated to follow nearly by construction, and the requirement moves to where the dynamics settle the cut. | §5.2.5; §5.4, item 7 |
| F17 | Cardinality and the kernel relation answer the symmetry problem. Domain containment does not. The empty region is not a reading, which replaces R2-114's “not a contradiction”. The orientation of Eq. (5.5) is stated as stipulated and added to the derivation. Katzir's unopinionated outcome corresponds to the second reading. | §5.2.6; §5.4, item 7 |

**Support for added claims.**

- **Mode.** Literal modes in §4.1.4 are 0.5000, 0.5000, 0.2535, 0.7465 and 0.9852 in \(s\). At \(n=10\) the cell of *all* begins at \(s=0.95\), so only Beta(64,1) has its literal mode inside the cell.
- **Mass.** Under a penalty \(L\) on one cell with the field otherwise unchanged, mass \(m\) becomes \(me^{-L}/(me^{-L}+1-m)<m\) for \(m>0\). Computed in conversation from the rounded table values: a penalty on the settled field reaches the literal baseline at about 1.7 nats for \(\mathcal N(0,1)\) and about 4.5 nats for Beta(1,3). Those values are not printed by the notebook and are not in the paper. They ignore re-settling.
- **Katzir.** The unopinionated conclusion was read at p. 673 of the held copy.

**Verification.** §§0–4 are byte-identical to the checkpoint. The changes are at lines 1097, 1149, 1155, 1157–1159 (one paragraph divided into a new paragraph and the revised empty-region paragraph) and 1241. All 87 headings, 44 displayed equations and 23 footnote definitions are unchanged in number, and mathematical delimiters remain paired. No provisional marker remains in the draft. The changed passages were read back. The draft contains **41,413 words**. The outline retains its hash. No notebook was edited or executed. No commit was made; R14, R14a and R14b are uncommitted.

```text
21b1a63447746eef7a55c20dc3ef02b4d19bc25014d33d1f9db0b47f010004b1  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

**Next: R15, §§6.5–6.7, the remaining footnote and the reference list.** Preserve the R14b draft as the prefix, and read §6's discussion of strengthening and the conclusion against these rulings.


### 2026-11-01 — R14c: §5.4 requirements and the comparison class of Conjecture I

**User instruction:** “Apply both”, for text proposed in conversation. The outline is unchanged.

**Recovery checkpoint:** `/private/tmp/claude-501/-Users-flog-Desktop-predictive-coding/ed3d0344-dd4a-46be-871e-70c46d035575/scratchpad/r14c-recovery/`. Starting draft SHA-256: `21b1a63447746eef7a55c20dc3ef02b4d19bc25014d33d1f9db0b47f010004b1`, the R14b checkpoint.

| Site | Change |
|---|---|
| §5.4, item 7 | New paragraph: relates \(\varphi_a\) and \(\theta_A\) as a requirement, states that ascent needs a soft form of the cut with a further width, notes that a soft step at \(+\theta_L\) excludes the cell of *all*, and asks whether the update of \(\theta_A\) is local, naming the quantities used. |
| §5.3.1, first paragraph | Names the comparison class: gradable adjectives have unstable atoms on the position of §4.2.1, so the comparison is with predicates whose atoms are stable, such as count nouns. |
| §5.3.1, third paragraph | The absence of an upper bound does not show stronger maximum-class lexical strength, because the score is flat from \(\Lambda=16\) upwards. |
| §5.3.1, third paragraph | Pointer for the decline in judged truth changed from §5.1.5 to §4.2.6, with the qualification about the 23 participants under shapes. |

§4.2.1 is unchanged: “unstable for gradable predicates” is the user's position (revision 2, line 4187).

**Correction recorded.** The review's earlier statement that the unbounded maximum-class \(\Lambda\) conflicts with Conjecture I was too strong; the fit sets a lower bound only, and the minimum class's 23.11 lies above that bound.

**Open, by decision.** The paper states the requirement and adopts no design for retaining the cell of *all*. Three routes were put to the user, each with a cost: keep the jump at \(+\theta_L\) (no defined gradient at the proposed resting point); let the cut travel to the top of the scale (reverses R2-117's placement); or let \(\varphi_a\) weight the exclusion, \(\Lambda_a[pS_k+(1-p)(1-S_k)]\) with \(p\) logistic in \(\varphi_a\) and \(S_k\) a soft step at \(\theta_A\). The third makes the penalty uniform at equal belief, so that the penalty cancels in the read-out, and lets the sign of \(\varphi_a\) carry the orientation, but *not all* could then reach its literal reading at any cut, which removes the premise of Conjecture IV. These are the reviewing agent's reasoning, not derived and not run.

**For R15.** The outline's §6.6 prediction, that stable atomicity places no upper bound on \(\Lambda\), now applies to count nouns rather than to any adjective class.

**Verification.** §§0–4 are byte-identical to the checkpoint. The changes are [(1183, 1183, 1183, 1183), (1187, 1187, 1187, 1187), (1242, 1241, 1242, 1243)] (old start, old end, new start, new end). Headings, 44 displayed equations and 23 footnote definitions are unchanged in number, and mathematical delimiters remain paired. Bogacz's Eq. 12 was read in the held copy. The draft contains **41,677 words**. The outline retains its hash. No notebook was edited or executed. No commit was made; R14, R14a, R14b and R14c are uncommitted.

```text
663efd1dbf28b2e6c0e75f3e044496cc78aae963d8368183f24b449b1eb457ad  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

**Next: R15, §§6.5–6.7, the remaining footnote and the reference list.** Preserve the R14c draft as the prefix.


### 2026-11-01 — R15: §§6.5–6.7, the multidim footnote and the reference list

**User instruction:** “now render §§6.5–6.7 and the reference list”.

**Recovery checkpoint:** `/private/tmp/claude-501/-Users-flog-Desktop-predictive-coding/ed3d0344-dd4a-46be-871e-70c46d035575/scratchpad/r15-recovery/`. Starting draft SHA-256: `663efd1dbf28b2e6c0e75f3e044496cc78aae963d8368183f24b449b1eb457ad`, the R14c checkpoint. The new text is appended; the prefix is byte-identical. The outline is unchanged.

#### Corrections made against the source

- **MC102 — H1 scope.** The source's “H1 holds over the whole domain” at \(Z=6\) is rendered as support over the tested configurations (§4.1.7).
- **MC103 — Bounded scale (F4).** §6.5 states that the logit coordinate is unbounded and the half-width a further stipulation, so the closed scale does not settle the dependence on \(Z\). F4 is closed for rendering.
- **MC104 — Read-out.** “Reproduces the reported results” now carries its ground: every audited configuration under *some* has a single local maximum (§3.6).
- **MC105 — Partitive (F5).** The step from the partitive to an entailed exhaustive reading is stated as conditional on §5.2.3, with the dispute over the source of proper partitivity retained (§1.1). This preserves the user's position (revision 2 §22.41) while marking the condition. F5 is closed for rendering.
- **MC106 — Rounding.** “Places the settled belief wholly on the cell of *all*” is rendered as the all-region mass rounding to 1.00 under the default prior, as §4.1.7 reports.
- **MC107 — Conjecture I (R14c).** The prediction names count nouns as the stable side and gives the reason that §4.2 does not test the prediction.
- **MC108 — Conjecture III.** The source's “Conjectures II to IV concern an alternatives level” is narrowed, as in §5.0: Conjectures II and IV concern that level, and Conjecture III relaxes a stipulated relation.
- **MC109 — Conclusion, locality.** “Would remove the departure” now carries the condition of §5.2.4, that one column serve the pair as its cut moves.
- **MC110 — Conclusion, position and shift.** The source's “where the network changes the position outcome” does not hold of the reversals below the least \(n\), so the sentence concerns moves out of the cell of *all*. “The node just below the cell” is replaced by the location reported in §4.1.7, approximately \(s=0.9405\), at \(Z=6\).
- **MC111 — Conclusion, antonyms.** “Contradicted by Experiment 2” is rendered as a departure under the linking assumptions of §4.2.6.
- **MC112 — Conclusion, alternatives level (F16).** “Could supply consistent shift” is rendered as the mass-shift floor, without mode shift, following R14b. Locality is scoped to a fixed pair, and the check of Conjecture II is called limited.
- **J — Opening of §6.7.** The first two sentences relate the conclusions to the three questions of §0. The source does not state this link; the questions are restated from §0 and no new answer is added.

Equation (6.3) defines \(a\) and \(\mathrm{tol}\) from nb appdx. G §3.

#### Reference list

The list has **145 entries**: the outline's 144 and NASA (n.d.), added for the attractor footnote (MC84). Drafting notes in brackets, the scope paragraph and the “Dropped” note are excluded. Page ranges use en dashes. *Friston, K.* and *Friston, K. J.* stay as published. Chierchia (2004) and Danskin (1967) are retained although only the notebook cites them, under the outline's statement that the list also covers the appendices.

Sauerland (2008): the outline's bracketed query is answered. The volume is *The discourse potential of underspecified structures* (Steube, Ed., de Gruyter, 2008), per library catalogue records; “Sentence and context” in Marty (2019) and in the Frankfurt repository record appears to be an error. The page range 581–600 is kept from the outline and was not confirmed by the catalogues.

#### For R16

1. Closed by R15a: Dalrymple et al. (1998), Fox and Hackl (2006) and Magri (2009) are now secondary citations, like the other works without entries (Berwick & Weinberg, 1984; Duhem, 1954; Fox, 2014; Horn, 1989; Matsumoto, 1995).
2. Gutzmann is cited as 2021, whereas Crossref records 2020 online. Qing and Franke (2014) agrees with the entry in Xiang et al. (2022); the original was not read.
3. F8: left as it stands by the user's decision (R15a); §0 says that the conjectures are not yet “checked quantitatively”, whereas §§5.0 and 6.7 report one limited check.
4. Compare §0's thesis and limitations with §6.7.

#### Verification

- The R14c draft is an exact prefix. The addition contains **5,582 words**, including the reference list. The draft contains **47,259 words**.
- **94 headings**, **45 displayed equations** with unique labels (new: (6.3)), **24 footnote definitions**. Footnote references and definitions match, and mathematical delimiters are paired. No sentence em dash in the addition.
- Numbers were checked against the §4 text: the table of least atoms, the masses at \(n\le4\), the \(Z\) scores, and the disagreement of the read-outs under Beta(1,1) and Beta(3,1). No notebook was edited or executed.
- The citation audit covered author–year citations across the draft by pattern matching. The outline, guide and Bogacz reference retain their hashes. No commit was made; R14 through R15 are uncommitted.

```text
722e5b555ec9b21964ada569fef062ead2a40b7dc3884a35749478b50a050ff9  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

**Next: R16, whole-draft alignment inspection.**


### 2026-11-01 — R15a: secondary citations

**User instruction:** “Leave outline and revision 2. FIx the missing citations. F8 is minor so leave it.”

The outline and revision 2 keep their older wordings by the user's decision, so they are no longer an R16 comparison item. F8 is left as it stands.

None of the three works is held in `agent/literature/`, and none has been read, so they are cited through the source that reports them, following the paper's existing convention, without new reference entries.

| Site | Was | Now |
|---|---|---|
| §1.4.2, Strongest Meaning Hypothesis | (Chierchia et al., 2012, p. 2327, after Dalrymple et al., 1998) | (Chierchia et al., 2012, p. 2327; Dalrymple et al., 1998, as cited in Chierchia et al., 2012, p. 2326) |
| §1.4.1, encapsulation | (Chierchia et al., 2012, pp. 2319–2321, drawing on Fox & Hackl, 2006, and Magri, 2009) | (Chierchia et al., 2012, pp. 2319–2321; Fox & Hackl, 2006, and Magri, 2009, as cited in Chierchia et al., 2012, p. 2321) |

Pages were read in the held copy of Chierchia et al. (2012): the attribution to Dalrymple et al. is on p. 2326 and the formulation (85) on p. 2327; the pointer to Fox and Hackl and to Magri is on p. 2321.

**Verification.** Only lines [103, 109] changed. The reference list is unchanged. The draft contains **47,274 words**. No commit was made.

```text
8eddbd1b712af741b6f14d1842ffe0a767b8bee46e81038d133686a01040255f  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```


### 2026-11-01 — R15b: §0 against §6.7, and secondary citations

**User instruction:** “Apply all”, for the fixes proposed in conversation. The outline is unchanged.

**Recovery checkpoint:** `/private/tmp/claude-501/-Users-flog-Desktop-predictive-coding/ed3d0344-dd4a-46be-871e-70c46d035575/scratchpad/r15b-recovery/`. Starting draft SHA-256: `8eddbd1b712af741b6f14d1842ffe0a767b8bee46e81038d133686a01040255f`, the R15a checkpoint.

| Site | Change |
|---|---|
| §6.7, orientation paragraph | Now opens with the second half of the thesis: the extreme-favouring posterior is predicted from scale structure, and the direction of the literal listener's movement does not depend on settlement. The link to the utility basis follows. |
| §6.7, new paragraph | Answers the third question in a limited sense and restates the many-to-one qualification of §0 (§2.5). |
| §6.7, opening | The second question restated as in §0. |
| §6.7, locality paragraph | Local computation and the free-energy objective together, as in the thesis. |
| §0, limitations paragraph | Strengthening is related to resource constraints through an explicit alternative whose effect on mass shift remains to be derived. Softens round MR's wording, following R14b. |
| §§1.6 and 1.7.1 | Horn (1972) and Gazdar (1979) cited as in Katzir (2007, pp. 674–675), at three sentences. |
| Reference list | Gazdar (1979) and Horn (1972) removed, leaving 143 entries. |

**Limits.** Katzir (2007, pp. 674–675) supports the description of scales in general. “The minimal configuration” in §1.6 and “linearly ordered tuples” in §1.7.1 remain the draft's glosses. Gutzmann (2021) and Qing and Franke (2014) need no change: the author's publication list gives 2021, and Xiang et al.'s entry matches in authors, title, pages and DOI. The DOI of Gutzmann's chapter was not confirmed against the publisher.

**Verification.** The changes are [(15, 15, 15, 15), (187, 187, 187, 187), (191, 191, 191, 191), (201, 201, 201, 201), (1369, 1369, 1369, 1369), (1371, 1371, 1371, 1371), (1379, 1379, 1379, 1381), (1485, 1486, 1487, 1486), (1512, 1513, 1512, 1511)] (old start, old end, new start, new end). Headings, 45 displayed equations and 24 footnote definitions are unchanged in number, and mathematical delimiters remain paired. The draft contains **47,379 words**. No notebook was edited or executed. No commit was made; R14 through R15b are uncommitted.

**Notebook.** `main.ipynb` also cites Horn (1972) and Gazdar (1979) directly, and its own References cell lists both, so no citation in the notebook is left without an entry. This was found after the proposal was accepted. Chierchia (2004) and Danskin (1967) stay in the paper's list because R15 kept notebook-only works there; the removal of these two entries is therefore an exception to that rule, made because the works are unread. The notebook was not edited.

**R16 status.** The items listed in the R15 entry are closed or left by the user's decision (F8; the outline and revision 2). A sentence-by-sentence alignment of the whole draft was not repeated.

```text
abb91bfddaf8957766d85e9e72330d803b5a9321c4c7aeaa7916b3edc93e11ec  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

**Next: R17, final composition and mechanical inspection, if the user requests it.**


### 2026-11-01 — R16: full-draft alignment check against the outline

**User instruction:** “conduct a full-draft alignment check againt the outline and make sure there is no unintended shift of content.”

**Method.** The outline and draft were split by section. Numbers were diffed per section by script, in both directions. Every section was then read side by side, §§0–6.4 in this check and §§5.3–5.4 and 6.5–6.7 against the outline text read for R14a and R15. Each departure was compared with the log (D-decisions, MC-corrections) and with the user's rulings. Recovery checkpoint: `/private/tmp/claude-501/-Users-flog-Desktop-predictive-coding/ed3d0344-dd4a-46be-871e-70c46d035575/scratchpad/r16-recovery2/`. Starting draft SHA-256: `abb91bfddaf8957766d85e9e72330d803b5a9321c4c7aeaa7916b3edc93e11ec`.

**Result.** All outline numbers occur in the corresponding draft sections; the differences are typographic (minus signs), equation labels, or source example numbers. All 24 outline footnotes are present. Almost every departure traces to a user decision (D7–D17, F11–F20, R14a–R15b) or a logged correction (MC1–MC112).

**Undone by the user (R16a, below): the 11 restorations listed here were reverted as intended omissions.** The table records what was checked.

**Restored, then reverted: content the check found absent (11 sites).**

| Site | Outline content restored | How it was lost |
|---|---|---|
| §2.4 | The cited connectomes supply no language circuit implementing scalar resolution | MC28 intended the bounded form; later review dropped it |
| §3.3 | The clamp is a stipulation motivated by the paper's scope | Status word lost (guide Entry 2c) |
| §3.3 | The coupling restriction is stipulated | Status word lost |
| §3.7 | The architecture does not implement RSA's goal, and its results alone do not refute RSA | R1b moved the point from §0 to §3.7; R7 did not render it, because the outline's §3.7 lacks it |
| §5.1.4 | Affirmability can be mapped to Boolean logic and is not reduced to it (R2-110) | Not rendered |
| §5.1.5 | No position is taken between the candidates | Removed in R13a's transition |
| §5.2.3 | No contradiction arises under the stipulated reading | Not rendered |
| §5.2.3 | A presupposition denial is felicitous only with *because*; withdrawal requires a marker of revision | F15 softened the user's ruling (revision 2 §§22.36–22.41). The passage is marked as the author's judgement, so the stronger wording claims no sourced universal |
| §5.2.4 | The logarithmic estimate is neither a derived bound nor an empirical result | Removed in R13a |
| §5.4 | The level is a specification, not an implemented result; no evaluation result depends on it | Replaced in R13a |
| §6.7 | “Arguably” for algorithmic-level peculiarities | This agent's omission in R15b |

**Left as they are, for the record.**

- User-directed: §0's removal of “the term does not assert that the constraints cause the pattern” and of “the results do not show that implicature is a consequence of the constraint” (R1b, D11). The draft says “the account attributes … under the constraint”, which is the user's formulation.
- Logged corrections: §2.3.3's “has not been observed” (MC27); §4.1.1's Gaussian and skewed priors at \(\Lambda=8\) (MC47); §4.1.7's correction at \(s=0.9405\); §4.2.5's dependence on \(n\) (MC62); §5.2.7's *not most* (MC77); §6.2's two timescales (MC93).
- Not restored, minor: §3.4's reference to the second ground of §2.3.3; §4.1.5's “is and only is legitimate”, rendered as “follows from”; §4.2.6's “only the minimum class involves the flip”, whose content is carried by §§5.1.1 and 5.3.2; §5.2.1's “not in human processing”, covered by §0's many-to-one paragraph.
- Consequences of later rulings that make the outline's wording inapplicable: §5.2.7's “two interpretations answer to Katzir's two symmetric alternatives” (F18).

**Limit.** Agreement was checked against the outline and the log, not re-derived from the notebook. No notebook was edited or executed.

**Verification.** The changes are at lines [373, 474, 520, 615, 1026, 1054, 1121, 1123, 1137, 1247, 1381]. Line count, headings, 45 displayed equations and 24 footnote definitions are unchanged, and mathematical delimiters remain paired. The draft contains **47,496 words**. The outline retains its hash. No commit was made; R14 through R16 are uncommitted.

```text
3692c1a8091f365f9b48a1d57f81b872b268270326f3c4cd393be506e60caef6  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```


### 2026-11-01 — R16a: restorations undone

**User instruction:** “undo all restorations, they are intended omits.”

`thesis_outline/draft1.md` is byte-identical to the R15b checkpoint, restored from the copy taken before R16. The omissions listed in R16's table are intended: later work must not restore them from the outline. The outline is unchanged.

```text
abb91bfddaf8957766d85e9e72330d803b5a9321c4c7aeaa7916b3edc93e11ec  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```


### 2026-11-01 — R17: editing pass of the full draft

**User instruction:** “do an editing pass over the full draft for academic language, flow, and unecessary defensive writing”, consulting the composition guide. Starting checkpoint: commit `e6951cf`.

**Method.** Applied the guide's order: significance and necessity first (Entries 2 and 3), then language (Entries 4 and 6). The pass made 49 targeted edits and a normalization of apostrophes, in 50 paragraphs. Paragraphs not listed were read and left as they were.

- **Defensive or recap sentences cut.** Paragraph-final summaries that added no claim (§§1.1, 1.5.1, 1.7.1, 1.7.2, 2.4, 3.5, 4.1.2, 4.2.1, 4.2.4, 5.2.5, 5.3.3, 5.3.4, 6.3); disclaimers repeated from elsewhere (§§3.4, 4.1.7, 5.2.3, 5.2.3 on Marty, 6.2, 6.6); and the closing clause on competing accounts (§2.5).
- **Negation frames (Entry 4b).** Recoverable “rather than” and “without presuming” clauses removed (§§1.3.2, 1.5.2, 1.6, 4.1.7).
- **Reference words (Entry 4a).** Bare “it”, “this” and “they” replaced by the referent (§§0, 1.1, 1.2, 1.3.3, 1.4.1, 3.2, 4.1.5, 4.2.1).
- **Register and form.** “Besides” replaced; “Section 5.1” set as §5.1; curly apostrophes normalized in four words.

**Retained deliberately.** Conditions that limit an identified inference (D11, D17); user-directed wording in §0, §3.3 and §4.1.3; every statement fixed by a ruling in §5; and “Empirically”, which the guide requires.

**Pointers removed with the cut sentences:** §1.1, §5.4 item 7, §6.6, §1.3.3, §4.2.6 and §3 in one instance each. Each target remains reachable through other pointers.

**Verification against `e6951cf`.** Headings, 45 displayed equations, 52 table rows, inline mathematics, numbers, author–year citations and the reference list are unchanged. Footnote references and definitions match. The draft went from 47,379 to **46,881 words**. No notebook was edited or executed. The outline is unchanged. No commit was made after the pass.

```text
b766d4e8df0aa1f7aef011bb69278d16d5780309abbf661de1a27fd19c85ed2c  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```

## R18: Flow and demonstratives (2026-11-01)

The user asked for a continuous reading of the whole draft, with paragraphs merged where a break was unnecessary, fewer short standalone paragraphs, and *this* and *these* as the default demonstratives, keeping *that* and *those* for a distant antecedent. The pass starts from `8bcb101`.

**Paragraphs.** 62 of the 65 applied merges stand, and three were undone because the merged paragraph exceeded 280 words (§5.2.3, the *my sister* objection and the third observation; §5.2.4, the extension of the locality result). The body went from 389 to 324 paragraphs, with a median of 121 words and a longest paragraph of 254 words. The 36 paragraphs under 60 words are almost all lead-ins to displays, continuations after displays, or the numbered items of §5.4; the §5.3 opener stays as a section lead.

**Moves.** Three sentences moved to the argument they serve: the remark on \(\alpha\) into the \(S_1\) paragraph of §1.2, shortened to one clause; the stress passage of §5.2.3 to directly after the stipulated reading of the *my sister* example; and the sentence on completing the derivations from the end of §5.4 to its opening paragraph.

**Demonstratives.** About 260 determiner uses changed to *this* or *these* where the antecedent is near. The determiner was replaced by *the* or *its* in eight places where a demonstrative read poorly, such as "requires refuting the assertion" and "at its level". *That* or *those* remains only in bound uses ("at that unit", "that synapse's own strength", "that node's"), in "in that study" (where *this* would read as the present paper), and as a pronoun with a post-modifier ("those belonging to", "those of"). Complementizers and relatives are unaffected.

**Verification against `8bcb101`.** Headings, 45 displayed equations, table rows, 576 section pointers, 295 parenthetical citations, 48 footnote marks, numbers and the reference list are unchanged. Inline mathematics is unchanged except for one mention of \(\alpha_{\mathrm{rsa}}\) in the shortened §1.2 remark, which the paragraph still defines. A word-level comparison, counting *that* as *this* and *those* as *these*, shows no other change. The draft is **46,872 words**. No notebook was edited or executed. The outline is unchanged. The user asked for the pass to be committed.

```text
b7b759fefe492450ed11413c25e8c8b86deb359869096c38b475fa01f5381eb8  thesis_outline/draft1.md
48c4da387b186d710f046cfe867def83c376230b50ba474b06410819bc57e8d9  thesis_outline/integrated_outline.md
```
