# Plan for the 6,000-word submission version

2026-12-02. The user: "prepare a 6000 words version for submission … For each section, specify what content you plan to leave out and what content you are keeping."

**Status: accepted 2026-12-02.** The user: "keep both evaluations and the conjectures. The captions, equations, and footnotes don't count towards the limit. Start a new md for this draft and call it \"short_version.md\"." So the file is `thesis_outline/short_version.md`, not `submission.md`; decisions 1–3 below are settled as stated (body prose only counts; both evaluations; conjectures at 400 words).

## Basis

- **Size of draft 2.** The body is about 35,600 words: prose only, with inline math counted as one word and displays and tables excluded. Footnotes add about 1,200 (22 notes), and the reference list adds 3,450. Draft 2 also has 66 displayed equations and 10 figures.
- **Form.** The submission is a new document, `thesis_outline/submission.md`, condensed from draft 2. It is not a selection of sections. Draft 2 stays the full source and is not edited for the submission.
- **Build.** The submission uses the existing pandoc/Tectonic pipeline, with `build_tex.py` generalised to take a source file.
- **Language.** The composition guide applies throughout. Every §-, Eq.- and Fig.-reference is renumbered to the new document. The notebook pointers (nbtc, nbax) are replaced by a single statement that every reported number is reproduced by `main.ipynb`.
- **Open on what counts.** The budget below counts body prose only, with inline math counted as one word. If footnotes, captions or equations count towards 6,000, the budget has to shrink. The rules need checking first.

## Budget

| | Submission section | Drawn from draft 2 | Words |
|---|---|---|---|
| 1 | Introduction and the problem | §0, §§1.1–1.3, §1.7.3 | 1,000 |
| 2 | Predictive coding and Bogacz's construction | §§2.2–2.3 | 500 |
| 3 | The architecture | §§3.0–3.7 | 1,600 |
| 4 | Scalar implicature | §4.1 | 1,000 |
| 5 | Absolute adjectives and Xiang et al. (2022) | §4.2 | 900 |
| 6 | An additional level: the conjectures | §5 | 400 |
| 7 | Discussion and conclusion | §6 | 600 |
| | **Total** | | **6,000** |

Draft 2's §§1–2 take about a quarter of its body, and the submission gives the same parts about a quarter (1,500 words). The cut falls hardest on §5 (about 10,000 words reduced to 400) and §6 (about 4,400 reduced to 600). Draft 2's own conclusion places the conjectures outside the thesis about the present architecture, so they become a short pointer to further work.

**Figures kept: four.**
- Fig. 1, the represented scale.
- Fig. 2, *some* under the five base world priors.
- Fig. 6, the least number of atoms.
- Fig. 9, degree profiles by class and image type.

**Figures dropped.**
- Fig. 3, the concentration–strength plane.
- Fig. 4, the plane at five half-widths.
- Fig. 5, where the criteria first hold, and integration cost.
- Fig. 7, direction of mode displacement.
- Fig. 8, the R² landscape.
- Fig. 10, the antonym relation in Experiment 2.

**Equations kept, about 15.** These are 1.1–1.3, 3.1, 3.3, 3.4, 3.6, 3.7, 3.10, 3.11, 3.12, 4.1–4.3 and 4.7. Eq. 4.6, $\Lambda_{\mathrm{crit}}\approx\alpha\log(2n)$, moves inline.

---

## 1. Introduction and the problem (1,000)

**Keeping**
- The opening puzzle: *some* is compatible with *all* but is understood as *some but not all*. This includes the working definitions of scalar resolution, scalar implicature and scalar strengthening (§0 ¶1).
- Gradable adjectives as the second phenomenon. Absolute adjectives are endpoint-oriented (Xiang et al., 2022), with maximum and minimum classes (§0 ¶1, §1.7.3 ¶1).
- Existing explanations in one paragraph: Gricean, grammatical exhaustification, and RSA. Assigning content to semantics or pragmatics does not fix the process (§0 ¶2).
- The three questions (§0 ¶3):
  - which computational constraint (locality) the process obeys;
  - whether it is a single feedforward pass or recurrent;
  - whether its patterns can arise as algorithmic-level peculiarities.
- Marr's computational and algorithmic levels, in two sentences (§0 ¶4, first two sentences).
- The thesis statement and its scope:
  - joint settlement of situation and utility as the unique maximizer of one objective;
  - no claim at the level of neural circuits (§0 ¶5).
