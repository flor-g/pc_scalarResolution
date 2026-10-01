# S4 application: Section 4 round (working record)

Opened 2026-09-30. Standard: `agent/agent.md` §5.3. Folded into `agent/history.md` when it closes.

## 1. The user's instruction (verbatim)

> go ahead

This was given in reply to the agent's summary of the round's application: composition guide Entry 2c;
the Code Cell F sweep; the notebook renames; the outline's §3 terminology and §3.2 name; the outline's
§4; and the §§5–6 tasks carried.

## 2. What it rests on

`thesis_outline/revision 2.md` §16 (round S4), rulings R2-67 to R2-92. The main ones:
- S4-1 to S4-10 (§16.3), with Q42–Q50 answered in §16.5;
- §4.1's hypothesis (R2-70, R2-77) and Q52's check (R2-79);
- §4.2's hypothesis and the elicitation (R2-71, R2-80, R2-82, R2-85);
- the Appendix F sweep: S4-11 (§16.9), R2-83, R2-86, R2-87, R2-91, R2-92;
- the Z mechanism (R2-88).

## 3. Tasks, in order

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

## 4. Findings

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

