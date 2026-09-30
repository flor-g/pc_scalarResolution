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
- [ ] T4: Code Cell F. The n × Λ sweep on powers of two: n from 2^2 to 2^7 and Λ from 2^2 to 2^10 at
  Z = 6. Partition R1 with the prior uniform in s within cells. The fit is located between the
  plane's neighbouring points and reported apart from it, for the literal listener and the full
  network. Then execute `main.ipynb` and verify it (§5.1).
- [ ] T5: report the sweep's results to the user and stop (§5.4: headline numbers change).
- [ ] T6: nb appdx. F's markdown rewritten against T4's outputs; H1/H2 → Conjectures I and II
  (R2-78).
- [ ] T7: the outline's §4 (S4-a to S4-e, S4-1 to S4-14, T4-1 to T4-4, K19) and the §1.1 pointer.
- [ ] T8: `agent/decisions.md` (A20 superseded; dated findings); memory.
- [ ] T9: close, and fold into `agent/history.md`.

## 4. Findings

- **S4-F1 (T2).** §3.6 had the mode position criterion's direction reversed in words: "asks whether the peak lies in the cell of *all*", where the criterion is met when the mode lies outside it (nbtc 4, Part D: \(\zeta_{k^\ast}<\theta_L\)). Corrected in T2.