- RSA in Eqs. 1.1–1.3, with the point that $S_1$ normalizes over alternatives (§1.2). The architecture section and the literal-listener baseline in §4 both need these equations.
- Prior-based strengthening as RSA's liability under concentrated priors, with wonky-world RSA in one sentence (§1.3 ¶¶1–2). This motivates the concentrated prior $\mathrm{Beta}(64,1)$ in §4.
- The two delimitations that the results depend on (§0 ¶7):
  - the result depends on the number of atoms and on boundary conditions;
  - the lexical entry is clamped, not inferred.

**Leaving out**
- The qualification of Marr's levels as conjectural (§0 ¶4, remainder). The distinctions between Bayesian inference and predictive coding, and between theory and circuit implementation, also go (§0 ¶4).
- The many-to-one paragraph (§0 ¶6). It moves to the discussion as one sentence.
- The terms footnote, which distinguishes the simulation, the architecture, the model, the network, the construction and the process. The submission uses "the architecture" throughout and "the simulation" only where the code is meant.
- The Lakatos framing of the conjectures (§0 ¶7, end), and the roadmap paragraph (§0 ¶8). The roadmap shrinks to one sentence.
- §1.1's Gricean derivation and the effects of form on the inference (¶¶2–3). They shrink to a clause.
- §1.3 ¶3, the direction in which interpretation changes a belief (the anti-exhaustive direction).
- §1.4, grammatical exhaustification and embedded readings. It is reduced to the one mention in the explanations paragraph.
- §1.5, the demarcation problem and world knowledge, including the F5 limit-condition sentence.
- §1.6, the source and bounds of alternatives. It belongs with the conjectures, which shrink to a pointer.
- §§1.7.1–1.7.2: what a scale is, and the square of opposition with its O corner.
- §1.7.3 ¶¶2–3: the detail of the RSA models Xiang et al. fit, and the open question about antonym regions. The antonym result in §5 states the question where it arises.
- §1.8, borderline cases, supervaluation, stable atoms and Vickers. This material serves only §5.1.4.

## 2. Predictive coding and Bogacz's construction (500)

**Keeping**
- Bogacz's two conditions, local computation and local plasticity, with the definitions of §2.3 ¶2 (§2.2 ¶1).
- The scalar example, inferring size from light intensity under Gaussian prior and likelihood, in one compact paragraph (§2.2 ¶2).
- The variational point: one objective, $F$ (negative free energy, maximized), serves both inference and learning (§2.2 ¶3).
- Rao and Ballard (1999) as the canonical hierarchical architecture, in one sentence (§2.3 ¶1).

**Leaving out**
- §2.1, the Bayesian brain hypothesis. It shrinks to a clause.
- §2.3 ¶3, other uses of locality (bounded computation).
- §2.4, the challenges to the framework (contested cortical status, precision weighting). One sentence in the discussion acknowledges them.
- §2.5, elicitation, falsifiability and stipulations:
  - the types of evidence (offline and online measures);
  - the three senses of "prior".
  - The point that a fit does not identify the architecture moves to the discussion.

## 3. The architecture (1,600)

**Keeping**
- **Design strategy.** The preference for determinacy, because a closed-form stationary point gives an independently specified target for the dynamics (§3.0 ¶¶1–2, compressed).
- **Hidden state.** The situation field $\varphi_S$ and utility coordinates $\varphi_u$ (§3.2 ¶1). Also kept:
  - the closed scale $[0,1]$ with *no* and *all* at the endpoints (§3.2 ¶2);
  - the logit coordinate, Eq. 3.1 (§3.2 ¶3);
  - the grid and weighted norm in one sentence, with Eq. 3.2 inline (§3.2 ¶4).
  - **Fig. 1.**
- **Lexical field and base world prior.** Eq. 3.3, the excluded region $\chi_y$, the lexical strength $\Lambda$ and $\ell_0=\log p_0$ (§3.2 ¶7).
- **Prediction chain.** Eq. 3.4, and the threshold set by the number of atoms, Eq. 3.5 inline (§3.3). Section 4's least-atom result needs $n$.
- **Utility.**
  - the map, Eq. 3.6;
  - the terminating prior $\mu_u=\mathbf 1$;
  - the objective, Eq. 3.7.
  - the tilt-and-width basis in one sentence (§3.5), since §5's sign result uses the width coordinate.
