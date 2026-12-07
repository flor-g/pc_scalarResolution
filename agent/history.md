# history.md

The closed working records of this project, in one file, ordered by when each was opened.

**What this is.** While a change was in progress it had a working record in
`procedure_records/`, on the pattern `agent/agent.md` §5.3 describes: the user's instruction
verbatim, the decisions it rested on, a numbered task list, the verification, and numbered
findings. All sixteen closed. They are consolidated here on 2026-09-23 and the directory is
removed. Records opened since are written in `agent/` and folded in here as they close (§§17–22
on 2026-09-24). On 2026-12-03, at the user's instruction, the remaining process records were
folded in as §§24–32: the outline records that lived in `thesis_outline/` (`revisions.md`,
`revision 2.md`, `revision 3.md`, `render_paragraphs.md`) and the records still in `agent/`. Their
numbers follow the order of folding, not of opening. For the larger records each section also keeps
the rulings verbatim and a map of the original's headings, so that a citation such as "revision 2
§16.19" or "revisions.md R18" still finds its place. The same day the earlier versions of the paper
(`draft1.md` and the three outlines) moved to `archive/thesis_outline/`, at the same names; paths
below that begin `thesis_outline/` and name them now mean that folder. The folder `thesis_outline/` itself
was then renamed `thesis/`, so its other paths below now mean `thesis/`.

**What was kept, and what was not.** Each record keeps its **findings** and task outcomes,
because those carry numbered IDs that `agent/decisions.md` and `thesis_outline/revisions.md` cite
as evidence, and those citations now resolve here. Dropped: drafts, superseded prose,
repeated output dumps and the long narration of steps that landed. **Nothing is lost**: each
section ends with the command that prints its full original out of git.

**Times are git commit times**, which is what the project has: *opened* is the commit that
added the file, *closed* the last commit that touched it. Where a record states its own
opening date in the user's words it is quoted under **Opened by**, and the two can differ by
a few hours, the record being written after the instruction.

**Records 33–41, and the model.** Records 1–32 were written while the work was done. Records
33–40 were reconstructed on 2026-12-07 from the commit messages, for the commits made with Claude that
no earlier record covers (§41 F2), so that every commit made with Claude on `main` falls under a record
of this file. A reconstructed record quotes an instruction only where a commit message quotes it. The
model is the one each commit's `Co-Authored-By` trailer names: Claude Opus 5 up to `955aaf3`
(2026-09-23 20:49), and Claude Opus 5.5 from `ff79294` (2026-09-23 21:16) onwards (§41 F1).

Decisions are `agent/decisions.md` entries. `agent/agent.md` §5.3 is the standard the records were
written to, and it still governs any new one.

---

## The ledger

| # | Record | Opened | Closed | Commits | Settled |
|---|---|---|---|---:|---|
| 1 | [O5 and O6: the sign sentence and the relay bound](#r1) | 2026-09-13 15:05 | 2026-09-13 15:05 | 3 | O5, O6 |
| 2 | [E4 and E7: the default base prior, and every quoted number printed](#r2) | 2026-09-13 15:14 | 2026-09-13 15:15 | 2 | E4, E7; I10 |
| 3 | [Reach of "θ_u learned in every evaluation"](#r3) | 2026-09-13 15:14 | 2026-09-21 21:27 | 2 | A9, B4, C8, I8 |
| 4 | [D9: q as a comparison read-out, and the delta read-out reported](#r4) | 2026-09-13 16:59 | 2026-09-13 19:44 | 3 | D9 (resolved), A16, B7 |
| 5 | [O7: renaming senses 1 and 3 of "realizability"](#r5) | 2026-09-13 22:15 | 2026-09-13 22:15 | 1 | O7 |
| 6 | [Printing the delta read-out's criteria, and why its mode moves](#r6) | 2026-09-13 23:02 | 2026-09-15 21:13 | 16 | B8, B9, B10; I12 |
| 7 | [Part D at a strong Λ, and the new cell after Code Cell 2](#r7) | 2026-09-14 13:51 | 2026-09-14 20:05 | 5 | B3, B8, B9, I11 |
| 8 | [B10: reporting the conditions without taking a position](#r8) | 2026-09-14 20:05 | 2026-09-14 20:05 | 1 | B10, C7 |
| 9 | [Side quests: the mirrored inventory, and the number of atoms](#r9) | 2026-09-15 21:53 | 2026-09-22 13:35 | 4 | O9 (settled), O10 (settled), O1 |
| 10 | [exclusion_indicator: χ_some as the complement of χ_no](#r10) | 2026-09-16 08:23 | 2026-09-17 11:43 | 3 | I13 |
| 11 | [Eq. (27)'s all-region becomes closed](#r11) | 2026-09-17 11:43 | 2026-09-17 11:56 | 2 | O11 (settled), O12 (opened) |
| 12 | [The scale-class hypothesis, against Xiang et al. (2022)](#r12) | 2026-09-17 13:06 | 2026-09-22 16:16 | 16 | A20, E16, O13, O14; revisions.md T0-T13 |
| 13 | [Λ against ℓ₀: the counterforce, and where ℓ₀ enters](#r13) | 2026-09-17 20:19 | 2026-09-21 13:13 | 29 | A3, E9, E15; revisions.md U0-U14 |
| 14 | [One name for the scale's resolution, and what fixes it](#r14) | 2026-09-21 13:25 | 2026-09-22 14:36 | 5 | O1 |
| 15 | [The exposure ensemble, stated as a stipulation: its weights and its membership](#r15) | 2026-09-21 13:38 | 2026-09-22 11:26 | 4 | O2 (settled), A18, O8's ensemble half |
| 16 | [Halting by tolerance: can the realizable maximizer be defined that way?](#r16) | 2026-09-21 15:45 | 2026-09-22 12:18 | 25 | A19 (demoted to a direction), D12, I3 |
| 17 | [The node count K: printing what was found, and what it implies](#r17) | 2026-09-24 12:25 | 2026-09-24 | 4 | I6, I10, E19; revisions.md §15 |
| 18 | [The outline's organization, and what belongs in the notebook](#r18) | 2026-09-24 14:19 | 2026-09-24 | 5 | OR-D1, OR9; revisions.md §16 |
| 19 | [The computational complexity of the simulation, and cost in the dynamics](#r19) | 2026-09-24 16:35 | 2026-09-24 | 13 | I14, A22, E20; revisions.md §§17–18 |
| 20 | [Cost, attribution and scope, after an external review](#r20) | 2026-09-24 20:06 | 2026-09-24 | 2 | A22, A17, B11, I14, E1, E21 findings; CF2, CF3; revisions.md §19 |
| 21 | [The central claim reframed by the three questions, and the terms kept apart](#r21) | 2026-09-24 | 2026-09-24 | 8 | C10, C11; B12 finding; revisions.md §20 |
| 22 | [The introduction brought into line with C10 and C11](#r22) | 2026-09-24 | 2026-09-24 | 2 | C10 findings; revisions.md §20 |
| 23 | [Round S4: Section 4, Appendix F's sweep, and the set-ups of §§4.1 and 4.2](#r23) | 2026-09-30 16:22 | 2026-09-30 | 11 | A23, B14, B15; findings on B1, C6, C7, A15, A18, I6, O13; revision 2 §16 |
| 24 | [Revising the two earlier outlines: `revisions.md`](#r24) | 2026-09-13 21:16 | 2026-09-24 21:32 | 83 | R1–R28; Q1–Q8; BG1–BG13; outline side of PP, CR, Z, PS |
| 25 | [The proof-scope and read-out review](#r25) | 2026-09-23 21:16 | 2026-09-24 13:53 | 13 | PS1–PS14 (PS10 not done); PSF1–PSF18; A21, D13, B13, C9 |
| 26 | [Revision 2: reorganizing and revising the integrated outline](#r26) | 2026-09-27 18:59 | 2026-10-09 14:21 | 233 | R2-1–R2-264; rounds to EP |
| 27 | [Revision 3: the relay does not make the update of θ_u local](#r27) | 2026-09-29 15:31 | 2026-09-29 20:54 | 12 | R3-1–R3-10; R3-T1–R3-T9 |
| 28 | [Rendering the integrated outline into paragraphs: draft 1](#r28) | 2026-10-29 | 2026-11-01 22:03 | 7 | D1–D17; F1–F20; R0–R18 |
| 29 | [Draft 2, its figures, and the rebuilt Xiang et al. item file](#r29) | 2026-11-30 | 2026-12-02 12:15 | 10 | F1–F5 |
| 30 | [The prose sites of the rebuilt item file](#r30) | 2026-12-02 00:09 | 2026-12-02 00:26 | 2 | A1–A7, B |
| 31 | [The colon review of draft 2](#r31) | 2026-12-02 00:55 | 2026-12-02 00:55 | 1 | Parts A–C |
| 32 | [The 6,000-word short version: the plan](#r32) | 2026-12-02 13:00 | 2026-12-02 13:00 | 1 | the short version's plan |
| 33 | [The registers, the notebooks and the outline outside the change records, 13–23 September](#r33) | 2026-09-13 10:40 | 2026-09-23 12:52 | 19 | registers D and E; D10; D12; A19 demoted; I3 revised; C5, C6 findings |
| 34 | [The grid half-width Z, 23 September](#r34) | 2026-09-23 12:06 | 2026-09-23 15:57 | 9 | E17; I6 filled; the criterion's form stands (user) |
| 35 | [Audits and notebook edits, 24–28 September](#r35) | 2026-09-24 12:13 | 2026-09-28 16:47 | 7 | I6 findings; C11 footnote; A18; revision 2 S3-9 to S3-11, CG7, F6 |
| 36 | [Revision 2's rulings applied in commits outside its record, 1–9 October](#r36) | 2026-10-01 21:08 | 2026-10-09 13:41 | 26 | the rulings of revision 2 that each commit names |
| 37 | [Draft 1 compiled to LaTeX, 1 November](#r37) | 2026-11-01 22:13 | 2026-11-01 22:15 | 3 | draft1.tex and draft1.pdf |
| 38 | [Draft 2 from the cloud session, and in Obsidian, 1–2 December](#r38) | 2026-12-01 18:36 | 2026-12-02 13:53 | 10 | the figures; Draft 2's build; the Obsidian conventions |
| 39 | [The short version from the plan to the submission, 2–4 December](#r39) | 2026-12-02 13:53 | 2026-12-04 18:52 | 22 | the submission PDF; the body at 5,979 words |
| 40 | [The repository prepared for the public, 3–5 December](#r40) | 2026-12-03 14:06 | 2026-12-05 19:18 | 9 | README; MIT licence; agent/, archive/ and backups/ out of the public tree |
| 41 | [The contribution statement, and this file made complete](#r41) | 2026-12-07 | 2026-12-07 | 1 | `CONTRIBUTING.md`; records 33–41 |

---

<a id="r1" name="r1"></a>

## 1. O5 and O6: the sign sentence and the relay bound

*Was* `procedure_records/o5_o6_resolution.md`

**Opened** 2026-09-13 15:05 · **Closed** 2026-09-13 15:05 · 3 commits

**Settled** O5, O6

**Opened by**

> O5: choose "both signs reversed, +28.4375";
> O6: Keep ≤ and state the exception for now. State in prose what it requires to Make the bound
> strict (τr < τε) as in option 2. Add comment at the 'infer' code concisely explaining how this is
> different from the text definitions and why.

#### 1. Decisions

- **O5 (user).** Appendix B's counterfactual is both signs reversed, c_y → −c_y, whose maximizer is
  +28.4375 (Code Cell B prints it). The sign of θ_u\* is then read against the relative sign of ℓ₀
  and φ_L.
- **O6 (user).** Eq. (E6) keeps τ_r ≤ τ_ε. The prose states the exception (at equality F is monotone
  under *some* only) and what a strict bound would require. `infer`'s strict guard stays, with a
  comment saying how it differs from Eq. (E6) and why.

#### 2. Tasks

Record format: `[x] Tn (date): what changed; acceptance result; commit`.

- [x] T0 (2026-09-13): checkpoint. The notebooks and `agent/decisions.md` are unchanged since b1236f2. The
  uncommitted move of the change records into `procedure_records/` is the user's and is not folded
  into this change.
- [x] T1 (2026-09-13): code. Code Cell E1, `infer`: a comment at the `tau_relay >= tau_error`
  guard; the guard's error message reads "as slow as" in place of "slower than", since equality is
  refused. Acceptance: the cell parses; no stored output can change (a comment, and a message no
  run raises). Notebooks not re-executed.
- [x] T2 (2026-09-13): prose, applied by a script requiring each edit to land exactly once.
  Acceptance: every edit landed once; both notebooks load as JSON (strict validation already fails
  at b1236f2, F4).
- [x] T3 (2026-09-13): `agent/decisions.md`: O5 and O6 settled by the user; a dated finding under A11; commit 235cb59 (T1-T3).

#### 3. Findings

- **F1 (continuity of the strict bound).** τ_r < τ_ε excludes only the equality: `infer` still
  admits a relay arbitrarily close to τ_ε, and no relay strictly between the instantaneous one and
  τ_ε has been integrated under *no* or *all*. A strict bound carries monotonicity only with a
  measured margin, which is what the new E.1 paragraph states.
- **F2.** E.1 quoted the relay bound at θ_u\* as τ_r < 3.08e-4, stricter than Eq. (E6). Now ≤.
- **F3 (noticed, not changed).** Code Cell E1's `infer` docstring still quotes the roundoff floor as
  "about 8e-11 to 1.6e-10"; the prose was corrected to 8.2e-11 to 2.4e-10 under E7 (F7 of
  `e4_e7_sourcing.md`). Code comments were outside E7's scope.
- **F4 (noticed, not changed).** Both notebooks fail `nbformat.validate` at b1236f2 already: cells
  carry `id` fields while the files declare `nbformat_minor` 0. Jupyter and nbclient run them; T2's
  acceptance was therefore that each edit landed once and the JSON loads, not strict validation.

#### 4. Prose sites

- `main.ipynb` cell 14 (Appendix B): "were the two signs reversed … +22.578" → "were both signs
  reversed … +28.437".
- `appendix_E.ipynb` cell 1 (E.1): the bound at θ_u\* written with ≤; a paragraph after the
  slow-relay counts stating the exception and what a strict bound requires.
- `appendix_E.ipynb` cell 6 (E.2): "suffices at every θ_u tested" narrowed to stability, and the
  non-monotone transient extended to a relay at the error units' own speed under *no* and *all*.
- `appendix_E.ipynb` cell 7 (E.3, the Text cell 3 §7 row): the same narrowing.

*Full original:* `git show eb20c4f:procedure_records/o5_o6_resolution.md`

---

<a id="r2" name="r2"></a>

## 2. E4 and E7: the default base prior, and every quoted number printed

*Was* `procedure_records/e4_e7_sourcing.md`

**Opened** 2026-09-13 15:14 · **Closed** 2026-09-13 15:15 · 2 commits

**Settled** E4, E7; I10

**Opened by**

> E4: the Gaussian base-world-prior is one of the several base-world-priors we tested our model on.
> It is indeed not elicited from any experiments. ell_0 can be supplied by an elicited distribution
> but it doesn't have to be. When an elicited distribution is not supplied, the default is N(0,1).
> It may be helpful to clarify the the reason that we chose N(0,1) as default : the pc framework as
> in Bogacz operates on the fundamental assumption that a system represents states with gaussian;
> now although ell_0 is not a state unit and does not have to be gaussian by construction, it makes
> more sense that it is defaulted to gaussian given the framework's assumption.
>
> E7: all unsourced numbers must be computed by an explicit script and printed in some code cell.

#### 3. Findings

- **F1 (Text cell 4 Part C).** "at most −0.0664 as θ_u → 0" is not what the closed form gives.
  Under the delta-like prior the shift for *some* tends to the tempering, −0.0586, as θ_u → 0;
  −0.0664 is its value at θ_u = +0.1. Over the θ_u swept (±1e-8 to ±1e7) the least negative value
  is −0.0585 (θ_u = 0.01) and the most negative −0.5219 (θ_u = −100), which overshoots the limit
  −0.5217: the approach to the limit is not monotone on the negative side. Every swept value is
  negative.
- **F2 (Appendix B, sign).** "were the two signs reversed the maximizer would be +22.578". Reversing
  both signs gives +28.4375, by the exact symmetry. +22.578 is the maximizer with ℓ₀'s sign reversed
  alone; reversing φ_L's sign alone (c from ℓ₀ + φ_L) gives −22.578. The sentence carries the sign
  argument, so its rewording is **the user's**.
- **F3 (Appendix B, batching).** Reproduced in closed form, the batched and per-presentation flows
  differ by 1.5e-3 where the batched flow passes −16.73 and by 6.8e-5 where it passes −24.83 (prose:
  4e-3 and 1.6e-4). At a constant step the per-presentation flow does not close on θ\*: it stays
  about 3e-4 away after 400,000 cycles. "reaches the same fixed point" holds to that.
- **F4 (Appendix C §§3, 7).** The quoted unseen direction [0.512, −0.485, 1.000, 0.043] lies in the
  two-dimensional unseen subspace but is one arbitrary representative of it. The representative
  orthogonal to the constant is [−0.325, 1.000, −0.974, 0.298]. §7's claim is better stated as a
  count: the non-constant {−1, 0, 1} combinations of intervals that B cannot see.
- **F5 (Appendix C §5).** The even-column entry is 1.44196, not 1.44190.
- **F6 (roundoff-level values).** θ_L AWX = I₃ to 3.3e-15 (prose 2.4e-15); dF̃/dθ_u at θ\* 3.3e-16
  (5.5e-16); φ_u\* rebuilt from c_y 0.0 (2.2e-16). Appendix D's agreements depend on the solver; by
  Newton's method φ_u\* agrees to 1.8e-15 (5.3e-15) and the read-out to 8.7e-14 (4.4e-16).
- **F7 (Text cell 4, roundoff floor).** Over 2000 steps past convergence at θ_u = 13.3749 the
  largest derivative runs 8.2e-11 to 2.4e-10 (prose: 8e-11 to 1.6e-10). The 1e-9 tolerance is still
  above it.
- **F8 (Appendix E.1, slow relay).** The quoted counts (none at τ_r = τ_ε, six at 2τ_ε,
  fifty-eight at 10τ_ε, worst −8.35) are *some*'s. Under *no* and *all*, 3 steps of F fall at
  τ_r = τ_ε (worst −2.9e-2), 9 at 2τ_ε and 65 at 10τ_ε. This bears on Eq. (E6)'s τ_r ≤ τ_ε as the
  bound for a monotone F; `infer` already requires τ_r < τ_ε strictly. **The user's.**
- **F11 (the audit tool).** `audit_numbers.py` chose which cells to skip by index, so after the
  renumbering it skipped Appendix C and audited the reference lists. It now skips by content.
- **F10 (my error, caught by the T4 gate).** The first version of the roundoff-floor block read the
  2000 steps immediately after convergence, which are still the tail of the decay: it printed
  2.4e-10 to 9.9e-10, the upper end being the derivative at the converged step. The prose gate
  refused to quote it. The block now integrates 4000 steps past convergence and reads the last 2000,
  which is what T1 measured (8.2e-11 to 2.4e-10); both notebooks re-executed.
- **F9 (Appendix E.1, bounds).** The four bounds quoted for "the other priors of Part D" are
  unlabelled and not in Part D's order: Beta(1,3) 1.18e-3, Beta(3,1) 8.26e-5, delta-like 1.26e-7,
  flat 7.06e-9.


- **DEC1 (user).** The Gaussian N(0,1) in ζ is the *default* base world prior, one of several the
  model is tested on, and not elicited. ℓ₀ may be supplied by an elicited distribution. Reason for a
  Gaussian default: the framework (Bogacz) represents states with Gaussians; ℓ₀ is not a state unit
  and need not be Gaussian, but a Gaussian default is the choice consistent with that assumption.
  The reason for the parameter values (mean 0, precision 1) is not recorded.

- **DEC2 (user).** Every number the prose quotes is computed by an explicit script and printed in a
  code cell. This replaces the earlier allowance for a script recorded only in a change record
  (I8).

- **DEC3 (agent, confirmed by user 2026-09-13).** Placement: numbers quoted in Text cells 4 and 5 are
  printed by Code Cells 2 and 3; each of Appendices A–D gets its own code cell directly after it
  (Code Cells A–D); numbers quoted in Appendix E.1 are printed by a new Code Cell E4.

*Full original:* `git show e03268a:procedure_records/e4_e7_sourcing.md`

---

<a id="r3" name="r3"></a>

## 3. Reach of "θ_u learned in every evaluation"

*Was* `procedure_records/theta_u_learned_reach.md`

**Opened** 2026-09-13 15:14 · **Closed** 2026-09-21 21:27 · 2 commits

**Settled** A9, B4, C8, I8

**Opened by**

> **Status 2026-09-13: code and prose both done.** T0–T11 are closed. main.ipynb executes clean
> (0 errors, 6 figures, 223 s, 14/14 checks) and appendix_E.ipynb likewise (0 errors, 3 figures,
> 562 s, E2 18/18, E3 PASS). T11 moved `infer`'s stopping tolerance from 1e-10 to 1e-9, off the
> roundoff floor F34 identified: step counts are now reproducible, an inference costs about 9% fewer
> steps, and the settled state is accurate to about 1e-9. The markdown cells of both notebooks have been rewritten against the
> executed outputs. What is deliberately left open is listed in §4 as F27's residue (Appendix C and D
> numbers come from §7.1's recorded script, by the T5.1 decision) and A11's outline pointer, which
> stays bare until the background outline is finalized.
> Backup before you start the change. First work through codes procedurally and record everything
> done as closed task on the reach.md. Record any unexpected findings/issues as well. After you are
> …

##### T0. Backup
- [x] T0.1 Copy `main.ipynb` and `appendix_E.ipynb` to `backups/2026-09-11/` in the project folder.
  Record byte sizes and sha256 of the originals and the copies. Acceptance: hashes equal.
  **Closed 2026-09-11:** backups/2026-09-11/ holds main.ipynb (755341 B, sha256 126995e8…ace0b) and appendix_E.ipynb (370242 B, sha256 7e0252af…25e0b1); copies hash-equal to originals. The project folder's older reach.md draft (16644 B, 09:15) was kept there as theta_u_learned_reach.earlier_draft.md and replaced by this finalized file, which is the working record from here on.


##### T1. Code cell 1 (architecture), mirrored into Code Cell E1 at T6.1
- [x] T1.1 **θ\* in the class.** Add a method returning the closed-form θ\* from Eq. (B2), in its
  general-σ form over the exposure ensemble. Raise on the degenerate case ⟨μ_u, Σ_y c_y⟩ = 0.
  Acceptance: it agrees with the bisection `theta_u_stationary_point` to ≤1e-8 relative for all
  five Part D priors and all 121 plane cells, and reproduces −28.4375 for the default.
  **Closed 2026-09-11:** Added `theta_u_stationary_points(utterances=None)` (both roots of Eq. B2, numerically stable form, general σ, exposure ensemble = the utterance list at uniform weight; raises ValueError on ⟨μ_u, Σc⟩ = 0 and NotImplementedError if BᵀWB ≠ I) and `learned_theta_u()`. Acceptance: Gaussian −28.4374874017 (bisection agrees to 4.1e-14); Beta(1,3) 1.2e-14, Beta(3,1) 1.9e-13, delta 8.0e-11, flat 6.9e-9; plane max 3.9e-8 (t11.py). The four plane cells above 1e-8 all have |θ*| > 6000, and there the closed form equals a 50-digit root of the same coefficients exactly, while the bisection is off by 1.1e-8 to 3.9e-8 (t11b.py): the gap is the bisection's error, since its gradient flattens at large θ. Target met in substance; see F17.
- [x] T1.2 **Constructor.** Default `theta_u="learned"`, which sets `self.theta_u = θ*`. Store the
  flow's start separately as `theta_u_initial=0.0` (OPEN-1 (c)). `_configuration` must carry
  `"learned"` so that `respawn` re-learns on every override. A numeric `theta_u` stays available for
  controls. Acceptance: `respawn(base_prior=…)`, `respawn(lexical_strength=…)` and `respawn(mu_u=…)`
  each return their own θ\*, matching the audit values in §6.
  **Closed 2026-09-11:** Constructor takes `theta_u="learned"` (default) or a number (a fixed control), and `theta_u_initial=0.0`; both are carried in `_configuration`, so `respawn` re-learns unless θ_u was fixed. θ_u is resolved last in `__init__`. `self.theta_u_learned` records which. Acceptance (t11.py, t13.py): respawn(base_prior=flat) +5950.6256, Λ=32 +1535.417, Λ=64 +342.254, μ_u=[1,0] +127.940, [1,2] −12.721, K=51 −28.2355, mask 0.1 −28.385, all matching §6; respawn(theta_u=1.0) stays at 1 through further respawns; μ_u = 0 under learning raises Appendix B's ValueError.
- [x] T1.3 **Timescale commitment (D4) in `infer`.** Derive the default `tau_error` from the φ_u
  rate of Eq. (28) with a fixed ratio. Set the ratio empirically: the smallest factor that makes F
  monotone at the Gaussian θ\* (τ_ε = 1e-4 against τ_φ/(1+θ\*²) = 1.23e-3 was monotone; record the
  ratio chosen). Make `dt` automatic, satisfying both dt ≤ τ_ε and the Euler bound, and scale
  `max_steps` accordingly. Keep a guard that refuses a τ_ε violating the commitment. Acceptance: at
  the Gaussian θ\*, zero decreasing F steps and the fixed point within 1e-8 of closed form. Record the
  runtime per inference.
  **Closed 2026-09-11:** Added `stiffest_state_rate(theta_u)` = λ_max(H) (exact, symmetrized Hessian) and `fast_time_constant(theta_u, tau_state)` = τ_φ/(4 λ_max(H)), the critical-damping bound of F14. `infer` defaults: tau_error = that bound, dt = tau_error/2, max_steps = ceil(max_time/dt) with max_time = 1000 (the old horizon, 20000 × 0.05). Guards: dt ≤ tau_error, tau_error < tau_state, and tau_error ≤ bound (refuses a violating τ_ε; the old dt stability check is implied and replaced by a comment). **Ratio chosen: 4, derived (F14), not fitted.** Acceptance at the Gaussian θ* (t13.py): 3/3 converged, 0 decreasing F steps (min step −1.7e-13, roundoff), fixed point within 1.0e-10 (φ_S) and 3.9e-12 (φ_u); 163,037–163,138 steps; **runtime 7.7 s per inference without history, 11.5 s with**. The guard rejects τ_ε = 0.1 at θ* and at θ_u = 1 (bound 0.0833 there). Also fixed `steps` to count steps taken rather than len(history), which read 0 whenever history was off (F16).
- [x] T1.4 **`learn_theta_u`.** Start at `theta_u_initial = 0.0` and use the D4 time constants,
  recomputed as θ_u grows. No sign rule. Comment the start as "the tempered control", never as q_lit.
  See §2.
  **Closed 2026-09-11:** `learn_theta_u` now starts at `theta_u_initial` (default the network's, 0.0; overridable per call), re-derives τ_ε and dt at every update through `infer`'s defaults, refuses a fixed dt or tau_error, and clears `theta_u_learned` because θ_u then follows the flow. The per-update automatic-dt block is removed (superseded by T1.3). Acceptance (t14.py): Gaussian 0 → −6.0602 in 25 updates at τ_θ = 20 (15.6 s), first gradient −6.8187, |grad| 6.82 → 1.29, F̃ monotone (min step +8.8e-2); Beta(3,1) 0 → +6.2211. Path matches the closed-form map of thmap.py (−5.996 at update 24).
- [x] T1.5 Docstrings and comments: class header, the `theta_u` default, `predict_state`,
  `learn_theta_u`, and `infer`'s time-constant notes, all pointing to the D4 commitment.
  **Closed 2026-09-11:** Docstrings updated: class header (θ_u learned; start 0 = the tempered control, not q_lit), constructor comments, `respawn`, `predict_state`, `literal_fixed_point` (the tempered control is the flow's start), `theta_u_stationary_points`, `stiffest_state_rate`, `fast_time_constant` (the D4 derivation), `infer`, `learn_theta_u`. Cell 1 written into main.ipynb (cell index 5; nbformat round-trip is byte-identical, so only that cell changed).


##### T2. Code Cell 2 (evaluation), mirrored into Code Cell E2 at T6.2
- [x] T2.1 Make `theta_u_stationary_point` call the T1.1 method. Keep a bisection as the
  **independent cross-check** inside the Sec. 8.5 check.
  **Closed 2026-09-11:** `theta_u_stationary_point(net)` now returns `net.learned_theta_u()` (valid for learned and control networks alike). Part A keeps its bisection as the independent cross-check, in a new check "Sec. 8.5 theta_u* of Eq. (B2) matches an independent bisection" (tolerance 1e-8 relative; it also asserts the evaluation network carries exactly that θ*): gap 4.6e-14.
- [x] T2.2 Remove every hard-coded `dt=0.02` (check_specification, demonstrate,
  lexical_strength_sweep, scalar_implicature_probe, base_prior_sweep). Today these are rejected by
  the stability guard at θ\*.
  **Closed 2026-09-11:** Removed the `dt` parameter and every `dt=0.02` from check_specification, demonstrate, lexical_strength_sweep, scalar_implicature_probe and base_prior_sweep; all integration uses `infer`'s D4 defaults. Added a helper `settle(net, y, theta_u)` that integrates where λ_max(H) ≤ FEASIBLE_STIFFNESS = 1e3 (about 8 s per inference) and reads the closed form elsewhere, returning which (D5), and `describe_theta(net)` for headers.
- [x] T2.3 `check_specification` at learned θ\*:
  - a. Run every dynamics check under D4; the F-monotone check must pass.
  - b. The Hessian over θ ∈ {−50, −1, 0, 1, 50} is a θ-sweep control; keep it (§5.C).
  - c. "Eq. (20) ascends toward it" must start from θ_u(0), not from θ\*, where it passes
    vacuously today. Start at θ_u(0) = 0 (OPEN-1 (c)); remove the `copysign` start; assert approach
    to θ\*; see §2.
  - d. Record the runtime (158 s at τ_ε = 0.1; expected longer under D4).
  **Closed 2026-09-11:** check_specification at the learned θ*: **14/14 pass** (13 before plus the new θ* cross-check). (a) Dynamics under D4: F non-decreasing, min step −1.71e-13 at τ_ε = 3.084e-4; fixed point 9.98e-11. Runs are reused across the fixed-point, relaxation and gradient checks (3 integrations, not 7). (b) Hessian θ list kept as a sweep, with the network's θ* added. (c) Learning check starts at θ_u(0) = 0 via `net.respawn()`; asserts start 0, approach, correct sign, shrinking gradient and monotone F̃: 0.000 → −6.060 (target −28.437), |grad| 6.82 → 1.29, min dF̃ step +8.7e-2. The Sec. 8.1(iii) relaxation check first FAILED (spread 4.6e-4) because its window reached the roundoff floor; re-estimated by value-selected window and least squares (F18), it passes: rates 1.000231 across utterances. Smooth masks each at their own θ*: 9.98e-11. (d) **Runtime 101–103 s** (158 s before, at τ_ε = 0.1 and θ = 1).
- [x] T2.4 `demonstrate`, `lexical_strength_sweep` and `scalar_implicature_probe` read the learned
  θ\*, closed form where integration is infeasible (D5). Λ = 32 has θ\* = 1535, so the Λ sweep must
  be closed form. Print θ\* in each header. The demonstration's `steps` column is either reported
  from a feasible integration or dropped, and the choice recorded.
  **Closed 2026-09-11:** demonstrate integrates via `settle` (the Gaussian is feasible) and prints θ* in the header; **steps column kept**, from the integration (163,037–163,138 steps at dt = 1.54e-4, stated under the table). lexical_strength_sweep reads the closed form at every Λ, each at its own θ* (new column: −18.730 … +1535.417, +342.254); leaks match §6 to six decimals, 5.03e-20 at Λ = 64, monotone. scalar_implicature_probe integrates the full network via `settle` and prints θ*. Shifts +0.0003 / +0.0008 / −0.4557 as in §6. Its verdict now tests the **conjunction** and prints both conditions (F19), and the line attributing the shift to "the utility level" is reworded (F20).
- [x] T2.5 `theta_u_learning_probe`: delete the sign rule and its comment ("Start on the half-line
  that contains the maximizer … The magnitude of the start is left as configured"), start at
  θ_u(0) = 0, and report the first-step gradient, the endpoint and θ\*. Rewrite the docstring's
  start premise.
  **Closed 2026-09-11:** theta_u_learning_probe: sign rule and copysign deleted; starts at θ_u(0) = 0 ("the tempered control"). Prints the first-step gradient (−6.8187), the endpoint (−7.567163 after 60 updates), θ* (−28.4375), monotone F̃ (True) and the final gradient (−0.627, still ascending). Its narrative is now data-driven: shift for "some" +0.0175 at the start, +0.0009 at the endpoint, +0.0008 at θ*, so ascending F̃ moves the shift down toward the first condition without reaching it. The unverified claim that the effect "is the same for either sign" is dropped in favour of a pointer to theta_u_dependence. Runtime 63 s.
- [x] T2.6 `theta_u_dependence` becomes a θ-sweep control with the columns tempered control (0,
  which is also the flow's start), +1, −1, and learned (θ\*). Label the 0 column "tempered control",
  not "control", to keep it apart from q_lit. Rewrite its docstring and prints ("the rest of this cell
  reports θ_u = 1", "worst case").
  **Closed 2026-09-11:** theta_u_dependence is now a stated control: columns "tempered (0)" (also the flow's start), "+1", "−1", "learned" (θ*); docstring and prints rewritten, no remaining "reported at θ_u = 1" or "worst case" text. The ±|θ| gap table peaks at |θ| = 1 (0.0483 / 0.0902) and falls to 0.0041 / 0.0083 at |θ*|, which the closing lines now state.
- [x] T2.7 `base_prior_sweep`:
  - Print θ\* per prior.
  - Compute the dynamics-vs-closed-form column only where feasible, and mark the other rows.
  - Replace the hard-coded "sheds a third" with the computed fraction (at θ\* it is 0.9568 → 0.4351).
  - *Proposed:* also print which rows meet the **conjunction**, since Parts C and D read it and the
    cell prints only the first-condition count.
  **Closed 2026-09-11:** base_prior_sweep: each prior at its own θ* (new column: −28.4375, +5950.6256, −14.5079, +55.0081, +1407.7691). Dynamics via `settle`: integrated for the Gaussian (1.0e-10) and Beta(1,3) (9.9e-11); flat, Beta(3,1) and delta are closed form and marked "closed form (stiff)" (λ_max(H) > 1e3). New P(all|some) column. Prints both the first-condition count (1 of 5: delta) and the **conjunction** (1: delta). "Sheds a third" replaced by the computed 54.5%, and the "all" row prints its signed change (+0e0). "The θ_u control" in the headroom text, which meant q_lit, now reads "the literal listener" (F13). Docstring: ℓ₀ moves θ*, and with it the stiffness, not the convergence results. Runtime 27 s.
- [x] T2.8 Figures: redraw all three, and update the comment on peak densities (6.1e3 / 2.4e1 are
  θ_u = 1 values). **Fix the two captions that are wrong already, independent of this change:**
  figure 2's suptitle says the shift is taken "against the θ_u control" (it is against q_lit);
  figure 3's suptitle and comment say "the control peaks inside that region" (the panels draw q_lit).
  **Closed 2026-09-11:** Figures redrawn (checked as PNGs). Fig. 2's suptitle was wrong already (said "against the θ_u control"); it now says "against the literal listener", notes each prior's own θ*, and computes whether the sign is constant: under learning all four shifts are positive, so it reads "of one sign" (under θ_u = 1 it was not). Fig. 3: the peak-density comment (6.1e3 / 2.4e1, θ_u = 1 values) is replaced by a data-set upper y-limit; the suptitle's wrong "the control peaks inside" now reports the computed masses (q_lit 95.7%, full network 43.5%), and it is split onto two lines because it was clipped. Cells 1 and 2 are written into main.ipynb. **Runtime of Code Cells 1–2 together: 238 s.**


##### T3. Code Cell 3 (probes)
- [x] T3.1 Leave Part A (basis parity) untouched. Acceptance: its output is unchanged.
  **Closed 2026-09-11:** Part A untouched; its output is byte-identical to the stored output (diff of the first 45 lines empty).
- [x] T3.2 `mu_u_probe`: keep the θ_u = 1 table **as now** (D3). Add a second table at learned θ\*
  per setting, with the [0,0] row printed as "degenerate: no θ\*". Report the φ_S contrast
  deviation under learning (audit: 3.2e-2) beside the fixed-θ 3.6e-15.
  **Closed 2026-09-11:** mu_u_probe: the θ_u = 1 table is kept as it is (D3) and is byte-identical to the stored output. Its networks are now built as explicit θ-fixed controls (`respawn(..., theta_u=theta_u)`), because under the learned default μ_u = [0,0] raises Appendix B's error. Added a second table, each setting at its own θ*: [0,0] prints "degenerate: no θ* (Appendix B)"; θ* −23.402, +127.940, −28.437, −12.721, −35.993; shift some +0.0008 to +0.0009, shift all −0.4514 to −0.4641. Learned contrast deviation **3.19e-2** is printed beside the fixed-θ 3.6e-15. The docstring and cell header state that the fixed-θ table is a control and why.
- [x] T3.3 `mu_u_scale_probe`: keep it, and add the learned coefficient of Eq. (33)
  (audit: −0.0351 B against B/3).
  **Closed 2026-09-11:** The learned Eq. (33) coefficient (−0.0351 b_j at θ* against +1/3 at θ_u = 1, opposite sign) is printed in mu_u_probe, next to the sensitivity check it belongs to. mu_u_scale_probe keeps its θ_u = 1 line and adds the learned comparison: |θ*|‖μ_u‖ = 40.2167, **1.33× ‖ℓ₀‖** (against 21× below at θ_u = 1).
- [x] T3.4 `mu_u_sign_probe`: keep the θ_u = 1 sweep. *Proposed:* add learned E[s] columns. The
  midpoint identity φ(+v) + φ(−v) = 2φ(0) cannot be tested under learning, because θ\*(μ_u = 0) does
  not exist; the output says so.
  **Closed 2026-09-11:** mu_u_sign_probe keeps its θ_u = 1 sweep (byte-identical; spawns now θ-fixed, and it says it is a control). Added a learned table: θ*(±v) and E[s] at ±v per utterance. **Finding F22:** θ*(−v) = −θ*(+v) and E[s](−v) = E[s](+v), both exactly (0.0e+00), so under learning the sign of μ_u is invisible. The output says so, and that the midpoint identity cannot be posed because θ*(0) does not exist.
- [x] T3.5 `mu_u_plane_probe`: keep the invariance block at θ_u = 1 and the symmetry check at
  θ ∈ {0.7, 1, 4} as controls. The θ\* table is already learned.
  **Closed 2026-09-11:** mu_u_plane_probe: probes are built as θ-fixed controls (θ is passed explicitly throughout, and this keeps a degenerate-ray setting constructible). The symmetry check is labelled as an identity in θ at θ ∈ {0.7, 1, 4}, and the invariance block as a control that holds at any fixed θ. The θ* table is unchanged (it was already learned). Cell 3 runtime 0.1 s (all closed form). Written into main.ipynb.


##### T4. Code Cell 4 (Λ×α sweep)
- [x] T4.1 `lambda_alpha_sweep` becomes learned automatically through `respawn`. Print the θ\*
  range (audit: −557.67 to 12228.42).
  **Closed 2026-09-11:** lambda_alpha_sweep is learned through `respawn` (each cell at its own θ*) and records θ*, λ_max(H) and the tempered (θ_u = 0) grid, so that the shift can be split into tempering and utility. It prints the θ* range: **−557.67 to +12228.42, negative at (1, 2), (1, 4), (2, 2)**, matching §6. `dt` parameter removed. The header comment's "3.50–3.55 α at θ_u = 1" is replaced by a pointer to `override_threshold`.
- [x] T4.2 Restrict the dynamics verification sample to cells where integration is feasible under
  D4, and state the rule in the output.
  **Closed 2026-09-11:** Verification restricted to cells with λ_max(H) ≤ FEASIBLE_STIFFNESS and the rule printed: **only 2 of 121 cells are feasible**, (1, 2) and (1, 4), both re-run (worst 9.90e-11, converged). The old sample of 6 random cells is no longer possible, since 119 cells have θ* too large (F4). The verification cell Text cell 6 quotes, (64, 2048) at θ* = 5531, is infeasible.
- [x] T4.3 `override_threshold`: add a learned column that re-learns θ\* at every Λ the bisection
  probes (audit: 1.9890, 2.9334, 4.3102). Keep θ = 0 (severed), ±1 and the magnitude sweep as
  controls. Re-read the μ_u-independence check at learned θ\* as well. Update the comment
  "3.50–3.55 α at θ_u = 1".
  **Closed 2026-09-11:** override_threshold: `critical(boundary, theta=None)` re-learns θ* at every Λ the bisection visits. **Learned slopes 1.9890 / 2.9334 / 4.3102** (+45.4 / +36.0 / +41.6% over severed), matching §6. θ* at the threshold is 13378 / 13908 / 14946. The old "theta_u*" column applied the Gaussian's θ* (−28.4375) to Beta(1024,1) (F23) and is replaced by the learned column. θ = 0, ±1 and the magnitude sweep are kept and labelled as controls; the "15–18% / 36–45%" text is now computed. The μ_u-independence check is re-read at learned θ*: **1.9890 for all five μ_u**, including both signs and a hundredfold range.
- [x] T4.4 *Proposed:* print the plane summaries Text cell 6 quotes: the differential counts,
  tempering/utility counts, both floors, the both-condition count and band, and the delta-row Λ
  sequence. **None of these is printed by any cell today** (see §4, F10).
  **Closed 2026-09-11:** New `plane_summary(grids)` prints every plane statistic Text cell 6 quotes: the differential counts and extremes, positive and flat cells, the raw-shift counts, the tempering/utility split, sign agreement, both floors, the conjunction count and band, and the delta row at Λ = 512/1024/2048. **Signs are read with a 1e-12 zero band** because the α = 1024 row is saturated and its shifts are roundoff (F24). Learned results: differential negative 94 (72 below −1e-3, 62 below −1e-2), 10 saturated, 17 positive (all at α ≤ 4); raw shift negative 74, minimum −0.9466, positive 37 up to α = 64; tempering larger in 59; opposite signs in 53; agreement 104 / 84; second condition 59, **both 33, band (1, 512)–(128, 2048)**; delta row q_H 0.4351 / 0.1352 / 0.0102 with shifts −0.5217 / −0.8217 / −0.9466. Floors, first / second: 512/2, 256/2, 128/2, 64/2, 32/64, 32/256, 16/512, 2/1024, 2/–, 2/–, 2048/–.
- [x] T4.5 Redraw the heat maps.
  **Closed 2026-09-11:** Heat maps redrawn and checked as PNGs. The third figure's suptitle was clipped at both edges (as in F21); it is now two lines and names the learned θ*. Cell 4 runtime 3.4 s. Written into main.ipynb (cell index 11).


##### T5. Numbers quoted by appendices that no cell prints
- [x] T5.1 Appendix C §6 (m = 1, odd basis) and Appendix D (‖r_S‖ under E and T). Recompute at
  learned θ\*, and decide whether to add a printing cell or record the script. Values are in §6.
  **Closed 2026-09-11:** **Decision: record the script, do not add a cell to main** (a new code cell would change main's cell structure and numbering, which nobody asked for). The script is `appendix_numbers.py`; it reads Code Cell 1 from main.ipynb and is reproduced in §7 of this file. Output, learned against the θ_u = 1 control. **Appendix C §6** (m = 1, θ* = +26.7740): some vs all |dφ_u*| 0, |dφ_S*| 4.0000 (θ-independent, C3), |dE[s]| 0.2534 (0.2525); no vs all |dφ_u*| 0.68 (6.08), |dφ_S*| 8.5464 (5.5197), |dE[s]| 0.7818 (0.6018); Δ vs q_lit some +0.0604, all −0.0473 (+0.0300, −0.1912); vs the tempered control +0.0429, +0.2715 (+0.0125, +0.1276). (C3) at m = 1 holds to 8.9e-16 with θ* added to the list; the m = 2 comparison figure grows from 3.445 to 3.712 when θ* is included. **Appendix D §1** ‖r_S‖: E 22.47, 15.76, 22.47 and T 8.88, 3.18, 8.88 (23.19, 18.08, 23.10 and 10.56, 9.43, 10.36). All match §6. The θ_u = 1 control reproduces the appendices' stored numbers except the pre-existing items in F25.


##### T6. appendix_E.ipynb (after main has been executed)
- [x] T6.1 Mirror T1 into Code Cell E1 (relay variant).
  **Closed 2026-09-11:** Code Cell E1 rebuilt by replaying T1 on it (`buildE1.py`): learned θ_u, `theta_u_initial`, the θ* methods, `stiffest_state_rate`, `fast_time_constant`, D4 defaults and guard, `steps`/dt/tau_error in the result, and `learn_theta_u` from 0. The relay additions are kept. The diff against main's new Code Cell 1 is exactly the relay additions. Also factored the relay-loop spectrum into a method `relay_loop_abscissa`, which the guard and E2 both call. The docstring's claim that at the learned θ_u a slow relay tips the loop into oscillation is rewritten per F26. The ordering guard's message now gives its real reason (F monotone). With a relay, default dt = min(τ_ε, τ_relay)/2.
- [x] T6.2 Mirror T2 into Code Cell E2, including the θ_u(0) = 0 start and removal of both
  `copysign` sites; see §2.
  **Closed 2026-09-11:** Code Cell E2 = main's new Code Cell 2 + E2's header + the four relay checks, inserted after the read-out check as before, plus E2's one pre-existing comment variant ("Code Cell 4 is built around"). The two relay-gradient checks reuse Part A's runs. θ_u(0) = 0 and every other T2 change come with the copy. E2 Part A: **18/18 pass** (167.7 s).
- [x] T6.3 E2's "lagged relay settles" check uses τ_relay = 0.01, which is unstable at any
  \|θ\| > ~10. Set τ_relay from the ordering τ_r ≪ τ_ε under D4.
  **Closed 2026-09-11:** The lagged-relay check now uses τ_relay = τ_ε/2 = 1.54e-4 at θ* (the ordering τ_r ≤ τ_ε under D4; dt = τ_r/2) and also asserts that F is monotone: max |instantaneous − lagged| 7.62e-12, min F step −2.3e-13. Not τ_ε/10: there roundoff in the relay derivative, amplified by 1/τ_r, keeps the 1e-10 settling test from firing although the state is at the fixed point (1.1e-10) (F26).
- [x] T6.4 `relay_boundary`: re-measure under D4's τ_ε. The E5 matrix was measured with τ_ε fixed
  at 0.1, and the boundary θ² τ_crit → 1 will move. Report the per-prior requirement.
  **Closed 2026-09-11:** Re-measured under D4 (`relayb.py`, `relayspec.py`, `relayF.py`). **The relay's speed requirement collapses into D4 (F26).** At τ_ε = τ_φ/(4λ_max(H)) the relay loop's spectrum is stable for every τ_relay tested, up to 10⁴ τ_ε, at θ = −5 … −1000. The largest stable τ_relay below τ_ε is τ_ε itself (ratio 1.0000 at every θ and every prior). The old boundary θ²τ_crit → 1 is reproduced exactly (1.0257, 1.0125, 1.0063, 1.0016) only at the τ_ε = 0.1 that D4 forbids. What a slow relay still breaks is monotone F: 0 decreasing steps at τ_r ≤ τ_ε, 6 at 2τ_ε (worst −1.57), 58 at 10τ_ε (worst −8.35). Check renamed "Sec. 7 the relay need only be faster than the error units": it asserts ratio 1 under D4 and reproduces the old boundary as a control. **Per-prior requirement τ_r < τ_ε(θ*):** Gaussian 3.08e-4, Beta(1,3) 1.18e-3, Beta(3,1) 8.26e-5, delta 1.26e-7, flat 7.06e-9. E1–E3 written into appendix_E.ipynb (cells 2–4; nbformat round-trip byte-identical).
- [x] T6.5 E3: confirm that it locates main's Code Cell 2 baseline (prefix `# === Code Cell 2`).
  Re-run and record the new diff tally; it was 139/140 identical, 1 changed (13/13 → 17/17),
  4 inserted.
  **Closed 2026-09-11:** E3 still locates main's baseline by the `# === Code Cell 2` prefix. Its expected pass count is now derived from the recorded one, n/n → (n+4)/(n+4), instead of the hard-coded 13 → 17. **Tally: 151 lines recorded, 150 identical, 0 deleted, 1 changed (14/14 → 18/18), 4 inserted (the four relay checks, all PASS); verdict PASS.** (Before: 139/140, 13/13 → 17/17.)


##### T7. Execute and verify
- [x] T7.1 Execute `main.ipynb` end to end. Record: errors 0, figure count, checks passed, runtime.
  **Do not pipe the runner to `tail`; check the runner's own success line.**
  **Closed 2026-09-11:** main.ipynb executed end to end by `runnb.py` (nbclient, kernel python3, in place). Runner's own line: **RUNNER OK, error outputs 0, figures 6, runtime 245 s.** Specification checks 14/14.
- [x] T7.2 Execute `appendix_E.ipynb`. Record the same, plus E3's tally.
  **Closed 2026-09-11:** appendix_E.ipynb executed the same way: **RUNNER OK, error outputs 0, figures 3, runtime 604 s** (E3 re-runs the whole Code Cell 2 sequence). E2 18/18; E3 tally as in T6.5, PASS.
- [x] T7.3 Scan the code and outputs for surviving "θ_u = 1" strings not intended as controls.
  **Closed 2026-09-11:** Scanned main's code and outputs for θ_u = 1, dt = 0.02, τ_ε = 0.1 and copysign. Every θ_u = 1 left is a labelled control: Code Cell 3's fixed-θ tables (headers say "theta_u fixed at 1" / "a control") and Code Cell 4's override control columns and μ_u check. No dt = 0.02 or τ_ε = 0.1 remains. The one copysign is the numerically stable root formula in `theta_u_stationary_points`, not a start rule.
- [x] T7.4 Check every new printed number against §6. Any disagreement goes to §4.
  **Closed 2026-09-11:** Checked programmatically against §6 (72 target strings): all present, with F24's roundoff-robust plane counts in place of the superseded ones. Differences from §6, all explained: (i) plane sign counts per F24; (ii) Part A "contraction per step 0.99930" is now a rate per unit time, 1.000231 (F18); (iii) the gradient-check error is 9.74e-8, not 7.3e-8, because the θ* added to the Hessian sweep shifts the seeded random stream; (iv) Appendix E relay values per F26. Tempering and utility parts per prior, the spike modes and densities in Part D, and the Text cell 6 μ_u-sensitivity numbers are still printed by no cell (F27).


##### T8. Code: the minimum learning the criterion needs, run (user, 2026-09-12)

User's instruction, 2026-09-12: "add such a run to the notebook just to be particular about the
minimum steps required to reach the criteria", with the qualification that a cost of seconds per
inference is in any case beyond what the process being modelled could plausibly pay; that this is
the complexity issue the outline raises about a hypothesized alternative representation level; and
that, since that level is not implemented, main.ipynb must not discuss it at length but cross-refer
to the outline instead.

- [x] T8.1 Code Cell 2: add a realizability block after Part D reporting, per prior, the threshold
  θ_u the conjunction needs (bisection on the ray 0 → θ\*), the cost there, and the number of
  Eq. (20) updates from 0 that pass it; then one both-conditions configuration run end to end with
  nothing in closed form.
  **Closed 2026-09-12.** Backup first: `backups/2026-09-12/` (main.ipynb, theta_u_learned_reach.md).
  Code Cell 2 (cell 7) gains `import time`, a `part_d_priors()` helper (Part D's default now reads
  from it, so the two blocks report the same rows and Part D's output is byte-identical), and the
  block **REALIZABILITY: HOW MUCH OF θ_u\* THE CRITERION NEEDS**, placed after Part D and called
  from RUN as `realizability = realizability_report(evaluation_network)`. Four new functions:
  `criterion_for_some` (Part C's two conditions as one record; takes an integrated belief so the
  run and the table are scored by the same code), `criterion_threshold` (bisection on the ray
  0 → θ\*, plus a 200-point check that the conjunction then holds along the whole ray; None where
  it fails at θ\*), `theta_u_gradient_at_equilibrium` (Eq. 20's gradient at the closed-form
  equilibrium, which is what makes the survey affordable), `updates_to_criterion`. The block ends
  with the end-to-end run: **1 integrated update of Eq. (20) then Eqs. (18)-(19) integrated at the
  θ_u it reaches, nothing in closed form.** Block runtime about 2 s.
  **Code Cell 4 (cell 11) too:** the sweep now records `theta_crit`, `crit_rate`, `crit_holds`,
  `crit_updates` per cell (about 3.5 s for the 121 cells) and `plane_summary` prints them under
  Part C's conjunction, so Text cell 6's claim about the 33 cells has a printed source rather than
  a recorded script (this one is not an F27 gap).
- [x] T8.2 Record the measured numbers in §4 as a finding, and reconcile them with F28 and A10(ii).
  **Closed 2026-09-12:** recorded as **F29**, which supersedes F28's pessimistic half and A10(ii)
  as written; A10(ii) and (iii) rewritten against it, A11 added.
- [x] T8.3 Re-execute main.ipynb; record errors, figures, checks, runtime.
  **Closed 2026-09-12:** `runnb.py` own line: **RUNNER OK, error outputs 0, figures 6, runtime
  250 s** (was 245 s). Specification checks **14/14**. Diff of the executed outputs against
  `backups/2026-09-12/main.ipynb`: cell 7 **+31 lines, no deletions or changes**; cell 11 **+5
  lines, no deletions or changes**; cells 5 and 9 byte-identical. So nothing already reported
  moved.


##### T9. Prose: realizability (OPEN, the prose pass has not started)

The work A10 specifies, kept as a task so it is not lost inside §5. Nothing here is done.

- [x] T9.1 A10(i)–(iv) at the sites A10 lists: Text cell 3 §8.3 and §8.6; Text cell 4 *Integration
  cost and conditioning* (the main site); Text cell 4 Part D, one sentence on which rows are
  integrated; Text cell 6 *Method*; Appendix E E.2.
- [x] T9.2 A11's cost-plausibility sentence and the outline cross-reference. Two or three sentences
  in main.ipynb at most: the alternative representation level is not implemented here, so the
  discussion belongs to the outline. **The pointer stays bare**: no file name, no section numbers,
  since the outline is not finalized (user, 2026-09-12).
- [x] T9.3 State the conjunction's threshold θ_u alongside θ\* wherever Part C's verdict is given,
  so the reader is not left with θ\*'s cost as the cost of the implicature.
- [x] T9.4 Announce the two new printed blocks, which currently have no prose: Code Cell 2's
  realizability block (Text cell 4, after Part D, in *Integration cost and conditioning*) and Code
  Cell 4's conjunction-threshold lines (Text cell 6, where the 33 cells are discussed). Both print
  under headings no markdown cell mentions.
- [x] T9.5 Check whether Text cell 4's "the evaluation has four parts" needs amending. The block is
  deliberately not lettered as a Part E, so the sentence stands as written; confirm when the prose
  pass reaches it.

**T9 closed 2026-09-12, inside T10.** Every item was carried out as part of the cell-by-cell pass:
T9.1 in Text cell 3 §8.3 and §8.6, Text cell 4 *Integration cost and conditioning* and Part D, and
Text cell 6 *Method*; T9.2 in *Integration cost*, with the pointer left bare; T9.3 in Part C beside
the verdict and again in Text cell 6's conjunction section; T9.4 by announcing the realizability
block in *Integration cost* and the threshold lines in Text cell 6; T9.5 resolved as written, since
the block is deliberately not a fifth Part and "the evaluation has four parts" still holds.


##### T11. The stopping tolerance, 1e-10 -> 1e-9 (user, 2026-09-13)

User's instruction after F34: "set the tolerance to 1e-9 and re-run both". The old value sat inside
the roundoff floor, so the stopping step was decided by noise (F34).

- [x] T11.1 `infer(derivative_tolerance=...)` default 1e-10 -> **1e-9** in main Code Cell 1 and in
  appendix_E Code Cell E1, each with the argument for the choice written into the docstring: the
  floor runs about 8e-11 to 1.6e-10, a tolerance inside it is crossed by roundoff, and at 1e-9 the
  test fires while the derivative is still decaying. E1's note adds why it matters there in
  particular (its gradient is ⟨ε_S, r⟩ against main's Σ_j φ_u,j⟨ε_S,b_j⟩).
- [x] T11.2 Verify reproducibility. **Step counts are now invariant** under relative perturbations of
  θ_u from 1e-16 to 1e-9 (39,035 at every one, against 42,550 / 42,629 / 42,765 / 42,544 / 42,624 /
  42,567 / 42,608 before), and main and Appendix E agree **exactly** at their own learned θ_u
  (39,035 each; the θ_u they reach still differ, now by 3e-15).
- [x] T11.3 Re-execute both. main.ipynb **RUNNER OK, 0 errors, 6 figures, 223 s** (was 254 s),
  **14/14**; appendix_E recorded in T11.5.
- [x] T11.4 Update every number the change moved, in the cells' own comments and in the prose:
  - an inference is about **180 λ_max(H)** steps, not 200; the feasibility cap is about **7 s**;
  - the demonstration is **148,081–148,104** steps, not 163,037–163,138 (**9% cheaper**);
  - the realizability run is **39,035** steps, not 42,551; the θ\* projection **4.28e8**, not 4.66e8;
  - agreement with Eqs. (15)-(16) is now **9.98e-10** (Part A), **1.0e-9 / 9.9e-10** (Part D),
    **9.95e-10** (the plane), **1e-09** (the realizability run), against ~1e-10 before;
  - Text cell 4 carries a paragraph saying where the integration is stopped and why, and that the
    first choice was wrong; Text cell 3 §8.6 and Text cell 6 *Method* quote the new figure.
- [x] T11.5 Re-execute appendix_E after the last mirror, and record the E3 tally.
  **Closed 2026-09-13:** **RUNNER OK, 0 errors, 3 figures, 562 s** (was 613 s), E2 **18/18**, E3
  **PASS**: 202 lines recorded, 201 identical, 0 deleted, 1 changed (the pass count), 4 inserted.
  E2's source differs from main's Code Cell 2 only by its header and the relay insertions.
  **Note on the `cost:` exclusion, now that step counts are reproducible:** it is still needed, but
  only for the wall clock. The step counts that function as a claim are compared untagged, in Part
  B's demonstration table (148,081 / 148,104, identical in both notebooks), so E3 would still catch a
  genuine divergence between the two implementations.


##### T10. The prose pass itself (started 2026-09-12)

Worked cell by cell against §5. Every item is the §5 list; this block records only what was done and
anything §5 got wrong. Markdown only: no code cell is touched, so no re-execution is needed, but the
equation numbering (1)–(41) and the anchor ids must survive every edit.

- [x] T10.1 Text cell 3 (cell 4): A1, A2, A3, A10(iv), A11 clause, 5.B's §8.5 site.
  **Closed 2026-09-12.** Commitments **6** (θ_u learned, with the full enumeration of what θ\* depends
  on, and the θ_u(0) = 0 start) and **7** (the timescale commitment) added to the opening list. Inventory:
  θ_u row now "learned, θ_u\* of Eq. (B2), per configuration"; τ row carries the bound. Eq. (20)'s
  ordering restated in place, **no new equation number** (41 tags, all unique, 1–41 intact after the
  pass). New paragraph under Eq. (20), *Where the flow starts, and what the network is there*: the
  tempered control, explicitly not q_lit, the nonzero gradient at 0 tied to §3's μ_u ≠ 0, and the
  opposite-sign roots. **§8.3 rewritten**: the characteristic equation τ_ε τ_φ s² + τ_φ s + λ = 0, the
  bound τ_ε ≤ τ_φ/(4λ_max(H)) and dt = τ_ε/2 as unnumbered displays, the s = −1/τ_ε root, the θ_u²
  growth, Eq. (28) as H's diagonal entry (809.69 vs 810.69), then *What the commitment secures, and
  what it asserts* (A10(iv) + A11's clause: monotone F not convergence; 1e3 and 1e8 separations; the
  conditional). §8.5 gains the start-at-0 and the not-integrated-to-θ\* paragraph (A6).
- [x] T10.2 Text cell 4 (cell 6): A4, A5, A6, A10, A11, and 5.B's twenty-odd sites.
  **Closed 2026-09-12.** Part A: the three learned-parameter checks named (bisection 4.6e-14, interior
  maximum +0.2398, Eq. 20 ascending from 0), the per-unit-time relaxation rate explained (F18), tails
  1.7e-3 / 3.3e-6 / 1.1e-2. The "everything is reported at θ_u = 1" paragraph is replaced by
  "everything is reported at the learned θ_u\*", with `theta_u_dependence` labelled a control and the
  ±θ gap numbers (0.0483/0.0902 at 1, 0.0041/0.0083 at θ\*). Part B: the per-Λ θ\* series and the
  closed-form reading above Λ = 32. Part C: the control paragraph gains "and it is where learning
  starts"; the elicited-prior paragraph is rewritten to +0.0008 with the −0.0167 utility part; the
  delta-like prior now **meets both conditions** and the band is 33 cells; Eq. (24)'s check is
  −0.5217 against its own θ\* = +1407.77; the Λ = 512 Gaussian control is +0.0071 at θ\* = +1580.81.
  Part D: leak 1.1e-74, spreads 0.0057 / 0.0003, the ℓ₀-invariance restated as holding **at a shared
  θ_u** (3.6e-14) and no longer across rows (up to 0.058 at each prior's own θ\*), which rows are
  integrated, the five shifts, the table (with a θ\* column), the verdict paragraph, the
  tempering/utility split now printed, and the spike paragraph rewritten from figure 2 (the rise is
  q_lit's; the full network turns down at the edge). *Integration cost and conditioning* rewritten in
  full per A5 + A10 + A11, including the realizability block's announcement and the bare outline
  pointer.
  **Deviation from §5, recorded:** 5.B said the learned contrasts "differ by 0.026 across priors";
  measured here as **0.058** (max over the all−some and no−some contrasts, five priors at Λ = 8). The
  prose carries the measured value. See F30.
- [x] T10.3 Text cell 5 (cell 8): D3's second reading, A8, 5.C labels.
  **Closed 2026-09-12.** Part B's preamble now states that θ_u = 1 is a **control**, why holding it is
  the point (θ\* is itself a function of μ_u, so a learned table mixes the two paths), that the
  invariance holds at any fixed θ_u, and that every table is reported twice. Eq. (33) keeps its
  +1/3 B and gains the learned coefficient −0.0351 B, a tenth the size and opposite in sign. The
  qualifier paragraph now cites 3.19e-2 against 3.6e-15. §1's "what it does not settle" gains the
  learned ranges (+0.0008 to +0.0009; −0.4514 to −0.4641) and the reading that the spread collapses.
  Tilt/width gain the learned reversal and A8's invisibility of sign (relative gap 0.0). The scale
  block keeps 21× as the control's and adds the learned field norm 40.2167, 1.33×. The midpoint
  identity is labelled a control and stated as not posable under learning (no θ\* at μ_u = 0), with
  the symmetry reported instead. The six-setting table is labelled the control and followed by the
  learned reading (θ\* from −35.993 to +127.940; E[s] under *some* 0.5671 to 0.5692 against 0.5373 to
  0.5523). §4's premise 1 and §6's opening now name the control.
- [x] T10.4 Text cell 6 (cell 10): every count, floor, band and override column, plus A10's *Method*.
  **Closed 2026-09-12.** Opening: each cell carries its own θ\*, −557.67 to +12228.42, negative at
  (1,2), (1,4), (2,2). Grid caveat: 0.0057 → 0.0012 → 0.0003 and the 0.980 ceiling. The μ_u paragraph
  is **inverted** and now has a printed source (new `mu_u_sensitivity` block in Code Cell 4): at fixed
  θ_u = 1, (1,8) moves E[s] 0.5774–0.7191 and Δ_some +0.0422–+0.2457, and (16,128) crosses zero
  (−0.1473 to +0.0029); learned, the same range moves E[s] by 0.0026 and 0.0002 with Δ_some +0.0278
  to +0.0305 and −0.2033 to −0.2003, no sign change. Eq. (37)'s split 59 and 53; delta cell −0.5217.
  Differential scale: utility median 0.0405, max 1.1884; sign agreement 104/84; the Δ_no ≤ 0.1539
  claim replaced by the override diagonal, where Δ_no reaches 1.0000. Override threshold: the learned
  column 1.9890/2.9334/4.3102, +36–45%, θ\* at the threshold 13378–14946, and the μ_u check at
  learned θ\* (1.9890 for all five). *Method* rewritten per A10: 2 of 121 integrable at θ\*, both
  re-run, 9.90e-11, and the criterion's own θ_u is integrable everywhere it holds. Plane counts:
  94 negative (+10 saturated), 72, 62, −1.2470 at (64,256), +0.0656 at (1,64), raw *some* 74 and
  −0.9466; 17 positive at α ≤ 4; 37 reaching α = 64; 32 flat cells, 30 with Λ ≤ α. Conjunction:
  59 and **33**, both floors restated, band (1,512)–(128,2048), the delta-like row **inside** it,
  and the (64,2048) verification claim (not integrable, θ\* = 5531) replaced by the threshold result.
  F7's override diagonal added with measured values (+0.8348, +0.9996, +1.0000 ×3 at Λ = 4α) and the
  leak map's floors.
  **Correction to §5:** 5.B listed the override diagonal as five cells all at shift(no) = +1; measured,
  (32,128) is +0.8348 and (64,256) is +0.9996. The prose carries the measured values.
- [x] T10.5 Appendices A–D (cells 12–15): A3 in A; A1, A2, A6 in B; F25 and the learned values in C;
  the learned norms in D.
  **Closed 2026-09-12.** A: the ordering at line 67 now carries the bound. B: a new paragraph
  enumerating what θ\* is a function of (A1), and, at the old "reaches it from any τ_θ started on the
  same side of zero", three new paragraphs (A2, A6) that are now the main site: **why zero** (it lies
  between the roots, so ascent from it reaches θ\* whatever the sign, and +1 does not), the exact
  gradient there (⟨μ_u, Σc_y⟩/(2|Y|) = −40.9119/6 = −6.8187, derived rather than quoted), the
  **tempered control** and its distinctness from q_lit, and what the flow shows against what the
  closed form supplies (−7.567 after 60 updates, gradient −0.627; bisection gap 4.6e-14). C: F25
  fixed at the definition, κ_y = ΛBᵀWχ_y with the table declared **per unit Λ** and Code Cell 3's
  ±9.11909 reconciled as 8×; §6's table replaced by the learned values (0.0000/4.0000/0.2534 and
  0.6793/8.5464/0.7818 at θ\* = +26.774, positive where m = 2's is negative); (C3) now measured over
  {0,1,−1,5,θ\*}; Δ_y +0.0604/−0.0473 against q_lit and +0.0429/+0.2715 against the control. D: the
  learned norms 22.47/15.76/22.47 and 8.88/3.18/8.88, with the θ_u = 1 values kept as the control.
  **Deviation from §5, recorded as F31:** 5.B's "m = 2 comparison is 3.445, or 3.712 with θ\*" is not
  reproducible; measured, the all−some contrast's spread over {0,1,−1,5} is **3.87** in the
  quadrature norm (4.21 with θ\*) and **1.72** in max-abs (1.86 with θ\*). The prose carries 3.87 and
  4.21 and names the norm.
- [x] T10.6 Appendix E: main.ipynb has no Appendix E cell; the markdown lives in appendix_E.ipynb, so
  F26's rewrite is applied there (E.1, E.2, E.3).
  **Closed 2026-09-12.** E.1: the "τ_r ≲ θ_u⁻², eighty times faster" passage replaced by the measured
  result (stable at every τ_r tested up to 1e4 τ_ε; largest stable ratio 1.0000 at all four θ_u),
  Eq. (E6) restated as τ_r ≤ τ_ε ≤ τ_φ/(4λ_max(H)) ≪ τ_φ ≪ τ_θ, the θ⁻² scaling attributed to
  commitment 7, the per-prior bounds listed, and the old boundary kept as a **control** at τ_ε = 0.1
  (1.0257, 1.0125, 1.0063, 1.0016) with the monotonicity cost (0 / 6 / 58 decreasing steps).
  E.2: the empirical prediction restated as a non-monotone transient rather than ringing. E.3: the
  ordering row rewritten; 17/17 → 18/18.
  **Unplanned code work this forced (§5 did not anticipate it):** E3 compares appendix E's Code Cell
  E2 output against main's Code Cell 2 line by line, so main's new blocks made it **FAIL** (150
  identical, 43 deleted). Code Cell E2 has been re-mirrored from main's cell verbatim (`mirrorE2.py`
  lifts the realizability block, `part_d_priors`, the tempering/utility split and the spike block out
  of main's source rather than retyping them), leaving E2 different from main's cell only by its
  header and the relay insertions. Re-executed; tally recorded in T10.7.
- [x] T10.7 Final sweep: equation numbers unchanged, anchors intact, no "θ_u = 1" left unlabelled,
  every number in the prose matched against the executed outputs.
  **Closed 2026-09-12.**
  - **Equation numbers:** 41 numbered tags, each exactly once, 1–41 complete; lettered tags A1–A6,
    B1–B4, C1–C3, D1–D4 unchanged. D4's bound and §8.3's characteristic equation are **unnumbered
    displays**, as A3 required. No anchor id was touched.
  - **θ_u = 1:** every surviving mention is inside a labelled control (Text cell 5 Part B's preamble
    and its tables, Text cell 6's override columns, Appendix C §6 and D §1 comparisons).
  - **Numbers:** 149 quoted values checked programmatically against the executed outputs
    (`verify.py`). All are printed, except: q_lit = 0.0504 under the flat prior (arithmetic from two
    printed values, 0.0799 − 0.0295); Appendix C §6's and Appendix D §1's values and Appendix B's
    −40.9119, which are script-sourced by the T5.1 decision. Four values that were audit-only when
    the pass began are now printed (see §6): the tempering/utility split, the spike modes, the
    ℓ₀-invariance pair and the Λ = 512 Gaussian control, plus Code Cell 4's μ_u sensitivity, override
    diagonal and grid ceiling.
  - **Machine-dependent numbers removed from the prose.** Wall-clock seconds drift between runs
    (5.9 h / 6.2 h, 1.93 s / 2.05 s), so Text cell 4 now quotes step counts and says "hours" and "a
    couple of seconds"; the cell's own cost lines carry the seconds.
  - **Executions.** main.ipynb: **RUNNER OK, 0 errors, 6 figures, 252 s, 14/14 checks.**
    appendix_E.ipynb: **RUNNER OK, 0 errors, 3 figures, 639 s, E2 18/18, E3 PASS** (202 lines
    recorded, 201 identical, 0 deleted, 1 changed, 4 inserted).
  - **New in this pass, recorded:** cost lines. Code Cell 2's realizability run now tags its wall
    clock and step counts `cost:`, and E3 drops those lines from the comparison, because the relay
    reaches the same fixed point along a slightly different path (42,551 steps in main, 42,637 in the
    appendix) and a strict line diff would otherwise fail on a difference that is not a quantity.

---


#### 4. Findings and issues log

Pre-populated from the audit (2026-09-11). New entries are appended during T0–T7; T8's are appended
2026-09-12.

- **F1** OPEN-1 (above): from θ_u(0) = +1 the flow misses θ\* wherever θ\* < 0. Resolved
  2026-09-11 first as (a) +1, then (b) ±1 on θ\*'s side, finally (c) θ_u(0) = 0, which reaches θ\* in
  all 145 configurations tested.
- **F2** The Sec. 8.2 F-monotone check fails at θ\* under τ_ε = 0.1 (min step −18.3). It is
  physical: −4.6 at dt/4, over 1,605 decreasing steps instead of 400. It is cured by τ_ε = 1e-4.
  This is the origin of D4.
- **F3** `infer`'s guard rejects dt = 0.02 at θ\* (bound 0.0025), and `max_steps` = 20000 is too
  short (~37k needed at τ_ε = 0.1). `learn_theta_u` threw "fast subsystem did not equilibrate"
  inside Part A.
- **F4** Integration is infeasible under the flat (θ\* = 5950.6) and delta-like (θ\* = 1407.8) priors
  and at most plane cells. Under D4 it gets costlier still, since τ_ε scales as θ⁻².
- **F5** Two figure captions in Code Cell 2 were already wrong (T2.8).
- **F6** At θ\*, Beta(1,3) gives E[s | all] 0.334 < E[s | some] 0.361, so the scale inverts.
- **F7** At θ\*, the plane's Λ = 4α diagonal (α = 32…512) flips from entry-held (leak 0.000) to
  overridden (leak 0.835–1.000).
- **F8** At θ\*, the utility level's own contribution to Δ_some is negative under all five Part D
  priors. The positive shifts are tempering alone.
- **F9** Part C's "θ_u\* delivers −0.5222" under the delta-like prior was the **Gaussian** θ\*
  carried over. Its own θ\* gives −0.5217.
- **F10** Text cell 6's geography numbers (95, 65, 50, 82, 26, 39, 30/28, 74, 43, 109, 78, 55, 22,
  the floors) and Appendix C §6 / Appendix D numbers are printed by no cell. They were computed off
  notebook. The audit script reproduces them exactly at θ_u = 1.
- **F12** §2's first list of configurations with θ\* < 0 was incomplete. Beyond the Gaussian,
  Beta(1,3) and plane cells (1, 2), (1, 4), (2, 2), θ\* < 0 also holds for Λ = 1…16 of the Λ sweep,
  μ_u = [0,1], [1,2] and [2,1], every K of the ladder, and all four smooth masks: 21 of 145 in all.
  These are the Gaussian-based evaluations. Under reading (c) none of them is missed; the count
  matters for the prose explaining why +1 is not the start.
- **F13** The θ_u = 0 network is the **tempered** control, φ_S = ½(ℓ₀−φ_L), and not q_lit, which
  also needs σ_S → ∞ (user correction, checked in `qlit_check.py`). My earlier answer called the start
  "the network the notebook presents as the control", which blurred the two. Any existing prose or
  comment that says "the θ_u = 0 control" where q_lit is meant, or vice versa, is a prose item (5.B).
  T2.8's figure captions are an instance already known.
- **F14 (during T1.3) D4 has an exact form, and it is a factor of 4.** Eliminating the error units
  from Eqs. (18)–(19) gives, for each eigenvalue λ of the state Hessian H = −∇²F (in the quadrature
  metric), the pair of system eigenvalues s solving τ_ε τ_φ s² + τ_φ s + λ = 0, plus s = −1/τ_ε with
  multiplicity K. Checked: every predicted s is an eigenvalue of the full 307-dimensional system, to
  σ_min(A − sI)/‖A‖ ≤ 1.3e-18 (`d4crit2.py`). So **no mode oscillates iff τ_ε ≤ τ_φ/(4 λ_max(H))**.
  λ_max(H) is 810.69 at the Gaussian θ\*, one above Eq. (28)'s 809.69; Eq. (28) is H's diagonal φ_u
  entry, not its top eigenvalue.
  - **Empirical.** With τ_ε = τ_φ/(k λ), the F-monotone threshold measured by Euler (`d4k.py`,
    `d4crit.py`) rises with |θ| toward 4: k ∈ (0.5, 1] at θ = 14.5, (1.75, 2] at 28.44, (2, 4] at 55,
    and k = 3 fails at θ = 200. At k = 4, F is monotone at every θ tested (5 to 200, dt = τ_ε/2 and
    τ_ε/4). The decreasing steps sit in the opening transient, t ≈ 2τ_ε. Starting the error units at
    their residuals instead of silent makes them worse, not better (`d4init.py`), so the effect is lag,
    not initialization.
  - **Consequence.** The ratio T1.3 asked for is 4, derived rather than fitted: critical damping of
    the stiffest mode. A fixed ratio smaller than 4 is tuned to a range of θ and fails beyond it.
  - **Side fact.** At θ_u = 1, λ_max(H) = 3, so the old default τ_ε = 0.1 exceeded 1/12 and the stiff
    mode was mildly oscillatory there too. F stayed monotone only because k = 0.83 is above that θ's
    threshold.
  - **Prose.** D4 is stated as τ_ε ≤ τ_φ/(4 λ_max(H)), with "≪" replaced by the critical-damping factor.
- **F15 (during T1.3/T1.4) The θ_u flow from 0 cannot be integrated to θ\*.** F̃ flattens toward its
  asymptote at large |θ|. The discrete Eq. (20) map (one update per settled fast subsystem, step
  (τ_φ/τ_θ) dF̃/dθ) gives θ ≈ −6.0 after 25 and −7.2 after 50 updates at τ_θ = 20 (θ\* = −28.44), and
  is not within 0.1% of θ\* after 5,000 (`thmap.py`). The same holds at τ_θ = 5 and 2, and for
  Beta(1,3) and Beta(3,1). So the dynamics verify direction, monotone F̃ and a shrinking gradient
  only. Arrival at θ\* rests on the closed form and the monotone rise (145/145), i.e. on D1/D5. The
  prose must not say the flow is run to θ\*.
- **F16 (T1.3) `infer` reported `steps` as `len(history)`**, which is 0 whenever
  `record_history=False`. Pre-existing and harmless so far, since every caller that printed steps
  recorded history. Fixed: `steps` is now the count of steps taken.
- **F17 (T1.1) The bisection `theta_u_stationary_point` is accurate only to ~4e-8 at |θ\*| > 6000.**
  The closed form is exact there (it equals a 50-digit root of the same coefficients). T2.1's
  independent cross-check must therefore use a tolerance that scales with |θ\*|, or run only where
  |θ\*| is moderate. The Gaussian, where the check runs, agrees to 4e-14.
- **F18 (T2.3) The Sec. 8.1(iii) relaxation check reached the roundoff floor under D4.** It took the
  second half of the max-derivative trace, whose end sits at the 1e-10 tolerance. Under D4, roundoff in
  ε̇ is amplified by 1/τ_ε ≈ 3,200 at θ\*, and the local rate scatters by ~1e-3 below ~1e-8
  (`tail.py`). Rates per unit time came out 1.000378 / 0.999922 / 1.000379, a FAIL at spread 4.6e-4.
  Fixed: window chosen by value (1e3 to 1e6 times the tolerance) and a least-squares slope, rate per
  unit time rather than per step (a per-step factor at dt = 1.5e-4 is ~1 − 1.5e-4, which a 1e-6
  tolerance cannot test). Rates now 1.000231 for all three, spread 7.7e-7 at θ\*, 2.4e-10 at
  θ_u = 1 (`tail2.py`); tolerance set to 1e-5 relative. The prose describing the check (Text cell 4
  Part A) must follow: "contraction per step" becomes "rate per unit time".
- **F19 (T2.4) The implicature probe's verdict tested only the first condition.** It printed "the
  criterion is met / NOT met" from Δ_some < 0 alone, while Text cell 4 Part C defines the criterion as
  the conjunction. At θ_u = 1 and at the Gaussian θ\* the two agree (the first condition fails), so no
  stored conclusion was wrong. Fixed: both conditions and the conjunction are printed.
- **F20 (T2.4) Wording in the probe attributed the shift to "the utility level".** The shift of
  Eq. (37) is against q_lit, and so includes the tempering; Text cell 6 says Δ is not a measure of the
  utility level. Reworded to "the settled belief holds … more/less all-region q-mass than q_lit".
- **F21 (T2.8) Figure 3's suptitle was clipped at both edges** (one long line). Now two lines.
- **F22 (T3.4) Under learning, the sign of μ_u is invisible, exactly.** Reversing μ_u flips the outer
  coefficients of Eq. (B2) and not the middle one, so θ\*(−μ_u) = −θ\*(μ_u). With the symmetry
  φ_S\*(θ, μ) = φ_S\*(−θ, −μ), every read-out is then identical. Measured: relative gap 0.0 and E[s]
  gap 0.0 over the eight signed settings. Learned E[s] is also nearly flat in |μ_u| (0.2718–0.2759
  under *no*). For the prose: Text cell 5's reading of the tilt and width directions (Eq. 35,
  lines 143–149, 186–187) holds at fixed θ_u only, and the learned-θ statement is "μ_u's sign carries
  nothing". This agrees with Text cell 6's μ_u-sensitivity paragraph inverting (5.B).
- **F23 (T4.3) `override_threshold`'s "θ_u\*" column used the Gaussian's θ\* on Beta(1024, 1).**
  It called `theta_u_stationary_point(net)` on the evaluation network (θ\* = −28.4375) and applied
  that value to a different prior, which is F9's mistake again. Text cell 6's "36–45% at
  θ_u\* = −28.4375" is therefore a fixed-θ control mislabelled as learned. Replaced by the learned
  column. The learned range happens to read the same, 36–45%, because the effect saturates in
  |θ_u| and both θ values are past saturation. The prose must relabel it, not renumber it.
- **F24 (T4.4) Plane sign counts are roundoff-sensitive at learned θ\*.** The α = 1024 row is
  saturated (the prior overrides the entry), and its differentials are ±2e-16 up to 4e-13. Both
  the audit and the first run counted their signs. So §6's "97 negative" and "18 positive plus
  saturated (1024, 128)" were roundoff. Also the first-condition floor at α = 1024 ("512", via a
  −6.7e-16 shift) is an artefact. With a 1e-12 zero band the robust values are: differential
  negative 94, positive 17, saturated 10; raw shift negative 74; opposite signs 53; agreement 104 / 84;
  first floor at α = 1024 = 2048 (only Λ = 2048 is resolved). These **supersede §6** for T7.4.
  Unaffected: 72 / 62, the extremes, 32 (30), 59, 33, the band, the delta row, the other floors.
  At θ_u = 1 (the stored Text cell 6 numbers) no cell was saturated (95 + 26 = 121).
- **F25 (T5.1, pre-existing, not caused by this change) Appendix C §6 quotes two values inconsistently
  with the code.** (i) "κ_some = κ_all = −1.13989" is the projection of χ_y, while κ is defined as the
  projection of φ_L = Λχ_y (Code Cell 3 Part A prints −9.11909 = 8 × −1.13989). Either the text
  says χ or the value is −9.11909. (ii) The *no* vs *all* row reads 6.0790 / 5.5200, where the
  current code gives 6.0794 / 5.5197 at θ_u = 1, most likely from an earlier revision. Both go on the
  prose list. The rest of §6's θ_u = 1 values reproduce exactly. **Widened during §5:** the per-unit-Λ
  κ is used throughout Appendix C (lines 38, 79–84, 131, 171), not only in §6, while line 18 defines
  κ on φ_L.
- **F26 (T6.4) Under D4 the relay adds no stability requirement of its own; Appendix E's "the relay
  must be fast, tightening as θ_u⁻²" came from τ_ε = 0.1.** Two lags are stable at any gain and three
  are not. With τ_ε = 0.1 the error lag was the third, so the relay had to be faster than ~θ⁻²
  (80× faster than τ_ε at the Gaussian). At D4's τ_ε the loop is effectively two lags: the spectrum
  is stable for every τ_relay tested (to 10⁴ τ_ε), and the largest stable τ_relay below τ_ε is τ_ε
  itself. The ordering τ_r ≤ τ_ε survives for a different reason: a relay slower than the error units
  makes F non-monotone (6 decreasing steps at 2τ_ε, 58 at 10τ_ε), exactly as slow error units do.
  τ_r therefore inherits θ⁻² from τ_ε rather than carrying its own. Also: at τ_r = τ_ε/10 the
  settling test fails on roundoff amplified by 1/τ_r, though the state is at the fixed point.
  **Prose:** Appendix E E.1 (lines 85–87, "τ_r < 1.25e-3, eighty times faster") and E.2 (line 40, "the
  relay must be fast") must be rewritten around this, and §0 of appendix E if it states the
  cost. This supersedes the E-relay entries in §6 and 5.B.
- **F27 (T7.4) Some numbers Text cell 4 Part D and Text cell 6 quote are still printed by no cell.**
  These are the tempering and utility parts of Δ_some per prior (§6: −0.0167 … and +0.0175 …), the
  spike modes and densities under *some* for flat and Beta(3,1), the φ_S-contrast deviation across
  priors (0.026), and the μ_u-sensitivity rows at (1, 8) and (16, 128). F10 was fixed for the plane
  (T4.4) but not for these, because no task asked for them. For the Gaussian, both parts can be
  derived from printed columns (+0.0175 = 0.0191 − 0.0016; −0.0167 = +0.0008 − 0.0175). **Open
  suggestion, not done:** add tempering and utility columns to `base_prior_sweep`, which would make
  F8's "negative under all five" printed rather than quoted. It needs a re-execution (~15 min for both
  notebooks).
- **F28 (2026-09-12, answering the user's question about F15 and F4) The verdicts do not depend on
  reaching θ\*, and at the θ_u a feasible run reaches they can be integrated.** Measured with the
  closed-form Eq. (20) map from θ_u(0) = 0 at τ_θ = 20 (`reach15_4.py`, `reach_feas60.py`).
  - **Part D at the reachable θ_u** (θ after 25 and 60 updates; Δ_some and q_H there against θ\*):

    | prior | θ\* | θ@25 | θ@60 | Δ_some @60 | q_H @60 | Δ_some at θ\* | q_H at θ\* | verdict |
    |---|---|---|---|---|---|---|---|---|
    | Gaussian | −28.44 | −6.06 | −7.57 | +0.0009 | 0.0025 | +0.0008 | 0.0025 | second only, both ways |
    | flat | +5950.6 | +4.02 | +5.58 | +0.0397 | 0.0901 | +0.0295 | 0.0799 | second only, both ways |
    | Beta(1,3) | −14.51 | −5.15 | −6.37 | +0.0004 | 0.0005 | +0.0004 | 0.0005 | second only, both ways |
    | Beta(3,1) | +55.01 | +6.22 | +7.81 | +0.0513 | 0.1880 | +0.0421 | 0.1788 | second only, both ways |
    | delta | +1407.8 | +45.09 | +55.15 | −0.5212 | 0.4357 | −0.5217 | 0.4351 | **both, already at 25 updates** |

  - **Plane:** the set of cells meeting both conditions at the 60-update endpoint is **identical** to the
    set at θ\*, the same 33 cells. The effects saturate in |θ_u| long before θ\*.
  - **Cost.** At θ\*: delta and (64, 512) 5.2 h per inference, (128, 2048) 75 h, (8, 64) 327 s. At the
    60-update endpoint the same configurations cost **22 s to 100 s** (delta 29 s, (8, 64) 22 s,
    (16, 128) 27 s, (1, 512) 35 s, (128, 2048) 100 s). None falls under FEASIBLE_STIFFNESS = 1e3
    (about 8 s), so none is integrated as the code now stands, but all are minutes, not hours.
  - **What is integrable as it stands:** the Gaussian and Beta(1,3) rows of Part D and 2 of 121 plane
    cells, (1, 2) and (1, 4). **None of them meets both conditions** (Δ_some +0.0104 and +0.0176,
    q_H 0.0604 and 0.0679). So every configuration where the conjunction holds is currently reported
    in closed form only. **Superseded by F29:** true of θ\* and of the 25/60-update endpoints, false
    of the criterion itself, which is met far earlier and is integrable there.
  - **Consequence for the prose (A10):** the criterion verdicts rest on the closed form, but they are
    not an artefact of an unreachable θ\*: a partially learned network gives the same verdicts, and the
    dynamics could be shown there at about 30 s per inference. **Superseded by F29:** the dynamics
    are now shown, at 1.9 s, and the notebook does it.
- **F29 (2026-09-12, T8) The conjunction is met at a |θ_u| of a few units, and is demonstrated in
  the dynamics with nothing in closed form.** The question F28 did not ask was how much of θ\* the
  criterion needs. Very little, and that changes what the realizability paragraph has to concede.
  Measured by the new block (printed in the executed notebook, so not an F27 gap).
  - **Threshold.** The least |θ_u| on the ray 0 → θ\* at which both conditions hold is **2.126** for
    the delta-like prior (λ_max(H) = 6.5 there, separation 4λ = 26), against θ\* = 1407.8 with
    λ_max(H) = 1.98e6. Of the five Part D priors, the delta-like row is the only one with a threshold
    at all, which is Part C's verdict restated. The conjunction holds from the threshold all the way
    to θ\* (200-point check on the ray).
  - **Plane.** Over the 33 both-condition cells: |θ_crit| from **0.100 to 4.250**, λ_max(H) there from
    **2.0 to 20.1**, so **all 33 are integrable** under FEASIBLE_STIFFNESS = 1e3, against 3.5e4 to
    3.6e7 at their θ\*. Eq. (20) from 0 passes the threshold in **at most 2 updates**, and the
    conjunction then holds to θ\* in all 33.
  - **The run.** Delta-like row, end to end, nothing in closed form: one integrated update of Eq. (20)
    (all three utterances integrated inside it, 0.03 s) takes θ_u from 0 to **13.374852**, agreeing
    with the closed-form-equilibrated update to **6.8e-14**; then Eqs. (18)-(19) at that θ_u,
    **42,551 steps, 1.95 s, 46 µs/step, λ_max(H) = 180.9, τ_ε ≤ 1.38e-3**. Off that integrated fixed
    point: **Δ_some = −0.5182 and q_H = 0.4386, both conditions met**, and max |φ_S − φ_S\*| against
    Eqs. (15)-(16) = 9.5e-11. The same inference at θ\* would be 4.66e8 steps, about **5.9 h**, at a
    separation of 7.9e6.
  - **What this settles.** Part C's verdict is now demonstrated dynamically, not only in closed form.
    What remains reported in closed form is the verdict **at θ\***, and the honest statement is that
    the expensive object is the maximizer of F̃, not the implicature. A10(ii) is rewritten accordingly.
  - **What it does not settle (user, 2026-09-12).** 1.9 s, or 0.06 s at the cheapest plane threshold,
    is still not a plausible cost for the process being modelled; what the seconds stand for is tens
    of thousands of Euler steps and a 26× to 7.9e6× separation between error and state units. That is
    the complexity issue the outline raises about a hypothesized alternative representation level, and
    it stays in the outline (A11).
- **F30 (2026-09-12, T10.2) The learned contrasts' spread across priors is 0.058, not 0.026.**
  §5.B's line for Text cell 4 lines 207-213 quoted 0.026 from the audit. Recomputed against the
  executed model (`g512.py`): the largest disagreement between two priors' φ_S contrasts, taken over
  the all−some and no−some contrasts at a common Λ = 8, is **3.55e-14 at a shared θ_u = 1** and
  **0.0575 at each prior's own θ\***. The audit's 0.026 was presumably a different contrast or a
  mean; the prose carries 0.058 with its definition stated, so it is reproducible.
- **F31 (2026-09-12, T10.5) Appendix C's m = 2 comparison figure is not reproducible as recorded.**
  §5.B carried "3.445 over {0, 1, −1, 5}, and 3.712 with θ\* included" for the spread of the
  all−some φ_S contrast at m = 2. Measured against the executed model (`appc.py`): **3.87** in the
  quadrature norm over that set and **4.21** with θ\* (the printed 9.6995 → 13.9124 series), or
  **1.72** and **1.86** in max-abs, which is the norm Appendix C's own table uses. Neither pair
  gives 3.445. The prose now states the norm alongside the number.
- **F32 (2026-09-12, T10.6) main's new blocks broke Appendix E's E3 check, which §5 did not
  anticipate.** E3 diffs Code Cell E2's output against main's Code Cell 2 output line by line, so
  adding the realizability block and the two Part D prints to main alone produced **FAIL: 150
  identical, 43 deleted**. Any future addition to main's Code Cell 2 must be mirrored into E2 in the
  same commit. E2 is now re-mirrored by lifting the blocks verbatim out of main's source, so the two
  cannot drift by retyping.
- **F33 (2026-09-12, my error) The pre-T8 backup was overwritten at the end of the session.**
  `backups/2026-09-12/` was taken before T8 and held main.ipynb and this file as they stood after T7.
  A final `cp` of the finished files into the same folder overwrote both. The snapshot is
  unrecoverable. Surviving snapshots: `backups/2026-09-11/` (before T0, i.e. before θ_u was learned
  anywhere) and `backups/2026-09-12-after-prose/` (the finished state, byte-identical to what
  `backups/2026-09-12/` now holds). A README in that folder says so. **Rule for next time: never
  copy into an existing dated backup folder; make a new one.**
- **F34 (2026-09-13, running down F32) A step count's last digits are set by the roundoff floor, not
  by the dynamics.** Chasing why main and Appendix E disagreed on the realizability run's step count
  (42,551 against 42,637) gave a more general fact about every `steps` this notebook prints.
  - **The two implementations agree exactly on the dynamics.** Settled at a *common* θ_u, main's class
    and E1's take **42,550 steps each**. They differ only because E1 forms Eq. (20)'s gradient as
    ⟨ε_S, r⟩ where main forms Σ_j φ_u,j⟨ε_S, b_j⟩: mathematically identical, different summation
    order, so the gradient at θ_u = 0 comes out 267.49704880934354 against 267.49704880934377 and the
    θ_u after one update differs by **1.07e-14**.
  - **NOTE ADDED 2026-09-21 (H12, `agent/history.md` §16): the band below is the
    floor AT THIS theta_u, not the floor.** The floor is **4.547e-13 x lambda_max(H)**, flat to four
    significant figures from theta_u = 13.4 to 61.3, and 8.2e-11 to 1.6e-10 is what that gives at
    the lambda of this run. F34's conclusion is unaffected and in fact generalized; what it
    licensed - a single fixed tolerance above the band - is what did not survive, and I3 is revised
    accordingly.
  - **That difference is amplified because the stopping test sits on a floor.** `infer` stops when
    max|derivative| < 1e-10 for 10 consecutive steps. Over the last 2,000 steps the derivative is not
    decaying: it hops between ULP-quantized values in a band of about **8.2e-11 to 1.6e-10** (observed
    step-to-step ratios of exactly 0.75, 1.5, 2.0; mean ratio 1.004), and the tolerance lies inside
    that band. Convergence is therefore declared when ten consecutive roundoff-level samples happen to
    land below 1e-10.
  - **Measured sensitivity, in main's class alone, no relay anywhere:** perturbing θ_u by a relative
    1e-16 / 1e-15 / 1e-14 / 1e-13 / 1e-12 / 1e-9 / 1e-6 gives 42,550 / 42,629 / 42,765 / 42,544 /
    42,624 / 42,567 / 42,608 steps. Non-monotone, ±0.3%, at perturbations far below anything the model
    means.
  - **What this does and does not touch.** The fixed point is unaffected: the floor is the same order
    as the agreement with Eqs. (15)-(16) already reported (9.5e-11), which is the accuracy the
    integration tops out at, and every verdict is read off the converged state. What it touches is the
    *reporting* of step counts: their leading digits are the cost, their last two or three are noise.
    The prose now quotes them to three significant figures and says so; the cells still print the exact
    integer, which is correct for the run that produced it.
- **F11** The margin of F̃(θ\*) over the asymptote is positive in every configuration tested. It is
  ~0 to four decimals under the flat prior (θ\* = 5950.6), where the maximum is extremely shallow.

---


##### 5.A New statements the decisions and findings require

- **A1. θ\* is learned, and is specific to every configuration (D1, D2).** Say that θ_u carries
  θ\*, the maximizer of F̃ by Eq. (B2). θ\* is a function of every input and hyperparameter,
  enumerated: ℓ₀, Λ, μ_u, θ_L (n), K and grid half-width, the mask sharpness, B (m), every σ, and the
  exposure ensemble. Every configuration an evaluation visits carries its own θ\*. Sites:
  - Text cell 3 commitments list (lines 3–13): add θ_u learned per configuration as a commitment.
  - Text cell 3 §2 inventory (line 71, the θ_u row): "variational (slow); learned, θ_u\* of Eq. (B2)".
  - Text cell 3 §7 under Eq. (20) (lines 347–353).
  - Text cell 3 §8.5 (lines 440–452).
  - Appendix B, where the exposure ensemble is introduced (lines 55–58).
- **A2. The start θ_u(0) = 0 and what the network is there (OPEN-1 (c), F13).** State:
  - θ_u(0) = 0 is one start shared by every configuration.
  - At θ_u = 0 the model sits at the **tempered version of the control**,
    φ_S = σ_S/(σ_L+σ_S)·(ℓ₀−φ_L) = ½(ℓ₀−φ_L). It is **not** the literal listener q_lit, which also
    needs σ_S → ∞. Do not equate the two.
  - θ_u leaves zero because the gradient there is ⟨μ_u, Σ_y c_y⟩/S ≠ 0 (printed: −6.8187). Tie this
    to Text cell 3 §3's reason μ_u ≠ 0.
  - It rises monotonically to θ\*, because the roots of Eq. (B2) have opposite signs and zero lies
    between them (145/145 configurations).
  - One sentence on why not +1: it misses θ\* in 21 of 145 configurations, the default among them (F12).

  Sites:
  - Appendix B lines 65–66, replacing "the flow reaches it from any τ_θ started on the same side of
    zero". This is the main site.
  - Text cell 3 §7 and §8.5: one sentence each, pointing to Appendix B.
  - Text cell 4 Part A's description of the Sec. 8.5 check (the check now starts from 0).
  - Text cell 4 lines 52–58 (the θ_u control paragraph): the tempered control is also the flow's start.
  - Text cell 6 line 137 ("with the utility level severed"): say that "severed" means the tempered
    control.
  - Appendix E E.3 table, mirrored.
- **A3. The timescale commitment D4, in its exact form (F14).** Eliminating the error units gives
  τ_ε τ_φ s² + τ_φ s + λ = 0 for each eigenvalue λ of H = −∇²F. No mode oscillates iff
  **τ_ε ≤ τ_φ/(4 λ_max(H))**. λ_max(H) is 810.69 at θ\*, one above Eq. (28)'s 809.69, since Eq. (28)
  is H's diagonal φ_u entry. The commitment replaces "τ_ε ≪ τ_φ" by a critical-damping bound that
  scales as θ_u⁻². Evidence to cite:
  - F2: F non-monotone at τ_ε = 0.1 (min step −18.3).
  - The measured thresholds k ∈ (0.5,1], (1.75,2], (2,4] at θ = 14.5, 28.4, 55, and failure at k = 3
    for θ = 200, rising toward 4.
  - F monotone at k = 4 for every θ tested.
  - Pre-settled error units do not help (the effect is lag, not initialization).

  Sites:
  - Text cell 3 commitments list: a new item.
  - The inventory's τ row (line 84: "τ_ε ≪ τ_φ ≪ τ_θ").
  - Eq. (20)'s ordering (line 345) and lines 351–353.
  - §8.3 (lines 404–409): give the derivation and dt = τ_ε/2.
  - Appendix A line 67 (the ordering quoted there).
  - **Numbering:** state D4 without adding a numbered equation (fold it into Eq. (20)'s ordering, or
    display it unnumbered in §8.3). A new number would shift (21)–(41).
- **A4. Closed form where integration is infeasible (D5), and the rule.** Integration is used
  where λ_max(H) ≤ 1e3, about 8 s per inference. Elsewhere the closed form is used, exact by §8.6,
  and every output says which. Which configurations integrate:
  - the Gaussian and Beta(1,3) among Part D's priors;
  - 2 of the 121 plane cells, (1, 2) and (1, 4).

  Sites:
  - Text cell 4 Part B (the Λ sweep is now closed form, since θ\* reaches 1535 at Λ = 32).
  - Text cell 4 Part D (lines 207–212).
  - Text cell 6 *Method* (lines 164–168) and its verification sentence (lines 250–253).
  - Text cell 4 *Integration cost* (A5).
- **A5. Text cell 4 *Integration cost and conditioning* (lines 342–379): rewrite in full.** The present
  text sets dt by the Euler bound at τ_ε = 0.1 and says Part A "tests the stationary point in closed
  form instead of integrating to it". Both are now false.
  - Part A integrates at θ\* under D4 (163,037–163,138 steps at dt = 1.54e-4; 7.7 s per inference, 11.5 s
    with history; check_specification 101 s; main.ipynb 245 s).
  - The flow of Eq. (20) is integrated for 25 and 60 updates from 0 and does not reach θ\* (F15).
  - Replacement table (values computed):

    | \|θ_u\| | 0 | 1 | 10 | 28.44 | 50 |
    |---|---|---|---|---|---|
    | Eq. (28) rate | 1 | 2 | 101 | 809.69 | 2501 |
    | λ_max(H) | 2 | 3 | 102.0 | 810.69 | 2502 |
    | τ_ε bound τ_φ/(4λ_max) | 0.125 | 0.0833 | 2.45e-3 | 3.08e-4 | 9.99e-5 |
    | dt = τ_ε/2 | 0.0625 | 0.0417 | 1.23e-3 | 1.54e-4 | 5.00e-5 |

  - Per prior at its own θ\*: λ_max(H) 810.7 (Gaussian), 3.54e7 (flat), 212.5 (Beta(1,3)), 3028
    (Beta(3,1)), 1.98e6 (delta); about 201 λ_max(H) steps per inference, so 1.6e5 steps for the
    Gaussian and 7e9 for the flat prior.
  - The conditioning paragraph (condition number (1+θ²)/2, 404.8 at θ\*) stands, and gains the
    corollary that conditioning now also sets τ_ε, not only dt.
  - Add the realizability discussion of A10 here: what is integrated, what is not, and the physical
    reading of the separation D4 demands.
- **A6. The flow from 0 is not integrated to θ\* (F15).** The dynamics verify direction, monotone F̃
  and a shrinking gradient (0 → −6.060 in 25 updates; 0 → −7.567 in 60, gradient −0.627, "still
  ascending"). Arrival rests on the closed form and the monotone rise. No sentence may say the flow is
  run to θ\*. Add what F28 measures: the verdicts at the reachable θ_u are the ones at θ\* (the
  delta-like prior meets both conditions after 25 updates, at θ_u = 45.09), so nothing in Part C or
  Text cell 6 depends on the flow completing. Sites: Text cell 3 §8.5; Text cell 4 lines 85–87 ("the settled θ_u of the learning
  probe" is −7.567, which the prose should name); Appendix B.
- **A7. Every retained control gets its justification (D2).** See 5.C.
- **A8. Under learning the sign of μ_u is invisible (F22), and μ_u is nearly inert.** θ\*(−μ_u) =
  −θ\*(μ_u) exactly, and every read-out is identical (printed: gap 0.0). Learned E[s] moves by at most
  0.0041 across the eight signed settings. Sites: Text cell 5 §2 (lines 143–149, 169–186); Text cell 6
  lines 50–61.
- **A9. The relay's speed requirement collapses into D4 (F26).** Appendix E; see 5.B.
- **A10. Realizability: report the closed form, and say plainly what could and could not be run.**
  The user's instruction (2026-09-12): evaluations are reported under the closed form, and the prose
  additionally raises the realizability issue. Four things to state, with the numbers.
  - **(i) What is integrated and what is not (F4).** An inference costs about 200 λ_max(H) Euler steps
    under D4, so: Gaussian 7.7 s, Beta(1,3) 2 s, Beta(3,1) 30 s, delta-like 5.2 h, flat about 4 days;
    on the plane, 2 of 121 cells. The evaluation integrates where λ_max(H) ≤ 1e3 and reads the closed
    form elsewhere, exact by §8.6 and verified against the dynamics wherever both are available
    (9.9e-11 to 1.0e-10). Correctness is not at stake; what is missing is a demonstration that the
    dynamics reach those fixed points **at large θ_u**, which is now the only thing missing: at the
    θ_u the criterion needs, they are integrated (F29).
  - **(ii) What is reported in closed form is the verdict AT θ\*, not the verdict (F29, replacing the
    earlier reading of F28).** The conjunction is met at |θ_u| = 2.126 under the delta-like prior, and
    between 0.100 and 4.250 across the 33 plane cells, where λ_max(H) is 2.0 to 20.1 and every one of
    them is integrable. Eq. (20) from θ_u(0) = 0 passes that threshold in at most two updates, and the
    conjunction holds from there to θ\*. The notebook now runs one such case end to end with nothing in
    closed form: Δ_some = −0.5182 and q_H = 0.4386 off an integrated fixed point, 42,551 steps, 1.95 s.
    So say that Part C's verdict is demonstrated in the dynamics, and that the closed form is what
    carries it to θ\*, 5.9 h away. Do not write that the verdict rests on the closed form.
  - **(iii) The verdicts do not depend on reaching θ\* (F28 + F29).** The effects saturate in |θ_u|
    (Eq. 24's limit is the same point): at the 25-update θ_u the delta-like prior already gives
    −0.5210 and 0.4358 against −0.5217 and 0.4351 at θ\* = 1407.8, and the plane's both-condition set
    is the same 33 cells at the threshold, at the 60-update endpoint and at θ\*. So nothing in Part C,
    Part D or Text cell 6 waits for the flow to arrive. What θ\* adds, at a cost of hours, is the
    maximizer of F̃, not the implicature.
  - **(iv) The timescale separation D4 demands, as a physical claim (F14 + F4).** τ_ε ≤ τ_φ/(4 λ_max(H))
    means error units about 3,000× faster than the state units at the Gaussian θ\*, about 1.2e4× at
    Beta(3,1), 8e6× at the delta-like prior and 1.4e8× at the flat prior. No neural circuit has
    separations of that order. What D4 buys is §8.2's monotone rise of F, **not** convergence: at
    τ_ε = 0.1 the system still reaches the same fixed point, with F dipping during the transient.
    So the honest statement is a conditional: either the model asserts those separations, or §8.2's
    claim weakens to convergence with a non-monotone transient at large learned θ_u. Recommend stating
    it as a limitation of the model at large θ\*, not as a numerical detail.

  All of (i)–(iii) are now printed by the notebook: Code Cell 2's realizability block (the per-prior
  threshold table and the end-to-end run) and Code Cell 4's conjunction block (the 33 cells). The
  prose reads those outputs; nothing here is quoted from a script.

  Sites: Text cell 3 §8.3 (the commitment and what it demands) and §8.6 (what the convergence does and
  does not show); Text cell 4 *Integration cost and conditioning*, which becomes the main site (A5);
  Text cell 4 Part D, one sentence saying which rows are integrated; Text cell 6 *Method* and its
  verification sentence; Appendix E E.2, where the same θ⁻² scaling is now the model's own rather than
  the relay's.

- **A11. The cost is implausible whatever its size, and that is the outline's argument, not this
  notebook's (user, 2026-09-12).** Say two things, briefly. **(a)** Seconds of settling per inference,
  whether 0.06 s at the threshold or hours at θ\*, is not a cost the process being modelled could
  plausibly pay; the figure that matters is not the wall clock but what it stands for, a settling of
  tens of thousands of steps and a timescale separation of 4 λ_max(H) between error and state units.
  **(b)** This is the complexity issue the background outline raises about a hypothesized alternative
  representation level. That level is not implemented here, so main.ipynb states the fact and defers
  rather than arguing it: two or three sentences, then a bare pointer to the background outline, with
  **no section numbers and no file name** (user, 2026-09-12: the outline is not finalized, and the
  stale copies have been moved out of the project folder). Whoever finalizes the outline supplies the
  target; until then the notebook says "see the background outline" and nothing more precise. Do not
  import the outline's argument into the notebook, and do not name the alternative level's mechanism.
  Sites: Text cell 4 *Integration cost and conditioning* (with A10); Text cell 3 §8.3 one clause;
  nowhere else.


- **T1.2:** `theta_u_initial = 0.0`.

- **T1.4:** `learn_theta_u` starts at θ_u = 0. No sign rule is needed. The only precondition is
  Appendix B's non-degeneracy ⟨μ_u, Σ_y c_y⟩ ≠ 0, which T1.1 already raises on. At θ_u = 0 the update
  is ⟨μ_u, Σ_y c_y⟩-driven and nonzero, so θ_u leaves zero at the first step, toward θ\*. D4's τ_ε
  and dt are recomputed as θ_u grows, since the stiff rate goes as 1 + θ_u².

- **T2.3c:** the Sec. 8.5 learning check starts from 0, not from θ\* where it passes vacuously
  today. It asserts approach to θ\* and monotone F̃. The `copysign` start in `check_specification`
  (Code Cell 2, line ~283) is removed.

- **T2.5:** `theta_u_learning_probe` drops its sign rule (`ascent_at_zero`, `copysign`, Code Cell 2
  lines ~485–494) and starts at 0. It reports the endpoint next to the closed-form θ\*, and prints the
  first-step gradient, which is what moves θ_u off zero.

- **T6.2:** Appendix E mirrors all of this (E3.txt lines ~378 and ~589).

- **F25 (pre-existing):** Appendix C defines κ_y = BᵀWφ_{L,y} (line 18) but tabulates it per unit Λ
  throughout (lines 38, 79–84, 131, 171: ±1.13989, ±0.72098, 0.72097). Code Cell 3 prints
  ±9.11909 = 8 × 1.13989. Either define κ on χ_y in Appendix C or scale the values. Also, the *no*
  vs *all* row (6.0790 / 5.5200) differs from the current code at θ_u = 1 (6.0794 / 5.5197).

**Appendix D**

*Full original:* `git show c137f8d:procedure_records/theta_u_learned_reach.md`

---

<a id="r4" name="r4"></a>

## 4. D9: q as a comparison read-out, and the delta read-out reported

*Was* `procedure_records/d9_delta_readout.md`

**Opened** 2026-09-13 16:59 · **Closed** 2026-09-13 19:44 · 3 commits

**Settled** D9 (resolved), A16, B7

**Opened by**

> Here is my take on D9:
>
> 1. we have constructed the read-out q mainly to find a parallel interpretation to the RSA
> literature. Nevertheless, the framework that our model is built upon is quite different from the
> foundational assumptions that standard RSA make. Hence, any inclusion of the read-out q is purely
> for comparison and conventional purpose. There is nothing in our architecture or the construction
> that dictates this form of read-out.
> 2. The posterior read-out that is more native to the construction is delta phi_s*, which
> corresponds with Bogacz's implementation. Therefore, in the evaluation section, after the q graphs
> for different priors, we should also print and report the table that you gave me above.
> …

#### 1. Decisions

- **DEC1 (user).** q (Eq. 12) is a read-out constructed for comparison with the RSA literature;
  nothing in the architecture dictates it. The posterior native to the construction is the delta at
  the settled state, Bogacz's Eq. (34).
- **DEC2 (user).** Part D reports the delta read-out table after the q figures, with a reading guide
  in Text cell 4 Part D that cites Appendix A's Voronoi cell and states the ℓ₀ peak beside the peak
  of φ_S\* under *some*.
- **DEC3 (user).** Framing sites only: Eq. (12)'s paragraph, the Reporting statistics opening, the
  q_lit naming; the Part C/D verdicts stay in q with one sentence on their status.
- **DEC4 (agent, confirmed by user 2026-09-13).** C6 requires the ℓ₀ peaks and the boundary check the
  note quotes to be printed; they print as two blocks below the table, which stays as given.
- **DEC5 (agent, confirmed by user 2026-09-13).** q_lit's "untempered literal posterior" becomes
  "untempered literal listener". The user added (verbatim): "clarify at first mention that what
  "literal" denotes here is distinct from what "literal" denotes in RSA and Gricean literature. Just
  one sentence and no further explanation is needed on how our denotation is distinct."

#### 2. Tasks

Record format: `[x] Tn (date): what changed; acceptance result; commit`.

- [x] T0 (2026-09-13): checkpoint. HEAD e03268a; the notebooks, `agent/decisions.md` and `agent/agent.md` are
  unchanged since. `thesis_outline/` is staged by the user and is not part of this change; commits
  here name their paths with `git commit --`.
- [x] T1 (2026-09-13): code. `delta_readout_report` in Code Cell 2, defined before RUN and called
  after the figures; the same text inserted into E2 (checked identical); E3 replays it as
  `delta_readout_report(probe_network, realizability_report(probe_network))`. Acceptance: run
  outside the notebook on code cell 1 and Code Cell 2's definitions, it printed the table of the
  scratch computation exactly (5.5 s).
- [x] T2 (2026-09-13): executed main, then appendix_E. main 0 errors, 6 figures, 14/14, 245 s;
  appendix_E 0 errors, 3 figures, E2 18/18, E3 PASS (260 lines identical, up from 221; 0 deleted,
  1 changed, 4 inserted), 672 s. The table printed after the figures matches T1's.
- [x] T3 (2026-09-13): prose against the outputs (§4), 10 edits in Text cells 3, 4 and 6. Acceptance:
  each landed once; the 25 decimals the guide quotes are all in main's executed Code Cell 2 output.
  Markdown only, so no stored output changes and E3 is unaffected.
- [x] T4 (2026-09-13): `agent/decisions.md`: A13 status, A16 and B7 added, dated findings under B1 and C3,
  D9 resolved and its register row. `agent/agent.md`: §2 item 7 (E3 replay), §5.1 baseline.
- [x] T5 (2026-09-13): committed T1-T4 as cb8cc6a, by explicit paths; `thesis_outline/` left staged.
- [x] T6 (2026-09-13): DEC4 and DEC5 confirmed. Text cell 3 §7, at the first mention of *literal*:
  one sentence that its denotation here is distinct from RSA's (Frank & Goodman, 2012) and the
  Gricean literature's (Grice, 1975); both works already in the references. Markdown only, not
  re-executed; committed with this line.

#### 3. Findings

- **F1 (the peak is the mode of q).** Placing the delta on the scale of s means reading its peak,
  the grid node where φ_S\* is largest. The exponential and normalizer of Eq. (12) do not move it,
  so it is also the mode of q. The delta read-out departs from q in what needs the normalizer
  (masses, E[s]), not in the peak.
- **F2 (ℓ₀ peak).** Under *some* the peak of φ_S\* lies outside the cell of *all* under all five
  priors. Under the four at Λ = 8 the ℓ₀ peak already does (s = 0.50, 0.50, 0.25, 0.75), and the
  learned peak sits above it (0.59, 0.67, 0.33, 0.84). Under the delta-like row the ℓ₀ peak is
  inside (0.985) and the learned peak outside (0.947). Under *some* φ_L vanishes at the ℓ₀ peak of
  every prior, so ℓ₀ − φ_L peaks there too.
- **F3 (boundary).** The delta-like row's peak is one node below θ_L. On grids of 201, 401 and 801
  nodes it stays outside, the gap to the best node inside shrinking (−0.114, −0.053, −0.031) and
  the peak moving toward s = 0.95.
- **F4 (own cell).** The learned peak leaves the uttered entry's own cell under *all* with
  Beta(1,3) (s = 0.25) and under *no* with Beta(3,1) (s = 0.75).
- **F5 (E3 replay).** E3 replays Code Cell 2's printing calls by name, so a new printing call in
  Code Cell 2 must be added to E3's replay or E3 reports its lines as deleted.

#### 4. Prose sites

Applied by `prose_d9.py` (scratch), which writes nothing unless every edit lands once and every
decimal the guide quotes is in main's executed Code Cell 2 output.

- Text cell 3 §4 item 5 (Eq. 12): the delta at the settled state is the construction's posterior
  (Bogacz §3, Eq. 34); q is read for comparison with the RSA literature; nothing in the architecture
  dictates Eq. (12).
- Text cell 3 §9 caveats: "read-out (10)" → "(12)" (stale number); "A parametric posterior" →
  "A parametric read-out".
- Text cell 4 Part C: q_lit "untempered literal posterior" → "untempered literal listener" (DEC5); one
  sentence after the criterion: both conditions are stated on q, the delta is reported in Part D.
- Text cell 4 Part D, after the figure discussion: the reading guide (table columns; the peak is
  also q's mode; φ_u\* comparable only at shared θ_u; the ℓ₀ peak against the cell of *all*, citing
  Appendix A; the boundary check; F4's two rows noted with position reserved).
- Text cell 4 Reporting statistics: the opening no longer says the model's output is q; "Only
  q-mass is a statement about what the model concluded" → "about the read-out q".
- Text cell 6: "the untempered literal posterior" → "untempered".

*Full original:* `git show 65e0904:procedure_records/d9_delta_readout.md`

---

<a id="r5" name="r5"></a>

## 5. O7: renaming senses 1 and 3 of "realizability"

*Was* `procedure_records/o7_renaming.md`

**Opened** 2026-09-13 22:15 · **Closed** 2026-09-13 22:15 · 1 commit

**Settled** O7

**Opened by**

> With that said, let's address O7 first. Would you propose a renaming for senses 1 and 3?
> Sense 1 renaming approved. For sense 3 maybe say "this map collapses contrasts between exclusion
> sets"? Reads easier this way.

#### 1. Decisions

- **DEC1 (agent's proposal, approved by the user, 2026-09-13).** Sense 1 (Appendix B: at θ\* both
  residuals vanish and F = 0) is renamed **exact solvability**. Appendix B's own preceding sentence
  already says θ v_p = u "is solvable". "Exact fit" was not used, because in the outline "fit" means
  fitting a model to data.
- **DEC2 (user, 2026-09-13).** Sense 3 (Appendix C §7) takes no term. It is phrased as a projection
  that "collapses a contrast between exclusion sets", which matches existing usage (Text cell 5
  Part A; Appendix C's table). The agent named the subject as "$m=2$" and "$m=1$" rather than "this
  map", following that table. "Expressible" and "representable" were avoided (agent/decisions.md O7).
- Sense 2 (the cost sense) is untouched, and O7 stays open for it.

#### 2. Tasks

- [x] T0 (2026-09-13): checkpoint. Clean tree at HEAD 07f4eae.
- [x] T1 (2026-09-13): edits to main.ipynb, applied by script. Each replacement was asserted to occur
  exactly once. Afterwards no "realiz" is left in cells 14–16, and the diff is 7 lines.
  - Appendix B (cell 14): "it is **realizability** that identifies θ" → "it is **exact
    solvability** that identifies θ"; "is not realizability but a nonzero" → "is not exact
    solvability but a nonzero".
  - Code Cell B (cell 15): header `REALIZABILITY AT theta_u*` → `EXACT SOLVABILITY AT theta_u*`.
  - Appendix C §7 (cell 16): "Yet **no exclusion set realizes it**" → "Yet **$m=2$ collapses no
    contrast between exclusion sets**". "the direction $m=1$ misses *is* realizable, being the
    middle interval … an exclusion-set difference, which is why $m=1$ actually fails" → "the
    direction $m=1$ misses is the middle interval …, a difference of two exclusion sets, so $m=1$
    *does* collapse a contrast, the one between *some* and *all*, and that is why $m=1$ actually
    fails."
- [x] T2 (2026-09-13): executed main, then appendix_E (agent/agent.md §5.1).
  - main.ipynb: RUNNER OK, 0 errors, 6 figures, 244 s.
  - appendix_E.ipynb: RUNNER OK, 0 errors, 3 figures, 684 s.
  - Stored outputs against HEAD: main cell 15 differs in the one header line only; main cell 7 and
    appendix_E cell 3 differ only in wall-clock `cost:` lines; every other output line is identical.
    Read off the new outputs: main 14/14 specification checks passed; appendix_E E2 18/18 passed,
    and E3 PASS, "the relay changes no reported quantity: 260 lines identical, 0 deleted".
- [x] T3 (2026-09-13): `agent/decisions.md` O7 finding; `thesis_outline/revisions.md` §7 note.

#### 3. Findings

- **F1.** Sense 3's new wording is exact, not a paraphrase. Every non-constant {−1,0,1} combination of
  the intervals is χ_A − χ_B for two exclusion sets A and B, and it lies in the projection's unseen
  subspace iff A and B are sent to the same point. So "no combination lies in the unseen subspace"
  and "no contrast between exclusion sets collapses" are the same statement. The trivial pair (empty
  set, whole scale) is excluded by "non-constant" and by §7's "nonempty proper unions".
- **F2.** Bogacz (2017) uses neither "realizable" nor "solvable", so no citation depends on sense 1's
  old name.

*Full original:* `git show a831711:procedure_records/o7_renaming.md`

---

<a id="r6" name="r6"></a>

## 6. Printing the delta read-out's criteria, and why its mode moves

*Was* `procedure_records/delta_criteria_printing.md`

**Opened** 2026-09-13 23:02 · **Closed** 2026-09-15 21:13 · 16 commits

**Settled** B8, B9, B10; I12

**Opened by**

> The cost sense retain the "realizability" name as is; no change needed. Now let's work on Q2.
> Here are my thoughts:
>
> 1. the delta read-out still comes with two criteria: a. whether mode(phi_s*) - mode(ell_0) is
> negative; this is shift_some. b. whether mode(phi_s*) falls outside the cell of [[all]]. Just be
> careful that even though these two criteria are meant to mirror the two criteria as already
> defined, their satisfaction may not be equivalent.
> 2. The V-shape is instereting and it definitely needs to be discussed,
> 3. I am not sure what you mean with the unstated premise and what level is it a motivation of.
> good. Your solution to Q2 is approved. No evidence for a missing level needs to be derived from
> …

#### 3. Findings

- **F1 (2026-09-13, `output.txt`). The second conditions coincide; the first do not.**
  - On Part D's five rows, B8 and B2 agree row by row.
  - On the 121 plane cells:
    - q's second condition and (b) hold in the same 59 cells;
    - q's first condition holds in 74 cells and (a) in 67, disagreeing in 35;
    - the conjunctions hold in 33 and 13 cells, with every delta conjunction a q conjunction.
- **F2 (same). The V's left arm exists only under q.**
  - Least Λ for both:
    - under q: 512, 256, 128, 64, 64, 256, 512, 1024 at α = 1 … 128;
    - under the delta: none at α ≤ 8, then 256, 256, 512, 1024.
  - The right arm is shared, at Λ = 8α for α = 32–128.
- **F3 (same). Grid facts.**
  - mode(ℓ₀) = mode(ℓ₀ − φ_L) in every cell under *some*.
  - In 4 cells the mode does not move at all.
  - The smallest gap between the two largest nodes is 5.6e-5, so there are no ties.
- **F4 (2026-09-13, `mode_mechanism_output.txt`, preliminary). Why the mode moves up under the delta
  read-out.**
  - **The split.** The utility field φ_S\* − φ_S\*(θ_u = 0) lies in span B to 1.7e-12 (Eq. 23). It
    is split into B's odd (tilt) and even (width) columns.
  - **Signs.** On all 121 plane cells the tilt coefficient is positive and the width coefficient
    negative. On Part D the same holds, except that Beta(1,3)'s tilt is negative. Width is negative
    in all 126 configurations.
  - **Mass.** The width part alone lowers the all-region q-mass in all 121 cells; the tilt part alone
    never does.
  - **Mode.**
    - Where the model's mode moves up (50 cells), the tilt part alone moves it up and the width part
      alone never does.
    - Where it moves down (67 cells), the width part alone moves it down and the tilt part alone
      never does.
    - The sign of the two parts' combined slope at the literal mode predicts the direction in all
      117 cells where the mode moves. That is the first-order argument: at a smooth peak of the
      tempered field, adding g moves the peak by about g′/curvature.
    - The mode moves up where the literal mode sits at s ≤ 0.9405, and down where it sits at
      s ≥ 0.9405.
  - **Reading.**
    - A negative width coefficient concentrates the belief toward the centre of the scale. That
      lowers both tails, the all-region among them, and pulls the peak inward. The pull is zero at
      the centre, where the even column is flat, and grows toward the ends.
    - The tilt slides the peak in its own direction.
    - Near the centre the tilt wins and the peak moves up; near the upper end the width wins and the
      peak moves down.
    - q's first condition reads the tail, which the width governs. Criterion (a) reads the peak,
      which the tilt governs near the centre.
  - **Where the signs come from.** By Eq. (24), at large |θ_u| the utility field is half the literal
    field's span-B component, so the model doubles that component.
    - Under the delta-like prior the coefficients are exactly half of Part C's c_some:
      +480.83 = 961.66/2, and −264.89 ≈ −529.77/2.
    - So the tilt carries the skew of the literal field, the prior and the entry together. Even the
      symmetric Gaussian gets a positive tilt, because *some* excludes the bottom of the scale.
    - The width is negative because every log-density tested falls off toward both ends.
  - **Part D's four diffuse rows.**
    - Gaussian and flat: the literal mode is at the centre, where the width has no pull (slope 0),
      so the tilt alone moves the peak up.
    - Beta(3,1): the tilt's push (slope +0.881) outweighs the width's inward pull (−0.453).
    - Beta(1,3): the tilt pushes down (−0.125), but the mode sits below the centre, where the
      width's inward pull is upward (+0.454) and wins.
  - **What it says about the V.**
    - For α ≤ 8 the literal mode sits at s ≤ 0.885, inside the tilt-dominated range, so no Λ moves
      the mode down and (a) never holds.
    - From α = 32 the literal mode sits at s ≥ 0.970, where the width dominates.
    - α = 16 is at the crossover (0.9405).
  - **What it says about Q6.** The delta read-out's upward movement and q's positive shift share a
    direction and not a source. q's positive shift is the tempering, which a mode cannot see. The
    delta's movement is the tilt, plus the width's inward pull below the centre.
  - **Caveats.**
    - Modes are grid nodes.
    - The direction argument is first order.
    - The Eq. (24) halving was checked exactly only on the delta-like row. **Discharged by F5.**
    - No cell prints any of it.

- **F5 (2026-09-13, `halving_check_output.txt`). Eq. (24)'s halving holds across the plane, and the
  limit field carries F4's reading in every configuration tested.**
  - **Exact form.** At σ = 1 with BᵀWB = I (checked to 2.2e-16), Eqs. (15)–(16) give the utility
    coefficients as k = (θ/2)(μ_u + (θ/2)c)/(1 + θ²/2), with c = BᵀW(ℓ₀ − φ_L). The fitted coefficients
    match that to 1.2e-15. So k − c/2 = ((θ/2)μ_u − c/2)/(1 + θ²/2), which vanishes as |θ_u\*| grows.
  - **Distance from c/2, relative.**
    - Plane: the median is 8.6e-7 for the tilt and 4.8e-6 for the width. Both columns are within
      1e-3 in 111 cells, within 1e-2 in 119, and within 1e-1 in 120.
    - The worst cell is (α, Λ) = (1, 2), at θ\* = −6.51, the smallest |θ\*| on the plane: its tilt is
      17% below half (+0.94 against +1.14). The next is (1, 4), at θ\* = −16.39, with 3.4%.
    - Part D: Gaussian tilt 1.0e-2, Beta(1,3) tilt 3.8e-2, everything else ≤ 3e-3. The delta-like
      row is at 4.7e-7 and 3.7e-6.
  - **Signs.** sign(k) = sign(c) in both columns in all 121 cells and all five Part D rows. c is
    (+, −) in every plane cell; on Part D, Beta(1,3)'s c tilt is negative (−2.88). Part C's c_some
    under the delta-like prior is reproduced: +961.66, −529.77.
  - **The limit field.** ½(ℓ₀ − φ_L) + B c/2 has the model's mode node in all 121 cells.
    Criteria (a) and (b) and q's two conditions read the same off it as off the model, in all 121
    cells and in Part D's five rows. The q-masses differ slightly (flat 0.0798 against 0.0799;
    Beta(3,1) 0.1775 against 0.1788) without changing a verdict.
  - **Consequence.** F4's reading holds already at the smallest |θ_u\*| on the plane. In every
    configuration tested, the verdicts of both read-outs are those of the model doubling the literal
    field's own tilt and width. F4's caveat on the halving is discharged. Its other two caveats, grid
    modes and the first-order argument, stand.


#### 6. T6 prose: approved by the user 2026-09-15 and applied (af971c4)

Written 2026-09-15 against the executed outputs of 5ee04a6. Every number is printed by Code Cell 2's
or 2b's criteria block, Code Cell 4's new block, or Code Cell C. What the C7 pass (98c2df8) already
covers is kept; the edits below fill what T6 asks for. No heading is added, so the ToC does not change.

**E1. Text cell 4, Part C, "The criteria" paragraph: one clause (T6 item 3).** The sentence ending
"with a mode shift and a mode position criterion of its own." becomes:

> …with a mode shift and a mode position criterion of its own. The two pairs are not assumed to
> agree, and they do not always: over the plane of Text cell 6 the two position criteria agree in all
> $121$ cells and the two shift criteria disagree in $35$.

**E2. Text cell 4, Part D, "The delta read-out's two criteria": definitions as unnumbered displays,
the new columns, and the Λ = 8 result (T6 item 1).** The paragraph becomes:

> **The delta read-out's two criteria.** Under *some*, Code Cell 2 also prints two criteria on the
> peak of $\varphi_S^\ast$, which it calls the mode. Writing $k^\ast$ for the grid node where
> $\varphi_S^\ast$ is largest and $k_0$ for the node where $\ell_0$ is, the **mode shift criterion**
> is
>
> $$k^\ast<k_0,$$
>
> met when the mode lies below the $\ell_0$ peak on the scale, and the **mode position criterion** is
>
> $$\zeta_{k^\ast}<\theta_L,$$
>
> met when the mode lies outside the cell of *all*. Both are statistics of the delta read-out, as the
> q criteria are of $q$, and neither is a model quantity. Being comparisons of grid nodes, they resolve
> a movement of the mode to one node; a tie would go to the first node, and the cell prints the gap
> between the two largest values of $\varphi_S^\ast$, which is never zero in these rows. The cell
> prints the mode shift in $s$ and in grid steps, $k^\ast-k_0$. The grid is uniform in $\zeta$ while
> $s$ compresses toward the ends of the scale, so the steps, multiplied by the grid spacing of
> $0.12$, give the shift in $\zeta$. The mode criteria are the counterparts on the delta read-out of
> the q shift and q position criteria and are not assumed to agree with them, so the cell prints the
> four side by side, with how often each pair agrees. As with the q criteria, this notebook takes no
> position on how they should be interpreted. At $\Lambda=8$ the mode lies $3$, $6$, $3$ and $5$
> grid steps above the $\ell_0$ peak under the Gaussian, flat, $\mathrm{Beta}(1,3)$ and
> $\mathrm{Beta}(3,1)$ priors, so the mode shift criterion is met under none and the mode position
> criterion under all four, and each agrees with its q counterpart in all four rows.

**E3. Text cell 4, Part D, the spike paragraph: a correction (R15).** The sentence "The movement of
the mode up the scale between the two is what the positive $\Delta_{\textit{some}}$ records." no
longer holds: by the paragraph above it, the positive shift is tempering, and halving a field does not
move its maximum. Proposed replacement:

> The movement of the mode up the scale between $q_{\mathrm{lit}}$ and the full network is the
> utility level's, since the $\theta_u$ control, $\tfrac12(\ell_0-\varphi_L)$, keeps its maximum where
> $q_{\mathrm{lit}}$ has it; Appendix C §8 splits the utility field into the part that moves the mode
> and the part that lowers the all-region mass. What $\Delta_{\textit{some}}$ records is not that
> movement: the shift under these two priors, $+0.0295$ and $+0.0421$, is all-region mass that the
> tempering adds to $q_{\mathrm{lit}}$ and that the utility level then fails to take away, as the
> paragraph above reports.

**E6. The word "delta" (user, 2026-09-15).** Two sites, so that the name is read as the distribution
and not as a difference. In Text cell 4 Part D, after "one row for each prior and utterance at that
prior's $\theta_u^\ast$.":

> The name is the delta *distribution* of Text cell 3 §4 item 5, the point mass at
> $(\varphi_S^\ast,\varphi_u^\ast)$, and the same word in the *delta-like* prior names a
> $\mathrm{Beta}(\alpha,1)$ approaching a point mass at $s=1$. Neither use carries any relation to
> $\Delta_y$, the shift of Eq. (37).

and in Part C, at the first occurrence of "delta-like", which precedes Part D:

> …and the delta-like prior concentrated on the all-region, a $\mathrm{Beta}(64,1)$ approaching a
> point mass at $s=1$, which needs that $\Lambda$…

**E4. Text cell 4b, after "We note the difference and reserve our position on it." (T6 item 1, for
Code Cell 2b).** Inserted before "Under *no* and *all*…", which then opens a new paragraph:

> Over the eight rows Code Cell 2b prints, the five at $\theta_u^\ast$ and the three realizable, the
> mode position criterion is met in all eight and the mode shift criterion in two, the delta-like
> prior's; the mode and q shift criteria agree in four of the eight. In grid steps the mode lies $19$,
> $20$, $27$ and $11$ nodes above the $\ell_0$ peak under the four diffuse priors and $11$ below it
> under the delta-like prior. The flat row is the plane's cell $(1,512)$, one of the $21$ cells
> Appendix C §8 tabulates where the q shift criterion is met and the mode shift criterion is not.

**E5. Text cell 6, section *Where both of Part C's q criteria hold*: two paragraphs after "What the
conjunction costs" (T6 item 2, R14).**

> **The same plane under the delta read-out.** Code Cell 4 also reads the mode shift and mode
> position criteria of Text cell 4 Part D off every cell. The mode position criterion holds in the
> same $59$ cells as the q position criterion. The mode shift criterion holds in $67$ cells against
> the q shift criterion's $74$, and the two disagree in $35$: the q shift criterion alone is met in
> $21$, all at $\alpha\le16$, and the mode shift criterion alone in $14$, which are ten cells of the
> saturated $\alpha=1024$ row and $(32,16)$, $(64,2)$, $(64,4)$ and $(64,8)$. Both mode criteria hold
> together in $13$ cells, every one of them inside the band of $33$, so the two conjunctions part in
> $20$ cells, all of them met under q alone.
>
> Under the delta read-out the band keeps its right arm and loses its left. The mode position
> criterion's floor is the q position criterion's at every $\alpha$. The mode shift criterion is never
> met at $\alpha\le8$; from $\alpha=16$ its floor is $256$, then $16$ at $\alpha=32$, then $2$ from
> $\alpha=64$ on. The floor of both mode criteria is therefore absent at $\alpha\le8$ and reads $256$,
> $256$, $512$ and $1024$ at $\alpha=16$, $32$, $64$ and $128$, against the q conjunction's $64$,
> $256$, $512$ and $1024$. The right arm, set by the position criteria, is shared from $\alpha=32$;
> the left arm, where the q shift criterion's floor falls as the prior sharpens, exists only under q.
> Appendix C §8 measures what the mode does there. Every cell where the mode moves up has the
> tempered control's mode at $s\le0.9405$, and every cell where it moves down has it at
> $s\ge0.9405$; at $\alpha=1$, $2$, $4$ and $8$ the $\ell_0$ peak, which is the tempered control's
> mode, sits at $s=0.5000$, $0.6726$, $0.8085$ and $0.8849$.

Choices put to the user, all approved 2026-09-15:
- E3 corrects an interpretive sentence (agent/agent.md §5.4); its replacement follows R15.
- E2 writes the mode as the node $k^\ast$, following $k$ as the node index of Eqs. (25)–(27).
  Appendix C §8 writes $k_1,k_2$ for the utility coefficients, in a separate cell.
- E5 gives the V as a result and stops at the measurement: the two paragraphs do not say which
  criterion reads which part of the field.


#### 7. T7 records: approved by the user 2026-09-15 and applied

Six changes, in `agent/decisions.md`, `thesis_outline/revisions.md`, `agent/agent.md` and the notebook. Under
agent/agent.md §3.1 a settled decision is never edited, so B8 takes a dated finding rather than a rewrite.

**A. `agent/decisions.md` B8, appended under *Findings added later*.**

> - **2026-09-15. The criteria are printed, and so is the mechanism under them.**
>   - T1 (2718404): Code Cells 2 and 2b, mirrored in E2 and E2b, print per row the modes of ℓ₀,
>     ℓ₀ − φ_L and φ_S\* in s, the mode shift in s and in grid steps, the two mode criteria beside the
>     two q criteria, the gap between the two largest nodes, and the counts and pairwise agreement.
>     At Λ = 8 the pairs agree in 4 of 4 rows; at Λ = 512 the shift criteria agree in 4 of 8 and the
>     position criteria in 8 of 8.
>   - T2 (5ee04a6): Code Cell 4 prints the same criteria over the 121 cells: 67, 59 and 13 against
>     q's 74, 59 and 33, the 35 cells where a shift criterion and its counterpart disagree, the four
>     unmoved modes, the 5.6e-5 smallest gap, and the floors under both read-outs.
>   - T3 (27a4122, prose 5a7bc8e): Code Cell C prints the tilt/width split, the plane counts and
>     Eq. (24)'s halving, reported in the new Appendix C §8.
>   - T6 (af971c4): Text cell 4 Parts C and D, Text cell 4b and Text cell 6 carry the criteria in
>     prose, under C7's names and B10's stance.
>   - Every number in this entry's *Evidence* and in the F4/F5 findings above is therefore printed
>     by a cell, and the numbers Q2 and Q6 of `thesis_outline/revisions.md` quote are sourced (C6).

**B. `agent/decisions.md` E register, new entry E14.**

> **E14. The quantities T1–T3 added (2026-09-15).** Classed by the agent; the counterfactual label
> was confirmed by the user 2026-09-14.
> - Code Cells 2 and 2b (and E2, E2b): the modes in s, the mode shift in s and in grid steps
>   $k^\ast-k_0$, the two mode criteria and their conjunction, the top-2 gap, and the counts and
>   agreement: class (b), statistics of the delta read-out (B7, B8), defined in Text cell 4 Part D
>   since T6.
> - The grid spacing printed in that block's legend: class (d), read from the grid of I6 rather than
>   stored as a constant.
> - Code Cell 4, `lambda_alpha_sweep`: per cell under *some*, the mode nodes of φ_S\*, ℓ₀ and
>   ℓ₀ − φ_L, the modes of φ_S\* and ℓ₀ in s, whether φ_S\*'s mode lies outside the cell of *all*, and
>   the smallest top-2 gap of the three fields: class (b). `plane_summary`'s counts, agreement, the
>   35-cell table and the six floors: class (b). Signs are read with I5's zero band.
> - Code Cell C, `utility_split_report` (Appendix C §8): the tilt and width coefficients of the
>   utility field, the span-B residual, the two slopes at the tempered control's mode, the modes and
>   all-region masses of the four fields, the plane counts, the distances from c/2, the Gram and
>   exact-form errors, and the limit field's mode and criteria: class (b), statistics of Eqs. (15),
>   (16), (23) and (24) defined in Appendix C §8.
> - The two single-part fields, the tempered control plus tilt alone and plus width alone:
>   **counterfactual manipulations** (C8), controls in nature but not manipulations of the model,
>   since no setting of θ_u, Λ or μ_u produces either. Their printed numbers are class (b). B4's list
>   of retained fixed-θ_u controls (`theta_u_learned_reach.md` §5.C) is unaffected, since neither
>   field is an evaluation the model is run in. The printed block and Appendix C §8 name them so.
> - Appendix C §1 writes every projection per unit Λ; §8's coefficients are the exception, each at
>   its configuration's own Λ and θ_u\*, and §8 says so.
> - Code Cell 2b's own quantities stay under E12, and E13's masses are unchanged.

**B2. `agent/decisions.md` C section, new entry C8 (the user, 2026-09-15).**

> ### C8. "Control" names a manipulation of the model; an algebraic one is a counterfactual manipulation
> - Status: Settled
> - Decided by: user (2026-09-15)
> - Decision: both kinds are controls in nature. The notebooks keep **control** for a manipulation of
>   the model, a configuration the network is actually run in with a parameter held off its learned
>   value: Part C's θ_u control, Text cell 5's θ_u = 1 tables, the μ_u settings, the m = 1 basis. A
>   quantity built by algebra on settled fields, which no setting of the model produces, is a
>   **counterfactual manipulation**: Appendix C §8's two single-part fields, the tempered control plus
>   the tilt part alone and plus the width part alone.
> - Theoretical reason: none. The distinction is for the reader (the user: "for the sake of not
>   confusing the reader").
> - Implementational reason: agent/agent.md §3.3 keeps q_lit, the tempered control and the model apart, and
>   B4 lists the retained fixed-θ_u controls in `theta_u_learned_reach.md` §5.C. A field that is the
>   tempered control plus part of the utility field would take a third name confusable with the
>   second, and would enter that list without matching any run.
> - Bogacz status: naming convention; no operation.
> - Depends on it: Appendix C §8's prose, Code Cell C's printed block, E14's classing.
> - Evidence: no setting of θ_u, Λ, μ_u or B makes the network settle on either field; each is
>   φ_S\*(θ_u = 0) plus one column's share of Eq. (23)'s utility field.

**C. `agent/decisions.md` I register, new entry I12.**

> ### I12. The mode is the first node of an argmax, and the gap is printed
> - Status: Settled
> - Decided by: agent, pending user confirmation (2026-09-15)
> - Decision: the mode of a field is `torch.argmax`, which takes the **first** node when two nodes
>   tie. Every block that reports a mode also prints the gap between the two largest values of
>   φ_S\*, so a tie would print as 0. Observed smallest: 3.4e-3 over Part D's rows at Λ = 8,
>   7.8e-3 over Code Cell 2b's rows, 5.6e-5 over the plane.
> - Theoretical reason: none. B7 defines the mode as the largest node and is silent on ties.
> - Implementational reason: a tie has to resolve somehow, and B8's mode shift criterion is a strict
>   node comparison, so which way it resolves would decide the criterion in a tie. Printing the gap
>   makes the rule's reach visible instead of assumed.
> - Bogacz status: statistic of the delta read-out (his Eq. 34); no counterpart in the tutorial.
> - Depends on it: B8's two criteria; Code Cells 2, 2b, 4 and C.
> - Evidence: the gaps printed in those cells; `agent/audits/2026-09-13-delta-criteria/output.txt`.

**D. `thesis_outline/revisions.md`.** Three rows in §8, and two stale lines corrected. The R14 and
R15 rows are the user's and are not edited; the note goes in §8.

> | Q2's Part D and Λ = 512 rows: the modes, the mode shift in s and in grid steps, the two mode
> criteria | `main.ipynb` Code Cells 2 and 2b, the mode criteria block |
> | Q2's plane counts (67, 59, 13 against 74, 59, 33), the 35 disagreeing cells, the four unmoved
> modes, the 5.6e-5 gap, and the V under both read-outs | Code Cell 4, `plane_summary` |
> | Q6's tilt/width split, the 50 and 67 up/down counts, Eq. (24)'s halving and the limit field |
> Code Cell C, `utility_split_report`; Appendix C §8 |
>
> (2026-09-15: R14's and R15's code tasks, T1–T3 and T6 of
> `agent/history.md` §6, are closed; T7 and T8 remain.)

- Q2, under *The audit*: "**Nothing in this subsection is printed by a notebook cell yet** (see
  "Printing" below)." becomes "**2026-09-15: every number in this subsection is printed**, by Code
  Cells 2, 2b and 4."
- Q6, at *Preliminary result*: "(record F4; `agent/audits/…/mode_mechanism_output.txt`; not printed by any
  cell)" becomes "(record F4; printed by Code Cell C and reported in Appendix C §8 since 2026-09-15)".

**E. `agent/agent.md` §3.3, the class (c) row (the user, 2026-09-15: "fix the error in agent/agent.md").** The row
cited "decision E4" for the rule that a control states its justification in the prose; the entry
about controls is **B4** (E4 in `agent/decisions.md` is the elicited-prior finding, and Code Cell E4 in
`appendix_E.ipynb` is a third thing with that label). The row now cites B4, says a control is a
configuration the network is actually run in, and adds C8's distinction: a quantity built by algebra
on settled fields is a counterfactual manipulation, not a control.

**F. The naming applied with C8 (the user, 2026-09-15).** Code Cell C's comment and printed legend and
Appendix C §8's sentence now say *counterfactual manipulation* and reserve *control* for a
configuration the model is run in. Code Cell C's printed legend grows by one line, so main was
re-executed; `appendix_E.ipynb` was not, since E3 reads main's Code Cell 2 and 2b outputs and Code
Cell C is not mirrored there.

Confirmed by the user 2026-09-15: I12; the Q2 and Q6 corrections made in place; C8's naming, so
E14 classes the two single-part fields as counterfactual manipulations rather than as controls; and
the `agent/agent.md` fix. Nothing in T7 is left open.

- [x] **T0 (2026-09-14). Checkpoint.** HEAD 7854b8f, clean tree. T1 prints in Code Cell 2, and so in
  Code Cell 2b, which calls the same function (S-5 of `evaluation_partD_atStrongLambda.md`).

- [x] **T1 (2026-09-14). Code Cell 2, `delta_readout_report`: print the mode shift and mode position
  criteria (C7 names; (a) and (b) below).** Closed: one block at the end of `delta_readout_report`, so
  it prints in Code Cell 2 (Part D's four rows at Λ = 8) and Code Cell 2b (five rows at θ_u\* and three
  realizable rows at Λ = 512). Per row: modes of ℓ₀, ℓ₀ − φ_L and φ_S\* in s, the signed mode shift, the
  mode shift / mode position criteria and both, the q shift / q position criteria and both, the gap
  between the two largest nodes; then counts and pairwise agreement. Wording under B10/C7. Modes are
  printed in s only, not also in ζ (agent, pending user confirmation).
  **Superseded 2026-09-14 by the user:** "Print the mode shift in grid steps alongside s, then add a
  concise guide in code comment or text explaining to the reader that they can recover zeta by
  multiplying by 0.12." Added: a `steps` column (k − k0, signed) beside the shift in s; a printed
  legend line giving the grid spacing, read from the grid, and saying that steps times the spacing is
  the shift in ζ; a two-line code comment on why (s compresses toward the ends of the scale).
  Hand check before execution, from the printed s values: +3 for the Gaussian at Λ = 8, −11 for the
  delta-like row.
  Executed 2026-09-14: the column reads +3, +6, +3, +5 at Λ = 8 and +19, +20, +27, +11, −11 at Λ = 512
  (realizable rows equal their θ_u\* rows), matching the hand check; printed spacing 0.12. Only the legend,
  the column and E3's line counts changed. main 0 errors, 8 figures, 14/14, 249 s; appendix_E 0 errors,
  5 figures, E2 18/18, E3 PASS (203 and 234 lines identical).
  Acceptance: Λ = 8 rows equal `output.txt` §PART D ROWS in every mode and yes/no; the delta-like row
  equals it too; the Λ = 512 rows equal `evaluation_partD_atStrongLambda.md` F7. Smallest top-2 gap
  3.4e−3 (no ties). Code Cell 2 at Λ = 8: the pairs agree in 4 of 4 rows. Code Cell 2b at Λ = 512: mode
  and q shift criteria agree in 4 of 8 rows (flat and Beta(3,1), each at θ_u\* and realizable, have
  the q shift criterion met and the mode shift criterion not), position criteria in 8 of 8.
  Every previously printed line unchanged apart from the C7 renames. Originally:
  - For each Part D row under *some*, at θ_u\* and at the realizable θ_u row B7 already prints,
    print:
    - mode(ℓ₀), mode(ℓ₀ − φ_L) and mode(φ_S\*), in ζ and in s;
    - the signed mode shift, and whether (a) is met;
    - whether the mode is outside the cell, i.e. whether (b) is met;
    - both criteria together;
    - q's two conditions beside them, so the rows can be compared.
  - The mode is the grid node where the field is largest, as B7 defines it. Say that ties are
    resolved to the first index, and print the smallest gap between the two largest nodes.
  - Acceptance: the values equal `agent/audits/2026-09-13-delta-criteria/output.txt` §PART D ROWS, and every
    line the cell printed before is unchanged.

- [x] **T2 (2026-09-14). Code Cell 4: the mode criteria recorded and summarized on the plane.** Closed:
  `lambda_alpha_sweep` stores, under *some* per cell, the mode nodes of φ_S\*, ℓ₀ and ℓ₀ − φ_L, the modes
  of φ_S\* and ℓ₀ in s, whether φ_S\*'s mode is outside the cell of *all*, and the smallest top-2 gap of
  the three fields. `plane_summary` adds `mode_shift`, `mode_position`, `mode_both` and `floors` (all six
  criteria) to its returned summary, and prints one block after the existing lines: the counts under
  both read-outs, unmoved modes and the ℓ₀ / ℓ₀ − φ_L comparison, the smallest gap, agreement for the
  shift criteria, the position criteria and the conjunctions, the 35 cells where a q criterion and its
  mode counterpart disagree (θ\*, P(all|some), shift, tempering, utility, both modes, the four yes/no),
  and the floors by α under both read-outs (the V), with * where a criterion also holds below its floor
  (none do). C7 names throughout. Acceptance (`agent/audits/2026-09-14-mode-plane/test_t2.py`, before
  execution): existing lines unchanged; counts 67/59/13 against 74/59/33, unmoved 4, differing modes 0,
  gap 5.60e−05, agreement 53/21/14/33, 59/0/0/62, 13/20/0/88, all 35 rows and the V table equal to
  `output.txt`: PASS. Executed: main 0 errors, 8 figures, 14/14, 251 s; the only output change is Code
  Cell 4's 62 added lines, equal to the test; appendix_E 0 errors, 5 figures, E2 18/18, E3 PASS (203
  and 234 identical), 703 s. Code Cell 4 is not mirrored in appendix_E. The unmoved-mode count is
  printed as a node comparison (a shift of 0 steps). Commit 5ee04a6. Originally:

- **T2. Code Cell 4: record and summarize the delta criteria on the plane.**
  - `lambda_alpha_sweep` stores mode(φ_S\*), mode(ℓ₀) and mode(ℓ₀ − φ_L) under *some* per cell.
  - `plane_summary` prints, for the delta read-out:
    - the counts for (a), (b) and both;
    - the agreement of (a) with q's first condition, of (b) with the second, and of the two
      conjunctions;
    - the cells where the read-outs disagree, with θ\*, q_H, shift, tempering, utility and the two
      modes;
    - the floors for (a), (b) and both;
    - **the V table under both read-outs**;
    - the unmoved-mode count, and whether mode(ℓ₀) and mode(ℓ₀ − φ_L) ever differ.
  - Acceptance: equal to `output.txt` §PLANE, §AGREEMENT, §CELLS WHERE THE READ-OUTS DISAGREE and §FLOORS
    AND THE V; the existing lines unchanged.

- [x] **T3 (2026-09-14). Code Cell C, `utility_split_report`: the tilt/width split printed in Appendix
  C (user: new §8, Blocks 1-3, Block 1 at Λ = 8 only; §0).** Closed for the code: one function and one
  call appended to Code Cell C, called with `part_d_priors()` and Code Cell 4's `sweep_grids` α and Λ
  lists, so the plane is Code Cell 4's. Prints Blocks 1-3 as recorded in §0, under C7 names; the two
  single-part fields are labelled as counterfactual, not network states (agent, pending user
  confirmation: a construction of the report, not a control of the model). Acceptance
  (`agent/audits/2026-09-14-utility-split/acceptance.py`, run before insertion): every number of
  `mode_mechanism_output.txt` and `halving_check_output.txt` for Part D's four diffuse rows, every plane
  count, the 21-cell and ten-cell tables: PASS. Executed: main 0 errors, 8 figures, 14/14, 266 s; the
  only output change is Code Cell C's 91 added lines, equal to the pre-insertion test; appendix_E 0
  errors, 5 figures, E2 18/18, E3 PASS (203 and 234 lines identical), 673 s. Code Cell C is not mirrored
  in appendix_E, so T4 does not apply. The §8 prose (and §9 renumbering, ToC, anchor) is drafted in §5
  for review. Commit 27a4122. Originally:

- **T3. The tilt/width decomposition (R15). Placement is the user's call.**
  - The preliminary result, F4 below, comes from `mode_mechanism.py`. Decide whether it is printed,
    and where:
    - (i) Code Cell 2, for Part D's rows;
    - (ii) Code Cell 4's summary, for the plane counts;
    - (iii) both;
    - (iv) not printed, if the paper does not quote it.
  - [x] Prerequisite (2026-09-13): the Eq. (24) halving is checked across the plane and on Part D's
    rows (F5, `halving_check.py`). The placement decision above is still open.
  - Acceptance: equal to `mode_mechanism_output.txt` for whatever is printed.

- [x] **T4 (2026-09-14). Mirror into Appendix E** — closed for T1: the block patched into E2 with the
  same replacement; no new printing call, so E3's replay list is unchanged. Originally:
  - Lift T1's changes and any T3 addition to Code Cell 2 verbatim into E2.
  - If a new printing call is added, add it to E3's replay list, with what it needs passed in.
  - Keep the `# === Code Cell 2` prefix.

- [x] **T5 (2026-09-14). Execute main, then appendix_E** — closed for T1: `RUNNER OK main.ipynb: error
  outputs 0, figures 8, runtime 248 s`, 14/14; `RUNNER OK appendix_E.ipynb: error outputs 0, figures 5,
  runtime 706 s`, E2 18/18, E3 PASS (202 and 233 lines identical), E4 unchanged. Output diffs against
  7854b8f: the T1 block inserted, and the C7 renames. Record: `agent/audits/2026-09-14-no-position/`. T2, T3
  and T6 remain open. Originally:
  - Baseline: main 0 errors, 6 figures, 14/14; appendix_E 0 errors, 3 figures, E2 18/18, E3 PASS.
  - Diff the stored outputs against the T0 hash: only insertions, plus `cost:` lines.

- [x] **T6 (2026-09-15). Notebook prose, approved by the user and applied.** Closed: the six edits of
  §6 (E1–E6) into Text cells 4, 4b and 6, commit af971c4. E1 Part C, the pairs do not always agree
  (121 position, 35 shift); E2 Part D, the two criteria as unnumbered displays on $k^\ast$ and $k_0$,
  the grid-steps column and the 0.12 spacing, and the Λ = 8 result (3, 6, 3, 5 steps; met under none
  and all four); E3 the R15 correction, made explicit at the user's instruction (which shift, which
  movement); E4 Text cell 4b, the eight rows and the steps at Λ = 512, with the flat row as plane cell
  (1, 512); E5 Text cell 6, the plane under the delta read-out and the V under both read-outs; E6 (the
  user, 2026-09-15) the word "delta" is the delta distribution, in the read-out's name and in the
  delta-like prior, and is unrelated to $\Delta_y$. Applied by `agent/audits/2026-09-14-mode-plane/apply_t6.py`.
  Checks: every number in the new prose is printed by Code Cell 2, 2b, 4 or C; 74 anchors, 73 ToC
  links, none unresolved; no new "condition" or "verdict"; markdown spacing kept. Markdown only, so
  the notebooks were not re-executed. Originally:

- **T6. Notebook prose. Wording needs the user's review before it lands.**
  - Text cell 4 Part D's reading guide defines (a) and (b) as reported statistics, class (b) of
    agent/agent.md §3.3, as unnumbered displays so Eqs. (1)–(41) do not shift (agent/agent.md §2 item 5). It
    also announces the new lines.
  - Text cell 6, *Where both of Part C's conditions hold*: the delta criteria's counts, and the V
    under both read-outs, reported as a result (R14).
  - Text cell 4 Part C: one sentence that the conditions have a delta counterpart (B8) and that the
    two do not coincide.
  - Every quoted number is checked against the executed output.

- [x] **T7 (2026-09-15). Records, approved by the user and applied; commit 5acb6b5.** §7 holds the
  six changes: `agent/decisions.md` B8's dated finding, the new C8 (control names a manipulation of the
  model; an algebraic one is a counterfactual manipulation), I12 (the argmax tie rule, confirmed by
  the user), E14 (the classing of everything T1–T3 added); `thesis_outline/revisions.md` §8's three
  rows, its dated note, and the two stale "not printed by any cell" lines; `agent/agent.md` §3.3's class (c)
  row, which cited decision E4 where the entry is B4, now also carrying C8's distinction; and C8's
  naming in Code Cell C's comment and printed legend and in Appendix C §8. Verified: main 0 errors, 8
  figures, 14/14, the only output change being Code Cell C's legend; Code Cells 2 and 2b unchanged, so
  appendix_E was not re-executed. Still stale, left for the user: `revisions.md` line 816 says R15's
  investigation "is an open task in `agent/history.md` §6", which T3 closed.
  Originally:

- **T7. Records.**
  - `agent/decisions.md`: B8's implementational reason; an E-register entry for each new printed
    quantity; an I-entry for the mode tie rule if T1 makes one.
  - `thesis_outline/revisions.md` §8: point the numbers of Q2 and Q6 at their cells.

- [x] **T8 (2026-09-15). Commit** (agent/agent.md §4.3), with the hash on each closed task: T1 2718404,
  T2 5ee04a6, T3 27a4122 with its prose 5a7bc8e, T6 af971c4, T7 5acb6b5, plus the record commits
  9937734, 92cf465, 4cb1d1a and 28c838a. Nothing is pushed; the user asks for pushes.

*Full original:* `git show 1558f83:procedure_records/delta_criteria_printing.md`

---

<a id="r7" name="r7"></a>

## 7. Part D at a strong Λ, and the new cell after Code Cell 2

*Was* `procedure_records/evaluation_partD_atStrongLambda.md`

**Opened** 2026-09-14 13:51 · **Closed** 2026-09-14 20:05 · 5 commits

**Settled** B3, B8, B9, I11

**Opened by**

> Can you probe what the part D evaluations would look like if Lambda is fixed at 512 for all
> priors-cases and utterances?
> write your finding to a new evaluation_partD_atStrongLambda.md. We want to insert a new text+code
> cell right after the current code cell 2 to report this observation; the existing report on the
> delta-like base-prior will also be moved to this new cell since it uses Lambda=512. The md file
> will be used as a guide to this change.
> You recommendation is approved for S-1 to S-5. Regarding S-6, yes we will need to rewrite the
> argument; and we will do that after the codes are finished. Regarding S-7, yes, we want figures
> for all five priors as well as the "no" "some" "all" figures under gaussian prior.

##### 1.3b Findings during implementation (2026-09-14, from `test_sources.py`, outside the notebooks)

- **F10. The integrated run holds for the two new rows.** Flat: one update of Eq. (20) reaches
  θ_u = 7.8161 (λ_max(H) = 63.1); the integrated fixed point gives shift −0.0119 and q_H = 0.0384,
  both met, 13,589 Euler steps, agreeing with Eqs. (15)–(16) to 1e−9. Skewed high: θ_u = 7.9926
  (65.9), shift −0.0925, q_H = 0.0442, both met, 14,199 steps. Their roundoff floors, 2.8–3.0e−11
  and 3.0–4.5e−11, sit below `infer`'s 1e−9 tolerance, as the delta row's does.
- **F11. A printed number in Code Cell 2 changes with the move.** The ℓ₀-invariance of the φ_S
  contrasts at a shared θ_u = 1, over Part D's rows, is 5.3e−15 over the four priors against 3.6e−14
  over five. Text cell 4 Part D quotes 3.6e−14 (prose pass). At Λ = 512 over five priors: 1.1e−13 at
  θ_u = 1, and **0.0001** at each prior's own θ_u\* (0.0575 at Λ = 8), since the θ_u\* nearly coincide.
- **F12. The peaks against the cell of *all*, at Λ = 512 and θ_u\*:** Gaussian 6 nodes below the
  cell (inside against outside −3.256), flat 5 (−1.964), Beta(1,3) 7 (−3.216), Beta(3,1) 5 (−1.841),
  delta-like 1 (−0.081). Only the delta row sits at the boundary.
- **F13. The spike block at Λ = 512.** Under flat and Beta(3,1) the full network's mode moves to
  s = 0.92 with density 0.0000 at the top node; q_lit is unchanged. The block's wording ("the
  right-edge spike") describes Λ = 8; prose pass.
- **F14. A printed sentence Code Cell 2b now contradicts on its own page (S-6).** The moved
  Gaussian control still prints "Raising Lambda alone moves the shift AWAY from the criterion, so
  the delta row's result is the prior's doing and not its Lambda's", a few lines below a table in
  which raising Λ alone moves flat and Beta(3,1) into the criterion. It was moved verbatim, as
  S-2 required; its wording belongs to the prose pass.
- Timing: Code Cell 2 224 s (was about 245 s), Code Cell 2b 22 s.


##### S-1. What the new cell reports, and what Part D keeps

- **(a)** Part D keeps the four diffuse priors at Λ = 8. The new cell reports all five priors at
  Λ = 512, and the delta row appears only there. *Recommended*: the new cell is then one
  configuration family at one Λ, and the Λ = 8 table stops mixing two Λ.
- (b) Part D keeps all five rows as now, and the new cell adds the Λ = 512 sweep plus the moved
  delta-row blocks. The delta row would be printed twice.
- Consequence of (a): Part D's Λ = 8 counts become "first condition 0 of 4, conjunction 0 of 4".
  The delta row's numbers do not change.


##### S-2. Which parts of the "report on the delta-like base prior" move

Inventory of Code Cell 2 that uses Λ = 512 or the delta row. Line numbers are of Code Cell 2's
source as of HEAD 9de5319.

**Move clearly (delta row only, or Λ = 512 only):**

| Block | Lines |
|---|---|
| comment block and `DELTA_ALL_ALPHA` / `DELTA_ALL_LAMBDA` | ≈740–757 |
| `base_prior_sweep`: the Gaussian-at-Λ = 512 control | 949–961 |
| `base_prior_sweep`: THE DELTA-LIKE ROW (headroom) | 976–1006 |
| `base_prior_sweep`: THE MECHANISM (Eqs. 23–24 on this row; also prints the Gaussian's Eq. (23) gap) | 1008–1051 |
| third figure (delta-like prior, log axis) | 1513–1557 |

**Shared (loop over `part_d_priors()`, which includes the delta row). Each must be split or
duplicated:**

| Block | Lines |
|---|---|
| `part_d_priors` itself; also read by `realizability_report` and by appendix E's E4 | 760–770 |
| `base_prior_sweep`'s main table, tempering split, and condition counts | 859–914 |
| ℓ₀-invariance across the five priors, at the network's Λ = 8; **the delta prior is taken at Λ = 8 there** | 917–947 |
| `realizability_report`'s table and "threshold exists under N of M" | 1208–1237 |
| `delta_readout_report`'s rows and the ℓ₀-peak table | 1349–1400 |

**Dependent (the delta row is the only case that triggers them):**

| Block | Lines |
|---|---|
| `realizability_report`'s RUN, NOTHING IN CLOSED FORM (picks the cheapest runnable both-conditions row, today only the delta row) | 1239–1305 |
| THE ROUNDOFF FLOOR, run on that row; the floor justifies `infer`'s 1e−9 tolerance (I3) | 1307–1320 |
| `delta_readout_report`'s realizable rows | 1356–1360 |
| AT THE BOUNDARY and the finer grids (triggered by a peak moving out of the cell) | 1402–1420 |

**Stays:**

- the integration-cost table (Gaussian only), 1193–1206;
- the spike block (flat, skewed high at Λ = 8);
- the second figure. Under S-1(a) its Λ filter becomes a no-op.

Question for the user: does "the existing report on the delta-like base prior" cover the dependent
blocks too? This matters because of the roundoff floor. Under S-1(a), with the delta row gone from
Code Cell 2, no Λ = 8 prior has a both-conditions threshold (§1.2 of the stored output). Code
Cell 2 would then print neither the integrated run nor the floor that supports I3.
*Recommendation:* move them. At Λ = 512 the run gains two more candidates (flat, skewed high; F6).


##### S-3. Naming the new cells

- (a) No renumbering: e.g. "Text cell 4b" and "Code Cell 2b", with anchors `tc4b` and `code2b`.
  *Recommended.* Existing references to Code Cells 3 and 4 and Text cells 5 and 6 stay true: Text
  cell 5 (9 mentions), Appendix C/D and Code Cell D comments, Code Cell 4, agent/decisions.md,
  revisions.md, agent/agent.md, the records.
- (b) Renumber everything after it. That touches every site above, and every record that cites them
  by number.
- The header prefix of the new code cell must not begin `# === Code Cell 2` followed by a colon-free
  continuation that E3's `startswith("# === Code Cell 2")` would also match. **"Code Cell 2b"
  matches that prefix.** E3 would pick whichever comes first, which is Code Cell 2 by position.
  It still works today, but fragilely: either tighten E3's match to `# === Code Cell 2:` or choose a
  name that does not share the prefix.


##### S-4. Appendix E

- E3 diffs E2's replayed output against main's Code Cell 2 output alone. After the move, blocks now
  checked by E3 would sit in the new cell and fall outside that check, unless:
  - **(a)** appendix E gains a mirror of the new cell (E2b), and E3 extends to diff it against the
    new cell's stored output. *Recommended*: keeps E3's coverage, including the integrated run and
    the delta read-out, where the relay's path differs.
  - (b) E3 covers Code Cell 2 only, and appendix E states it.
- E4's `relay_bound_report` iterates `part_d_priors()`. If S-1(a) removes the delta row from that
  function, E.1's delta-like bound (1.26e−7) disappears. Either pass the delta row to E4 explicitly
  or keep a function that returns all five.
- I10's implementational reason ("E3's replay needs no new calls") no longer holds. I10 needs an
  amendment, the user's to confirm.


##### S-5. Order against `delta_criteria_printing.md`

That record's T1 adds criteria (a) and (b) to `delta_readout_report` in Code Cell 2, with
acceptance against the five-row Part D output. Options:

- (a) Do this move first, then T1 prints the criteria in both cells, at Λ = 8 and at Λ = 512.
  *Recommended*: F7 is exactly a disagreement those criteria would show.
- (b) T1 first, then move.


##### S-6. Interpretive claims the new cell contradicts (agent/agent.md §5.4: stop and ask)

These sentences are true of the Λ = 8 table and become Λ-conditional once the new cell prints §1.
Rewriting them is the user's call.

- **Text cell 4 Part C:**
  - "Across Part D's five priors the conjunction holds under exactly one" (≈ line 124);
  - "produces it nowhere else among Part D's five … and not under the four diffuse priors"
    (≈ 192–199);
  - commitment 1, "it is the prior doing that rather than the raised Λ" (≈ 140–147). Still true
    for the Gaussian control. But raising Λ alone brings flat and Beta(3,1) into the conjunction, so
    for those priors Λ does matter.
- **Text cell 4 Part D:**
  - "The conjunction holds under the delta-like prior, and under it alone" (≈ 298);
  - "negative in every one of them" and "Only when the prior is already concentrated there does the
    utility level move much mass at all" (≈ 312–316). Skewed low turns positive at Λ = 512 (F5);
    flat and skewed high move 0.10–0.19.
  - "So the sign of the shift is a fact about the prior … and not about the entry" (≈ 317–319). At
    Λ = 512 the entry's strength changes the sign under two priors.
- **Text cell 6:** "Four of Part D's rows sit outside that band and the delta-like row sits inside
  it" (≈ 273–278). Still true of Λ = 8; at Λ = 512 flat is the (1, 512) cell inside the band.


##### S-7. Figures

- Does the new cell add a figure of *some* under the five priors at Λ = 512? The four diffuse
  priors are now comparable with the delta row on one Λ, so a shared log axis could hold all five.
- Figure count changes 6 → 7 if yes. The baseline in agent/agent.md §5.1 must follow.

---


##### 6.4 Findings

- **F15.** Part D quoted q_lit masses 0.0504 and 0.1368 and tempered masses 0.0066, 0.1357 and 0.2356
  that no cell printed at four decimals (C6). Resolved by printing the three masses beside the split
  (Code Cell 2, E2, and so Code Cell 2b).

- **F1. The conjunction holds under 3 of 5 priors, against 1 of 5 at the stored settings.** Flat
  and skewed high join the delta-like row. The Gaussian and skewed-low priors still fail the first
  condition, and by more than at Λ = 8 (+0.0071 against +0.0008; +0.0089 against +0.0004). The delta
  row is the same row as before, since it already carried Λ = 512.


- **F2. The entries hold under every prior; at Λ = 8 they did not.**
  - At Λ = 8 the diffuse priors override the entries for *no* and *all*: max leak 0.63 (Gaussian),
    0.91 (skewed low and high).
  - At Λ = 512 every leak is below 1e−174.
  - So at Λ = 8, Part D's *no* and *all* columns partly measure the override. That is the situation
    Part D's own delta-row paragraph says a probe must avoid.


- **F3. The shifts for *no* and *all* go to zero under every prior. That is saturation (B6).**
  q_lit under *all* holds 1.0000 of the all-region under all five priors, and under *no* about 0.
  Neither has room to move. At Λ = 8 the *all* shifts were −0.4557, −0.0160, −0.1849 and −0.0087.


- **F4. The prior barely matters any more.** The lexical field outweighs ℓ₀.

  | prior | E[s] *no* | E[s] *some* | E[s] *all* |
  |---|---|---|---|
  | gaussian | 0.002 | 0.899 | 0.998 |
  | flat | 0.002 | 0.912 | 0.998 |
  | skewed low | 0.002 | 0.898 | 0.998 |
  | skewed high | 0.002 | 0.914 | 0.998 |
  | delta (all) | 0.003 | 0.946 | 0.998 |

  - θ_u\* lies between +1407 and +1590 under all five priors, all positive. At Λ = 8 the values
    were −28.4, +5950.6, −14.5, +55.0 and +1407.8.
  - φ_u\* and c_y = BᵀW(ℓ₀ − φ_L) nearly coincide across the four diffuse priors. For example, c_some
    ranges over +571.6 to +595.6 in tilt and −374.1 to −387.7 in width.


- **F5. The tempering does not change; the utility level's contribution does.**

  | prior | q_lit | tempered | tempering | utility at Λ = 8 | utility at Λ = 512 |
  |---|---|---|---|---|---|
  | gaussian | 0.0016 | 0.0191 | +0.0175 | −0.0167 | −0.0104 |
  | flat | 0.0504 | 0.1361 | +0.0857 | −0.0559 | −0.1003 |
  | skewed low | 0.0001 | 0.0067 | +0.0065 | −0.0061 | **+0.0024** |
  | skewed high | 0.1368 | 0.2356 | +0.0989 | −0.0568 | −0.1943 |
  | delta (all) | 0.9568 | 0.8982 | −0.0586 | −0.4631 | −0.4631 |

  - The tempering is unchanged because χ_some excludes only the bottom of the scale, so Λ does not
    reach the all-region's literal mass.
  - Flat and skewed high turn negative because the utility level's contribution grows past the
    tempering.
  - Under the Gaussian it shrinks. Under skewed low it changes sign, which makes Part D's current
    sentence "negative in every one of them" false at Λ = 512.


- **F6. Cost.** The threshold is small and passed in one update wherever the conjunction holds.

  | prior | λ_max(H) at θ_u\* | θ_crit | λ_max(H) at θ_crit | updates | holds to θ_u\* |
  |---|---|---|---|---|---|
  | gaussian | 2.50e6 | none | | | |
  | flat | 2.31e6 | 3.078 | 11.5 | 1 | yes |
  | skewed low | 2.53e6 | none | | | |
  | skewed high | 2.25e6 | 1.021 | 3.0 | 1 | yes |
  | delta (all) | 1.98e6 | 2.126 | 6.5 | 1 | yes |

  So an end-to-end integrated run like the delta row's (realizability block) is affordable for flat
  and skewed high as well. Not run by the probe; run in Code Cell 2b, see F10.


- **F7. The delta read-out's criteria (B8) now part from q's conditions on two rows.**

  | prior | ℓ₀ peak (s) | φ_S\*("some") peak (s) | (a) | (b) | q conjunction |
  |---|---|---|---|---|---|
  | gaussian | 0.5000 | 0.9072 | not met | met | not met |
  | flat | 0.5000 | 0.9168 | not met | met | **met** |
  | skewed low | 0.2535 | 0.8966 | not met | met | not met |
  | skewed high | 0.7465 | 0.9168 | not met | met | **met** |
  | delta (all) | 0.9852 | 0.9468 | met | met | met |

  - On the four diffuse priors the peak moves up the scale, to 0.90–0.92, and stays outside the cell
    of *all* (s ≥ 0.95).
  - Under flat and skewed high the q conjunction holds and criterion (a) does not.
  - At the stored settings the two agree row by row (`delta_criteria_printing.md` F1). This is the
    first Part D configuration where they disagree.
  - It fits `delta_criteria_printing.md` F4: the tilt moves a peak up wherever the literal mode sits
    below s ≈ 0.94, while the width lowers the tail.
  - **Not yet measured:** how many grid nodes below θ_L these peaks sit. The boundary check
    prints that only for the delta row.


- **F8. Consistent with the plane Code Cell 4 already prints.**
  - The flat prior is `beta_world_prior(1, 1)` (Code Cell 1, `uniform_world_prior`), which is the
    α = 1 column of Text cell 6's plane.
  - Code Cell 4 prints "both conditions in 33, from (1, 512)" and a first-condition floor of
    Λ = 512 at α = 1. So the flat row at Λ = 512 is already a both-conditions cell of the plane.
  - `delta_criteria_printing.md` F2 finds no delta conjunction at α ≤ 8, which fits (a) failing
    for flat here.
  - Gaussian, Beta(1,3) and Beta(3,1) are not on the plane.


- **F9. Couplings found while scoping the move** (see §3 and §4).
  - Appendix E's **Code Cell E4** (`relay_bound_report`) iterates `part_d_priors()`. E.1 quotes its
    delta-like number (1.26e−7).
  - **Code Cell 4** reads none of Code Cell 2's delta-row names. Its comment at source line 67
    points at "Code Cell 2's realizability block".
  - **I10** records that additions to Code Cell 2 go inside existing functions, so that E3's replay
    needs no new calls. A new cell departs from that implementational reason.

- [x] **T0 (2026-09-14). Checkpoint.** This record and `agent/audits/2026-09-14-strong-lambda/` committed
  as a202cdb; the build and apply scripts read both notebooks at that commit.

- [x] **T1 (2026-09-14). S-1 to S-5 and S-7 settled by the user; S-6 deferred to the prose pass.**
  `agent/decisions.md`: B9 (new), dated findings under B3 and B8, I10 marked amended, I11 (new: naming,
  E2b, E3's two prefixes, E4's explicit delta row). Commit pending with T9.
  - **Implementation choices made by the agent, confirmed by the user 2026-09-14:**
    - the integrated RUN and THE ROUNDOFF FLOOR run for **every** both-conditions row whose arrival
      θ_u is integrable, not only the cheapest; a row that is not integrable is named. The delta
      row's lines are unchanged by this;
    - three printed sentences in Code Cell 2 print only when true: the "not a property of the model
      alone" lines (only if the rows split), and the realizability narrative (only if some row has
      a threshold);
    - `scalar_implicature_probe`'s pointer "its sign is prior-dependent (Part D)" now reads
      "(Code Cell 2b)", since Part D's four rows at Λ = 8 share one sign;
    - the spike block stays in `base_prior_sweep`, so Code Cell 2b also prints it at Λ = 512;
    - all three Code Cell 2b figures use a log vertical axis, like the moved delta-like figure;
    - Code Cell 2b's comments correct E9's stale "Code Cell 3" to "Code Cell 4".
  - Scripts (scratch, to be filed under `agent/audits/2026-09-14-strong-lambda/` at T9):
    `build_sources.py`, `cell2b_template.py`, `test_sources.py`, `apply_to_notebooks.py`, `new_e3.py`.

- [x] **T2 (2026-09-14). New code cell after Code Cell 2** — closed: Code Cell 2b at main cell 9,
  built by `build_sources.py` + `cell2b_template.py`. Acceptance: its numbers equal the probe; every
  moved line prints byte-identically (`test_report.txt`); the flat row at Λ = 512 is a
  both-conditions cell, as Code Cell 4 prints for (1, 512) (Code Cell 4 prints floors, not per-cell
  values, so the match is of verdict, not of digits). Originally: (cell index 8 today), under S-1, S-2, S-3, S-7. Prints:
  - the Λ = 512 table of §1.2;
  - the E[s] and tempering/utility tables of F4–F5;
  - headroom for every row (F3: saturation now applies to *no* and *all* under all five);
  - thresholds and arrivals of F6;
  - the delta read-out peaks against ℓ₀ and the cell, with **node margins for every row that ends
    outside the cell**, not only the delta row (F7);
  - a Λ = 8 against Λ = 512 comparison line per prior for the *some* shift and q_H;
  - the blocks moved under S-2.

  Every θ_u is θ_u\* of its own configuration. Every fixed-θ line is labelled a control (B4). Every
  wall-clock line is behind `cost:`.

  **Acceptance:**
  - the new numbers equal `probe_lambda512_output.txt`;
  - every moved line is byte-identical to the line Code Cell 2 printed at T0, apart from any header
    rename;
  - the flat row equals Code Cell 4's (α, Λ) = (1, 512) cell.

- [x] **T3 (2026-09-14). Code Cell 2 residue** — closed: 1418 lines (was 1566). Acceptance: the only
  changed printed lines are the counts (0 of 4), the pointer to Code Cell 2b, "four priors", and
  the ℓ₀-invariance value (F11). Originally:
  - Remove the moved blocks and adjust `part_d_priors` and the shared loops per S-1/S-2.
  - Update comments that point at the delta row, the third figure, or "Code Cell 3".
  - **Acceptance:** the lines Code Cell 2 still prints equal their T0 versions, except the counts
    S-1(a) changes ("of 5" → "of 4") and anything S-2 splits.

- [x] **T4 (2026-09-14). Code Cell 4** — closed, no edit: its comment points at functions that stay
  in Code Cell 2. Originally: Update the comment at source line 67 if the realizability block moved.
  Nothing else there reads Code Cell 2's names.

- [x] **T5 (2026-09-14). Appendix E** — closed by `apply_to_notebooks.py` and `new_e3.py`: E2
  re-mirrored (exactly the header and the 98 relay-check lines differ from main), E2b added, E3 checks
  both cells, E4 takes the delta-like row explicitly. Originally, under S-4:
  - re-mirror E2 by lifting main's Code Cell 2 verbatim (the scratchpad `remirror.py` pattern of
    the reach record);
  - mirror the new cell if S-4(a);
  - update E3's replay list and its baseline match (S-3's prefix issue);
  - make E4's delta-like row explicit.

- [x] **T6 (2026-09-14). Execute main, then appendix_E** — closed. `RUNNER OK main.ipynb: error
  outputs 0, figures 8, runtime 249 s`, 14/14; `RUNNER OK appendix_E.ipynb: error outputs 0, figures
  5, runtime 671 s`, E2 18/18, E3 PASS on Code Cell 2 (190 identical, 1 changed, 4 inserted) and on
  Code Cell 2b (215 identical, 0 changed). Stored outputs of Code Cells 2 and 2b equal the
  outside-notebook test; Code Cells 1, 3, 4, A–D, E1 and E4 print exactly what they printed at
  a202cdb (`verify_executed.py`). Originally:
  - Baseline: main 0 errors, 6 figures (7 under S-7 yes), 14/14. appendix_E 0 errors, 3 figures,
    E2 18/18, E3 PASS.
  - Diff the stored outputs against T0: Code Cell 2's lost lines must reappear in the new cell.
    `cost:` lines excepted.

- [x] **T7 (2026-09-14). Structure** — closed for code: Text cell 4b (heading, anchor `tc4b`, a scope
  paragraph, anchor `code2b`); ToC regenerated (72 links, all resolve; indices checked); agent/agent.md §1
  cell maps, §2 couplings 1, 2, 7 and §5.1 baseline updated. agent/decisions.md cites cells by name, not
  index, so needs no change. Text cell 4b's argument is the prose pass (S-6). Originally:
  - New markdown cell before the new code cell, with its anchor inside the heading. The code anchor
    goes at the end of that markdown cell (agent/agent.md §2 item 6).
  - Regenerate the ToC (cell 0).
  - Update agent/agent.md §1's cell map: 21 → 23 cells; Text cell 5 onward shift by 2, so Code Cells A–D
    move to 15, 17, 19, 21 and References to 22.
  - Update agent/decisions.md entries that cite cell indices.
  - New displays are unnumbered unless the user approves renumbering (agent/agent.md §2 item 5).

- [x] **T8 (2026-09-14). Records** — closed: agent/decisions.md B9, I11, findings under B3 and B8, I10
  amended, quantity trace entry for Code Cell 2b; `delta_criteria_printing.md` order note. Originally:
  - `agent/decisions.md`: E-register entries for each new printed quantity; B3/B7/B8/I10 updates per T1.
  - `delta_criteria_printing.md`: note the order chosen under S-5, and that its T1 acceptance now
    spans two cells.

- [x] **T9 (2026-09-14). Commit** — closed: T0 is a202cdb; T1–T8 are 3cbb721. Not pushed.

---

- [x] **T10 (2026-09-14).** Drafted, executed and verified: `RUNNER OK main.ipynb: error outputs 0,
  figures 8, runtime 249 s`, 14/14; `RUNNER OK appendix_E.ipynb: error outputs 0, figures 5, runtime
  693 s`, E2 18/18, E3 PASS on Code Cell 2 (191 identical) and Code Cell 2b (217 identical). The only
  changed output lines are the mass columns (F15) and Code Cell 2b's control conclusion (F14). Every
  decimal on a changed markdown line is found in the executed outputs (`verify_prose_pass.py`).
  Committed for review; §6.2 is not settled until the user confirms.

Checkpoint: 8aaf9ff (clean tree). Script: `prose_pass.py` (every replacement asserted against the
current text). All sites of §5 were written against the executed outputs of 3cbb721; the new text is
checked number by number against the re-executed outputs (`verify_prose_pass.py`).

*Full original:* `git show 98c2df8:procedure_records/evaluation_partD_atStrongLambda.md`

---

<a id="r8" name="r8"></a>

## 8. B10: reporting the conditions without taking a position

*Was* `procedure_records/b10_no_position.md`

**Opened** 2026-09-14 20:05 · **Closed** 2026-09-14 20:05 · 1 commit

**Settled** B10, C7

**Opened by**

> your decisions are confirmed. Just remember that we do not take a position that both conditions
> need to be met to count as scalar strengthening. We are just reporting them so that the reader can
> make their own judgment. (Any positions we take would be left to the paper, not the notebook. )
> Execute next step.
> (2026-09-14, second instruction) criterion is kay. Calling it a criterion does not mean we commit to
> this criterion. Also, for clarity, call the first criterion/(a) "the shift criterion" and the second
> criterion/(b) "the position criterion".  When you need to specify which read-out the criterion is in
> terms of, say "the q/mode shift/position criterion Do not use the word "condition" or verdict"
> because we want to keep word choice consistent and avoid confusion.
> For old sentences like "we take", we can substitute with "the reader, in accordance with their own
> …

#### 1. Decisions

- **B10** (user, 2026-09-14): the notebooks report Part C's two conditions (B2) and the delta
  read-out's two criteria (B8), each and together, as measurements, and take no position on what
  counts as scalar strengthening.
- B2 is superseded in part by B10; its definitions of the two conditions stand.

#### 2. Sites that take the position, or read the conditions as a verdict

Found by searching both notebooks for criterion, verdict, scalar implicature, sufficient,
strengthen, stipulat, "we take / adopt", "counts as". Line wording is quoted in short.

##### Text cell 4 Part C (the core)
- The opening: "**C** asks whether the network produces a scalar implicature. The question needs an
  operational form, and we adopt one."
- **The criterion** paragraph: "We take scalar strengthening to be the conjunction of two
  conditions", "Neither is sufficient alone", with the argument for each; "every verdict below is
  relative to it".
- "**The criterion is not met under the default Gaussian prior.**", "toward the criterion without
  reaching it", "the verdict can be shown in the dynamics".
- "commitments anyone reading that outcome as scalar implicature thereby takes on" and the two
  commitments' framing; "A reader who wants scalar strengthening to follow …".
- The closing section: "the conjunction is reached … without an alternatives space" reads the
  conjunction as the target. The user's sentence on alternative competition is the user's own and is
  not a site.

##### Text cell 4, other parts
- *Integration cost*: "how much of it the criterion actually needs", "How much of θ_u\* the
  criterion needs", "the θ_u its verdict needs", "So Part C's verdict is demonstrated in the
  dynamics", "the verdict *at θ_u\**", "how much machinery a scalar implicature should need".
- Text cell 4b: "moves … away from the criterion"; "the prior overriding the entry as well as the
  criterion".

##### Text cell 3
- "the θ_u\* the evaluation's criterion turns out to need"; "the criterion it is judged by is one";
  "the criterion Text cell 4 adopts is met at a …".

##### Text cell 5
- "The criterion adopted in Text cell 4 Part C is not a contrast between …"; "an implicature under
  that criterion".

##### Text cell 6
- "not a second criterion, since the criterion is stipulated on the raw …"; "both verdicts are …";
  "The cells where the criterion is met"; "the θ_u the criterion itself needs"; "the criterion it
  serves is a stipulation of …"; "the θ_u its verdict needs".

##### Appendix B
- "the baseline the criterion is measured against"; "the criterion it is judged by is met at a …".
  (The literature summary on strengthening, Gazdar, Levinson, Sauerland, is description, not a site.)

##### Appendix C
- §1 title "Two readings of the criterion"; "This is Part A's criterion" (Appendix C's own sense,
  to check); "This model's verdict is that the gap …" (Horn's gap; a different sense, to check).

##### Printed lines, Code Cell 2 (mirrored in E2)
- `SCALAR IMPLICATURE PROBE` header.
- "Under the criterion of Text cell 4 Part C, the conjunction, the criterion is met / NOT met";
  "Whether the criterion is met is a measurement; what meeting it commits …"; "the same criterion is
  met by other utterances too".
- "(a scalar implicature for \"some\" requires a NEGATIVE shift)".
- "Whether it is met is therefore NOT a property of the model alone … criterion as much as about the
  model".
- "Ascending F~ moves the shift DOWN, toward the first condition …", "the criterion: raising
  |theta_u| amplifies …".
- "Part C's verdict does not wait for it."
- Function name `updates_to_criterion` (a name, not printed; decide whether it matters).

##### Printed lines, Code Cell 2b (mirrored in E2b)
- "This is the case the criterion is under the most pressure in"; "AWAY from the criterion".

##### Not sites
- "sufficient" in Text cell 3 (μ_u ≠ 0 necessary, not sufficient), Reporting statistics ("the
  nonlinearity is sufficient"), Text cell 5 and Appendix C (m = 2 sufficiency): unrelated senses.
- "stipulation" in Appendix A (Eq. 8 a consequence, not a stipulation): unrelated.
- References.

#### 3. What a revision would do (proposal of 2026-09-14, SUPERSEDED by C7 and §4)

- Replace "criterion" by "the two conditions" (and "the delta read-out's two criteria" stays B8's
  name only if the user wants "criteria" kept for those), and "met/verdict" by "holds / does not hold".
- Part C's criterion paragraph becomes a definition of two reported conditions with what each
  measures, without "we take scalar strengthening to be" or "neither is sufficient alone"; the
  arguments for requiring both move to the paper.
- The commitments paragraph keeps its measurements (prior and strength dependence, the mechanism) and
  drops the framing that they are commitments of an implicature reading.
- Printed lines follow the same wording; E2/E2b mirror; both notebooks re-executed.

#### 4. The wording pass (T1, 2026-09-14, under C7)

Checkpoint 7854b8f. Script `c7_rename.py` (every replacement asserted exactly once; main cells and
their appendix E mirrors patched together), filed with its run output in `agent/audits/2026-09-14-no-position/`.
Executed together with `delta_criteria_printing.md` T1: main 0 errors, 8 figures, 14/14; appendix_E 0
errors, 5 figures, E2 18/18, E3 PASS (202 and 233 lines identical), E4 unchanged; ToC 72 links resolve.
Every changed output line is a C7 rename, the T1 block, or Code Cell 3's "requirement".

- [x] **Applied.**
  - **Names.** Every criterion-sense "condition" became the q shift / q position criterion (Part C,
    Part D, Text cell 4b, Text cell 6, *Integration cost*, Text cells 3 and 5, Appendix B), or
    "criteria"/"both q criteria" for the pair. Table headers "first | second" became "q shift | q
    position". Printed lines in Code Cells 2, 2b and 4 (and E2, E2b) follow.
  - **Stance.** Part C's "We take scalar strengthening to be the conjunction … Neither is sufficient
    alone" is replaced by definitions of the shift and position criteria, the facts about what each
    can be met by, and the user's sentence verbatim ("nether" read as "neither"). "we adopt one" became
    "Part C states two criteria"; "adopts" / "judged by" became "reports"; "every verdict below is
    relative to it" became "everything reported below is relative to them".
  - **Printed position line removed.** "(a scalar implicature for "some" requires a NEGATIVE shift)"
    now reads "(the q shift criterion for "some" is a NEGATIVE shift)"; the probe's "what meeting it
    commits the model to is argued in Text cell 4 Part C" now reads "this notebook takes no position on
    how they should be interpreted".
  - **The delta read-out's criteria defined in Part D** (new paragraph after the peak paragraph): the
    mode shift and mode position criteria, not assumed to agree with the q criteria, no position.
    T1's printed block uses the four names.
  - **"verdict"** removed everywhere: prose ("result", "what Part C reports", "the conjunction"),
    Appendix C ("This model's answer"), and the identifiers in Code Cell A (`outcome`) and E3
    (`passed`, `strong_passed`), none of which printed the word.
  - **Unrelated senses of "condition" renamed** where a reader could confuse them with the criteria:
    "standing condition" → "standing requirement" (Text cell 3 §9.1 heading and ToC, Appendix B,
    E.3); "stationarity condition" → "stationarity equation" (Code Cells 1, 2, E1, E2, Text cell 5,
    Appendix B); "fixed-point condition" → "fixed-point equation" (Appendix A); "the exact condition",
    "a condition on direction", "Appendix B's condition", "the full condition" → "requirement" (Text
    cells 3 and 5, Code Cells 1 and 3, E1); "three conditions" of §8's proofs → "three assumptions";
    "Two conditions can be asked of B" → "Two requirements" (Appendix C); "the flat condition" → "the
    flat prior" (Part D, Text cell 6, Code Cell 2); the pseudocode's "conditions how much" → "sets how
    much"; Code Cell 4's `floor(condition, …)` parameter → `holds`.
- **Kept, as fixed technical compounds** (agent, pending user confirmation): "condition number" (Text
  cells 3 and 4, Code Cell A), "boundary condition" (Code Cell 1, E1), "truth-conditional" (Text cell
  3), "a conditional" (Text cell 3 §8.6), "conditioning" (literal conditioning; the *Integration cost
  and conditioning* heading and its references), "precondition" (Code Cell 2b and E2b comments).

*Full original:* `git show 98c2df8:procedure_records/b10_no_position.md`

---

<a id="r9" name="r9"></a>

## 9. Side quests: the mirrored inventory, and the number of atoms

*Was* `procedure_records/side_quests_mirror_and_granularity.md`

**Opened** 2026-09-15 21:53 · **Closed** 2026-09-22 13:35 · 4 commits

**Settled** O9 (settled), O10 (settled), O1

**Opened by**

> Now there are two side quests we want to ask:
>
> 1. we have that the O corner {1} is non-representational. Another question we want to follow: is
>    {1} as representational as {0}? That is, if we have an inventory of three {no, notall, all},
>    will it behave exactly like a mirrored version of the current {no, some, all}?
> 2. if our predicates have three atoms instead of ten, with corresponding K and theta_L, would some
>    essential results be different? What is there is exactly two atom, will the model become
>    degenerate?
>
> ---
> …

#### 3. Findings

- **F0 (a bug in the first pass, and what caught it).** The first `mirror_equivariance.py` wrote
  `torch.eye(m) + sigma_u * theta**2 / S`, which adds the scalar to *every* entry, where
  `closed_form_fixed_point` writes `torch.eye(m) + sigma_u * theta**2 * gram / S`. The off-diagonal
  entries do not commute with P below, so the mirror appeared broken by 3.7e+03 while θ_u\* matched
  to 4e-14. Fixed by carrying the Gram matrix, and a validation against
  `closed_form_fixed_point` (now 0.00e+00) was added so the same class of error cannot recur.
  Lesson for later probes: **validate any reimplementation against the cell it reimplements before
  reading anything off it.**

##### Side quest 1

- **F1 (the architecture is exactly mirror-symmetric).** Write R for ζ → −ζ on the grid and
  P = diag(−1, +1) on the (tilt, width) coordinates. Then Rb₁ = −b₁ and Rb₂ = +b₂ (to 4e-17), so
  RB = BP, and since W is symmetric under R, BᵀWR = P BᵀW. The reflection pairs the inventories
  utterance by utterance, Rχ_no = χ_all and Rχ_some = χ_not all, **exactly** (0.00e+00). It follows
  that the model built on (inventory, ℓ₀, μ_u) and the model built on
  (mirrored inventory, Rℓ₀, Pμ_u) are reflections: same θ_u\*, and φ_S\* and φ_u\* related by R and
  P. Measured worst discrepancy **7.11e-15** under N(0,1), **7.11e-15** under Beta(3,1) ↔ Beta(1,3),
  **1.14e-13** under Beta(64,1) ↔ Beta(1,64).
- **F2 (so the answer to "is {1} as representational as {0}" is yes, exactly).** Nothing in the
  representation prefers {0}. Appendix C §4's rectangle is the finite statement of it; F1 is the
  statement for the whole model.
- **F3 (but the model is not mirror-symmetric, and μ_u is the only reason).** Of the ingredients,
  the grid, W, b₁, b₂ and the default ℓ₀ = N(0,1) are all R-invariant or of definite parity.
  **μ_u = 1 = (1, 1) is not**: Pμ_u = (−1, +1) ≠ μ_u. So running the mirrored inventory at the
  stipulated μ_u is *not* the mirror. θ_u\* is −28.4375 on {no, some, all} against −19.7219 on
  {no, not all, all}; under Beta(3,1) ↔ Beta(1,3) it **changes sign**, +55.0081 against −17.0332.
  A5 records μ_u = 1 as a stipulation with no target to be derived from, so this asymmetry is
  stipulated rather than motivated.
- **F4 (the fields barely notice, and Appendix C §8 says why).** At the stipulated μ_u the settled
  fields differ by only 4.98e-02 (Gaussian) and 5.67e-02 (Beta(3,1)), despite θ_u\* differing by
  8.7 and by a sign. Eq. (24)'s limit k → c/2 is independent of θ_u, sign included, and every
  configuration here is deep in that regime. So the mirror breaks in the **learned parameter**, and
  the settled field is nearly insensitive to the break.
- **F5 (the criteria read the same on each side).** Reading each inventory's scalar member against
  its own region — *some* against the all-region, *not all* against the no-region — gives shift
  +0.0008 against +0.0009 and position 0.0025 against 0.0025, so both give the same verdict on both
  q criteria. (The q shift criterion is not met under the default Gaussian; that is the prior, not
  the mirror, and matches what Part C already reports.)

##### Side quest 2

- **F6 (n enters in exactly one place).** `theta_L = log(2 * num_atoms - 1)` is the only use of n in
  code cell 1, and `num_atoms` is then recovered *from* θ_L, so θ_L is the real quantity and n its
  denotation (Eq. A5). **K does not track n**: Text cell 3 §1 and I6 make K an accuracy parameter
  for the quadrature, not a state space, so "three atoms with corresponding K" overstates what has
  to move. θ_L < grid half-width caps n at 201.
- **F7 (nothing structural moves).** At n ∈ {2, 3, 4, 10, 50, 100} the three χ_y have rank 3 and
  rank 2 modulo the constant, so by Eq. (C2) there are still two thresholds and **m = 2 stays
  exactly right**. θ_u\* moves smoothly and keeps its sign: −32.5731 at n = 2 to −19.1884 at
  n = 100.
- **F7 qualified, 2026-09-22 (T14).** The smoothness clause is a property of **N(0,1)**, not of the
  model. Sweeping all four `BASE_WORLD_PRIORS`, θ_u\* under the **flat** prior at Λ = 8 runs
  −1082.011 at n = 2, +2510.809 at n = 3, +5950.626 at n = 10, −3322.896 at n = 11: it is not
  monotone and **not bounded**. Eq. (B2)'s two roots have the constant product −S/σ_u, so θ_u\*
  diverges exactly where ⟨μ_u, Σ_y c_y⟩ vanishes, and that coupling changes sign twice along the
  ladder. This is **Appendix B's degenerate ray, reached by varying n alone**. The rank and m = 2
  results of F7 are untouched. Code Cell A now prints the coupling beside θ_u\*.
- **F7's qualification corrected the same day, 2026-09-22.** As first written it added "and
  `theta_u_stationary_points` guards only exact zero, so nothing flagged it". **That was wrong on
  both halves.** Appendix B states the requirement exactly — "what Eq. (B2) actually needs is
  ⟨μ_u, Σ_y c_y⟩ ≠ 0, which is strictly stronger" — and the large θ_u\* values were already
  printed by Code Cell 2 and Code Cell 4 and quoted in the appendix (−557.67 to +12228.42;
  +5950.63 under flat at Λ = 8), so there was no C6 violation and no undocumented hazard. The
  agent overstated a documented feature as an oversight. **What actually stood**, and is now in
  Appendix B and A5: the appendix's −40.9119 is the *default* configuration's margin quoted as a
  general reassurance, the ray is reachable by varying **n** with μ_u fixed (its framing is about
  μ_u's orientation), and the large values are **poles** rather than points in a continuum. **And
  the ray is harmless**, for a reason the appendix did not state: φ_S\* converges to one limit as
  |θ_u| → ∞ from both signs (2.290e-06 apart at 1e6, gap ∝ 1/|θ_u|), so the readings cross it
  continuously — measured at n = 8…15 under flat at Λ = 8, both q readings monotone and neither
  criterion changing status. Printed by `degenerate_ray_report`, Code Cell B.
- **F8 (n = 2 is not degenerate; n = 1 is).** At n = 2, θ_L = 1.0986, the cell of s = 0 is
  s ≤ 0.25 and the cell of s = 1 is s ≥ 0.75, χ_some ≠ χ_all, and 19 grid nodes lie strictly
  between the thresholds. The two thresholds stay distinct, so the span is unchanged. Degeneracy is
  at n = 1, where θ_L = 0 and the entries for *some* and *all* coincide; the constructor already
  rejects it.
- **F9 (but the reported criteria do move with n, and they cross).** This is the substantive answer
  to "would some essential results be different", and it is yes. For *some*:
  - under N(0,1), the **q shift** criterion is not met at n = 2…20 and **is met at n = 50**;
  - under Beta(3,1), the **q position** and **mode position** criteria are not met at n = 2, 3 and
    **are met at n ≥ 4**, and the **q shift** criterion is not met at n ≤ 10 and **met at n ≥ 20**.

  So n = 10 is not a neutral choice of units: it sits on one side of two crossings under a prior
  the notebook runs. This makes **O1 consequential** rather than cosmetic.
- **F9 extended and qualified, 2026-09-22 (T14, Code Cell A).** The sweep now covers all four
  `BASE_WORLD_PRIORS` at Λ = 8 **and** Λ = 512 — 80 rows — and every row prints all four criteria.
  F9's own readings all survive. Three things it did not say, and the prose must:
  1. **Magnitude.** F9 wrote "crosses at n = 50" under N(0,1) without the size of what crosses. The
     q shift there falls **+1.017e-01** at n = 2 → **+2.966e-06** at n = 20 → **−7.593e-07** at
     n = 50: the change of status is the **sign flip of a quantity decayed five orders of
     magnitude**, not a substantive change in what the model reports. Contrast *skewed high* at
     Λ = 512, where the same criterion changes status at **−9.546e-02**. These are not findings of
     equal weight and F9 presented them as one kind.
  2. **A ladder brackets, it does not locate.** "Crosses at n = 50" means *not met at 20, met at
     50*; the change lies somewhere in (20, 50]. No rung measures where it happens.
  3. **The crossings do move with Λ**, which §4 listed as unchecked. The q shift criterion changes
     at n = 50 under three priors at Λ = 8 and by n = 15 or n = 10 under all four at Λ = 512; the
     q position criterion, met at every rung under N(0,1) at Λ = 8, fails at n ≤ 5 at Λ = 512.
     **Granularity and lexical strength are not separable** in what the evaluation reports.

  Two further facts the wider sweep produced. The **mode shift** criterion is met in **one row of
  the eighty** (*skewed low*, Λ = 8, n = 201): the peak of φ_S\* otherwise sits above ℓ_0's peak
  whatever the q criteria say. And **q position and mode position agree in 79 of 80 rows**,
  disagreeing only at *flat*, Λ = 8, n = 2.
- **A measurement limit found at T14.** χ_y is a threshold on the grid, so two n whose
  θ_L = log(2n − 1) fall between the same two grid nodes give the **same network but for θ_L**:
  n = 12 and n = 13 return byte-identical rows. n is resolved only as finely as the grid resolves
  θ_L. No rung of the published ladder collides, so nothing printed is affected.
- **F10 (separation is best near n = 15).** The minimum κ separation over the three utterances rises
  from 0.70917 at n = 2 to a maximum **1.49027 at n = 15**, and falls to 0.05999 at n = 201. The
  implementation's n = 10 gives 1.44196, near the peak.
- **F11 (a latent divergence between code and Eq. (A1), noticed, not changed).** Eq. (A1) writes
  E_some ↦ {ζ ≤ −θ_L}, non-strict. `exclusion_indicator` computes `margin = -(zeta + theta_L)` and
  excludes where `margin > 0`, i.e. ζ < −θ_L, **strict**; its own docstring states the non-strict
  form, so the code disagrees with both the docstring and Eq. (A1). At a node lying exactly on
  −θ_L, χ_no and χ_some would both be 0 and χ_no + χ_some = 1 would fail there, which Appendix C §2
  and Eq. (C1) rely on. Prose defines and code implements (`agent/agent.md` §3), so the code is the side
  that is wrong. **Left for the user** (§5.4): it is a code cell, and outside the scope of these two
  questions.
- **F11 corrected, 2026-09-16.** F11 as first written said the divergence was "invisible today: no
  integer n in [2, 201] puts a grid node on a threshold". **That was wrong**, and the error was in
  the scan, not the arithmetic: it swept only θ_L = log(2n − 1) for integer n and the K ladder, and
  never covered the *explicit* θ_L values the notebooks pass. Code Cell 4's
  `override_threshold(boundaries=(1.0, 2.0, 3.0))` puts **θ_L = 3.0 exactly on node 25** of the
  K = 101 grid. The divergence was therefore live in a table the notebook prints, and fixing it
  (decision I13) moved that row's θ_u\* from 14946.06 to 14937.23 and Text cell 6's quoted range
  from "13378 to 14946" to "13378 to 14937". Lesson, beside F0: **a static scan for literals is not
  a reachability test.** The authoritative check is a full printed-output diff of both notebooks
  before and after, which is exhaustive over everything they actually compute.

*Full original:* `git show ab4840d:procedure_records/side_quests_mirror_and_granularity.md`

---

<a id="r10" name="r10"></a>

## 10. exclusion_indicator: χ_some as the complement of χ_no

*Was* `procedure_records/exclusion_complement_fix.md`

**Opened** 2026-09-16 08:23 · **Closed** 2026-09-17 11:43 · 3 commits

**Settled** I13

**Opened by**

> let's look into 2. Why is it that the code defines < instead of <=?
> good. go with the complement fix

#### 1. The divergence

Eq. (A1) writes E_some ↦ {ζ ≤ −θ_L}, non-strict. `exclusion_indicator` computed
`margin = -(zeta + theta_L)` and excluded where `margin > 0`, i.e. the strict ζ < −θ_L. Its own
docstring stated the non-strict form, so the code disagreed with both the docstring and Eq. (A1).

**Why it read that way.** The function computes a signed margin and applies one shared
`margin > 0` to all three entries. That factorization exists for the `sharpness` branch, which
feeds the margin to a logistic and never compares it. Two of three entries are strict in Eq. (A1),
so the shared test gets them right; *some* is the only non-strict one, and it was the one built as
the **negation** of another entry's margin. Negating a margin and re-applying a strict test gives
`<`, never `≤`. The strictness was inherited from the factorization, not chosen.

Present since the initial snapshot 499918c and never edited; the docstring carried the correct `≤`
from that same commit.

#### 2. Why the complement form, and not `margin >= 0`

Both match Eq. (A1). The complement form was chosen because it keeps one shared comparison and one
shared smooth map, and makes χ_no + χ_some = 1 exact **by construction** — the identity Appendix C
§2 and Eq. (C1) rest on — rather than as something that happens to hold away from the boundary.
Its only cost is that 1 − σ(x) and σ(−x) differ in the last ulp: worst 2.22e-16, inside the 1e-12
zero band (I5) and invisible at four printed decimals.

A uniform *test* is not achievable anyway: Eq. (A1) mixes one closed region with two open ones, and
one comparison cannot express that. The old uniformity was bought by getting one entry wrong.

#### 3. Tasks

- [x] T0 (2026-09-16): checkpoint be47516. The tree carried one uncommitted line in `main.ipynb`
  cell 18, the user's; folded into this change's commit at their direction.
- [x] T1: `agent/audits/2026-09-16-exclusion-complement/acceptance.py`, run **before** applying.
  ACCEPTANCE PASS.
- [x] T2: `apply.py --apply` patched `main.ipynb` cell 5 and `appendix_E.ipynb` cell 2, one site
  each. Writer round-trip verified byte-identical first, so nothing outside the hunk moved. The two
  copies remain IDENTICAL.
- [x] T3: both notebooks re-executed, main first (E3 reads its stored outputs).
- [x] T4: Text cell 6's quoted θ_u\* range corrected, 14946 → 14937 (C6).
- [x] T5: decision I13; F11 corrected in the side-quest record; this record.

#### 4. Verification

- Acceptance, before applying: step branch identical to the old function over 3000 shipped
  configurations (K ladder × n ∈ [2, 201] × three utterances); smooth branch within 2.22e-16;
  *no* and *all* bit-identical. At a grid with a node on the threshold: old χ_some = 0 where
  Eq. (A1) requires 1, new χ_some = 1; χ_no + χ_some = 1 exact; Eq. (C1) residual 3.0e-02 → 3.3e-16.
- Acceptance against the **patched** notebooks: same results, and the default network still learns
  θ_u\* = −28.437487, matching the settled value.
- `main.ipynb` 0 errors, 8 figures, 14/14, 249 s. `appendix_E.ipynb` 0 errors, 5 figures, E2 18/18,
  E3 PASS, 672 s. Both within the §5.1 baseline.
- Printed-output diff against be47516: `appendix_E` 0 differing lines; `main` 2, being the one
  θ_u\* value in Code Cell 4's override-threshold table. All 13 figures byte-identical.

#### 5. Findings

- **F1 (the fix was not output-neutral, contrary to what was first reported).** The agent told the
  user the change would alter nothing printed, on the strength of a scan that swept θ_L = log(2n − 1)
  for integer n and the K ladder. That scan never covered the explicit θ_L values the notebooks
  pass. `override_threshold(boundaries=(1.0, 2.0, 3.0))` puts **θ_L = 3.0 exactly on node 25** of
  the K = 101 grid — the only such coincidence in either notebook. That row's θ_u\* moved
  14946.06 → 14937.23, stable across the six preceding commits, so the move is the fix and not
  run-to-run noise. **The new value is correct**; the old was computed with χ_some = 0 where
  Eq. (A1) requires 1.
- **F2 (the general lesson).** A static scan for literals is not a reachability test — it gave a
  false all-clear three times here. The authoritative test is a full printed-output diff of both
  notebooks before and after.
- **F3 (noticed, not changed).** The notebooks carry two conventions at the top of the scale:
  `zeta > theta_L` for Eq. (27)'s all-region q-mass, and `zeta >= theta_L` for "the cell of *all*"
  (the mode-position criterion, Code Cell C's *not all*). After I13, 1 − χ_all = {ζ ≥ θ_L} agrees
  with the second. The residual tension is that Eq. (27)'s all-region is strict while its own gloss
  reads "where *all* is true", which is the closed cell. Same class of latent issue, in prose, and
  out of scope here. Recorded as open decision O11 on 2026-09-17, with both options and the measured
  cost of each. **Settled by the user the same day** in favour of the closed form: Eq. (27)'s
  all-region is now R = {ζ ≥ θ_L}. See `all_region_closed.md`; no printed number moved.
- **F4 (a coupling `agent/agent.md` §2 did not list).** Code cell 1 and Code Cell E1 both define
  `exclusion_indicator`, byte-identically, and §2's list covered Code Cell 2 ↔ E2 but not this pair.
  **Added as coupling 9 on 2026-09-17**; F6 gives the true width of the duplication.
- **F5 (the fragility, quantified 2026-09-17).** θ_u\* at the override threshold is a **staircase**
  in θ_L: flat between grid-node crossings and stepping about 1.3% at each. At Λ = 4413.6 under
  Beta(1024, 1), the crossings at 2.88, 3.00 and 3.12 give 15125.82, 14937.20, 14745.80 and
  14551.38. θ_L = 3.0 sits exactly on a crossing, which is why a boundary convention decided it.
  Pre-fix it returned 14946.04 — matching **neither** neighbouring plateau, because node 25 was
  owned by neither entry; post-fix it returns 14937.20, the plateau below, owned by exactly one,
  Eq. (A1)'s `≤` making the staircase left-continuous. The printed value is therefore exact for the
  stated θ_L and grid, but it moves about 1.3% per grid node, so it reflects the grid's resolution
  as much as the threshold's. Whether to nudge the boundaries off the node, or to quote fewer
  figures, is the user's call.

- **F6 (the duplication is far wider than one function).** Checking F4 properly: appendix_E's Code
  Cell E1 shares **878 of code cell 1's 912 lines**, and every `def` in main appears verbatim in E1,
  which adds only `relay`, `relay_loop_abscissa` and `theta_u_gradient_columns`. Nothing in the
  project diffs the two. Added to `agent/agent.md` §2 as coupling 9 on 2026-09-17.

*Full original:* `git show ace8204:procedure_records/exclusion_complement_fix.md`

---

<a id="r11" name="r11"></a>

## 11. Eq. (27)'s all-region becomes closed

*Was* `procedure_records/all_region_closed.md`

**Opened** 2026-09-17 11:43 · **Closed** 2026-09-17 11:56 · 2 commits

**Settled** O11 (settled), O12 (opened)

**Opened by**

> For 3, the formula needs to be changed. Can you inspect the scope of that change before
> implementing?
> for 1, we will fix this redundancy later, record and don't do anything about it yet. For 2, leave
> it. Now go ahead and implement the changes.

#### 1. The disagreement, and which side was wrong

Text cell 4 defined P(all-region) over the **open** R = {ζ > θ_L} while glossing it "where *all* is
true". *all* excludes E_all = {ζ < θ_L} (Eq. A1), so it is true on the **closed** {ζ ≥ θ_L}. The
formula and its own gloss disagreed at the single node ζ = θ_L. Everything else in the notebook
already took the closed form: the cell of *all*, Code Cell C's χ_not all, P(no-region). The user
ruled that the formula was the wrong side.

#### 2. Scope, as inspected before implementing

| What | Count | Where |
|---|---|---|
| mask sites | **23** | main cells 7 (7), 9 (2), 11 (1), 13 (2), 19 (2); appendix_E cells 3 (7), 4 (2) |
| printed labels | **3** | main c7 and E c3 column header; main c19 legend |
| prose | **2** | Text cell 4: the Eq. (27) definition, and "the region ζ ≥ θ_L is s ≥ 0.95" |
| must not change | **11** | the cell-of-*all* masks, already `>=`; plus `lower_region`, already `<=` |

Mirror pairs moved together: main cell 7 ↔ E2, main cell 9 ↔ E2b (I11). Cells 11, 13 and 19 are not
mirrored.

#### 3. Tasks

- [x] T0 (2026-09-17): checkpoint e10f002, tree clean.
- [x] T1: `agent/audits/2026-09-17-all-region-closed/acceptance.py`, run **before** applying. PASS: the
  site counts match the scope, and the open and closed masks agree on all 55 (θ_L, K) combinations
  the notebooks use — while differing, as expected, at θ_L = 3.0 on K = 101.
- [x] T2: `apply.py --apply`, every edit count-asserted, writer round-trip checked byte-identical
  first. 14 + 9 masks, 2 + 1 labels, 2 prose.
- [x] T3: both notebooks re-executed, main first.
- [x] T4: O11 settled; B2 given a dated finding; O12 recorded; this record.
- [x] T5 (2026-09-17): O12 resolved, on the user's instruction. Prose: Text cell 4 Part C states the
  identity once; Part D refers to Part C instead of re-deriving the cell. Code: both `upper_region`
  and `inside` kept, with a comment at the canonical declaration of `upper_region` (Code Cell 2's
  `demonstrate`, mirrored in E2). Acceptance: every code cell compiles; the only source changes are
  markdown in cell 6 (+7 −5) and three comment lines in each notebook; stored outputs byte-identical.
  **Notebooks not re-executed** — the sole code change is a comment, which cannot move any output
  (the precedent is T1 of `o5_o6_resolution.md`).

#### 4. Verification

- Source diff against e10f002: **18 changed lines in main** (14 masks, 2 labels, 2 prose) and
  **10 in appendix_E** (9 masks, 1 label). Nothing else moved; `lower_region` and the Code Cell 2b
  comment are untouched.
- `main.ipynb` 0 errors, 8 figures, 14/14, 240 s. `appendix_E.ipynb` 0 errors, 5 figures, E2 18/18,
  E3 PASS, 703 s. Both within the §5.1 baseline.
- Printed-output diff against e10f002: **no numeric change anywhere**. The only differing lines are
  the 5 printed occurrences of the two relabelled headers (main cells 7, 9, 19; appendix_E cells 3,
  4). All 13 figures byte-identical.

#### 5. Findings

- **F1 (the change is inert, and why).** No grid node lands on +θ_L for any θ_L the notebooks use —
  log 19, the explicit 2.9444, and log(2n − 1) across n — at any K in the ladder. The one
  node-on-threshold configuration, `override_threshold`'s θ_L = 3.0, takes its leak from χ_no and
  never computes an all-region mass. So the q position criterion reads identically in every
  configuration actually run; only its *definition at the boundary* changed.
- **F2 (a prediction corrected).** The scope said 3 printed label lines would change; 5 did. The
  column header is defined once, in Code Cell 2, but `delta_readout_report` is called from both
  Code Cell 2 and Code Cell 2b, so one source line prints in two cells. Source sites and printed
  occurrences are not the same count.
- **F3 (a third checker written with assumed expectations).** The post-apply check counted every
  `X.zeta >= X.theta_L` and compared against the number of *new* sites, so the cell-of-*all* masks
  that were already `>=` read as a MISMATCH. The edit was correct; the checker was not. This is the
  same failure as F0 of `exclusion_complement_fix.md` and the inverted acceptance expectations
  there. **The form that works is to count the pre-change state and assert new = old + delta**, which
  is what reconciled it. Prefer that to asserting an absolute number.
- **F4 (a gating bug in the runner).** The verification block and the two notebook runs were
  sequenced with `;`, so execution proceeded despite the checker reporting FAIL. Harmless here only
  because the edit was right. Use `&&` so a failed check stops the run.
- **F5 (the redundancy this creates).** The all-region and the cell of *all* are now the same set
  with two names and two implementations. Recorded as **O12** at the user's direction, then settled
  by them the same day: resolved in prose, retained in code behind a comment. See T5.
- **F6 (a fifth checker caught a real ambiguity, for once).** The comment insertion first anchored on
  the pair `proportion = logistic(net.zeta)` + `upper_region = ...`, which occurs **twice** in Code
  Cell 2 — in `demonstrate` and in `base_prior_sweep`. The assertion refused to patch rather than
  guessing, and the anchor was moved to the enclosing `def demonstrate(`. Unlike F3 and F4, this is
  the failure mode working as intended: assert the site count, never patch on a non-unique anchor.

*Full original:* `git show 7da49c1:procedure_records/all_region_closed.md`

---

<a id="r12" name="r12"></a>

## 12. The scale-class hypothesis, against Xiang et al. (2022)

*Was* `procedure_records/scale_classes_hypothesis.md`

**Opened** 2026-09-17 13:06 · **Closed** 2026-09-22 16:16 · 16 commits

**Settled** A20, E16, O13, O14; revisions.md T0-T13

**Opened by**

> we have updated the notebook again since we last changed the outlines and revision plans. Can you
> reexamine this matter given the updated data? My hypothesis is that, 1. scalar expressions with
> unstable atomicity are associated with weaker lexical strength; 2. open-scale adjectives behave
> similar to "some"; complete scale adjectives behave similar to endpoint(s)+some. Check
> implications of this hypothesis and see if our prediction under this hypothesis matches Xiang's
> data.

#### 5. Findings

**F1. The empirical profiles, recomputed from the authors' data** (Experiment 3, mean proportion of
choices, positions 1..5):

| class | condition | 1 | 2 | 3 | 4 | 5 | peak | mean position |
|---|---|---|---|---|---|---|---|---|
| maximum | shape | .002 | .007 | .018 | .013 | .960 | 5 | 4.61 |
| maximum | artifact | .018 | .011 | .016 | .026 | .929 | 5 | 4.83 |
| minimum | shape | .019 | .133 | .328 | .276 | .244 | 3 | 3.29 |
| minimum | artifact | .015 | .038 | .111 | .182 | .653 | 5 | 4.42 |
| relative | shape | .007 | .018 | .049 | .174 | .752 | 5 | 4.65 |
| relative | artifact | .052 | .026 | .054 | .186 | .681 | 5 | 4.42 |

**F1 is internally inconsistent, and F3–F5 were scored against absent data. Both corrected
2026-09-22 at T1/T2; `agent/decisions.md` E16 carries the record.**

Two faults, one in the table above and one in the audit that produced it.

1. **F1's two `shape` rows were renormalized and their mean positions were not.** One image set,
   `curved_greenline`, drew **no** Experiment 3 response at all, for both of its adjectives — so the
   maximum class's shape row averages over 15 items of 16 and the minimum class's over 11 of 12, and
   both fall short of summing to 1 (0.9375 and 0.9167). Whoever wrote F1 divided the five cells by
   that sum but left `mean position` alone. The cell values above are therefore right *as
   normalized profiles*; the two mean positions are not. Corrected: maximum/shape is **4.92**, not
   4.61, and minimum/shape is **3.59**, not 3.29. The other four rows were never affected.
2. **The audit scored the model against those 10 rows as measured zeros**, which is a comparison
   against nothing. Dropping them changes the headline numbers materially:

   | | audit (F3–F5) | corrected, printed by Code Cell F |
   |---|---|---|
   | maximum class R² | 0.953 | **0.993** |
   | minimum class R² | 0.401 | **0.434** |
   | q_lit, maximum | 0.952 | **0.992** |
   | q_lit, minimum | 0.092 | **0.103** |
   | minimum class image-type difference, measured | −1.13 | **−0.83** |

   The maximum class crosses from below the published ST (.98) and QF (.97) values to above them, so
   this is not a rounding matter. **Every number F3–F5, F8–F10 record is superseded** by Code Cell F's
   output; what the findings *say* survives, since each contrast keeps its direction.

Note also that the fitted Λ of the minimum class moves from 32 to **48** once the absent rows go —
but the ladder only brackets it between 32 and 48, and Code Cell F prints the bracket rather than
the argmax alone.

**F2. H2's class-to-entry map is the one the data show.** Each class's profile is the profile of the
entry H2 assigns it: the maximum class is concentrated in the top cell; the minimum class is spread
over every cell but the bottom one, which is exactly what {ζ ≤ −θ_L} excludes; the relative class
sits above the midpoint. The paper states the same thing in words (9:27): "for maximum adjectives,
participants consistently chose the maximum degree; for minimum adjectives, the choices distributed
among all the non-minimal degrees; and for relative adjectives, the choices were clustered mainly on
degrees above the mid-point."

**F3. The model reaches the same overall fit as the models in the paper.** On their 96 items, with
their priors, at one Λ for every class, the model's posterior-degree R² is **0.81** (Λ = 16 to 24,
relative cut between positions 3 and 4), against **LG 0.78** and **QF 0.82** (their Table 5).

**F4. By class, the model is level with them on two and behind on one.**

| | max | min | rel |
|---|---|---|---|
| this model (Λ 8 / 32 / 16) | **0.953** | **0.401** | **0.800** |
| LG | 0.94 | 0.55 | 0.69 |
| QF | 0.97 | 0.58 | 0.78 |
| semantic threshold (ST) | 0.98 | 0.19 | 0.58 |
| hybrid | 0.97 | 0.32 | 0.80 |

The minimum class is the residual of every model in the paper, this one included. The authors say so
themselves: "all of the models we have looked at seem to perform weaker on minimum adjectives, there
may be independent sources of difficulties yet to be discovered" (9:45).

**F5. The utility level is what earns the fit on the two non-endpoint classes.** The literal
listener ℓ₀ − φ_L, on the same items and the same Λ, gives **max 0.952, min 0.092, rel 0.200**. The
maximum class needs no utility level at all; the other two gain 0.31 and 0.60 of R² from it.

**F6. Λ per class, which is H1's test.** Each class's R² depends only on its own Λ.
- **max**: rises to 0.953 at Λ = 8 and is then **flat to Λ = 2048**. The data put no upper bound on
  its lexical strength; they are consistent with the hard entry of the Λ → ∞ limit.
- **min**: peaks at **Λ ≈ 32** (0.401) and falls away on both sides, to 0.325 by Λ = 512.
- **rel**: peaks at **Λ ≈ 16** (0.800) with the cut between positions 3 and 4, and falls to 0.756.

So a **finite** Λ is required by the minimum and relative classes and not by the maximum class,
which is H1's content: the class whose threshold is the scale's own endpoint behaves as a hard
constraint, and the two classes whose thresholds depend on something unstable do not. The ordering
of the two finite optima is min (32) above rel (16).

**F7. The relative cut.** Best at the boundary between positions 3 and 4, s = 0.625 — just above the
midpoint, which is where the paper puts the class ("clustered mainly on degrees above the
mid-point"). At s = 0.375 the optimum is Λ = 24 (0.799) and at s = 0.875 it is Λ = 6 (0.781), so the
cut and Λ trade off and neither is identified alone.

**F8. The image-type effect: right class, right sign, far too small.** The authors find one credible
image-type effect, and it is the minimum class's, in both experiments. Shape minus artifact, in mean
scale position:

| | max | min | rel |
|---|---|---|---|
| their elicited prior | +0.84 | −1.12 | −0.00 |
| their Experiment 3 | −0.22 | **−1.13** | +0.23 |
| this model, fitted Λ | +0.03 | **−0.16** | +0.01 |

The model puts the effect in the minimum class and nowhere else, which is the empirical pattern, but
at one seventh of its size.

**F9. Why, and what would fix it.** At the fitted Λ the entry has already overridden the prior, so
the prior's own −1.12 cannot reach the belief. The model reproduces the −1.13 only at **Λ ≲ 2**,
where the minimum class's R² collapses (0.19 shape, 0.005 artifact). Split by condition, the two
halves want different lexical strengths: by mean position, **shapes want Λ ≈ 6 and artifacts Λ ≈ 24**;
by R², the artifact half reaches 0.86 at Λ = 24 to 64 while the shape half reaches only 0.24, at
Λ ≈ 0.5 to 1. **No single Λ fits both halves of the minimum class.**

That is H1 in a sharper, within-class form: the same adjectives carry a weaker lexical strength when
predicated of novel shapes than of familiar artifacts — which is what "unstable atomicity" would
say, since what counts as one bump or one stripe is fixed by familiarity with the object. Nothing
else in the model produces the effect: m = 3 and m = 4 leave it at −0.17 and −0.04 (and m = 4 costs
the minimum class two thirds of its R²), and the utility level's amplification of the span-B
component of ℓ₀ − φ_L (Eq. 24) is what flattens the prior's contribution at any m the basis allows.

**F10. What the minimum class actually does, and the model does not.** Both conditions move the
belief up from the prior by about the same amount — 1.19 → 3.29 and 2.31 → 4.42, +2.10 and +2.11
positions — while the model moves it to a place fixed by the entry and Λ rather than by a
displacement. Reproducing a constant displacement is not something Λ can do at fixed θ\*.

**F11. The between-class interaction §5.2 claims is there, attenuated.** The gap between the maximum
and minimum classes is larger in the shape condition than the artifact condition, in the data
(1.32 against 0.41) and in the model (0.61 against 0.42).

**F12. §5.2's and background §1.7's description of the prior manipulation is backwards.** Both call
shapes the impoverished-prior condition and artifacts the rich-prior one. What the authors report
about the elicited priors is the opposite: "artifacts tend to have a less categorical distribution
than shapes, in particular for the dimensions corresponding to absolute adjectives" (9:19), and
their own data bear it out — the shape priors are the peaked ones: the minimum class's elicited
prior has mean position 1.19 for shapes against 2.31 for artifacts, and the maximum class's 4.36
against 3.52. The shape condition is
impoverished in world knowledge and **sharper**, not flatter, in elicited prior. Whatever §5.2 says
about prior sharpness has to be stated on the elicited priors, not on the labels.

**F13. What no longer stands in §5.2's own terms.** The prediction as written is a monotone trend in
the cut's position under a flat prior, reversing under a sharp one. The comparison the data make is
not that: the three classes differ in **which cut** they carry and in **Λ**, and the prior
manipulation is not a sharpening of one prior but two elicited sets. The 2026-09-14 findings stand
(the numbers were θ_u = 1 controls or a carried θ\*; "monotonically" fails; the tilt carries the
contribution). The parity result about κ is untouched.

**F14 (2026-09-17, for S-2). A relative adjective's cut is not identified by the data.** Best R² for
the relative class, each candidate cut with its own Λ scan: midpoint 0.793 (Λ 16), the item's own
prior median 0.795 (Λ 24), its prior upper quartile 0.797 (Λ 16), cell boundary s = 0.375 0.799
(Λ 24), s = 0.625 0.800 (Λ 16), s = 0.875 0.781 (Λ 6). A spread of 0.019 across every plausible
choice, so **t need not be fitted**: stipulating the midpoint costs 0.007 against the best cut.

**F15 (2026-09-17, for S-7). The parity of the three classes' loadings at n = 4**, κ = BᵀWχ:

| entry | cut (s) | tilt | width | \|width/tilt\| |
|---|---:|---:|---:|---:|
| MAX = *all* | 0.875 | −1.33667 | −0.56936 | 0.426 |
| MIN = *some* | 0.125 | −1.33667 | **+0.56936** | 0.426 |
| REL, cut at the midpoint | 0.500 | −1.49985 | **+0.00000** | 0 |
| REL, cut at s = 0.625 | 0.625 | −1.48785 | −0.17284 | 0.116 |

**The maximum and minimum entries share their tilt exactly and differ only in the sign of their
width**, and a midpoint cut is the one entry with no even component at all (the node on the cut
half-weighted, as the 2026-09-14 numerical note says). An antonym's κ is exactly the negative of the
entry's, to 2.2e-16, since B is orthogonal to the constant.

**F16 (2026-09-17, for S-2). None of H2's inventories forces m = 2.** Every one of them is a
complementary pair, so by Appendix C §5 its span modulo the constant is 1, measured as 1 for all
four tested. The model carries m = 2 as a property of the architecture, not because these
inventories demand it. This is not the collapse Eq. (C3) reports for an odd m = 1 basis: the pair's
two loadings are opposite, not equal, so the utility level is not common-mode on them.

**F17 (2026-09-17, the section as S-2 finally scopes it).** The two absolute classes only, 56 of the
96 items, no cut *t* anywhere. R² of our own predictions against their Experiment 3:

| | max | min | both classes |
|---|---:|---:|---:|
| the model at θ\* | 0.953 | 0.401 | **0.804** |
| the tempered control | 0.951 | 0.208 | 0.789 |
| the literal listener | 0.952 | 0.092 | 0.728 |

So the utility level's whole contribution sits in the minimum class, and the maximum class is
indifferent to it (0.952 against 0.953). Λ scanned per class: max reaches 0.953 at Λ = 8 and is flat
to Λ = 2048; min peaks at 0.401 at Λ = 32 and falls to 0.325. Shape minus artifact in mean scale
position: prior +0.84 / −1.12, data −0.22 / −1.13, model +0.03 / −0.16. The gap between the two
classes: data +1.32 (shape) against +0.41 (artifact), model +0.61 against +0.42.

**F18 (2026-09-17, for O14). The parity of the two entries holds only while one θ fixes both ends.**
κ for *some* at n = 4 is (tilt −1.33667, width +0.56936), fixed by the 0 boundary. Moving the 1
boundary alone, with the 0 boundary held:

| θ_A | cut in s | tilt | width | tilt − tilt(*some*) | width + width(*some*) |
|---:|---:|---:|---:|---:|---:|
| 0.50 θ_L | 0.7257 | −1.45665 | −0.31963 | −0.11999 | +0.24973 |
| 0.80 θ_L | 0.8259 | −1.40626 | −0.45378 | −0.06959 | +0.11557 |
| **θ_L** | 0.8750 | −1.33667 | −0.56936 | **+0.00000** | **+0.00000** |
| 1.25 θ_L | 0.9193 | −1.24788 | −0.66040 | +0.08879 | −0.09105 |
| 2.00 θ_L | 0.9800 | −0.86631 | −0.72692 | +0.47035 | −0.15757 |

The identical tilts and cancelling widths are a consequence of θ_A = θ_L, not of anything else, so
the parity paragraph S-7 keeps is exactly the statement O14's instinct doubts. **This measures what
the symmetry rests on; it does not test the instinct, and nothing here says the symmetry accounts
for the mismatch (R16).**

**F19 (2026-09-17, for O14 and O10). The n = 1 degeneracy is a property of the single θ, not of n.**
Building Eq. (A1) with the 0 boundary at −θ_L and the 1 boundary at θ_A, and taking the Gram rank of
the three χ_y as O10 and Eq. (C2) do:

| θ_L | θ_A | n | rank | rank mod **1** | max \|χ_some − χ_all\| | |
|---:|---:|---:|---:|---:|---:|---|
| log 7 | log 7 | 4 | 3 | 2 | 1.0000 | the model |
| 0 | 0 | 1 | **2** | **1** | **0.0000** | O10's degeneracy: the entries coincide |
| 0 | log 7 | 1 | 3 | 2 | 1.0000 | 0 boundary at n = 1, 1 boundary kept |
| 0 | 0.5 | 1 | 3 | 2 | 1.0000 | both moved, still distinct |
| log 7 | 0 | 4 | 3 | 2 | 1.0000 | the 1 boundary at the midpoint |

So **representationally** the user's instinct holds: separate the two boundaries and n = 1 no longer
collapses *some* into *all*, and the inventory keeps the two thresholds Eq. (C2) counts. The last row
is the configuration in which a relative adjective's cut would be θ_A at the midpoint, with the 0
boundary left where n puts it.

**What this does not settle**, and what keeps it an instinct rather than a result:
- Nothing here is dynamical. The user's instinct is that an architecture with an alternatives level
  has different dynamics; no dynamics were run, and none can be until such an architecture exists.
- **Eq. (A2)'s gain.** θ_L is the gain of g_y as well as a cut, so θ_L = 0 zeroes the word-form
  prediction whatever θ_A does. Whether that survives the separation depends on which θ gains which
  row of A, which is undetermined. It is the one obstacle the rank test does not touch.

**F20 (2026-09-21, for O8). The paradigm detail, read off the paper itself.** Checked against
Xiang, Kennedy, Xu & Leffel (2022), *Semantics and Pragmatics* 15(9), Secs. 2.1.1, 2.2.1 and 2.3.1
(PDF from semprag.org; not copied into the repository).

- **Experiment 2 (truth value).** 48 image sets, each paired separately with each member of an
  antonym pair = 96 items. Artifact and shape items were run on **two separate groups**. The items
  "were distributed in a latin-square fashion such that the same participant did not see both
  adjectives that were paired to the same image set", and "each participant, therefore, only saw 24
  trials total".
- **Experiment 3 (posterior degrees).** "The image sets and adjectives used for this experiment, as
  well as the procedure to pair together the images and adjectives and to distribute them among
  participants, were identical to Experiment 2." Separate groups again (67 shape, 68 artifact).
- **So no participant heard both members of a pair about the same images.** Whether a participant
  met both members across *different* image sets is not stated: each pair was used for two image
  sets, and the paper constrains only the same-image-set case.
- **Experiment 1 (priors) used no adjective at all** — "Which of these is the most likely?", one
  choice per image set, no adjective mentioned. The by-item prior is therefore **adjective-free**,
  which is how the audit uses it; the by-adjective figure averages items for visualization only.
  Scale position 1 is the least and 5 the most of the property, which is the authors' own coding and
  is what "in the adjective's own orientation" means.
- **A lexical detail that does not disturb the ensemble.** A few adjectives sit in more than one
  pair (*short* with *long* and with *tall*; *straight* with *bent* and with *curved*), so the
  partner is not a function of the adjective alone. In this phase's representation it makes no
  difference: any minimum-standard partner of a maximum-standard entry is its complement whatever
  the word is, because the ensemble is fixed by class and one θ, not by lexical identity.

**What F20 settles, and what it does not.** It removes one justification and leaves the conclusion
standing, for the reason the user gave on 2026-09-21: *presence in the inventory follows from
exposure in the experiment, but not the converse* — a participant not shown *plain* in the
experiment has still met it elsewhere. So {χ, 1 − χ} **cannot be argued from experimental exposure**,
since the latin square denies it; it is argued, if at all, from the **inventory a speaker of English
has**, which the experiment neither creates nor limits. §5.2 must say it that way.


- **Q7** in `revisions.md`: three of its four choices are now answerable from measurement, and the
  fourth (the empirical-fit paragraph) needs F12 either way.

- **S-1 — settled, option (ii) in effect but bounded.** "the point of H1 is about a fitted Lambda;
  for H1 and only for H1 this is allowed since it is part of the hypothesis's commitment." So Λ is a
  fitted quantity **here and nowhere else**, because H1 is a claim about Λ, and it is labelled as
  fitted where it is printed. Nothing else in §5.2 or Appendix F may be fitted — which is what makes
  S-2 a live question rather than a matter of fitting *t* too.

- **S-3 — settled.** The data live in the repository.

- **S-4 — settled.** n = 4.

- **S-5 — settled, the opposite of the agent's reading.** "do not print published number; any
  published number should appear in the paper with proper citation; the code is only to print our
  own predictions." So Code Cell F prints the model's own quantities only; their LG/QF/ST/hybrid R²
  values are cited in §5.2's prose, and the by-item R² of **our** predictions against their data is
  ours to print.

- **S-6 — settled.** The word budget rises as needed.

- **S-7 — settled, the agent's recommendation.** The parity paragraph stays in §5.2, restated for
  n = 4, with its numbers printed by Code Cell F. Under the scope S-2 sets, what it states is that
  **the maximum and minimum entries differ in the even (width) coordinate alone**: their tilts are
  identical to 0.0e+00 and their widths sum to 0.0e+00 (F15, F17e). The general parity statement —
  that a cut at the midpoint of the log-odds scale would carry no even component at all, measured
  1.2e-17 with the node on the cut half-weighted — is kept as a statement, not as a modelled class.
  The old ratios 0.219 / 0.633 / 1.07 go with the old prediction; they were n = 10 cuts.

- **S-2 — settled: the relative class is not modelled.** The user's reasoning, verbatim
  (2026-09-17):

  > even though we currently model the two endpoint as symmetric to each other, I do not think it is
  > actually the case. Recall our motivation for an alternatives level; under this proposed
  > architecture, the 0 and the 1 would no longer be defined by the same theta, but instead theta_L
  > and theta_A. I think our current model's symmetricity is the culprit of mismatch that we have
  > with Xiang's data. My instinct is that n can be properly represented by the architecture
  > (particularly as one of theta_L or theta_A) once the two thetas are separated from each other.
  > However, we want to avoid making too many promises in the paper over things we haven't
  > implemented yet, so my take is that we point to this intinct and leave it as an instinct. Thus,
  > we do not try to model the relative class with our current implementation.

  And the clarification that followed, verbatim:

  > I need to clarify that theta_L is the lexical level's property, and only theta_A is meant to be
  > the alternative level's property. The lexical level infers the boundary of 0, and the
  > alternative level infers the boundary of 1.

  And the correction that followed, which is what the instinct is actually about:

  > I'm sorry for mispeaking earlier, but I meant the midpoint t of the relative class can be
  > properly represented by one of theta_L or theta_A. As for n, we my instinct is that it is still
  > dependent on theta_L. However, since an architecture with an alternatives level has different
  > dynamics, it is well possible that n=1 no longer causes degeneracy.

  So the quantity the separation would represent is **t**, the relative class's midpoint, not n; n
  stays with θ_L. S-2's decision is unchanged: the relative class is not modelled here.

  Recorded as `agent/decisions.md` **O14**. What follows for this change:
  - **No cut *t* enters the model.** Appendix A's identification argument and its "θ_L enters twice"
    paragraph are untouched, and the objection that motivated S-2 does not arise.
  - **§5.2 still states H2 in full** (the user's first instruction) and says plainly that its
    open-scale half is not tested here, pointing to the instinct. It must not report the relative
    class's 0.80, since that number comes from a configuration the model does not have.
  - **The instinct is stated as an instinct**, once, with no promise attached and no claim that it
    accounts for the mismatch. Placement: the agent recommends the close of §5.2, pointing back to
    §5.1 where an alternatives level is proposed, since θ_A is the quantity that would need a level
    to carry it. Confirm the placement at T10. §5.1 itself gains nothing: naming θ_A among what the
    level "would have to supply" would turn the instinct into a promise.
  - **The parity paragraph is where the symmetry the instinct doubts is actually stated**, which is
    why S-7 keeping it matters more under this scope than it did before.


- **S-1. Is Λ fitted, and if so what class of quantity is a fitted Λ?** The section's Λ numbers come
  from choosing, per class, the Λ that best matches their data. Nothing in this project is fitted;
  the four classes of `agent/agent.md` §3.3 have no room for a fitted parameter, so a quoted best-fit Λ is
  class (e) as things stand. Options: **(i)** quote the whole Λ scan and no single value, which
  keeps §5.2's standing "no fit is offered" sentence true and still carries F6's result (a finite Λ
  is required by two classes and not by the third); **(ii)** declare a fitted quantity as a fifth
  class in `agent/agent.md` §3.3 and record each fitted Λ under it; **(iii)** fix Λ = 8 for every class,
  which loses F6 and most of F4. The agent's reading is that (i) is the only option that leaves the
  rest of the paper's standards intact, but the choice is the user's.

- **S-2. Does the relative class enter at all?** A relative adjective's cut *t* is neither an
  endpoint nor 1/2n, so it is a quantity of the entry that Text cell 3 §2's inventory does not have,
  and Appendix A's identification argument is written for a θ_L that is both the gain of Eq. (A2)
  and the cut of Eq. (A1). Options: declare *t* (which opens A5 and Appendix A's "θ_L enters
  twice"); or restrict §5.2 and Appendix F to the two absolute classes, losing H2's open-scale half
  and the .80 that is the model's best class after the maximum one.

- **S-3. May their data live in the repository?** R² is a statistic of the model **against their
  data**, so Code Cell F cannot print it unless the data are present. Options: **(i)** commit the
  34 KB derived aggregate (96 items × 5 positions: elicited prior, Experiment 3 posterior,
  Experiment 2 judgment, class) with a README giving provenance, licence (CC-BY) and sha256, and
  have Code Cell F read it; **(ii)** embed the 480 numbers in the cell; **(iii)** quote no R² and
  restrict §5.2 to profile comparisons, which are still model-versus-data but need only the six
  class profiles. The agent's reading is (i).

- **S-4. n = 4.** Appendix F respawns the network at n = 4 so that Eq. (A5)'s cells are their five
  scale positions. This is a setting of an existing quantity (class (a)) and needs a agent/decisions.md
  entry saying why 4 and that the default n = 10 is untouched. Confirm.

- **S-5. May a cell print a published number?** The comparison quotes their LG/QF/ST/hybrid R²
  values. Printing a literature value inside a cell is new; the alternative is to cite them in the
  markdown and print only ours. Confirm which.

- **S-6. The word budget.** §5.2 is allocated 200 words (revisions.md §3). Stating H1 and H2,
  the instantiation, the matches and the mismatches will not fit. Estimate 340–380. Either §5
  absorbs it (from §5.1's 350, the only section with slack), or the 3,000 total rises. The user's
  call.

- **S-7. Does §5.2 keep its parity paragraph?** The κ parity result survives (2026-09-14 finding 6)
  but belongs to the old prediction, not to H1/H2. Keep, move to Appendix C, or drop.

**Raised 2026-09-21, SETTLED 2026-09-22 — S-8.** The user asked that **how the evaluation varies with
n** be reported in the notebook and in the paper, the finding currently sitting in
`agent/history.md` §9 (F6–F10, decision **O10**). Two things are
the user's to settle:
1. **Where it goes in the paper.** (a) §4, as a property of the evaluation, since it says which side
   of a crossing the reported verdicts sit on; (b) §5.2, next to H1, since n is what atomicity
   fixes and H1 is about exactly that instability; (c) §5.5 Limits, one sentence. **Recommendation:
   (a) with one clause in §5.2**, because F9 is a fact about the criterion's readings, which §4
   reports, while H1's claim concerns Λ, not n. It costs about 60 words in §4 and 15 in §5.2.
2. **Which cell prints it, and how wide the sweep is.** The side quest measured n at Λ = 8 under two
   priors only. Options: the existing Code Cell A (Appendix A owns θ_L and n); a block in Code
   Cell F, which is being written anyway; or a new cell. **Recommendation: Code Cell A**, since
   Eq. (A5) is where n gets its denotation, and a sweep of n against the two priors already reported,
   at Λ = 8 and at Λ = 512, so the paper can say whether the crossings move with Λ (the side quest
   did not check, and §4.4 now reports at Λ = 512).

**Both recommendations taken, 2026-09-22, with one widening.** (a) §4.2 carries it, as a second
guard beside the softmax-nonlinearity guard, with a clause in §5.2's *Calibrate the claim* bullet;
(b) Code Cell A prints it. The widening: the sweep runs **all four `BASE_WORLD_PRIORS`**, not the
two the side quest used, because the two were `gaussian` and `skewed high` under ad-hoc names and
the inconsistency was itself a `agent/agent.md` §5.5 violation. It cost nothing — the block runs in
under 0.1 s — and it is what exposed the degenerate-ray crossing under `flat` (F7 qualified).

**The budget moved.** S-8 estimated 60 words in §4 and 15 in §5.2. §4.2 took about **90**, because
the finding grew two qualifications the estimate did not anticipate (bracketing, and magnitude), and
a third result (non-separability from Λ) that the side quest had listed as unchecked. §4.2 goes
170 → 260 and the §§3–6 total 3,520 → 3,610, recorded as **R25** in `revisions.md`.

**One instruction overrode part of T14 as written.** The user, 2026-09-22: *"We want q-shift,
q-position, mode shift, and mode position status to be explicitly printed for every (n, Lambda,
ell_0) combination. Whether there is a flip or not is to be clarified in text, not the printed
report."* T14's acceptance clause "the crossings of F9 are **printed** rather than described" is
therefore **superseded**: the report prints per-row *statuses*, and the crossings are described in
Appendix A's prose and in §4.2. The first draft of the block violated this (it carried crossing
language in its header and docstring) and was rewritten.

**Settled 2026-09-21 — S-9. One fitted Λ per class, not per (class, image type).** The user's
reason: a constrained model should carry as few fitted quantities as possible. Fitting per image
type would entail that lexical strength depends on class **and** image type, a stipulation the user
does **not** call implausible; the paper opts out of the extra fit rather than arguing against the
dependence. Consequences for the tasks: **T2 block 4** keeps its per-class scan; **T2 block 5** keeps
the image-type difference as a measured difference, and may print the two best-fitting Λ of the
minimum class (F9: shapes ≈ 6, artifacts ≈ 24) **labelled as a property of the fit, not as a fitted
parameter**; **T10's prose** may never write that Λ is independent of image type — only that no
second Λ was fitted, and why. `agent/decisions.md` **O8**.

- [x] **T0. Checkpoint.** — done 2026-09-22 at `ae2f414`; tree clean but for three untracked backups.
      (The list was written at `acabb7e`; the U0–U14 change and T14–T16 landed in between.)
      **As specified:** **T0. Checkpoint.** `git status` clean, record `git rev-parse --short HEAD`. The tree is clean
      at `acabb7e` as this list is written.

- [x] **T1. The data file** — done 2026-09-22. `data/xiang_2022/` holds `xiang_items.csv` (sha256
      `c23d930d…`, 480 rows, 96 items), `README.md` with the OSF node, the four source files, the
      smoothing rule, CC-BY and the hash, and `check_data.py`, which verifies the hash and reprints
      the six empirical class profiles. **The derivation script does not exist and could not be
      written:** the four OSF files were never vendored and the 2026-09-17 derivation kept only its
      result. The user settled this the same day — ship the aggregate with its provenance — so the
      README says plainly that the hash pins the file and certifies nothing about the derivation
      (`agent/decisions.md` A20). Running the check exposed a defect in the record: **F1's table below is
      internally inconsistent**, its two `shape` rows renormalized while their mean positions were
      not. See the correction under §5.
      **As specified:** **T1. The data file** (S-3 settled: yes). Add the derived aggregate under a new `data/xiang_2022/`
      with `README.md` giving the OSF node, the four source files, the derivation, the licence and a
      sha256 per file; add the derivation script beside it. Acceptance: the README's hashes match,
      and a fresh read of the file reproduces the six class profiles in §5 F1 above.

- [x] **T2. Code Cell F** — done 2026-09-22, cell 23 of `main.ipynb`, 8 blocks, 130 lines of output,
      0.3 s. All eight blocks as specified, with three departures forced by what was found:
      **(i)** the relative class carries no prediction anywhere (S-2/O14), so block 6's
      "between-class gaps" is maximum against minimum and block 3's "overall" pools the two absolute
      classes; **(ii)** the fitted Λ of the minimum class is **48**, not the audit's 32, once the
      absent item is dropped, and the cell prints the **bracket** (32 to 48) rather than presenting
      the argmax as located — R25's lesson applied again; **(iii)** every helper takes *fields*
      rather than utterance names, because `ker χ_all` is a field no utterance names, and block 1
      checks both against `closed_form_fixed_point` and `theta_u_stationary_points` (0.0e+00 on
      each). `code cell 1` untouched, coupling 9 quiet, no figure, no `cost:` line needed.
      **As specified:** **T2. Code Cell F** (S-1 to S-7 settled). A new code cell printing every number §5.2 will quote,
      and nothing else. Its blocks:
      1. **Configuration and self-checks.** n = 4, θ_L = log 7, the five cells and their boundaries;
         the three entries of Eq. (A1) in the adjective's own orientation and the complement that
         each item's antonym supplies; that the audit's closed form equals `closed_form_fixed_point`
         (expect 0.0); that the closed-form θ\* equals a scan (expect ~6e-06) and returns −28.4375
         for the default n = 10 inventory; that a uniform five-cell prior pushes forward to
         [0.193, 0.200, 0.214, 0.200, 0.193]; that the five cells partition the grid to 1e-10.
      2. **The class profiles**, prior / q_lit / model / data, for the two absolute classes by image
         type, with the peak and the mean scale position.
      3. **R²** by class and overall, for the model and for q_lit — **ours only** (S-5). Their
         published values are cited in §5.2's prose and printed nowhere.
      4. **The Λ scan per class**, wide enough to show that the maximum class is flat to Λ = 2048
         and that the minimum class turns over at Λ = 32. Λ is labelled as fitted, and as fitted for
         H1 alone (S-1).
      5. **The image-type difference** per class, in prior, data and model.
      6. **The between-class gaps** by image condition.
      7. **The mismatch quantities**: the minimum class's R², the −0.16 against −1.13, and the
         displacement from prior to posterior in both conditions. Reported, not explained (R16).
      8. **The parity of the two entries' loadings** (S-7): κ for *all* and for *some* at n = 4,
         their identical tilt, their opposite width, and the midpoint statement.
      Constraints: every helper stays local to this cell, so `code cell 1` is untouched and coupling
      9 does not fire; no figure, so the figure baseline is unchanged; any wall-clock line goes
      behind `cost:` (coupling 3). Acceptance: the cell prints every number the drafted §5.2 quotes,
      and no number in §5.2 is absent from it.

- [x] **T3. Appendix F markdown cell.** — done 2026-09-22, cell 22, anchors `appf`, `appf-1`…`appf-6`
      and `codef` at its end; Eqs. (F1)–(F2). Six sections: the two hypotheses, what is instantiated
      and what is not, what is measured, what matches, what does not, and the parity at n = 4. No
      sentence says what any mismatch is due to.
      **As specified:** **T3. Appendix F markdown cell.** Heading with anchor `appf`, the `codef` anchor at its end.
      Content: H1 and H2 as stated by the user; the instantiation (five positions = five Voronoi
      cells at n = 4, the three entries, the complement ensemble); what is measured and how R² is
      computed; then match and mismatch, reported and not explained. Displays, if any, numbered F1,
      F2 … (appendix letters restart, so the body's (1)–(41) is untouched and no renumbering
      question arises). No sentence about what the mismatch is due to.

- [x] **T4. Structure.** — done 2026-09-22. Inserted after Code Cell D at 22 and 23; References moved
      to 24; 23 → 25 cells. ToC regenerated with the eight new rows.
      **As specified:** **T4. Structure.** Insert the two cells after Code Cell D (index 21), before References, which
      becomes index 24; cell count 23 → 25. Regenerate the ToC (cell 0) with rows for 22 and 23 and
      the moved References row. Acceptance: every ToC link resolves and every index in it is right.

- [x] **T5. References.** — done 2026-09-22. Kennedy (2007) and Xiang et al. (2022) added to the
      notebook's References in alphabetical position. **The pending Leffel-versus-Xiang check is
      decided: the manuscript is dropped.** The published 2022 article reports the shapes/artifacts
      contrast itself, so it is cited alone, in `background_sections.md` §1.7 and its reference
      list, and in `sections_3-6.md` §5.2 and its sources.
      **As specified:** **T5. References.** Add Xiang, Kennedy, Xu & Leffel (2022), and Kennedy (2007) if §5.2 names
      the open-scale class it does not model, APA 7th, in alphabetical position. The pending
      Leffel-versus-Xiang check (`background_sections.md` line 612) is decided here. Their LG/QF/ST
      and hybrid R² values are cited in the prose and printed by no cell (S-5).

- [x] **T6. Couplings.** — done 2026-09-22. None of the nine fires: Code Cells 2 and 2b untouched
      (1, 7), the new cell's prefix is `# === Code Cell F:` and not E3's two (2), no wall-clock line
      (3), main executed before appendix_E (4), the dangling-reference check returns `[]` on both
      notebooks with F1 and F2 defined (5), anchors added and ToC regenerated (6), no stdout tee (8),
      `code cell 1` untouched (9). **One new coupling was needed and is recorded as coupling 10:**
      Code Cell F is the only cell in either notebook that reads a file, by a path relative to the
      project folder. E.3 gains Appendix F in its *Unaffected* list.
      **As specified:** **T6. Couplings.** Confirm none fires: E3 diffs Code Cells 2 and 2b only; `code cell 1` is
      unchanged so coupling 9 is quiet; no new printing call in Code Cell 2 or 2b, so coupling 7 is
      quiet. Check whether `appendix_E.ipynb` §E.3 ("claims in main restated") needs a line.

- [x] **T7. Execute** — done 2026-09-22, `6e3326e`. main **0 errors, 8 figures, 14/14, 855 s**;
      appendix_E **0 errors, 5 figures, E2 18/18, E3 PASS on both cells, 1,860 s**. Execution counts
      run 1–10 and 1–5 with no gaps (the §5.1 interrupted-run check). **Diffed against T0's
      `ae2f414`: every difference in either notebook is a `cost:` line, which E3 drops by design,
      and the only new cell is Code Cell F.** Two departures from the recorded baseline, both
      bookkeeping rather than defects, and both fixed in `agent/agent.md` §5.1: main's runtime was "about
      250 s" from 2026-09-14 and is 855 s with every count unchanged, the cells added since
      accounting for it; and E3's line counts are 220 and 261 where the baseline said 203 and 234,
      because Code Cells 2 and 2b have gained printed lines. **What E3 asserts is the shape** — 0
      deleted, 1 changed (the pass count), 4 inserted — and that has never moved.
      **As specified:** **T7. Execute** main, then appendix_E, by `agent/agent.md` §5.1. Acceptance: main 0 errors,
      8 figures, 14/14; appendix_E 0 errors, 5 figures, E2 18/18, E3 PASS on both cells. Record the
      new runtime. Diff every other cell's stored output against T0: only the two new cells may
      differ.

- [x] **T8. agent/agent.md.** — done 2026-09-22. §1's cell map 23 → 25 with rows for 22, 23 and References
      at 24; §2 gains coupling 10 (the data-file path) and a loud dependency (Code Cell F reads
      `evaluation_network` from Code Cell 2); §5.1's baseline updated.
      **As specified:** **T8. agent/agent.md.** §1's `main.ipynb` cell map (23 → 25 cells, the new rows, References at 24)
      and §5.1's baseline. §2 needs no new coupling if T6 holds; if Code Cell F reads the data file,
      add a coupling for that path.

- [x] **T9. agent/decisions.md.** — done 2026-09-22. New **A20** (n = 4, the fitted Λ and its scope, the
      data file and what its hash does and does not certify, the relative class's exclusion, the
      bracket). New register-E entry **E16**, classing every quantity Code Cell F prints and
      recording the absent-item defect. **O13 rewritten**: its audit numbers are marked superseded
      and the printed values take their place. **O8** gains the pointer to what Code Cell F builds.
      **As specified:** **T9. agent/decisions.md.** New entries or amendments for whatever S-1 to S-5 settle: the n = 4
      configuration; the treatment of Λ; *t*, if it enters; the data file and its provenance;
      O13's status. Quantity-trace (register E) entries for every quantity Code Cell F prints, each
      assigned a class under §3.3. O8 gains the pointer.

- [x] **T10. §5.2 prose** — done 2026-09-22, written against the executed output. 400 → **550 words**
      (§§3–6 total → 3,760), retitled *Scale structure: two hypotheses, and where the model matches*.
      The old prediction (the monotone trend in the cut's position, reversing under a sharp prior) is
      withdrawn per F13; the parity paragraph is kept and restated at n = 4. X7's wording constraint
      honoured. **The instinct sits at the close of §5.2, pointing back to §5.1** — the user's choice
      of site, 2026-09-22. Scope-tier row and word table updated; both add up.
      **As specified:** **T10. §5.2 prose**, written against the executed output, not before.
      **Wording constraint from X7 (`exposure_stipulation.md`, applied 2026-09-22).** §5.2 states
      the ensemble as **the inventory's, not the experiment's**. F20 records that Xiang et al.'s
      latin square denies the exposure reading — no participant saw both adjectives of an image set
      — and the user's principle is that presence in the inventory follows from exposure somewhere
      but **not** conversely, so what a participant was shown constrains nothing about membership.
      §5.2 may also say that for these absolute classes, in this phase, $\mathrm{ant}$ coincides
      with $\ker$; it may **not** advance a thesis about antonymy, which is a lexical accident of
      two words sharing a scale and is not an involution (A18). §5.2 goes to about 400 words and the §§3–6 total to 3,200 (S-6). Confirm the instinct sentence's placement with the user. Also
      the §5.2 row of the word table in `sections_3-6.md` lines 81–103 and its scope-tier row at
      line 60.

- [x] **T11. Background §1.7.** — done 2026-09-22. F12's backwards bullet replaced: the manipulation
      is stated as novel versus familiar objects, with the elicited priors' actual direction given
      (artifacts are the **less** categorical). Q3b softened from "§5.2 answers it" to "§5.2 takes it
      up", with the reason.
      **As specified:** **T11. Background §1.7.** The prior-manipulation bullet (F12), and the Q3b sentence softened
      per the 2026-09-14 entry. `background_sections.md` line numbers are one lower than
      revisions.md cites, after R8.

- [x] **T12. revisions.md.** — done 2026-09-22. The §5.2 entry and **Q7 both marked CLOSED**, each
      keeping its old assessment beneath as the record; §8's source row now points at Code Cell F and
      says which audit numbers stay class (e) and reach no prose; §3's budget → 3,760; **R26** added.
      **As specified:** **T12. revisions.md.** Mark the §5.2 entry and Q7 closed by this change; update §8's source
      table so the numbers point at Code Cell F rather than at the audit; clear the audit from the
      class (e) list.

- [x] **T13. Commit** — done 2026-09-22, five commits, one logical change each:
      `c170067` T1 (the data file and what its hash does not certify) · `fc53a3e` T10–T12 (§5.2
      rewritten, the old prediction withdrawn from §5.2, §5.6 and §6 item 4) · `282f5ac` T8–T9 (the
      records, and the absent-data defect) · `ee03438` (E3's drifted baseline counts) · `6e3326e`
      T2–T7 (the two cells, executed and verified). The notebooks went in one commit because E3's
      verification spans both and `agent/agent.md` §4.3 forbids committing half a coupling.
      Checkpoint `ae2f414`; the list was written at `acabb7e`, with U0–U14 and T14–T16 in between.

**Added 2026-09-21 at the user's request (decision O10). Blocked on S-8.**


- [x] **T14. Print how the evaluation varies with n.** — done 2026-09-22, `2068268`. The cell S-8 settles prints, for the priors
      and lexical strengths S-8 fixes: θ_L = log(2n − 1) at each n, θ_u\*, the two q criteria and the
      two mode criteria for *some*, and the κ separation of F10. Acceptance: the numbers of F7–F10
      that the prose will quote are reproduced by the cell (they are class (e) until then), the
      crossings of F9 are printed rather than described, and no figure is added unless S-8 asks for
      one. n = 1 stays rejected by the constructor (F8).
      **As executed:** 80 rows (n × Λ × all four base priors), each printing θ_L,
      ⟨μ_u, Σc⟩, θ_u\*, the q shift, P(all∣*some*), the mode step and the **status of all four
      criteria**; then the κ ladder (F10) and the n = 1 refusal (F8). Two defects in the pre-existing
      block were fixed on the way: the mode shift was measured against the **tempered** fixed point
      rather than **ℓ_0**, disagreeing with Code Cells 2 and 4 (`agent/agent.md` §5.5); and the q shift was
      printed to four decimals, so a status change appeared between two numbers both shown as
      0.0000. F7 is qualified and F9 extended in the side-quest record.

- [x] **T15. The prose** — done 2026-09-22. As specified: at the site S-8 settles; n = 10 is a stipulation (O1), not a neutral choice
      of units; the criteria's readings cross with n; m = 2 and the rank results do not move (F7);
      n = 2 is not degenerate and n = 1 is (F8). Written against T14's output. Whether this entails
      anything about O1 is **not** claimed here.
      **As executed:** §4.2's second guard (about 90 words) and a clause in §5.2. The phrase "the
      criteria's readings **cross** with n" is **not** used: per the user's 2026-09-22 instruction
      and F9-extended, the prose says which criteria *change status* where, that a sweep brackets
      rather than locates the change, and that one such change is a sign flip at −7.593e-07. The
      O1 non-claim is honoured and stated in both `agent/decisions.md` O1 and R25.

- [x] **T16. Records.** — done 2026-09-22. `agent/decisions.md`: O10 gains the pointer to the printed source and its numbers
      leave class (e); O1 gains a line that the reporting exists, since F9 is what makes it
      consequential. `agent/history.md` §9 §4 loses "neither
      question has any prose site" for side quest 2. `thesis_outline/revisions.md`: a site entry and
      a §8 source row.

*Full original:* `git show 200677a:procedure_records/scale_classes_hypothesis.md`

---

<a id="r13" name="r13"></a>

## 13. Λ against ℓ₀: the counterforce, and where ℓ₀ enters

*Was* `procedure_records/ell0_placement_and_counterforce.md`

**Opened** 2026-09-17 20:19 · **Closed** 2026-09-21 13:13 · 29 commits

**Settled** A3, E9, E15; revisions.md U0-U14

**Opened by**

> Before we do T0-T13, we need to clear something else first. Recall that we have made new changes
> to the evaluation since we last edited sections 3 and 4. The new important take-away is this:
> under a strong Lambda, the shift criterion is more robustly met for different priors; this is
> thanks to the mechanism that Lambda and ell_0 are so to speak couterforces to each other. This is
> a commitment that the model makes. We would want to inform the reader more about what this
> commitment concerns:
>
> 1. does this commitment have any parallel in RSA architecures?
> 2. logically speaking, is g_L the only place where ell_0 could enter the model? Of course not! We
> could have placed ell_0 at g_s instead. That would not have allowed ell_0 and Lambda to counteract
> …

#### 4. Findings

- **G1. The placement changes exactly one quantity: the utility level's drive.**
  c_y = BᵀW(ℓ₀ − φ_L) under A, and −BᵀW(ℓ₀ + φ_L) under B. Measured as identities over the three
  entries: `c^A − c^B − 2BᵀWℓ₀` is at most 2.8e-14 and `c^A + c^B + 2BᵀWφ_L` at most 1.1e-14. So
  **the entry enters both placements the same way and the whole difference is the sign the prior
  carries against it**, and that difference is 2BᵀWℓ₀ = (−0.0, −37.1992) at the default settings,
  independent of the utterance.

- **G2. It is not a difference in the belief formula.** At σ_L = σ_S the two give the same φ_S given
  φ_u, to 1.8e-15. What differs is φ_u\* itself (by 12.3997 at θ_u = 1), and through it φ_S\* (by
  3.9996). The user's "not as directly" is the accurate phrasing: ℓ₀ and Λχ_y still oppose each
  other inside φ_S\* under B.

- **G3. Reason (a), made exact.** Under A the opposition is one error unit's activity:
  ε_L = φ_L − ℓ₀ + φ_S computes the difference at a node. Under B, ε_L computes φ_L + φ_S and ε_S
  computes φ_S − ℓ₀ − θ_u Bφ_u; ℓ₀ − φ_L is never any unit's activity and exists only as a
  combination of two residuals. The counterforce is a fact about a node under A and a fact about the
  algebra under B.

- **G4. A third reason, not on record anywhere and stronger than either of the user's.** Under A the
  literal listener is a fixed point of the network: φ_S\* → ℓ₀ − φ_L as σ_S → ∞ (agreement 2.7e-5
  at σ_S = 1e6). **Under B no σ produces it.** σ_S → ∞ gives −φ_L (the entry, prior discarded);
  σ_L → ∞ gives ℓ₀ + θ_u Bφ_u (the prior, entry discarded); ℓ₀ − φ_L is unreachable. §4.1's
  sentence — that q_lit "is a fixed point of this network rather than an external construction",
  which "removes the obvious objection that the baseline was built to be beaten" — is available
  only under A, and the outline states it without knowing it depends on A3.

- **G5. Reason (b) has empirical content.** The two placements are distinguishable as soon as
  σ_L ≠ σ_S: the φ_S difference at a shared φ_u is exactly (σ_L − σ_S)ℓ₀/S. At σ_L = 2, σ_S = 1 the
  measured max is 6.3063 against a predicted 6.3063. Under A the prior travels with the lexical
  channel's precision, under B with the utility channel's, so a later precision-bearing phase
  (Text cell 3 §5: the log σ terms are "carried only to mark where a later precision-bearing version
  would reintroduce them") tests the placement instead of inheriting it.

- **G6. The take-away is placement-dependent.** Shift for *some*, both variants scored against the
  same literal listener ℓ₀ − φ_L, which B cannot itself produce (G4):

  | prior | Λ=8, A | Λ=8, B | Λ=512, A | Λ=512, B |
  |---|---:|---:|---:|---:|
  | Gaussian | +0.0008 | +0.3815 | +0.0071 | +0.0587 |
  | flat | +0.0295 | +0.3159 | **−0.0146** | +0.0071 |
  | Beta(1,3) | +0.0004 | +0.3405 | +0.0089 | +0.0546 |
  | Beta(3,1) | +0.0421 | +0.2016 | **−0.0955** | **−0.0820** |
  | delta-like | +0.0030 | **−0.5067** | **−0.5217** | **−0.9494** |

  At Λ = 512 the conjunction holds under **3 of 5** priors under A (flat, Beta(3,1), delta-like) and
  **2 of 5** under B. The sharper contrast is at Λ = 8, where the anti-exhaustive shift is two to
  three orders of magnitude larger under B (+0.3405 against +0.0004 on Beta(1,3)): the direction
  §4.4 names, and background §1.3 Beat 3 ties to Cremers et al. (2023), is one the model's placement
  suppresses before Λ is raised at all. The A columns reproduce Text cell 4b and Part D in every
  printed digit.

- **G7. How Λ reaches the utility level.** |c_y| under the Gaussian prior for *some*: at Λ → 0 the
  two couplings are exact negatives, (0, −18.5996) and (0, +18.5996); as Λ grows both approach
  −Λ BᵀWχ_y, and |c^A| − |c^B| saturates at +19.88. So the placements agree in the entry's leading
  term and differ in the prior's sign against it, at every Λ.

- **G8. The answer to question 1, in four parts.**
  1. **Λ → ∞ *is* RSA's literal listener.** log L₀ = log P(s) + log⟦u⟧(s), and a hard semantics puts
     log⟦u⟧ ∈ {0, −∞}. φ_S = ℓ₀ − Λχ_y is that with −∞ replaced by −Λ. Text cell 3 §3 item 6 already
     says Λ → ∞ recovers a hard truth-conditional constraint; what is not said is that the object at
     that limit is RSA's L₀. This is the tightest parallel and costs one clause.
  2. **The parallel to c_y is S₁'s utility, not any RSA parameter.** S₁ reads log L₀(s|u), the log
     of the literal posterior; the utility level reads BᵀW(ℓ₀ − φ_L), a linear projection of the
     same log quantity. Under B the level above would read ℓ₀ + φ_L, which corresponds to no RSA
     quantity. **But see P-5:** background line 373 explicitly forbids equating the mapping with
     RSA's social recursion, so this part is not free to state.
  3. **Finite Λ has no single RSA counterpart.** RSA lets prior and semantics trade off with a
     latent variable rather than a strength: lexical uncertainty marginalizes over hard lexica
     (Potts et al., 2016, in the background bibliography); threshold uncertainty infers the cut
     jointly with the state (Lassiter & Goodman — hence Xiang et al.'s LG model, so this touches
     §5.2); wonky worlds (Degen, Tessler & Goodman, 2015) makes *the prior* defeasible instead,
     which is the inversion §1.3 Beat 2 already states. The nearest strength parameter is α, which
     sharpens informativity, not the lexicon. **Nothing in RSA plays the role of Eq. (41)'s
     Λ_crit ≈ α log 2n**, the quantified exchange rate — that is the part of the commitment with no
     parallel at all.
  4. **The placement question itself has a contrastive parallel.** RSA also has a "where does the
     prior enter" degree of freedom and resolves it the other way: P(s) appears in L₀ *and again* in
     L₁ ∝ S₁(u|s)P(s). In this chain ℓ₀ enters once, and the commitment is which map it enters. One
     sentence, stated as a contrast.

- **G9. Nothing here contradicts a settled decision.** A3 is confirmed, not challenged: every
  finding above is a reason for it. Under `agent/agent.md` §3.1 the reasons and the evidence are added to
  A3 as a dated amendment, and A3 is not reopened.

---


##### G10. The warning has an exact form, and it is measured

$B$ is orthogonal to the constant: $B^{\mathsf T}W\mathbf 1 = 9.4\times10^{-17}$ (m = 2, the
constant column dropped in Part A). So the utility level's drive is **invariant to an additive
constant** on the field it reads: adding $3.7\cdot\mathbf 1$ to $\ell_0-\varphi_L$ leaves
$c_{\textit{some}} = (9.119088, -24.367443)$ unchanged to $1.4\times10^{-14}$.

- **The statement.** $S_1$ reads $\log L_0(s\mid u)$, normalizer included. The utility level reads
  $B^{\mathsf T}W(\ell_0-\varphi_L)$: **rank 2, and blind to exactly the direction the normalizer
  lives in.** Two of the scale's coordinates — the tilt and the width of Appendix C — and nothing
  else. That is the warning in its exact form, and it is stronger than a caution: the projection
  discards the one component that makes $\log L_0$ a normalized quantity.
- **The nuance that must not be got wrong.** The invariance is a property of $c_y$, not of the
  model. $\varphi_S^\ast$ is *not* defined up to a constant — Text cell 3 §9.1 establishes there is
  no flat direction, and Appendix D §3's third reading turns on it — because the
  $\sigma_S(\ell_0-\varphi_L)$ term of Eq. (15) carries the constant directly. Say the invariance of
  the *coupling*; never write that the model is constant-invariant.


##### G11. The trade-off survives, but as a property of the plane, not of the five priors

The floors table (Code Cell 4, already printed) gives the least Λ from which each criterion holds at
every larger Λ, by α on Beta(α,1):

| α | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| q shift | 512 | 256 | 128 | 64 | 32 | 32 | 16 | 2 | 2 | 2 | 2048 |
| q position | 2 | 2 | 2 | 2 | 64 | 256 | 512 | 1024 | — | — | — |

The two floors run in opposite directions and cross at α = 16. **§4.5's opposing-floors result is
untouched**, and so is the argument that a drain keyed to the alternative would not consume the
headroom the position criterion needs. What is false is the Part D framing: at Λ = 512 the
conjunction holds for α = 1 to 64 (7 of the 11 rows), because 512 lies above both floors over most
of the range, and among Part D's five priors the position criterion holds under **all five**. So
"prior concentration buys the first and spends the second" is a statement about the **floors**, and
it can no longer be carried by "under every prior tested".


##### G12. The Λ = 512 picture, for the rework

From Text cell 4b, already printed: the q position criterion holds under **five of five**; the q
shift criterion under **three** (flat, Beta(3,1), delta-like); **no prior meets the shift criterion
alone**. So the two conditions no longer separate the rows — the shift criterion is strictly the
harder one, and the three that meet it are the three with the most prior mass on the all-region
(0.0479, 0.1367, 0.9568), the shift deepening with that mass. The anti-exhaustive direction holds
under **two of five** at Λ = 512 (Gaussian +0.0071, Beta(1,3) +0.0089), against four of five at
Λ = 8.

---


- **P-1. Does the paper report the alternative placement with numbers, or state the commitment
  without them?**
  - (i) *Assert only.* §3.2 gains a bullet; no number is quoted; no cell changes. Cheapest; the
    commitment is then unfalsifiable in the text.
  - (ii) **(recommended)** *The structural facts, printed.* The identity c^A − c^B = 2BᵀWℓ₀, the
    node-level statement (G3) and the σ-limit fact (G4) are stated and printed by **Code Cell D**,
    with the prose in a new Appendix D section. The body quotes at most one number.
  - (iii) *The full counterfactual.* Part D under both placements (G6) as well. This is a second
    evaluation of a model the paper does not hold, and it needs its own appendix.
  Recommendation (ii): Appendix D is already the home of the question "which map carries the
  entry into a field", the placement is its sibling question, and (ii) satisfies C6 without
  spending body words.

- **P-2. Where the commitment sits in the body: §3.2 or §3.3?** §3.2 holds the Λ material ("the
  price of a soft lexicon"), §3.3 holds the chain and g_S. Recommendation: **§3.2**, one bullet,
  because the commitment is about Λ against ℓ₀; §3.3's g_S bullet gets a clause pointing to it.

- **P-3. Word budget.** §3 is at 920 and §4 at 950 after R1/S-6, and background §1.3 at 340. The
  commitment needs roughly 90 words in §3.2, 20 in §3.3, 30 in §4.1, and 50 in background §1.3.
  Raise the budget, or trim, and by how much? The §3 word table in `revisions.md` §3 is **not**
  edited until this is answered.

- **P-4. Which of G8's four parts the paper states.** Parts 1, 3 and 4 are safe. Part 2 is P-5.

- **P-5. Is the c_y ↔ log L₀ parallel (G8.2) stated at all?** It is the sharpest parallel and it
  invites exactly the reading `background_sections.md` line 373 tells the writer to block ("do not
  equate this mapping with RSA's social recursion"). Options: state it with that qualification
  attached; state it only in Appendix D, away from the background's framing; or drop it.
  **This one is genuinely the user's call.**

- **P-6. The Λ = 512 headline.** Rebuilding §§4.4–4.5 moves the verdict from "the conjunction holds
  under none" (outline) / "under one" (`revisions.md` §2) to **"under three of five"**. Under
  `agent/agent.md` §5.4 a headline result changing is a stop-and-ask. §5.1, §6 and the background's
  forward pointers lean on the old count. Confirm the new headline sentence before any prose moves.

- **P-7. How A3 is updated.** Recommendation: a dated amendment in place — the user's reasons (a)
  and (b), the third reason G4, the evidence pointer, and an expanded "Depends on it" naming Eq.
  (16)'s c_y, §4.1's baseline sentence and the Λ = 512 result. Not a new entry, and not a reopening
  (G9). Agent decision, pending the user.

---

- [x] **U0. Checkpoint** (2026-09-17). Clean at `b548e0a` when the list was written; clean again at
      `90a9352` before U2.

- [x] **U1. Settle the blocking decisions** (2026-09-17). P-4 and P-5 in §8, P-1, P-2, P-3, P-7,
      P-8, P-9, P-10 in §11, each verbatim. Commit `1c473d8`, `90a9352`.

- [x] **U2. `agent/decisions.md`** (2026-09-17, P-7 = amend). **A3 amended:** the two user reasons dated 2026-09-17, the third
      reason (G4), the evidence line pointing at `agent/audits/2026-09-17-ell0-placement/`, and the
      widened "Depends on it". Add a dated finding under **B1/B2** if P-6 changes the criterion's
      reported scope. Register-E entries for every quantity a cell newly prints (U3), each classed
      under `agent/agent.md` §3.3 — note that variant B's fields are a **counterfactual manipulation
      (C8)**, not a control, since no setting of the model produces them, and C8's wording must be
      used in both the cell's labels and the prose.

- [x] **U3. Code Cell D** (2026-09-17, P-1 = printed by Code Cell D). Appended
      `UtilityPlacementNetwork`, three helpers and `ell0_placement_report`, printing five blocks
      under the heading *Sec. 5: where ell_0 enters*, plus self-checks. Commit `23bdf23`.
      - **Built from 𝓕, not asserted.** The alternative is a subclass overriding `predict_lexical`
        and `predict_state` only, exactly as `TruthSetNetwork` already does in this cell, and it is
        solved by the cell's own `settle_by_newton` on Eq. (13). Its closed form agrees with Newton
        to **3.6e-15**, and its θ\* is **+22.57787** both in closed form and by the cell's
        `learned_by_bisection` on Eq. (20).
      - **Eq. (B2) over given couplings.** `theta_u_stationary_points` builds c_y inline, so a
        local `theta_star_over_couplings` takes c_y as an argument. Fed the model's own couplings it
        returns **−28.43749**, the parent's value, and that check prints before it is used.
      - **What it prints.** (1) the two couplings per entry and the identities c(g_L) − c(g_S) =
        2BᵀWℓ₀ to 2.8e-14 and c(g_L) + c(g_S) = −2BᵀWφ_L to 1.1e-14; (2) **R19's warning** —
        BᵀW1 = (+9.4e-17, −2.6e-17), the constant component ⟨1, ℓ₀ − φ_L⟩_W per entry
        (−154.5617, −107.5217, −154.5617, so it is **not the same for every entry**), and c_y
        unchanged to 1.4e-14 by adding 3.7·1; (3) the σ-limit table; (4) the same-φ_u agreement and
        the (σ_L − σ_S)ℓ₀/S difference; (5) Part D's five priors under both placements at Λ = 8 and
        Λ = 512, scored by the cell's own `criterion_for_some`.
      - **Constraints met.** Every helper is local to Code Cell D; `code cell 1` is untouched, so
        coupling 9 is quiet; no figure, so the 8-figure baseline holds; no wall-clock is printed, so
        coupling 3 does not arise. Every label says *counterfactual manipulation*, never *control*,
        and the two θ_u = 1 rows say "a control" as B4 requires.
      - **A dependency to record in U6/U8:** the block reads `part_d_priors` (Code Cell 2) and
        `STRONG_LAMBDA`, `DELTA_ALL_ALPHA` (Code Cell 2b). Renaming any of them raises `NameError`
        in Code Cell D — loud, not silent, so it is not a coupling of the §2 kind, but it is a new
        cross-cell dependency and belongs in the record.
      - **Verification.** `main.ipynb` re-executed: **0 errors, 8 figures, 14/14, 246 s**. Against
        the checkpoint only two cells differ — Code Cell D (source and output) and Code Cell 2b,
        whose only changed lines are `cost:` wall-clock. Appendix D §§1 and 3 reproduce every stored
        number exactly (θ_u\* −28.43749 under both conventions, Eq. (D3)'s +4.000000, the field
        norms, Eq. (D4)). `appendix_E.ipynb` is **not** re-executed here; that is U7.

- [x] **U4. Appendix D prose** (2026-09-17). New **Sec. 5, "Where ℓ₀ enters"**, with displays
      **(D5)–(D7)**; the body's (1)–(41) is untouched and coupling 5 does not fire. Commit `ccaccd4`.
      - **Content, kept to what the notebook can say and the paper cannot.** The logical space in
        three clauses (a bias belonging to no g is not a prediction and so has no error unit; μ_u is
        in ℝ^m; g_y is out while φ_L is clamped); Eq. (D5)'s Bogacz status, which is Eq. (9)'s, so
        one register entry covers both; Eq. (D6), the alternative's stationary point; Eq. (D7), the
        two coupling identities; then four short paragraphs — the one quantity that differs, what
        Eq. (9) makes available, what the coupling does not carry, and Part D under both. **The
        commitment framing and the reasons are not argued here; they are §3.2's.** Part D's rows are
        noted with our position reserved (composition guide Entry 3b), as Text cell 4b does.
      - **Sec. 4 rewritten** to close Secs. 1–3 and point forward to Sec. 5, instead of reading as
        the appendix's own close. Its "assymetry" typo is corrected in the same sentence.
      - **Appendix retitled**, "why emission is exclusion" → "why emission is exclusion, and where
        ℓ₀ enters", since the appendix now answers two questions about the same map. **Agent
        decision, named to the user, and confirmed by the user 2026-09-21.** Text cell 3's two references to Appendix D stay accurate (one
        already says it derives "ℓ₀'s place here"); cell 0's ToC row still reads "(D1)–(D4)" and
        carries the old title, which **U5** fixes.
      - **One number was quoted before it was printed**, and Code Cell D was corrected rather than
        the prose: block (4) printed the same-φ_u agreement as `0.0000`, so it now prints four
        significant figures (`1.776e-15`, and `6.306` against a predicted `6.306`). Every number
        Sec. 5 quotes is now in Code Cell D's output — checked one by one.
      - **Verification.** `main.ipynb` re-executed: **0 errors, 8 figures, 14/14, 250 s**. Against
        U3's commit, cells 20 (markdown) and 21 differ, and Code Cell 2b's output differs in 12
        lines, every one of them a `cost:` line.

- [x] **U5. Anchors and ToC** (2026-09-18). Commit `4b0eb71`. The `appd-5` anchor was already inline
      in the heading from U4 (coupling 6). Cell 0's Appendix D rows were **derived from cell 20's own
      headings and `\tag{}`s** rather than typed, so the titles and equation ranges cannot drift from
      the appendix: the header row now carries the new title and **(D1)–(D7)**, row 4 the rewritten
      heading, and a new row 5 `(D5)–(D7)`. Only those three lines of cell 0 change. **All 74 ToC
      links resolve** to an inline anchor. `appendix_E.ipynb` names Appendix D once, in a list of
      appendices, unaffected by the title. Markdown only: no execution needed, and the stored outputs
      are those U4 verified.

- [x] **U6. Couplings** (2026-09-18). **None fires.** Commit `84e45e8`. Against the checkpoint
      `b548e0a`, only cells 0, 20 and 21 of `main.ipynb` differ in source; the cell count is 23.
      - **1, 2, 7.** Code Cells 2 and 2b are source-identical to the checkpoint, and their headers
        still carry the exact prefixes `# === Code Cell 2:` and `# === Code Cell 2b:`, which are
        the only things E3 locates main's cells by. E3 never reads Code Cell D.
      - **3.** Code Cell D prints no run-dependent line. **5.** The body's tags are still exactly
        (1)–(41); Appendix D's run (D1)–(D7). **6.** Closed in U5. **8.** Code Cell D does not touch
        `sys.stdout`. **9.** `code cell 1` is source-identical to the checkpoint, so E1 needs no
        mirror. Figures 8 → 8.
      - **E.3 needs no line, and that is now measured rather than assumed.** E.3 lists Appendix D
        as *Unaffected* by the relay, a line written before Sec. 5 existed. Running Code Cell D's
        Sec. 5 report on E1's architecture — E1 for `code cell 1`, E2 and E2b's definitions for
        Code Cells 2 and 2b, Eq. (D5) written at the relay as g_S = ℓ₀ + θ_u r — reproduces **all
        61 lines** of main's stored Sec. 5 output, self-checks included. Script and output:
        `agent/audits/2026-09-17-ell0-placement/relay_check.py`, `relay_check_output.txt`.
      - **Two loud dependencies, for U8 to record.** Neither is a coupling of `agent/agent.md` §2's kind,
        because each fails with an exception rather than silently.
        1. *Names.* Code Cell D now reads `part_d_priors` and `criterion_for_some` (Code Cell 2)
           and `STRONG_LAMBDA`, `DELTA_ALL_ALPHA` (Code Cell 2b). Renaming any raises `NameError`.
        2. *A signature.* `UtilityPlacementNetwork.predict_state` overrides main's
           `predict_state(phi_u, theta_u=None)`. E1's version takes a third argument, `relay`, so
           the override **cannot run on E1 as written** — the relay check above had to restate it
           with E1's signature. If `code cell 1` ever gains that argument, Code Cell D raises
           `TypeError`. `TruthSetNetwork` is not exposed the same way: it overrides only
           `predict_lexical`, whose signature the two notebooks share.

- [x] **U7. Execute** (2026-09-18), main then appendix_E, by `agent/agent.md` §5.1. Commit `bf746b1`.
      **Both at baseline, exactly.**
      - `main.ipynb`: **0 errors, 8 figures, 14/14, 249 s.** Every code cell source-identical to U6's
        commit; against its stored outputs the only differing lines are 12 `cost:` lines in Code
        Cell 2b.
      - `appendix_E.ipynb`: **0 errors, 5 figures, E2 18/18, E3 PASS on both cells, 679 s.** Code
        Cell 2: 203 lines identical, 0 deleted, 1 changed (the pass count), 4 inserted (the relay's
        checks). Code Cell 2b: 234 identical, none changed. Against the committed appendix_E, the
        only differing lines are 12 `cost:` lines in E2b.
      - Over the whole change (checkpoint `b548e0a` to here), the only stored output that differs
        in anything but wall-clock is Code Cell D's, which is the one U3 and U4 set out to change.

- [x] **U8. `agent/agent.md`** (2026-09-18). Commit `1320fa1`.
      - **§1 cell map.** The Appendices A–D row now names "where ℓ₀ enters (Sec. 5, Eqs. (D5)–(D7),
        decision A3)". The cell count stays 23 and the Code Cells A–D row stays accurate.
      - **§2, the two loud dependencies from U6**, recorded under a new *Loud dependencies* paragraph
        after coupling 9, explicitly marked as not couplings of §2's kind.
      - **§2 coupling 9 corrected — a pre-existing inaccuracy found while writing the second
        dependency.** It said every `def` in `code cell 1` appears verbatim in E1. Measured: 24 of 30
        do; `__init__`, `predict_state`, `residuals`, `free_energy`, `infer` and `theta_u_gradient`
        carry the relay in E1. The "878 of 912 lines" figure beside it is right (re-measured). The
        correction matters because coupling 9 also instructs mirroring **by lifting the source
        verbatim**, which inside those six would delete E1's relay; the item now says so.
      - **§5.1 unchanged.** 249 s and 679 s against the stated "about 250 s" and "about 710 s", with
        every count identical.

- [x] **U9. §3 prose** (2026-09-18, commit `d667600`). `sections_3-6.md` §§3.2–3.3 only; headings raised to P-3's 270
      and 255. No number is quoted in either section, so C6 does not arise.
      - **§3.2, "The price of a soft lexicon"** now names the Λ → ∞ object as RSA's L₀ (G8.1), and
        defines ℓ₀ in place, since §3.2 is its first use in the outline.
      - **§3.2, a new bullet: the commitment (R18).** The contest between Λ and ℓ₀ is staged at one
        error unit because ℓ₀ sits in g_L; Eq. (D5) is as local and has the same Bogacz status, so
        locality does not decide it (A3). The three reasons, one clause each: (a) cleaner, in G3's
        exact form; (b) the counteraction hypothesis, with G5's empirical content; the agent's
        fixed-point reason (G4), tied to §4.1. It closes on Eq. (D7) and points to §4.4, and calls
        the Eq. (D5) rows a counterfactual manipulation (C8).
      - **§3.3, the g_S bullet** says g_S carries nothing else and ℓ₀ enters at g_L. **A
        pre-existing Entry 5 slip fixed in passing:** the bullet used c_y (Appendix B's condition)
        before anything defined it; it now glosses c_y in place.
      - **§3.3, a new bullet: the projection and its warning (R19)**, in G10's exact form, with the
        coupling/model nuance. Two calibrations under composition-guide Entry 2: the utility level's
        drive is described as each utility unit's own afferent sum (Eq. 19), so the reading is
        local; and ℓ₀ − φ_L is log L₀ only with −∞ softened to −Λ, so the parallel says so.
      - **One agent addition, flagged in the bullet:** the sentence that RSA's informativity runs on
        the normalizer (for two utterances true at one state, S₁'s preference comes from their
        normalizers alone, cost aside). It follows from §1.2's three equations, so it quotes no
        number, and it makes concrete why forgetting the difference is dangerous. The bullet names it
        as the first to cut.
      - **Not done here, by the plan:** G8.3 (no RSA counterpart to a finite Λ; nothing plays
        Λ_crit) and G8.4 (P(s) in both L₀ and L₁) go to the background (U11). The outline's own
        word table and §3 heading still carry pre-R1 figures; replacing them is `revisions.md` §4's
        "Word allocation table" entry, which no U task owns.

- [x] **U10. §4.4 and §4.5, rebuilt on Λ = 512** (2026-09-18, commit `bab65cc`). `sections_3-6.md` §§4.1, 4.4, 4.5;
      headings to P-3's 140, 285, 255. No new code: every number is in the stored output of Code
      Cells 2, 2b or 4, checked by script against the outputs, not against the text cells.
      - **§4.1.** The A3 clause (G4): q_lit is a fixed point **because** ℓ₀ enters at g_L. The
        renamings (literal listener, tempered control) come in with it, because §4.4 now uses them
        and Entry 5 needs them defined first; DEC5's sentence goes in with a writer's note that it
        does not contradict U9's §3.2 (L₀ only as Λ → ∞, a limit and not a setting).
      - **§4.4 "The five priors".** Text cell 4b's table with tempering and utility columns; the
        conjunction under three of five, position under five, nested among these rows and not on
        the plane; the Λ = 8 contrast in one bullet (P-10), placing the change in the utility
        level's contribution, the one quantity the placement changes (Eq. D7), and the prior
        mattering less (contrasts agree to 0.0001 against 0.0575); P-9's two counts; the Cremers
        guards; the Eq. (23)–(24) mechanism.
      - **§4.5.** 33 cells, band (1,512)–(128,2048); the floors as the source of the trade-off
        claim (P-8); the V under both read-outs (R14); Eq. (41) as the exchange rate of §3.2's
        contest; spread D and the least-|θ_u| sentence at the printed values.
      - **Three things the plan had wrong, found against the printed rows** (details in
        `revisions.md` §4's §4.4 entry): (1) the utility level's contribution is **positive under
        Beta(1,3) at Λ = 512** (+0.0024), so "negative under all five" and item 1's Cremers guard hold
        at Λ = 8 only; (2) "four of five at Λ = 8" is really **all four priors with a Λ = 8 row**, the
        delta-like prior having none; (3) raising Λ **removes** the anti-exhaustive direction under
        flat and Beta(3,1) but **enlarges** it under Gaussian and Beta(1,3), so §10's gloss on P-9
        ("something raising Λ removes") was half true. P-9's decision itself, both counts in one
        sentence, stands and is applied. Also corrected: the floors cross between α = 8 and 16; the
        Eq. (41) match is 4.1%, not 4%.
      - **Deliberately not carried:** Text cell 4b's claim that every θ\* at Λ = 512 sits in
        Eq. (24)'s saturation (no cell prints it for the four diffuse rows); item 1's delta read-out
        results (they need §3.6 first).

- [x] **U11. Background §1.3** (2026-09-18, commit `4510beb`). `background_sections.md` only.
      - **Beat 2** gains G8.1 (the hard limit is L₀, a forward pointer), G8.4 (P(s) in L₀ and again in
        L₁; the prior enters this model once, and the commitment is which map), G8.3 (latent variables,
        not a strength: lexical uncertainty, threshold uncertainty, wonkiness; nothing plays the
        override law), and R19's foreshadowing with the warning in the same sentence and the
        coupling/model guard. All in Beat 2, not §1.2, because §1.3 carries P-3's added budget.
      - **Beat 3 (V11, taken here because it is the same subsection)**: pointer to §4.4, both counts
        as U10 corrected them, the tempering named, "corroboration" and the drain dropped (R7).
      - **Headings and totals** moved by P-3's +75: §1.3 415, Part I 2,110, target 3,670.
      - **Reference added:** Lassiter & Goodman (2017), *Synthese*, marked [verify], including
        whether Xiang et al.'s LG model builds on it or on the 2013 SALT paper.
      - **Found: α names two quantities** — RSA's speaker optimality (§1.2) and the Beta concentration
        of Eq. (41). The background states the override law in words; the clash is `revisions.md`
        **Q8**, open, for the user.
      - **Found for U12:** Beat 1's "redeployment" bullet says human robustness to prior concentration
        is "precisely the profile a drain scaling with prior mass on the all-region cannot produce" and
        flags it forward to §5.1. That is the trade-off claim in another form, and after P-8 it must
        point at §4.5's floors or go.

- [x] **U12. The verdict sites** (2026-09-18, commit `7f03135`). Against §9's table:
      - **V1**, central claim: the verdict on Λ = 512 and the plane, then R2's list with P-8's floors
        argument as its last item, marked argued and not measured; "shape of its absence" withdrawn.
      - **V2**, Tier A criterion row: reworded as planned.
      - **V7, V8**, §5.1: the two bullets become one (P-8 (i)), stated on §4.5's floors.
      - **V9, V10**, §6: item 1 flags the placement as a commitment; item 3 rewritten. Heading 165.
      - **Background Beat 1** (found in U11): the "drain scaling with prior mass" line now states the
        rising floor (§4.5) and points to §5.1's argument.
      - **Already done or elsewhere:** V4–V6 (U10), V11–V12 (U11); V3 and V14 are not R20's; V13 is
        U13's. A grep for the old headline's phrases ("every prior tested", "four of five", "under
        none", "exactly one condition", "shape of its absence", "only one of the two") finds only
        the sentences in §4.5 and §5.1 that bar the phrase; the outline's word table still titles
        §4.4 "One condition, every time", which U13 replaces.

- [x] **U13. `revisions.md`, the outline's table, and the stale pointers** (2026-09-21, commit `1bdeeea`).
      - **`revisions.md`.** R18–R20 and §3's table were already in place from U1. Now: the
        2026-09-15 note in §2 is **closed** and its table re-scoped as the 2026-09-13 record rather
        than the paper's evidence (site **V13**); §8's ℓ₀-placement row names **Code Cell D's Sec. 5**
        as the source and drops class (e), keeping the audit as the derivation; the scope-line and
        word-table entries in §4 are marked applied.
      - **`sections_3-6.md`.** The scope line reads 3,450 and names Code Cells A–D. The word table is
        replaced by §3's, with a "was" column and a note saying which sections have bodies written to
        the new budget. Headings brought into line: §3 1,085, §3.4 230, §4 1,020, §4.3 70, §5 1,180,
        §5.1 350, §5.2 400. **The renumbering is applied**: Limits → §5.5, Predictions → §5.6, with
        the three references in the scope tiers and one in `background_sections.md` (commitment 3)
        following. §§3.6, 4.6, 5.3 and 5.4 appear in the table with no bodies yet, and the note says
        so; the central claim's pointer to the new §5.3 now works.
      - **`agent/decisions.md` A3.** The Evidence line no longer says the numbers are "to be printed" or
        class (e): Code Cell D prints them (U3, `23bdf23`), and the audit is named as the derivation.
      - **Not done, and not U13's:** the outline bodies whose budgets moved under R1–R17 but whose
        text U9–U12 did not touch (§3.4, §4.3, §5.1, §5.2, §5.5, §5.6). The table's note flags them.

- [x] **U14. Close the change** (2026-09-21, commit `a580599`). One logical change per commit throughout; every task
      line above carries its hash. The closing checklist of `agent/agent.md` §6, item by item:
      - **Bogacz.** One new operation in the change, Eq. (D5), and it has Eq. (9)'s status, an
        instance under restriction (A3, D3). No divergence entry is needed.
      - **Quantities.** **A gap found and closed here:** U2 required Register-E entries for
        everything Code Cell D newly prints, and U3 closed without writing them. `agent/decisions.md`
        now carries **E15**, classing the couplings and identities (a), BᵀW1 and the constant
        component (a), the σ-limit and same-φ_u blocks (a) with their two σ controls and the θ_u = 1
        control labelled, Part D under both placements (b), and Eq. (D5) itself as a counterfactual
        manipulation (C8). **Nothing in the change is class (e).**
      - **Decisions.** A3 amended (U2) and its Evidence line corrected (U13); R18–R21 in
        `revisions.md` §1; the agent decisions named to the user as they were made (Appendix D's
        retitle in U4, the §4.1 renamings in U10, the normalizer sentence in U9). **Q8 settled by
        the user 2026-09-21: RSA's parameter is α_rsa** → R21, applied in `background_sections.md`
        §§1.2 and 1.3. The notebooks never write RSA's α, so neither changed.
      - **Mirror.** `main.ipynb` is 23 cells; Code Cells 2 and 2b keep the exact `# === Code Cell 2:`
        and `# === Code Cell 2b:` prefixes E3 locates them by; `code cell 1` untouched since the
        checkpoint, so coupling 9 stays quiet.
      - **Execution.** Neither notebook has changed since **U7** (`bf746b1`), which ran both at
        baseline: main 0 errors, 8 figures, 14/14, 249 s; appendix_E 0 errors, 5 figures, E2 18/18,
        E3 PASS, 679 s. U8–U14 touched no notebook, so nothing needed re-running.
      - **Numbers.** Re-checked by script at close: the 68 decimal figures in everything U9–U13
        wrote (the central claim, §§3.2–3.3, 4.1, 4.4, 4.5, §5.1's new bullet, §6, background Beat 2
        and Beat 3) all appear in the stored output of a code cell. C6 holds.
      - **Anchors and numbering.** All 74 ToC links resolve; the body's tags run (1)–(41) complete;
        Appendix D's run (D1)–(D7).
      - **One deviation, reported rather than repaired.** The ten commits from U9 to U13 carry the
        subject line and the attribution but not `agent/agent.md` §4.3's `Why:` and `Verified:` lines;
        U0–U8's commits do. The history is not rewritten for it (that needs the user under §4.5);
        this entry is the record that the tasks were prose-only and that no notebook was executed
        for them.

      **The change is closed.** U4's retitle of Appendix D was **confirmed by the user on
      2026-09-21**, so nothing from this change is left hanging. What it does not touch is the
      standing list of open decisions in `agent/decisions.md`, which the user worked through on
      2026-09-21: O4 deleted, O9 settled, O10, O13 and O14 addressed, leaving **O1, O2 and O8**
      (and O3, still open by the user's own earlier choice). `revisions.md` §7's Q1–Q8 are all
      resolved. Next is **T0–T13** of `agent/history.md` §12.

---

- **P-8. What replaces the trade-off claim, and where it is sourced.** The claim "prior
  concentration buys the first condition and spends the second" motivates the drain keyed to the
  alternative, and it appears at V7 and V9. By G11 it is true of the **floors** and false of the
  five priors. Options: (i) restate it on the floors — §4.5's own result, unchanged — and drop
  "under every prior tested" wherever it appears; (ii) withdraw it entirely and let R2's complexity
  argument carry §5.1 alone; (iii) keep it only inside §4.5 and let §5.1 and §6 point there.
  **Recommendation (i)**, because the result it rests on is untouched and printed, and because
  removing it would leave §6 item 3 with nothing to say about what a level would change. This
  rewrites an interpretive argument, so under `agent/agent.md` §5.4 it is the user's.

- **P-9. Which Λ the anti-exhaustive count is stated at** (V5, V8, V11). Four of five at Λ = 8, two
  of five at Λ = 512. Stating it at Λ = 512 is consistent with the rest of §4.4 and makes the
  direction **something raising Λ removes**, which is R18's counterforce doing visible work — but it
  weakens the Cremers tie, which background §1.3 Beat 3 offers as "a second, independent reason".
  Options: Λ = 512 only; Λ = 8 only, labelled; or both, as the contrast. **Recommendation: both**,
  in one sentence — it costs about 15 words and it is the cleanest demonstration of the commitment.

- **P-10. Whether §4.4 reports one Λ or two.** The notebook keeps both (Part D at Λ = 8, Text cell
  4b at Λ = 512). Reporting only Λ = 512 is cheaper and is where the verdict now lives; reporting
  both is what makes the counterforce visible in the evaluation rather than only asserted in §3.2.
  **Recommendation: the Λ = 512 table, with Λ = 8 as a one-line contrast**, which resolves P-9 the
  same way and joins P-6 to R18.

**Tasks these change.** U9 gains the P-5 statement in §3.3 and the exact warning of G10; U11 gains
the background foreshadowing and the same warning; U12 is no longer a sweep for stragglers but the
worked list V1–V13 above; U10 absorbs V4–V6.

*Full original:* `git show 066f042:procedure_records/ell0_placement_and_counterforce.md`

---

<a id="r14" name="r14"></a>

## 14. One name for the scale's resolution, and what fixes it

*Was* `procedure_records/resolution_naming.md`

**Opened** 2026-09-21 13:25 · **Closed** 2026-09-22 14:36 · 5 commits

**Settled** O1

**Opened by**

> We currently don't have an answer for what fixes delta since we don't include predicates with
> unstable atoms as one of the modeled cases in this phase; in addition, for subsequent phases, I
> don't think we will fix delta at all, it should be a read-out that is derived from a learned
> theta_L. Also, unless the name comes from Xiang's papers, I don't think we should give it a
> separate name from n, since they are essentially the same quantity.

- [x] **N0. Checkpoint** — clean tree at `bc97d29`.
      *(orig:)* **N0. Checkpoint** (`agent/agent.md` §4.2). Record `git rev-parse --short HEAD`.

- [x] **N1. Appendix A (S1)** — done. Eq. (A6) and every δ removed; the gradable case folded under Eq. (A5) as *the same formula, a different source for n*; the open part replaced by O1's decision — this phase stipulates n and models no unstable-atom predicate, the two candidate readings are stated with the position reserved, and a later phase reads n off a learned θ_L rather than fixing it.
      *(orig:)* **N1. Appendix A (S1), markdown.** Under Q-N1(i): Eq. (A6) is removed and its content folded
      into Eq. (A5)'s discussion — the two-part gloss of n, the non-integer reading, the grid cap
      stated once as n < 202.21, and the observation that a counting predicate and a gradable one
      differ in where n comes from and not in the formula. **The open-part paragraph is replaced by
      O1's decision**: this phase stipulates n and says so; the two candidate readings (constant in
      s, constant in ζ) are kept as the statement of what a resolution could mean, with our position
      reserved (Entry 3b); and the position for the next phase is stated — n is not a parameter to
      fix but a **read-out of a learned θ_L** by Eq. (A5), which Eq. (A4) says this phase cannot
      learn while φ_L is clamped. No verdict on which reading is right.

- [x] **N2. Code Cell A (S2)** — done; heading now *(Eq. A5)* and the δ cap line dropped.
      *(orig:)* **N2. Code Cell A (S2).** The δ line goes; the n cap stays. The block heading becomes
      *Eqs. (A5)* rather than *(A5-A6)*. No number that any prose quotes is removed except 0.004945,
      which N1 removes from the prose in the same change.

- [x] **N3. `code cell 1` (S3) and E1 (S4)** — done, mirrored; coupling 9 verified by AST.
      *(orig:)* **N3. `code cell 1` (S3) and E1 (S4).** One comment, mirrored. **Coupling 9 fires**: the two
      cells stay source-identical in this comment, and E1's relay arguments are untouched.

- [x] **N4. ToC (S5)** — (A1)–(A5); all 74 links resolve.
      *(orig:)* **N4. ToC (S5).** Appendix A's row → (A1)–(A5), derived from the cell's own tags, not typed.
      Re-check that all 74 links resolve.

- [x] **N5. Couplings** — verified: tags 61 → 60, exactly {A6} removed, the remaining sequence identical so nothing renumbered; no anchor changed; E3's prefixes untouched.
      *(orig:)* **N5. Couplings.** 5 (equation numbers: (A6) removed, nothing renumbered, no body tag moves),
      6 (anchors), 9 (N3), and E3's prefixes untouched.

  **N5 WAS INCOMPLETE — found 2026-09-22 by an audit the user asked for, and fixed the same day.**
  The check recorded above verified the **supply** side only: that the A6 tag was gone and nothing
  renumbered. It never asked the other question, whether anything still **cites** (A6). Four live
  citations survived the change:
  | Site | Text |
  |---|---|
  | `main.ipynb` cell 5, `code cell 1` docstring | "denotation (Eqs. A5-A6)" |
  | `appendix_E.ipynb` cell 2, E1 | the same, mirrored |
  | `thesis_outline/sections_3-6.md` scope-tier table | "Eqs. (A5)–(A6)" |
  | `thesis_outline/sections_3-6.md` §5.2 setup bullet | "(Eq. A6)" |

  The first two are a **second** A6 reference inside the same docstring N3 edited: S3 recorded one
  comment ("1/delta for a JND delta (Eq. A6, Appendix A)") as the site, that one was removed, and
  this one was not surveyed. N3's own verification, "coupling 9 by AST", compares the two notebooks
  **to each other**, so a defect identical in both copies passes. The last two were never in the
  S1–S8 table at all, which recorded §3.3 (S6) as the outline's only δ site — the same survey gap
  that produced the six missed δ sites N7 had to clean up.

  Fixed: all four now read Eq. (A5), and §5.2's sentence is rewritten to N's own position — the
  gradable case is *the same* Eq. (A5) read with a real n, not a different equation.
  `agent/agent.md` coupling 5 now requires the `cited` ⊆ `defined` direction and carries a check that
  spans both notebooks. **Lesson:** a mirror check cannot catch a defect that is mirrored, and a
  removal check cannot catch what still points at what was removed.


- [x] **N6. Executed** (shared with HA10d): main 0 errors, 8 figures, 14/14, 837 s; appendix_E 0 errors, 5 figures, 18/18, E3 PASS both, 1872 s. Only the expected lines moved.
      *(orig:)* **N6. Execute** main then appendix_E (`agent/agent.md` §5.1). Acceptance: main 0 errors, 8 figures,
      14/14; appendix_E 0 errors, 5 figures, E2 18/18, E3 PASS. The only stored-output change should
      be Code Cell A's two lines and `cost:` lines.

- [x] **N7. Prose and records** — done, plus the six missed sites above. `agent/agent.md` §5.5 gains a general rule rather than a one-off: *one quantity, one name* — the resolution is n and never δ, "delta" being reserved for the delta read-out and the delta-like prior.
      *(orig:)* **N7. Prose and records.** `sections_3-6.md` §3.3 (S6) drops the δ clause and states the
      two-part gloss of n in one sentence; `scale_classes_hypothesis.md` §2 (S7) reads n for δ, which
      also makes H1's wording match S-4's n = 4; `agent/decisions.md` O1's 2026-09-15 finding (S8) reads n;
      `agent/agent.md` §5.5's naming list gains the one-name rule if it is the kind of clash that list
      records.

- [x] **N8. Commit** — done.
      *(orig:)* **N8. Commit**, one logical change per commit, hashes recorded above.

**Sequencing note (2026-09-21).** `agent/history.md` §15 (X0–X5, decision O2)
is approved and waiting too. It touches cells 16 and 4 where this list touches 14, 15, 5, 0 and E1,
so the two do not collide, and N6's execution would cover both. Running them in one pass saves an
`appendix_E.ipynb` run of about 11 minutes.

---

*Full original:* `git show 2caaa84:procedure_records/resolution_naming.md`

---

<a id="r15" name="r15"></a>

## 15. The exposure ensemble, stated as a stipulation: its weights and its membership

*Was* `procedure_records/exposure_stipulation.md`

**Opened** 2026-09-21 13:38 · **Closed** 2026-09-22 11:26 · 4 commits

**Settled** O2 (settled), A18, O8's ensemble half

**Opened by**

> go with (a). Again, I think this is essentially the same philosophy as fixing all sigma at 1.


Working record for the change the user approved on 2026-09-21, settling `agent/decisions.md` **O2** (the
ensemble's **weights**) and, from the same day, **A18** and **O8**'s ensemble half (its
**membership**). Pattern: `agent/agent.md` §5.3.

**Task IDs here are `X0`–`X8`.** `N0`–`N8` (`resolution_naming.md`) and `T0`–`T16`
(`scale_classes_hypothesis.md`) are live at the same time; the prefixes keep them apart.

**Status, 2026-09-22: APPLIED.** All nine tasks closed; commit recorded at X5 below. Markdown
only, so no coupling fired and neither notebook was re-executed — verified rather than assumed
(X4). One correction to this record's own site table: Y2's pointer said "Text cell 3 §3, item 3",
but the σ sentence and the "exposure ensemble" clause are in Text cell 3's **preamble** items 3 and
6, not in §3, whose item 3 is the utility basis $B$.

---

#### 1. The decision, in the user's words (2026-09-21)

> go with (a). Again, I think this is essentially the same philosophy as fixing all sigma at 1.

Option (a) of the four put to them: **stipulate uniform p(y) and label it**, rather than argue it
from a principle, fit it to corpus frequencies, or add a sensitivity sweep. Recorded as
`agent/decisions.md` **O2**, settled.

---

#### 2. Why the σ parallel is the right frame, checked

Text cell 3 §3 item 3: "At this phase, the model does not implement any precision inference. Hence,
every variance (σ) is fixed at 1. The value is the multiplicative identity because σ weights a
synaptic connection, so fixing every σ at 1 assigns equal weight to every connection." Text cell 3
§6 keeps the log σ terms "only to mark where a later precision-bearing version would reintroduce
them".

The parallel is exact on three counts, and the prose should use it rather than invent a new frame:

1. **The reason is the same.** A quantity the phase does not model (precision; exposure statistics)
   is fixed at the value that treats every channel, or every utterance, alike.
2. **The stipulated value is the one that makes the quantity vanish from the formula.** σ = 1 gives
   ε_y = r_y and constant log σ terms; uniform p(y) turns 3·E_{p(y)}[c_y] into the bare sum Σ_y c_y
   that Eq. (B3) already writes.
3. **Both are marked for a later phase**, not hidden: precision-bearing for σ, frequency-bearing for
   p(y).

**The one asymmetry, to be stated and not smoothed over.** σ is a variable in the code with a
default of 1, so a precision-bearing phase changes defaults (D11 covers σ ≠ 1). p(y) is not a
variable at all — it is implicit in the batched sum — so a frequency-bearing phase adds a weight
vector. Appendix B's per-presentation check (the batched and per-presentation flows agree to
3e-4) is where that would be felt, since it is exactly the place the ensemble is visited one
utterance at a time.

---

#### 3. Sites

| # | Site | What changes |
|---|---|---|
| Y1 | `main.ipynb` cell 16, Appendix B, the "prior over utterances" sentence | It states the fact and stops. It gains the stipulation, the σ parallel in one clause, and what a later phase would add (a weight vector, not a default) |
| Y2 | `main.ipynb` cell 4, Text cell 3 §3 | Item 3 fixes σ; the exposure stipulation belongs beside it, one sentence, so the two stipulations of the phase are read together. Item 6 already lists "the exposure ensemble" among what fixes θ_u\*, and gains "uniform at this phase" |
| Y3 | `thesis_outline/sections_3-6.md` §5.6 | The exposure prediction reads as a prediction **about departures from a stipulated uniform**, which is what makes it a prediction at all |
| Y4 | `thesis_outline/sections_3-6.md` §5.5 Limits | One clause: results are reported at uniform exposure; a frequency-bearing version is not built |
| Y5 | `thesis_outline/revisions.md` | A site entry for Y3 and Y4, so the outline pass picks them up |
| Y6 | `agent/decisions.md` | O2 settled (done 2026-09-21); A14's "see O2" pointer still reads correctly |

**No code changes and no numbers move**, because uniform is what the code already computes. Nothing
here is printed, so C6 does not arise and neither notebook is re-executed for this change alone.

---

#### 4. Tasks, in order

- [x] **X0. Checkpoint** — clean tree at `f64d32e` (2026-09-22).
      *(original:)* **X0. Checkpoint** (`agent/agent.md` §4.2). Record `git rev-parse --short HEAD`.
- [x] **X1. Appendix B (Y1)** — done. The stipulation and the σ parallel sit with the prior-over-utterances sentence; the asymmetry went to the per-presentation passage instead, since that is the place it would be felt. No claim about how far a non-uniform p(y) moves θ\*.
      *(original:)* **X1. Appendix B (Y1).** The stipulation, the σ parallel, the later-phase note, and the
      asymmetry of §2 in one short passage. It does **not** claim how far a non-uniform p(y) would
      move θ_u\*; that was option (d) and was not adopted. Position reserved (composition guide
      Entry 3b).
- [x] **X2. Text cell 3, preamble items 3 and 6 (Y2)** — done; see the site correction above.
      *(original:)* **X2. Text cell 3 §3 (Y2).** One sentence beside item 3, in item 3's own register, and the
      "uniform at this phase" clause in item 6. No new equation and no new notation: p(y) is already
      named in Appendix B, and if the sentence needs it here it is defined at first use.
- [x] **X3. The outline (Y3, Y4) and `revisions.md` (Y5)** — done: §5.6's exposure prediction now reads as one about departures from a stipulated uniform, §5.5 Limits carries both stipulations, and **R24** records the change.
      *(original:)* **X3. The outline (Y3, Y4) and `revisions.md` (Y5).** Written after X1 and X2, so the paper's
      wording follows the notebook's.
- [x] **X4. Couplings** — confirmed, not assumed: three markdown cells changed and no code cell; equation tags 61 → 61 with none added or removed; no anchor added or removed; stored outputs 41 → 41. So couplings 5, 6 and 9 are quiet, E3 cannot fire, the ToC is unaffected and **no execution is needed**.
      *(original:)* **X4. Couplings.** None is expected to fire: markdown only, no tag added, no anchor added,
      `code cell 1` untouched, E3 unaffected. Confirm rather than assume, and confirm the ToC needs
      no change (no heading and no equation range moves).
- [x] **X5. Commit** — done.
      *(original:)* **X5. Commit.** One logical change per commit, hashes recorded above. **No execution**, so the
      message says `Verified: not run`, with the reason.

**Sequencing note.** If this list runs in the same pass as `resolution_naming.md` N0–N8, X1 and X2
touch cells 16 and 4 while N touches 14, 15, 5, 0 and E1, so nothing collides; N6's execution then
covers both, and X5 folds into N8. Run alone, this change needs no execution at all.

---

#### 5. The membership half (A18, added 2026-09-21)

**The decision.** The ensemble holds at least {χ, ker χ} (Appendix D Eq. (D2)); an antonym is never
needed to define an entry; antonymy is a lexical accident of two words sharing a scale, is not
invertible where ker is, and has no word at all where ker E_all = {1}, the O corner. In this phase
ant(x) may **coincide** with ker(x), which is a prediction of the single θ and is not transported
(O9's pattern). That the inventory holds the pair at all is this phase's stipulation, labelled as
one; under §5.1's proposed level, with at most two entries per level, it becomes a consequence
instead — and that is compatible with O14, since complementarity is **within** a level and O14's
asymmetry is **across** levels.

- [x] **X6. Appendix B and Appendix D** — done. Appendix D §2 takes the membership stipulation, beside Eq. (D2) where ker is defined and where ker E_all = {1} makes the point; Appendix B states membership beside weighting.
      *(original:)* **X6. Appendix B and Appendix D.** Appendix B's ensemble passage says what the ensemble
      contains, beside X1's sentence on how it is weighted, so membership and weights are stated
      together and both are labelled as this phase's stipulations. Appendix D §2, which already
      defines ker and tabulates where it escapes the family, gains the one sentence that the
      inventory holds {χ, ker χ} for any entry — it is the notation's home, and the E_all row is the
      case that makes the point.
- [x] **X7. §5.1 and §5.2** — done. §5.1's cascade is connected to A18 in one clause. §5.2's half went **into T10's task line** rather than into §5.2's prose, because T10 rewrites that section wholesale and prose written now would be overwritten; the constraint is therefore where the writer will read it.
      *(original:)* **X7. §5.1 and §5.2.** §5.1's cascade is already written ⟨E_some, ker E_some⟩ and
      ⟨E_all, ker E_all⟩; one clause connects it to A18 so the design and the commitment read as one
      claim. §5.2 states the ensemble as the inventory's, **not** as the experiment's: F20 shows the
      latin square denies the exposure reading, and the user's principle is that inventory follows
      from exposure but not conversely. It also says that ant coincides with ker for these absolute
      classes in this phase, with no thesis about antonymy.
- [x] **X8. Records** — done: R24 in `revisions.md`, the wording constraint on `scale_classes_hypothesis.md` T10, and this block.
      *(original:)* **X8. Records.** `agent/decisions.md` A18 and O8 are written (2026-09-21); `revisions.md` gains the
      site entries for X6 and X7; `scale_classes_hypothesis.md` T2's block 1 and T10's prose carry
      the wording constraint of X7.

---

#### 6. What this change does not do

- It does not measure the sensitivity of θ_u\* or of the criteria to p(y). Option (d) was declined.
- It does not touch Code Cell B's *ALTERNATIVE SPACES* block, which varies ensemble **membership**
  and is a different probe.
- It does not derive the inventory. A18 fixes what the ensemble contains; why a lexicon contains
  those entries is not this phase's question.
- It does not measure a no-antonym configuration. A18 says the ensemble is {χ, ker χ} whether or not
  a word lexicalizes ker χ, so nothing needs re-running; the audit's ensemble probes stand.

*Full original:* `git show bc97d29:procedure_records/exposure_stipulation.md`

---

<a id="r16" name="r16"></a>

## 16. Halting by tolerance: can the realizable maximizer be defined that way?

*Was* `procedure_records/tolerance_halting.md`

**Opened** 2026-09-21 15:45 · **Closed** 2026-09-22 12:18 · 25 commits

**Settled** A19 (demoted to a direction), D12, I3

**Opened by**

> halting is achieved by tolerance. Currently we have tolerance at 1e-9 (I think), which is an
> arbitrary small number. The need for tolerance for a computer program is because numbers cannot
> be represented exactly. The need for tolerance in a living organism might share the same reason or
> it might not, over which we will not make a claim. But we can make a plausible argument that the
> representative tolerance is almost certainly greater than 1e-9, thus giving an earlier halt. It is
> not within the scope of this study to stipulate the appropriate tolerance that is representative
> of the human brain, and tolerance might not even be uniform across different inference tasks. The
> stipulation that we will commit to in the paper is that tolerance is the mechanism of halt. I
> understand that our current implementation of the realizable maximizer is not defined in terms of
> tolerance, so before adopting my take, the first thing you should inspect is that if the notebook
> …

#### 4. Findings

- **H1. It can be defined that way, and the definition is self-contained.** The rule needs only
  |Δθ_u|, which the flow produces anyway. Unlike both current rules it never mentions θ\*, so R10's
  objection — that every realizable θ_u is located using a closed form the simulated system has no
  access to — **does not apply to it**.

- **H2. No verdict moves, at either Λ.** Part D's rows at Λ = 512, over tolerances from 1e-9 to 1:
  the flat, Beta(3,1) and delta-like priors meet both criteria at every tolerance, the Gaussian and
  Beta(1,3) priors meet neither, exactly as at θ\*. At Λ = 8 no row meets the conjunction at any
  tolerance, as at θ\*.

- **H3. The plane is unchanged, cell by cell.** Both q criteria hold in **33 of 121** cells at every
  tolerance tested, and the halted verdict agrees with the θ\* verdict in **121 of 121** cells.

- **H4. The cost falls by two to three orders of magnitude.** The separation 4λ_max(H) that
  commitment 7 demands, at Λ = 512:

  | | θ\* | tol = 1e-2 | tol = 1e-1 | tol = 1 |
  |---|---:|---:|---:|---:|
  | flat | 9.26e6 | 6.72e4 | 1.50e4 | 1.19e4 |
  | Beta(3,1) | 8.99e6 | 6.75e4 | 1.51e4 | 1.09e4 |
  | delta-like | 7.93e6 | 8.98e4 | 2.02e4 | 4.82e3 |

  θ_halt/θ\* is 0.03 to 0.11 across those rows, and the reported quantities move in the third or
  fourth decimal: the delta-like row's shift is −0.5217 at θ\* and −0.5208 at tol = 1, with
  P(all | *some*) 0.4351 against 0.4361.

- **H5. The rule halts at a slow *start*, not only near the asymptote. Since 2026-09-21 this is a
  prediction of the commitment, not a hazard of it** (the user ruled out any guard; see §6). Under the
  flat prior at Λ = 8, where θ\* = 5950.63, the first update is tiny because ⟨μ_u, Σ_y c_y⟩ is small
  there, so any tolerance ≥ 1e-2 halts after **one update, at θ_u = 0.0005** — the tempered control
  in all but name. The verdict is unchanged (the conjunction fails at θ\* too), but the reported
  shift would be +0.0854 rather than +0.0295 — the tempering alone. The guards once considered here
  (a relative tolerance |Δθ| < tol·|θ|; halting only after the flow has left its start; a minimum
  number of updates) are **rejected**: each requires the system to know something about the shape of
  its own trajectory beyond its local input, which is the commitment's own premise. What the
  commitment predicts instead: **where the flow starts slowly, the system halts at once and the
  belief stays at the tempered control.** Under Λ = 8 that is the flat prior at every coarse
  tolerance tested.

- **H6. A fine tolerance never fires in any plausible number of exposures.** At 1e-9 and 1e-6 at
  Λ = 512 the flow is still at θ_u ≈ 600 after **2,000,000 updates**, against θ\* ≈ 1500. This is
  F15 again, and it is the measured form of the user's argument: a tolerance anywhere near 1e-9 does
  not halt the flow at all, so the halting regime is the coarse one, where 3 to 3,700 updates
  suffice.

- **H7. The fast loop's tolerance is not where the cost lives.** Coarsening `infer`'s tolerance from
  1e-9 to 1e-2 at Λ = 8 leaves every verdict unchanged, moves φ_S by at most 5.2e-3, and saves only
  513 → 152 Euler steps. So "tolerance halts the fast loop" is already true and costs nothing to
  say; the claim that does work is the one about the **slow** flow.

- **H8. WITHDRAWN 2026-09-21 by H9 — the cost columns below are wrong; do not quote them.** They
  price a row by scaling the *settling* step count and never price the *flow*, which is where the
  cost actually is once halting makes the flow long. The θ_halt and update columns are correct and
  are superseded in the more careful form of H10. Kept for the record of what was claimed.
  *(Original text:)* What a committed tolerance costs, measured 2026-09-21 (block 4 of the audit,
  added after the user chose to define `learn_theta_u` by the tolerance itself). Steps are scaled
  from Code Cell 2b's integrated delta-like row (39,035 steps at λ = 180.9), since dt = τ_state/(8λ):

  | tolerance | Λ = 512: θ_halt | updates | an integrated row | Λ = 8: θ_halt |
  |---|---|---|---|---|
  | 1 | 34.7 to 61.4 | 3 to 7 | **12 to 37 s** | −0.34, 0.0005, −0.42, 0.18 — one update everywhere |
  | 1e-1 | 61.1 to 71.1 | 3 to 173 | **27 to 50 s** | −5.29, 0.0005, −4.32, 5.51 |
  | 1e-2 | 129.2 to 149.9 | 3,023 to 3,657 | **166 to 223 s** | −10.59, 0.0005, −8.07, 11.46 |

  The notebook's whole baseline is about 250 s and Code Cell 2b integrates three such rows, so
  **1e-2 is not affordable** (about nine minutes for the three) while 1 and 1e-1 are (about 80 to
  110 s added). At Λ = 512 the halted θ_u of 35 to 71 sits far above the θ_crit of 1.0 to 3.1 at
  which the conjunction is first met, which is the measured form of "the conjunction is reached
  early": it is a fact about the shape of the update, not about where the flow stops.

- **H9. There is an INTEGRABILITY BOUNDARY just above λ = 1206, and H8's cost table is wrong**
  (measured 2026-09-21 at HA4b; `integrability_boundary.py`, `integrability_spectrum.py`,
  `integrability_output.txt`). One `infer` at Λ = 512:

  | θ_u | λ_max | steps | steps/λ | seconds |
  |---:|---:|---:|---:|---:|
  | 13.37 | 180.8 | 39,007 | 215.8 | 1.73 |
  | 34.70 | 1,206.1 | 264,724 | 219.5 | 11.64 |
  | 52.07 | 2,713.3 | 21,706,280 | **8000.0** | 945.50 |
  | 54.43 | 2,964.6 | 23,717,000 | **8000.0** | 1025.57 |
  | 61.27 | 3,756.0 | 30,048,104 | **8000.0** | 1305.24 |
  | 71.09 | 5,055.8 | 40,446,305 | **8000.0** | 1751.29 |

  `infer` sets `max_steps = ceil(max_time / dt)` with `max_time = 1000.0` and
  `dt = tau_state/(8λ)`, so the cap **is** 8000·λ. The four large rows hit it exactly and
  returned **`converged = False`**: they are failures, not expensive successes. Cost is *linear*
  in λ — 219·λ steps at a flat 45 µs/step — up to the boundary, and the integration simply stops
  converging within its time horizon above it. **It is not a condition-number effect**:
  λ_min = 1.00000 at every θ_u tested, so cond = λ_max, and the 219 → 8000 jump is not in the
  spectrum. Why 27 simulated time units suffice below the boundary and 1000 do not above it is
  **not diagnosed**; nothing may be written about the cause until it is.

  **Two corrections this forces.**
  1. **H8's table is withdrawn.** It priced a row by scaling Code Cell 2b's *settling* step count
     and never priced the *flow*, which under halting is 61–173 updates × 3 inferences climbing
     into the non-converging region. Its "12 to 37 s" and "27 to 50 s" are not what a halted row
     costs. H4's 4λ figures stand (they are closed-form) and H2/H3's verdicts stand.
  2. **`FEASIBLE_STIFFNESS` is not the pure machine budget the agent described to the user.** It
     sits just under the convergence boundary — 1206 converges, 2713 does not — so raising it past
     about 1.2e3 admits rows that fail, and the block's
     `RuntimeError("the arrival theta_u was expected to be integrable")` fires. The user's approval
     to raise it was given on the agent's wrong description and **was not acted on**; the point was
     put back to them.

- **H10. What survives at Λ = 512, measured.** The conjunction holds at **every** halted θ_u at
  both tolerances, and the criteria barely move: flat's shift −0.0119 at today's arrival against
  −0.0145 halted; delta-like −0.5182 against −0.5213, with θ\*'s −0.5217. So halting costs no
  verdict (H2 confirmed against the real implementation). Of the three rows, only
  **delta (all) at tol = 1** (θ_u = 34.70, λ = 1206, 11.6 s) is inside the integrability boundary;
  flat (54.43) and skewed high (52.07) at tol = 1 are outside, as are all three at tol = 1e-1.

---


#### 8. HA4b: the open question (2026-09-21)

**Blocking the conversion of call sites 3 and 4.** H9 and H10 are measured; what to do about them
is the user's.

- **The integrability boundary is real and sits between λ = 1206 and λ = 2713.** Above it `infer`
  exhausts `max_time` and returns `converged = False`. Nothing in the model changes; what changes
  is which θ_u the notebook can *exhibit* by integration.
- **At tol = 1, one of the three Λ = 512 rows survives it** (delta (all), θ_u = 34.70, λ = 1206,
  11.6 s). The other two would print the existing "is not run end to end" line with the reason,
  which is an honest report and costs nothing.
- **At tol = 1e-1 none survives it**, so the end-to-end block would report nothing at Λ = 512.
- **The user's proposal (2026-09-21): tolerance is a function of the case's Λ**, with 1e-1 at
  Λ = 8 and 1 at Λ = 512 as ad hoc demonstration values, the hypothesis to be stated in the
  outline. **The premise the user was given for it — that cost is super-linear in λ — was the
  agent's error and is withdrawn (H9).** The hypothesis keeps independent, measured support: a
  *fixed* absolute tolerance buys very different amounts of flow at different Λ (15 updates at
  Λ = 8 against 61–173 at Λ = 512 for the same 1e-1), because the gradient's scale grows with Λ.
  If the hypothesis is stated, it must rest on that and **not** on the withdrawn cost claim.
- **Note for whoever writes it:** a tolerance keyed to Λ is *not* the relative tolerance
  |Δθ| < tol·|θ| that H5 rejects as a guard. Λ is a standing property of the configuration, fixed
  before the flow starts; |θ| is where the trajectory currently is. The first is a stipulation
  about the case, the second is the system reading its own trajectory, which is what the user
  ruled out. The outline should draw that line explicitly, or the two will be confused.
- **Not diagnosed:** why the settling time crosses from ~27 to >1000 simulated time units. No
  claim about the cause goes anywhere until it is.

- **H11. The printed cost extrapolation to θ\* is unsupported above the boundary** (2026-09-21).
  Code Cell 2b prints, for each end-to-end row, *"the same inference at theta_u\* = 1521.5 would be
  4.99e+08 steps, about 6.3 h"* (and 4.85e8 / 6.1 h, 4.28e8 / 5.5 h). That number is
  `steps_per_rate * star_rate`, i.e. the **linear** 219·λ model, extrapolated from λ ≈ 1.8e2 to
  λ ≈ 2.3e6 — four orders of magnitude, across the boundary H9 measures at λ ≈ 2e3, above which the
  integration does not converge at all. At θ\* the step cap alone is 8000·λ ≈ 1.85e10 steps, about
  230 h, and the run would end at the cap rather than at a fixed point.
  **The direction of the claim is unharmed and in fact strengthened** — θ\* is further out of reach
  than the notebook says, not nearer — so §4.6's argument and the outline's line (`revisions.md`
  line 449: "4.28e8 steps, hours, at a separation of 7.9e6") survive in substance. But the *number*
  is a linear extrapolation through a regime change and may not be printed as a measurement. Either
  it is replaced by the cap (a lower bound on the steps, with non-convergence stated) or the claim
  is made qualitatively. **Not yet changed**; it is part of HA4b.

- **H12. The convergence boundary is DIAGNOSED: a roundoff floor that grows as θ_u², against a
  fixed stopping tolerance** (2026-09-21, `why_it_stops_converging.py`,
  `why_it_stops_converging_output.txt`). It is **neither** of the two candidates named when H9 was
  recorded — not a slow mode of the dynamics, and not an instability of explicit Euler.

  **The dynamics settle just as fast on both sides of it.** max|derivative| decays exponentially at
  rate ≈ 1 per simulated time unit (the rate λ_min = 1 predicts) and reaches its floor by t ≈ 37 at
  either θ_u, then sits there unchanged to t = 166:

  | | θ_u = 34.70 (λ = 1206) | θ_u = 52.07 (λ = 2713) |
  |---|---|---|
  | t ≈ 10 | 1.668e-2 | 5.277e-2 |
  | t ≈ 20 | 5.254e-7 | 5.276e-2 → 5.254e-6 at t = 18 |
  | t ≈ 37–41 | **5.484e-10** | **1.234e-9** |
  | t ≈ 74–166 | 5.484e-10 (unchanged) | 1.234e-9 (unchanged) |

  **What differs is only the floor's height**, and the floor is a clean square law in θ_u:

  | θ_u | 13.37 | 20.00 | 34.70 | 42.00 | 46.90 | 52.07 | 61.27 |
  |---|---|---|---|---|---|---|---|
  | floor | 8.220e-11 | 1.828e-10 | 5.484e-10 | 8.031e-10 | 1.001e-9 | 1.234e-9 | 1.708e-9 |
  | /θ_u² | 4.598e-13 | 4.570e-13 | 4.555e-13 | 4.553e-13 | 4.551e-13 | 4.551e-13 | 4.550e-13 |
  | converges | yes | yes | yes | yes | **no** | no | no |

  **floor = 4.55e-13 · θ_u²**, constant to three figures over a 4.6-fold range, crossing the 1e-9
  tolerance at **θ_u = 46.6, λ = 2177** — with 42.00 the last success measured and 46.90 the first
  failure. Above the crossing the derivative can never fall below the tolerance, so the test cannot
  fire however long the run, and it ends at the cap.

  **Why quadratic:** θ_u enters the roundoff twice — the residuals carry it, and `phi_u_dot`
  multiplies the state error by it again (`-eps_utility + theta * project(eps_state)`).
  max|φ_S| ≈ 856 at *both* θ_u, so this is **not** the state growing.

  **What it means.** The boundary is a property of **the stopping tolerance**, not of the model, the
  integrator, or the machine's speed. I3 set 1e-9 above the roundoff floor measured at the θ_u of
  the time (F34: 8e-11 to 1.6e-10 — consistent with this law at θ_u ≈ 13–19). **The principle was
  right; the constant does not travel.** Applying I3's own principle consistently — a tolerance that
  sits above the floor at the θ_u actually being integrated — would restore convergence at every
  θ_u the halting flow reaches, and would let all three Λ = 512 rows run end to end instead of one.
  **That is a change to I3 and is the user's**; see §9.

---


#### 10. HA9: the flow is integrated twice per row (2026-09-21, user approved)

**The finding.** After HA6, `realizability_report` integrates Eq. (20)'s flow to its halt for each
end-to-end row (printed: **80.61 s**, **75.19 s**, **145.24 s** at Λ = 512), and then
`delta_readout_report` integrates *the same flow again*, from the same start with the same
arguments, purely to arrive at the same θ_u for its "realizable" row. At one update — what the
criterion-stop used to give — this cost nothing and nobody noticed. At 3 to 7 updates climbing to
θ_u ≈ 54 it is about **300 s**, roughly a quarter of the run's whole increase.

**Why it is safe to remove, and what it is not.** What the delta read-out *demonstrates* is the
**settling** at that θ_u — Eqs. (18)–(19) integrated, which is what its `"integrated"` tag marks —
not the flow that reached it. The flow has already been integrated, in the block above, and
`realizability_report` records where it landed in `row["run"]["theta_u"]`. Taking that value is
therefore not a substitution of closed form for dynamics: it is **the value the integrated flow
actually reached**, reused instead of recomputed. (`halt_by_tolerance`'s closed-form value agrees
with it to better than 1e-13, but `row["run"]["theta_u"]` is preferred precisely because it is the
integrated one.)

**Prediction: no printed number moves.** `learn_theta_u` is deterministic and both calls start from
the same respawned network with the same arguments, so the second run reproduces the first exactly.
The only expected difference is runtime. **If any number does move, that is a finding about
determinism and is reported, not absorbed.**

- [x] **HA9a** done 2026-09-21. Three lines in `delta_readout_report`, mirrored into E2.
- [x] **HA9b** done. **The prediction held: no printed number moved.** All 69 lines of the
      function's own output matched the stored copy exactly. The two lines the first comparison
      flagged were an artifact of it running past the end of the function into Code Cell 2b's own
      printing — checked by confirming that header appears nowhere in Code Cell 2's source, rather
      than assumed. Measured: `delta_readout_report` **184.0 s** against about 485 s before, with
      `realizability_report` unchanged at 527.8 s.
- [x] **HA9c** done. **main: 0 errors, 8 figures, 14/14, 839 s** (from 1154 s, −315 s).
      **appendix_E: 0 errors, 5 figures, 18/18, E3 PASS both cells, 1961 s** (from 2516 s, −555 s).
      E3's counts unchanged at 221 and 261 identical lines with the same pattern.
      **Verified that nothing but runtime moved**, by diffing every stored output line against
      `bc3a261`: Code Cell 2b's output is **300 lines before and after**, and the only differences
      are the wall-clock seconds and µs/step inside `cost:` lines (26.06 → 25.38 s, 45 → 44 µs/step
      and so on). **Every step count is byte-identical** — 574,120, 527,295, 242,163 — as are all
      reported quantities. Those `cost:` lines are what `agent/agent.md` §5.2 calls machine quantities and
      what E3 skips for that reason.

- **H19. R23's first evidence was cherry-picked across priors; corrected 2026-09-22**
  (`lambda_and_tolerance.py`, `lambda_and_tolerance_output.txt`). The footnote's draft said *"the
  same 1e-1 halts the Λ = 8 flow after 15 updates and the Λ = 512 flow only after 61 to 173"*. The
  15 is the **gaussian** prior at Λ = 8; the 61–173 are **flat, skewed high and delta** at Λ = 512.
  Matched by prior at 1e-1 the counts are 15 → 13, 1 → 61, 13 → 3, 16 → 77, 3 → 173: **two of five
  fall**, because prior-specific slow starts (H5) dominate at that tolerance. The agent wrote the
  draft; the error is its own, not the user's.

  **What the matched data does support, and it is stronger:**
  - at **tol = 1, every one of the five priors takes three times as many updates at Λ = 512** than
    at Λ = 8 (1 → 3, and 3 → 7 for the delta-like row) — uniform, no selection possible;
  - at **tol = 1e-2** the rows that are not slow-started go up **11 to 17 fold** (245 → 3042,
    173 → 3023, 280 → 3111);
  - and the sharper observation, which the user chose for the footnote: **at Λ = 512 the flow halts
    at 3.5% to 5% of θ\* under every prior and across a tenfold change of tolerance** (0.0347 to
    0.0505), while at Λ = 8 the same tolerances land anywhere from **0% to 30%**. At large Λ the
    tolerance barely moves where the flow lands.

  **The user's decision (2026-09-22):** state the claim qualitatively in the footnote and cite the
  audit for the numbers, adding the 3.5–5% observation. No notebook change and no re-execution: a
  matched comparison is not printed anywhere, precisely because `DEMONSTRATION_TOLERANCE` is keyed
  to Λ, and printing one would have cost a ~50 minute re-run for a single footnote.


---


#### 11. HA10: the notebook sites the demotion touches (batched, 2026-09-22)

**Batched deliberately**: each needs a re-execution of both notebooks (~50 minutes), so they wait
for a pass that has another reason to run. None of them affects a computed value.

- [x] **HA10a** — done 2026-09-22.
      *(orig:)* **HA10a.** `learn_theta_u`'s docstring, both notebooks: *"This study commits to halting BY a
      tolerance, not to any particular tolerance"* → offers it as a direction, with a pointer to
      D12's unsettled violation. Comment only; no behaviour.
- [x] **HA10b** — done.
      *(orig:)* **HA10b.** The `DEMONSTRATION_TOLERANCE` comment block, both notebooks: same phrase, same
      fix.
- [x] **HA10c** — done. The printed lines now state two facts and no position: the flow stopped at this tolerance, which is ad hoc; θ\* above is Eq. (B2)'s closed form, computed without one.
      *(orig:)* **HA10c.** `theta_u_learning_probe`'s **printed** line, *"That value is AD HOC. The
      commitment is that halting is BY a tolerance, not that it takes any particular value, so what
      is PREDICTED is theta_u\* above."* **This one is a defect independent of the demotion**: it
      is a position stated in the notebook's own output, which **B10/C7 forbids** — the notebooks
      report measurements and take no position. The agent introduced it at HA4a and should not
      have. It becomes a description of what the code does (the flow halts at this tolerance; θ\*
      is what the closed form reports) with the interpretation left to the paper.
- [x] **HA10d** — done, in one pass shared with N6. main 14/14 in 837 s, appendix_E 18/18 and E3 PASS in 1872 s. Diffed against `bc97d29`: the ONLY non-timing output changes are HA10c's three lines becoming two, N2's heading and δ line, and E3's counts following mechanically (222 → 221 recorded, 221 → 220 identical). No verdict and no reported quantity moved.
      *(orig:)* **HA10d.** Re-execute both, confirm 14/14, 18/18, E3 PASS, and that only these lines move.

- [x] **HA0. Checkpoint** (`agent/agent.md` §4.2), before any code cell is touched. **Clean tree,
      `f07db5d`** (2026-09-21). No uncommitted work of the user's was present, so §4.2 step 2
      applies and the current commit is the checkpoint; no `backups/` folder is needed, since every
      file this change touches is tracked.

- [x] **HA1. `code cell 1`, `learn_theta_u`** under Q-HA1 — done 2026-09-21, commit recorded below.
      The rule: `step = (tau_state/tau_theta)*gradient`, applied, then `abs(step) < tolerance`
      halts. `tolerance` is **keyword-only with no default**, so no run can inherit an ad hoc value
      silently (A19 point 2) and every call site must name the value it is demonstrating at.
      `num_updates` becomes a cap that **raises `RuntimeError`** when reached — the user's
      instruction of 2026-09-21: *"when it is hit it should raise a runtime error. If any of our
      cases ended up incurring a runtime error, then we need to report it as such."* Two guards
      added (`tolerance <= 0`, `num_updates < 1`), both `ValueError`, neither about the
      trajectory's shape. The docstring gains three paragraphs: the rule and that it reads only the
      unit's own last step, the ad hoc status of the value with θ\* as the tolerance-free
      prediction, and the cap's meaning.
      **Coupling 9 holds**: the two definitions were already byte-identical here (the relay lives
      in `theta_u_gradient`, not in this def), so the same four replacements were applied to E1's
      own copy, and the two are verified source-identical after the edit.
      **Verified** against block 5 by integrating the real flow (not the audit's rebuild) through
      the edited cell: at Λ = 8, flat halts after 1 update at θ_u = **+0.000495** at both 1e-1 and
      1, gaussian after 1 update at **−0.340933** at 1 — the audit's 0.0005 and −0.3409. The cap
      raises with the last step's size, the tolerance and θ_u in the message; omitting `tolerance`
      is a `TypeError`.
      **Consequence carried to HA4:** the eight call sites (four per notebook) now fail with a
      `TypeError` until they name a tolerance, so **neither notebook executes between HA1 and
      HA4.** This is deliberate — a default would have hidden exactly the quantity A19 refuses to
      commit to — and it is why HA1's commit says `Verified: not run`.

- [x] **HA2. `infer`'s docstring and I3** — done 2026-09-21. **The task as written is void**: it
      said the 1e-9 "keeps its value" and "no behaviour changes", which H12 refuted. What was done:
      `infer`'s docstring in both notebooks carries the floor law and the keyed tolerance;
      `agent/decisions.md` **I3 is rewritten** as `DERIVATIVE_TOLERANCE_PER_RATE x lambda_max(H)`, keeping
      its 2026-09-13 reasoning as the *reason for* the revision rather than against it, and noting
      that its old claim of "two orders inside the checks' 1e-8" was one order even then;
      `agent/decisions.md` **A19 point 5 is revised** — the fast loop's tolerance is *not* inconsequential,
      H7 having been measured at Λ = 8 where the question does not arise; **F34 is annotated** in
      `theta_u_learned_reach.md` to say its 8.2e-11–1.6e-10 band is the floor *at that θ_u* and the
      law is 4.547e-13·λ_max(H), so F34's conclusion generalizes while the single fixed tolerance it
      licensed does not; and **`agent/agent.md` §5.2's rule** now states that the floor scales, so the
      tolerance does, and that any threshold bounding a tolerance-linked quantity is expressed in
      multiples of the tolerance rather than as a constant.

- [x] **HA3. Text cell 3 §8.5** — done 2026-09-21. Three paragraphs replace the old one, whose
      stated reason for not reaching θ\* was "a run of the length the evaluation can afford" — the
      pre-A19 framing, in which a fixed update count was the stopping rule. Now: **how the flow
      stops** (|Δθ_u| < tol, the only rule, reading the unit's own last step and nothing about the
      trajectory; the fast subsystem stopping the same way at its own timescale, with a tolerance
      scaling as λ_max(H)); **the value is ad hoc and what is reported does not use it** (θ\* as the
      asymptote carrying no tolerance, a flow-derived θ_u labelled realizable and carrying its
      tolerance on its face); and **two consequences stated as consequences** — a plausible
      tolerance halts well short of θ\*, and a slow start halts at once at the tempered control.
      Per B10/C7 the cell takes no position on whether a living system needs a tolerance for the
      reason a floating-point computation does; it says only that this study does not fix one.

- [x] **HA4. Appendix B and Text cell 4's realizability block** — closed 2026-09-21 by HA4a, HA4b
      and HA4c below; the recomputation Q-HA2 settles.
      Every realizable θ_u is the tolerance-halted one, reported at the demonstration tolerance and
      labelled with it; the fact that the conjunction is met well before the halt moves into prose,
      on H8's numbers. C6 applies — each quoted number is printed by the cell that reports it.
  - [x] **HA4a. Call sites 1 and 2**, done 2026-09-21, commit recorded below. Code Cell 2 gains two
        named constants beside `FEASIBLE_STIFFNESS`: `DEMONSTRATION_TOLERANCE = 1.0e-1`, commented
        as ad hoc and named once so every row halted by it prints it, and `HALTING_CAP = 100_000`,
        commented as a cap and not a stopping rule. **Site 1**, `check_specification`'s
        "Eq. (20) ascends toward it from theta_u = 0": was 25 fixed updates, now halts at the
        demonstration tolerance after **15 updates at θ_u = −5.285227** (default Λ = 8,
        θ\* = −28.4375), F~ monotone, |grad| 6.82 → 2.00. **Site 2**,
        `theta_u_learning_probe`: `num_updates=60` is replaced by `tolerance`, defaulting to the
        named constant **which the block now prints**, so the ad hoc value is never invisible; the
        SLOW PARAMETER line becomes "0.0000 → −5.285227, halted after 15 update(s)" in place of
        "over 60 updates", and the settled/still-ascending clause becomes the halting relation (the
        final gradient −1.997 gives a step of 0.0999, just under 0.1).
        **Both sites got cheaper**, 15 updates against 25 and 60.
        **One dependence to keep visible:** site 1's clause that |grad| shrinks needs two updates,
        so a tolerance coarse enough to halt after one (≥ 1 at Λ = 8, block 5) makes that check
        **fail** rather than pass vacuously. That is deliberate and is commented in the cell — a
        silent weakening would have been the patchwork the user ruled out.
  - [x] **HA4b. Call sites 3 and 4**, done 2026-09-21, commit `d8c93ef`. New helper
        `halt_by_tolerance` applies `learn_theta_u`'s rule at the closed-form equilibrium, so the
        survey stays affordable; the end-to-end run integrates the flow and lands on it to better
        than **1e-13**. The realizability block is now **two tables** — where the flow halts (the
        realizable θ_u) and where the conjunction is first met, the second labelled in the OUTPUT
        as a fact about the shape of the update and not a halting rule. `DEMONSTRATION_TOLERANCE`
        is keyed to Λ, `{8.0: 1e-1, 512.0: 1}`, strict (an unlisted Λ raises).
        `FEASIBLE_STIFFNESS` 1.0e3 → **1.3e3**, just above 1206. The H11 cost line is replaced by
        `infer`'s own cap as a lower bound. The roundoff-floor block's leftover `arrival` reference
        (a `NameError`) is fixed to the halted θ_u.
        **Measured:** Λ = 8 block 0.0 s; Λ = 512 block **377.5 s**, of which the 7 integrated
        updates of the flow are 149 s and the settle 11.7 s — so **the flow, not the settling, is
        where the time goes**, which is exactly the assumption H8 got backwards. At Λ = 512 only
        `delta (all)` is inside the gate; `flat` and `skewed high` print the not-run-end-to-end
        line with their λ and the reason.
  - [x] **HA4c. The prose half**, done 2026-09-21. Written AFTER execution, not before: the
        passages carry ~25 numbers that the tolerance change moves, and C6 makes a number class (e)
        until a cell prints it, so writing them from the audit first would have been two passes and
        four C6 violations. **Appendix B**: the 60-update run to θ_u = −7.567 and "an integration of
        affordable length does not arrive" are replaced by the halt (15 updates, θ_u = −5.285227,
        gradient −1.997) and the division of labour — θ\* the tolerance-free asymptote, a
        flow-derived θ_u *realizable* and carrying its tolerance. **Text cell 4**: the tolerance
        paragraphs ("made badly at first" → "got wrong twice, in the same way"); the gate as a
        wall-clock budget at 3e3, with every Λ = 512 row integrated at its halt though none at θ\*;
        and the end-to-end rows as halts (54.429, 52.065, 34.695 after 3, 3, 7 updates) with the
        conjunction's early arrival moved into its own sentence as a fact about the shape of the
        update. 4λ now quoted at three scales: 12–46 at the thresholds, 4.8e3–1.5e4 at the halts,
        7.9e6–9.3e6 at θ\*.
        **A C6 violation in the agent's own first draft, caught and fixed:** it quoted the floor
        coefficient, the old tolerance's margins, the 31-step drift and the crossing λ, all from the
        audit. Rather than trim the argument, the floor block now **prints** the coefficient
        (4.547e-13, 4.547e-13, 4.548e-13 at three λ) and the counterfactual — what a fixed 1e-9
        would have bought there (0.74, 0.81, 1.82 floors, the first two **below** the floor) and the
        λ at which it equals the floor (2199). The notebook now justifies its own tolerance rule.

- [x] **HA5. Couplings and numbering** — done 2026-09-21. Coupling 5 quiet (no equation tag added
      or moved); 6 quiet (no anchor added; Text cell 3's `tc3-8-5` anchors verified intact);
      **coupling 9 verified by AST**: `learn_theta_u`, `halt_by_tolerance` and
      `demonstration_tolerance` are source-identical across main and E1/E2, and all five new
      constants are present in both. `infer` differs, **correctly** — E1's carries the relay — and a
      line-by-line diff confirms the difference is the relay, the spectral guard and pre-existing
      formatting, while the three tolerance lines are identical. **E3 PASS on both cells.** ToC
      untouched: no heading moved.

- [x] **HA6. Executed** 2026-09-21 (`agent/agent.md` §5.1), main twice (the second time to print the
      floor coefficient the prose needed). **main: 0 errors, 8 figures, 14/14, 1154 s.
      appendix_E: 0 errors, 5 figures, 18/18, E3 PASS on both cells, 2516 s.**
      **Departures from the recorded baseline, reported not explained away.** Runtime: 250 s → 1154 s
      and 710 s → 2516 s, because three Λ = 512 rows are integrated end to end where one was, and
      the flow itself is now integrated to its halt (the flat row: 80.6 s of flow against 26.4 s of
      settling). E3's counts move because the cells print more lines — Code Cell 2 goes 203 → **221**
      identical and Code Cell 2b 234 → **261**, while the *pattern* the baseline records is
      unchanged: 1 changed (the pass count) and 4 inserted (the checks the relay adds) in Code Cell
      2, nothing at all in 2b. Step counts fall everywhere the tolerance coarsens: an inference at
      θ_u\* takes **138,390–138,398** steps against 148,081–148,104, about 6.5% fewer.
      **C6 swept over every markdown cell of both notebooks.** Three numbers were stale *because of
      this change* — φ_u\* at the realizable θ_u ([+71.1166,−39.1606] → **[+27.6730,−15.2423]**),
      φ_S\*'s extremes there (139.18/−852.64 → **140.50/−856.51**), and the θ_u\* step count — all
      three fixed. **Eight pre-existing C6 violations were found and are NOT this change's**: cell
      10's 0.2122 and cell 12's 0.0095, 0.0445, 0.1512, 0.5477, 4096, 0.0002 and 13378, identical
      before and after. Reported to the user; not touched here.

- [x] **HA7. The outline** — done 2026-09-21/22.
      **`revisions.md` Item 2 (§5.3's plan) revised in six places**, because A19 falsified the
      premise the section was built on. It was written around the *absence* of a halting mechanism;
      one now exists. Changed: the fast loop's tolerance is no longer "a numerical surrogate... not
      the halting in question" but the same mechanism at the other timescale (I3 revised); a new
      bullet states what halts the flow, that no guard is attached and why, the ad hoc status of the
      value, and the two implications; the cost figure 724 at θ_u = 13.37 becomes **4,823 at the
      halted θ_u = 34.695**; the "consequence without the alternatives level" bullet is marked as
      **answered in part** — the mechanism was supplied, the locality and Bogacz-divergence argument
      it asks for is still owed and unwritten.
      **R10's bullet keeps its conclusion and reverses its reason.** θ\* stays the commitment not
      because no mechanism exists but because **the tolerance is ad hoc**. The two old stopping
      rules are recorded as retained and relabelled — they measure where the conjunction is first
      met, a fact about the shape of the update — not deleted.
      **Two stale numbers fixed** (H11): the evidence block's "4.28e8 steps, hours" → **3.98e8,
      about 5.0 hours**, and the realizable run's 39,035 steps at θ_u = 13.3749 → **242,163 at
      34.695**, with Δ_some −0.5182 → **−0.5208** and q_H 0.4386 → **0.4361**. §8's source-trace
      table follows, and gains two rows for the roundoff-floor quantities and Part A's ratios.
      **R22 corrected**: it claimed the halted verdicts come "at 1e-4 of the cost". Measured, both
      the separation (9.3e6 → 1.19e4) and the step count (4.48e8 → 5.74e5) are near **1/780**, so it
      is about **1e-3** — the row overstated it by an order of magnitude.
      **`sections_3-6.md` §5.5 Limits** gains a halting bullet. **§3.4 needs nothing**: HA3
      introduced no notation, only prose.
      **Flagged to the user, not decided:** (i) §5.5's bullet list now runs about 199 words against
      a drafted-section budget of 80, and it carried six topics before this seventh; (ii) R23's
      footnote quotes "61 to 173 updates at Λ = 512 under 1e-1", which is an audit figure — the
      notebook demonstrates Λ = 512 at tolerance 1, so the paper will need either a source line or a
      different illustration.

- [x] **HA8. Commit** — done throughout, one logical change per commit, hashes on each task line.
      The A19 change closed at `a582bb8` (2026-09-22); **HA10 remains batched**.

**What stays untouched, by the user's scope line:** A9, R10, the θ\* tables, the plane, and
§§4.1–4.5. The audit's H2–H4 are evidence for the discussion, not new results to print, and they
stay class (e) unless a cell is later asked to print them.

**Corrected at HA0:** this paragraph used to begin "every reported number", which Q-HA2's answer
makes false. The realizable rows move, because they are now defined by the tolerance. What the scope
line protects is everything the paper reports **as a prediction** — and those are at θ\*.

---

*Full original:* `git show 7754cb5:procedure_records/tolerance_halting.md`

---

<a id="r17" name="r17"></a>

## 17. The node count K: printing what was found, and what it implies

*Was* `agent/node_count_2026-09-24.md` (folded under `agent/agent.md` §5.3 on 2026-09-24)

**Opened** 2026-09-24 12:25 · **Closed** 2026-09-24 · 4 commits

**Settled** I6 (the K half printed, and corrected), I10 (NK1's placement), E19; revisions.md §15

**Opened by**

> Now can you check if we have every tried accuracies other than K = 10?

> I see. The trend towards finer K is worth reporting. However, I am more interested in the trend
> towards coarser K, since that informs us the minimum complexity required before things become
> unpredictive.

> No need. Print what we have found so far in an appropriate place the notebook. In the outline,
> discuss the implications and direction of future investigation regarding this issue. Now plan
> your tasks regarding this.

"No need" declined the aligned-grid audit (θ_L held on a Voronoi boundary at every K); it entered
the outline as a direction instead.

**NK-D1, the user's ruling**

> No to the 4.2 guard. we don't know the lower bound of K yet, so we don't want to add that to the
> guard as if we know it. What we need in the outline is a warning to the reader on a suspected
> lower bound of K and pointer to the relevant section that discusses what we know about it.

So the lower bound is **suspected, not established**, everywhere it is written, and §4.2's guard
stays with n and Z. **Confirmed by the user at close (2026-09-24, "All confirmed")**: NK1's
placement in Code Cell A, and the reading that the outline's headline counts carry no per-site K
qualifier, their spread across K being reported once, in §5.5.

#### Tasks

- [x] **NK0** (2026-09-24): checkpoint, `git status` clean at `5e755a1`.
- [x] **NK1**: Code Cell A's `node_count_report`, after `peak_locality_report`: the floor (K = 401
  against 801); the finer end (Part D's nine rows at K = 101 to 1601 with P(all), the plane's six
  counts and reversals at K = 101 to 801, and the cells that move); the coarse end (odd K from 101
  to 5: spacing, nodes in the region, first node and lower edge against θ_L, the two conjunctions,
  agreement with K = 801, Part D of 36); the smooth-mask control at sharpness 0.1. Reproduces all
  four audit outputs digit for digit; about a second. `09ea547`.
- [x] **NK2**: both notebooks executed; acceptance met (NK-F5). `09ea547`.
- [x] **NK3**: Appendix A, "A third axis: the node count", after the neighbour-comparison paragraph
  (which the block follows); it suggests a lower bound without establishing one. `09ea547`.
- [x] **NK4**: Text cell 3 §1 — refining K converges the settled fields and the expectations read
  from them; a criterion's status can still change at a boundary cell. `09ea547`.
- [x] **NK5**: "at K = 101" at the first quote of each count per text cell (NK-F8). `09ea547`.
- [x] **NK6–NK8**: `sections_3-6.md` §4.3 warning and §5.5 bullet with four directions; §4.3
  105 → 145, §5.5 465 → 645, Total 6,210; `revisions.md` §15. `01955cd`.
- [x] **NK9**: I6 finding (printed; seven cells; the lower edge), I10 finding, E19. `a32d059`.
- [x] **NK10**: C6 sweep (NK-F7), references checked (NK-F9), this fold.

#### Findings

- **NK-F1 (NK1): seven plane cells move at the finer end, not five.** The audit's
  `plane_flips.py` checked q shift, q position and the two conjunctions only; the printed list adds
  (α 16, Λ 32) in mode position and (α 32, Λ 8) in mode shift. The record's own summary and I6's first
  finding said five; the outline quotes seven.
- **NK-F2 (NK1): the column that sorts the coarse rungs is the lower edge, not the first node.**
  The plan asked for the distance from θ_L to the first node inside the cell. That column is
  +0.056 on K = 101, 81 and 61 as well, which track the fine grid, so it does not separate
  anything. Under the trapezoidal weights the first node inside carries the interval down to the
  midpoint with the node below; that midpoint minus θ_L does sort the rungs (negative: q
  conjunction 33, 32, 29, 24, 9, 0 as it grows; +0.056: 32 to 39). Both columns are printed, and
  I6's "node at ζ = 3.0" account is corrected in a new finding there.
- **NK-F3 (NK1): at a fixed lower-edge offset, agreement still falls with the spacing** (q shift
  116 of 121 at K = 51, 76 at K = 7, all at +0.056). So placement does not account for all of the
  coarse end, and the ladder already separates the two in part. It still does not establish a
  bound: the offset is held only at one value, never at zero.
- **NK-F4 (NK6): the outline's §4.3 and §5.5 were drafted while NK2 ran**, from the prototype's
  output, whose code is identical to the cell's; every number is checked against the executed
  cell before commit.
- **NK-F5 (NK2): acceptance met.** main 0 errors, 8 figures; appendix_E 0 errors, 5 figures; 15/15;
  E3 PASS (223 identical / 1 changed / 4 inserted; 263). Against NK0 only Code Cell A's output
  changed, apart from Code Cell 2b's and E2b's machine-timing `cost:` lines. main was run a second
  time after NK-F6's fix; the diff between the two runs is the header lines alone.
- **NK-F6: the block's header and Appendix A cited Eq. (2) for the trapezoidal weights.** Eq. (2) is
  the quadrature inner product, and Text cell 3 §1 says only "fixed positive quadrature weights";
  the trapezoidal rule lives in Code Cell 1's `build_grid`. Both now cite `build_grid`.
- **NK-F7 (C6 sweep): two derived numbers replaced by printed ones.** "Within four cells of the
  floor" became the printed ranges (119–121 at the floor, 117–120 at K = 81), and "three statuses
  change at K = 61" became "only 33 of 36 agree". Every numeral in Appendix A's new paragraph is
  found in Code Cell A's output.
- **NK-F8 (NK5): the K = 101 clause went to the first quote of each count per text cell**, three
  sites (Text cell 4's band of 33; Text cell 6's 33 and 13), not all six, so as not to repeat it.
  The agent's scoping, named to the user.
- **NK-F9 (§4.3): the warning was placed after the refinement/half-width pair, and E3's sentence
  before it**, so that "the companion to that one" keeps its antecedent and E3's "every one of these
  numbers" does not appear to cover Code Cell A, which E3 does not replay.

---

*Full original:* `git show a32d059:agent/node_count_2026-09-24.md`

---

<a id="r18" name="r18"></a>

## 18. The outline's organization, and what belongs in the notebook

*Was* `agent/review_2026-09-24_outline_organization.md` (folded under `agent/agent.md` §5.3 on 2026-09-24)

**Opened** 2026-09-24 14:19 · **Closed** 2026-09-24 · 5 commits to the record; the change itself is
`5fb809a`, `83aa693`, `b777247`, `f08ad77`

**Settled** OR-D1 (the line between result and technicality), OR9 (§4 split into §4.1 and §4.2);
revisions.md §16. **Confirmed by the user** ("Your decisions are confirmed"; "I agree with your
organization"; "approved. Start."), and folded at the user's instruction.

#### 1. The user's instruction

> Now review the entire outline and inspect the organization of content. Determine:
>
> 1. if any organization should be improved
> 2. if any content should be in the notebook instead following the rule that rationale and
>    discussions belong to the dissertation while technicality belongs to the notebook.
> 3. if any content in the outline already overlap with content in the notwbook. These should be
>    replaced by a pointer to the notebook.

**Scope read as**: `thesis_outline/sections_3-6.md` and `thesis_outline/background_sections.md`.
`thesis_outline/revisions.md` is the revision log, not the outline, and is where bookkeeping moved
out of the two files would go.

#### 2. The line between "result" and "technicality" (OR-D1, confirmed by the user 2026-09-24)

A dissertation's §4 must report results, and a pointer cannot replace a number the discussion argues
from. The agent's line, **confirmed by the user**:

- **Stays in the outline:** every rationale and discussion; every number a claim in §§4–6 argues
  from (§4.4's table; the 33 and 13; the 15 and 9; one ladder figure per guard); the drafting
  guards a writer needs ("never write …").
- **Becomes a pointer:** derivations; verification and precision figures (1.8e-15, 3.6e-15,
  7.4e-13, slope ratios); enumerations the argument does not use item by item (floor lists, the V's
  list, peak lists); and notes about how a count was computed.
- **Moves out to `revisions.md`:** provenance and history (raise chains, supersession notes, closed
  open items, ticked checklists).

Every finding in §§3–4 below is classed on this line. If the user draws it elsewhere, §4's list
shrinks or grows but its entries stay valid.

#### 3. Findings: organization (question 1)

- **OR1. The header is stale.** `sections_3-6.md` line 4 says "approximately **5,600 words**"
  (the table sums to 6,310) and lists Appendices A–D, omitting F, which §5.2 is written against.
- **OR2. Bookkeeping sits inside both outlines.** In `sections_3-6.md`: the word-allocation raise
  chain and its "does not reconcile" note (lines ~139–157), "What this table does not do" (~186),
  "Open items" (all four closed, ~1538), and "Sources for §5.2" (a note on where §5.1's citations
  went, misnamed). In `background_sections.md`: the header's revision history, the raise history
  in "Target length", the thirteen-item drafting checklist (all ticked, with audit evidence), and
  the reference list's verification log. **Proposal:** move all of it to `revisions.md`; keep the
  table, the targets and the reference entries.
- **OR3. Provenance runs through the prose instructions.** Tags like "(R2)", "(PP10)", "since
  2026-09-23", "supersedes the 2026-09-23 ruling", "the agent's addition to R19" appear mid-bullet
  throughout. **Proposal:** keep a decision ID only where a writer must honour a ruling; move
  histories to `revisions.md`; set writer's notes in one consistent form (*(Writer's note: …)*),
  which the file already half-uses.
- **OR4. §5.1 contradicts its own ordering instruction.** Its frame says **the complexity saving
  leads** and the conjecture is second, but the body puts the P-8 floors bullet, the five-move
  conjecture and its four-move weighting **before** "The design: resolution as a negative search".
  **Proposal:** frame → the design and its savings (the specification, first motivation) → what the
  criteria add (floors, conjecture, its weight) → what is not derived → the gain and the standing
  qualification. Optionally split the criteria reading into its own subsection. Word count
  unchanged.
- **OR5. §5.5 is overloaded and unsorted** (745 words, thirteen bullets mixing four kinds of
  limit). **Proposal:** group it under four run-in heads — *the numerical substrate* (Z, K, the
  (K, Z)(n) proposal); *the architecture* (linear-Gaussian, the relay, m = 2, not learned);
  *stipulations* (uniform exposure, the inventory, Tier B); *open* (the read-out's locality). Two
  bullets duplicate other sections and shrink to a line each (OR7).
- **OR6. The scope decision's Tier C no longer describes the outline.** Tier C says grid refinement
  and the μ_u/ℓ₀ common-mode invariance are "left in the notebook and cited", but §4.2 quotes the
  invariance's measured instance and §§4.3, 5.5 carry grid refinement at length. Resolved either by
  the pointers of OR-P7, OR-P9 and OR-P15, or by moving those items to Tier A. The agent recommends
  the pointers.
- **OR7. The same content is stated in several sections of the outline.**
  1. The constructive claim's numbers appear three times (Central claim, §§4.4–4.5, §6 item 3), and
     the Central claim also carries the Z-ladder figures (32, 15, 0, 0, 0 / 22, 9, 0, 0, 0). Keep
     the numbers in §4.5 and the claim in words, with "(§4.5)", in the other two.
  2. How Z reaches the verdict (B orthonormalized under the grid's measure; the peak moves; the
     mode position criterion moves by definition) is explained in both §4.2 and §5.5. Keep the
     guard in §4.2 and the mechanism in §5.5.
  3. Halting by tolerance is argued in §5.3 and again in a §5.5 bullet. §5.5 keeps one line and a
     pointer.
  4. §4.6's numbers (2.126, 26, 4,823, 7.9e6) reappear in §5.3. §5.3 cites §4.6.
  5. Commitment 7 and the relay's ordering τ_r ≤ τ_ε (F26) are stated in §3.4, §5.5, and
     background §§2.1, 2.4, 2.6 and 2.7. State the ordering once in background §2.6 and once in
     §3.4; the rest point.
  6. The override law appears in background §1.3, §4.5 and §5.6, and the Cremers parallel's counts
     in background §1.3 and §4.4 (see OR8).
- **OR8. The background quotes measured counts, against its own rule.** Background §1.3 Beat 3
  gives the anti-exhaustive direction's counts ("under all four priors that have a row at the
  weaker lexical strength, and under two of five at the stronger …"), while §2.2 closes on
  "nothing measured enters the background (BG7)". **Proposal:** the forward pointer names the
  parallel and sends the counts to §4.4.

- **OR9. The Xiang comparison is evaluation, not discussion (the user, 2026-09-24).**
  > I think the evaluation against Xiang data are essentially evaluations rather than discussions
  > […] The content that are already in section 4 is evaluation on scalar implicature
  > specifically. So any existing 4.* should be 4.1.* instead; then any evaluation against Xiang
  > should be 4.2.*

  **The new §4**, with a two-line opening naming the two evaluations and their different
  configurations:
  - **4.1 Scalar implicature** — the present §§4.1–4.6 become §§4.1.1–4.1.6, content unchanged by
    this task (4.1.1 What is compared; 4.1.2 The criterion; 4.1.3 The specification holds; 4.1.4
    The five priors; 4.1.5 The plane; 4.1.6 What the verdict needs, against what θ\* costs).
  - **4.2 Scale classes against Xiang et al. (2022)** — §5.2's measurements move here:
    4.2.1 *What is tested, and at what configuration* (n = 4, a fitted Λ, H1 and H2 stated as what
    is tested, the open-scale half untested, the ensemble is the inventory's); 4.2.2 *Where the
    model matches* (the fits, the half-width control, the utility level's gain, the image-type
    sign); 4.2.3 *Where it does not* (the residuals); 4.2.4 *How far the utility level reaches*
    (Eq. F3's sign result and the Eq. 24 limit as measured facts; the parity loadings as a pointer
    to Appendix F).
  - **§5.2 stays numbered §5.2** and keeps the discussion: why no position is taken on H1, the one
    causal statement, what the comparison is worth against Xiang et al.'s conclusion, the
    calibration, and the θ_A instinct. About 500 of its 860 words move to §4.2; the total stays.
  - **Consequences the move exposes.** (i) §4.1.1's "all internal to the model; no quantitative
    comparison offered" is scoped to §4.1 by the numbering, and §4.2.1 states its own comparison;
    Xiang et al.'s own models' R² stay cited as *their reported fits*, not as a comparison this
    dissertation runs. (ii) §4.2.1 says §4.1.2's criterion does not apply there. (iii) Pointers to
    §5.2 for the comparison are re-aimed: Central claim, the scope table's Tier A row, §5.6's
    fourth prediction, §6 item 4, background §1.7.
  - **Cross-references.** "§4.x" → "§4.1.x" in the live files: `sections_3-6.md` (94),
    `background_sections.md` (13), `agent/decisions.md` (26), and one comment in Code Cell A
    ("Sec. 4.5"; a comment, so no re-execution). `revisions.md` (100) and `agent/history.md` are
    logs: a mapping note at the head of `revisions.md` §16, and the binding lists of §§14–15
    updated, rather than rewriting history.

#### 4. Findings: content (questions 2 and 3)

Checked against the notebooks' markdown on 2026-09-24. "In the notebook" means the passage or its
numbers are already stated there. "Not in the notebook" means the technical content lives only in
the outline.

##### Technical content not yet in a notebook (question 2)

- **OR-N1. §5.1's cascade derivation.** Substituting χ_D for **1** in Eq. (C1), so that a
  complementary pair within a domain costs no dimension at any cascade depth, is a derivation,
  and no notebook carries it (no "χ_D" or "cascade" in any markdown cell). **Proposal:** a short
  section of Appendix C states and proves it; §5.1 keeps the claim ("a binary cascade needs m = 1
  at every level, so it is local without the relay") and points there.
- **OR-N2. §5.5's claim that the Z dependence sits below the criterion.** "A projection taken in
  L²([−Z, Z]) … only a projection under a fixed reference measure would [remove it], and that
  breaks the BᵀWB = I that Eq. (B2) assumes" is a technical claim that no notebook states
  (Text cell 3 §1 has the L² fact, not the consequence). **Proposal:** a sentence in Appendix A's
  half-width paragraph or in Text cell 3 §1; §5.5 keeps "reformulating the criterion cannot remove
  it" and points.
- Nothing else found. The rest of §5.1's design argument (log-odds absorbing the normalization,
  the anchoring proviso) is rationale, and its technical conditions already point to Text cell 3
  §8.6.

##### Content already in a notebook, to become a pointer (question 3)

| ID | Outline site | Already in | Keep in the outline |
|---|---|---|---|
| OR-P1 | §3.2, the grid's two parameters | Text cell 3 §1 | one sentence: K discretizes, Z bounds |
| OR-P2 | §3.2, R18 reason 2's formula (σ_L − σ_S)ℓ₀/S; Eq. D7's 2BᵀWℓ₀ | Appendix D §5 | the three reasons in words |
| OR-P3 | §3.3, the projection warning's exact form (BᵀW**1** = 0; Eq. 15 carries the constant) | Appendix D §5 | the parallel and the warning in words |
| OR-P4 | §3.4, the four convergence results; the stiffness ratio 404.8 and the 810.69 writer's note | Text cell 3 §8.2; Text cell 4, *Integration cost and conditioning* | "four results kept apart"; "conditioning decides what is reachable" |
| OR-P5 | §3.4, the relay's mechanics (Eqs. E1, E4, E4a, E6; F26; O6) | `appendix_E.ipynb` E.1 | the sum relocated, not removed; the cost is an ordering |
| OR-P6 | §3.5, the parity derivation's steps | Appendix C §5 | the rationale for m = 2 and the scoped necessity |
| OR-P7 | §4.2, the invariance instance (3.6e-15 over sixty settings; a fifth of Δ) | Text cell 5 | the guard in words |
| OR-P8 | §4.2, the Z ladder's peak list and the two cautions (brackets; decayed sign flips) | Appendix A (half-width paragraphs) | the guard and one figure |
| OR-P9 | §4.3, the check-by-check figures | Code Cell 2's check table | "reported as a table"; the K/Z pair; the K warning |
| OR-P10 | §4.4, the diffuse priors' peak lists; the 8-rows/5-priors note; "exact to 1.8e-15" | Text cells 4 and 4b | the table, the conjunction counts, the delta-like row |
| OR-P11 | §4.5, the floor enumerations, the V's list, the override slopes and ratios, the spread D, the least-θ_u ranges | Text cell 6 | the floors' directions and crossing, the band, 33 / 13 / 15 / 9, the Z caveat |
| OR-P12 | §4.6, the integration numbers | Text cells 4 and 4b | the three facts §5.3 uses, once (OR7.4) |
| OR-P13 | §5.1, θ_u\* by inventory (−11.28, −44.18, −65.70, −28.44) | Appendix B | "depends substantially on the inventory" |
| OR-P14 | §5.2, the Eq. (F3) derivation and both "(Note for the notebook …)" asides (medians; the midpoint node's 0.0194) | Appendix F | the sign result in words; **delete the two notes**, since the notebook already has them |
| OR-P15 | §5.5, the K bullet's finer- and coarse-end numbers | Appendix A, *A third axis* | the suspected bound, what the evidence allows, the directions, the (K, Z)(n) proposal |
| OR-P16 | §5.5, the read-out bullet's "Sourced (C6)" counts | Appendix A, *Finding the peak* | the nuances and the candidate stipulation |
| OR-P17 | §5.6, θ_u\* set by 3𝔼_{p(y)}[c_y] | Appendix B | the prediction |

The background (`background_sections.md`) has no technical overlap beyond OR7.5 and OR8. Its
content is rationale and literature, as the rule wants.

#### 5. Proposed tasks (not started; wait for the user)

- [x] **OR0.** Checkpoint: clean at `574aa23`.
- [x] **OR-D1.** Confirmed by the user 2026-09-24 ("Your decisions are confirmed"), with the proposals of §§3–4.
- [x] **OR-A. Housekeeping** (`5fb809a`; OR3's history notes in `f08ad77`) (OR1, OR2, OR3): header, bookkeeping moved to `revisions.md`, one
  form for writer's notes. No content change.
- [x] **OR-S. The new §4** (`83aa693`) (OR9), before any pointer pass, so that pointers are written against
  the new layout: renumber, move §5.2's measurements to §4.2, add §4's opening, re-aim references,
  re-sum the word table.
- [x] **OR-B. Notebook first** (`b777247`) (OR-N1, OR-N2): Appendix C and Appendix A (or Text cell 3 §1) gain
  the two technical passages; no code changes, so no re-execution is needed. Code before prose does
  not bind here, since neither passage quotes a number, but each is checked against the equations it
  cites.
- [x] **OR-C. Pointers** (`f08ad77`) (OR-P1 to P17), section by section, keeping what the table's right column
  names.
- [x] **OR-D. Restructure** (`f08ad77`) (OR4 §5.1 order; OR5 §5.5 grouping; OR6 Tier C; OR7 de-duplication;
  OR8 background §1.3).
- [x] **OR-E. Word budget.** No budget line changed: the detail moved out was the outline's, not the dissertation's; the table was rebuilt at OR-S (Total 6,350). Pointers shorten the outline, not the dissertation's budget, unless a
  budget line was paying for the moved detail; re-sum where it was.
- [ ] **OR-F. Close**: dangling references, C6 sweep, `revisions.md` §16, fold.

#### 6. Findings log

- **OR-F1 (OR-A): §5.1 never carried the citations "Sources for §5.2" said had been redeployed
  into it.** No Rooth, Kratzer & Shimoyama, Katzir or Fox & Spector appeared in §5.1. They are now
  placed in the design's "inventory at any one level is binary" bullet (background §1.6 introduces
  all four).
- **OR-F2 (OR-S): the §4.1 heading was first written as 1,430 words**; its subsections sum to 1,930.
  Corrected before commit.
- **OR-F3 (OR-C): two pointers first named the wrong home.** The utterance-contrast spreads across
  priors (0.0575, 0.0001) and the Z ladder's peak list (0.8516 …) are printed by code cells, not
  stated in markdown; the pointers now name Code Cells 2 and 2b, and Code Cell A.
- **OR-F4 (OR3): decision IDs were kept, revision-plan IDs mostly kept.** Only dated history
  ("since 2026-09-23", "supersedes the ruling", "settled on …", "New.", raise notes) was removed.
  A bare ID like (R14) or (R16) often names a ruling the writer must honour, so a blanket strip
  would have lost rulings. The background's "the previous draft …" instructions were kept: they
  direct a revision of existing prose.
- **OR-F5 (OR7.1): the conclusion's item 3 now states the result in words with pointers**, as the
  confirmed proposal said, so the four headline counts appear in §§4.1.4–4.1.5 only.
- **OR-F6 (OR-B): the orthonormality claim was checked before it entered Appendix A.** Eliminating
  x gives Eq. (B1)'s scalar ratio only when BᵀWB = I; otherwise the denominator is a matrix.

---

*Full original:* `git show 0f3bb42:agent/review_2026-09-24_outline_organization.md`

---

<a id="r19" name="r19"></a>

## 19. The computational complexity of the simulation, and cost in the dynamics

*Was* `agent/complexity_2026-09-24.md` (folded under `agent/agent.md` §5.3 on 2026-09-24)

**Opened** 2026-09-24 16:35 · **Closed** 2026-09-24 · 13 commits to the record; the change itself is
`0475a21`, `ec2eb0d` (Appendix G, Code Cell G, the §5.5 bullet), `cf2a25f` (the three levels),
`a202a6c` (outline §5.4, cost in the dynamics), `3dffadd` (CX5, λ_max(H) blockwise)

**Settled** I14 (the simulation's complexity; its 2026-09-24 findings), A22 (the true cost does not
take part in the dynamics; a proxy may), E20; revisions.md §§17–18. Every task confirmed by the user
and closed; folded at the user's instruction.

#### 1. The user's instructions

> now let's do this: we want a complexity analysis on the current implementation. Can you suggest
> how we go about it and where do we put the analysis?

> Is it big O or or big Theta?

> Approved. The total complexity uses big O, but how its arrived at should also be broken down. You
> should use big Theta wherever a tight bound is known and use big O only if not. Be clear that this
> is the complexity of the simulation in particular, not that of the architecture (correct?).

"Approved" covers the agent's proposal of the same session: three parts (network size, the cost of
one inference by closed form and by integration, the cost of learning θ_u), derived and then printed
(C6), step counts and not seconds, the evaluation harness's own runtime left out; a new Appendix G
with a Code Cell G in `main.ipynb`; the outline gets rationale and pointers, no new section; the
name "computational complexity", since "realizability" is O7's and "tractable" was rejected there;
§5.1's O(n) against O(log n) left out, being a claim about an architecture not built.

**The "(correct?)" was answered in chat before work began (agent.md §5.4, the user's phrasing):**
mostly correct, with one qualification. Time is the simulation's: a serial machine's Θ(Km) per
step, the Euler step count set by dt, and the closed form, which the network never takes. **Size
is the architecture's**: Θ(K + m) units and Θ(Km) synapses; the simulation's memory is that size
stored. **Settling time in units of τ_φ is also the architecture's**, and O7/§5.3 already carry it.
So the appendix is framed as the simulation's complexity, and names every line that is also a fact
about the architecture.

Later in the session, after the agent had twice misread the scope:

> I might not have explained myself clearly. We have three concepts at hand: the process, the
> architecture, the simulation. The architecture is essentially an algorithm which we claim to
> represent the true process. The simulation is an instantiation of the algorithm, and therefore a
> representation of the architecture. Therefore the simulation is to be understood as a
> representation of the true process. --- That being said, the simulation is not the only possible
> instantiation of the architecture, nor is the architecture the only possible representation of
> the true process. Hence when Appendix G's complexity is specifically the complexity of the
> simulation and should not be conflated with the unique complexity of the architecture.

> Good. Now Correct whatever you got wrong in Appendix G and such. Don't touch the
> cost-part-of-algorithm argument yet.

#### 2. Decisions this rests on

- **I14** (new, below): the framing, the notation rule, the placement. User's, 2026-09-24, except
  where I14 marks a part as the agent's.
- **B4**: the step-count ladder holds θ_u fixed, so it is a stated control, labelled in the output
  and justified in the prose.
- **C6**: every number Appendix G quotes is printed by Code Cell G.
- **C7**: no "condition" or "verdict" in the notebook. "Condition number" is used, with Text cell 3
  §2's precedent ("condition number 21.0"); the Θ requirement is written "requirement", not
  "condition".
- **§3.4 of the outline and BG13**: the *stiffness ratio* is not a condition number. Appendix G
  introduces the condition number κ(H) = λ_max/λ_min as a different quantity and prints both.

#### 3. Tasks, in order

- [x] **CX0. Checkpoint.** `git status` clean at `22c5b35` (2026-09-24).
- [x] **CX1 (2026-09-24). Code Cell G and Appendix G** in `main.ipynb`, cells 24 and 25; References
  moves to 26. ToC rows added (all links resolve); anchors `appg`, `appg-1`…`appg-4`, `codeg`;
  Eqs. (G1)–(G3), dangling-reference check clean. `agent/agent.md` §1 cell map (27 cells), §2
  item 5's regex (`[A-F]` → `[A-G]`), and the loud-dependency list. Main run twice (the first
  exposed CX-F5): **RUNNER OK, 0 errors, 8 figures, 943 s**. Acceptance PASS: spectrum gap 2.1e-15;
  all fourteen runs converged; decay × 8κ 1.0005–1.0334; every other cell's printed output
  identical to `22c5b35` apart from Code Cell 2b's `cost:` lines; C6 sweep of Appendix G clean. `0475a21`
- [x] **CX2 (2026-09-24). appendix_E re-run** after main's second run: **RUNNER OK, 0 errors,
  5 figures, 1985 s**; E2 19/19; E3 PASS on both cells, Code Cell 2 223 lines identical with the
  usual shape (1 changed, 4 inserted), Code Cell 2b 263 identical and nothing else. `0475a21`
- [x] **CX3 (2026-09-24). Outline**: §5.5's numerical-substrate group gets one bullet (82 words)
  on the simulation's cost, pointing to Appendix G and naming how n reaches the cost, the (K, Z)(n)
  proposal included; Tier C gains Appendix G. §5.5 745 → 830, §5 2,085 → 2,170, total 6,350 →
  6,435, headings in step. `revisions.md` §17 records it. `ec2eb0d`
- [x] **CX4 (2026-09-24). Records**: I14 and E20 in `agent/decisions.md`; findings CX-F1 to
  CX-F6 below. `0475a21`
- [x] **CX6 (2026-09-24). Correct the framing to the user's three levels** (CX-F7). Appendix G's opening and §3's
  closing paragraph, Code Cell G's header comment, the §5.5 bullet, `revisions.md` §17, agent.md's
  cell map, I14's finding. No printed line changes; notebooks not re-executed (markdown and one
  comment). `cf2a25f`
- [x] **CX5 (2026-09-24, opened as an open task; done at the user's instruction). Remove the avoidable
  Θ(K³) from `infer`** (CX-F2). **Closed**: see CX-F8 for what was done and the acceptance result. `3dffadd`
  `stiffest_state_rate` finds λ_max(H) by a dense eigendecomposition of the (K + m)-square H, and
  `infer` calls it twice per inference (the tolerance and τ_ε); Eq. (G1) gives λ_max(H) = θ_u² + 2
  in closed form at σ = 1 and BᵀWB = I. **What the fix has to respect:**
  1. `code cell 1` and E1 both carry `stiffest_state_rate` verbatim (coupling 9): change both in
     one pass, lifted, not retyped.
  2. The closed form holds only at σ = 1 and G = I. The code carries σ symbolically and supports a
     non-orthonormal B, so either keep the decomposition as the general path with the closed form
     where its premises hold, or state the restriction; do not silently narrow the method.
  3. λ_max(H) keys the stopping tolerance (I3) and τ_ε (I4), so any change must reproduce it to
     roundoff: every step count in both notebooks must be unchanged, E3 included.
  4. Appendix G §2's table row and its "choices of this instantiation" sentence, Eq. (G3)'s K³
     term, and the outline §5.6 bullet's total all change with it (§5.5 until CX7's renumbering).
  Acceptance: both notebooks re-run, no printed line changes outside `cost:` lines and Appendix G's
  own, and λ_max agrees with the decomposition to roundoff at every configuration Code Cell G lists.
- [x] **CX7 (2026-09-24, opened as an open task). Can the cost take part in the dynamics?** Settled
  by the user as the dissertation's position (A22) and written as outline §5.4; the history of the
  question follows. The question as posed: RSA writes utility as informativeness minus cost; this model has
  no cost in its dynamics; would adding **Appendix G's** cost (this instantiation's complexity, read
  as a representation of the process's cost) to μ_u break locality or the construction?
  **The user's argument, as it stands:**
  1. The true cost is not available to the system at any time t: it is a property of the whole
     trajectory, halting step included, so no state before the halt fixes it.
  2. Adding it to the dynamics makes the system self-referential (φ at t depends on the cost, which
     depends on φ after t), and does so **even with locality set aside**.
  3. So any stipulated participation of cost in the dynamics is not the true cost. Once a term takes
     part, the true cost is the cost of the modified system; the two agree only at a fixed point
     C = cost(dynamics given C), which the evaluator can solve for and the system never computes.
  4. RSA's own treatment of cost is set aside by the user as not obviously right; nothing here rests
     on it.
  **Corrected on the way (the user's):** committing this instantiation's cost to the algorithm is
  not a confusion of levels. It makes this instantiation the algorithm, which is one more commitment
  and no defect in itself. The agent's argument from non-uniqueness had cause and effect reversed and
  is withdrawn; the objection that remains is the self-reference of 1–3.
  **Qualifications the agent raised, not yet discussed:**
  - (a) Of N ≈ 8κ(H) log(a/tol) (Eq. G2), the factor κ(H) = θ_u² + 2 is a function of the current
    θ_u, fixed within an inference, and so is determined before the inference starts; only the log
    factor and the halting step depend on the trajectory. Coupling κ(H) into μ_u would still close a
    loop, μ_u → θ_u\* (Appendix B) → κ(H) → μ_u, but a loop in what determines what rather than in
    time. So "not available at any t" holds of the full cost, not of its dominant factor.
  - (b) θ_u changes between inferences (τ_θ ≫ τ_φ), so the realized cost of a *completed*
    inference could reach the slow timescale as ordinary feedback without self-reference. It would be
    the cost of past inferences, never of the current one; and it needs a halting signal this phase
    does not commit to (A19 is a direction; the λ_max-keyed tolerance is D12's open locality problem).
  - (c) On the locality side, for any per-utterance or per-trial μ_u: Bogacz encodes v_p in synaptic
    strength, maintained over the lifetime, so a μ_u that changes with the input stops being a
    parameter and becomes an input activity at the top of the chain; and a y-dependent prior on φ_u
    makes the directed generative model cyclic unless the utterance's form is split off as a root
    observation. Both were raised under the agent's first, mistaken reading (utterance complexity in
    RSA's sense) and may or may not bear on the reading above.
  **The user's ruling on (a) and (b), 2026-09-24:** agreed, both. They are the **forms in which a
  proxy of the cost can take part in the dynamics**: (a) a configuration-level proxy, κ(H), available
  before an inference starts, whose coupling closes a loop in determination and not in time; (b) a
  cross-trial proxy, the realized cost of completed inferences fed to the slow timescale, conditional
  on a halting signal. Neither is the true cost of the inference in progress, which steps 1–3 keep.
  **Next (the user's):** before steps 1–3 are settled, clear what "self-referential" commits the
  argument to, against the literature on self-reference (Hofstadter's GEB; Open questions about time
  and self-reference in living systems, in the user's reading list).
  **The literature review (agent, 2026-09-24) and the user's rulings on it.** Read: Abramsky,
  Banzhaf, Caves, Levin, Machado, Ofria, Stepney & White (2026), *Open questions about time and
  self-reference in living systems*, R. Soc. Open Sci. 13: 261059 (the user's reading list); searched
  and verified: Wolpert (2008, Physica D 237: 1257–1281); Kauffman (2005, EigenForm, Kybernetes 34:
  129–150) and von Foerster on eigenbehaviour; Russell & Wefald (1991, AI 49: 361–395); Russell &
  Subramanian (1995, JAIR); Mar & Grim (1991, Noûs 25: 659–693); Niv, Daw, Joel & Dayan (2007,
  Psychopharmacology 191: 507–520). From memory, unverified: Hofstadter (1979, 2007); Rosen (1985,
  *Anticipatory systems*); Shenhav, Botvinick & Cohen (2013, Neuron). Already in the dissertation's
  list: Griffiths, Lieder & Goodman (2015); Lieder & Griffiths (2020); Friston (2010).
  What bears on the argument: the paper's §4.2 (self-reference is paradoxical only in a timeless
  projection; in natural time a reference to oneself is resolved by a future self, and, after Rosen,
  a system can be driven by an anticipated future state, not an actual one) diagnoses steps 1–2 and
  names (a) as anticipation and (b) as the spiral; its §2.2 (whole-to-whole self-reference is not
  necessarily paradoxical); its footnote 8 (a fixed update rule admits closed forms, a self-modifying
  one in general does not); its §6.1.2 (eigenforms: a self-referential equation's solution realized
  by unwinding it in time); Bennett's criterion for representational time as the paper reports it
  (met by θ_u, not by the fast subsystem). Bounded optimality and resource-rational analysis place
  the true cost outside or across runs, not inside the running algorithm: the established position
  closest to the user's. Niv et al.'s tonic average reward rate is a biological instance of (b).
  The free-energy principle's complexity term is a state function and takes part without
  self-reference, which fixes the scope of step 1.
  **Amendments, approved by the user 2026-09-24:**
  - Step 1 names its object: the true cost is a **functional of the trajectory** (steps, settling
    time, dissipation). Costs that are functions of the current state are out of its scope and can
    take part without self-reference.
  - Step 2 says **self-referential, not paradoxical**. The obstacle within an inference is causal:
    the present state would have to be driven by the completed trajectory, a future self; only an
    anticipated cost can do that (Rosen).
  - Step 3 is restricted to **the inference in progress**. Across inferences, (b) iterated,
    C_{k+1} = cost(dynamics given C_k), reaches the fixed point as an eigenform if the map is a
    contraction, and oscillates or diverges otherwise.
  - The argument is kept **free of Gödel, Turing and Wolpert**: the dynamics here are predictable
    from outside to within constants (Eq. G2), and the argument rests on the temporal premise alone.
  **The user's further instructions, 2026-09-24:**
  > Nevertheless, I think this line of literature is worth a footnote.
  > Besides that we want to lead the argument with one background sentence of why we brought it up:
  > both neo-Gricean literature and Relevance Theory involves cost in their dynamics. We want to
  > discuss what cost-in-dynamics means to a system like what is instantiated in this dissertation.
  - **A footnote** on the classical limits of self-reference (Gödel, Turing, Wolpert 2008): why the
    argument does not rest on them, with pointers to the tradition that treats self-reference as
    unfolding in time (Hofstadter; Abramsky et al. 2026).
  - **A lead sentence**: neo-Gricean pragmatics and Relevance Theory both put cost into
    interpretation; the question is what cost in the dynamics means for a system of the kind
    instantiated here. **Accuracy point raised with the user (agent.md §5.4), awaiting a ruling:** the
    two put different costs there. Neo-Gricean cost (Horn's 1984 R-principle; Levinson's 2000
    M-principle) is mainly the *speaker's* economy of expression, which the hearer reasons *from*: a
    represented quantity, a function of the utterance's form, which steps 1–3 do not exclude. Relevance
    Theory's effort is the *hearer's own* processing effort, part of what relevance is and of when
    comprehension stops (Sperber & Wilson 1995; Wilson & Sperber 2004): squarely in scope, and its
    stopping rule parallels A19's halting question. Neither work is yet in the dissertation's
    reference list (only Horn 1972 and Levinson 2000 are).
  **Ruled by the user, 2026-09-24:** the lead does not expand on what the traditions say; it cites
  them with cf. in parentheses, and standard RSA joins the list. The footnote is approved. Wording
  as approved (cf., not c.f.: APA's form, and main.ipynb's "(cf. Bogacz Eq. 42)"):
  > *Lead.* Neo-Gricean pragmatics (cf. Horn, 1984; Levinson, 2000), Relevance Theory (cf. Sperber
  > & Wilson, 1995) and standard RSA (cf. Frank & Goodman, 2012; Goodman & Frank, 2016) all give cost
  > a role in interpretation; we ask what cost in the dynamics would mean for a system of the kind
  > instantiated here.
  > *Footnote.* The argument does not rest on the classical limits of self-reference — Gödel's
  > incompleteness theorems, the undecidability of halting (Turing, 1936), or the physical limits on
  > self-prediction (Wolpert, 2008) — which concern systems in general; the dynamics here are
  > predictable from outside to within constants (Appendix G, Eq. G2), and the argument needs only
  > the weaker, temporal premise. For self-reference treated as a process unfolding in time rather
  > than as paradox, see Hofstadter (1979) and Abramsky et al. (2026).
  The accuracy point on the two traditions' costs is thereby moot for the lead (it names no cost).
  New reference-list entries needed when it is written: Horn (1984), Sperber & Wilson (1995), Turing
  (1936), Wolpert (2008), Hofstadter (1979), Abramsky et al. (2026); Frank & Goodman (2012), Goodman
  & Frank (2016) and Levinson (2000) are already there. Verify Horn 1984, Sperber & Wilson 1995,
  Turing 1936 and Hofstadter 1979 against their sources before entering them.
  **Closed, 2026-09-24.** The user: "amended steps 1-3 are the dissertation's position. Your argument
  placement and length are approved." Written as `sections_3-6.md` §5.4, *Cost in the dynamics*
  (about 250 words), after §5.3, the old §§5.4–5.6 renumbered §§5.5–5.7 (`revisions.md` §18);
  decision A22; nine reference-list entries, each now verified against its source, Hofstadter 1979
  and Rosen 1985 included. Shenhav et al. (2013) and Niv et al. (2007) are not cited. `a202a6c` Earlier
  candidates for placement, kept for the record
  (candidates: an `agent/decisions.md` entry; §5.3, which interprets the cost;
  §5.5; Appendix G).

#### 4. Findings

- **CX-F1. The spectrum of H is closed-form (Eq. G1).** At σ = 1 and BᵀWB = I:
  {1 (m times), 2 (K − m times), θ_u² + 2 (m times)}, so κ(H) = θ_u² + 2, independent of K and m.
  Checked to 2.1e-15 relative over 45 configurations (scratch probe, 2026-09-24; Code Cell G
  prints it). λ_min(H) = 1 is the "rate is 1" `infer`'s docstring already names.
- **CX-F2. `infer` pays Θ(K³) per call for a number Eq. (G1) gives in closed form.**
  `stiffest_state_rate` runs a dense eigendecomposition of the (K + m)-square H, and `infer` calls it
  twice (the tolerance and τ_ε). At K = 101 it is negligible against the steps; at K = 3201 it is
  3.2 s per call on this machine, against 0.06 s of stepping at θ_u = 2. **Not changed**: it is
  `code cell 1` and E1 (coupling 9), and outside this task. Named to the user, who made it an
  open task to fix: **CX5**.
- **CX-F3. The step count is Θ(κ log) in every printed run.** The largest derivative's decay per
  step over the second half of the run, × 8κ(H), is 1.0334 at κ = 6 falling to 1.0005 at κ = 402:
  the slowest mode is excited, which is the requirement the lower bound needs. N/κ is 176–204 and
  does not move with K (1223, 1224, 1223 at κ = 6) or with m (182.3, 187.0, 187.5 at κ = 102).
- **CX-F4. The architecture's settling time does not carry θ_u².** *(Its framing is superseded by
  CX-F7: the settling time is a quantity of the shared equations, not "the architecture's" cost.)* N dt/τ_φ falls from 25.5 at
  κ = 6 to 22.0 at κ = 402. The growth of N with θ_u² is the separation 8λ_max(H) = τ_φ/dt counted
  in steps. The fall itself is the tolerance: it is keyed to λ_max(H) (I3), so log(a/tol) shrinks
  as θ_u grows.
- **CX-F5. At the sizes run, the wall clock does not show the per-step Θ(Km).** At θ_u = 2 the
  per-step time was 45–53 µs from K = 101 to 3201, and the K = 3201 figure came out negative in the
  first full run (−119.3 µs): 1224 steps are too few against two 3.3 s eigendecompositions. The block
  now times at θ_u = 20 (70,865 steps): 45.7, 48.9, 57.2, 67.0 µs at K = 101, 401, 1601, 3201 in a
  scratch run, so K × 32 costs × 1.5. A fixed per-operation overhead dominates the arithmetic. The
  eigendecomposition does show its growth. The appendix says so, qualitatively, and quotes no
  second.
- **CX-F6. n is not free of cost after all.** n appears in no per-step or construction count, but it
  sets θ_L, so c_y, so θ_u\*, so κ(H). The proposal's "n costs nothing at fixed K" was wrong as
  worded; the appendix says n enters only through θ_u\* (and through K under §5.5's proposal).
- **CX-F7. The first framing was wrong (the user's correction, 2026-09-24).** The agent's answer to
  "(correct?)" in §1 split time from size and gave the size and the settling time to "the
  architecture", on the grounds that a parallel instantiation updates every unit at once. That took
  one instantiation to be the architecture, and denied that the simulation's cost represents the
  process's. The user's three levels (§1): the simulation represents the process through the
  architecture, and its complexity is this instantiation's, not the architecture's unique one.
  Appendix G, the §5.5 bullet and I14 were written on the first framing; CX6 corrects them. The
  argument about cost taking part in the dynamics is held back by the user and not recorded yet.
- **CX-F8. CX5 done without narrowing the method.** The task allowed for keeping the decomposition
  as the general path; it was not needed. H couples φ_S to φ_u only through W^{1/2}B, so it splits
  into one 2 × 2 block per eigenvalue γ_j of BᵀWB, [[a, −θ_u√γ_j/σ_S], [−θ_u√γ_j/σ_S,
  1/σ_u + θ_u²γ_j/σ_S]] with a = 1/σ_L + 1/σ_S, and acts as a elsewhere; each block's larger root
  is at least a. `stiffest_state_rate` now returns the largest block root: exact at every σ and every
  B, Θ(Km²). Checked against the dense matrix to 2.1e-15 over 1,080 scratch configurations (K 11–201,
  m 1–3, five σ settings, orthonormal, random and rank-deficient B, θ_u 0 to 1407.77), and Code Cell
  G now prints 9.8e-16 over its 45 and 9.6e-16 over 90 more at σ ≠ 1. Lifted into E1 (the old
  methods were verbatim). **Acceptance PASS**: main RUNNER OK, 0 errors, 8 figures, 922 s, every
  printed line outside `cost:` lines and Code Cell G identical to `2fbc46d` (0 changed across ten
  cells), Code Cell G's step counts identical; appendix_E RUNNER OK, 0 errors, 5 figures, 2006 s,
  every printed line identical, E2 19/19, E3 PASS (223 and 263 identical, the usual shape). C6 sweep
  of Appendix G clean. λ_max(H)'s set-up now costs about 0.1 ms at K = 3201, against 3.2 s.
  Appendix G §1 gains the blockwise form (unnumbered, so Eqs. G2–G3 keep their numbers), §2's row is
  Θ(Km²), Eq. (G3) is O(Km(m + (θ_u² + 2) log(a/tol))), §4's memory and wall-clock sentences lose the
  decomposition; the outline §5.6 bullet follows; I14 and E20 gain findings; agent.md's coupling 9
  line counts re-measured (964 of 1006).

---

*Full original:* `git show 11d1a6f:agent/complexity_2026-09-24.md`

---

---

<a id="r20" name="r20"></a>

## 20. Cost, attribution and scope, after an external review

*Was* `agent/review_2026-09-24_cost_and_attribution.md` (folded under `agent/agent.md` §5.3 on 2026-09-24)

**Opened** 2026-09-24 20:06 · **Closed** 2026-09-24 · 2 commits to the record; the change itself is
`91cf560`

**Settled** findings under A22, A17, B11, I14 and E1; CF2 and CF3 resolved; E21; revisions.md §19.
The user's four rulings RVQ1–RVQ4 and the agent's calls confirmed; folded at the user's instruction.

**IDs.** Tasks RV0–RV8, the review's points RP1–RP6, questions RVQ1–RVQ4, findings RVF1–RVF12.

#### 1. The user's instruction

> Here are another agent's review. Let's address them:

The review, as a list of its points (the full text is in the session of 2026-09-24). It changes no
file and reports eight reproduced cells matching their saved output.

- **RP1.** §5.4 step 1: a trajectory functional of a deterministic system is fixed before
  execution, so "no state before the halt fixes" the cost is false; what holds is that this network
  has no mechanism supplying the cost during the inference. Step 2's anticipated/actual distinction
  does not show an anticipation cannot be exact. "Converges if the map is a contraction, and
  oscillates or diverges otherwise" is false: contraction is sufficient, not necessary.
- **RP2.** §4.2.2 and Appendix F call the gain over q_lit a "utility gain", but the comparison
  changes tempering and utility together. Minimum class at Λ = 48: q_lit 0.1034, tempered control
  0.2265, model 0.4339. Include the control; narrow the attribution in §§4.2–5.2 and the
  displacement §5.2's hedged causal statement rests on.
- **RP3.** §5.1: one midpoint cut is not a recursively balanced partition; O(log n) needs a search
  task, balanced cuts at every depth and a bound per level, and an O(n) baseline Appendix G does not
  set. The alternatives state is called both one real-valued log-odds unit and the indicator χ_D.
- **RP4.** §5.1 move 3 ("a mode is what commitment 3 says the system carries") and §5.5 ("one
  posterior", "the ½ tempering has no counterpart") predate the posterior/read-out repair.
  Distinguish questions the computational level leaves unspecified from ones it cannot pose.
- **RP5.** main.ipynb: Eqs. (21)–(22) pair an ordinary vᵀ∇²F v with a metric Hessian (the ordinary
  symmetric part of H has eigenvalue ≈ −0.711 at the defaults); Appendix G's step analysis should use
  `infer`'s update order (errors first); "n enters cost only through θ_u\*" is too strong (5,296,
  5,314, 5,103 steps at n = 2, 10, 100 with θ_u = 5, K = 101, κ = 27).
- **RP6.** Background §§2.2, 2.4 say Rao and Ballard (1999) did not impose locality; Bogacz (tutorial
  line 37) says their model fully satisfied it. "A non-Gaussian model would not yield subtractive
  errors" is too broad (Poisson log-link score y − e^η). CF2 and CF3 remain. The conclusion's
  "provably reaches it, with plasticity local at every m" needs a scope check.

#### 2. Verification (agent, 2026-09-24; checkpoint e62349d, clean tree)

Scripts in the session scratchpad, run against `code cell 1` and Code Cell F's own helpers.

- **RVF1 (RP1).** Confirmed. The §5.4 footnote itself says the dynamics are predictable from
  outside to within constants (Eq. G2), which is the review's point. `C_{k+1} = C_k/(1+C_k)`
  converges to 0 from C₀ > 0 without being a strict contraction on [0, 1].
- **RVF2 (RP2).** Reproduced exactly: absolute_min 0.1034 / 0.2265 / 0.4339. **New:** absolute_max
  0.9922 / 0.9929 / 0.9928, and **pooled 0.7676 / 0.8297 / 0.8189 — the tempered control fits better
  than the model over both classes.** Displacement in mean scale position, measured from the
  tempered control: model +0.92 (shapes) and +1.17 (artifacts), data −0.04 and +0.84; the tempered
  control itself sits +0.20 and +0.22 above q_lit.
- **RVF3 (RP3).** Confirmed at `sections_3-6.md` §5.1 (lines 909–936, "the comparison it invites is
  O(n) against O(log n)") and the central claim ("derived from the construction"); φ_a is "one
  log-odds unit" at the R4 bullet and "φ_a = χ_D, an indicator" in *What this dissertation does not
  derive*.
- **RVF4 (RP4).** Confirmed at §5.1 move 3 and §5.5's four instances.
- **RVF5 (RP5, metric).** Confirmed: at θ_u\* = −28.4375 the ordinary symmetric part of H has least
  eigenvalue −0.7109, while H's own least eigenvalue is 1.0000 and the coordinate Hessian
  −∂²F/∂x² = GH is symmetric (asymmetry 1.8e-14) and positive definite. Eqs. (21)–(22) are the
  coordinate Hessian's quadratic form with W-norms, equal to the G-pairing ⟨v, ∇²F v⟩_G; the text
  writes neither.
- **RVF6 (RP5, recurrence).** Confirmed: `infer` updates the error units first and the states from
  the updated errors. Per mode of H with eigenvalue λ, with dt = τ_ε/2 and τ_ε = τ_φ/(4λ_max), the
  implemented step is the 2 × 2 map u' = u/2 + λy/2, y' = y − u'/(8λ_max), of **determinant ½ and
  trace 3/2 − λ/(16λ_max)**: both roots real and in (0, 1) for every 0 < λ ≤ λ_max, the slow one
  μ = 1 − λ/(8λ_max) − (λ/(8λ_max))² + O((λ/λ_max)³); for λ = 1, 8κ(−log μ) = 1 + 3/(16κ) + O(κ⁻²). That gives
  **1.0333 at κ = 6** against Code Cell G's measured **1.0334**, and 1.0005 at κ = 402: the exact
  recurrence explains the printed decay, which the leading-order argument (→ 1) did not. The
  code comment in `infer` ("explicit Euler is stable … dt|s| ≤ 1") argues from forward Euler too.
- **RVF7 (RP5, n).** Reproduced exactly: 5,296 / 5,314 / 5,103 steps, λ_max = 27 at all three. n
  moves φ_L and so the start's derivative a in Eq. (G2)'s log factor. (Corrected by RVF11: a does
  not move; a₁ does.)
- **RVF8 (RP6).** Confirmed at background lines 450–456 and 530–532, and a third site the review
  did not name: `appendix_E.ipynb` cell 7 ("Rao and Ballard (1999) … does not impose it"). The same
  tutorial line says Friston (2005) did **not** fully satisfy the constraints. CF2 (Text cell 3
  §8.3) and CF3 (Appendix B) are still in main. Appendix E's relay convergence is a subsystem
  spectrum (Eq. E5) plus measurement, so "provably reaches it" and "local at every m" hold of two
  different networks.

#### 3. The user's rulings (2026-09-24, in chat)

- **RVQ1 (RP1): architectural claim.** Step 1: the cost is fixed in advance, but only from
  outside; nothing in this network computes or reads it during the inference. Step 2 keeps the
  anticipated/actual distinction and says whether an anticipation could be exact is not argued.
- **RVQ2 (RP2): three-way split.** Code Cell F prints the tempered control beside q_lit and the
  model; the prose attributes tempering and utility separately, reports the pooled reversal, and
  measures §5.2's displacement from the tempered control.
- **RVQ3 (RP3): conditional, order kept.** The saving is a conditional design argument (logarithmic
  if cuts stay balanced at every depth, for a stated search task); it still leads because it needs
  no datum, and is no longer called derived. φ_a is one log-odds unit; χ_D is the domain its sign
  selects.
- **RVQ4 (RP4): "leaves unspecified".** §5.5 claims only questions the computational level leaves
  unspecified; the tempering instance goes, the delta instance is restated over the right
  variables; §5.1 move 3 says the construction infers a field configuration and locating its peak
  is a further operation.

The agent's own calls — the wording of the factual fixes (Rao and Ballard, the Gaussian sentence, CF2/CF3, the conclusion's scope), carrying "comes closest to supplying" into the central claim, and not re-executing appendix_E — were **confirmed by the user on 2026-09-24**.

#### 4. Tasks

- [x] RV0 (2026-09-24): checkpoint — clean tree at e62349d.
- [x] RV1 (2026-09-24): Code Cell F — tempered control in F.2, F.3 (tempering and utility columns
      replace "utility gain") and F.9(d) (displacement from the tempered control). Scratch run
      reproduces RVF2 exactly.
- [x] RV2 (2026-09-24): Code Cell G — 'recurrence' column beside the measured decay (agree to
      ≤ 0.0002 in every row), every mode's factors checked real, block 2b the n ladder with a₁.
      `infer`'s stability comment rewritten from the recurrence in `code cell 1`; E1's own shorter
      comment edited in place (it is one of coupling 9's six relay-carrying defs).
- [x] RV3 (2026-09-24): main re-executed — RUNNER OK, 0 errors, 8 figures, 897 s. Every code
      cell's stream output identical to the pre-run copy except Code Cells F and G (the new
      columns and block 2b) and Code Cell 2b's `cost:` lines (wall clock, which E3 drops).
      appendix_E not re-executed: its changes are one code comment and one prose sentence.
- [x] RV4 (2026-09-24): main prose, 14 edits validated on a scratch copy first, then applied to
      the executed notebook and read back — Text cell 3 §8 (metric pairing, Eqs. 21–22, CF2),
      Appendix B (CF3), Appendix F §§3, 4, 5, 6, Appendix G (opening; §3's recurrence and n ladder).
      C6 sweep clean on both notebooks; no dangling equation reference.
- [x] RV5 (2026-09-24): `sections_3-6.md` — 25 edits, validated before writing and read back:
      central claim (three), word table (three rows), §§4.2.2, 4.2.3, 4.2.4, 5.1 (frame, search
      bullet, *most* bullet, φ_a/χ_D, underived item 1, move 3 twice), 5.2, 5.4 (steps 1–2, proxy),
      5.5 (heading, claim, counterargument, guard), 5.6, 5.7, §6 item 1.
- [x] RV6 (2026-09-24): `background_sections.md` — Rao and Ballard at §§2.2 and 2.4 (Friston 2005
      as the model that does not fully satisfy locality, already in the reference list), the
      subtractive-error sentence narrowed, the opening's "posable" clause (RVQ4).
      `appendix_E.ipynb` E.2's Rao sentence (no new citation: "by Bogacz's account").
- [x] RV7 (2026-09-24): `agent/decisions.md` — findings under A22, I14, A17, B11, E1; CF2/CF3
      resolved; E21. `thesis_outline/revisions.md` §19.
- [x] RV8 (2026-09-24): committed as 91cf560; the agent's calls confirmed by the user, the record
      folded here and pushed at the user's instruction.

#### 5. Findings log

(RVF1–RVF8 above.)

- **RVF9 (RV1).** Pooled over both classes the tempered control beats the model, 0.830 against
  0.819; on the maximum class the utility step is −0.000 (0.9928 against 0.9929). Raised with the
  user before any edit (RVQ2) and reported in §4.2.3 and Appendix F §5 without explanation.
- **RVF10 (RV1).** Eq. (24)'s limit ½(I + BBᵀW)(ℓ₀ − φ_L) doubles the span-B component of the
  tempered control, not of q_lit's field: the tempered control is the base the "doubling" was
  always relative to, which is why RVQ2 measures the displacement from it.
- **RVF11 (RV2).** The start's largest derivative a is the same at n = 2, 10, 100 (2661.58): n moves
  N through a₁ alone. The review's "forcing and modal amplitudes" is right about the second.
- **RVF12 (RV4).** The prose script's Appendix G pattern failed its pre-write validation on a line
  wrapped at "appears / in no count"; nothing was written, the pattern was fixed and the script
  re-validated on a scratch copy before it touched main.

*Full original:* `git show 0b33425:agent/review_2026-09-24_cost_and_attribution.md`

---

<a id="r21" name="r21"></a>

## 21. The central claim reframed by the three questions, and the terms kept apart

*Was* `agent/central_claim_2026-09-24.md` (folded under `agent/agent.md` §5.3 on 2026-09-24)

**Opened** 2026-09-24 · **Closed** 2026-09-24 · commits `45b7654` (central claim), `0b7df81`
(the standing qualification), `f5ab22c` (C11's sweep), `79767d7` (§6 applied)

**Settled** C10 (the thesis is the answer to the three questions; scalar implicature the main
demonstration) and its findings; C11 (scalar resolution, implicature, strengthening); B12's finding;
revisions.md §20. Every task confirmed by the user and closed; folded on closing.

#### 1. The user's instruction

> I think the thesis is broader than the one you specified. I think the thesis is better described
> by the three questions that opens the background section. We have particularly used scalar
> implicature and the current implementation as the main demonstration.

and, on the agent's three consequences (a question is not a thesis, so the thesis is the answers,
and the "is" of the second question is answered at the architecture's scope; the outline's central
claim disagrees with the background; the alternatives level becomes a proposal the first answer
motivates):

> correct. Those three things do follow. Go ahead.

#### 2. Constraints the draft keeps

- **B12** (user, settled): "the constructive claim" names the position result, led by the cells
  whose baseline fails, the unconditioned counts after. §§4.1.4–4.1.5 cite it by that name, so the
  name stays, attached to the demonstration.
- **R2** and **B11**: the complexity saving leads the case for the level; the shift conjecture is
  second. **RVQ3**: the saving is a conditional design argument.
- The background's answers, cited and not restated: §2.2 (locality, the first answer), §2.6 (joint
  settlement at its true scope, the second), §1.5 (the demarcation problem), the opening's
  sub-questions (the third).

#### 3. The draft (replaces `thesis_outline/sections_3-6.md`, lines 10–78)

**Approved by the user and applied 2026-09-24**, verbatim.

---

## Central claim

The dissertation's thesis is its answer to the three questions the background opens with, and one
architecture answers all three together, because the constraint it is built under generates the
rest (background, *Opening* and *Closing bridge*). **Scalar implicature, run through the present
implementation, is the main demonstration**; §4.2's scale classes against Xiang et al. (2022) are a
second and smaller one. The demonstration is what §§3–4 build and measure, and §5 says how far it
carries each answer.

**The thesis: three answers.**

1. **What computational constraint might scalar resolution obey?** Locality, in Bogacz's (2017) two
   senses, taken as a design constraint on the build and treated as **generative** rather than as a
   check applied afterwards (background §2.2). It is what the utility basis puts under strain at
   $m>1$, what Appendix E's relay buys back at the cost of a fourth timescale, and what motivates
   the binary branching of the level §5.1 proposes.
2. **Is scalar resolution one pass?** In this architecture the interpretation is **co-determined**:
   given the lexical entry, which the utterance clamps, the world belief and the utility state
   settle together as the one maximizer of an objective strictly concave in both, and no literal
   interpretation is settled on the entry alone and then revised (background §2.6). **State the
   scope with the answer, because the question asks more than one architecture can.** The entry
   itself exists before any pragmatic influence; and the answer is about how this architecture
   computes the interpretation, not about how no architecture could, nor about what human
   processing does. The question asks *is*; a demonstration answers *can be*.
3. **Can patterns observed in scalar resolution be understood as algorithmic-level
   peculiarities?** Yes, for the three the background names, each shown or argued in this
   implementation:
   - *whether strengthening needs a within-trial competition among alternatives* — it does not
     need one to occur (the demonstration below);
   - *what underlies extreme-favouring resolution on complete scales* — argued from parity: the
     extreme-favouring axis is the even coordinate of the utility basis (Appendix C §5), and at
     $n=4$ the two absolute entries differ in that coordinate alone (§4.2.4);
   - *how the semantic/pragmatic division is drawn* — the division's form is the problem: the
     threshold $\theta_L$ is a semantic convention fixed by the predicate, sitting inside one
     free-energy inference, and the joint settlement of the second answer is the fact §1.5's
     demarcation problem is answered from.

   §5.5 extends the third answer by one step: some questions are ones the computational level
   leaves unspecified and an algorithmic account settles.

**The main demonstration: scalar implicature.** A predictive-coding network organized under the
free-energy principle, in which the observed utterance's lexical entry is the only lexical quantity
represented and no alternative is consulted at any point in an inference pass, reproduces part of
the profile of scalar strengthening. Movement of belief mass away from the *all* reading therefore
does not, by itself, require a within-trial computation over alternatives. What produces the
movement is measured rather than assumed: the utility level amplifies the observed entry's own
low-rank projection of the prior–lexicon net (Eqs. 23–24), under a gain $\theta_u$ whose value is
fixed by cross-trial exposure rather than by anything about the current trial.

**What the demonstration shows, the constructive claim.** Say what the network carries before
saying how often, because a count is only worth something once the baseline is out of it. **Where
the prior leaves the all-region in the majority, the network takes it out; where the prior puts
the settled field's peak inside the cell of *all*, the network carries it outside.** Both are
§4.1.2's position criterion, read through the two read-outs of §3.6. Part D's delta-like prior is
the case in a single row (§4.1.4), and across the plane the network does it in a minority of the
cells whose baseline fails a position criterion, under $q$ and, in a subset of those, under the
delta read-out (§4.1.5). **In every one of those cells the shift criterion is met as well**, which
the cell counts rather than the prose asserts: where the network changes the position verdict it
meets both criteria, under either read-out. **The conditioned counts are figures at the stipulated
half-width**, and they cannot outlast the shift criterion as the grid widens (§4.1.5). §4.1.2's
guard governs this claim as it governs the counts below it.

The unconditioned counts belong in the claim too, and only with what they include. Both conditions
hold under three of the five priors at $\Lambda=512$, the three with the most prior mass on the
all-region (§4.1.4), and across the plane in a band whose shape two opposed floors set (§4.1.5).
Under the delta read-out the same two counts shrink to the delta-like prior alone and a smaller band,
since **what survives the change of read-out is the position criterion and what does not is the
shift** (§3.6's position). **Each of these is a count in which the baseline is doing part of the
work**, which is why they stand after the paragraph above and not in place of it.

**What the first answer motivates: a proposed alternatives level.** It is a proposal the thesis
motivates, not a second thesis, and its case does not rest on the criterion failing (R2). It rests
on what such a level would save:
- branching logarithmic in the predicate's granularity, if its cuts stay balanced at every depth
  (§5.1: a conditional design argument, not a derived bound);
- one dimension per level, so plasticity is local without the relay;
- an affine generative map that keeps the convergence proof;
- a read-out that needs no normalization across the scale (§5.1);
- an end to learning short of a maximizer the slow flow never reaches, which the present
  architecture lacks (§5.3; argued, not derived);
- and, on the plane, a drain keyed to the alternative rather than to prior mass on the all-region,
  which would not carry the second condition's floor up as the first's falls (§4.1.5's floors;
  argued in §5.1, not measured).

**How the two criteria are read.** §5.1 states the reading, as a conjecture and not a measurement:
**the position criterion is what this architecture comes closest to supplying — one operation on
the settled field, locating its peak (§5.6) — and consistent shift is what the absent level would
supply** — with neither standing as the criterion of strengthening on its own, which is why §4.1.2
takes the conjunction. It is argued from §4.1.5's opposed floors and §4.1.4's rows, under the guard
§4.1.2 sets on $n$ and $Z$, and nothing here measures a level that is not built. **It is the second
motivation and not the first.** The case for the level is the complexity it would save (R2), a
conditional design argument from the construction that needs no datum; the conjecture is about
what *this* architecture cannot deliver, and whether strengthening must be a shift at all rests on
a baseline that is a construct in every account that has one (§5.1). Do not let the order slip.

**Such a level is compatible with this architecture; it is specified here and not built.** What
the dissertation contributes in its place is that specification: the construction the model works
under states exactly what any additional level must supply — a state space, a position in the
chain, generative maps in both directions, and a convergence argument — and §5.1 discharges as much
of it as the present results determine, naming precisely what is left.

**Standing qualification, carried into §5.** Neither the three answers nor the demonstration say
that human scalar strengthening lacks a within-trial alternatives computation, and nothing in this
implementation could show it: the model has no alternatives space to begin with. The claims are
about what the *effect* requires, and about what one architecture shows can be the case, not about
what human processing contains.

---

#### 4. What else would follow, not in the draft

- **§6 Conclusion** is organized by result (architecture; effect; position; scale classes), not by
  the three answers. Under this framing it should close on them. Not drafted.
- **Tier A** ("Why it is load-bearing") has no row for the three answers or for joint settlement;
  the background carries them.
- **`agent/decisions.md`**: a new entry recording the framing (the user's), and a finding under
  B12 that its object is now the demonstration's result.

#### 5. Tasks

- [x] CC1 (2026-09-24): draft written (§3 above) and set out to the user.
- [x] CC2 (2026-09-24): approved; applied verbatim to `sections_3-6.md`, replacing the old central
      claim through the rule before *Scope decision*; read back.
- [x] CC3 (2026-09-24): records — decision C10, B12's finding, `revisions.md` §20.
- [x] CC5 (2026-09-24): the standing qualification restated positively at its three sites
      (central claim, §5.1's closing bullet, background closing bridge), at the user's
      agreement; §6 will not repeat it (user).
- [x] CC4 (2026-09-24): §6 — plan set out first (user's instruction), drafted, revised for C11,
      the semantic/pragmatic bullet dropped (user), applied; word table 265 → 350.
- [x] CC6 (2026-09-24): C11's sweep (§7).
- [x] CC7 (2026-09-24): the division deferred to unclamping φ_L in the central claim and background
      §2.6; "joint settlement" named in the central claim and §2.6; records; folded here.

#### 6. §6

Plan agreed with the user: organized by the three answers; about 350 words (user approved the
length); the Xiang comparison under extreme-favouring (user); no standing qualification (user: made
elsewhere); the second answer **named joint settlement** (user), with the clamped-entry scope clause
kept and the staging and human-processing clauses left to the central claim and §5.1. Revised
2026-09-24 for C11: 3(a) is implicature without explicit competition, strengthening only in part.

**Approved and applied 2026-09-24**, the semantic/pragmatic bullet dropped at the user's
instruction (the division waits on unclamping φ_L).

One architecture, built under the locality constraint, answers the background's three questions
together, and scalar implicature is where it is shown.

1. **The constraint.** Under locality, a field-valued world state with a soft lexical entry
   competing additively against the world prior in one log-density (a placement the architecture
   commits to, §3.2) admits a closed-form stationary point and a recurrent network that provably
   reaches it. Plasticity is local at $m=1$, and at every $m$ with Appendix E's relay, whose added
   timescale the proof does not cover. The same constraint points the next level toward binary
   branching.
2. **Joint settlement.** Given the entry the utterance clamps, the world belief and the utility
   state settle together as the one maximizer of a single objective; no literal interpretation is
   settled first and then revised. The entry itself precedes pragmatic influence; what settles
   jointly is everything downstream of it.
3. **Two patterns, as algorithmic-level peculiarities.**
   - *Implicature without explicit competition, and strengthening only in part.* Where the prior
     puts the settled field's peak inside the cell of *all*, the network carries it outside with no
     explicit competition among alternatives, by amplifying the observed entry's own projection
     under a gain fixed by exposure — in one row of §4.1.4 and a band of the plane (§4.1.5), at the
     stipulated half-width — so the implicature is conventionalized rather than computed.
     Strengthening's shift shows in every one of those cells, but not consistently: it is met only
     where the prior already puts mass on the all-region, and does not survive the change of
     read-out.
   - *Extreme-favouring on complete scales*, argued from parity (the utility basis's even
     coordinate). On Xiang et al.'s (2022) items, the class fixed at its scale's own endpoint puts no
     upper bound on $\Lambda$ and the other requires a finite one, the direction the atomicity
     hypothesis predicts; the dissertation takes no position on it, and the residual is reported,
     not explained.
4. **The proposal.** A level representing competition among alternatives within the trial is
   specified, not built: first for the complexity it would save, a conditional design argument
   (§5.1), and second for the reading that consistent strengthening is what it would supply. Its
   algebra is not derived.

#### 7. The terminology sweep (C11, 2026-09-24)

The user's scheme: *scalar resolution* is picking a value on a scale; *scalar implicature* a
peculiarity of it (the position); *scalar strengthening* a proposed mechanism yielding it (the shift
is its signature). The mechanism is implicature **without explicit competition**: the exposure
ensemble is a kind of alternatives, used across trials. 26 edits, validated first and read back:

- `background_sections.md` §1.1 defines the three terms (and why the dissertation keeps apart what
  the literature uses interchangeably); the opening's first sub-question asks about implicature;
  §1.3's redeployment and §1.5's drafted paragraph use implicature; the closing bridge's quote and
  qualification say "no explicit competition among alternatives".
- `sections_3-6.md`: central claim (answer 3's first sub-question, the demonstration paragraph, the
  criteria reading, the qualification), §3.6, §4.1 opening, §4.1.2 (the two conditions, one per term,
  and the conjunction as implicature reached by way of strengthening), §5.1 move 2, the
  quantity/instrument bullet, the introspection bullet, the closing bullet, §5.7's first prediction.
- `main.ipynb` Text cell 4: the stance sentence ("as scalar implicature"), "the shift is relative to
  the prior", "the shift to follow from the lexical scale", the note on mechanism (typo
  "stenghtening" fixed), "without explicit competition among alternatives". No code cell prints
  either word: no re-execution.
- **Kept, by the rule in §1.1:** the mechanism sense wherever accounts "compute strengthening"
  (background §§1.3, 1.4, 1.8, Part I summary; outline §5.1's "pragmatic strengthening excludes
  again"), and cited constructs (the strengthened interpretation of §1.1, Chierchia's parses and
  local strengthening, the experimental reports of §1.4, Appendix B's Horn/Gazdar sentence).

*Full original:* `git show 79767d7:agent/central_claim_2026-09-24.md`

---

<a id="r22" name="r22"></a>

## 22. The introduction brought into line with C10 and C11

*Was* `agent/introduction_2026-09-24.md` (folded under `agent/agent.md` §5.3 on 2026-09-24)

**Opened** 2026-09-24 · **Closed** 2026-09-24 · commits `2eb4b05` (the draft and the definition),
`96d3150` (applied)

**Settled** C10's findings on the single feedforward pass and on where the semantic/pragmatic
sub-question belongs; revisions.md §20. Approved by the user and applied; folded on closing.

#### 1. The user's instructions

> Then let's look at the introduction.

The agent's plan (five items; the fifth, a line on "is" against "need not be", ruled **out** by the
user), then:

> item 5 is out. Now draft it.

The introduction is the background's *Opening*; the draft also covers background §2.6's answer
line and the closing bridge, which the plan named with it.

#### 2. What the draft must carry

- C10: the answers to the three questions are the thesis; scalar implicature is the main
  demonstration; question 2's answer is **no** (joint settlement of φ_S with φ_u given the clamped
  φ_L, not a single feedforward pass); the semantic/pragmatic division is posed and left open.
- C11: scalar resolution and scalar implicature defined before the questions use them;
  strengthening left to §1.1; "explicit competition", never "without alternatives".
- Composition guide 5a: "a single feedforward pass" is unsourced, so it is defined where the
  question first uses it — as the user defined it: it computes successive linguistic
  representations in sequence (lexical, situational, utility). The agent's first definition ("a
  semantic value and then a pragmatic one on it, once") was inaccurate (user) and is superseded.

#### 3. The draft as first shown (superseded in one place; see §5)

### 3a. Replaces the *Opening* (background lines 36–80), budget 245 → 320

```
# Opening: three questions, and the level they are asked at (about 320 words)
 
- **Main claim to establish:** Scalar interpretation is a test case for theories of inference
  because the listener must integrate lexical meaning, alternatives, assumptions about the speaker,
  and prior world knowledge — and because the field disagrees not only about the answer but about
  what kind of answer is wanted. **The dissertation's thesis is its answer to three questions about
  scalar resolution, and scalar implicature is where that answer is demonstrated.**
- **Material to include, in three moves.**
  1. *The explanandum, and the two terms the questions need.* **Scalar resolution** is picking a
     value on a scale. Introduce *some* as semantically compatible with *all* but often interpreted
     as *some but not all*: that interpretation, **scalar implicature**, is a peculiarity of scalar
     resolution. Leave *strengthening*, the mechanism proposed to yield it, to §1.1, which keeps
     the two apart.
  2. *The three questions*, stated as questions and in this order, so the reader knows from the
     first page that their answers are the thesis and that scalar implicature, run through one
     implementation, is the main demonstration:
     - **What computational constraint(s) might scalar resolution obey?**
     - **Is scalar resolution a single feedforward pass?** Define the term in the same sentence: a
       single feedforward pass computes successive linguistic representations in sequence — the
       lexical, the situational and the utility representations.
     - **Can patterns observed in scalar resolution be understood as peculiarities arising at the
       algorithmic rather than the computational level?** — with the three sub-questions named:
       whether explicit competition among alternatives is necessary to produce scalar implicature,
       and whether it is a separate module from world-prior inference; what mechanism underlies
       extreme-favouring resolution for complete-scale inference; and how the semantic/pragmatic
       division is drawn to begin with. **Say in the same place that the last is posed and left
       open at this phase**: the architecture takes the lexical entry as given, and the division
       cannot be drawn until the entry is inferred rather than supplied.
  3. *The level distinction, fixed by contrast rather than by definition.* [unchanged]
- **Evidence and citations:** [unchanged]
- **Guard against overclaiming:** Do not announce that either literature proves neural predictive
  coding. Do not promise that the dissertation settles the semantic/pragmatic assignment question:
  it poses it and leaves it open at this phase (move 2), and what it argues is only that the
  question's *form* presupposes staging (§1.5).
- **Drafting note.** [unchanged]
```

Also the *Scale and argumentative shape* line: "**Opening (about 320 words).** The explanandum and
its two terms; the three questions whose answers are the thesis, the third's last sub-question left
open; and Marr's levels, fixed by contrast with RSA." Target length 4,160 → 4,235.

### 3b. Background §2.6, the italic line under the heading

```
*This is the dissertation's answer to the second question, and the answer is **no**: given the
clamped \(\varphi_L\), scalar resolution here is the joint settlement of \(\varphi_S\) with
\(\varphi_u\), not a single feedforward pass. Note the warrant: the claim is about **staging**, not
about message direction.*
```

### 3c. The closing bridge's first bullet (budget unchanged, 120)

```
- State the three questions once more, and that one architecture answers them together because the
  constraint generates the rest — the one sub-question it leaves open, the semantic/pragmatic
  division, named as open, because the entry is taken as given:
  > The architecture is built under locality; given the entry the utterance clamps, it settles the
  > world belief and the utility state jointly rather than in a single feedforward pass; and it
  > yields scalar implicature with no explicit competition among alternatives at any point.
```

#### 4. Tasks

- [x] IN1 (2026-09-24): the plan set out; item 5 ruled out (user).
- [x] IN2 (2026-09-24): draft written (§3).
- [x] IN3 (2026-09-24): the definition of a single feedforward pass corrected by the user
      (successive linguistic representations in sequence: lexical, situational, utility).
- [x] IN4 (2026-09-24): the semantic/pragmatic sub-question moved from the third question to the
      second (user), in the draft and in the central claim; draft approved and applied to
      `thesis_outline/background_sections.md` (Opening, *Scale* line, target, §2.6, closing bridge);
      records; folded.

#### 5. As applied

The draft of §3 with one change: question 2 carries the division sub-question ("Name its
sub-question, how the semantic/pragmatic division is drawn to begin with, and say in the same place
that it is posed and left open at this phase …"), and question 3 names two sub-questions. The
*Scale* line reads "the second's sub-question left open".

*Full original:* `git show 96d3150:agent/introduction_2026-09-24.md`

---

<a id="r23" name="r23"></a>

## 23. Round S4: Section 4, Appendix F's sweep, and the set-ups of §§4.1 and 4.2

*Was* `agent/S4_application.md` (folded under `agent/agent.md` §5.3 on 2026-09-30)

**Opened** 2026-09-30 · **Closed** 2026-09-30 · commits `75b67b8`, `330d641`, `978fd10`, `927f544`,
`679f94b`, `45fea0e`, `6934b8c`, `bc363ef`, `56409da`, `5e197ef`, `ffbb0be`

**Settled** A23 (supersedes A20), B14, B15; dated findings on B1, C6, C7, A15, A18, I6, O13;
`thesis_outline/revision 2.md` §16 (R2-67 to R2-97). Specification and the user's later
instructions are in revision 2 §§16.0–16.19; this record tracked the application.

#### 1. The user's instruction (verbatim)

> go ahead

This was given in reply to the agent's summary of the round's application: composition guide Entry 2c;
the Code Cell F sweep; the notebook renames; the outline's §3 terminology and §3.2 name; the outline's
§4; and the §§5–6 tasks carried.

#### 2. What it rests on

`thesis_outline/revision 2.md` §16 (round S4), rulings R2-67 to R2-92. The main ones:
- S4-1 to S4-10 (§16.3), with Q42–Q50 answered in §16.5;
- §4.1's hypothesis (R2-70, R2-77) and Q52's check (R2-79);
- §4.2's hypothesis and the elicitation (R2-71, R2-80, R2-82, R2-85);
- the Appendix F sweep: S4-11 (§16.9), R2-83, R2-86, R2-87, R2-91, R2-92;
- the Z mechanism (R2-88).

#### 3. Tasks, in order

- [x] T0 (2026-09-30): checkpoint, a clean tree at **32afa32** (§4.2, step 2).
- [x] T1 (2026-09-30): `agent/composition guide.md` Entry 2c and its checklist line (Q50, R2-76; marker per Q48). **75b67b8**.
- [x] T2 (2026-09-30): the outline's §3, applied as listed below. **330d641**.
  Also corrected:
  - §3.6 said the mode position criterion "asks whether the peak lies in the cell of *all*". It is met when the mode lies *outside* the cell, and now says so.
  - Line 303's "The evaluation's criteria are statements about mass" now names the mode and the mass, since the headline criterion is the mode's.
  Original task: Peak → mode (line 303; §3.6 lines 367–372), with the mode defined once in
  §3.6. No bare criterion. §3.6's "mass-based criteria" → "mass criteria". §3.2 names the override
  stipulation (R2-73).
- [x] T3 (2026-09-30), **978fd10**: 66 targeted edits, 82 markdown q-names renamed; code lines and outputs byte-identical (checked); Text cell 4 Part C notes that printed labels keep "q". Task was: `main.ipynb` markdown and comments. q criteria → mass criteria (R2-68); peak → mode where
  it is the mode, "global maximum" where it is not (R2-69). Print labels untouched (S4-T1).
- [x] T4 (2026-09-30): Code Cell F rewritten (n × Λ sweep, R1, located fit, literal listener and full network reported); Code Cell A gains `h1_domain_report` (S4-F3). Executed on a scratch copy with the §5.1 runner plus traceback: RUNNER OK, 0 errors, 8 figures, 15/15 specification checks, 923 s; every other cell's output identical to the previous run. Outputs carried into main.ipynb (sources identical). Task was: Code Cell F. The n × Λ sweep on powers of two: n from 2^2 to 2^7 and Λ from 2^2 to 2^10 at
  Z = 6. Partition R1 with the prior uniform in s within cells. The fit is located between the
  plane's neighbouring points and reported apart from it, for the literal listener and the full
  network. Then execute `main.ipynb` and verify it (§5.1).
- [x] T5 (2026-09-30): results reported. The user asked for three things:
  - find why the first run failed (S4-F2, cause established);
  - make Code Cell 2b print where the mode criteria are first met;
  - rename the printed q labels (S4-T1).
- [x] T4b (2026-09-30): done as below. Executed on a scratch copy: RUNNER OK, 0 errors, 8 figures, 15/15, 942 s. Every pre-existing number in Code Cells 2 and 2b is identical (607/607, 820/820). Code Cells 4, A, B and C changed labels only, and every number is identical. New rows under Beta(64,1): the mode position criterion and the mode conjunction are first met at |theta_u| = 2.024 (lambda 6.1), after 1 update, and hold to theta_u*. Under Part D's priors at Lambda 8, mode position is met at 0 and the mode conjunction never is. Text cell 4 Part C and outline §4.1.6 quote these. Task was: `criterion_for_some` gains a mode counterpart, `mode_criteria_for_some`.
  `criterion_threshold` and `updates_to_criterion` take `which`: the mass conjunction, the mode
  position criterion or the mode conjunction. `realizability_report` (Code Cell 2, called by Code
  Cells 2 and 2b) prints where the mode criteria are first met.
  S4-T1: printed q labels become mass labels in Code Cells 2, 2b, 4, A, B and C. Printed "peak"
  becomes mode or local maximum. Code Cell A's printed column codes become mas/map/mab and
  mos/mop/mob. Part C's note and the outline footnote's clause on the old labels are removed.
  Re-execution on a scratch copy.
- [x] T6 (2026-09-30): nb appdx. F's text (cell 22) rewritten against Code Cell F's outputs, and the
  table of contents' three Appendix F entries renamed. Only cells 0 and 22 changed; code and outputs
  identical (checked). Every decimal the text quotes is printed by Code Cell F (checked by script).
  - H1/H2 → Conjectures I and II, in the title, §1 and the "Why" paragraph (R2-78). Code Cell F's
    comments had no H1/H2.
  - §2: n swept, with the ladder and the three n outside θ_L < Z (S4-11, R2-87); partition R1 in both
    roles, with the degree-zero image's cell and the mirrored partition (R2-89, R2-91); prior uniform in
    s within cells (R2-92). The old push-forward check's numbers are removed: no cell prints them now.
  - §1 states that the endpoint orientation is the architecture's scale structure and that θ_L is not
    a convention (S4-14). §2 says no LG/QF statistic is compared, and §3 drops "so the two are
    comparable" (S4-13). T5-6 keeps §5.2's rewording.
  - §3: the literal listener beside the full network, the tempered control where the decomposition
    needs it, and the elicitation's nature stated as unsettled (R2-82, R2-85); the plane and the located
    fit with its band and readings (R2-83, R2-86); F.11's half-width row.
  - §§4–6 rewritten on the new numbers; §7 at every n (F.9).
  - The pooled figures (F.5: 0.859, 0.831, 0.769) are kept as one neutral sentence in §4, no longer
    under "does not match" since the utility level now improves on the tempered control there. Q49
    (suspended) still decides whether they stay.
  - The flip findings stay in the audit (Q58).
- [x] T7 (2026-09-30; §4.2 completed under T7b): §4 opening, §4.1 (4.1.0–4.1.6), §1.1 pointer, footnotes [^empirical] and [^qmass] applied; §4.2 waits for T5. Task: the outline's §4 (S4-a to S4-e, S4-1 to S4-14, T4-1 to T4-4, K19) and the §1.1 pointer.
- [x] T7b (2026-09-30, the user's instruction of revision 2 §16.18): the rest of T7, §4.2 rebuilt. Done as below. The scratch-copy run gave RUNNER OK, 0 errors, 8 figures, 15/15, 903 s. Every earlier number is identical: Code Cells 2b and G differ only in wall-clock timings, and Code Cell F only in F.7's header and the new F.12. Outputs are carried back. Every decimal quoted in §4.2 and nb appdx. F §8 is printed by Code Cell F (checked by script). T7 is now complete.
  - §4.2.0: H1, H0, Conjectures I and II, and what the results support.
  - §4.2.1: the set-up, the user's points 1 to 7 (S4-17 to S4-23).
  - §4.2.2 to §4.2.5: where the fit lies, matches, mismatches, and the reach of the utility level.
    Every result is stated, the pooled figure included (S4-15, S4-16).
  - Point 7 needs a code change: Code Cell F gains block F.12, and nb appdx. F gains §8. S4-F4 is fixed
    in the same change (R2-94).
  - The notebook is executed on a scratch copy, and the outputs are carried back.
  - The Qing & Franke (2014) reference is added, marked for verification.
- [x] T7c (2026-09-30, revision 2 §16.19, R2-95 and R2-96): §4.1.1 rebuilt as the set-up. §1.3 gains
  Degen et al.'s prior collection and their repository's second elicitation. §4.1.4's set-up bullets
  move to §4.1.1. The repository reference is added, and agent.md records the print-rule exception for
  other sources' data. Q67 (the same caveat in §4.2.1) is applied (R2-97).
- [x] T8 (2026-09-30): `agent/decisions.md`.
  - A20 is superseded by the new **A23**, Appendix F's configuration.
  - New **B14** (§4.1's hypothesis: global, about implicature) and **B15** (§4.2's hypothesis:
    extreme-favouring, judged on q_lit).
  - Dated findings added to B1 (both baseline choices), C6 (the exception for other sources' data), C7
    (mass criteria, mode), A15 (§4.1 is model-primitive), A18 (the antonym relation, F.12), I6 (Z and
    H1's domain) and O13 (Conjectures I and II, the sweep).
  - Memory: revision-2, xiang-2022-comparison and the index are updated; a new feedback memory records
    that set-up sections state their stipulations.
- [x] T9 (2026-09-30): closed and folded into `agent/history.md` §23.
  - Instructions given after the first "go ahead" are quoted verbatim in revision 2 §§16.18–16.19:
    the rest of T7 (T7b, §4.2), §4.1.1 (T7c), and Q66 and Q67.
  - Carried to the Sections 5–6 round:
    - T5-3 to T5-8 (T5-8: §5.2 rests on the superseded n = 4 numbers);
    - T6-2;
    - R3-T1 to R3-T4 and R3-T6 to R3-T9;
    - T5-1, T5-2, K12, K15, K16 and T6-1.
  - Still open:
    - Q58: the flip audit's F3 and F4 stay held;
    - S4-d: §1.7 line 178 to be checked against Xiang et al.'s experiments;
    - S4-e: the thesis inherits the Z condition;
    - R2-90: the count-scale note.

#### 4. Findings

- **S4-F1 (T2).** §3.6 had the mode position criterion's direction reversed in words: "asks whether the peak lies in the cell of *all*", where the criterion is met when the mode lies outside it (nbtc 4, Part D: \(\zeta_{k^\ast}<\theta_L\)). Corrected in T2.
- **S4-F2 (T4).** The first full run of `main.ipynb` with `runnb.py` (2026-09-30, after the new Code
  Cell F was inserted) failed about 24 s in, during Code Cell 2, which is unchanged. It raised
  `AssertionError` with an empty message from nbclient, recorded no error output in any cell, and wrote
  the notebook back. Code Cell 2's outputs were cleared (8 → 0); every other cell's outputs were
  intact. A small test notebook with long cells runs clean under the same nbclient, so the cause is
  not established. The next run is on a scratch copy with a runner that prints the traceback;
  `main.ipynb` takes its outputs only from a clean full run.
  **Cause established (2026-09-30): the agent's own stop.** The run started at 16:30:14 and its log
  was last written at 16:30:38. When the stop was issued, the tool reported the task still running,
  so the stop coincides with the failure. Reproduced on a throwaway notebook: stopping `runnb.py`
  mid-cell gives exactly `RUNNER FAILED: AssertionError:` with an empty message and 0 error outputs.
  The interrupted cell's old outputs are replaced, and the notebook is written back. No defect in
  the notebook or the environment. `agent/agent.md` §5.1 now records the signature.
- **S4-F3 (T4).** §4.1.0 will quote numbers that only the audits printed: the domain counts per Z
  and K, and the Z-mechanism readings. The project's rule is that every quoted number is printed by
  a cell. Code Cell A gains `h1_domain_report`, which reproduces both audits exactly (0.3 s).
- **S4-F4 (T6; an open task by the user's instruction, taken up with T7b's code change).** Block F.7's header prints `max - minartifact: max`, with no space between two column
  labels (Code Cell F, the header tuple at source line 455). Cosmetic; not fixed, because the fix is a
  code change and needs a re-run.

*Full original:* `git show ffbb0be:agent/S4_application.md`

---

<a id="r24" name="r24"></a>

## 24. Revising the two earlier outlines: `revisions.md`

*Was* `thesis_outline/revisions.md`

**Opened** 2026-09-13 21:16 · **Closed** 2026-09-24 21:32 · 83 commits

**Settled** rulings R1–R28; questions Q1–Q8; BG1–BG13; the outline side of PP1–PP8, CR1–CR5, Z1–Z6
and PS1–PS11; tasks U0–U14 and T0–T13 through the records of §§13 and 12

**Opened by**

> the outline files in thesis_outline\ are stale in some contents since they were last updated
> before the changes recorded in theta_u_learned_reach.md. Specifically, after the change, we have
> found that the evaluation gives close form theta_u produces a posterior that satisfy both criteria
> (verify this). We need to change the outline in accordance with this updated finding. However,
> this updated finding does not undermine the motivation we provided for an added alternatives
> level, since the motivation mainly comes from the complexity it saves. There are several other
> added implications that should be discussed in the paper:
>
> 1. the two forms of read-out we provided in the codes and the theoretical assumptions that each
> entails.
> 2. the realizability issue and what it bears on our commitment to neural plausibility. Firstly, we
> had earlier wanted to claim that a halting mechanism is supplied by the maximizer of F. Given the
> realizability finding, this is not true any more. We would need a standalone halting mechanism if
> we don't implement the proposed alternatives level.
> 3. On a philosophical level, these points illustrate why attempts on algorithmic representation is
> needed besides computational representation. Under a computational modeling, all the questions
> raised above would be collapsed.
>
> based on these, would you propose what parts of the current outline files need to be changed?
> Don't edit the outlines themselves yet.

#### 1. What the record was

The plan, and then the task record, for revising the two outlines that preceded
`integrated_outline.md`: `sections_3-6.md` (Sections 3–6) and `background_sections.md` (the
background). It listed what the model changes of September 2026 had made stale, where each change went
site by site (§4 for Sections 3–6, §6 for the background), the new material (§5: the two read-outs;
settling cost, halting and the plausibility commitment; what an algorithmic account makes posable), the
user's rulings (§1) and questions (§7), and where each quoted number is printed (§8). Later work was
added as blocks, numbered from §10 upwards and written newest first.

#### 2. Its blocks

- **§§1–9, the plan (2026-09-13 to 2026-09-22).** The sites of §4 and the items of §5 were worked
  through by 2026-09-22, and the original marks each one's state; §5.2's prediction was closed by tasks
  T0–T13 (record §12 here) and the Λ–ℓ₀ material by U0–U14 (record §13).
- **§10, BG1–BG13 (2026-09-22).** Six items of §6 had never been applied, because the background's
  drafting checklist audited a different list; all thirteen tasks were applied that day. The lesson,
  carried into `agent/agent.md`: a checklist certifies the list it was written against and nothing
  else.
- **§11, PP1–PP8 (2026-09-23).** Two positions the paper takes, stated in the outline: the reporting of
  both read-outs (decision A16's findings) and decision B11.
- **§12, CR1–CR5 (2026-09-23).** The constructive claim led by the position criterion (decision B12);
  CR1 made a cell print the baseline count the claim conditions on.
- **§13, Z1–Z6 (2026-09-23).** The half-width printed by each cell for its own statistic; the second
  ruling of E17 superseded on the entry.
- **§14, PS1–PS11 (2026-09-23).** The outline side of the proof-scope review, record §25 here.
- **§§15–20 (2026-09-24).** The node count (NK), the outline's reorganization (OR), complexity (CX,
  CX7), the external review of cost (RV) and the central claim (CC): records §§17–22 here.

The record closed on 2026-09-24. From 2026-09-27 the outline maintained was `integrated_outline.md`,
revised under `revision 2.md` (§26 here); the two older outlines are kept as reference only.

#### 3. The rulings, verbatim

| ID | Decision | Decided by |
|---|---|---|
| R1 | The word budget for §§3–6 rises from 2,400 to 3,000 (§3 below). | user (2026-09-13) |
| R2 | The motivation for the alternatives level is the complexity it saves. That motivation does not depend on the criterion failing, so the level stays. | user (2026-09-13) |
| R3 | The paper discusses the two read-outs, the settling cost and halting, and why an algorithmic account is needed. | user (2026-09-13) |
| R4 | The link between q's normalization and §5.1's binarity argument is stated (§5, item 1). | user (2026-09-13) |
| R5 | Where the computational level cannot express a question, the text says the question is **not posable** there. It does not say the question "collapses". | user (2026-09-13) |
| R6 | The three uses of "realizability" are an open decision, `agent/decisions.md` **O7**. Until O7 is settled, the outline does not introduce the term in a new sense. | user (2026-09-13) |
| R7 | **Q1.** The Cremers parallel is kept, and moves into the discussion of the q read-out. It is stated about q against q_lit, where the tempering lives, and not about the utility level. It no longer serves §5.1 as corroboration. | user (2026-09-13) |
| R8 | **Q3.** The background states only its own length and assumes no combined word count. **Applied** to `background_sections.md` lines 13–14, 2026-09-13. | user (2026-09-13) |
| R9 | **Q4.** The halting claim concerned the **slow** maximizer: θ\* of F̃, in closed form (Eq. B2). The model commits to a learned θ_u; a fixed θ_u appears only as a stated control (A9, B4), and the outline's wording follows that. | user (2026-09-13) |
| R10 | **Q5.** θ\* stays the commitment, and A9 is unchanged. The paper explains why at an appropriate place, recommended §5.3 (item 2). The model predicts θ\* as the halting value, but the simulation exposes a cost problem, and no self-contained halting mechanism for the simulation has been determined. Every "realizable" θ_u is defined ad hoc, given the closed-form θ\*. A simulated system should be assumed agnostic to that value, so an ad hoc θ_u cannot yet be adopted as the commitment. | user (2026-09-13) |
| R11 | **O7.** The cost sense keeps "realizability" unchanged. Senses 1 and 3 were renamed ("exact solvability"; "collapses a contrast between exclusion sets"). | user (2026-09-13) |
| R12 | **The delta read-out's two criteria** (`agent/decisions.md` B8), under *some*: (a) mode(φ_S\*) − mode(ℓ₀) < 0, the delta analogue of the shift; (b) mode(φ_S\*) outside the cell of *all*. They mirror Part C's two conditions, and satisfying one need not mean satisfying the other. | user (2026-09-13) |
| R13 | **The V shape is discussed in the paper** (Q2). | user (2026-09-13) |
| R14 | **Q2, option (a).** §4.5 reports the V under both read-outs as a result: the shared right arm, the left arm that exists only under q, and the 20 cells where the conjunctions part. §5.1 does not use the V, and its lines 329–338 go. **No evidence for a missing level is derived from the V.** Budget: §4.5 240, §5.1 350, §4.3 70. The code edits that let the prose quote these numbers are open tasks in `agent/history.md` §6. | user (2026-09-13) |
| R15 | **Q6, option (i).** The Cremers parallel stays with q, and item 1's sentence is corrected. Under q the positive shift is the tempering. Under the delta read-out the mode's upward movement is the utility level's, and is not a probability of *all*. **Why a similar movement emerges under the delta read-out is to be investigated** (open task in the same record). | user (2026-09-13) |
| R16 | **Q7.** §5.2 states H1 (expressions with unstable atomicity carry weaker lexical strength) and H2 (open-scale adjectives behave like *some*; complete-scale adjectives like endpoint(s) + *some*), then reports where the model's prediction matches Xiang et al.'s data and where it does not, **making no claim about the nature of the mismatch**. Every number it quotes is printed by a new Appendix F and Code Cell F in `main.ipynb`. Tasks and blocking decisions: `agent/history.md` §12 §§7–10. | user (2026-09-17) |
| R17 | **S-2 and S-7.** §5.2 models the two **absolute** classes only. The relative class is not modelled, so no context cut *t* enters and Appendix A is untouched; H2 is stated in full and its open-scale half is left untested. The κ parity paragraph stays in §5.2, restated at n = 4, where it states the symmetry the user's instinct doubts. That instinct — that the two endpoints are not symmetric, the **0** boundary being the lexical level's θ_L and the **1** boundary an alternatives level's θ_A — is stated once, as an instinct, with no promise and no claim that it accounts for the mismatch (`agent/decisions.md` **O14**). | user (2026-09-17) |
| R18 | **The Λ–ℓ₀ counterforce is stated as a commitment.** Under a strong Λ the q shift criterion is met under more priors, and the mechanism is that Λ and ℓ₀ counteract each other. The reader is told that this is a **choice not forced by construction**: ℓ₀ could have been placed at g_S, which would not have let the two counteract as directly. The reasons given are (a) putting ℓ₀ at g_S is messy node-wise and leaves the architecture less clean, and (b) it is intuitive to hypothesize that the world prior and lexical strength have counteractive dynamics. §§3–4 also say whether the commitment has a parallel in RSA. `agent/decisions.md` **A3** is confirmed, not reopened. Tasks U0–U14 and the blocking decisions P-1 to P-7: `agent/history.md` §13. | user (2026-09-17) |
| R19 | **The RSA projection parallel is stated, with an explicit warning.** The paper says that the utility level reads a **linear projection of the same log quantity** S₁ reads, log L₀(s|u). The background **foreshadows** the similarity. Both places warn the reader explicitly that, mathematically, **a projection does not imply an equivalence**, and that forgetting the difference is dangerous. The warning has an exact form: BᵀW1 = 0, so the coupling is rank 2 and blind to the constant direction — the one the normalizer lives in (G10 of the record). The coupling is constant-invariant; **the model is not** (§9.1, no flat direction). | user (2026-09-17) |
| R24 | **Both of this phase's ensemble stipulations are stated and labelled** (`agent/decisions.md` **O2** for the weights, **A18** for the membership). *Weights*: $p(y)$ is uniform, which is the same move as fixing every σ at 1 — a quantity the phase does not model set to the value that treats every utterance alike, and which makes the ensemble vanish from Eq. (B2). The paper does not measure how far a non-uniform $p(y)$ would move θ\*; it claims only that it would, which is what makes §5.6's exposure prediction a prediction **about departures from a stipulated uniform**. One asymmetry is stated rather than smoothed: σ is a variable with a default, so a precision-bearing phase changes defaults, whereas $p(y)$ is not a variable at all but implicit in the batched sum, so a frequency-bearing phase adds a weight vector — and Appendix B's per-presentation check is the one place that would feel it. *Membership*: the inventory holds at least $\{\chi,\ker\chi\}$ for any entry; an antonym is never needed to define one, ker is an involution where antonymy is not, and the pair is present whether or not a word lexicalizes the second member (ker E_all = {1}, the O corner). Membership follows from exposure **somewhere**, not from exposure in a given experiment, and the converse does not hold. Sites: Appendix B, Appendix D §2, Text cell 3's preamble items 3 and 6, §5.1's cascade, §5.5 Limits, §5.6 Predictions, and a wording constraint on §5.2 carried by `scale_classes_hypothesis.md` T10. Markdown only — no coupling fires and no cell is re-executed. | user (2026-09-21), applied 2026-09-22 |
| R25 | **§4.2 gains a second guard: the evaluation's verdicts are relative to n** (`agent/decisions.md` **O1**, **O10**; S-8, tasks T14–T16 of `scale_classes_hypothesis.md`). θ_L = log(2n − 1) fixes the cell of *all*, and n = 10 is a stipulation, not a measurement. Code Cell A's `granularity_report` now prints all four criteria at every (n, Λ, ℓ_0) — 80 rows over n ∈ {2,3,4,5,10,15,20,50,100,201}, Λ ∈ {8, 512} and all four `BASE_WORLD_PRIORS` — and the q shift criterion changes status somewhere on the sweep in every one of the eight (Λ, ℓ_0) blocks, while **where** it changes depends on Λ: **granularity and lexical strength are not separable** in what §4 reports. Two cautions the prose must carry, neither visible in a status column: a ladder **brackets** a change rather than locating it, and a status change may be the sign flip of a quantity already decayed to −7.593e-07 (N(0,1) at Λ = 8) as against −9.546e-02 (*skewed high* at Λ = 512) — not findings of equal weight. Sites: §4.2 (about 90 words, 170 → 260, total → 3,610), a clause in §5.2's *Calibrate the claim* bullet, Appendix A's markdown cell, and Code Cell A. **Not claimed:** anything about what should fix n; O1's two parts stand. | user (2026-09-21, "that cost … worth reporting… they need to be mentioned in the paper"; scope set at S-8), applied 2026-09-22 |
| R26 | **§5.2 is rewritten against Code Cell F, and Appendix F is added** (`agent/decisions.md` **A20**, **O13**, **O14**; S-1 to S-9, tasks T0–T13 of `scale_classes_hypothesis.md`). Two new cells in `main.ipynb` (22, 23; cell count 23 → 25), one new data file (`data/xiang_2022/`, the only file either notebook reads), and §5.2 at 400 → **550 words** (total → 3,760). §5.2 states H1 and H2 as hypotheses and adopts neither, reports match and mismatch, and **says nothing about what any mismatch is due to** (R16). Λ is fitted per class — here and nowhere else in the dissertation, because H1 is a claim about Λ — and the ladder is reported as a **bracket**, not a location (R25's lesson, applied again). The relative class is **not modelled**, so H2's open-scale half is stated and left untested, and the instinct about separating θ_L from θ_A closes the section with no promise attached (O14; site confirmed by the user, 2026-09-22). **Two corrections carried:** the source audit had scored the model against 10 rows of an item with no Experiment 3 data, which moves the maximum class's R² 0.953 → **0.993** and the minimum class's 0.401 → **0.434** (`agent/decisions.md` E16); and F12's backwards prior-manipulation sentence is fixed here and in background §1.7. Sites: §5.2, the scope-tier row, the word table, background §1.7, the References of both the notebook and the outline (Kennedy 2007; Xiang et al. 2022, the Leffel et al. manuscript dropped at T5). | user (2026-09-17, "state both H1 and H2… refrain from making any claims on the nature of this mismatch"; S-1 to S-9), applied 2026-09-22 |
| R27 | **The dissertation takes no position on H1, and says why** (`agent/decisions.md` **O13**; probes in `agent/audits/2026-09-22-o13-options/`). Two things prompted it. §5.2 said the finite-versus-unbounded Λ contrast "is H1's content", which credits the hypothesis with more than the maximum class can carry: that class's R² stays between 0.989 and 0.993 for **every** cut from ζ = −1.0 to +4.0, and its literal, tempered and settled beliefs agree to three decimals, so it fixes a lower bound on Λ and **does not** establish that its threshold is endpoint-anchored. And the agent proposed rejecting H1 outright, on the ground that one shared Λ costs 0.001 of R². **The user refused the rejection**, and the reason is now stated in the paper rather than left to inference: the comparison runs at a **single n**, so the quantity H1 is about does not vary across the classes compared; and it runs under architectural commitments — one θ_L fixing both endpoints, no alternatives level — that §5.1 and §5.2's own instinct put in doubt, so a match or mismatch obtained under them is evidence about **this phase**. H1 is posed for what it would mean for how the model develops, and is left open on purpose. Sites: §5.2 gains a *Why no position is taken* bullet and its *Calibrate the claim* bullet now guards **both** directions; the max-class sentence is softened; §5.6's prediction bullet, §6 item 4, the scope-tier row and Appendix F's opening all carry the reservation. §5.2 550 → **650**, §6 165 → **185**, total → **3,880**. | user (2026-09-22, "it is a bit rash to commit to a position that rejects H1 completely at this phase") |
| R28 | **A mechanism reaches §5.2, and one hedged causal statement with it** (`agent/decisions.md` **O13**, **A5**; probes in `agent/audits/2026-09-22-theta-u-sign/`, printed by Appendix F block **F.9** and Eq. **(F3)**). The user relaxed R16's bar: *"The R16 bar on section 5.2 is a soft one, so we might consider promoting a mechanism claim to be included by section 5.2 if it is sufficently plausible."* **What is promoted.** (i) Eq. (F3): because the ensemble is $\{\chi,\ker\chi\}$, $\sum_y c_y = 2B^{\mathsf T}W\ell_0$ exactly (7.4e-13), so **$\theta_u^\ast$'s sign is fixed by the prior alone**, independent of $\Lambda$ and of the entry uttered; and the sign does not reach the belief, the settled field sitting within 4.9e-03 of Eq. (24)'s two-sided limit. (ii) Eq. (24)'s doubling displaces the read-out **+1.12** under shapes and **+1.39** under artifacts against data displacements of **+0.16** and **+1.06**, and §5.2 now says **"we think"** that near-constant displacement is the cause of the minimum class's misfit — the one causal statement the section makes, framed as a belief about **this phase**, since the class concerned is the one whose threshold O14 would reassign to $\theta_A$. §§5.1, 5.6 and 6 may not restate it as established. **What this corrects:** the agent had reported a $\theta_u^\ast$ sign flip between image conditions (−871 against +1605) and offered it as the mechanism; those were means of a sign-varying, ray-divergent quantity, and by median both conditions are negative (−720.9, −769.8). **B10/C7 is untouched** — the cell prints the quantities, Appendix F §6 describes them, and no notebook text says what the mismatch is due to. §5.2 650 → **800**, total → **4,030**; Appendix F gains §6 and Eq. (F3), cell count unchanged. | user (2026-09-22), applied the same day |
| R23 | **A footnote to §5.3 states the hypothesis that a case's representative tolerance scales with that case's Λ**, and the notebook demonstrates at two named ad hoc values, 1e-1 at Λ = 8 and 1 at Λ = 512. **The footnote states the claim qualitatively and cites the audit for numbers** (`agent/audits/2026-09-21-tolerance-halting/lambda_and_tolerance.py`), because nothing in the notebooks prints a *matched* comparison — the Λ = 8 table reports updates at 1e-1 and the Λ = 512 table at 1, which is the keying itself. What the audit shows, matched by prior: at a fixed tolerance of 1 **every** prior takes three times as many updates at Λ = 512 as at Λ = 8, and at 1e-2 the rows that are not slow-started take eleven to seventeen times as many. The sharper form, and the one the footnote should lead with: **at Λ = 512 the flow halts at between 3.5% and 5% of θ\* under every prior and across a tenfold change of tolerance, while at Λ = 8 the same tolerances land anywhere from 0% to 30%** — so at large Λ the tolerance barely moves where the flow lands. The footnote is careful on four points. (i) It is a **hypothesis, not a fit**: two demonstration values are named, nothing is interpolated, no functional form is claimed, and the notebook raises on an unlisted Λ rather than guessing. (ii) It is **not** the relative tolerance |Δθ| < tol·|θ| that A19 rejects as a guard — Λ is a standing property of the configuration, fixed before the flow starts, whereas |θ| is where the trajectory has got to. (iii) It does **not** rest on any claim that integration cost is super-linear in Λ; that claim was the agent's error and is withdrawn (H9). (iv) It does **not** rest on the comparison the first draft gave — "the same 1e-1 halts the Λ = 8 flow after 15 updates and the Λ = 512 flow only after 61 to 173" — which set the gaussian prior at Λ = 8 against three *different* priors at Λ = 512. Matched by prior, two of the five go **down** at 1e-1, because prior-specific slow starts (H5) dominate at that tolerance. **Corrected 2026-09-22.** | user (2026-09-21), evidence corrected 2026-09-22 |
| R22 | **The paper OFFERS halting by tolerance as a direction, not a commitment** (`agent/decisions.md` **A19**, demoted 2026-09-22; **D12**). The flow halts when its own update falls below a tolerance; θ\* stays the commitment (R10 unchanged); the tolerance is **ad hoc**, so no reported result depends on it. **The paper admits an unsettled locality violation and presents the hypothesis as a direction that could resolve the halting problem**: the *fast* loop's tolerance is keyed to λ_max(H), a global spectral quantity, which is a problem of the same kind as D4 and is not licensed by it, since D4 is itself an instance only under restriction. The *slow* rule |Δθ_u| < tol carries no such debt — it reads only the magnitude of the update the plasticity rule already forms — and the paper says which of the two is clean rather than treating them alike. The halting problem itself is **not** written off as an artefact of batching: it is real for the organism as well as the simulation (user, 2026-09-22), and Bogacz's own remark that parameters never converge is context in D12, not a dissolution. Beyond that, and the paper declines both to claim that an organism needs a tolerance for a computer's reason and to stipulate a value representative of the brain. What it argues is that a representative tolerance is almost certainly greater than 1e-9, so a real system halts earlier than the asymptote. §5.3 rests on the measured agreement (H2–H4 of `agent/history.md` §16): the verdicts at a halted θ_u are the verdicts at θ\*, at about **1e-3** of the cost. **Corrected 2026-09-21**: this row first said 1e-4, which overstates it by an order of magnitude — the separation 4λ goes 9.3e6 at θ\* to 1.19e4 at the halt, and the step count 4.48e8 to 5.74e5, both ratios near 1/780. | user (2026-09-21) |
| R21 | **RSA's speaker-optimality parameter is written α_rsa throughout the dissertation** (Q8). The bare α stays the concentration of the prior Beta(α,1), as `main.ipynb` and `sections_3-6.md` §§4.5 and 5.2 write it, so Eq. (41)'s Λ_crit ≈ α log 2n is unambiguous where §1.3 cites it. Applied to `background_sections.md` §1.2 (the S₁ equation and its gloss) and §1.3; the notebooks never use α in the RSA sense, so none of them changes. | user (2026-09-21) |
| R20 | **Every verdict is reworked on the Λ = 512 data.** The conjunction holds under three of five priors, not none and not one, and the q position criterion under all five, so no prior meets the shift criterion alone. Sites V1–V13 and the three choices this opens (P-8 to P-10) are in the record §§9–10. §4.5's opposing floors are untouched and are where the trade-off claim is now sourced. The notebooks are **not** verdict sites (B10/C7). | user (2026-09-17) |

#### 4. Section map of the original

Citations of the form "revisions.md §N" or "revisions.md Q7" resolve through this map and the full
original.

- l. 13: 0. Instructions (the user's, verbatim, 2026-09-13)
- l. 81: 1. Decisions this plan rests on
- l. 119: 2. The finding, checked
- l. 165: 3. Word allocation at 3,000, raised to 3,200 on 2026-09-17 (S-6), then to 3,450 the same day (P-3), then to 3,520 on 2026-09-22 (§5.5, for A19), then to 3,610 the same day (§4.2, for S-8/T15's n guard), then to 3,760 the same day (§5.2, for T10), then to 3,880 the same day (§5.2 and §6, for R27), then to 4,030 the same day (§5.2, for R28), then to 4,100 (§4.4, for item 1's delta read-out results once §3.6 existed)
- l. 218: 4. `sections_3-6.md`, site by site
  - l. 220: Header and central claim
  - l. 251: Scope tiers (lines 41–77)
  - l. 274: Word allocation table (lines 81–103)
  - l. 287: §3.2 (lines 124–141) and §3.3's g_S bullet (lines 155–165): new, 2026-09-17 (R18)
  - l. 315: §3.4 (lines 166–196) — **APPLIED 2026-09-22 at BG13**
  - l. 335: §3.5 (lines 197–213)
  - l. 344: §3.6 Two read-outs (new, about 100 words)
  - l. 349: §4.1 (lines 218–232)
  - l. 364: §4.2 (lines 234–253)
  - l. 384: §4.3 (lines 254–263)
  - l. 391: §4.4 (lines 265–297): rewrite
  - l. 436: §4.5 (lines 298–317)
  - l. 471: §4.6 What the verdict needs, against what θ\* costs — **WRITTEN 2026-09-22** (about 100 words)
  - l. 512: §5.1 (lines 322–435)
  - l. 539: §5.2: **CLOSED 2026-09-22 by T0–T13** (re-examined 2026-09-14, rewritten at T10)
  - l. 753: §5.3 and §5.4 (new)
  - l. 757: §5.5 Limits (was §5.3, lines 478–489)
  - l. 767: §5.6 Predictions (was §5.4, lines 490–500)
  - l. 774: §6 Conclusion (lines 503–518)
  - l. 805: Open items (lines 539–569)
- l. 818: 5. The new material
  - l. 820: Item 1. The two read-outs — **CLOSED 2026-09-22.** §3.6 written, results applied in §4.4, link written in §5.1
  - l. 941: Item 2. Settling cost, halting, and the plausibility commitment — **WRITTEN 2026-09-22** (§5.3, about 170 words)
  - l. 1062: Item 3. What an algorithmic account makes posable — **WRITTEN 2026-09-22** (§5.4, about 120 words)
- l. 1105: 6. `background_sections.md`
- l. 1195: 7. Questions for the user
  - l. 1199: Q2. The "shape of absence" argument, the delta criteria, and the V (resolved, R14)
  - l. 1309: Q6. Does R7's supporting sentence survive the delta criteria? (resolved, R15; investigation closed 2026-09-15)
  - l. 1359: Q5. How a halting mechanism stands with A9 (resolved, R10)
  - l. 1364: O7. The three senses of "realizability" (settled, in `agent/decisions.md`)
  - l. 1371: Q7. How to rebuild §5.2's prediction — **CLOSED 2026-09-22** (answered by the user 2026-09-17 as R16; implemented by T0–T13)
  - l. 1418: Q8. α names two quantities (settled by the user 2026-09-21 → R21)
- l. 1429: 8. Where the numbers are printed
- l. 1456: 9. Other stale pointers found
- l. 1466: 10. BG1–BG13: the background to a draftable state (2026-09-22)
  - l. 1483: Tier 1 — §6's unapplied items — **ALL SIX APPLIED 2026-09-22**
  - l. 1514: BG7 — the word table, under the user's ruling — **APPLIED 2026-09-22**
  - l. 1557: Tier 2 — bookkeeping — **BG8–BG12 APPLIED 2026-09-22**
- l. 1624: 20. CC: the central claim reframed by the three questions (2026-09-24)
- l. 1657: 19. RV: cost, attribution and scope, after an external review (2026-09-24)
- l. 1691: 18. CX7: cost in the dynamics, a new §5.4 (2026-09-24)
- l. 1715: 17. CX: the computational complexity of the simulation (2026-09-24)
- l. 1739: 16. OR: the outline reorganized (2026-09-24)
  - l. 1750: Moved from sections_3-6.md, word allocation: the raise chain and its reconciliation note
  - l. 1770: Moved from sections_3-6.md, word allocation: "What this table does not do"
  - l. 1782: Moved from sections_3-6.md: Open items (all four closed)
- l. 1784: Open items
  - l. 1819: Moved from sections_3-6.md: "Sources for §5.2"
- l. 1821: Sources for §5.2
  - l. 1836: Moved from background_sections.md: header revision note
  - l. 1846: Moved from background_sections.md: the target length's raise history
  - l. 1856: Moved from background_sections.md: the drafting checklist (all thirteen ticked)
  - l. 1910: Moved from background_sections.md: the reference list's verification log
  - l. 1939: The section numbers of `sections_3-6.md`, before and after OR9
  - l. 1955: Moved from sections_3-6.md, the word table as it stood before OR9 (its Function column held the raise history)
- l. 1986: 15. NK1–NK10: the node count, printed and discussed (2026-09-24)
- l. 2023: 14. PS1–PS11: the proof-scope review, as it bears on the outlines (2026-09-23)
- l. 2067: 13. Z1–Z6: the half-width, printed (2026-09-23)
- l. 2126: 12. CR1–CR5: the constructive claim, led by the position criterion (2026-09-23)
- l. 2165: 11. PP1–PP8: two positions the outline did not yet state (2026-09-23)

*Full original:* `git show 96d3150:thesis_outline/revisions.md`

---

<a id="r25" name="r25"></a>

## 25. The proof-scope and read-out review

*Was* `agent/review_2026-09-23_proof_scope.md`

**Opened** 2026-09-23 21:16 · **Closed** 2026-09-24 13:53 · 13 commits

**Settled** PS1–PS9, PS11–PS14; PSQ1–PSQ6; findings PSF1–PSF18; decisions A21, D13, B13, C9 and
findings under A7, A11, A16

**Opened by**

> Here is another agent's feedback that we should address:

The feedback made eight points, P1–P8, which treat the Z-dependence and the exposure ensemble as closed:
three objects conflated (the conditional posterior over field configurations, Bogacz's delta, the
read-out q over the world coordinate); the "two numbers against a whole field" argument; m = 2 called
forced; the scope of the concavity and monotonicity proofs; Appendix E's subsystem; the read-out the
mode criteria need; Appendix B's μ_u = 0 case and "no learning rate"; and the claim of no semantic stage.

#### 1. Outcome

Every point was confirmed against the files (PSF1–PSF8) and applied under the user's rulings:

- **PS1–PS4.** Appendix B's μ_u = 0 and orthogonal cases; the learning rate stated as τ_φ/τ_θ;
  Appendix C's "spanning" defined (the word kept, confirmed 2026-09-24); Appendix E's subsystem and
  its scope.
- **PS5–PS7.** The delta stated as Bogacz's further simplification, not a consequence of Gaussianity,
  with the sign bridge to the maximized F; m = 2 recast as a design choice for independent tilt and
  width, necessary only within a definite-parity basis (§3.5 retitled); Text cell 3 §§8.2–8.3 split
  into four results, closing E1 and E2.
- **PS8 (PSQ5).** The mode position criterion depends on the coordinate (PSF6, PSF9). The user ruled
  that the mode is read over ζ and that the notebook says why (decision B13; MacKay, 1998, read in
  full); whether a read-out falls under locality was posed as an open question in the outline's
  §5.5, with the unimodality and neighbour-rule evidence (PSF16–PSF18).
- **PS9.** The no-semantic-stage claim narrowed to joint inference given the clamped lexical input.
- **PS11.** `peak_locality_report` in Code Cell A prints the counts of PSF17 and PSF18 (767
  configurations under *some*; checkpoint e403106).
- **PS12–PS14 (2026-09-24).** Why the situation level carries a field over ζ, in Text cell 3 §1
  (decision A21, D13 in the divergence register); the design strategy relative to Bogacz's
  construction opens the outline's §3 (decision C9).

**Not done:** PS10, optional, a full-network spectrum with the relay. The relay it concerned was
retired on 2026-09-29 (§27, R3-2).

#### 2. Findings, by label

- **PSF1.** (P1) Confirmed: Bogacz adopts the delta for simplicity, not as a consequence of Gaussianity, and calls F the negative free energy.
- **PSF2.** (P2) Confirmed: x has K + m = 103 components, which contradicts the third reason of A16's finding of 2026-09-23.
- **PSF3.** (P3) Confirmed: one mixed-parity column separates the three entries; m = 2 is chosen for tilt and width, not forced.
- **PSF4.** (P4) Confirmed: the metric half was on record as E1 and E2; the monotonicity claim silently uses the error units' zero start.
- **PSF5.** (P5) Confirmed: Eq. (E5) holds φ_S; the full linear network with the relay is stable.
- **PSF6.** (P6) Confirmed: on the delta-like row the mode lies outside *all* read in ζ (s = 0.94685) and inside it read as a density over s (s = 0.95257), so mode position depends on the coordinate.
- **PSF7.** (P7) Confirmed: at ⟨μ_u, Σc_y⟩ = 0 the one finite root is θ = 0, a maximum or a minimum by a stated inequality; at μ_u = 0 it is a minimum.
- **PSF8.** (P8) Confirmed: background §2.6's claim about staging.
- **PSF9.** The coordinate dependence is not confined to the delta-like row: it changes criteria in 20 to 54 of the plane's 121 cells and in 5 of Part D's 9 rows.
- **PSF10.** In s the baselines sit on the grid's edge, so the s-read shift criterion compares against an endpoint the open scale excludes; in ζ every Beta(α, β) has an interior mode, at log(α/β).
- **PSF11.** What fixes ζ in the model: φ_S is a log-density against the quadrature measure in ζ, so the most active unit is the ζ mode.
- **PSF12.** The argmax is an operation across nodes, as q's normalizer is.
- **PSF13.** The s-read baselines are exactly the grid's edge nodes and move with Z; only the Gaussian prior keeps an interior s mode.
- **PSF14.** MacKay (1998): MAP and Laplace approximations are basis-dependent, and the softmax basis, logit for two outcomes, suits probabilities; later confirmed in the full text.
- **PSF15.** Bogacz's tutorial has no read-out stage and no discussion of one; its normalization argument is q's cost, and it names a basal-ganglia circuit for discrete normalization.
- **PSF16.** Under *some*, φ_S* has exactly one strict local maximum in all of Part D's rows and the plane's cells.
- **PSF17.** Under *some*, in 265 configurations, φ_S* and ℓ₀ are unimodal and the neighbour rule agrees with the argmax on both mode criteria.
- **PSF18.** Unimodality under *some* fails where prior and utility peak inside the excluded region: Beta(1, 64) and Beta(1, 256) at Λ = 8.

*Full original:* `git show 7c3d759:agent/review_2026-09-23_proof_scope.md`

---

<a id="r26" name="r26"></a>

## 26. Revision 2: reorganizing and revising the integrated outline

*Was* `thesis_outline/revision 2.md`

**Opened** 2026-09-27 18:59 · **Closed** 2026-10-09 14:21 · 233 commits

**Settled** rulings R2-1–R2-264; questions Q1–Q253 as answered in the record; the rounds of the table
below

**Opened by**

> I have reviewed the integrated outline and there some major organization issues to be resolved
> before we can start drafting.
>
> To start the outline revision process, first create a procedure documentation md named
> "revision 2.md". For now, any revision should be specified here and should not reach the
> integrated outline yet. Then name the existing content in composition guide.md section 1:
> 'general'; then add a new section, section 2: 'dissertation content organization'.
> Let's start with the two background sections first.
>
> { The following is an overview list of things that should be relocated or added:
>
> Introduction section:
> The introduction (currently named "opening" should start with the current opening and then
> followed by contents that are currently under "Dissertation thesis and structure". Add this rule
> to composition guide: ''an introduction always explicitly states the thesis'. The introduction
> section should be numbered section 0. In addition to the above, one point about Marr's three
> levels should be called to the reader's attention: we cannot comfortably take for granted that it
> is in the first place possible that a computational goal can be well-defined while agnostic of
> the algorithm it takes, or that an algorithmic goal can be well-defined while agnostic of the
> implementation it takes. Hence, the Marr's level is at best a conjecture that attempts to work
> around the current bound of observability. Since we are short of a better alternative, we adopt
> this three-level distinction.  Section 1:
> In section 1.4, define what property does 'grammatical' refer to per the Chierchia, Fox & Spector
> paper. Then add this discussion: grammatical accounts claim themselves to be a priori or
> prior-independent, but what identifies 'coherence' and 'add information' if the process avoids
> reference to a prior?
>
> In section 1.5, be explicit on the tension between the grammatical account and standard RSA.
>
> In section 6, we want to pose the following questions (and any major proposals regarding them in
> literature if any): Suppose scalar resolution involves an alternatives set, then (a) does this
> alternative set has a maximum and minimum cardinality of this set; (b) does this set include all
> entries in the lexicon that belong to the given scale?; (c) if not, by what process does this set
> select its members?; (b) given that it takes effort to compute such a set, what would be a
> system's motivation to compute such a set?
>
> We need one additional discussion in section 1.7: current literature on how is a scale formally
> defined, and what does it mean to belong to the same scale. This waned definition consists of two
> questions: what is the category(plain set? field? open subset of a field? Real number space?
> Binary boolean?) and identity of a scale, and what defines a lexical item's belonging to a given
> uniquely identifiable scale.
> Rename section 1.8 to section 1 synthesis. The third item in section 1.8 is misleading if not
> inaccurate. Remove it. The fourth item does not belong to section 1, remove it.
>
> Section 2:  This section needs substantive revision. All contents concerning the architectural
> decisions of our current model needs to be moved to section 3 instead. Add this to composition
> guide.md: a background section only concerns how existing literature establishes the motivations
> of the undertaken proposal.  Here are several explanatory goals of section 2: 1. The standard
> definition of Gaussian distribution and the space this distribution lives in. The bayesian brain
> hypothesis. 2. The general form of pc with FEP as defined by Bogacz. You can refer to Bogacz's
> sequence of presenting the major components of his construction. No need to mention anything
> about matrix. Expain everything in his one-dimensional version. Clarify that this construction
> assumes hidden states are represented in Gaussian form and why the construction would break if
> assumption unmet. 3. The general progression of pc with FEP literature. Start with Rao & Ballard
> and their canonical visual processing network. Then, what does FEP proposes in addition to the
> canonical pc. How was Friston's reception. What is locality's role in this landscape. Where does
> Bogacz's construction stand in this landscape? 4. The challenges that the pc with FEP framework
> faces. Short of implementation level specifications. Underconstrained with precision learning.
> The lack of empirical evidence for the Gaussian and locality stipulations.  5. Among all empirical
> data and methodologies we have access to, is elicitation a good choice to tell us about what
> happened during sensory inference? And more generally, what philosophy should be adopted when we
> consider the falsifiability of a proposed network in relation to the range of empirical
> observations available to us. Should we be comfortable with the empiricist assumption that a
> unique interpretation follows from a given observation. Given this question, how should
> stipulations be treated when we consider the representational appropriateness of a given
> construction. }
> ;
> { The following are language usages and composition things that needs to be revised:
> Add to composition guide.md: the dissertation and its outline uses academic English and APA 7th
> edition in-text citation standard throughout. Use complete and grammatical sentences. Spelling
> and punctuation should adhere to standard British English.
>  Whenever a description of the proposed model is mention in the background section, add a
> pointer to relevant subsequent sections or notebook text cells that first formally describe this
> design. Add this as a rule to composition guide.md: 'always add a pointer when referencing
> contents that are not elaborated in the present subsection. A pointer takes the form such as (see
> section x; main.ipynb text cell x ) or (cf. section x) or (section x). A pointer can point to a
> preceding section, a subsequent section, or a notebook text cell.'
>
> In the end of section2, Add a footnote defining the senses in which the following terms are used:
> 'the simulation', 'the architecture', and 'the model' are not used interchangeably. All three are
> part of this dissertation's proposal, but they differ in their generality. 'The simulation'
> refers to the main.ipynb and Appendix_E.ipynb python implementation of the architecture. 'The
> architecture' refers to the presently specified and defined mathematical model, it includes the
> simulation as well as all the simulation-independent convergence and identifiability claims. 'The
> model' refers to the collection of all proposed mechanisms in this dissertation that are
> specified or underspecified. Also 'the construction' should be used in the sense that is defined
> in the notebook. The four terms' relation is that the narrower term is an instantiation of the
> broader term.
> }

#### 1. What the record was

The procedure record for revising `thesis_outline/integrated_outline.md`, the outline maintained from
2026-09-27. Its rule (§1.1): every change was specified in the record first and reached the outline
only on the user's word. Work ran in rounds, each with its own instruction quoted verbatim, its tasks,
its questions, the user's rulings and an application log with the commits.

#### 2. The rounds

| § | Round | Opened | Outcome |
|---|---|---|---|
| 2–11 | Composition guide; Sections 0–2; pointers; language (CG1–CG5, IN1–IN5, S1-1–S1-9, S2-0–S2-6, P1, L1–L5; Q1–Q18) | 2026-09-27 | Applied 2026-09-27 (§11); the composition guide gains Section 2 (Entries 7–9) |
| 12 | ER: an external review of Sections 1–2 | 2026-09-28 | Each point checked against the sources before advising; ruled and applied as the original's log records |
| 13–14 | Section 3, and its follow-up | 2026-09-28 | Ruled and applied as the original's log records |
| 15 | S3R: an external review of Section 3 | 2026-09-29 | Applied with revision 3 (§27 here); S3R7 superseded by it |
| 16 | S4: Section 4, Appendix F's sweep, the set-ups of §§4.1 and 4.2 | 2026-09-30 | Closed 2026-09-30; record §23 here |
| 17 | S5: Sections 5–6 | 2026-09-30 | Applied 2026-10-01; carried revision 3's tasks R3-T1–R3-T9 |
| 18 | BL: literature that Sections 3–6 introduce on the point | 2026-10-02 | Closed 2026-10-02; the [verify] marks cleared as sources were supplied |
| 19 | OT: open tasks after round BL | 2026-10-03 | Closed 2026-10-04 (R2-190): the roadmap, the individual responses of Experiment 2 |
| 20 | LC: the forms of locality | 2026-10-04 | Closed 2026-10-05: §§2.3.1–2.3.3; the m = 2 departure is weight sharing in form |
| 21 | MR: Marr's levels and the relation to RSA | 2026-10-05 | Closed 2026-10-05 (R2-201 records three positions of the user) |
| 22 | EP: a full edit pass of the outline | 2026-10-06 | Applied by 2026-10-09; the outline at 40,170 words; compiled into the progress-report PDF (R2-264, §22.59) |

**Left open when the record closed** (§22.58): task EP-T1, the candidate cuts of §22.26 (Q220, Q221);
the user's confirmation of the four choices of decision B19 (§22.54); the title of the volume of
Sauerland (2008); Q253; and the progress report's deletion rules D5 and D6, the agent's choice
awaiting the user's confirmation (§22.59). The outline was rendered into prose from 2026-10-29
(§28 here) and is no longer maintained; `draft2.md` is the current text.

#### 3. The rulings R2-1 to R2-180, verbatim (§10 of the original)

| Ruling | Date | Content | Site |
|---|---|---|---|
| R2-1 | 2026-09-27 | The background is about the literature and faithful to it; divergences go to Section 3 | S2-0; Entry 8 |
| R2-2 | 2026-09-27 | The four-term footnote stays at the end of Section 2; qualified forms before it | S2-6; L4 |
| R2-3 | 2026-09-27 | The order simulation, architecture, model, construction; Appendix E's relay in both the architecture and the simulation | S2-6 |
| R2-4 | 2026-09-27 | The footnote names "the process" | S2-6 |
| R2-5 | 2026-09-27 | L4's terms and the generic "process" before the footnote approved | S2-6; L4 |
| R2-6 | 2026-09-27 | **Applied.** The reference list moved from `background_sections.md` to the end of `integrated_outline.md`, unchanged but for its scope paragraph; outline line 3 and `agent/agent.md` (file map, coupling 11) updated; `background_sections.md` keeps a one-line note. Checkpoint 054d7e4; commit 5bb5c22 | §1.1 |
| R2-7 | 2026-09-27 | "This paper", never "this dissertation" | Entry 6; L5 |
| R2-8 | 2026-09-27 | "Local" in the grammatical sense is kept, with a footnote separating it from the locality argued for | S1-1 |
| R2-9 | 2026-09-27 | The thesis statement in the user's revised wording | IN3 |
| R2-10 | 2026-09-27 | Stalnaker's possible worlds: not a priori, antecedently given, not a Bayesian prior | S1-8 |
| R2-11 | 2026-09-27 | A footnote: μ_u is context-blind, so our present architecture need not commit on compositionality; O's resolution against context maps to the L–S path | S1-9 |
| R2-12 | 2026-09-27 | The "local" footnote also separates the scope sense from Chomskian locality | S1-1 |
| R2-13 | 2026-09-27 | S1-8 concerns Stalnaker's context set; the argument's integrity examined there | S1-8 |
| R2-14 | 2026-09-27 | S1-9: "the resolution of O's output against the context" approved; the supplied-lexical-field clause not added, since the composition distinction is suspended at a different level | S1-9 |
| R2-15 | 2026-09-27 | S1-8 keeps the Latin, in the standard senses, fixed by one opening sentence | S1-8 |
| R2-16 | 2026-09-27 | The user's "priori" is epistemological (resolved against prior knowledge, i.e. a posteriori), never "antecedently given"; depending on experience entails being contextual or antecedently given. The agent's equivocation charge withdrawn | S1-8 |
| R2-17 | 2026-09-27 | S1-8's outline text: the user's paragraph verbatim, followed by the set-versus-measure analysis | S1-8 |
| R2-18 | 2026-09-27 | S1-8 ends: "The context set and the Bayesian prior share the same kernel", with the condition and the definition of kernel drafted | S1-8 |
| R2-19 | 2026-09-27 | "Kernel" in S1-8 is the standard mathematical definition, stated in place; no notebook pointer | S1-8 |
| R2-20 | 2026-09-27 | S1-3 revised in the light of S1-8: the tension read at the level of kernel and measure | S1-3 |
| R2-21 | 2026-09-27 | The background does not tell the reader the alternatives proposal's answers to S1-4's questions ((a) two and only two; (b) no); line 118's sentence and pointer rows 1-11, 1-13 withdrawn; Section 5.1 states them and compares with Katzir (K16) | S1-4; §8 |
| R2-22 | 2026-09-27 | The proposal is most aligned with Kennedy and McNally (2005); stated in Section 3, not in Section 1.7 (R2-21); pointer row 1-14 withdrawn | S1-5; §8 K17 |
| R2-23 | 2026-09-27 | Correction: the architecture initializes the complete scale as the closed interval [0, 1] (Eq. (5)); the logit mapping and \(\theta_L\) come afterwards. The agent's first K17, which called the scale open with approximated closed ends, was wrong | §8 K17 |
| R2-24 | 2026-09-27 | Line 128 moves out of Section 1.7 (Q17); in Section 3 the continuous state is attributed mainly to the framework's requirement, not to the shared scale structure | S1-5; §8 K18 |
| R2-25 | 2026-09-27 | The continuous state is required by the construction: the discrete-state notebook (Gu, 2026b) failed its constraints and was abandoned for that reason | §8 K18 |
| R2-26 | 2026-09-27 | Line 208's connectome sentence replaced by S2-4a, approved, with "scalar resolution" | S2-4a |
| R2-27 | 2026-09-27 | S2-5 gains point 1a: at most three sentences of evidence on whether an elicited prior matches the prior used in inference, with the stance suspended | S2-5 |
| R2-28 | 2026-09-27 | The suspension suffices to support rejecting the empiricist assumption; rejecting it means inquiry is bounded by observability, and any standard of falsifiability beyond this bound is made null by the bound | S2-5 |
| R2-29 | 2026-09-27 | S2-5 carries no forward pointers to the paper's own method; the later sections point back to Section 2.5 instead (K19). P1 row 2-6 withdrawn | S2-5; §8 K19 |
| R2-30 | 2026-09-28 | ER1 approved: the classification does not fix the processing architecture; our recurrence is one implementation and does not adjudicate it | §12 ER1 |
| R2-31 | 2026-09-28 | ER5 approved: plausibility needs a grading, of which a measure is one kind; the \(\alpha_{\mathrm{rsa}}\) limit carries its condition | §12 ER5 |
| R2-32 | 2026-09-28 | Point 4 held for a closer look this round, as task T-ER4 | §12 ER4 |
| R2-33 | 2026-09-28 | ER7 approved: identifiability relative to observations and auxiliary assumptions; whether the assumption is empiricism's is task T-ER7 | §12 ER7 |
| R2-34 | 2026-09-28 | ER8 approved: three kinds of prior kept apart; the evidence motivates testing the link | §12 ER8 |
| R2-35 | 2026-09-28 | ER12 approved: Bogacz's constraints are necessary conditions; §2.4's headings, connectome and three-factor sentences narrowed | §12 ER12 |
| R2-36 | 2026-09-28 | ER13 and ER14 approved as the agent recommended | §12 ER13, ER14 |
| R2-37 | 2026-09-28 | ER2, ER3, ER6, ER9, ER10 and ER11 are fixed as is accurate to the literature and to fact; the agent checks each against its source before applying | §12 |
| R2-38 | 2026-09-28 | T-ER4 items 1–3: "kernel" is the kernel of a homomorphism on propositions (restriction; the prior's null ideal), the Boolean version in the text and the linear version as a footnote under it; the agent to inspect the consequence for {χ, ker χ} | §12 ER4 |
| R2-39 | 2026-09-28 | T-ER4 item 4: the condition \(C=\operatorname{supp}P\) carried into the synthesis; the Eq. (6) \(\chi_y\) problem and its fix recorded under T-ER4 | §12 ER4 |
| R2-40 | 2026-09-28 | T-ER7 option (A): the assumption is named as the idea of a crucial experiment (Bacon, 1620), which Duhem (1954) rejects; "empiricist" dropped | §12 ER7 |
| R2-41 | 2026-09-28 | Q24: the Voronoi cell is part of the stipulation, not a consequence: \(\theta_L\) is defined through \(n\) so that the all-region is the Voronoi cell of *all* given \(n\), which is why Eq. (A5) has its form | §13 S3-3, S3-6, S3-9 |
| R2-42 | 2026-09-28 | Q19: Bogacz footnotes cite sections and equations, not pages | §13 S3-R4 |
| R2-43 | 2026-09-28 | Q21: the outline uses the notebook's "base world prior" | §13 S3-R5, S3-2 |
| R2-44 | 2026-09-28 | Q22: the relay moves from 3.0's costs to 3.4 with its attribution; a free matrix's unidentifiability is written into appendix B, and the relay's introduction points there | §13 S3-0, S3-4, S3-10 |
| R2-45 | 2026-09-28 | Q23: *Stipulations* removed from 5.6 with no pointer; the O corner moves to 5.2 | §13 S3-7 |
| R2-46 | 2026-09-28 | Q25: some unbounded coordinate is forced; choosing logit is the stipulation, named in Section 3; matching notebook fix | §13 S3-2, S3-11 |
| R2-47 | 2026-09-28 | Q26: \(m=2\) is stipulated, motivated by independent tilt and width | §13 S3-5 |
| R2-48 | 2026-09-28 | Q27: K17 (ii), Kennedy and McNally's dimension as the proportion \(s\), is included | §13 S3-2 |
| R2-49 | 2026-09-28 | Q28: K12, K15, K16 and K19 wait for the Section 5.1 and Section 4 rounds | §13 S3-8 |
| R2-50 | 2026-09-28 | Q29: the motivation for choosing logit confirmed (log-gain threshold; reflection symmetry; the standard coordinate for a proportion) | §13 S3-2, S3-11 |
| R2-51 | 2026-09-28 | Q20: the framing of \(\varphi_S\) confirmed (a variational belief, not a prior; \(\ell_0\) plays RSA's \(P(s)\) only in the literal-listener limit) | §13 S3-2 |
| R2-52 | 2026-09-28 | Section 3 as applied at efa2ba3 approved, apart from the seven points of §14; the earlier notebook is never mentioned in main or the paper (point 1) | §14 |
| R2-53 | 2026-09-28 | Q30: "§" for every reference to a paper section, inside sentences too | §14.3 F2 |
| R2-54 | 2026-09-28 | Q31: main.ipynb's appendices are "nb appdx. X", declared at first mention; text cells "nbtc N" | §14.3 F3 |
| R2-55 | 2026-09-28 | Q32: both read-outs reported (confirmed); the mode position criterion is the headline and the q criteria are auxiliary, for comparison with RSA, across Sections 3–6; 3.6 now, Sections 4–6 as tasks T4-1 to T6-1 | §14.3 F7 |
| R2-56 | 2026-09-28 | Q33: the "§" and nbtc / nb appdx. rules enter the composition guide's Entry 9 | §14.3 CG7 |
| R2-57 | 2026-09-28 | No citation of Gu anywhere in the paper; *Project materials consulted* removed with its last entry | §14.5 |
| R2-58 | 2026-09-29 | Q34: the state variables are real-valued (forced); the continuity of the world scale is stipulated, motivated by §1.7; logit is stipulated. Corrects R2-46 | §15 S3R1 |
| R2-59 | 2026-09-29 | Q35: the reflection-symmetry motivation for logit is dropped (amends R2-50); two motivations remain | §15 S3R1 |
| R2-60 | 2026-09-29 | Q37: the coupling condition \(\langle\mu_u,\sum_yc_y\rangle\neq0\) is a stipulated restriction, not forced; the Bogacz attribution is narrowed in the outline and the notebook | §15 S3R3 |
| R2-61 | 2026-09-29 | Q40: the stipulated rule is that the inventory contains *at least one* entry together with its kernel, not every entry with its kernel; *all* is not an exception. Under the proposed alternatives level, each level contains a pair and only a pair of entries, each the kernel of the other | §15 S3R11(c) |
| R2-62 | 2026-09-29 | Q41: the objective and the two conditions on \(B\) enter 3.3; 3.5 stays where it is | §15 S3R12 |
| R2-63 | 2026-09-29 | Q37, reconfirmed: the coupling condition is marked as a stipulation, and the Bogacz attribution is narrowed | §15 S3R3 |
| R2-64 | 2026-09-29 | Q38: appendix A's sentence reads "exact zero is not distinguished from proportions below half an atom; if the language user's resolution is the architecture's, natural language shares that limit" (applied) | §15 S3R6 |
| R2-65 | 2026-09-29 | The relay finding moves to `revision 3.md`, which lists what is known; S3R7 and Q39 are superseded there; the plan is set later | §15 S3R7; revision 3 |
| R2-66 | 2026-09-29 | Q36: the default base world prior's motivation confirmed as proposed (symmetric about the midpoint; unimodal; positive at every node, so \(\ell_0\) is finite); applied to 3.2 and text cell 3 §3 item 4 (S3R-NB2) |
| R2-67 | 2026-09-30 | Round S4 opened: carried tasks (T4-1 to T4-4, K19, R3-T5), the agent's review items recorded as tasks S4-a to S4-c, and the user's ten points S4-1 to S4-10; Q42–Q50 open | §16 |
| R2-68 | 2026-09-30 | Q42: mass criteria renamed in main.ipynb markdown and comments; print labels and outputs later (S4-T1) | §16.5 |
| R2-69 | 2026-09-30 | Q43: peak→mode and no bare criterion applied to §3 in this round; §§5–6 sites are T5-3, T6-2 | §16.5 |
| R2-70 | 2026-09-30 | Q44: §4.1's hypothesis concerns implicature, stated globally; strengthening is an additional finding stated as a directional prediction; the agent's change-against-baseline H1 withdrawn | §16.5 |
| R2-71 | 2026-09-30 | Q45: "extreme-favouring" is reading (iii), movement toward the upper extreme relative to the elicited prior; checked against our data and Xiang et al. | §16.5 |
| R2-72 | 2026-09-30 | Q46: rows named Beta(1,1) and N(0,1) in ζ | §16.5 |
| R2-73 | 2026-09-30 | Q47: §3.2 names the finite-Λ stipulation the override stipulation | §16.5 |
| R2-74 | 2026-09-30 | Q48: "empirically" kept for simulation results, with a footnote: empirical = not knowable by reasoning alone, human data and simulation alike | §16.5 |
| R2-75 | 2026-09-30 | Q49 suspended for further examination | §16.5 |
| R2-76 | 2026-09-30 | Q50: composition guide Entry 2c as proposed | §16.5 |
| R2-77 | 2026-09-30 | Q51: §4.1's domain is where the lexical entries hold (above the override threshold) | §16.7 |
| R2-78 | 2026-09-30 | Q53 (second item): H1/H2 become Conjectures I and II in nb appdx. F now and in §5 as T5-4 | §16.7 |
| R2-79 | 2026-09-30 | Q52: the (256, 2048) check run; at Z=6 the counterexample is a resolution effect (H1 holds over the whole domain at K≥201), and from Z=7 H1 fails over most of the domain; §4.1.0 states H1's support conditional on Z | §16.7 |
| R2-80 | 2026-09-30 | Q55: §4.2's H1 is judged against the elicited prior with the literal listener as the model quantity (a qualitative decision); Appendix F to sweep n and Λ (S4-11); no statistic compared with LG/QF (S4-13); the endpoint convention is the architecture's scale structure (S4-14); flip probe recorded; Q56–Q58 open | §16.9 |
| R2-81 | 2026-09-30 | Candidate (b) corrected: it asks where a mechanism not yet in the architecture would act (at the flip); (a) may instantiate it; presented to the reader as a conjecture (T5-7) | §16.11 |
| R2-82 | 2026-09-30 | Q56: no principled answer on whether Experiment 3 is literal; §4.2 reports a fixed-θ_u result and the full network's | §16.11 |
| R2-83 | 2026-09-30 | Q57: n and Λ swept on the same powers of two, 2^2 to 2^10; the fit located between the plane's points and stated apart from it | §16.11 |
| R2-84 | 2026-09-30 | Q58: the flip findings belong in §4.2; held in the audit for now | §16.11 |
| R2-85 | 2026-09-30 | Q59: §4.2 reports the literal listener beside the full network | §16.13 |
| R2-86 | 2026-09-30 | Q60: the fit located between the plane's neighbouring points, reported apart from the plane | §16.13 |
| R2-87 | 2026-09-30 | Q61: n from 2^2 to 2^7 at Z=6 (θ_L < Z), Λ from 2^2 to 2^10 | §16.13 |
| R2-88 | 2026-09-30 | Q54 run: θ_u's growth does not move the mode (the field is at Eq. 24's limit); the utility field's re-projection on the wider grid does, through the basis's centring from Z=7 and the wider domain from Z=8 | §16.13 |
| R2-89 | 2026-09-30 | Q62: the degree-zero endpoint image takes its endpoint count's Voronoi cell at the given n; the other four positions are equally spaced (R1/R2 reading open, Q64) | §16.15 |
| R2-90 | 2026-09-30 | Note: the striped/spotted sets are count scales, carrying an atomicity of their own; recorded for when the sweep is read | §16.15 |
| R2-91 | 2026-09-30 | Q64: partition R1 (endpoint cell at n, four equal-width cells over the rest), in both roles, for the n × Λ sweep | §16.17 |
| R2-92 | 2026-09-30 | Q65: the elicited prior stays uniform in s within each cell; round S4 fully specified, awaiting the word to apply | §16.17 |
| R2-93 | 2026-09-30 | S4-F4 held as an open task until a code change; §4.2 states every new result and the pooled figure (Q49 resolved: stated with the results); §4.2.1 describes the set-up (S4-15 to S4-22) | §16.18 |
| R2-94 | 2026-09-30 | Point 7 needs numbers only the flip audit printed, so Code Cell F gains block F.12 (the antonym relation); S4-F4 is fixed in the same change; the flip audit's F2 and F5 move to §4.2 and nb appdx. F §8, F3 and F4 stay held (Q58) | §16.18 |
| R2-95 | 2026-09-30 | §4.1.1 becomes the set-up: roles of q_lit and the tempered control, both baseline choices as stipulations, the name 'literal listener', the five priors (Gaussian as stipulated default, §3.2), why not Degen et al.'s priors; §4.1.4's set-up bullets move there (S4-25 to S4-30); Q66 open | §16.19 |
| R2-96 | 2026-09-30 | Q66: the principled reason is how Degen et al.'s prior is collected (one slider response per participant; §2.5), so §4.1 is a model-primitive evaluation; R2 goes into the paper, in §1.3's wonky-world background, citing their repository, and §4.1.1 points there; numbers computed from another source's data need no notebook print (agent.md rule exception) | §16.19 |
| R2-97 | 2026-09-30 | Q67: §4.2.1's stipulation (a) carries the caveat that Xiang et al.'s prior is also pooled from single responses; §4.2's results conditional on it | §16.19 |
| R2-98 | 2026-09-30 | Q58 settled: the flip findings go to §4.2 now; §4.2.6 *The antonym flip* added (F1, F3, F4; F2 and F5 already in §4.2.1), pointer in §4.2.1 (S5-1); the notebook prints them under open task S5-2 (block F.13, nb appdx. F §9); R2-96's exception does not apply | §17.1 |
| R2-99 | 2026-09-30 | The agent's eight findings from reading §§5–6 as they stand are recorded as tasks S5-3 to S5-10 (the user: "yes, record those as tasks") | §17.2 |
| R2-100 | 2026-09-30 | The new discussion is §5.0, *Locating the asymmetry between zero and one by elimination*, so §§5.1–5.7 keep their numbers (S5-12 withdrawn); both candidates listed, no position; Q72 confirmed (one candidate suffices, with the width qualification); Q74 confirmed and the two citations verified; Q71 agreed (the O-corner sentence sits beside the μ_u sentence); §5.1 introduces the alternatives level as one resolution (S5-13) | §§17.5–17.6 |
| R2-101 | 2026-09-30 | Q68: §5.2 reports the difference between the classes and reads it neither way, mentions §5.0's observation on the minimum adjective's cut with a pointer, and suspends a conclusion until φ_L is unclamped and the difference is viewed with the relative class. Q69: option (c), the pattern by image type, the prior named as the suspect, and no causal claim, the evidence being insufficient | §17.8 |
| R2-102 | 2026-10-01 | §5.1's primary motivation is both locality and the asymmetry between antonyms (the user); §5.1 specified on that basis; the agent's observation on the reference point c is withdrawn as stated; Q75–Q78 open | §17.9 |
| R2-103 | 2026-10-01 | Q75 approved (item 7). Q76: one cut per level and one gain for the architecture; two options for θ_A are left open, each with its consequence stated. Q77: the four motivations are stated together, each with its ground and the robustness of that ground, with no primary/secondary split. Q78: the Katzir comparison is to be looked into further (findings in §17.11) | §17.11 |
| R2-104 | 2026-10-01 | Q80 confirmed. Q81/Q84: the precedent for locality as a bound on computation goes in a footnote to §5.1, referring to two lines of literature, syntax and cognitive science; whether to promote it to text in Section 2 is decided later (S5-15) | §§17.13–17.14 |
| R2-105 | 2026-10-01 | The footnote also carries the probabilistic-inference line; it no longer says the cited senses of 'local' differ from Bogacz's, because the user's intuition is that several are the same sense or its predecessors; the concept of locality across these papers is examined later (S5-17) | §17.15 |
| R2-106 | 2026-10-01 | No derivation of θ_A's dynamics: outside this paper's scope. §5 states the conjecture on θ_A as it is, with what remains to be derived listed explicitly. On affirmability the paper makes no causal claim and no claim of its absence; that could be established only after the dynamics are derived in full and compared with Vickers; the suspension is stated explicitly. The probe of §17.17 is not used in the paper | §17.18 |
| R2-107 | 2026-10-01 | Zero and one in §5.0's title are the two endpoints of a scale: a minimum-class adjective is truer towards zero, a maximum-class adjective truer towards one; the agent's gloss (one endpoint taken as false and as true) is withdrawn. The point about Vickers is not whether affirmability causes the asymmetry but whether §5.0's two candidates are essentially the same solution; R2-106's sentence on a causal claim is replaced, the rest of R2-106 stands | §17.19 |
| R2-108 | 2026-10-01 | Q88: antonyms share one scale, whose two endpoints are zero and one; sharing does not make the pair a partition, which always rests on an entry and its kernel, not on antonymy; the user's conjecture is that the pair shares the scale without partitioning it; sharing is defined on the scale's identity, not on the pair's presence in one ensemble during inference. Q89: 'What the conjecture connects' stays. Q87: the conjecture is its own subsection of §5.1 | §17.20 |
| R2-109 | 2026-10-01 | Q90: in §5.0 'scale' means the degrees and the dimension under one order, orientation belonging to the entry; the well-definedness of that identity is to be examined (S5-24). Q92: the conjecture that an antonym pair shares a scale without partitioning it carries a number; its wording waits on S5-24 | §17.21 |
| R2-110 | 2026-10-01 | Degree semantics is a source of inspiration, not the ground of scale identity: well-definedness is an algebraic property, and several definitions of identity can each be well defined (S5-24 restated). The user rejects 'not open' = 'closed': a half-shut door is neither. Affirmability is the user's own notion: not being false does not suffice to affirm as true; it maps to Boolean logic and is not reduced to it; Vickers is a comparison, not the definition (S5-26). The user: affirming *empty* rests on affirming absence, the zero of the scale | §17.22 |
| R2-111 | 2026-10-01 | The user withdraws R2-107's sentence on the classes (a misremembered meaning of minimum-class); the rest of R2-107 stands. Full and empty occupy the same scale and have different orderings: the scale is the degrees and the dimension, the ordering belongs to the adjective (corrects R2-109's 'under one order'). S5-22 is withdrawn, so §4.2's 'degree zero' stands. Q97: S5-26 approved | §17.23 |
| R2-112 | 2026-10-01 | Q98: in §5.0's title zero and one are the minimum and maximum of an adjective's own ordering. Q96: the table of identities is the examination of well-definedness, and §5.0 states at which level its notions are defined (S5-28; S5-24 closed). Q94: Rotstein and Winter (2004) cited in a footnote as a precedent (S5-27) | §17.24 |
| R2-113 | 2026-10-01 | Q83 (a): reading A, the second interpretation of *some* is the whole domain its entry leaves open. Q83 (b): all three reasons accepted (cardinality, kernel, affirmability). A third solution: the negation takes in both *all* and *not all*, θ_A sits at −θ_L and the resolved region is false everywhere; the user's conjecture is that utility resists it, to be verified when the dynamics are derived. Q82, Q79 (c), Q79 (d) approved | §17.25 |
| R2-114 | 2026-10-01 | A θ_A at −θ_L is not contradictory: the structure forbids the region below −θ_L from being readmitted at the alternatives level, whatever the solution of θ_A; this is where the proposal differs from Katzir. §17.25's 'contradictory outcome' is withdrawn; §17.26 amended in place | §17.27 |
| R2-115 | 2026-10-01 | No readmission holds at high lexical strength, where the framing denies a crossing of −θ_L; at soft lexical strength a crossing may still happen. Answers Q100; §17.26 amended in place | §17.28 |
| R2-116 | 2026-10-01 | Q99: the upper bound is answered as the lower. The proposal is that at high lexical strength a crossing of either lexical cut is resisted, and at low lexical strength it is possible; the bound stays ±θ_L. §17.26 amended in place | §17.30 |
| R2-117 | 2026-10-01 | θ_A is inclusive: the resolved region contains the degree at which the cut sits, so at +θ_L it admits the *all* reading. §17.30's consequence (all excluded at high lexical strength) is withdrawn; the user's [−θ_L, θ_L] is restored; §17.26 amended in place | §17.31 |
| R2-118 | 2026-10-01 | The point of the flip: a minimum adjective is evaluated as true on [θ_A, θ_L], the alternative cut at its zero end and the lexical cut at the other. It had not been framed so; §17.26's conjecture bullet, first placement and *some* bullet are amended in place | §17.32 |
| R2-119 | 2026-10-01 | Q101: the flip is the difference at the alternatives level between *some*, [−θ_L, θ_A], and a minimum adjective, [θ_A, θ_L]. Conjecture II is to be revised: a minimum-class adjective is comparable to a flipped *some*, a maximum-class adjective to *some*, a relative adjective probably to *most* | §17.33 |
| R2-120 | 2026-10-01 | Conjecture II takes §17.34's wording: in its own ordering an adjective of any class is true from a cut up to the top, the form [θ_A, θ_L] of a flipped *some*; the cut lies just above zero (minimum), in the interior, probably as *most* (relative), at one, coinciding with *all* (maximum); on a shared scale the minimum adjective has the form of a flipped *some* and its maximum antonym that of *some*. Relocation to Section 5 under consideration | §17.35 |
| R2-121 | 2026-10-01 | Q103: the map §4.2 ran is the case of Conjecture II in which each class's cut rests on a lexical cut. Q105: Conjecture II is stated without figures. Notebook appendix F: not 'the data show' but 'what the data also suggest'. The split of §17.35 (map as a stipulation in §4.2.1; conjectures in Section 5) is the specification | §17.36 |
| R2-122 | 2026-10-01 | The O corner enters Section 5 as a conjecture (Conjecture IV, §5.1): an entry whose literal reading requires the alternative cut to rest on zero is not lexicalized; *some* reaches its literal reading at +θ_L, *not all* would need −θ_L. What remains to be derived for it is stated with it | §17.41 |
| R2-123 | 2026-10-01 | What separates *not all* from a minimum adjective is the type, not an observation at zero: an entry of the type of quantification requires a settled literal reading to be lexicalized; an adjective does not. §17.41's sentence on the minimum adjective is withdrawn; §17.26 amended in place | §17.42 |
| R2-124 | 2026-10-01 | The pointer from Conjecture IV's open point to Conjecture I is kept. Chierchia (2010) is read for comparison; five points of comparison found, none specified (Q106) | §17.43 |
| R2-125 | 2026-10-01 | Conjecture I is taken from Chierchia (2010) and cites it where it is stated (S5-34). Of §17.43's candidates: (b) the counting precedent is a footnote to Conjecture IV's open point; (c) is not carried; (d) supervaluation is a footnote in §5.0 (S5-35) | §17.44 |
| R2-126 | 2026-10-01 | Conjecture I's citation is worded "Atomicity here follows the definition by Chierchia (2010, pp. 120–122)"; §17.44's draft amended in place | §17.45 |
| R2-127 | 2026-10-01 | The present Section 5 is broken into two sections. Section 5 keeps §§5.0–5.2. From *Realizability, halting, and plausibility* on, the subsections belong to Section 6: §§5.3–5.7 become §§6.1–6.5, and the Conclusion becomes §6.6, the last subsection of Section 6. The two section titles are open (Q107) | §17.46 |
| R2-128 | 2026-10-01 | Section 5 is named "Conjectures regarding an additional level" and Section 6 "Limitations and conclusion" (Q107 closed). The subsections of Section 5 as drafted are too long and are to be reorganized; a structure is proposed in §17.47 and awaits the user (Q108–Q110) | §17.47 |
| R2-129 | 2026-10-01 | Q108: the gathered structure is taken (§5.0 the conjectures; §5.1 the problem; §5.2 the proposal; §5.3 the four conjectures; §5.4 what remains). Q109: the part of the old §5.2 that is not Conjecture I goes to Section 6 as its first subsection, so §§6.1–6.6 of R2-127 become §§6.2–6.7. Q110: §5.1 is "The problem of asymmetry between zero and one" and §5.2 is "The proposal: an additional level representing alternatives" | §17.48 |
| R2-130 | 2026-10-01 | The user has nothing in particular to change in §§6.2–6.7; they are brought into line with Sections 1–5 and nothing else is changed. The aligned text and the list of every change are §17.49 | §17.49 |
| R2-131 | 2026-10-01 | The user: "apply the section 4 changes and reference-list entries first." Applied at commit e281ddc: S5-30 with S5-34's clause, Section 4's pointers into Sections 5–6, and four reference-list entries. Sections 5 and 6, S5-25, S5-10, S5-37, the thesis's half of S4-e and the notebook's prose are not applied | §17.50 |
| R2-132 | 2026-10-01 | The user: "Update the setion 2 and 3.2 things." S5-25 applied at commit 18a7bd0: §2's row cites Kennedy and McNally (2005, pp. 351, 354) and §3.2 cites (2005, p. 354), both without the mark | §17.51 |
| R2-133 | 2026-10-01 | The user: "now go ahead with the Section 5 and 6 text with its headings and remaining pointers", in academic English, complete sentences, concise and without redundancy. §17.48's and §17.49's text applied after a language pass of 49 listed edits, none changing a claim; S5-36's headings, seven pointers in Sections 0–3, R3-T7's pointers and the word table applied (commit 70c030d). S5-10, S5-37, the thesis's half of S4-e and the notebook's prose are not applied | §17.52 |
| R2-134 | 2026-10-01 | The user: "Now apply the four items left"; the notebook carries different information than the paper, its conjectures are pointers to the paper, and it holds implementation specifications and mathematical details the paper leaves out. S5-10, S5-37 and the thesis's half of S4-e applied to the outline; the notebook's prose applied with S5-32 and S5-34 revised under the rule (appendix F no longer states a conjecture) | §17.53 |
| R2-135 | 2026-10-01 | The user: "can you review the indicative word allocation and update it?" The table is re-derived, one row per section: the outline's present words (30,751), each section's share, and a target that applies the share to the previous total of 11,045. The previous targets predate revision 2 and total 36 per cent of the outline's length. The total itself is left to the user (Q111) | §17.54 |
| R2-136 | 2026-10-01 | The user: "its unlikely that we can fit all these content into a 10000ish words paper. So let's aim at 20000 words for now." Q111 answered for now: the allocation is each section's share applied to 20,000 words (530, 3,400, 1,830, 3,100, 5,140, 4,310, 1,690). §0, item 3 declares the appendix acronym with the file's name | §17.55 |
| R2-137 | 2026-10-01 | The user: "now verify the citations that need to be verified." 61 marks on 56 works checked against each work's registration record and its own text. 31 works verified: 33 marks removed, 31 entries added. 25 works keep 28 marks: 22 whose text could not be read, and three findings awaiting a ruling (Franke et al., 2016, concludes the reverse of what it is cited for; Spohn's 1988 term; Bruineberg et al., 2022) | §17.56 |
| R2-138 | 2026-10-01 | The user supplied the sources of §1.4 except Stalnaker (1978). Kratzer (1981, pp. 47–48) and Spohn (1988, p. 115) verified and applied; Spohn's term is "ordinal conditional functions". The Yalcin file is "Bayesian expressivism" and carries the claim more exactly than the outline states it; Lassiter's chapter 4 does not concern the context; the Rizzi file is the 2001 handbook chapter (Q112, Q113 open) | §17.57 |
| R2-139 | 2026-10-01 | The user: "all approved. Suspend Stalnaker's [verify]. I will try to find it later." Q112: §1.4's sentence on context and measure reworded to Yalcin's text, cited with pages; Lassiter (2017) dropped. Q113: the locality footnote cites Rizzi (2001, p. 89). Stalnaker (1978) keeps its mark, suspended. 23 marks stand on 20 works | §17.58 |
| R2-140 | 2026-10-01 | The user: "drop Franke." Franke et al. (2016) removed from §§1.3 and 2.5; §2.5's clause now rests on §1.3's computation and is limited to the one set of items (the agent's wording, open to the user). 21 marks stand on 19 works | §17.59 |
| R2-141 | 2026-10-01 | The user: "drop Bruineberg then. I added Bott and Hirschbeg but I can't find Krantz DH." Bruineberg et al. (2022) dropped from §2.3. Bott and Noveck (2004) verified, both marks removed. Hirschberg (1985, p. 125) verified in the ProQuest scan. Krantz et al. (1971) cannot be found by the user; its mark stands (Q114). 17 marks on 16 works | §17.60 |
| R2-142 | 2026-10-01 | The user: "drop Krantz(1971) then. For the section 2.5 citations, I can't find Duhem." Krantz et al. (1971) dropped. Tomlinson et al. (2013), Anderson (1978, p. 263), Popper (1959/2002, p. 18) and Lakatos (1970) verified in the user's files. Duhem (1954) cannot be found; two marks stand (Q115). 12 marks on 11 works | §17.61 |
| R2-143 | 2026-10-02 | The user supplied the sources of the footnote of §5.2.4. Chomsky (2008, pp. 138, 143), Fodor (1983, p. 70), Simon (1962, p. 474) and Pearl (1988, pp. 145–146) verified. The Berwick and Weinberg file is Smith's (1986) review, so that claim is cited at second hand. Chomsky's sentence on binary Merge takes his hedge. 7 marks on 6 works | §17.62 |
| R2-144 | 2026-10-02 | The user supplied the sources of §§2.1–2.3 except Doya et al. (2007). Amari and Nagaoka (1993/2000, p. vii), Amari (2016, p. vi) and Gershman (2019) verified. The file named for Richmond is the *Encyclopedia of computational neuroscience* (2nd ed., 2022); Doya et al. is cited as reported by Wimmer (2022, p. 163), or may be dropped (Q116). 3 marks on 2 works | §17.63 |
| R2-145 | 2026-10-02 | Stalnaker's "Assertion" found by the user in its 1999 reprint and verified: "Stalnaker (1978/1999, p. 84)"; the suspension is lifted. The user's paper on Duhem (Maiocchi, 1990) supports the citation on the crucial experiment (p. 392) and tells against citing Duhem for underdetermination (pp. 385, 395). Q115 restated; 2 marks stand, both on Duhem | §17.64 |
| R2-146 | 2026-10-02 | The user: "Do as you recommended. Also, you can drop Doya." Q115: underdetermination cited to Quine (1951) alone; Duhem's rejection of the crucial experiment cited as reported by Popper (1959/2002, p. 58). Q116: Doya et al. (2007) and the entry for Wimmer (2022) dropped. No [verify] mark remains in the outline; the check of §17.56 is closed | §17.65 |
| R2-147 | 2026-10-02 | The user: "now check the notebook citations." `main.ipynb`'s 21 reference entries and the citations of its text checked against Crossref, PubMed, Bogacz's tutorial and the sources held. Nothing applied to the notebook; thirteen findings and a list of sources wanted are in §17.66 (Q117). Three qualified marks the check of §17.56 had missed in the outline's list are cleared at 733cc46 | §17.66 |
| R2-148 | 2026-10-02 | The user supplied Xiang et al. (2022), Sauerland (2004), Levinson (2000, ch. 1), MacKay (1998), Bogacz (2017) in the journal's pagination, Friston (2005), Salinas & Thier (2000), and Stalnaker's (1980) review in place of Gazdar (1979). All eight are the works named. N5 is closed (the pages stand); N11 is confirmed (Gazdar's implicature is the strong one); N8 and N13 are narrowed. Fourteen edits to the notebook and six to the outline's list are specified in §17.67 and await the user's word (Q117) | §17.67 |
| R2-149 | 2026-10-02 | The user supplied Frank & Goodman (2012), Goodman & Frank (2016), Geurts (2010, ch. 1), Davey & Priestley (2002, ch. 1) and Danskin (1967); Grice (1975) is not supplied. Two new findings: Frank & Goodman (2012) has no literal listener (N14); the result used from Danskin is his Theorem II, whose standing hypothesis is a compact set (N15). S2 is revised and S15–S17 added; the user will look at all the changes together (Q117) | §17.68 |
| R2-150 | 2026-10-02 | The user: "Grice is added. Now check it. S9 and S13 are approved. Double check your S2 addition. If it is correct, then apply it." Grice (1975) read in full: S15 keeps its Gricean clause with p. 44, and S18 is added (N16). S2 checked and correct. Asked which edits to apply, the user chose all. Q117 closed: S1–S18 applied to `main.ipynb` at 74ba898, the outline's six at 3d16f25 | §17.69 |
| R2-151 | 2026-10-02 | The user opens a new task: review §§3–6 for background literature that is introduced on the point and should be declared in the background sections. A review, not an edit: fifteen findings (BL-1 to BL-15) in three groups, with what was checked and left; nothing is applied (Q118–Q121) | §18.1 |
| R2-152 | 2026-10-02 | The user rules on §18.1. Q118: Vickers's account goes to the background with supervaluation, in a new subsection after §1.7. Q119: §1.7 is divided into subsections, and so are §1.3 (three, by its sub-headings), §1.4 and §1.5 (two: the first four entries, and the rest). Q121 approved. BL-10 to BL-15 are to be addressed; BL-14 and BL-15 are tasks to look into, since they may need no citation. §§1.1–1.2 need citations (open task). §1.1 is to be reworked for the widened explanandum, with a §1.0 if needed. Section 1's word budget may be raised. Q120 is asked to be explained. Fifty-three edits are specified in §18.2; nothing is applied (Q120, Q122–Q124) | §18.2 |
| R2-153 | 2026-10-02 | The user: "Q120: restore. Q122: approved. Q123: approved. Q124: approved." The division of §1.4 and the placing of atomicity in §1.8 stand as specified. BL-13 (the citations of §§6.3–6.4 restored, seven of them marked [verify] until their sources are supplied), BL-16 (citations for §§1.1–1.2) and BL-17 (a new §1.0, §1.1 retitled and reworked) are specified as nineteen further edits in §18.3. Seventy-two edits now stand specified; nothing is applied | §18.3 |
| R2-154 | 2026-10-02 | The user: "Before you apply, list Franke(2016) which we dropped earlier for the elicitation point as an open task. We want to look more closely at what he claimed and see if we want to incorporate the claim into section 2." Task BL-20 opened. "Before you apply" is taken as the word to apply: the seventy-two edits of §§18.2–18.3 are applied to `integrated_outline.md` at fb3c3a2, with the table of word allocation re-derived (Section 1's target rises from 3,400 to 4,280 words) | §18.4 |
| R2-155 | 2026-10-02 | The user asks for the agent's view on whether BL-14 and BL-15 need citations. The agent's view: neither needs a citation for the argument it makes. One clause of §3.2 is not an argument but an appeal to practice, unsupported and at odds with the one held source, and should be reworded; §6.5 uses an undefined term and should say what it means. Four edits proposed in §18.5, two of them optional; nothing is applied (Q125) | §18.5 |
| R2-156 | 2026-10-02 | The user: "BL-14a, BL-14-b are approved. c is not needed. Can you survey the literature to see if there is anything relevant to BL-15a?" Q125 closed: BL-14a and BL-14b applied at 1624c90, BL-14c dropped. The survey finds an established literature on multidimensional adjectives (Sassoon, 2013; D'Ambrosio & Hedden, 2024) and one on conceptual spaces (Gärdenfors, 2000; Douven et al., 2013); none of it is held, and each claim is from an abstract. BL-15a is redrafted; two leads beyond it are listed as BL-21 and BL-22 (Q126) | §18.6 |
| R2-157 | 2026-10-02 | The user: "BL-15a's discussion should be a footnote. For the text, just revise the stated limit so that it's not too wide. BL-21 and BL-22 are not needed." Q126 closed: §6.5 states the narrowed limit in one sentence and the discussion is footnote `multidim`, applied at bb56811; Sassoon (2013) enters the reference list and carries [verify]. BL-21 and BL-22 are closed, not pursued | §18.7 |
| R2-158 | 2026-10-02 | The user asks for more on BL-18. The term *contraries* is used three times in the outline and never defined, beside two other vocabularies for the same distinction. A held source defines both terms and presents the square: Levinson (2000, pp. 64–70), who also reports the unlexicalized O corner across quantifiers, modals and connectives. Five edits proposed in §18.8; nothing is applied (Q127) | §18.8 |
| R2-159 | 2026-10-02 | The user: "Q127: all approved. Then look at the undeclared change of vocab starting from 4.2.1 and see if the language should be aligned or that there are better reasons for keeping the current switch." BL-18a to BL-18e applied at a8f1587. The agent's finding on the vocabulary: keep both, and declare the correspondence once. The set vocabulary is the architecture's own and is neutral between the two candidates of §5.1, which the logical one is not. Three edits proposed in §18.9; nothing further is applied (Q128) | §18.9 |
| R2-160 | 2026-10-02 | The user: "Approved, but V-3 should be a footnote." Q128 closed: V-1 and V-2 applied to §4.2.1 as proposed, V-3 as footnote `regions` on Conjecture III (§5.3.3), at 08aa35e | §18.10 |
| R2-161 | 2026-10-02 | The user asks, for BL-19, whether anything in the uncited entries should have been cited; whether Chierchia (2017) adds arguments to his earlier work; and whether ignorance implicature is relevant and should be mentioned. Findings: two entries were cited at the user's instruction and lost in the consolidation (Bogacz & Gurney, 2007; Lewis & Bastiaansen, 2015); the claims once cited to Chierchia (2017) are all in the held 2012 chapter, and one of them now has no citation; Chierchia (2017) could not be read beyond its abstract; ignorance inference is relevant as a boundary of the architecture and not as an explanandum. Six edits proposed in §18.11; nothing is applied (Q129–Q131) | §18.11 |
| R2-162 | 2026-10-02 | The user supplies Chierchia (2017) and rejects IG-2: "I don't hold the position that an agent holds two representations of prior-knowledge. My conjecture is that the representation variational but it is one quantity." The agent is to double check whether the difference between ignorance and scalar implicature really does not concern the paper. Chierchia (2017) read in full: it adds five things to the 2012 chapter, and two entries of §1.4.1 follow its text and lack its citation, which corrects §18.11. The difference does concern the paper, in two ways. IG-1 and BL-19a are replaced; five edits proposed in §18.12; nothing is applied (Q130, Q132) | §18.12 |
| R2-163 | 2026-10-02 | The user: "Q132: approved. Q130: the basal point was about normalization, not about sum. Why is global sum pointed back to it?" Q132 closed: BL-19a′, BL-19a″, IG-1′ and IG-3 applied at 31d06a1. On Q130 the user is right: BL-19c put the pointer on the word "sum". BL-19c is withdrawn and replaced by BL-19c′, which puts it on §3.6's "normalization"; Q130 stays open | §18.13 |
| R2-164 | 2026-10-02 | The user agrees with BL-19c′ "mostly" and clarifies: "our delta read-out is not local either given without our the neighbour max conjecture". The outline agrees in substance and never says "not local" of the mode; with BL-19c′ the word would stand on \(q\)'s side alone. Two clarifications proposed (CL-1, CL-2); nothing is applied (Q130) | §18.14 |
| R2-165 | 2026-10-02 | The user: "Say 'Neither operation is local without qualifications'. Q130 is approved." Q130 closed: BL-19b, BL-19c′, BL-19d, CL-1 and CL-2 (in the user's wording) applied and Franke (2011) removed from the list, at d227c68. BL-19 is closed. Nine [verify] marks stand | §18.15 |
| R2-166 | 2026-10-02 | The user: "Now can you tell me more about Franke(2016)?" BL-20 examined: the paper read in full in the authors' open copy. Its claim is that three kinds of response are compatible with one latent belief given a link function for each task, not that the responses agree. Three edits to §2.5 proposed (FR-1 to FR-3) and one question for §4.2.1 raised (FR-4); nothing applied (Q133, Q134, Q135) | §18.16 |
| R2-167 | 2026-10-02 | The user: "Q133: approved. Q134: clause. Q135: yes. We should also pay attention to how we justify not using Degen's collected result but using Xiang et al"s." FR-1 to FR-4 applied and the reference entry added, at 817e3af; the paper is held as `agent/literature/Franke_et_al_2016.pdf`. BL-20 is closed. The justification examined: §4.1.1's two reasons apply to Xiang et al.'s prior as well, so they do not separate the two evaluations; four edits proposed (JP-1 to JP-4), none applied (Q136, Q137) | §18.17 |
| R2-168 | 2026-10-02 | The user: "JP-1 and JP-2 contain repetitive information. Only JP-2 is needed. Your two entries about what does separate them are worth mentioning where they belong respectively in 4.1 and 4.2. Do not repeat things though. JP-3 is approved. JP-4 is approved." JP-1 withdrawn. JP-2′, JP-4 and JP-5a to JP-5c applied at 856416e. JP-3 done: Code Cell F block F.14 and nb appdx. F §10 at f6c4c52 (decision B16), and its result reported in §4.2.1 at 54dbfd2. The control bears on §6.1 and on JP-4 (Q138) | §18.18 |
| R2-169 | 2026-10-02 | The user: "JP-6 is alright, but it is not clear to me what you want to say with that, and your grammar and punctuation is wrong." JP-6 withdrawn; its point stated, and JP-6′ drafted in short sentences. Not applied (Q138′) | §18.19 |
| R2-170 | 2026-10-02 | The user: "Q138: approved." JP-6′ applied to §6.1 at 0246c00 | §18.20 |
| R2-171 | 2026-10-02 | The user: "B16 is approved. Now apply BL-14." Decision B16 confirmed. BL-14n applied to Text cell 3 §1 of `main.ipynb` at 5984ee9; BL-14 is closed | §18.21 |
| R2-172 | 2026-10-02 | The user: "The literature are now added." Seven of the nine works are held. Rosen (1985), Kauffman (2005) and Sassoon (2013) verified and their marks cleared at f06e477. Russell & Subramanian (1995), Griffiths et al. (2015), Turing (1936) and Hofstadter (1979) do not say what the outline says; corrections proposed (R-1, G-1, T-1, H-1), not applied (Q139). The file for Lewis & Bastiaansen (2015) is another paper; Wolpert (2008) is not supplied (Q140) | §18.22 |
| R2-173 | 2026-10-02 | The user: "both works are now added." Q140 closed. Lewis & Bastiaansen (2015) and Wolpert (2008) verified and their marks cleared at 239ab68. Four marks stand, on R-1, G-1, T-1 and H-1 (Q139) | §18.23 |
| R2-174 | 2026-10-02 | The user: "can you tell me more about R-1 and G-1". Both explained against the sources and against §§6.3–6.4. G-1′ proposed in place of G-1, so that Lieder & Griffiths (2020), not held, carries no claim read only in Griffiths et al. (2015). An optional footnote R-1f proposed on metalevel rationality. Nothing applied (Q139′) | §18.24 |
| R2-175 | 2026-10-02 | The user asks that Turing, Wolpert, the opposition between Russell & Subramanian and Griffiths et al., then Rosen, Kauffman and Hofstadter be presented in that order, with the tension between them articulated rather than listed. A new §1.6.2 is drafted, with four companion edits that remove the repetition from §§1.6.1, 6.3, 6.4 and footnote `selfref`. R-1, R-1f, G-1′, T-1 and H-1 are superseded; the draft clears the four remaining marks. Nothing applied (Q141, Q142) | §18.25 |
| R2-176 | 2026-10-02 | The user: the passage goes to Section 6, not the background; the argument is on the plausibility of cost-inference as an instance of self-inference; Turing and Wolpert bound it; within the bound R&S and Griffiths et al. are two positions on representing cost, with Griffiths et al.'s stated explicitly; then how a self-referring device may be plausible. §18.25's draft withdrawn. §6.3 redrafted as one argument, with §1.6 item 4, §6.4 and footnote `selfref` adjusted. Nothing applied (Q143) | §18.26 |
| R2-177 | 2026-10-02 | The user: Turing opens the halting problem; cost as a halting mechanism in pragmatic accounts; the architecture halts by a tolerance on the last update, so cost is not necessary to it; nevertheless, what it takes for an inference system to represent its own cost; then the bound from Wolpert; and the dynamics among Rosen, Kauffman and Hofstadter made apparent. §6.3 redrafted again. Nothing applied (Q144, Q145) | §18.27 |
| R2-178 | 2026-10-02 | The user: "This is too long. And double check your characterization of Wolpert. Swap entry three with entry two." §6.3 shortened from about 940 to about 635 words; the architecture's tolerance now precedes the pragmatic stopping rule; Wolpert restated from his definitions. Nothing applied (Q146) | §18.28 |
| R2-179 | 2026-10-02 | The user: "sounds good. apply it." Q146 closed: §18.28's §6.3, footnote `selfref`, §1.6 item 4 and §6.4 applied at 50ff2b0. No [verify] mark is left in the outline; round BL's open tasks are closed | §18.29 |
| R2-180 | 2026-10-03 | The user: "I have renamed the uncited one. Let's put the following on open task: 1. give proposal (or clarify in remaining to be derived section) on what causes the difference of theta_A location between different adjective classes. 2. Add a roadmap subsection in section 0. Characterize the four conjectures in section five as part of the proposal. We still need to figure out whether they are part of the thesis." Round OT opened with two tasks, OT-1 and OT-2; nothing specified or applied yet | §19.1 |

#### 4. The rulings R2-181 to R2-264

These are recorded in the rounds' own subsections; each line gives the subsection and the ruling's
first sentence.

- **R2-181** (§19.2). Directions are laid out below.
- **R2-182** (§19.3). D4 is dropped.
- **R2-183** (§19.4). Direction M is OT-1's proposal (Q151, which also settles Q148).
- **R2-184** (§19.5). OT1-1 to OT1-4 applied (outline 0d1967c), with (b)'s sentence on determinacy
- **R2-185** (§19.6). The two readings of the 23 participants stay open, stated side by side (Q156).
- **R2-186** (§19.7). N1 to N4 and OT1-5 to OT1-9 applied: notebook, data and records 8f9ad21, outline
- **R2-187** (§19.8). A survey for Q147; nothing specified or applied.
- **R2-188** (§19.9). Q147 settled: Conjectures I–IV are not part of the thesis.
- **R2-189** (§19.10). OT2-2 and OT2-3 applied (outline 584a6bd).
- **R2-190** (§19.11). OT2-1′ applied (outline 45bc062): Section 0 ends with a roadmap after *Core terminology*.
- **R2-191** (§20.1). An evaluation; nothing specified or applied.
- **R2-192** (§20.2). An evaluation; nothing specified.
- **R2-193** (§20.3). A structure is proposed; no text is specified.
- **R2-194** (§20.4). Sub-subsections §2.3.1 to §2.3.3 (Q165); goal 5 in §3.4, with a pointer from §2.3.3
- **R2-195** (§20.5). The phrase is explained, and the text specified in §20.4 is rewritten without
- **R2-196** (§20.6). The block is shortened (version 3 below replaces version 2 of §20.5).
- **R2-197** (§20.7). LC-1 to LC-8 are applied in version 3 (§20.6), with LC-5 as worded in §20.5 (outline
- **R2-198** (§20.8). A draft is given below (LC-9).
- **R2-199** (§20.9). LC-9 is applied as drafted in §20.8 (outline 950dbd6).
- **R2-200** (§21.1). An evaluation; nothing is specified or applied.
- **R2-201** (§21.2). Three positions of the user are recorded, and §21.1 is corrected by them.
- **R2-202** (§21.3). The draft of §21.2 is rewritten so that no sentence of the new text uses "it", "its",
- **R2-203** (§21.4). The draft of MR-2 claimed that the results show that some patterns can be understood
- **R2-204** (§21.5). The second place of MR-4 takes the user's wording.
- **R2-205** (§21.6). (set out as a list in that subsection)
- **R2-206** (§21.7). The item compared a log-weight, called "finite", with probabilities, called "zero".
- **R2-207** (§21.8). The three drafts are applied (outline cad0351).
- **R2-208** (§22.1). An evaluation.
- **R2-209** (§22.2). (set out as a list in that subsection)
- **R2-210** (§22.3). The user's clause replaces versions 1 and 2 of §22.2.
- **R2-211** (§22.4). The user's sentence replaces the three sentences of §22.3 that followed the user's
- **R2-212** (§22.5). Applied (outline cb2c8cf).
- **R2-213** (§22.6). Groups B and C are specified as follows and await the user's word.
- **R2-214** (§22.7). An evaluation.
- **R2-215** (§22.8). A clarification.
- **R2-216** (§22.9). Q190 is settled: §5.3.2 is written under the second placement of §5.2.5, and the
- **R2-217** (§22.10). (set out as a list in that subsection)
- **R2-218** (§22.11). Applied (outline b69860f): groups B and C (§22.6), EP-6 (§22.9) and the asymmetry
- **R2-219** (§22.12). Applied (outline b8f0dbe).
- **R2-220** (§22.13). Stage 1 is specified as follows and awaits the user's word.
- **R2-221** (§22.14). Applied (outline 57b45ae).
- **R2-222** (§22.15). Stage 2 and the plan are specified as follows and await the user's word.
- **R2-223** (§22.16). (set out as a list in that subsection)
- **R2-224** (§22.17). Applied (notebook 3c274f8; outline 5dcb30f).
- **R2-225** (§22.18). Applied (outline 85a8c5b).
- **R2-226** (§22.19). Applied (notebook and outline, dce586b).
- **R2-227** (§22.20). Applied (notebook 1c55876; decision C12).
- **R2-228** (§22.22). Applied (outline 5154caf).
- **R2-229** (§22.23). The 78 edits of §22.22 (`lp_s2.py`, `lp_s3.py`) are applied as drafted (outline
- **R2-230** (§22.24). (set out as a list in that subsection)
- **R2-231** (§22.25). The 261 edits of §§22.23 and 22.24 (`lp_s4a.py`, `lp_s4b.py`, `lp_s5a.py`,
- **R2-232** (§22.26). The table of §22.25 and the note under the table replace the table and the note at
- **R2-233** (§22.27). (set out as a list in that subsection)
- **R2-234** (§22.28). (set out as a list in that subsection)
- **R2-235** (§22.29). The sentence was unclear and is explained here.
- **R2-236** (§22.30). Two checks are made and recorded.
- **R2-237** (§22.31). §1.3.2 is to state the form of the utterance of Degen et al.
- **R2-238** (§22.32). (set out as a list in that subsection)
- **R2-239** (§22.33). The drafts of §22.32 for Q227 are replaced by the drafts below, in which the
- **R2-240** (§22.34). The agent's caution of §22.33 (item 3) is withdrawn: the caution set two uses of
- **R2-241** (§22.35). The record of §22.34 is corrected in one respect, and the user's argument is recorded
- **R2-242** (§22.36). The agent's objection to "entails" (§22.35) is withdrawn on the user's three
- **R2-243** (§22.37). The agent's account of the "premise between steps 2 and 3" (§§22.35 and 22.36) had
- **R2-244** (§22.38). (set out as a list in that subsection)
- **R2-245** (§22.39). Q241 is settled with one addition.
- **R2-246** (§22.40). Q243 is settled by "Good": the sentence that defines the affirmability of an
- **R2-247** (§22.41). The third consequence of §22.40 takes the user's wording.
- **R2-248** (§22.42). A question; the agent answers, and nothing is applied.
- **R2-249** (§22.43). Q246 is answered.
- **R2-250** (§22.44). Q247 is answered: the agent's statement of §22.43 is corrected in three points.
- **R2-251** (§22.45). The explanation follows the five steps.
- **R2-252** (§22.46). The first half of Q250 is settled: the draft of §22.45 and the computation that both
- **R2-253** (§22.47). The second half of Q250 is answered, and with it Q244.
- **R2-254** (§22.48). Q251 is settled: the override is available on scale A only, because on scale B every
- **R2-255** (§22.49). The passage on Experiment 1 of Goodman and Stuhlmüller (2013), which is the six
- **R2-256** (§22.50). The nine additions of §22.40 are restated below after a language pass.
- **R2-257** (§22.51). The user's sentences replace the sentences of §22.50 in additions 4 and 5, and the
- **R2-258** (§22.52). (set out as a list in that subsection)
- **R2-259** (§22.53). Q255 and Q258 are settled.
- **R2-260** (§22.54). Open task EP-T2 is carried out.
- **R2-261** (§22.56). (set out as a list in that subsection)
- **R2-262** (§22.57). The position is recorded.
- **R2-263** (§22.58). (set out as a list in that subsection)
- **R2-264** (§22.59). The outline is compiled into `thesis_outline/progress_report/integrated_outline.tex`

#### 5. Section map of the original

Citations of the form "revision 2 §16.19" resolve through this map and the full original.

- l. 27: 0. Instructions (the user's, verbatim, 2026-09-27)
- l. 126: 1. Procedure
  - l. 128: 1.1 The rule of this revision
  - l. 145: 1.2 Task identifiers and status
  - l. 154: 1.3 Order of application
  - l. 167: 1.4 Checkpoint and backups
  - l. 177: 1.5 Verification after each application
  - l. 187: 1.6 New citations
- l. 203: 2. Composition guide (applied 2026-09-27)
- l. 234: 3. Section 0: Introduction
  - l. 239: IN1. Renumber, retitle and merge (user, 2026-09-27)
  - l. 250: IN2. Remove what the merge duplicates (agent addition)
  - l. 262: IN3. State the thesis explicitly (user's rule, Entry 7; wording is an agent draft)
  - l. 286: IN4. The status of Marr's levels (user, 2026-09-27)
  - l. 321: IN5. Pointers in Section 0
- l. 327: 4. Section 1
  - l. 329: S1-1. Section 1.4: what "grammatical" names (user, 2026-09-27)
  - l. 392: S1-2. Section 1.4: prior-independence and what fixes "coherence" and "adds information" (user, 2026-09-27; position taken, Q4)
  - l. 430: S1-8. Section 1.4: Stalnaker's possible worlds, a priori knowledge, and a Bayesian prior (the user, 2026-09-27; R2-10)
  - l. 588: S1-9. Section 1.4: a footnote on context-blindness and our present architecture (the user, 2026-09-27; R2-11)
  - l. 627: S1-3. Section 1.5: the tension between grammatical accounts and standard RSA (user, 2026-09-27; revised after S1-8, R2-20)
  - l. 686: S1-4. Section 1.6: four questions about the alternatives set (user, 2026-09-27)
  - l. 707: S1-5. Section 1.7: what a scale is, formally (user, 2026-09-27)
  - l. 754: S1-6. Section 1.8: rename and remove two items (user, 2026-09-27)
  - l. 768: S1-7. Pointers in Section 1
- l. 774: 5. Section 2
  - l. 776: S2-0. Scope, and where the current content goes (user, 2026-09-27; Entry 8)
  - l. 829: S2-1. Section 2.1: the Gaussian density and the Bayesian brain hypothesis (user's goal 1)
  - l. 857: S2-2. Section 2.2: Bogacz's construction in one dimension (user's goal 2)
  - l. 909: S2-3. Section 2.3: from Rao and Ballard to the free-energy principle (user's goal 3)
  - l. 940: S2-4. Section 2.4: the challenges (user's goal 4)
  - l. 982: S2-5. Section 2.5: elicitation, falsifiability, and stipulations (user's goal 5)
  - l. 1049: S2-6. The footnote on four terms, at the end of Section 2 (user, 2026-09-27)
- l. 1109: 6. Pointers
  - l. 1111: P1. Pointers to add in Sections 0–2 (user's rule, Entry 9)
- l. 1143: 7. Language sweep (Entry 6), applied last
  - l. 1145: L1. British spelling
  - l. 1156: L2. APA 7th in-text citations
  - l. 1166: L3. Complete sentences, and the four terms after the footnote
  - l. 1176: L4. The four terms before the footnote (user's ruling R2-2)
  - l. 1208: L5. "This paper", never "this dissertation" (the user's rule, 2026-09-27; R2-7)
- l. 1220: 8. Section 3 intake: content moved out of Section 2
  - l. 1248: 8.1 Verbatim text of lines leaving Sections 0–2 (baseline 7ecc834)
- l. 1263: 2.1 Free energy, generative models, and model inversion
- l. 1271: 2.2 Three commitments of the canonical framework
- l. 1283: 2.3 Variational free energy
- l. 1298: 2.4 Local, error-driven message passing
- l. 1308: 2.5 Excluded machinery
- l. 1313: 2.6 Timescales, recurrence, and joint settlement
- l. 1326: 2.7 Limits of the framework and the level of the claim
- l. 1336: 9. Questions for the user
- l. 1383: 10. Rulings
- l. 1572: 11. Application log
- l. 1637: 12. Review round ER: an external review of Sections 1–2 (2026-09-28)
  - l. 1669: ER1. Section 1.5: the classification does not fix the architecture (approved, R2-30)
  - l. 1690: ER2. Section 2.2: the delta approximation and the bound (specified)
  - l. 1712: ER3. Section 1.3: what the limits recover (specified)
  - l. 1726: ER4. Section 1.4: the context set and the prior (task T-ER4, held for this round)
  - l. 1850: ER5. Sections 1.4–1.5: grading without a measure (approved, R2-31)
  - l. 1882: ER6. Section 2.2: what Gaussianity supplies (specified)
  - l. 1898: ER7. Section 2.5: identifiability relative to observations (approved, R2-33; task T-ER7)
  - l. 2007: ER8. Section 2.5: elicitation (approved, R2-34)
  - l. 2037: ER9. Section 1.4: innocent exclusion (specified)
  - l. 2052: ER10. Section 1.3: the evidence tied to its tasks (specified)
  - l. 2067: ER11. Sections 1.6–1.7: alternatives and scales (specified)
  - l. 2094: ER12. Sections 2.2–2.4: biological plausibility (approved, R2-35)
  - l. 2114: ER13. Section 1.1: the criteria are an operational signature (approved as recommended, R2-36)
  - l. 2120: ER14. Footnote [^contextblind]: an analogy (approved as recommended, R2-36)
  - l. 2126: ER application (2026-09-28)
  - l. 2160: T-ER4 and T-ER7 application (2026-09-28)
  - l. 2181: T-ER4 item 6 in main.ipynb (2026-09-28)
  - l. 2203: The two new citations verified (2026-09-28, the user's instruction)
  - l. 2228: Givant and Halmos (2009) checked against the text; Appendix A reworded (2026-09-28)
- l. 2255: 13. Section 3 round (opened 2026-09-28)
  - l. 2257: 13.0 The user's instructions (verbatim, 2026-09-28)
  - l. 2270: 13.1 Rules of this round (the user's points 5 and 6)
  - l. 2296: 13.2 Status ledger of Section 3's design elements
  - l. 2341: 13.3 Blocks
  - l. 2668: 13.4 Questions for the user (Section 3 round)
  - l. 2715: 13.5 Application log (2026-09-28)
- l. 2756: Section strategy: determinacy
- l. 2766: 3.1 Design requirements
- l. 2773: 3.2 Continuous state and soft lexical field
- l. 2783: 3.3 Prediction chain and semantic threshold
- l. 2799: 3.4 Dynamics, convergence, and locality
- l. 2808: 3.5 Utility basis: tilt and width
- l. 2815: 3.6 Two read-outs
  - l. 2830: Stipulations
- l. 2840: 14. Section 3 follow-up (2026-09-28)
  - l. 2842: 14.0 The user's instructions (verbatim, 2026-09-28)
  - l. 2858: 14.1 Blocks
  - l. 2920: 14.2 Questions
  - l. 2936: 14.3 The user's answers (2026-09-28), and the blocks as amended
  - l. 3006: 14.4 Application log (2026-09-28)
  - l. 3031: 14.5 No citation of Gu (2026-09-28)
- l. 3042: 15. Review round S3R: an external review of Section 3 (2026-09-29)
  - l. 3073: S3R1. Section 3.1–3.2: Gaussianity is over field amplitudes, not over the world scale (point 1)
  - l. 3138: S3R2. Section 3.2: the two priors are over different domains (point 2)
  - l. 3175: S3R3. Section 3.3: the coupling condition, stipulated (point 3)
  - l. 3208: S3R4. Section 3.2: the literal-listener limit at line 306 (point 4)
  - l. 3221: S3R5. Section 3.3: zero utterance error needs the decoder too (point 5)
  - l. 3247: S3R6. Section 3.3: endpoints — coordinate, resolution, representability (point 6)
  - l. 3283: S3R7. Section 3.4: the relay's locality (point 7) — more serious than the review states
  - l. 3360: S3R8. Section 3.4: three scopes of convergence (point 8)
  - l. 3388: S3R9. Section 3.0: determinacy of the target versus of learning (point 9)
  - l. 3421: S3R10. Section 3.6: the peak needs a selection operation (point 10)
  - l. 3464: S3R11. The table: five smaller qualifications
  - l. 3523: S3R12. Structure: state the objective (structural suggestion)
  - l. 3557: 15.1 Questions for the user
  - l. 3594: 15.2 The user's answers (2026-09-29), and the blocks as amended
  - l. 3644: 15.3 Application log (2026-09-29)
- l. 3681: 16. Round S4: Section 4 (opened 2026-09-30)
  - l. 3687: 16.0 The user's instruction (verbatim, 2026-09-30)
  - l. 3706: 16.1 Carried tasks
  - l. 3717: 16.2 Tasks from the agent's review (the user: "record those as tasks")
  - l. 3734: 16.3 The user's points, with what the agent found
  - l. 3930: 16.4 Questions for the user
  - l. 3956: 16.5 The user's answers (2026-09-30), and the blocks as amended
  - l. 4092: 16.6 Questions still open
  - l. 4101: 16.7 The user's answers (2026-09-30, second set), and the check of Q52
  - l. 4178: 16.8 Questions still open
  - l. 4185: 16.9 The user's points on Appendix F's setup, Q55, and the antonym flip (2026-09-30)
  - l. 4280: 16.10 Questions still open
  - l. 4289: 16.11 The user's answers (2026-09-30, third set)
  - l. 4342: 16.12 Questions still open
  - l. 4349: 16.13 The user's answers (2026-09-30, fourth set), Q54's separation, and Q62's options
  - l. 4425: 16.14 Questions still open
  - l. 4429: 16.15 Q62 answered (2026-09-30), and the count scales
  - l. 4466: 16.16 Questions still open
  - l. 4470: 16.17 What R1 does at \(n=4\) (probe, 2026-09-30)
  - l. 4535: 16.18 The user's instruction on §4.2 (2026-09-30)
  - l. 4628: 16.19 §4.1.1, the set-up (2026-09-30)
- l. 4826: 17. Round S5: Sections 5–6 (opened 2026-09-30)
  - l. 4828: 17.0 Carried tasks
  - l. 4833: 17.1 The flip audit in §4.2 (the user, 2026-09-30)
  - l. 4908: 17.2 Tasks from the agent's reading of §§5–6 (the user, 2026-09-30: "yes, record those as tasks")
  - l. 4940: 17.3 §5.2, *Interpretation of the scale-class comparison* (specified 2026-09-30; not applied)
  - l. 5002: 17.4 A new §5.1 (the user, 2026-09-30; opened, not yet specified)
  - l. 5022: 17.5 The new §5.1 specified (2026-09-30; not applied)
  - l. 5106: 17.6 The user's rulings on §17.5, and the citations verified (2026-09-30)
  - l. 5169: 17.7 Vickers (1989) read in the book (2026-09-30)
  - l. 5214: 17.8 §5.2: the user's rulings on Q68 and Q69, and the final text (2026-09-30; not applied)
  - l. 5252: 17.9 §5.1, *Specification of an alternatives level* (specified 2026-10-01; not applied)
  - l. 5394: 17.10 Two examples for §5.1 (the user, 2026-10-01; opened, not yet specified)
  - l. 5477: 17.11 §5.1: the user's rulings on Q75–Q78, and the comparison with Katzir (2026-10-01; not applied)
  - l. 5612: 17.12 The user's correction on the *some* example and on Katzir (2026-10-01)
  - l. 5656: 17.13 Q80 confirmed; Q81, a survey of the literature on locality and complexity (2026-10-01)
  - l. 5732: 17.14 The footnote on locality and complexity (the user, 2026-10-01; not applied)
  - l. 5756: 17.15 The footnote, amended (the user, 2026-10-01; not applied)
  - l. 5783: 17.16 Three loose thoughts on level A, exclusion and \(\theta_A\) (the user, 2026-10-01; under discussion)
  - l. 5859: 17.17 The model probe on \(\theta_A\) (2026-10-01; an audit, not a result)
  - l. 5949: 17.18 The conjecture on \(\theta_A\), stated as it is; the suspension on affirmability (2026-10-01; not applied)
  - l. 6001: 17.19 Two corrections by the user: what zero and one are, and what is suspended about Vickers (2026-10-01; not applied)
  - l. 6083: 17.20 The shared scale, and the partition by kernel (the user, 2026-10-01; not applied)
  - l. 6164: 17.21 The user's four replies; scale identity examined against two sources (2026-10-01; not applied)
  - l. 6304: 17.22 Identity as an algebraic property; the half-shut door; affirmability; why *empty* is maximum-class (the user, 2026-10-01; not applied)
  - l. 6439: 17.23 The class sentence withdrawn by the user; Q97 approved (2026-10-01; not applied)
  - l. 6496: 17.24 Q98, Q96, Q94 ruled; the three open questions on §5.1, elaborated (2026-10-01; not applied)
  - l. 6618: 17.25 Reading A; a third solution for *some*; Q82 and Q79 approved (the user, 2026-10-01; not applied)
  - l. 6698: 17.26 §5.0 and §5.1: the consolidated text (2026-10-01; not applied; awaits the user's word)
  - l. 6870: 17.27 The solution at \(-\theta_L\) is not a contradiction (the user, 2026-10-01; §17.26 amended)
  - l. 6908: 17.28 No readmission holds at high lexical strength (the user, 2026-10-01; §17.26 amended)
  - l. 6934: 17.29 Q99 elaborated (2026-10-01; no ruling yet)
  - l. 6987: 17.30 The upper bound is answered as the lower (the user, 2026-10-01; §17.26 amended)
  - l. 7015: 17.31 \(\theta_A\) is inclusive (the user, 2026-10-01; §17.26 amended)
  - l. 7059: 17.32 The point of the flip: a minimum adjective is true on \([\theta_A,\theta_L]\) (the user, 2026-10-01; §17.26 amended)
  - l. 7114: 17.33 Q101 confirmed; Conjecture II to be revised (the user, 2026-10-01; not applied)
  - l. 7186: 17.34 Which class-to-form maps are available, and which fits (the user, 2026-10-01; an evaluation, no ruling)
  - l. 7275: 17.35 The map approved; where Conjectures I and II should be stated (the user, 2026-10-01; an evaluation, not applied)
  - l. 7367: 17.36 Q103 and Q105 ruled; the split between Sections 4 and 5, as text (the user, 2026-10-01; not applied)
  - l. 7437: 17.37 Kennedy and McNally (2005) read in the user's copy (2026-10-01; S5-25 ready, not applied)
  - l. 7493: 17.38 Rotstein and Winter (2004) read in the published version (2026-10-01; §17.26's footnote amended)
  - l. 7539: 17.39 The O corner (the user, 2026-10-01; a discussion, nothing specified)
  - l. 7602: 17.40 Three questions on §17.39: Horn, Katzir and Singh's primitives, and where the O corner's cut lies (the user, 2026-10-01; a discussion, nothing specified)
  - l. 7678: 17.41 The O corner framed as a conjecture (the user, 2026-10-01; §17.26 amended, not applied)
  - l. 7714: 17.42 What separates *not all* from a minimum adjective is the type (the user, 2026-10-01; §17.26 amended)
  - l. 7748: 17.43 The pointer to Conjecture I kept; Chierchia (2010) read for comparison (the user, 2026-10-01; nothing specified)
  - l. 7830: 17.44 Conjecture I cites Chierchia (2010); two footnotes (the user, 2026-10-01; §17.26 amended, not applied)
  - l. 7878: 17.45 The wording of Conjecture I's citation (the user, 2026-10-01; §17.44's draft amended)
  - l. 7890: 17.46 Section 5 broken into two sections (the user, 2026-10-01; not applied)
  - l. 7981: 17.47 The two titles; Section 5's subsections to be reorganized (the user, 2026-10-01; a proposal, not applied)
  - l. 8120: 17.48 Section 5 under the new structure: the consolidated text (the user, 2026-10-01; not applied; awaits the user's word)
  - l. 8417: 17.49 §§6.2–6.7 aligned with Sections 1–5 (the user, 2026-10-01; not applied; awaits the user's word)
  - l. 8577: 17.50 Applied: Section 4's changes and four reference-list entries (the user, 2026-10-01)
  - l. 8629: 17.51 Applied: S5-25, the two marks on Kennedy and McNally (the user, 2026-10-01)
  - l. 8643: 17.52 Sections 5 and 6 applied, after a language pass (the user, 2026-10-01)
  - l. 8874: 17.53 The four items left: three sites in the outline, and the notebook's prose (the user, 2026-10-01)
  - l. 9151: 17.54 The indicative word allocation, reviewed and re-derived (the user, 2026-10-01)
  - l. 9210: 17.55 The allocation at 20,000 words; the appendix declaration in §0 (the user, 2026-10-01)
  - l. 9246: 17.56 The citations marked [verify], checked (the user, 2026-10-01)
  - l. 9366: 17.57 The sources of §1.4, read in the user's copies (the user, 2026-10-01)
  - l. 9436: 17.58 Q112 and Q113 approved; Stalnaker's mark suspended (the user, 2026-10-01)
  - l. 9462: 17.59 Franke et al. (2016) dropped (the user, 2026-10-01)
  - l. 9482: 17.60 Bruineberg dropped; Bott and Noveck, and Hirschberg, read (the user, 2026-10-01)
  - l. 9514: 17.61 Krantz dropped; four sources of §2.5 read; Duhem cannot be found (the user, 2026-10-01)
  - l. 9553: 17.62 The sources of the footnote of §5.2.4, read in the user's copies (the user, 2026-10-02)
  - l. 9589: 17.63 The sources of §§2.1–2.3, read in the user's copies (the user, 2026-10-02)
  - l. 9629: 17.64 Stalnaker found; a paper on Duhem checked (the user, 2026-10-02)
  - l. 9676: 17.65 Q115 and Q116 ruled; no mark remains (the user, 2026-10-02)
  - l. 9712: 17.66 The notebook's citations checked; three marks the outline's check had missed (the user, 2026-10-02)
  - l. 9797: 17.67 The notebook's sources read in the user's copies; the edits specified (the user, 2026-10-02)
  - l. 9851: 17.68 The remaining sources read; two more findings (the user, 2026-10-02)
  - l. 9889: 17.69 Grice read; S2 checked; all edits applied (the user, 2026-10-02)
- l. 9945: 18. Round BL: literature that Sections 3–6 introduce on the point (opened 2026-10-02)
  - l. 9947: 18.1 The review (the user, 2026-10-02)
  - l. 10024: 18.2 The rulings on §18.1; the structure and the text specified (the user, 2026-10-02)
  - l. 10265: 18.3 Q120 and Q122–Q124 ruled; §1.0, §1.1, §1.2 and the cost citations specified (the user, 2026-10-02)
  - l. 10387: 18.4 Franke et al. (2016) listed as a task; the seventy-two edits applied (the user, 2026-10-02)
  - l. 10455: 18.5 BL-14 and BL-15: is a citation needed? (the user, 2026-10-02)
  - l. 10512: 18.6 BL-14a and BL-14b applied; a survey of the literature for BL-15a (the user, 2026-10-02)
  - l. 10589: 18.7 BL-15a applied as a sentence and a footnote; BL-21 and BL-22 closed (the user, 2026-10-02)
  - l. 10620: 18.8 BL-18 examined: *contrary* and *contradictory* (the user, 2026-10-02)
  - l. 10680: 18.9 BL-18 applied; the two vocabularies for an antonym pair (the user, 2026-10-02)
  - l. 10751: 18.10 V-1 to V-3 applied, V-3 as a footnote (the user, 2026-10-02)
  - l. 10770: 18.11 BL-19: the uncited entries; Chierchia (2017); the ignorance inference (the user, 2026-10-02)
  - l. 10860: 18.12 Chierchia (2017) read; IG-2 rejected; the two implicatures under one representation (the user, 2026-10-02)
  - l. 10974: 18.13 Q132 applied; the pointer of BL-19c corrected (the user, 2026-10-02)
  - l. 11013: 18.14 The mode is not local either (the user, 2026-10-02)
  - l. 11050: 18.15 Q130 applied; BL-19 closed (the user, 2026-10-02)
  - l. 11077: 18.16 Franke et al. (2016) read; what it claims and where it could enter §2.5 (the user, 2026-10-02)
  - l. 11200: 18.17 Franke et al. (2016) cited; how the two choices of prior are justified (the user, 2026-10-02)
  - l. 11299: 18.18 The two grounds placed; the prior varied once (the user, 2026-10-02)
  - l. 11404: 18.19 JP-6 redrafted (the user, 2026-10-02)
  - l. 11427: 18.20 JP-6′ applied (the user, 2026-10-02)
  - l. 11438: 18.21 B16 confirmed; BL-14n applied (the user, 2026-10-02)
  - l. 11461: 18.22 The nine marks checked against the user's copies (the user, 2026-10-02)
  - l. 11542: 18.23 Lewis and Bastiaansen (2015) and Wolpert (2008) verified (the user, 2026-10-02)
  - l. 11571: 18.24 R-1 and G-1 explained (the user, 2026-10-02)
  - l. 11633: 18.25 The literature on self-inference and cost, as one argument (the user, 2026-10-02)
  - l. 11681: 18.26 §6.3 rebuilt: the plausibility of cost-inference (the user, 2026-10-02)
  - l. 11740: 18.27 §6.3 redrafted: halting first, then the bound (the user, 2026-10-02)
  - l. 11798: 18.28 §6.3 shortened; Wolpert restated (the user, 2026-10-02)
  - l. 11838: 18.29 §6.3 applied; round BL's tasks closed (the user, 2026-10-02)
- l. 11860: 19. Round OT: open tasks after round BL (opened 2026-10-03)
  - l. 11862: 19.1 Two tasks listed (the user, 2026-10-03)
  - l. 11899: 19.2 OT-1: directions laid out (the user, 2026-10-03)
  - l. 11968: 19.3 OT-1: D4 dropped; the lexical cuts as attractors (the user, 2026-10-03)
  - l. 12029: 19.4 OT-1: M approved; two options; the data sought (the user, 2026-10-04)
  - l. 12077: 19.5 OT-1 applied; option (a) checked against individual responses (the user, 2026-10-04)
  - l. 12143: 19.6 OT-1: the 23 left open; the finding into the paper; a claim withdrawn (the user, 2026-10-04)
  - l. 12226: 19.7 OT-1's finding applied (the user, 2026-10-04)
  - l. 12259: 19.8 OT-2: how published works frame conjectures (the user, 2026-10-04)
  - l. 12311: 19.9 OT-2: Q147 settled; the roadmap specified (the user, 2026-10-04)
  - l. 12356: 19.10 OT-2: §5.0 and §6.7 applied; the roadmap reworded (the user, 2026-10-04)
  - l. 12373: 19.11 Round OT closed (the user, 2026-10-04)
- l. 12381: 20. Round LC: the forms of locality (opened 2026-10-04)
  - l. 12383: 20.1 The notions of §2.3 compared in form (the user, 2026-10-04)
  - l. 12478: 20.2 Weight sharing: the debate, the biological evidence, and the violations under the other forms (the user, 2026-10-05)
  - l. 12560: 20.3 How the locality material is to be structured (the user, 2026-10-05)
  - l. 12642: 20.4 The locality block specified (the user, 2026-10-05)
  - l. 12762: 20.5 The block rewritten in full sentences (the user, 2026-10-05)
  - l. 12848: 20.6 The block shortened; the remaining sources held and the carried sentences checked (the user, 2026-10-05)
  - l. 12960: 20.7 The locality block applied (the user, 2026-10-05)
  - l. 12995: 20.8 §5.2.4: the two arguments separated by form (the user, 2026-10-05)
  - l. 13028: 20.9 LC-9 applied; round LC closed (the user, 2026-10-05)
- l. 13041: 21. Round MR: Marr's levels and the relation to RSA (opened 2026-10-05)
  - l. 13043: 21.1 Whether the architecture is inconsistent with RSA's computational goal (the user, 2026-10-05)
  - l. 13144: 21.2 Local computation as the generating constraint; the line between the levels; what "algorithmic peculiarity" means (the user, 2026-10-05)
  - l. 13214: 21.3 Pronouns removed from the draft (the user, 2026-10-05)
  - l. 13250: 21.4 What the result shows and what the conjectures suggest (the user, 2026-10-05)
  - l. 13283: 21.5 MR-4, the second place, reworded (the user, 2026-10-05)
  - l. 13297: 21.6 MR-1 to MR-6 applied; the differences from RSA and the pronoun revision drafted (the user, 2026-10-05)
  - l. 13388: 21.7 Two items of MR-7 reworded: quantities compared on one scale (the user, 2026-10-05)
  - l. 13414: 21.8 MR-7, MR-8, LC-10 and the wording of §6.7 applied; round MR closed (the user, 2026-10-05)
- l. 13432: 22. Round EP: a full edit pass of the outline (opened 2026-10-06)
  - l. 13434: 22.1 Findings of the full edit pass (the user, 2026-10-06)
  - l. 13726: 22.2 Rulings on Q182 to Q188; the thesis statement proposed; group A drafted (the user, 2026-10-06)
  - l. 14005: 22.3 The thesis statement: the user's clause, and the concept of algorithmic-level peculiarity invoked (the user, 2026-10-06)
  - l. 14089: 22.4 The sentence on algorithmic-level peculiarity in the user's wording (the user, 2026-10-06)
  - l. 14119: 22.5 The thesis statement, the supporting sentences and group A applied (the user, 2026-10-06)
  - l. 14159: 22.6 Groups B and C drafted (2026-10-06)
  - l. 14473: 22.7 Two types of asymmetry, checked against Experiment 2 (the user, 2026-10-06)
  - l. 14555: 22.8 Two statements of §22.7 clarified; the reading of *full* and *empty* withdrawn (the user, 2026-10-06)
  - l. 14611: 22.9 The placement approved; the problem of §5.1.3 set out (the user, 2026-10-06)
  - l. 14708: 22.10 The first course taken; the reading of zero and one made explicit; the cut-by-cut comparison in the notebook (the user, 2026-10-06)
  - l. 14866: 22.11 Groups B and C, EP-6 and the asymmetry drafts applied, with two changes by the user (the user, 2026-10-06)
  - l. 14924: 22.12 The degree-zero image; "What a scale's identity can be" (the user, 2026-10-06)
  - l. 14954: 22.13 Group D, stage 1: the drops of Section 3 drafted (2026-10-06)
  - l. 15125: 22.14 Stage 1 and the opening of the identity bullet applied (the user, 2026-10-06)
  - l. 15151: 22.15 Group D, stage 2 (Section 4) drafted; the plan of what is to be moved into the notebook (2026-10-06)
  - l. 15322: 22.16 Stage 2 applied; a sourcing claim corrected; the moves specified in part (the user, 2026-10-06)
  - l. 15443: 22.17 M1, M2, M3, M6 and the drop of the margin applied; M5 withdrawn (the user, 2026-10-06)
  - l. 15487: 22.18 The coined term "base world prior" aligned; the third stage of drops (the user, 2026-10-06)
  - l. 15544: 22.19 The notebook's text aligned with the coined term; no bare "the prior" (the user, 2026-10-06)
  - l. 15603: 22.20 The code cells aligned with the coined term; a sentence of Text cell 2 removed (the user, 2026-10-06)
  - l. 15645: 22.21 The language pass begun: Section 0, Section 1 and the variants of spelling drafted (the user, 2026-10-06)
  - l. 15728: 22.22 Sections 0 and 1 applied; "§" throughout; Sections 2 and 3 drafted (the user, 2026-10-06)
  - l. 15780: 22.23 Sections 2 and 3 applied; Sections 4 to 6 drafted (the user, 2026-10-07)
  - l. 15853: 22.24 The wording of LP4-42; the reading of "the band" confirmed (the user, 2026-10-07)
  - l. 15869: 22.25 Sections 4 to 6 applied; the language pass complete; the word-allocation table drafted (the user, 2026-10-07)
  - l. 15929: 22.26 The table applied; a list of contents that could be dropped (the user, 2026-10-07)
  - l. 16034: 22.27 The list saved as an open task; the user's argument on the number of atoms, and what the notebook shows (the user, 2026-10-07)
  - l. 16133: 22.28 The table to be reported; the argument, the user's judgement and the literature; drafts (the user, 2026-10-07)
  - l. 16248: 22.29 A sentence of the agent's report explained; one ground withdrawn; the last part of Draft B redrafted (the user, 2026-10-07)
  - l. 16286: 22.30 The form of *some* in Degen et al. (2015); the partitive and the proper part (the user, 2026-10-07)
  - l. 16335: 22.31 The four works on the partitive read; the addition to §1.3.2 drafted (the user, 2026-10-07)
  - l. 16410: 22.32 Three rulings; Marty's argument against Barker; the thesis statement and §6.7 drafted (the user, 2026-10-07)
  - l. 16485: 22.33 Q231 redrafted; Barker's entailment stated; what "competition" means at the two levels (the user, 2026-10-07)
  - l. 16579: 22.34 The two marked negations are of different kinds; stress and the exhaustive reading of the bare *some* (the user, 2026-10-07)
  - l. 16651: 22.35 The difference between the two negations restated; the user's argument from affirmability (the user, 2026-10-07)
  - l. 16721: 22.36 The user's replies on "entails"; the premise between steps 2 and 3 clarified (the user, 2026-10-07)
  - l. 16792: 22.37 The direction between exhaustivity and the affirmability of the negated alternative (the user, 2026-10-07)
  - l. 16845: 22.38 The table confirmed; the argument is to enter the paper; affirmability per Vickers; placement and a draft (the user, 2026-10-07)
  - l. 16913: 22.39 Affirmability of an entry and of the kernel of the entry (the user, 2026-10-07)
  - l. 16959: 22.40 An overview of what this round would add; the partitive studies read through affirmability (the user, 2026-10-07)
  - l. 17040: 22.41 The third consequence of §22.40 in the user's wording (the user, 2026-10-07)
  - l. 17064: 22.42 What the problem with the second condition of Goodman and Stuhlmüller is (the user, 2026-10-07)
  - l. 17132: 22.43 The two readings of "the letters"; Q246 answered (the user, 2026-10-07)
  - l. 17196: 22.44 Three corrections: exhaustivity and affirmability are equivalent; both are defined within the domain; access is not divided (the user, 2026-10-07)
  - l. 17239: 22.45 The explanation in five steps: two maximal individuals, two scales, blind exhaustification (the user, 2026-10-07)
  - l. 17311: 22.46 The computation confirmed; the result of Goodman and Stuhlmüller's Experiment 1 restated (the user, 2026-10-07)
  - l. 17337: 22.47 A declared ignorance may override the affirmability that the partitive gives (the user, 2026-10-07)
  - l. 17381: 22.48 Scale B and the response format; what a listener without exhaustification favours; declarations of existence and of property (the user, 2026-10-07)
  - l. 17437: 22.49 The passage on the experiment with the letters is kept outside the paper (the user, 2026-10-07)
  - l. 17462: 22.50 A language pass on the drafted additions (the user, 2026-10-08)
  - l. 17609: 22.51 The user's revisions to additions 2, 4 and 5 (the user, 2026-10-09)
  - l. 17735: 22.52 The sentence on the two readings deleted; the ground of "arguably" as a footnote (the user, 2026-10-09)
  - l. 17784: 22.53 The word to apply; what is applied and what is held (the user, 2026-10-09)
  - l. 17836: 22.54 Open task EP-T2: the notebook block for the least number of atoms, specified (the user, 2026-10-09)
  - l. 17905: 22.55 Open task EP-T2 closed: the run, and the additions applied after the run (2026-10-09)
  - l. 17966: 22.56 Rulings on the bullet of §6.6; the works needed; the second ground explained (the user, 2026-10-09)
  - l. 18045: 22.57 The input is text: stress is not known to the present architecture (the user, 2026-10-09)
  - l. 18095: 22.58 The drafts approved; the three works supplied and read; the last additions applied (the user, 2026-10-09)
  - l. 18165: 22.59 The outline as a PDF for a progress report (the user, 2026-10-09)

*Full original:* `git show 422ce72:"thesis_outline/revision 2.md"`

---

<a id="r27" name="r27"></a>

## 27. Revision 3: the relay does not make the update of θ_u local

*Was* `thesis_outline/revision 3.md`

**Opened** 2026-09-29 15:31 · **Closed** 2026-09-29 20:54 · 12 commits

**Settled** R3-1–R3-10; R3-T1–R3-T9 (applied in round S5, §26); U2 and U3 examined

**Opened by**

> Start a new revision3.md for this new finding on relay. We wouldn't want to hide anything. List
> what we currently know in it and we will figure out a plan from there.

#### 1. The finding and its outcome

An external review of Section 3 (revision 2 §15, point S3R7) noted that the relay's learning rule pools
products across K relay–error pairs. Checked against Appendix B's own criterion, the problem was more
serious than the review stated: the relay does not make the update of θ_u local. The record listed
every place the contrary claim appeared (§4), what the finding implies for the commitment to locality
(§5) and the options (§6), without a plan until the user ruled.

- **R3-1.** The departure is stated as it is.
- **R3-2.** The relay is retired: `appendix_E.ipynb` moved to `archive/`, with a README.
- **R3-3.** θ_u is the gain of the one projection as a whole, applied at the utility unit after
  pooling, a commitment that extends Bogacz's synaptic statement of local plasticity.
- **R3-4.** Sections 0–3 and the notebook changed in one pass (commits 1eb0212, 6554e93, 6ca4a7a);
  Sections 4–6 listed as tasks R3-T1–R3-T5, applied in round S5.
- **R3-6, R3-7.** U2 (weight transport) and U3 (literature on a gain shared across a projection)
  examined; the literature goes into the footnote `[^sharedgain]`.
- **R3-8, R3-9, R3-10.** Notes for the Section 5 round: m = 1 for the whole architecture, so μ_u
  becomes one real value; tilt and width restated as patterns across the alternatives levels'
  log-odds units; a new open item on how one utility column serves several domains (R3-T9).

#### 2. The decisions, verbatim

| # | Date | Decision |
|---|---|---|
| R3-1 | 2026-09-29 | Option (i), §6.2: the departure is stated as it is. The user: "We want to state the departure as is." |
| R3-2 | 2026-09-29 | Q-R3-1: the relay is retired. `appendix_E.ipynb` moves to `archive/`, outside the paper's materials, with a README saying why. The user: "The relay should be retired. Move it to an archive folder outside the paper's materials. Then plan what should be changed in main.ipynb and in the outline." **Applied** (`git mv`; `archive/README.md`) |
| R3-3 | 2026-09-29 | Q-R3-2: the commitment of §10.0 is accepted: \(\theta_u\) is the gain of the one projection as a whole, applied at the utility unit after pooling, a commitment that extends Bogacz's synaptic statement of local plasticity |
| R3-4 | 2026-09-29 | The user: "Now apply all changes to relevant places in section 1-3. Any changes that are to be made to sections 4-6 should be listed as pending tasks and applied when we move on to those sections." Applied (§11); Sections 4–6 listed as tasks R3-T1 to R3-T5 |
| R3-5 | 2026-09-29 | Q-R3-3: yes. Conclusion 5 leads with removing the locality departure, the complexity saving second. R3-T4 is now specified as O12 and waits for the Section 6 round |
| R3-6 | 2026-09-29 | The user: "Examine U2 and U3." (§12) |
| R3-7 | 2026-09-29 | Q-R3-5 and Q-R3-6: both approved. The user: "both approved. The literature on gain shared across units is worth mentioning in a footnote." U3-1 and U3-2's outline text therefore go into one footnote, `[^sharedgain]`, rather than inline. Applied (§12.5); R3-T6 recorded for Section 5 |
| R3-8 | 2026-09-29 | The user: "record it as a note for the section 5.1 round. We want to present this conjecture to the reader so that the prior discussion on tilt and width don't end abruptly. Also we would want to clarify whether mu_u, the terminating prior, would become a single real value once there is an alternative level and m=1." Recorded as R3-T7 and R3-T8 (§11.1); nothing applied |
| R3-9 | 2026-09-29 | Q-5.1-a answered (a): \(m=1\) for the whole architecture. The user: "I thought we meant m=1 for the whole architecture. If m=1 per level, then the S level would also get its own. That doesn't sound right." R3-T8 settled; R3-T7 restated (§11.4) |
| R3-10 | 2026-09-29 | The user: "record the new open item as task for section 5's turn." Recorded as R3-T9 (§11.1) |

#### 3. Section map of the original

- l. 7: 0. The user's instruction (verbatim, 2026-09-29)
- l. 14: 1. How the finding arose
- l. 27: 2. The finding
  - l. 29: 2.1 The equations involved
  - l. 48: 2.2 Why the relay does not make Eq. (E4) local
  - l. 77: 2.3 Where appendix_E's argument went wrong
- l. 97: 3. What stands
- l. 116: 4. What is now incorrect: every place the claim appears
  - l. 118: 4.1 `appendix_E.ipynb`
  - l. 146: 4.2 `main.ipynb`
  - l. 161: 4.3 `thesis_outline/integrated_outline.md` (at c02c905)
  - l. 177: 4.4 Agent records
- l. 189: 5. What the finding implies for the commitment to locality
- l. 206: 6. Options known so far (not a plan)
  - l. 208: 6.1 Conditional wording, withdrawn
  - l. 214: 6.2 (i) State the departure
  - l. 223: 6.3 (ii) A gain per column
  - l. 247: 6.4 (iii) \(m=1\) per level through the alternatives level
  - l. 253: 6.5 Mechanisms outside the construction
- l. 259: 7. Open questions, not yet checked
- l. 286: 8. Decisions
- l. 301: 9. Is there any reason to keep the relay? (the user's question, 2026-09-29)
  - l. 337: Questions
- l. 343: 10. Plan of changes (specified 2026-09-29; nothing applied)
  - l. 352: 10.0 U1 first: where the gain sits
  - l. 376: 10.1 `main.ipynb` (markdown, plus comments in one code cell; not re-executed)
  - l. 454: 10.2 `thesis_outline/integrated_outline.md`
  - l. 536: 10.3 Agent records (housekeeping, same pass)
  - l. 554: 10.4 Order
  - l. 565: 10.5 Questions
- l. 575: 11. Application log (2026-09-29)
  - l. 633: 11.1 Pending tasks for Sections 4–6 (to be applied in those rounds)
  - l. 667: 11.2 Still open
- l. 675: 12. U2 and U3 examined (2026-09-29, the user's instruction, R3-6)
  - l. 680: 12.1 U2: weight transport
  - l. 750: 12.2 U3: literature on a gain shared across a projection
  - l. 811: 12.3 Proposals (specified; nothing applied)
  - l. 828: 12.4 Questions
  - l. 835: 12.5 Application (2026-09-29, R3-7)
  - l. 867: 11.3 Notes for the Section 5.1 round (recorded 2026-09-29, R3-8)
  - l. 961: 11.4 After R3-9: \(m=1\) for the whole architecture (2026-09-29)

*Full original:* `git show b5f2c81:"thesis_outline/revision 3.md"`

---

<a id="r28" name="r28"></a>

## 28. Rendering the integrated outline into paragraphs: draft 1

*Was* `thesis_outline/render_paragraphs.md`

**Opened** 2026-10-29 (the record's own date; first commit 2026-11-01 15:25) · **Closed** 2026-11-01
22:03 · 7 commits

**Settled** rendering decisions D1–D17; findings F1–F20; batches R0–R18; minor corrections MC1–MC112
(logged in the original)

**Opened by**

> Compile the intergrated_outline.md bullet-points into paragraphs-style and put your result in a draft1.md. Refer to the composition guide.md and to Bogacz.md for writing/composition style. Be careful when you add a connecting-claim that was not in the bulletpoints. Document your work progress in a render_paragraphs.md. In this md, you can flag things/decisions that you are uncertain about to the user. You can also flag things in the bullet-points that you find problematic. You can fix the problems in the draft if you think they are minor and does not require the user' ruling; document any of these changes in render_paragraphs.md; remember do not change the integrated_outline.md file.
>
> To start, plan your rendering process in the render_paragraphs.md and include checkpoints and tasks for alignment inspection. This is a multi-step workflow because of hourly token limit, so you will want to plan your work as such.

#### 1. Outcome

`thesis_outline/draft1.md` was written from `integrated_outline.md` in inspected batches, R1–R15
(§§0–6.7 and the reference list), with an alignment check (R16), an editing pass (R17) and a pass on
flow and demonstratives (R18), all on 2026-10-29 to 2026-11-01. The outline was read-only throughout
and kept its hash. Every added connecting claim went through a ledger (J1 onward); every minor
correction was logged (MC1–MC112); questions went to the user as findings.

- **R16 and R16a.** The alignment check restored eleven passages of the outline that the draft
  lacked; the user reverted all eleven as intended omissions. Later work must not restore them.
- **R17.** 49 targeted edits for register, flow and defensive writing; 47,379 → 46,881 words.
- **R18.** 62 paragraph merges kept, about 260 demonstratives changed to *this* or *these*, with
  *that* and *those* for a distant antecedent.

The record was kept outside `agent/` at the user's request; it is folded in here at the user's
instruction of 2026-12-03. Draft 1 was shortened into draft 2 from 2026-11-30 (§29).

#### 2. Rendering decisions

- **D1.** Preserve the argument before optimizing length
- **D2.** Preserve section numbering and argumentative order
- **D3.** Give each paragraph an argumentative purpose
- **D4.** Follow Bogacz's explanatory method without importing content
- **D5.** Keep editorial decisions separate from scientific decisions
- **D6.** Preserve the project's naming and claim conventions
- **D7.** Phenomena and generalization, not ranked demonstrations (user, R1a; terminology corrected by user, R1b)
- **D8.** Develop the problem before giving the answer; connect paragraphs by their reasoning (user, R1a)
- **D9.** Word choice carries theoretical scope (user, R1b)
- **D10.** Introduce locality generally; state the implementation boundary as work still needed (user, R1b)
- **D11.** Calibrate a qualification to the inference it actually limits (user, R1b)
- **D12.** Scope limitations to the specified architecture (user, R1c)
- **D13.** Equation convention
- **D14.** selective connectors and academic voice
- **D15.** findings before methods and explicit attribution
- **D16.** explicit referents and developed qualifications (user, R7a)
- **D17.** Qualifications need an explicit role (user, R9a)

#### 3. Findings and questions

- **F1.** Length versus coverage
- **F2.** Status of Marr's distinction (§0)
- **F3.** Global locality wording (§§0, 3.1, 3.4, 6.7)
- **F4.** Bounded-scale motivation (§3.2)
- **F5.** Small-domain evidence and the partitive (§§1.1, 6.6)
- **F6.** Cost inference
- **F7.** inherited argumentative connection, retained for review
- **F8.** inherited scope of “not yet … checked quantitatively”
- **F9.** source pointer repaired
- **F10.** Vickers's negation and the scope of the comparison
- **F11.** Full inference equivariance remains unestablished
- **F12.** Boundary width and endpoint affirmability require further specification
- **F13.** Endpoint convention for the empty solution (§5.2.3)
- **F14.** Constituent alternatives and complementation (§5.2.3)
- **F15.** Maximality and the lawyers example
- **F16.** Interior cut and consistent strengthening
- **F17.** Empty output and the symmetry problem
- **F18.** Label of the second reading (§5.2.3), awaiting the user's ruling
- **F19.** The form \([\theta_A,\theta_L]\) has two uses in the outline, for R13
- **F20.** Meaning of all at an interior cut (flagged; interpretation unchanged)

#### 4. Batches

- R0, initial planning
- R1, introduction rendered and inspected
- R1a, revision following composition feedback
- R1b, terminology, locality and explanatory significance
- R1c, scope of the semantic–pragmatic question
- R2, phenomena, scalar implicature and the probabilistic baseline
- R3 opened; equation labels and §§1.4–1.6
- R4 opened, scales, adjective evidence and borderline cases
- R5: predictive-coding background, §§2.1–2.5
- R6: proposed architecture, §§3.0–3.3
- R7: dynamics, utility basis, read-outs and RSA comparison
- R7a: academic prose and caveat review of §§2–3
- R8: evaluation opening and §§4.1.0–4.1.3
- R9: §§4.1.4–4.1.7
- R9a: §4.1 flow and connector review
- R9b: concise absolute-zero condition
- R10: §4.2 opening and §§4.2.0–4.2.6
- R10a: §4.2 defensive writing and connector review
- R11: §§5.0–5.1
- R11a: user rulings on F11/F12
- R11b: section 5 prose review
- R12: §5.2 opening and §§5.2.1–5.2.7
- R12a: user ruling on F13
- R12b: user ruling on F18
- R13: review of intervening changes and §§5.3–5.4
- R13a: whole-section review of §5
- R14: discussion §§6.1–6.4
- R14a: six user rulings on §5
- R14b: user rulings on F14, F16 and F17
- R14c: §5.4 requirements and the comparison class of Conjecture I
- R15: §§6.5–6.7, the multidim footnote and the reference list
- R15a: secondary citations
- R15b: §0 against §6.7, and secondary citations
- R16: full-draft alignment check against the outline
- R16a: restorations undone
- R17: editing pass of the full draft
- R18: Flow and demonstratives (2026-11-01)

*Full original:* `git show 3f9bdae:thesis_outline/render_paragraphs.md`

---

<a id="r29" name="r29"></a>

## 29. Draft 2, its figures, and the rebuilt Xiang et al. item file

*Was* `agent/2026-12-01-draft2-and-figures.md`

**Opened** 2026-11-30 (worked in a cloud session; first commit 2026-12-01 18:36) · **Closed**
2026-12-02 12:15 · 10 commits

**Settled** F1–F5; items 1–10

**Opened by**

> I want to shorten my section 1 and 2. Refer to the papers on nature for how they present background
> literature and suggest how I can trim down sections 1 and 2.

#### 1. What was done

- **Draft 2.** §§1–2 shortened (§1 7,821 → 3,925 words; §2 3,842 → 1,982), the removed derivations
  moved to the notebook (Appendix D §6, Eqs. D8–D9); two edit passes; the appendix acronym renamed
  *nbax*.
- **Figures.** `figures/` holds one plotting module per figure, reading `main.ipynb`'s own
  definitions; four tables replaced by figures; captions in `build_tex.py`.
- **Build.** `thesis_outline/latex/build_tex.py` builds `draft2.tex` and `.pdf`; from 2026-12-02 with
  Tectonic (no XeLaTeX on the machine) and STIX Two Math; author "Sicong Gu".
- **The calligraphic F.** Replaced by Bogacz's plain F in draft 2 and in `main.ipynb`'s markdown,
  except the two minimized free energies F(q) of Text cell 2.

#### 2. Findings

- **F1.** `curved_greenline` was a join artefact (Experiments 2 and 3 spell it with a hyphen), not an
  absence of responses. The item file was rebuilt (audit `2026-12-01-xiang-rebuild`, checkpoint
  `abba4cc`): scored rows 155/115 → 160/120; minimum class R² 0.456 → 0.442; located fits n = 16,
  Λ = 7.19 and n = 4, Λ = 21.55; one sign flip (model − data, minimum artefacts, +0.03 → −0.02). The
  prose sites were reviewed and applied (§30).
- **F2.** The item file can be re-derived from the OSF node; the rebuild script was added with an
  output path that cannot overwrite the shipped file.
- **F3, F4.** The notebook's own figures plot densities in s and two of them sit at Λ = 8; the paper's
  figures plot over ζ.
- **F5.** Draft 2 §1.5 stated RSA's limit condition loosely; it now says that exclusion of the
  all-state requires that *some* not be an optimal utterance there, matching Appendix D §6.

*Full original:* `git show 169cdce:agent/2026-12-01-draft2-and-figures.md`

---

<a id="r30" name="r30"></a>

## 30. The prose sites of the rebuilt item file

*Was* `agent/2026-12-02-f1-prose-review.md`

**Opened** 2026-12-02 00:09 · **Closed** 2026-12-02 00:26 · 2 commits

**Settled** A1–A7; Part B

**Opened by** task (e) of item 8 of §29: list the prose sites the F1 rebuild changes, for the user's
rulings before any rewrite.

Part A listed seven sites needing a ruling, among them the sign flip of §29 F1, the claim that the
large-gain limit leaves R² unchanged "in the third decimal" (false after the rebuild, so replaced by
"by more than 0.001"), and A5, the print of Code Cell F. Part B listed the number-for-number
substitutions in draft 2 and in Appendix F; Part C the sites checked and unchanged. The user: "Accept
all, do A5". Applied in `57bfc66` (Appendix F and Code Cell F) and `b3c55b8` (45 edits to draft 2).

*Full original:* `git show 39f42fa:agent/2026-12-02-f1-prose-review.md`

---

<a id="r31" name="r31"></a>

## 31. The colon review of draft 2

*Was* `agent/2026-12-02-colon-review.md`

**Opened** 2026-12-02 00:55 · **Closed** 2026-12-02 00:55 · 1 commit

**Settled** Parts A, B and C

**Opened by**

> before you rebuild the pdf, take a look at all the colons in the draft. I have made some edits in
> places where a colon was but shouldn't have been. In particular, these are occurences where a logical
> connection would present the reasoning in a clearer way, or that the content before and after the
> colon is repetitive and should be combined into one phrase. Review all colon usages starting from
> section 1.3 using the principle above specified

From §1.3 to the end of §6, 153 prose colons: 99 replaced by an explicit connection or a merged phrase
(Part A); 44 lead clauses rewritten after the user's second instruction, "there are usually better ways
to achieve this end than using a colon lazily" (Part B); 10 kept, before displays, tables and one
example sentence (Part C). The user: "Apply A and B". Applied in `2a3574d`, with six wordings that
differ from the proposals, each listed in the original.

*Full original:* `git show 2a3574d:agent/2026-12-02-colon-review.md`

---

<a id="r32" name="r32"></a>

## 32. The 6,000-word short version: the plan

*Was* `agent/2026-12-02-submission-plan.md`

**Opened** 2026-12-02 13:00 · **Closed** 2026-12-02 13:00 · 1 commit

**Settled** the short version's sections, budgets and contents; the five additions

**Opened by**

> now we need to prepare a 6000 words version for submission. We could select sections to be read.
> Alternatively, we can just compile a new doc. What do you think

The plan: a new document, `thesis_outline/short_version.md`, condensed from draft 2, not a selection
of its sections; seven sections with budgets; for each, what is kept and what is left out. The user
kept both evaluations and the conjectures, and ruled that captions, equations and footnotes do not
count. Five additions followed ("Add all five"): the locality of inference, the timescale bound and
the cost of the asymptote, the parity argument for two utility columns, RSA against the architecture
on *some*, and two robustness results for the adjective comparison.

Later work on the short version, after the record's last commit (all 2026-12-02 and 2026-12-03): the
network figure in Bogacz's convention (also draft 2's Fig. 2); 13 of draft 2's 22 footnotes; "absolute
adjectives" for the class; APA 7 citations; the submission PDF with title page, acknowledgement, linked
contents page and contribution statement; a body of 5,999 words. Draft 2 took the corrections that
apply to it. What the short version keeps and leaves out is reported for the supervisor in
`thesis_outline/latex/short_version_abridgements.md`.

*Full original:* `git show f45fd06:agent/2026-12-02-submission-plan.md`

---

<a id="r33" name="r33"></a>

## 33. The registers, the notebooks and the outline outside the change records, 13–23 September

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-09-13 10:40 · **Closed** 2026-09-23 12:52 · 19 commits · Claude Opus 5

**Settled** registers D and E; D10; D12; A19 demoted; I3 revised; C5, C6 findings

**Opened by** No working record was opened. The instructions are those the commit messages record: "user request" in most; the user's decision on D10 (2026-09-13) and on the stopping tolerance (2026-09-21, H12–H18); "commit and push repo in current form" (`ad89bd8`); and "fix C5a" (`c6edc02`).

#### 1. What was done

- **Registers D and E.** The Bogacz audit (register D, D1–D11) and the quantity-trace audit (register E) were run and entered in `decisions.md`, with their scripts and output in `audits/2026-09-13/` (`e02e95d`).
- **D10.** Appendix A states that each term of Eq. (A4) is local and that the sum is not (`894bda6`, `a7677d8`). Two further commits repaired a tab that a substitution had written into θ_L and a pointer to the wrong paragraph (`1d3db10`, `fe8a2ab`).
- **The stopping tolerance.** The tolerance is keyed to λ_max(H), and Part A checks in units of it (I3 revised; `a5fc262`). A19 was demoted to a direction, and D12 records that the keying is an unsettled violation of locality (`3c038d9`).
- **Numbers without a printing source (C6).** Code Cells 3 and 4 now print seven of the eight numbers reported as unsourced; the eighth was a rounding and not a violation (`e437f64`). Three stale numbers in outline §4.3 were corrected (`9694ffc`).
- **References.** Nine [verify] markers were resolved against Crossref, two entries were corrected, and the MICrONS Consortium (2025) paper was added (`c13e7ba`).
- **Bookkeeping.** The background checklist was audited and ticked (`ee2afca`); a dangling open item and the word budget of §5.6 were corrected (`ecb7ae6`); `runnb.py` was tracked (`ad89bd8`); the backup snapshots of 2026-09-22 were filed (`d7670ac`); and the `decisions.md` half of a clarification on O14 and O10 was committed (`a4e6a21`).
- **Notebooks.** An edit pass against the composition guide and C5 (`b01bb34`); the entry C5a folded into C5 as a dated finding (`c6edc02`); nbformat 4.0 raised to 4.5, so that the files match the cell ids they carry (`c8f39d6`).
- **`agent.md` §4.3.** A message may claim an edit only after the edit has been read back (`acb722d`). On 2026-09-23 three commit messages described edits that an aborted script had never written.

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `e02e95d` | 2026-09-13 10:40 | decisions.md: run the Bogacz and quantity-trace audits (registers D, E) |
| `894bda6` | 2026-09-13 20:09 | D10: Appendix A states Eq. (A4) is not local; relay and alternatives level named |
| `a7677d8` | 2026-09-13 20:29 | D10: each term of Eq. (A4) local, the sum not; normalization sentence corrected |
| `1d3db10` | 2026-09-13 20:29 | Appendix A: fix a tab inserted into \theta_L; drop the repeated pointer |
| `fe8a2ab` | 2026-09-13 20:29 | Appendix A: point the normalization sentence at the right paragraph |
| `a4e6a21` | 2026-09-17 19:41 | decisions.md for the same clarification: O14's t/n correction and O10's dated finding |
| `a5fc262` | 2026-09-21 21:24 | infer: the stopping tolerance is k * lambda_max(H); Part A checks in units of it |
| `3c038d9` | 2026-09-22 11:08 | decisions: A19 demoted to a direction; D12 records the unsettled locality violation |
| `d7670ac` | 2026-09-22 14:39 | backups: the three 2026-09-22 snapshots, and which of them git already had |
| `e437f64` | 2026-09-22 15:08 | C6: the numbers Text cells 5 and 6 quoted with no cell behind them |
| `c13e7ba` | 2026-09-22 21:24 | References: all nine [verify] markers resolved against Crossref |
| `ee2afca` | 2026-09-22 21:28 | background checklist: all 13 items were already done; audited and ticked |
| `ad89bd8` | 2026-09-22 21:31 | Track runnb.py, the Sec. 5.1 runner, verbatim as agent.md documents it |
| `9694ffc` | 2026-09-22 21:35 | 4.3: three more I3 casualties, found by sweeping the outline |
| `ecb7ae6` | 2026-09-22 21:36 | Readiness pass: a dangling open item, and 5.6's budget I had underset |
| `b01bb34` | 2026-09-22 23:58 | notebooks: an edit pass against the composition guide and C5 |
| `c6edc02` | 2026-09-23 00:02 | decisions: C5a was not a valid entry; folded into C5 as a dated finding |
| `c8f39d6` | 2026-09-23 10:42 | notebooks: nbformat 4.0 -> 4.5, so the files match the ids they carry |
| `acb722d` | 2026-09-23 12:52 | agent.md Sec. 4.3: verify the edits landed before claiming them in a message |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r34" name="r34"></a>

## 34. The grid half-width Z, 23 September

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-09-23 12:06 · **Closed** 2026-09-23 15:57 · 9 commits · Claude Opus 5

**Settled** E17; I6 filled; the criterion's form stands (user)

**Opened by** Another agent reported that widening the logit range from ±6 to ±8 overturns the results (`292cee5`). The later commits answer the user's requests and record two rulings of the user (`eb0b4db`: "no and no need").

#### 1. What was done

- **What controls the verdicts.** The controlling quantity is Z − θ_L, the width of the cell of *all* in log-odds, and not Z alone. E17 records the finding, I6 is filled, and the guard of outline §4.2 is widened (`292cee5`).
- **K and Z are of different kinds.** Text cell 3 §1 separates the node count K, an accuracy parameter, from the half-width Z, a stipulated truncation (`9f9986a`). The mechanism first given was wrong, and three of the edits had not landed. The correction: B is orthonormalized on [−Z, Z], so the projection and the peak of φ_S* move with Z, and the peak crosses θ_L between Z = 6.5 and Z = 7 (`9502d1c`, `88709e2`).
- **A withdrawn claim.** "Peak < θ_L" and the q conjunction agree in only 13 of 32 configurations, so §4.2 states the implication in one direction (`88709e2`). "Peak < θ_L" is the mode position criterion and is named as such (`cabae35`, `9f597cb`).
- **The gap of §4.5.** The gap of 20 cells between the two conjunctions moves with Z; the subset relation that §4.5 argues from holds at every Z (`0429569`).
- **Two rulings of the user.** The criterion's form stands, and Z needs no printed evidence (`eb0b4db`). Appendix A printed a ladder in Z later the same day (`85aede0`).
- **77 against 74.** The audit's count of 77 cells against the notebook's 74 is decision I5's zero band; the audit now applies the band (`7cbd83b`).

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `292cee5` | 2026-09-23 12:06 | The grid half-width: E17, I6 filled, and Sec. 4.2's guard widened |
| `9f9986a` | 2026-09-23 12:13 | Text cell 3 Sec. 1: the grid's two parameters are not of the same kind |
| `9502d1c` | 2026-09-23 12:17 | Correct 9f9986a: three edits never landed, and the mechanism was wrong |
| `88709e2` | 2026-09-23 12:26 | E17 and Sec. 4.2/5.5: the projection result, and a claim I had to withdraw |
| `cabae35` | 2026-09-23 12:38 | Name the peak properly, and stop Sec. 1 reaching for it |
| `9f597cb` | 2026-09-23 12:40 | Name it: "peak < theta_L" IS the mode position criterion |
| `0429569` | 2026-09-23 12:48 | Sec. 4.5's 20-cell gap moves with Z; the subset relation it argues from does not |
| `eb0b4db` | 2026-09-23 12:50 | Record two rulings: the criterion's form stands, and Z needs no printed evidence |
| `7cbd83b` | 2026-09-23 15:57 | Half-width audit: 77 against 74 is decision I5's zero band, nothing else |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r35" name="r35"></a>

## 35. Audits and notebook edits, 24–28 September

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-09-24 12:13 · **Closed** 2026-09-28 16:47 · 7 commits · Claude Opus 5.5

**Settled** I6 findings; C11 footnote; A18; revision 2 S3-9 to S3-11, CG7, F6

**Opened by** A question of the user on 2026-09-24 (the node count K), the decisions C11 and A18, and the rulings of revision 2 (§26) that each commit names.

#### 1. What was done

- **The node count K.** The four criteria at K = 101 to 1601, and down a coarsening ladder; recorded under I6, with nothing applied (`4aa4658`, `ad4c0ea`).
- **C11.** A footnote in background §1.4 keeps the authors' original usage (`6eabead`).
- **A18.** The evaluation's ensemble meets the pair stipulation for {*some*, *no*}, and *all* enters without its kernel (`4c97365`).
- **Revision 2.** The Voronoi condition as the stipulation of Appendix A, the free matrix unidentified in Appendix B, and the logit a stipulated coordinate (S3-9 to S3-11; `c3bef16`); the pointer rules of the composition guide's Entry 9 (CG7; `9718e60`); word recognition sits beneath y (F6; `f762753`).

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `4aa4658` | 2026-09-24 12:13 | Audit: the criteria at other node counts K |
| `ad4c0ea` | 2026-09-24 12:18 | Audit: the criteria down a coarsening K ladder |
| `6eabead` | 2026-09-24 21:08 | C11: footnote in background 1.4 keeping the authors' original usage |
| `4c97365` | 2026-09-24 21:42 | A18: the evaluation's ensemble meets the pair stipulation for {some, no}; all is stray |
| `c3bef16` | 2026-09-28 16:02 | main.ipynb, appendix_E.ipynb: Voronoi condition as the stipulation (App A), free matrix unidentified (App B), logit a stipulated coordinate (text cell 3 §1) |
| `9718e60` | 2026-09-28 16:47 | Composition guide: Entry 9 gains the § and nbtc / nb appdx. pointer rules |
| `f762753` | 2026-09-28 16:47 | main.ipynb: word recognition sits beneath y and would unclamp y, not phi_L (text cell 3 §4, §9.2; Appendix A) |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r36" name="r36"></a>

## 36. Revision 2's rulings applied in commits outside its record, 1–9 October

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-10-01 21:08 · **Closed** 2026-10-09 13:41 · 26 commits · Claude Opus 5.5

**Settled** the rulings of revision 2 that each commit names

**Opened by** The user's approvals, recorded in revision 2 (§26). Each commit names the ruling it applies. These commits applied the rulings to the outline and the notebook without touching `revision 2.md`, so §26 does not list them.

#### 1. What was done

- **Round S5.** The remaining applications to the outline and the notebook (R2-134; `007b52e`, `69c05d8`).
- **Word allocation.** Re-derived three times (R2-135, R2-136, R2-232; `363ac60`, `968452f`, `ecabec8`).
- **Citations.** 33 [verify] marks removed after verification, and every remaining mark then resolved in the user's copies or dropped (R2-137 to R2-146; `de3cffa` to `6673753`). No mark remained, and the list held 133 entries.
- **Experiment 2's individual responses.** The outline (R2-186; `82e8525`) and block F.15 (g) of the notebook (R2-217; `66f7f15`).
- **Rounds LC and MR.** Locality in §2.3 (R2-197; `fc88eee`); local computation as the generating constraint in Section 0 and §6.7 (R2-205; `6af6efa`).
- **Round EP.** Drops in Section 4 (R2-223; `7a1ba46`); the language pass (R2-229, R2-231; `30d9945`, `2a2091e`); the additions on affirmability and on the least number of atoms, with the table that Code Cell A prints (`180d519`, `dacc7c3`, `49e7218`, `d777fce`).

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `007b52e` | 2026-10-01 21:08 | outline §0, §3.4: S5-10, S5-37 and the thesis's half of S4-e applied (R2-134) |
| `69c05d8` | 2026-10-01 21:24 | main.ipynb: prose aligned with the paper's Sections 5-6; conjectures are pointers to the paper (R2-134; S5-32, S5-34, S5-37) |
| `363ac60` | 2026-10-01 21:26 | outline: indicative word allocation re-derived, one row per section (R2-135) |
| `968452f` | 2026-10-01 21:30 | outline: word allocation re-derived at 20,000 words; §0 declares nb appdx. with the file's name (R2-136) |
| `de3cffa` | 2026-10-01 21:47 | outline: 31 cited works verified against their records and their own text; 33 [verify] marks removed, 31 reference entries added (R2-137) |
| `2c3f423` | 2026-10-01 22:35 | outline §1.4: Kratzer (1981) and Spohn (1988) verified in the user's copies (R2-138) |
| `fe62a2f` | 2026-10-01 22:41 | outline §1.4: Q112 and Q113 applied (R2-139): Yalcin (2012), 'Bayesian expressivism', cited with pages for context probabilism; Lassiter (2017) dropped; the locality footnote cites Rizzi (2001, p. 89) |
| `247d784` | 2026-10-01 23:17 | outline §§1.3, 2.5: Franke et al. (2016) dropped (R2-140) |
| `14efbb9` | 2026-10-01 23:32 | outline: Bott & Noveck (2004) and Hirschberg (1985, p. 125) verified in the user's copies; Bruineberg et al. (2022) dropped (R2-141) |
| `3835a5a` | 2026-10-01 23:50 | outline: Tomlinson et al. (2013), Anderson (1978, p. 263), Popper (1959/2002, p. 18) and Lakatos (1970) verified in the user's copies; Krantz et al. (1971) dropped (R2-142) |
| `6f3834b` | 2026-10-02 09:50 | outline §5.2.4 footnote: Chomsky (2008), Fodor (1983), Simon (1962) and Pearl (1988) verified with pages; Berwick & Weinberg (1984) cited as reported by Smith (1986) (R2-143) |
| `3836c6e` | 2026-10-02 10:12 | outline §§2.1-2.3: Amari & Nagaoka (1993/2000, p. vii), Amari (2016, p. vi) and Gershman (2019) verified in the user's copies; Doya et al. (2007) cited as reported by Wimmer (2022, p. 163) (R2-144) |
| `1e0dcd7` | 2026-10-02 10:18 | outline §1.4: Stalnaker verified in the 1999 reprint (1978/1999, p. 84) (R2-145) |
| `6673753` | 2026-10-02 10:21 | outline §§2.1, 2.5: Q115 and Q116 applied (R2-146); no [verify] mark remains |
| `82e8525` | 2026-10-04 18:19 | outline §§4.2.1, 4.2.6, 5.1.5, 5.2.5, 5.3.2: Experiment 2's individual responses; the 23 participants who mark only the top image; the antonym gap qualified (OT1-5 to OT1-9; R2-186) |
| `fc88eee` | 2026-10-05 21:20 | outline §2.3: locality in three sub-subsections, the notions, their forms, and weight sharing; §3.4 names the form of the m=2 departure and points to the conjectures of Section 5; §2.4, footnote sharedgain, §5.2.4 and the reference list adjusted (LC-1 to LC-8, version 3; R2-197) |
| `6af6efa` | 2026-10-05 22:22 | outline Section 0 and §6.7: local computation named as the generating constraint; the relation of the results to RSA restated; the term "algorithmic-level peculiarity" redefined without a causal claim (MR-1 to MR-6; R2-205) |
| `66f7f15` | 2026-10-06 21:00 | main.ipynb block F.15 (g) and Appendix F §11: Experiment 2's antonym pairs read cut by cut, with and without the participants who mark only the top image; decision B17 extended (R2-217) |
| `7a1ba46` | 2026-10-06 21:41 | outline Section 4: figures and derivations that the notebook holds dropped, with a pointer to the notebook at each drop (group D, stage 2; R2-223) |
| `30d9945` | 2026-10-07 11:13 | Outline: the language pass applied to Sections 2 and 3 (R2-229) |
| `2a2091e` | 2026-10-07 11:43 | Outline: the language pass applied to Sections 4 to 6 (R2-231) |
| `ecabec8` | 2026-10-07 12:01 | Outline: the word-allocation table re-derived for the outline as it stands (R2-232) |
| `180d519` | 2026-10-09 09:30 | outline: the form of some in §1.1, the partitive of Degen et al. in §1.3.2, affirmability in §5.2.3 with three pointers and a footnote, three references; word table re-derived |
| `dacc7c3` | 2026-10-09 09:58 | main: Code Cell A prints the least n at which the mode position criterion is met; Appendix A states what the block prints |
| `49e7218` | 2026-10-09 09:59 | outline: the number of atoms in §4.1.7 with the table of the least n, in the thesis statement, in §3.3 and in §6.7 item 3; decision B19 and a finding under O10 recorded |
| `d777fce` | 2026-10-09 13:41 | outline: 'Stress and the input' in §5.2.3; 'A least number of atoms' in §6.6, with the sentence on all and both verified against Percus (2006), Sauerland (2008) and Heim (1991); four references |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r37" name="r37"></a>

## 37. Draft 1 compiled to LaTeX, 1 November

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-11-01 22:13 · **Closed** 2026-11-01 22:15 · 3 commits · Claude Opus 5.5

**Settled** draft1.tex and draft1.pdf

**Opened by** As the commit messages record: a LaTeX compilation of the completed draft "with the title ThisIsTitle, the date Nov 1st 2026 and the author Flora Gu"; an index page with hyperlinks to the sections; and draft 1 "added and pushed to GitHub".

#### 1. What was done

- **Compilation.** The converter of the progress report compiles `draft1.md` without deleting anything (`b82e1ba`).
- **Contents page.** A linked contents page, with 45 entries each checked against its page (`1c0c7c9`).
- **PDF.** The compiled PDF was added (`629f342`).

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `b82e1ba` | 2026-11-01 22:13 | paper: compile the completed draft to LaTeX |
| `1c0c7c9` | 2026-11-01 22:14 | paper: add a linked contents page to the compiled draft |
| `629f342` | 2026-11-01 22:15 | paper: add the compiled PDF of the draft |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r38" name="r38"></a>

## 38. Draft 2 from the cloud session, and in Obsidian, 1–2 December

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-12-01 18:36 · **Closed** 2026-12-02 13:53 · 10 commits · Claude Opus 5.5

**Settled** the figures; Draft 2's build; the Obsidian conventions

**Opened by** Record 29 holds the work of the cloud session. These are the commits that carried it, made in that session with Claude as their author, and the commits that followed it. The instructions, as the messages record them: "move editing of draft2 to Obsidian", the user's reports that the images did not render, and a sketch of the network in Bogacz's convention.

#### 1. What was done

- **From the cloud session (§29).** The plotting code and the rendered figures (`be574d0`); Draft 2 with its LaTeX build and PDF (`6be92ed`); the acronym *nbax* in the composition guide (`221465a`); the plane cache ignored (`059814c`).
- **Obsidian.** Mathematics written as `$...$` and `$$...$$` (`1ab0760`); `.obsidian/` ignored (`a13b75a`); an image under each figure marker, then Obsidian embeds (`e77a4aa`, `0f661cb`); `figures/out` linked into the vault, since Obsidian resolves only files inside the vault (`75c353d`). Each step left `draft2.tex` byte-identical.
- **The network figure.** Drawn in Bogacz's convention from the user's sketch, as Fig. 2 of Draft 2 (`689a417`).

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `be574d0` | 2026-12-01 18:36 | figures: plotting code and rendered figures for draft2 |
| `6be92ed` | 2026-12-01 18:36 | outline: draft2 with figures, LaTeX build and PDF |
| `221465a` | 2026-12-01 18:36 | agent: composition guide declares nbax for notebook appendices |
| `059814c` | 2026-12-01 18:38 | git: ignore the figures' generated plane cache |
| `75c353d` | 2026-12-01 21:34 | thesis_outline: link figures/out into the Obsidian vault so draft2's images render |
| `1ab0760` | 2026-12-02 02:07 | draft2: write math as $...$ and $$...$$ so the draft can be edited in Obsidian |
| `a13b75a` | 2026-12-02 02:09 | gitignore: exclude Obsidian's .obsidian/ vault settings |
| `e77a4aa` | 2026-12-02 02:09 | draft2: show each figure in Obsidian under its FIGURE marker |
| `0f661cb` | 2026-12-02 02:19 | draft2: use Obsidian embeds, after a blank line, for the figures |
| `689a417` | 2026-12-02 13:53 | draft2: add the network figure in Bogacz's convention as Fig. 2; renumber Figs. 2-10 |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r39" name="r39"></a>

## 39. The short version from the plan to the submission, 2–4 December

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-12-02 13:53 · **Closed** 2026-12-04 18:52 · 22 commits · Claude Opus 5.5

**Settled** the submission PDF; the body at 5,979 words

**Opened by** Record 32 holds the plan and summarizes the work of 2 and 3 December. The instructions of the later commits, as their messages record them: a submission PDF with a title page, the acknowledgement, a linked contents page and the contribution statement; a report for the supervisor; every relevant change carried into Draft 2; serial commas; and revisions of the introduction and of single sentences, several in the user's own wording.

#### 1. What was done

- **2–3 December.** The network figure as Fig. 2, with the user's edits to the introduction (`cc4f813`); the submission PDF, 13 of Draft 2's 22 footnotes, "absolute adjectives" and APA 7 citations (`ad572da`); Draft 2 takes the corrections (`c08ed6d`); the report for the supervisor on what the short version abridges (`b842e93`).
- **The introduction, 4 December.** Serial commas and the US letter build (`999ca1f`); the introduction revised in four steps (`763b14f`, `c2f5efb`, `be3d98f`, `7b2ff36`); the merge of `draft2-figures` into `main`, which keeps `main`'s text in §§4.3, 4.4 and 5.2 from pull request #2 (`74f0850`).
- **Section 6.** Expanded from 285 to 705 words within the limit; the count rule reproduces the earlier 5,479 exactly (`cc5d658`, `7beff20`, `926c156`).
- **Sentences and figures.** Single sentences in §§1.2, 2 and 3.2–3.4 (`27a08b4`, `df3f1e4`, `3e185e6`, `91d5207`, `0fece5f`, `c22ec30`); each figure beside the text that cites it (`e9316c8`); an edit pass of 33 edits, each listed in `agent/audits/2026-12-04-short-version-edit-pass/record.md` (`2962061`); the user's wording for the introduction's question (`3551fa9`). The body comes to 5,979 words.
- **Not listed.** The commits of Chuhan Stella Wang on 2026-12-04 (pull requests #2 and #3) carry no Claude trailer and are not uses of Claude.

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `cc4f813` | 2026-12-02 13:53 | short_version: add the network figure as Fig. 2; the user's edits to the introduction |
| `ad572da` | 2026-12-03 13:27 | short_version: build the submission PDF; footnotes, captions, APA citations, absolute adjectives |
| `c08ed6d` | 2026-12-03 13:27 | draft2: carry over the short version's corrections and the user's wording |
| `b842e93` | 2026-12-03 13:27 | short_version: report for the supervisor on what the short version abridges |
| `999ca1f` | 2026-12-04 16:47 | short version: Oxford commas; acknowledgement revised; US letter build |
| `763b14f` | 2026-12-04 16:48 | short version: introduce gradable adjectives plainly; RSA after Grice |
| `c2f5efb` | 2026-12-04 16:58 | short version: tighten the introduction's second and third paragraphs |
| `be3d98f` | 2026-12-04 17:03 | short version: point to §2 and §3.3 for the thesis's technical terms |
| `7b2ff36` | 2026-12-04 17:31 | short version: revise the introduction's first and last paragraphs |
| `74f0850` | 2026-12-04 18:03 | Merge branch 'draft2-figures' into main |
| `cc5d658` | 2026-12-04 18:11 | short_version: expand Section 6 within the word limit; update the abridgements |
| `7beff20` | 2026-12-04 18:13 | short_version_abridgements: add the PDF, rebuilt from the revised report |
| `926c156` | 2026-12-04 18:14 | short_version: rebuild the US letter PDF with the expanded Section 6 |
| `27a08b4` | 2026-12-04 18:17 | short_version: a transition into 1.2; Bogacz's example stated generally in 2 |
| `df3f1e4` | 2026-12-04 18:18 | short_version: state Bogacz's Gaussian caveat without light intensity |
| `3e185e6` | 2026-12-04 18:22 | short_version: split the sentence defining n in 3.2 |
| `91d5207` | 2026-12-04 18:24 | short_version: state which starts reach the learned gain in 3.4 |
| `0fece5f` | 2026-12-04 18:25 | short_version: delete the last sentence of 3.3 |
| `e9316c8` | 2026-12-04 18:35 | short_version: keep each figure beside the text that cites it |
| `c22ec30` | 2026-12-04 18:44 | short_version: define the kernel where 3.4 introduces it |
| `2962061` | 2026-12-04 18:51 | short_version: edit pass over the whole text |
| `3551fa9` | 2026-12-04 18:52 | short_version: the introduction asks what information each operation can access |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r40" name="r40"></a>

## 40. The repository prepared for the public, 3–5 December

*Reconstructed* on 2026-12-07 from the commit messages; no working record was kept.

**Opened** 2026-12-03 14:06 · **Closed** 2026-12-05 19:18 · 9 commits · Claude Opus 5.5

**Settled** README; MIT licence; agent/, archive/ and backups/ out of the public tree

**Opened by** As the commit messages record: the repository address in both drafts and the author's name "Sicong Flora Gu"; "a README for GitHub"; "an MIT licence"; and, in a cloud session whose commits have Claude as their author, the preparation for public release.

#### 1. What was done

- **3 December.** The repository address in both drafts, and the author's name (`410ad7f`); the user's stale PDF export of the supervisor report removed (`7f53338`); the README (`4036091`); the MIT licence (`234e91e`).
- **5 December, from a cloud session.** Local paths removed from eleven audit scripts and `.gitignore` extended (`caca943`, merged at `9e3bfa8`); `agent/` moved to `archive/agent/` and `archive/` ignored, which removed this file from the public tree (`3521f5d`); references to the files no longer public removed (`e1f42f5`); `backups/` moved into the archive (`40e6ee0`).

#### 2. Commits

| Commit | Time | Subject |
|---|---|---|
| `410ad7f` | 2026-12-03 14:06 | thesis: repository address in both drafts; author Sicong Flora Gu |
| `7f53338` | 2026-12-03 14:06 | thesis: remove the user's stale PDF export of the supervisor report |
| `4036091` | 2026-12-03 14:10 | README: describe the project, the paper, the notebook and how to reproduce them |
| `234e91e` | 2026-12-03 14:11 | LICENSE: release the repository's code and text under the MIT License |
| `caca943` | 2026-12-05 19:08 | Prepare for public release: drop local paths, extend .gitignore |
| `9e3bfa8` | 2026-12-05 19:12 | Merge remote-tracking branch 'origin/claude/prepare-public-release' |
| `3521f5d` | 2026-12-05 19:12 | Archive agent/ into archive/ and stop tracking archive/ |
| `e1f42f5` | 2026-12-05 19:17 | Remove references to files that are no longer public |
| `40e6ee0` | 2026-12-05 19:18 | Move backups/ into the untracked archive/ |

*Full original:* the commit messages, printed by `git show --stat <commit>` for each commit above.

---

<a id="r41" name="r41"></a>

## 41. The contribution statement, and this file made complete

**Opened** 2026-12-07 · **Closed** 2026-12-07 · the commit that adds this section · Claude Opus 5.5

**Settled** `CONTRIBUTING.md`; records 33–41; the model stated

**Opened by**

> I want to add a contribution statement for the repo. It should specify the the three contributors in
> the repo and what they each did. Hyperstella is my friend Chuhan Stella Wang; she is a fourth year
> undergraduate student at Columbia University. The contributions from each contributor should be clear
> from the git history. Compile a md that shows beside README on the github page.

and then

> you should state that all usages of Claude can be found in history.md in github history

> Add the records. Also, specify that the model is Claude Opus 5.5

> Link history only

#### 1. What was done

- **The contribution statement.** `CONTRIBUTING.md` at the root, which GitHub shows as a tab beside
  the README, under the label "Contributing". It names Sicong Flora Gu (`flor-g`), Chuhan Stella Wang
  (`hyperstella`) and Claude, with each contributor's commits as the git history of `main` shows them.
- **Records 33–40.** Reconstructed from the commit messages, so that every commit made with Claude
  falls under a record of this file. The ledger and the header gained the rows and the paragraphs
  that go with them.
- **Placement.** This file has stayed out of the public tree since `3521f5d`, and it stays out. On
  the user's ruling ("Link history only"), it is committed once at `agent/history.md`, on a branch
  from `main`, and removed by the next commit. That next commit adds `CONTRIBUTING.md`, which links to
  this file at the commit that added it.

#### 2. Findings

- **F1. The model.** Every commit made with Claude carries a `Co-Authored-By` trailer or has Claude as
  its author. 172 commits, from 2026-09-13 to `955aaf3` (2026-09-23 20:49), name Claude Opus 5; every
  later commit, from `ff79294` (2026-09-23 21:16), names Claude Opus 5.5. The one exception is the merge
  `9e3bfa8`, which carries no trailer.
- **F2. Commits outside records 1–32.** A commit falls under records 1–32 if one of these records names
  it by hash or if it touches a file that was folded into this file. On `main`, 103 of the 619 commits
  made with Claude met neither condition, and two more met the second only because their paths matched
  by name (`3521f5d`, which deleted this file, and `40e6ee0`). Records 33–40 list all 105.
- **F3. Commits without Claude.** Eight commits by Flo G carry no Claude trailer: `499918c` (the initial
  snapshot), `76df22e`, `69afe03`, `f1b3fcb`, `fb85ce2`, `a85247e`, `3b4644b` and the merge `46e8f0f`.
  The nine commits of Chuhan Stella Wang carry none either.

*Full original:* this section.