- **Settlement.** At a fixed gain, $F$ is strictly concave, so the situation and utility states settle jointly at a unique maximizer. Its closed form is Eq. 3.12 (§3.4 ¶3, §3.6).
- **Learning.**
  - the gain follows Eq. 3.10 from $\theta_u(0)=0$ over an exposure inventory (§3.4 ¶¶4–5);
  - the timescale separation in one sentence, without the bound of Eq. 3.9.
- **Locality.** Local computation is satisfied. Local plasticity holds at $m=1$ but fails at the implemented $m=2$, stated as a limit and not repaired (§3.4 ¶6).
- **Read-outs.** The mode, and the normalized read-out of Eq. 3.11; the two share their mode (§3.6 ¶¶1–3, 5).
- **Comparison with RSA, in one paragraph** (§3.7 ¶¶1, 3, 6–7):
  - the objective contains no unobserved utterance;
  - RSA's literal listener is recovered only in a limit;
  - $L_1$'s dependence on $L_0$ does not require successive stages here.

**Leaving out**
- §3.0 ¶3, the exact-Bayesian alternative.
- §3.1 as a separate section. Its commitments are folded into the paragraphs above, and the list of inherited and stipulated items goes.
- §3.2:
  - the rationale for discretization (¶5);
  - the three reasons for the field representation (¶6);
  - the node-wise logarithm note (¶8);
  - the base-prior and Gaussian-prior domains (¶9).
- §3.3:
  - the zero-utterance-error and threshold-gain gradient (¶3);
  - the uniqueness argument for the threshold formula (¶4);
  - the reciprocal mappings $B$ and $B^{\mathsf T}W$ (¶7);
  - the projection's invariance and the non-zero-coupling condition with its analysis (¶¶9–10, Eq. 3.8), kept only as a footnote-sized clause if the sign result needs it.
- §3.4:
  - the critical-damping bound, Eq. 3.9 (¶2);
  - the stipulations on the exposure inventory (¶5);
  - the weight-sharing objections (¶7);
  - the second motivation for one gain (¶8);
  - the descending relay (¶9).
- §3.6 ¶4, the distinction between a density value and a quadrature mass.
- §3.7:
  - the role of world knowledge (¶2);
  - the displacement in the span of $B$ (¶4);
  - disconnecting utility (¶5);
  - the detail of the combined limit with $\sigma_S\to\infty$ (¶6), keeping only that the literal listener is recovered in it.

## 4. Scalar implicature (1,000)

**Keeping**
- **H1.** The settled mode under *some* lies outside the cell of *all* wherever the lexical entries hold (§4.1.0).
- **Baselines.**
  - the literal listener $q_{\mathrm{lit}}$, which agrees with RSA's $L_0$ in the hard-exclusion limit;
  - the tempered control, which separates tempering from the contribution of utility (§4.1.1 ¶¶1, 4).
- **The five priors at $\Lambda=512$**, with $\mathrm{Beta}(64,1)$ as the concentrated case (§4.1.1 ¶¶5–6). Elicited priors are not used here (§4.1.1 ¶7, one sentence).
- **Criteria.** Eqs. 4.1–4.3: mode position and mode shift; mass position; mass shift (§4.1.2 ¶¶1–5).
- **Results at $\Lambda=512$ (Fig. 2)** (§4.1.4 ¶¶1, 3–4):
  - mode position holds under all five priors;
  - under $\mathrm{Beta}(64,1)$ the literal mode lies inside *all*, settlement moves it out, and mass falls below one half;
  - the two read-outs disagree on shift under $\mathrm{Beta}(1,1)$ and $\mathrm{Beta}(3,1)$.
- **Lexical strength against concentration.** The strength needed rises linearly with concentration, $\Lambda_{\mathrm{crit}}\approx\alpha\log(2n)$, in one paragraph without Figs. 3–4 (§4.1.5 ¶¶4–5).
- **What the results support (§4.1.7)**:
  - H1 holds at $Z=6$ in all 50 domain cells on the finer grids;
  - it fails at $Z=7$, 8 and 10, which must be reported, since it qualifies H1;
  - the least number of atoms (**Fig. 6**): ten atoms at $\Lambda=512$;
  - strengthening is not consistent, being upward below $s\approx0.94$ and downward above, in one sentence.
- **The source of the effect.** Amplification of the observed entry's projection by a gain learned from exposure, with no competing utterance in the objective (§6.7 ¶2).

**Leaving out**
- §4.1.1 ¶¶2–3: the decomposition of the total change, and the choice of the prior or the literal listener as baseline. One sentence explains the baseline choice.
- §4.1.1 ¶8, the read-out bookkeeping.
- §4.1.2 ¶¶6–7: the mass conjunction and the cell boundaries.
- §4.1.3, the specification checks. They become one sentence: the implementation was checked against its closed forms and for grid convergence.
- §4.1.4 ¶2, ¶5 and ¶¶6–7: mode positions on the $\zeta$ coordinate, the anti-exhaustive comparison, and the large-gain limit (Eqs. 4.4–4.5).
- §4.1.5 ¶¶1–3: the plane in detail, floors, and **Figs. 3–4**.
- §4.1.6, integration cost, and **Fig. 5**.
- §4.1.7 ¶1 detail: the default-grid exception at $(256, 2048)$, and the 40/10 split of literal and moved modes.
- §4.1.7 ¶3 detail: the least-atom values at $Z=5$ and $Z=7$.
- §4.1.7 ¶4 detail: the sequence of all-region masses for $n=2$–10.
- §4.1.7 ¶5 detail: the first-order slope analysis, the 117 cells, and **Fig. 7**.

## 5. Absolute adjectives and Xiang et al. (2022) (900)

**Keeping**
- **H2.** Extreme-favouring behaviour, conditional on the class-to-entry map and the fitted lexical strength (§4.2.0).
- **Data**, in one paragraph: 96 items, two classes, Experiment 3's image choices, and Experiment 2's truth judgements (§4.2.1 ¶1).
- **The class-to-entry map, Eq. 4.7.** Maximum maps to *all*, minimum to *some* (§4.2.1 ¶2).
- **Fitted parameters.** $n$ as the predicate's atomicity and $\Lambda$ as lexical strength. The images are linked to the scale by a fixed partition, stated in one sentence (§4.2.1 ¶¶3, 5).
- **Fit.** $R^2$ over item-by-position rows, defined in words (§4.2.2 ¶1).
- **Headline results** (§4.2.2 ¶¶3–5):
  - the maximum class reaches $R^2=0.993$ under both read-outs, consistent with a hard entry;
  - the minimum class reaches 0.442 against the literal listener's 0.124;
  - tempering adds 0.143 and utility 0.187.
- **Matches (§4.2.3).** H2 holds in all four conditions at every $n$. The literal listener already moves upwards, so the direction does not depend on settlement. **Fig. 9.**
- **Mismatches (§4.2.4)**:
  - the minimum class's profile and magnitude;
  - the image-type difference, −0.18 predicted against −0.84 observed.
- **Reach of utility, in one sentence.** The maximum and minimum entries have identical tilt projections and opposite width projections (§4.2.5 ¶1).
- **Antonyms, in one paragraph.** Experiment 2 departs from the complementarity the map predicts, and this motivates §6 (§4.2.6 ¶¶1–2).

**Leaving out**
- §4.2.1 ¶¶4, 6–10:
  - the comparison with Xiang et al.'s parameterization and comparative-fit analysis;
  - the partition R1's mechanics and within-bin allocation;
  - what the elicited responses measure;
  - the linking stipulation for pooled choices;
  - the exposure ensemble.
- §4.2.2 ¶¶2, 3 detail: the bars and the plateau of the maximum class, and **Fig. 8**.
- §4.2.4 ¶3, the gaps between classes by image type.
- §4.2.5 ¶¶2–4:
  - the gain-sign condition;
  - the item-level gain signs (seven negative and nine positive);
  - movement from the tempered control.
- §4.2.6 ¶¶3–9:
  - the individual-response analysis;
  - the cut distributions;
  - the flip;
  - the empirical literal listener (Eq. 4.10) and its uniform-prior control;
  - **Fig. 10**.

## 6. An additional level: the conjectures (400)

**Keeping**
- **Motivation, in one paragraph.** Two open problems motivate the extension:
  - the asymmetry between the minimum and maximum classes, which the architecture does not predict;
  - the failure of local plasticity at $m=2$.
- **The proposal, in one paragraph.**
  - An alternatives level represents one opposition per level, with one utility dimension.
  - The alternative is a cut $\theta_A$ inferred within the trial (§§5.2.2–5.2.3, gist only).
- **The four conjectures, one sentence each (§5.3):**
  - I: weaker lexical strength for unstable atomicity;
  - II: the truth region runs from an alternative cut;
  - III: antonyms share a scale without partitioning it;
  - IV: the O corner.
- **Status, in one sentence.** None is implemented, and the algebra remains to be derived (§5.4, first sentence).

**Leaving out**
- §5.1, all of it: scale identity, the two reversals and the flip, the elimination argument, and the affirmability topology (Vickers, Eq. 5.2).
- §5.2:
  - the present gain (§5.2.1);
  - the involution (§5.2.2);
  - the readings of the cut, the partitive and affirmability (§5.2.3);
  - the locality and complexity motivations (§5.2.4);
  - the two placements of the cut (§5.2.5);
  - the four questions and the symmetry problem (§5.2.6);
  - the comparison with Katzir (§5.2.7).
- §5.3, all detail beyond the statements, such as the options for the dynamics under Conjecture II.
- §5.4's eight open items.

## 7. Discussion and conclusion (600)

**Keeping**
- **Conditional answers to the three questions** (§6.7 ¶1):
  - local computation and the objective generate the inference;
  - local plasticity fails at $m=2$;
  - resolution is joint settlement after the clamp, not feedforward revision.
- **Interpretation of the scale-class result.** The maximum class is accounted for by the endpoint entry alone. The minimum-class discrepancy points to the elicited prior as a candidate source (§6.1 ¶¶1–3, compressed).
- **What the results establish.** The patterns are algorithmic-level peculiarities of this architecture. A fit does not identify the brain's architecture (§6.7 ¶4, without the Popper–Quine–Duhem passage; §2.5 ¶3).
- **Limitations, as a list in prose** (§6.5):
  - dependence on $Z$;
  - dependence on $n$;
  - the clamped entry;
  - local plasticity at $m=2$;
  - the contested status of predictive coding as a cortical theory (§2.4, one clause).
- **One prediction.** The implicature of *some* is absent below a least number of atoms (§6.6 ¶2).

**Leaving out**
- §6.1 ¶¶4–5: semantic convention and the antonym issue.
- §6.2, realizability and halting.
- §6.3, cost in the dynamics (Eqs. 6.1–6.3).
- §6.4, what the algorithm specifies.
- §6.5.1 detail, the simulation cost formula; §6.5.3, the read-out question.
- §6.6:
  - the conditional predictions other than the least number of atoms;
  - the partitive argument;
  - the predictions for the extension.
- The Popper, Quine, Duhem and Bacon passage (§6.7 ¶4).

---

## Decisions for the user

1. **What counts towards 6,000.** The answer decides whether footnotes and captions must fit inside the budget.
2. **Both evaluations or one.** The plan keeps both, because the thesis statement claims both. Leading with §4.1 alone would give it about 1,700 words and reduce §4.2 to a paragraph.
3. **The conjectures at 400 words.** These could instead be cut to two sentences in the conclusion, freeing about 300 words for §§4–5.

## Drafted

2026-12-02: `thesis_outline/short_version.md` drafted from the plan, 5,404 words of body prose (sections 1–7: 1,097 / 465 / 1,301 / 932 / 813 / 285 / 511), four figures, 14 numbered equations, two tables, no footnotes. Deviation from the plan: notebook pointers are kept, with nbtc and nbax declared at first use, because composition guide Entry 9 requires a pointer for content not elaborated in the text. Numbers checked against draft 2; colons and reference words checked under Entry 4a.

2026-12-02, later (the user: "Add all five"): five additions made, about 600 words. (1) Locality of the state updates, with the quantities each update reads (§3.3). (2) The timescale bound, now Eq. 3.8 (§3.4), and the cost of reaching $\theta_u^\ast$ under Beta(64,1) (§4.4). (3) The parity argument for two utility columns (§3.3). (4) RSA and the architecture on *some* (§3.5). (5) The uniform-prior control (§5.1) and the empirical literal listener's fits (§5.2). The normalized read-out is now Eq. 3.9. To stay under the limit, three sentences were cut: the roadmap sentence, wonky-world RSA, and Bogacz's delta point estimate. Count: 5,945 body words by this record's counter; 5,894 by whitespace tokens, or 5,987 with headings (sections 1–7: 1,052 / 449 / 1,723 / 1,024 / 906 / 285 / 506).
