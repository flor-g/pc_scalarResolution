# decisions.md

The record of architectural, evaluation, and implementation decisions for `main.ipynb` and
`appendix_E.ipynb`, with who made each and why. Procedures for adding to it are in `agent/agent.md` §3.

> **Seeded 2026-09-13 from earlier working records** (agent memory files and
> `agent/history.md` §3, abbreviated reach.md below), condensed. Equation numbers follow the 2026-09-09 numbering. Numbers
> quoted here are for orientation: verify against the executed notebook before citing one.
> Where the records do not say who made a decision, **Decided by** reads `not recorded`; the user
> may wish to fill these in. Registers D and E were audited on 2026-09-13; their verdicts are
> the agent's and have not been confirmed by the user.
>
> **Outline section numbers changed on 2026-09-24 (OR9).** References to `sections_3-6.md` below use
> the new numbers where they were rewritten: §4.x became §4.1.x, and §5.2's measurements against
> Xiang et al. (2022) became §4.2, §5.2 keeping the discussion. Dated findings that name the old
> §5.2 meant both halves; the mapping is in `thesis_outline/revisions.md` §16.
>
> **Outline §5 renumbered on 2026-09-24 (CX7).** A new §5.4, *Cost in the dynamics*, moved the old
> §5.4 (what an algorithmic account makes posable) to §5.5, §5.5 (Limits) to §5.6 and §5.6
> (Predictions) to §5.7. Live "Depends on it" lines use the new numbers; dated findings and the
> records keep the numbers of their day. The mapping is in `thesis_outline/revisions.md` §18.

## Entry template

```
### <ID>. <Title>
- Status: Settled | Open | Superseded by <ID>
- Decided by: user (date) | agent, confirmed by user (date) | agent, pending user confirmation | not recorded
- Decision:
- Theoretical reason:
- Implementational reason:
- Bogacz status: instance of Eq. (N) with <substitution> | instance under <restriction> | divergence, see D<n> | surrogate for <operation>
- Depends on it:
- Evidence:
- Findings added later: (dated, appended; never edit the decision itself)
```

IDs: **A** architecture, **B** evaluation, **C** conventions, **I** implementation, **O** open,
**D** Bogacz divergence register, **E** quantity trace register.

---

## A. Architecture

### A1. Three-level chain with φ_L clamped by the utterance
- Status: Settled
- Decided by: not recorded
- Decision: E_y ← φ_L ← φ_S ← φ_u ← 1 (Eq. 7). φ_L = Λχ_y is clamped (Eq. 6), so ε_y ≡ 0 (Eq. 8)
  and the y level takes no part in the dynamics. g_y is retained, defined in Appendix A.
- Theoretical reason: the map from lexical field to word form belongs to a word-recognition model
  that can be stacked beneath; unclamping φ_L later reopens the channel without changing anything
  below it.
- **2026-09-28, corrected (the user; `thesis_outline/revision 2.md` §14 F5, F6).** A word-recognition
  model maps an auditory input to word forms: it would be stacked beneath the **y** level and would
  unclamp **y**, not φ_L. g_y is this network's own map (Appendix A), not the word-recognition model's.
  The clamp on φ_L is a stipulation motivated by **the scope of this study**; the model's more general
  proposal is that, for predicates of unstable atomicity, θ_L is learned as the generative scalar of
  g_y, a conjecture this architecture does not demonstrate. Text cell 3 §4 item 1, §9.2 caveat 4 and
  Appendix A were corrected; the paper states the scope motivation (§3.3).
- Implementational reason: none recorded.
- Bogacz status: instance, φ_L playing the observed input of his Eq. (51); see D8.
- Depends on it: Eqs. (8), (11), (13); Appendix A's Eq. (A4) needs Eq. (11a)'s restored y term.

### A2. Lexical entries fixed by exclusion
- Status: Settled
- Decided by: not recorded
- Decision: each utterance carries an exclusion set E_y (Eq. 5), fixed by the entry alone, with no
  alternatives space.
- Theoretical reason: Appendix D (the asymmetry lies in the representation map).
- Implementational reason: none recorded.
- Bogacz status: no counterpart (input encoding).
- Depends on it: Eq. (6), the sign of g_L′, Appendix D.

### A3. ℓ₀ sits in g_L: g_L(φ_S) = ℓ₀ − φ_S
- Status: Settled
- Decided by: user accepted the relocation (2026-09-06); reasons extended by the user (2026-09-17)
- Decision: the base prior enters as the reference point of the lexical complement (Eq. 9), not in
  g_S. **It is a choice, not a consequence**, and the paper states it as a commitment
  (`thesis_outline/revisions.md` R18).
- Theoretical reason: four, the first recorded in 2026-09-06 and the rest on 2026-09-17.
  1. x ↦ ℓ₀ − x is the order-reversing affine involution on log-weights, the transport of set
     complement; g_L′ = −I, so ε_L reaches φ_S inhibitorily. Its fixed point ℓ₀/2 is a field the
     model settles on (Appendix D §3).
  2. **The user (a).** Putting ℓ₀ at g_S is messy node-wise and the architecture is less clean. In
     exact form: under g_L the entry and the prior meet as one error unit's activity,
     ε_L = φ_L − ℓ₀ + φ_S; under g_S they never meet, and ℓ₀ − φ_L is no unit's activity.
  3. **The user (b).** It is intuitive to hypothesize that the world prior and lexical strength have
     counteractive dynamics. This has empirical content: the two placements are distinguishable as
     soon as σ_L ≠ σ_S, the φ_S difference at a shared φ_u being exactly (σ_L − σ_S)ℓ₀/S.
  4. **Agent, from the measurement below.** Under g_L the literal listener ℓ₀ − φ_L is a fixed point
     of the network (σ_S → ∞); under g_S it is reachable at no σ. Text cell 4 Part C's baseline, and
     the sentence that it is not an external construction built to be beaten, depend on this.
- Implementational reason: none.
- Bogacz status: instance under restriction (ℓ₀ fixed), see D3.
- Depends on it: Eqs. (9), (11), (15), and **Eq. (16)'s coupling c_y = BᵀW(ℓ₀ − φ_L)**, which is the
  one quantity the placement changes; Appendix D; **Text cell 4 Part C's baseline** (reason 4);
  **the Λ = 512 result** — at Λ = 8 the anti-exhaustive shift for *some* is two to three orders of
  magnitude larger under g_S, and at Λ = 512 the conjunction holds under 3 of 5 priors here against
  2 of 5 there.
- Evidence: **`main.ipynb` Code Cell D, *Sec. 5: where ell_0 enters*, which prints them** (task U3,
  2026-09-17, commit 23bdf23; P-1 settled by the user 2026-09-17), so they are no longer class (e)
  under §3.3. The audit behind them, `agent/audits/2026-09-17-ell0-placement/` at commit b548e0a, is the
  derivation and is not what the prose cites.
- **Dated finding, 2026-09-17 (evidence only; A3 is confirmed, not reopened).** The alternative was
  measured rather than argued: `agent/audits/2026-09-17-ell0-placement/` runs variant B (g_L = −φ_S,
  g_S = ℓ₀ + θ_u Bφ_u) against the model, everything else held.
  - The placement changes exactly one quantity, the utility level's drive: c_y = BᵀW(ℓ₀ − φ_L) here
    against −BᵀW(ℓ₀ + φ_L) there. The two differ by exactly 2BᵀWℓ₀ (max 2.8e-14 over the three
    entries) and sum to −2BᵀWφ_L (1.1e-14), so **the entry enters both the same way and the whole
    difference is the sign the prior carries against it**. At σ_L = σ_S the two give the same φ_S
    given φ_u (1.8e-15); φ_u\* differs by 12.3997 at θ_u = 1, and φ_S\* by 3.9996.
  - **Under g_L the literal listener is a fixed point of the network** (φ_S\* → ℓ₀ − φ_L as
    σ_S → ∞, 2.7e-5 at σ_S = 1e6); **under g_S it is reachable at no σ** (σ_S → ∞ gives −φ_L,
    σ_L → ∞ gives ℓ₀ + θ_u Bφ_u). This is a third theoretical reason, and Text cell 4's Part C
    baseline sentence depends on it.
  - The two are distinguishable as soon as σ_L ≠ σ_S: the φ_S difference at a shared φ_u is exactly
    (σ_L − σ_S)ℓ₀/S (6.3063 predicted, 6.3063 measured at σ_L = 2). So a later precision-bearing
    phase tests the placement.
  - The evaluation depends on it: at Λ = 8 the anti-exhaustive shift for *some* is two to three
    orders of magnitude larger under g_S (+0.3405 against +0.0004 on Beta(1,3)), and at Λ = 512 the
    conjunction holds under 3 of 5 priors here against 2 of 5 there.
  - The user (2026-09-17) gave reasons (a) and (b) and decided that the paper states the placement
    as a commitment (`revisions.md` **R18**). **P-7 settled by the user the same day: amend.** The
    reasons and the widened dependency list are folded into the fields above (task U2, closed
    2026-09-17); this finding is kept as the evidence behind them.
  - Variant B's fields are a **counterfactual manipulation (C8)**, not a control: no setting of the
    model produces them. Any cell that prints them must label them so.

### A4. g_S = θ_u B φ_u with θ_u scalar and B fixed; B is a single projection
- Status: Settled
- **2026-09-29 (the user, Q-R3-2; revision 3 §10.0).** θ_u is the gain of the one projection as a whole, applied at the φ_u unit: output θ_uφ_u through b, input pooled through b into ⟨ε_S,b⟩ before the gain (the order of Eq. 19). The plastic quantity is a projection gain, not a synaptic weight; stated in appendix B as a commitment that extends Bogacz's synaptic statement. A free matrix "has no maximizer" rather than "is not identified" (revision 2, S3R11(d)).
- Decided by: user (2026-09-07, single projection); user (2026-09-11, θ_u stays scalar)
- Decision: forward weights u → S are θ_u B. B is the fixed spatial profile of one projection, not
  K·m synapses sharing a gain. θ_u is the only plastic parameter.
- Theoretical reason: with B a single projection, ⟨ε_S, b⟩ is one signal at one synapse and Eq. (20)
  is Hebbian at m = 1. A free matrix M is local (Bogacz Eq. 56) but unidentified: μ_u anchors one
  direction and M diverges in the other m − 1.
- Implementational reason: none.
- Bogacz status: divergence, see D1.
- Depends on it: Eqs. (10), (16), (19), (20), (B2); Appendix B Locality; Appendix E.
- Evidence: the unidentifiability of a free matrix is derived in Appendix B, *Locality* ("A free matrix is
  local, but not identified", added 2026-09-28, revision 2 S3-10; derivation only, no number). The
  measured divergence (|M μ^⊥| growing without bound) remains scratch-only.

### A5. μ_u ≠ 0 is a standing premise; μ_u = 1
- Status: Settled
- **2026-09-29 (the user, Q37, R2-60, R2-63).** The coupling condition ⟨μ_u,Σ_y c_y⟩ ≠ 0, and with it μ_u ≠ 0, is a stipulation of this implementation, not a requirement of the construction. Bogacz's Eq. (25) is defined at v_p = 0; only his linear example's finite optimum fails. Text cell 3 §3 item 5 and appendix B narrowed.
- Decided by: not recorded
- Decision: the terminating prior mean is nonzero by stipulation. The exact non-degeneracy condition
  is ⟨μ_u, Σ_y c_y⟩ ≠ 0 (Appendix B). The implementation takes μ_u = 1 ∈ ℝ^m.
- Theoretical reason: at μ_u = 0 the chain stops rather than terminates, and θ_u is unidentifiable
  through the scale degeneracy (θ_u, φ_u) → (cθ_u, φ_u/c).
- Implementational reason: the code raises on the exact condition.
- Bogacz status: instance; his Eq. (25) diverges identically at v_p = 0, an unstated premise there.
- Depends on it: A9, A10.
- Rejected, do not revisit: a hyperprior on θ_u; folding θ_u into B; deriving μ_u as an ensemble mean.
- **Finding, 2026-09-22 (Code Cell B, `degenerate_ray_report`): the ray is reachable without
  touching μ_u, and it is harmless.** c_y = BᵀW(ℓ₀ − φ_L,y) depends on ℓ₀ and, through φ_L,y, on
  θ_L, so the coupling moves with the base prior and with n at the stipulated μ_u = 1. Appendix B's
  −**40.9119** is the **default** prior's margin, not a bound: under *flat* at Λ = 8, n = 10 — a row
  **Code Cell 2 prints** — the coupling is **+0.0594**, and varying n alone carries it through zero
  between n = 10 and n = 11. The requirement as previously stated, being about μ_u's *orientation*,
  did not suggest that route. **Nothing is threatened**, and Appendix B now rests on the reason
  rather than on the margin: Eq. (B2)'s roots have the constant product −S/σ_u, so near the ray
  θ_u\* is merely large and about to change sign through infinity, while φ_S\* converges to **one**
  limit as |θ_u| → ∞ **from both signs** (the branches agree to 2.290e-06 at |θ_u| = 1e6, the gap
  falling like 1/|θ_u|). The readings therefore cross continuously: across the sign change both q
  readings for *some* move monotonically and neither criterion changes status. Exactly on the ray
  there is still no interior maximizer, and the constructor still refuses it — on float equality,
  which catches only the exact case, and that is now known to be enough.

- **Finding, 2026-09-22 (Appendix F, block F.9; `agent/audits/2026-09-22-theta-u-sign/`). Real elicited
  priors reach the ray.** The degenerate ray was known to be reachable by varying n at the
  stipulated μ_u (2026-09-22, Code Cell B). It is also reached by **data**: among Xiang et al.'s 96
  items, the minimum class under artifacts contains an item with ⟨μ_u, Σ_y c_y⟩ = 0.3364 and
  θ_u\* = +29123.3, and the maximum class under artifacts one at 0.2900 with |θ_u\*| = 966.7 at
  Λ = 8. **Harmless for the same reason as before** — φ_S\* has one two-sided limit (Eq. 24), and
  block F.9 prints the settled field within 4.9e-03 of it — but it has one reporting consequence
  that bit once: **|θ_u\*| diverges near the ray, so a MEAN of θ_u\* over items is not a usable
  statistic.** The agent reported a sign flip between two conditions on the strength of such a mean;
  the medians are −720.9 and −769.8, the same sign. Quote medians and sign counts. **No prose site**
  (the user, 2026-09-22): this is a fact about the dataset, not about the architecture, and
  Appendix B already rests on the two-sided limit rather than on any margin.

### A6. Every σ fixed at 1; no precision learning
- Status: Settled
- Decided by: not recorded
- Decision: σ_y = σ_L = σ_S = σ_u = 1.
- Theoretical reason: the minimum admitted by Friston (2005) and adopted by Bogacz. Unfixing a
  field-level Σ would need his §5 interneurons.
- Implementational reason: none recorded.
- Bogacz status: instance under restriction Σ = I.
- Depends on it: the temperature ½ in Eq. (15); the tempered control (C3).

### A7. m = 2
- Status: Settled
- Decided by: not recorded
- Decision: the utility basis has two columns.
- Theoretical reason: Appendix C. The count is thresholds, not utterances; two ends of the scale give
  two thresholds. m = 1 is degenerate (Text cell 5 Part A), and at m ≥ |Y| = 3 learning collapses to
  q_lit.
- Implementational reason: none.
- Bogacz status: not applicable.
- Depends on it: Part A's parity argument, Appendix C, the need for Appendix E's relay.
- Findings added later: **2026-09-23 (agent, raised with the user; `agent/review_2026-09-23_proof_scope.md` PSF3).** The theoretical
  reason overstates. One mixed-parity column, (b₁ + b₂)/√2, separates *no*, *some* and *all*
  (+2.3697, −2.3697, −10.5266 at Λ = 8), and Text cell 5 already chooses m = 2 for tilt and width
  as independent coordinates. The parity argument makes m ≥ 2 necessary only within a basis of
  definite parity. Outline §3.5's "neither is chosen" is the site (PS6, PSQ3).
  **Approved by the user 2026-09-23 (PSQ3).** m = 2 is a design choice with a stated rationale:
  tilt and width as independent coordinates, and the least m that retains every direction of the
  entries' span. The parity result is necessity within bases of definite parity only. Applied to
  outline §§3.5, 5.1, 5.5, Appendix C (opening and §5) and Text cell 5 Part B's sufficiency line.

### A8. g_y = θ_L A W φ_L; θ_L is a gain and a threshold
- Status: Settled
- Decided by: not recorded (settled 2026-09-07)
- Decision: A is a fixed profile matrix, one projection per word-form unit; θ_L the scalar gain,
  fixed by σ(−θ_L) = 1/2n (Eq. A5, Appendix A).
- Theoretical reason: θ_L is semantic, the only parameter in both the generative map and the
  observation model, which identifies it.
- Implementational reason: none.
- Rejected: a softmax g_y (the normalizer needs sibling units' activity, which violates local
  computation); θ_L as an input rather than a multiplicative weight (gradient not Hebbian).
- Bogacz status: the map is an instance of Eq. (42); its gradient, Eq. (A4), is a locality
  divergence the prose does not register, see D10.
- Findings added later: 2026-09-13, Appendix A now states the divergence (A17).
- **2026-09-28, why Eq. (A5) has its form (the user; `thesis_outline/revision 2.md` R2-41).** The
  Voronoi partition is part of the stipulation, not a consequence of it: θ_L is defined as a function
  of n such that the region *all* leaves open is exactly the Voronoi cell of the count n (and that of
  *no* the cell of the count 0). Since ς is strictly monotone, that condition fixes θ_L = log(2n − 1)
  uniquely, so Eq. (A5) is its closed form. Appendix A presents the order the other way round ("The
  Voronoi cell of a count follows"); reordered 2026-09-28 (revision 2 S3-9): Appendix A now states the
  Voronoi condition as the stipulation and derives Eq. (A5) from it.

### A9. θ_u is learned in every evaluation, each configuration its own θ\*
- Status: Settled
- Decided by: user (2026-09-11, D1 and D2)
- Decision: θ\* is the maximizer of F̃ (Eq. B2), specific to every set of inputs and
  hyperparameters. Every override re-learns. A fixed θ_u is allowed only as a stated control (B4).
- Theoretical reason: a variational θ_u is a commitment of the model.
- Implementational reason: see I1 for how θ\* is obtained.
- Bogacz status: see D2.
- Depends on it: every reported result.
- Evidence: `agent/history.md` §3 §1, T0-T11.
- Findings added later: 2026-09-13 (agent). The outline revision (`thesis_outline/revisions.md`
  R9, item 2) argues that the slow flow of Eq. (20) never arrives at θ\* (F15) and that, without an
  alternatives level, a mechanism outside F̃ must halt it. A flow halted short of θ\* holds θ_u at
  the halting value, which is not the θ\* this entry defines as learned. Raised with the user as
  revisions.md Q5: either θ\* stays the commitment and halting is an implementation account of
  approximating it, or the halted value becomes the commitment, which would revise this entry. No
  change to the model.
- Findings added later: 2026-09-13, **Q5 settled by the user: θ\* stays the commitment; this entry
  is unchanged.** The user's reason, to be explained in the paper at an appropriate place
  (`thesis_outline/revisions.md` R10): the mathematical model predicts θ\* as the halting value, and
  the simulation exposes a cost problem. No self-contained halting mechanism for the simulation has
  been determined. Every "realizable" θ_u is defined ad hoc, given θ\* already known in closed form.
  A simulated system should be assumed agnostic to that closed-form value, so an ad hoc realizable
  θ_u cannot yet be adopted as the theoretical commitment. Checked against Code Cell 2 (agent):
  `criterion_threshold` bisects on fractions of θ\*, and `realizability_report` computes an arrival
  count only where the conjunction holds at θ\*. `updates_to_criterion` steps Eq. (20) without θ\*,
  but it stops on Part C's criterion, which is a statistic of the read-out q against q_lit outside
  the network, so that stopping rule is not one the simulated system has either.

### A10. The θ_u flow starts at θ_u(0) = 0
- Status: Settled; supersedes readings (a) +1 and (b) ±1 on θ\*'s side
- Decided by: user (2026-09-11, OPEN-1 reading (c))
- Decision: one start shared by every configuration.
- Theoretical reason: the roots of Eq. (B2) have opposite signs, so 0 lies on θ\*'s rising side and
  the flow reaches θ\* in every configuration. (b) was rejected as conceptually poor practice, since
  the start would differ between configurations.
- Implementational reason: no sign rule needed.
- Bogacz status: the tutorial is silent on initial values.
- Evidence: 145/145 configurations; reach.md §2.
- **Wording constraint (user):** the network at θ_u = 0 is the tempered control, never q_lit (C3).

### A11. Timescale commitment: τ_ε ≤ τ_φ/(4 λ_max(H)) ≪ τ_φ ≪ τ_θ
- Status: Settled
- Decided by: user added the commitment (2026-09-11, D4); its exact form was found by the agent (F14)
  and written into the prose in the T10 pass
- Decision: the error units are fast relative to the stiffest state mode, not only relative to τ_φ.
- Theoretical reason: critical damping of the stiffest mode; at learned θ\* the old τ_ε = 0.1 makes
  F non-monotone (§8.2 check failed, min step −18.3).
- Implementational reason: `fast_time_constant()`, dt = τ_ε/2 (I4).
- Bogacz status: instance under restriction, see D4; §8.3's attribution overstates, see CF2.
- Findings added later: **2026-09-23 (user approved the restructure, `agent/review_2026-09-23_proof_scope.md` PS7).** The commitment is
  a precondition of the monotone rise of F, not a sufficient condition: monotonicity also uses
  `infer`'s silent start of the error units, and is measured (Part A), not proved. Convergence of
  the coupled network needs no separation at all, the characteristic equation's coefficients being
  positive. Text cell 3 §8.2 now states (i) ascent with instantaneous errors, (ii) coupled
  convergence, (iii) monotone F under the implemented start, beside §8.1's unique optimum.

### A12. main keeps the non-local form of Eq. (20); Appendix E is a bonus
- Status: Superseded 2026-09-29 (R3-1, R3-2): the relay is retired; the departure at m = 2 is stated
- **2026-09-29, superseded (the user, R3-1, R3-2; `thesis_outline/revision 3.md`).** The relay does not make the update local: Eq. (E4)'s ⟨ε_S,r⟩ equals Eq. (B4)'s sum (E4a), and no unit receives it; the r→ε_S connection shares one gain across synapses on K different neurons. `appendix_E.ipynb` moved to `archive/`. main states the departure at m = 2 (text cell 3 §7; appendix B, *A relay does not repair it*, *The departure, stated*). The agent's error, from the relay's design on 2026-09-08.
- Decided by: user (2026-09-08)
- Decision: `main.ipynb` implements Eq. (20) as Σ_j φ_u,j⟨ε_S, b_j⟩, non-local at m > 1, with pointers
  to Appendix E, which makes it local with a descending relay r = Bφ_u.
- Theoretical reason: the relay changes none of the results, and may be too complicated for a reader
  on a first pass.
- Implementational reason: E3 verifies the two implementations print the same results.
- Bogacz status: divergence, see D1 and D5.
- Findings added later: under A11 the relay needs only τ_r ≤ τ_ε, for monotone F (F26, 2026-09-11).
  2026-09-13: at τ_r = τ_ε F is monotone under *some* only; under *no* and *all* three steps fall
  (Code Cell E4). Eq. (E6) keeps ≤ for stability, with the exception stated (O6).
  2026-09-23 (`agent/review_2026-09-23_proof_scope.md` PSF5, PS4): Eq. (E5) holds φ_S fixed and so is a subsystem spectrum; E.1 and E.3
  now say so. The full linear network with the relay is stable at the four θ_u of E.1 for
  τ_r/τ_ε ∈ {1, 2, 10} (agent's check, printed by no cell; PS10 would print it).

### A13. The read-out is a softmax outside the dynamics
- Status: Settled; its standing as the reported belief is reframed by A16 (2026-09-13)
- Decided by: not recorded
- Decision: q = e^{φ_S}/Σ_j w_j e^{φ_S,j} (Eq. 12). E[s], sd, region masses and the leak are
  summaries of q, not model quantities.
- Theoretical reason: the normalizer is non-local, which is admissible only because the read-out
  takes no part in the dynamics or in Eq. (20).
- Bogacz status: divergence (interpretive), see D9.

### A15. The default base world prior is N(0, 1) in ζ, and it is not elicited
- Status: Settled; supersedes the description of the Gaussian as "the elicited prior" (E4)
- Decided by: user (2026-09-13)
- Decision: ℓ₀ is supplied by an elicited distribution where one is available, and need not be.
  Without one, the default is the Gaussian of mean 0 and precision 1 in ζ. It is one of the five
  base world priors the model is tested on (Part D).
- Theoretical reason: the framework represents states with Gaussians (Bogacz Eqs. 3, 36, 52). ℓ₀
  is not a state unit and need not be Gaussian by construction, but a Gaussian default is the choice
  consistent with the framework's assumption. The reason for mean 0 and precision 1 is not recorded.
- Implementational reason: `gaussian_world_prior(0.0, 1.0)` is what the constructor uses when no
  `base_prior` is given.
- Bogacz status: not an operation.
- Depends on it: every result reported "under the default Gaussian prior".
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.19, R2-96; the user).** §4.1 is a model-primitive evaluation and uses no
  elicited prior. Degen et al.'s (2015) priors are pooled from one slider response per participant
  (§2.5), and their repository's second task disagrees at the all-state (§1.3). Elicited priors enter
  only in §4.2, under a stated stipulation that carries the same caveat (R2-97). The outline now calls
  the Gaussian the stipulated default, pointing to §3.2.

### A14. Implicature through θ_u is conventionalized, not computed within the trial
- Status: Settled
- Decided by: not recorded (resolved 2026-09-07)
- Decision: θ\* depends on Σ_y c_y, an exposure statistic across trials. No within-trial
  alternatives set exists in the architecture.
- Theoretical reason: one synapse, one scalar, one pooled error signal; nothing compares
  alternatives inside one inference pass.
- Depends on it: Appendix B Alternative spaces; Part C's closing claim; see O2.

---

### A22. The true cost of an inference does not take part in its dynamics; a proxy may
- Status: Settled
- Decided by: user (2026-09-24), after the agent's review of the literature; the argument is the
  user's, amended by the agent and the amendments approved by the user
- Decision: the dissertation's position, written as outline §5.4 (*Cost in the dynamics*):
  1. The true cost is a **functional of the trajectory** (Appendix G's step count and the settling
     time it counts), so no state before the halt fixes it. Costs that are functions of the current
     state are outside the position and can take part without self-reference.
  2. Letting the true cost take part makes the system **self-referential, not paradoxical**: the
     present state would have to be driven by the completed trajectory, a future self. The obstacle
     is causal and stands with locality set aside; a system can be driven by an anticipated future
     state, not an actual one.
  3. So **within the inference in progress** any stipulated cost term is not the true cost; the two
     agree only at a fixed point, C = cost(dynamics given C), which the running inference does not
     compute.
  Committing this instantiation's cost to the algorithm is legitimate (it makes the instantiation the
  algorithm, one more commitment) and does not escape step 2. **Two proxy forms are named, not
  implemented:** (a) configuration-level, κ(H) = θ_u² + 2 (Eq. G1), fixed before an inference,
  closing a loop of determination through θ_u\*; (b) cross-trial, the realized cost of completed
  inferences fed to the slow timescale, needing a halting signal; iterated, (b) reaches the fixed
  point of step 3 as an eigenform if the map is a contraction. The argument does **not** rest on
  Gödel, Turing or Wolpert: the dynamics here are predictable from outside to within constants
  (Eq. G2); a footnote says so.
- Theoretical reason: neo-Gricean pragmatics, Relevance Theory and standard RSA all give cost a
  role in interpretation, so a process model owes an account of what cost in its dynamics would
  mean. The literature's diagnosis of self-reference as a timeless projection that natural time
  unwinds (Abramsky et al., 2026, §4.2) and bounded optimality's placing of cost outside the
  running program (Russell & Subramanian, 1995) are the two nearest positions.
- Implementational reason: none; nothing is implemented. The model's dynamics carry no cost term.
- Bogacz status: no operation. Bogacz's F has no cost of computation in it.
- Depends on it: `sections_3-6.md` §5.4 and its footnote; the reference list's nine entries of
  2026-09-24; I14 (whose cost is the one in question).
- Evidence: `agent/history.md` §19, CX7 (the user's argument, the corrections, the
  literature review with what was verified and what was not, the rulings).
- Findings added later:
  - **2026-09-24, an external review corrects step 1 and one clause of the proxy bullet (user
    ruling RVQ1, `agent/history.md` §20 RVF1).** A trajectory functional of a deterministic system is fixed
    before execution — the footnote's own "predictable from outside" says so — so "no state before
    the halt fixes it" is false. The position is now **architectural**: the cost is fixed in advance
    and computable from outside, and this network has no mechanism that computes or reads it during
    the inference. Step 2 keeps the anticipated/actual distinction, adds that nothing in the network
    anticipates its own cost, and says whether an anticipation could be exact is not argued. The
    decision's own "reaches the fixed point … if the map is a contraction" was right; the outline's
    "and oscillates or diverges otherwise" was not (contraction is sufficient, not necessary), and
    now reads "without one, convergence is not guaranteed". Applied to `sections_3-6.md` §5.4 and
    the word table.

---

## B. Evaluation

### A16. q is a comparison read-out; the construction's posterior is the delta at the settled state
- Status: Settled; reframes A13 and resolves D9
- Decided by: user (2026-09-13)
- Decision: q (Eq. 12) is kept for comparison with the RSA literature, and nothing in the
  architecture or the construction dictates it. The posterior native to the construction is
  Bogacz's delta at the settled state (φ_S\*, φ_u\*). Part D reports it after the q figures (B7). The
  framing sites of the prose say so (Text cell 3 §4 item 5, Text cell 4 Part C and Reporting
  statistics); Parts C and D keep their verdicts in q, stated as conditions on the comparison
  read-out.
- Theoretical reason: the framework's approximate posterior is a delta distribution (Bogacz §3,
  Eq. 34), and the foundational assumptions of standard RSA differ from the framework's, so q is a
  convention of the literature compared with.
- Implementational reason: none.
- Bogacz status: the delta is an instance of his Eq. (34); q has no counterpart in the tutorial (D9).
- Depends on it: Text cell 3 §4 item 5; Text cell 4 Part C, Part D, Reporting statistics;
  `delta_readout_report` in Code Cell 2.
- Evidence: `agent/history.md` §4 F1-F4.
- Findings added later:
  - **2026-09-23, the user takes a position this entry left open.** A16 settles what each read-out
    *is*; it does not say which one the dissertation prefers. The user's ruling: **both are
    reported, and the delta read-out is the better defined of the two and the more congruous with
    the predictive-coding construction.** Three reasons, the third the one to lead with.
    1. Congruence with the construction: it needs no sum across nodes, it is what the dynamics
       settle to rather than an operation laid on top of them, and the architecture dictates it
       where it dictates nothing about q.
    2. The practical reasons already recorded here and in B8: halving does not move a peak, so the
       delta does not see the tempering and carries none of the tempering/utility confound.
    3. **The representational reason.** The Gaussian machinery of background 2.2's commitment 3 is
       a claim about representational cost before it is a claim about algebra: it is too costly for
       a system of this kind to carry a posterior as a full distribution over states, and cheap to
       carry one as a mode and a variance. That is the foundational motivation of the machinery
       the construction commits to, so a read-out needing the whole field normalized across every
       node asks for the object the commitment says is not represented.
  - **What the position does not license, recorded with it (agent, from the user's statement).**
    (a) The criterion stays stated on q, because strengthening is a mass in the accounts compared
    with and the delta supplies no mass; this entry's own "kept for comparison" is the reason.
    (b) Nothing is derived from the two read-outs agreeing (R14): a preference is not a tie-breaker.
    (c) The position **narrows** what is reported, and the narrowing is stated where the figures
    are: under the delta read-out's two criteria the conjunction holds under one of the five priors
    rather than three, and in 13 of 121 cells rather than 33 (B8's evidence; Code Cells 2b and 4).
    (d) It buys no escape from the Z and n guard of `thesis_outline/sections_3-6.md` 4.2, the mode
    being shared between the read-outs.
  - **Applied to** `thesis_outline/sections_3-6.md` 3.6 (the position and the four limits), 4.2
    (which read-out the criterion is written in), 4.4, 4.5, the central claim and 6; and
    `thesis_outline/background_sections.md` 2.2 (what commitment 3 is a commitment about). **The
    notebooks are untouched: B10 keeps positions out of them.**
  - **2026-09-23, an external review finds reason 3 false of this implementation (agent, raised
    with the user; `agent/review_2026-09-23_proof_scope.md` PSF1, PSF2, PSQ1, PSQ2).** The delta is over x = (φ_S, φ_u), K + m = 103 numbers
    at the defaults, so it carries the whole field q normalizes; it does not reduce a distribution to
    a mode and a variance. And the delta is not a consequence of Gaussianity: Bogacz adopts it "for
    simplicity" (tutorial line 297), and a Laplace approximation keeps a covariance. Reasons 1 and 2
    are untouched. Not edited, since the ruling is the user's.
  - **2026-09-23, the user's ruling on the review (PSQ1, PSQ2).** Reason 3 as recorded above ("a mode
    and a variance", "two numbers") was the agent's misreading of what the user meant, and is
    **superseded**. The user's reason is Bogacz's own, cited in place: it is reasonable to assume the
    brain represents at a given moment only the most likely values of features (tutorial §2.2), and
    the delta of his §3, Eq. (34), formalizes that. The delta is a commitment of its own, set beside
    the Gaussian machinery and not derived from it; the user's intended link between the two is that
    they are comparable in motivation, each a reduction in what inference must carry. Applied to
    `thesis_outline/background_sections.md` 2.2-2.3 (the three objects, the sign bridge) and
    `thesis_outline/sections_3-6.md` 3.6 (the delta bullet and reason 3).
  - **2026-09-23, reason 3 narrowed (user approved, A21).** The construction represents an
    unnormalized distribution over s, K values, so Bogacz's first cost is paid by the field-valued
    situation level and the delta does not avoid it. Reason 3 now rests on his second cost: q adds a
    normalization the network never performs. §3.6 must not say the model avoids representing a
    distribution over states; background §2.2's pointer names the normalization argument.
  - **2026-09-28, the headline (the user; `thesis_outline/revision 2.md` R2-55).** Both read-outs are
    reported (confirmed). The **mode position criterion is the headline** of the reported results,
    and the mass-based criteria on q are stated as **auxiliary**, for comparison with RSA. This
    supersedes limit (a) above ("the criterion stays stated on q"), which was the agent's reading of
    the user's statement and not a ruling. It covers Sections 3–6 of the paper: §3.6 was changed on
    2026-09-28; §§4.1.2, 4.1.4, 4.1.5, 5.1, 5.5–5.7 and 6 are tasks T4-1 to T6-1 of that file. B12's
    "position criterion" is read as the mode position criterion from now on. The notebooks take no
    position (B10) and are unchanged.

### A19. Halting by tolerance: a proposed direction, not a commitment
- Status: **DEMOTED 2026-09-22 by the user, from a commitment to a direction.** Settled as of
  2026-09-21 in everything below; what changed is its *standing*, not its content.
- **Why the demotion (user, 2026-09-22).** The fast loop's tolerance, as this project now defines
  it, is keyed to λ_max(H) (I3, revised), and **that is a locality problem of the same kind as
  D4** — a quantitative dependence on a global spectral quantity, inside an assumption Bogacz makes
  only qualitatively. **The violation is not settled.** So the paper does not present
  halting-by-tolerance as a commitment. It **admits the locality problem** and offers the
  hypothesis as **a direction pointed to as a potential resolution of the halting problem**, which
  is what D12 records.
- **What the demotion does not concede.** The halting problem itself is **real for the organism as
  well as for the simulation** (the user, 2026-09-22), so it may not be written off as an artefact
  of batching or of the deterministic uniform ensemble. The agent had proposed that framing on the
  strength of Bogacz's own remark that parameters never converge under trial-by-trial updating;
  the user rejected it as a complete account. The Bogacz reading still belongs in D12 as context,
  not as a dissolution of the problem.
- **An asymmetry to preserve in the wording.** The locality problem is in the **fast** loop's
  tolerance, because that one is keyed to λ_max(H). The **slow** rule, |Δθ_u| < tol, reads only the
  magnitude of the update the plasticity rule already forms and carries no such debt. The paper
  should say which of the two is clean rather than treating them as equally unsettled; the
  demotion follows from the fast loop's debt, and the parallel between the timescales is what the
  debt is the price of.
- Decided by: the **user** (2026-09-21), position 1 of the three the audit put to them; **demoted
  by the user 2026-09-22**.
- Decision, in three parts.
  1. **The mechanism is tolerance.** A flow halts when its own update falls below a tolerance. The
     fast loop already works this way (`infer`, I3); the slow flow of Eq. (20) is to be described,
     and coded, the same way: halt when |Δθ_u| < tol.
  2. **θ\* stays the commitment, unchanged** (A9, R10). This is the position the project already
     held; the audit supplies the mechanism that R10 said was missing, and does not move the
     commitment.
  3. **The tolerance itself is ad hoc, and no reported result may depend on it.** Why a computer
     program needs one is that numbers are not represented exactly; whether a living organism needs
     one for the same reason is **not a claim this study makes**. It is also not in scope to
     stipulate a tolerance representative of the brain, and a tolerance need not be uniform across
     inference tasks. What can be argued is that a representative tolerance is almost certainly
     **greater than 1e-9**, so a real system halts **earlier** than the flow's asymptote.
- **Evidence** (`agent/history.md` §16, findings H1–H7; audit
  `agent/audits/2026-09-21-tolerance-halting/`): the rule is self-contained, using only |Δθ_u| and never
  θ\*; at Λ = 512 every Part D verdict is unchanged for tolerances from 1e-9 to 1; the plane keeps
  33 of 121 and agrees with θ\* in 121 of 121 cells; and 4λ_max(H) falls from about 9e6 to about
  1e4. Two cautions: a coarse tolerance can halt at a slow **start** (H5), and a tolerance near 1e-9
  never fires in any plausible number of exposures (H6).
- **What follows for reporting.** Results stay at θ\*, which is what makes them independent of the
  ad hoc quantity. A tolerance-halted θ_u is not a reported configuration, and any row shown at one
  is labelled as a demonstration of the dynamics, not as a prediction.
- Bogacz status: none. Halting is a property of the flow's stopping rule, not of a message.
- Depends on it: A9 and R10 (the reason θ\* stays the commitment is now stated, not merely
  asserted); I3, whose 1e-9 becomes an instance of the mechanism rather than a numerical detail;
  O3's deferred settling-cost discussion; the planned §5.3.
- **The position in full, the user's six points (2026-09-21), with the measured form of each.**
  1. **Halting depends on tolerance and on nothing else.** No second stopping rule, and **no guard**:
     a guard would need knowledge of the trajectory's shape beyond the unit's local input, which the
     architecture denies it. (Where the flow halts is fixed jointly by the tolerance and by the flow
     the configuration produces; what the hypothesis says is that the **mechanism** is tolerance
     alone.)
  2. **No theoretical commitment to any tolerance.** Results are offered at **1e-1**, an ad hoc value
     for demonstration.
  3. **Early halt under the flat prior at Λ = 8** is an implication of a coarse tolerance. **Measured
     boundary: from 1e-3 upward**, where the row halts in one update at θ_u = 0.0005 and never
     leaves the tempered control; at 3e-4 it still reaches 26.89. (The user's "above 1e-2" is
     conservative by an order of magnitude; the effect begins at 1e-3.)
  4. **Early halt under every Part D prior at Λ = 8** is an implication of a coarser one. **Measured
     boundary: at 1 and above**, where all four halt in one update; Beta(3,1) already does at 3e-1.
     Halting in one update is not the same as never leaving the start: only the flat row does the
     latter.
  5. **The fast loop need not share the slow loop's tolerance** — but it is NOT inconsequential,
     and this point is **revised 2026-09-21**. As written it said coarsening the fast tolerance
     changes no verdict and little runtime (H7), so no discussion was owed it and the
     implementation would keep 1e-9. H7 was measured at **Λ = 8**, where the roundoff floor is
     three orders below the tolerance and nothing does move. At the θ_u the halting flow reaches at
     **Λ = 512** the fixed 1e-9 is what decides whether a configuration can be integrated at all
     (H12): the floor is 4.547e-13·λ_max(H), so a constant tolerance loses its margin as θ_u grows
     and falls below the floor above λ = 2177, where the test can never fire. **I3 is therefore
     revised** to `DERIVATIVE_TOLERANCE_PER_RATE · λ_max(H)`, and 1e-9 survives as what that
     returns at the λ I3 was calibrated at. H7 is not wrong; it was measured where the question
     does not arise.
     **The parallel is worth the paper's notice:** this point's own reasoning — that what a
     tolerance *means* depends on the case — is the same as R23's hypothesis for the slow loop, at
     the other timescale.
  6. **Because no value is committed to, the model's predictions are reported in closed form** unless
     otherwise specified. This is what keeps every reported result independent of the ad hoc
     quantity, and it is position 1 restated.
- Evidence for points 3 and 4: block 5 of `agent/audits/2026-09-21-tolerance-halting/output.txt`.
- Tasks: `agent/history.md` §16 §7 (HA0–HA8). **Q-HA1 and Q-HA2 are answered:**
  `learn_theta_u` halts by the committed tolerance, every realizable θ_u is reported at it, and the
  two rules that locate today's realizable values stop defining one.

### A18. The inventory holds at least {χ_y, ker χ_y}; antonymy is not a model primitive
- Status: Settled
- Decided by: the **user** (2026-09-21), closing O8's ensemble half.
- Decision: the exposure ensemble of A9 contains, for any entry, **at least that entry and its
  kernel**: {χ, ker χ}, in Appendix D Eq. (D2)'s sense. **An antonym of x is never needed to define
  x.** A predicate heard with no antonym therefore raises no gap — the ensemble is architectural,
  not lexical.
- Theoretical reason, the user's, recorded as given:
  1. **Antonymy is a consequence, and closer to a coincidence, of learned scalar resolution.** Two
     words happen to share a scale and may then be called antonyms. Nothing in the architecture
     introduces the relation.
  2. **Antonymy is not invertible; the kernel is.** ant(ant(x)) need not be x, and Xiang et al.'s own
     materials show it (F20): *straight* is paired with *bent* and with *curved*, *short* with *long*
     and with *tall*. ker is an involution wherever it closes (Eq. D2), which is what makes it the
     architectural partner and antonymy a lexical accident.
  3. **The architectural partner exists where the lexical one does not.** ker E_all = {1}, the O
     corner of Appendix C §4, which English does not lexicalize (Horn's gap) and which Appendix D §2
     already records as the entry whose complement escapes the family.
- **What this phase may predict, and how far.** In this phase complement(x) may **coincide** with
  ant(x) — it does for Xiang et al.'s absolute pairs — and that coincidence is a prediction of the
  single θ, not a definition. It is stated as such, and not transported (the pattern of O9).
- **Phase note: the stipulation goes partly stale, in the direction of becoming a consequence.**
  Under the proposed architecture of §5.1, with **at most two entries per level**, the two entries
  of a level are strictly boolean complements by construction, so what this phase stipulates the
  next one derives. **This does not conflict with O14's asymmetry:** complementarity holds *within*
  a level, while O14's asymmetry is *across* levels — the 0 boundary fixed by θ_L and the 1 boundary
  by an alternatives level's θ_A. F18's broken parity is a fact about moving one boundary against
  the other, which is a relation between levels, not between the two entries of one.
- **2026-09-24, the evaluation's ensemble instantiates the stipulation for {some, no} only (user).**
  `UTTERANCES` = {no, some, all}: ker E_some = E_no, so {some, no} is a pair, and *all* is a
  **stray member**, its kernel ker E_all = {1} absent. Appendix D §2 had said the O corner "is there
  all the same", which the §4.1 ensemble contradicts. Now stated in Appendix D §2 (the establishing
  site), Appendix B's restatement and outline §5.6, each pointing to Appendix C §4 (the O corner
  costs no dimension). Added by the agent, as a derivation and with no number printed: including
  ker E_all would still change Σ_y c_y and so θ_u\* (Eq. B2). Appendix F's ensembles, one
  {χ, ker χ} per class, meet the stipulation in full. Markdown only; no re-execution.
- **What stays a stipulation here.** That the inventory contains the pair at all is this phase's
  stipulation, in O2's sense, and is labelled as one. This phase models no exposure statistics; it
  declines to derive the inventory and declines to invent frequencies for it (O2).
- **2026-09-28, the definition of ker corrected (user's instruction; `thesis_outline/revision 2.md`
  §12, T-ER4 item 6).** Appendix D §1 had read a set as a mask on *states*, the identity on the set
  and 0 elsewhere. Wherever the set contains the state 0, that map sends 0 to 0, so read literally
  ker T_no = ker E_some = [0,1] and ker E_all = {0,1}, against the (0,1], (0,1] and {1} that Eq. (D2)
  and the §2 table state. The definition now reads the mask on propositions: h_X(A) = A ∩ X, a
  Boolean homomorphism whose kernel is the ideal generated by [0,1] \ X, with ker X written for
  that generator. On the grid, ker χ_y = 1 − χ_y, the indicator of the support of
  ker diag(χ_y); this gives χ + ker χ = 1 (Appendix F) by definition. Text cell 3's Eq. (6)
  preamble now defines χ_y through (A1)'s regions: the old 𝟙[ς(ζ_k) ∈ E_y] made χ_some the zero
  vector, since no node has ς(ζ_k) = 0. **Nothing in this decision moves**: every stated kernel, the
  table and all code (`exclusion_indicator`, Code Cell C's `zeta >= theta_L`) were already the
  complements. The same construction is §1.4's kernel of a context set in
  `thesis_outline/integrated_outline.md`. Markdown only; no re-execution.
- Bogacz status: none; this is a statement about what the ensemble of A9 contains.
- Depends on it: A9's ensemble, hence every θ\*; O8; §4.2.1's ensemble sentence; Appendix D §2's
  kernel table, which is where the notation is defined; §5.1's cascade, already written as
  ⟨E_some, ker E_some⟩ and ⟨E_all, ker E_all⟩.
- Evidence: F20 and F1 in `agent/history.md` §12; the ensemble probes of
  `agent/audits/2026-09-13-scale-structure/` (|θ\*| 4.6 to 91 across candidate ensembles, verdicts
  unchanged in what was tested). Tasks: `agent/history.md` §15 X6–X8.
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.18, R2-94; Code Cell F, block F.12).** The architecture predicts the
  relation between a maximum adjective and its minimum antonym: χ_some is the reflection of ker χ_all,
  node for node, at every n. Their truth regions on one physical scale are therefore complementary,
  and at the five positions their truth values sum to 1. Experiment 2 contradicts this. The sums fall
  below 1 beneath the shared endpoint: 0.80 at position 4 under shapes, 0.56 under artefacts. Full and
  empty, predicted to be contraries, are near their prediction. Stated in outline §4.2.1. The flip
  audit's F3 and F4 stay held (Q58).

### A20. Appendix F's configuration: n = 4, a fitted Λ, and one data file
- Status: **Superseded by A23 (2026-09-30).** Was: Settled 2026-09-22, implementing S-1, S-3, S-4, S-5 and S-7 of
  `agent/history.md` §12 §8. Printed by **Code Cell F**; nothing in it
  reaches any other cell.
- Decided by: the **user** (2026-09-17 for S-1 to S-7; 2026-09-22 for the data file's form).
- **n = 4 is a setting, class (a).** Xiang et al. elicit on a five-point scale, and Eq. (A1) reads a
  predicate resolving n atoms as a Voronoi partition, so n = 4 makes the model's five cells their
  five positions and θ_L = log 7. Appendix F respawns its own network at that n; **the default
  n = 10 of every other cell is untouched**, and Code Cell F prints θ_u\* = −28.4375 for the default
  inventory to show it.
- **Λ is fitted in Appendix F and nowhere else in this project, class (c) with a stated scope.**
  H1 is a claim *about* Λ, so a comparison holding Λ fixed could not bear on it. Every place Code
  Cell F prints a Λ it labels it fitted. **One Λ per class, not one per (class, image type)** (O8,
  S-9): the second fit is declined rather than argued against, and no prose may write that Λ is
  independent of image type.
- **A ladder brackets an optimum; it does not locate one.** Code Cell F prints, per class, the rungs
  within 0.005 of the best, which is the width the ladder resolves: the maximum class spans Λ = 6 to
  the ladder's top at 2048, the minimum class Λ = 32 to 48. The same lesson as F9's under O10.
- **The relative class is not modelled** (O14). Its 40 items stay in the data file and take no
  prediction; the model quantities cover the 56 absolute items.
- **The data file, class (d) with provenance.** `data/xiang_2022/xiang_items.csv`, the derived
  96-item aggregate, sha256 pinned in its README and checked by `check_data.py` beside it. It is the
  only file either notebook reads (`agent/agent.md` §2 coupling 10). **The step from the authors' four OSF
  files to this aggregate is documented but not re-runnable here:** the derivation was performed
  once in the 2026-09-17 audit and only its result was kept. The user settled this 2026-09-22 —
  ship the aggregate with its provenance rather than re-derive it — so the hash pins the file
  against drift and certifies nothing about the derivation.
- **No published statistic is printed by any cell** (S-5). Code Cell F prints this model's own
  predictions and our own statistics of them; the values Xiang et al. report for their own models
  are cited in §5.2's prose.
- **One item is scored nowhere.** The image set `curved_greenline` drew no Experiment 3 response at
  all, for both of its adjectives — 2 of the 56 modelled items, 10 of the 280 rows. See **E16**.
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.9, R2-80; the user).** "n = 4 is a setting" is withdrawn as a translation
  of the measurement. n is the predicate's atomicity, which the five-point measurement does not fix and
  which is unstable for gradable adjectives, so n is swept with Λ. "A ladder brackets an optimum" is
  replaced by a fit located between the plane's points. The data file, the scope (O14), the unscored
  image set (E16) and the policy on published statistics carry over into A23 unchanged, the last
  tightened (no statistic compared, S4-13). See **A23**.

### A23. Appendix F's configuration: n × Λ swept on powers of two, partition R1, a located fit, and both read-outs
- Status: **Settled 2026-09-30.** Supersedes A20. Printed by **Code Cell F**, blocks F.1–F.12.
- Decided by: the **user** (2026-09-30; `thesis_outline/revision 2.md` §16.9–16.18, R2-80 to R2-94).
- **n and Λ are swept, on the same powers of two** (R2-83, R2-87). n ∈ {2^2,…,2^7} and
  Λ ∈ {2^2,…,2^10}, at Z = 6. n = 2^8 and above give θ_L ≥ Z and are outside the ladder. The sweep
  stands in for a variable n, which the architecture cannot represent while φ_L is clamped (S4-11).
  Comparing it with the unclamped architecture is future work (T5-5).
- **The fit is located, not bracketed, and stated apart from the plane** (R2-86). Integer n runs from
  half to twice the plane's best cell, with a golden-section search in log Λ for each n. The band holds
  the points within 0.005 of the maximum. Each located coordinate is read as interior, at the ladder's
  end, flat over the searched range, or with its band reaching the searched range's edge. There is one
  (n, Λ) per class, never one per image type (O8, S-9 carried).
- **The five positions are partition R1** (R2-89, R2-91, R2-92). The degree-zero image takes the
  Voronoi cell of its endpoint count at the given n. The other four cells are of equal width. The
  partition is both the elicited prior's support (uniform in s within each cell) and the read-out's bins.
- **Both read-outs are reported** (R2-82, R2-85): the literal listener q_lit beside the full network,
  with the tempered control where the decomposition needs it. Whether Experiment 3 elicits a literal or
  a pragmatic judgement is not settled.
- **No statistic of LG's or QF's is printed or compared** (S4-13). θ_L is fixed by atomicity, not by
  convention. The endpoint convention Xiang et al. name is the architecture's scale structure (S4-14).
- **Experiment 2 is read once,** by block F.12, the antonym relation (R2-94).
- Carried over from A20 unchanged: the data file and its provenance (class (d)); the relative class
  not modelled (O14); `curved_greenline` scored nowhere (E16); Λ and n fitted here and nowhere else.
- Depends on it: nb appdx. F §§1–8; outline §4.2 (rebuilt 2026-09-30).

### A21. The situation level is field-valued: the hidden variables are log-weights over the world state
- Status: Settled; the reasons below are reconstructed, and confirmed by the user 2026-09-24
- Decided by: agent, confirmed by user (2026-09-24) (the reasons, recorded 2026-09-23 at the user's
  request; the choice itself predates the record and was never entered)
- Decision: the hidden variables of the situation level are the K values of φ_S, an unnormalized
  log-weight field over the world coordinate ζ (Text cell 3 §1), and not the world state itself.
  s appears in the model only as the label of a unit. The lexical level is field-valued for the
  same reason (φ_L = Λχ_y). This is where the construction parts from Bogacz's examples, whose
  hidden cause is the world quantity and whose state node's activity *is* its estimate.
- Theoretical reason: two of the construction's commitments together. (1) An entry is a **set**
  over the scale (A2): *some* says the state is not in a region, not that it lies near a value.
  (2) The **Gaussian, linear machinery** (background §2.2 commitment 3; Text cell 3 §8): a region
  constraint on a single ζ node is a step-shaped log-likelihood that no Gaussian expresses. Lifting
  the entry to a field and putting φ_S in the same space keeps g_L = ℓ₀ − φ_S affine, so F is a sum
  of squares in the field, whence §8's concavity, uniqueness and closed forms. Two things the
  evaluation asks for also need a distribution: mass (the q criteria, the RSA comparison, A16) and
  the utility level's width channel (Appendix C §8), since a point has no width.
- The alternative, recorded so the choice can be weighed: one node for ζ, a Gaussian prior, and the
  soft mask as a nonlinear log-likelihood, which Bogacz's framework admits (his first example has a
  nonlinear g). Its update is local and its settled activity is the most likely ζ, the ζ mode of
  B8/B13, with no read-out step. It loses concavity (under *no* and *all* the log-posterior in ζ has
  two to four local maxima, `agent/review_2026-09-23_proof_scope.md` PSF16), the closed forms, every mass statistic, and the width channel.
- What it costs, stated so that no sentence claims otherwise: the construction **represents a
  distribution over s, value by value** (K numbers, unnormalized). Bogacz's first reason against
  computing the posterior (§2.2: infinitely many values rather than a few summary statistics) is
  therefore paid by this choice, and the delta does not avoid it. What the model avoids is his
  second, the normalization, which only q performs.
- Implementational reason: the quadrature grid of Text cell 3 §1 (I6); D6's change of variables
  makes each grid unit one of Bogacz's φ nodes.
- Bogacz status: every operation an instance under D6; what the nodes stand for has no counterpart
  (D13).
- Depends on it: every equation of Text cell 3; the need for any read-out at all (A13, A16, B7, B8,
  B13); `thesis_outline/sections_3-6.md` 3.6 and Conclusion item 1.
- Evidence: `agent/review_2026-09-23_proof_scope.md` §5 and the exchange of 2026-09-23; `agent/audits/2026-09-23-mode-coordinate/`local_maxima_output.txt.
- Findings added later: **2026-09-24 (user request).** Text cell 3 §1 now closes on "Why the
  situation level carries a field over ζ": the single-node alternative, and three reasons it is not
  taken (the entry is a set, so a single node makes F non-concave and loses §8.1, §6 and the exact
  test; a single value carries no mass; the utility level acts on the belief's shape), with the
  price stated. The reasons are still this entry's, pending the user's confirmation.

### A17. Eq. (A4) is stated as non-local; the relay and the alternatives level are named, not derived
- Status: Settled; resolves D10
- **2026-09-29 (revision 3, U4).** "A relay … would be required" is withdrawn: by the argument that retired the relay, a relay would not resolve Eq. (A4)'s sum either. Appendix A now says so.
- Decided by: user (2026-09-13)
- Decision: Appendix A states that Eq. (A4) does not satisfy the locality constraint, since θ_L gains
  all |Y| rows of A and its gradient sums products formed at |Y| word-form units (the violation of
  Eq. B4), and that a relay of the kind Appendix E gives θ_u would be required to make it local, in
  one or two sentences and without detail, since φ_L is not variational at this phase. It then
  notes, conditionally, that under the alternatives level the accompanying paper proposes on
  complexity grounds each level carries two entries, and if each pair is carried by a single
  log-odds unit Eq. (A4) has one term and no relay is needed. The pointer to the paper is bare (as
  O3).
- Theoretical reason: the user's instruction (verbatim): "clarify that theta_L as per A4 does not
  satisfy locality constraint. Then suggest that a relay similar to how we treated theta_u in
  appendix E would be required for theta_L to be local. This is just one or two sentences and do
  not get into the details since we have not implemented variation phi_L at this phase yet." and
  "cross refer to the paper, where we argued that an alternatives level is strongly motivated by
  complexity reduction. With an alternatives level, phi_L would only represent two lexical entries
  and I suppose therefore the locality problem should not arise at all and a relay wouldn't be
  needed."
- Qualification (agent, accepted by the user as the conditional wording): two entries remove the
  sum only if the pair is carried by one unit; two word-form units sharing θ_L would still pool
  across two neurons. Not stated in the prose: if one θ_L still gains the cuts of several cascade
  levels, Eq. (A4) pools across levels again; the outline does not settle how θ_L is split.
- Implementational reason: none; Eq. (A4) vanishes while φ_L is clamped, so no result moves.
- Bogacz status: divergence, see D10.
- Depends on it: Appendix A under Eq. (A4).
- Findings added later: 2026-09-13, the user moved the paragraph after *θ_L enters twice* and
  asked whether the sentence under Eq. (A4) makes Eq. (A4) local. It shows each term local (Bogacz
  Eq. 25 form), not the sum; at |Y| = 3 as stated the sum is non-local, and the locality line falls
  between one word-form unit and several, not at two entries. The paragraph now says so (user
  approved the wording). "Nothing here requires a normalization across the word-form units, which
  would not be local" read as a locality claim; it now says Eq. (A4) involves no normalization but
  does sum over the units (user, 2026-09-13).
  - **2026-09-24, the complexity saving is a conditional design argument (user ruling RVQ3, `agent/history.md` §20
    RVF3).** One midpoint cut is not a recursively balanced partition, and no O(n) baseline is set,
    so the outline's "O(n) against O(log n)" was not derived. It is now stated with its conditions
    (a search task of one binary opposition per level, cuts balanced at every depth, a bound on the
    work per level) and still leads R2's case, because it needs no datum. The level's state φ_a is
    one real-valued log-odds unit — the form this entry's conditional wording already requires —
    and χ_D is the domain its sign selects; the outline had called φ_a both.

### B1. The shift Δ_y is measured against q_lit, the untempered literal posterior
- Status: Settled; supersedes the θ_u = 0 control as baseline
- Decided by: user (2026-09-09)
- Decision: Δ_y = P(all; q_y) − P(all; q_lit,y) (Eq. 37). The tempered control is kept beside it as a
  secondary column.
- Theoretical reason: q_lit is the literal listener the criterion names. The cost: Δ_y then contains
  tempering plus the utility level, and the tempering is often the larger part. Eq. (39), the
  differential, is the statistic that isolates θ_u.
- Depends on it: Parts C and D, Text cell 6, the verdict.
- Findings added later: 2026-09-13, the prose no longer calls q_lit a posterior (A16, C3).
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.19, R2-95; the user).** Outline §4.1.1 states both choices of baseline as
  stipulations, with their reasons: q_lit rather than the tempered control, and q_lit rather than the
  raw base world prior. Under *some* the latter two nearly coincide on the cell of *all*. §4.2 judges
  its H1 against the elicited prior instead (B15).

### B2. The criterion is the conjunction of two conditions
- Status: Superseded in part by B10 (2026-09-14): the two conditions stand as defined; the notebooks take no position that their conjunction is what counts
- Decided by: user (from `sections_3-5_outline.md` §4.2)
- Decision: first condition Δ_some < 0; second q_H(all | some) < ½. Neither alone suffices.
- Depends on it: Part C, Part D table, Text cell 6 *Where both of Part C's conditions hold*.
- Findings added later: 2026-09-17 (agent), the region the second condition is stated over changed
  under **O11**: P(all-region) now takes the closed R = {ζ ≥ θ_L}. B2's own text is unaffected, since
  it states the condition as q_H(all | some) < ½ without naming the region's endpoint, and no printed
  number moved in either notebook.

### B3. Delta-like prior: Beta(64, 1) with Λ = 8α = 512
- Status: Settled
- Decided by: user asked for the test (2026-09-07); the constants' derivation (Λ_crit ≈ α log 2n) is
  not recorded as user-confirmed
- Decision: Beta(64, 1) stands in for the unrepresentable P₀(s = 1) = 1; Λ must rise with α or the
  prior overrides the entry.
- Evidence: the Gaussian prior at Λ = 512 is the control showing the effect is the prior's, not Λ's.
- Findings added later:
  - 2026-09-14 (`agent/history.md` §7 F1–F5). With Λ = 512 for all
    five priors, the conjunction holds under three (flat, Beta(3,1), delta-like); every leak falls
    below 1e−174, and the *no*/*all* shifts saturate to zero. The Gaussian control above still reads
    +0.0071, but raising Λ alone does bring two diffuse priors into the conjunction. By B9 the row
    and this derivation move to Code Cell 2b.

### B4. Fixed-θ_u evaluations only as stated controls
- Status: Settled
- Decided by: user (2026-09-11, D2)
- Decision: each retained fixed-θ control states its justification in the prose. The list is
  `agent/history.md` §3 §5.C. θ_u = 1 is no longer the start, so that cannot be a control's
  justification.

### B5. Text cell 5 Part B keeps its θ_u = 1 table and adds a learned table
- Status: Settled
- Decided by: user (2026-09-11, D3)

### B6. Non-discrimination is reported, not used to reject the reading
- Status: Settled
- Decided by: user (2026-09-07)
- Decision: where the criterion is met by utterances other than *some*, report it and read the
  headroom (saturation) before interpreting.

### B7. Part D reports the delta read-out beside the q figures
- Status: Settled
- Decided by: user (2026-09-13); the two print blocks under the table proposed by the agent
  (`d9_delta_readout.md` DEC4), confirmed by the user 2026-09-13
- Decision: after its figures Code Cell 2 prints, per Part D prior and utterance at θ_u\*, φ_u\*, the
  peak of φ_S\* in s (the grid node where φ_S\* is largest), its maximum and minimum, and the
  all-region q-mass for comparison; the delta-like row is repeated at the realizable θ_u, integrated.
  Below the table: the ℓ₀ peak beside the peak of φ_S\*("some") against the cell of *all*
  (ζ ≥ θ_L), and, for a row where the model moves the peak out of the cell, the node-level
  boundary check at θ_u\* on grids of 201, 401 and 801 nodes. Text cell 4 Part D carries a reading
  guide that cites Appendix A's Voronoi cell.
- Theoretical reason: A16.
- Implementational reason: printed in Code Cell 2 so that E2 mirrors it and E3 checks it.
- Depends on it: the reading guide in Text cell 4 Part D.
- Evidence: `agent/history.md` §4 F2-F4.

### B8. The delta read-out carries two criteria of its own
- Status: Settled as a definition. Where and how the paper uses them is open (`thesis_outline/revisions.md` Q2, Q6). Reported without position in the notebooks (B10).
- Decided by: user (2026-09-13)
- Decision: under *some*, (a) mode(φ_S\*) − mode(ℓ₀) < 0, the delta analogue of the shift; (b)
  mode(φ_S\*) outside the cell of *all*, ζ < θ_L (Appendix A). The mode is the grid node where the
  field is largest (B7). They mirror B2's two conditions and are **not assumed equivalent** to them
  (user: "their satisfaction may not be equivalent").
- Theoretical reason: A16. The delta is the construction's posterior, so the criterion needs a
  form stated on it.
- Implementational reason: none yet. No cell prints them (C6), so their numbers are class (e) for
  prose.
  **2026-09-14: now printed** by `delta_readout_report` (Code Cells 2 and 2b; T1 of
  `delta_criteria_printing.md`), under the C7 names mode shift criterion and mode position criterion,
  so their Part D and Text cell 4b numbers are sourced.
- Bogacz status: statistics of the delta read-out (his Eq. 34); the tutorial has no counterpart for
  the criteria.
- Depends on it: revisions.md Q2 (the V under both read-outs), Q6 (R7's supporting sentence).
- Evidence: `agent/audits/2026-09-13-delta-criteria/output.txt`, which reproduces Code Cell 2's Part D rows
  and Code Cell 4's 59 and 33.
  - Part D: the delta criteria agree with B2 row by row.
  - Plane, 121 cells:
    - first conditions 74 (q) against 67 (delta), disagreeing in 35;
    - second conditions 59 and 59, coinciding in every cell;
    - both 33 against 13, every delta conjunction being a q conjunction.
  - mode(ℓ₀) = mode(ℓ₀ − φ_L) in every cell under *some*.
  - Four cells have an unmoved mode.
- Findings added later: 2026-09-13.
  - **The user approved revisions.md Q2 option (a) as R14.** §4.1.5 reports the V under both
    read-outs, and no evidence for a missing level is derived from it.
  - **The code edits that print these criteria are open tasks** T0–T8 in
    `agent/history.md` §6.
  - **Preliminary, `agent/audits/2026-09-13-delta-criteria/mode_mechanism_output.txt` (record F4).** The
    utility field splits into B's odd (tilt) and even (width) parts. The width is negative in every
    configuration tested and lowers all-region mass in all 121 plane cells. The tilt moves the mode
    up in every cell where it rises (50); the width moves it down in every cell where it falls (67).
    The crossover is a literal mode near s = 0.94. So criterion (a) reads the peak, which the tilt
    governs near the centre, and q's first condition reads the tail, which the width governs. That is
    why they part.
  - **Eq. (24)'s halving, checked across the plane (record F5,
    `agent/audits/2026-09-13-delta-criteria/halving_check_output.txt`).**
    - The utility coefficients k equal (θ/2)(μ_u + (θ/2)c)/(1 + θ²/2) to 1.2e-15, and sit within 1e-3
      of c/2 in 111 of 121 cells. The worst is (1, 2) at θ\* = −6.51, 17% on the tilt.
    - k and c have the same signs in every configuration.
    - The limit field reproduces the model's mode node and all four verdicts ((a), (b), and both q
      conditions) in all 121 cells and Part D's five rows. F4's reading therefore holds cell by cell.
  - **2026-09-14, Λ = 512 for all five priors (`agent/history.md` §7
    F7).** The delta criteria part from q's on two Part D rows for the first time: under the flat and
    Beta(3,1) priors the q conjunction holds and criterion (a) does not (peaks move up to s = 0.917).
  - **2026-09-15. The criteria are printed, and so is the mechanism under them.**
    - T1 (2718404): Code Cells 2 and 2b, mirrored in E2 and E2b, print per row the modes of ℓ₀,
      ℓ₀ − φ_L and φ_S\* in s, the mode shift in s and in grid steps, the two mode criteria beside the
      two q criteria, the gap between the two largest nodes, and the counts and pairwise agreement. At
      Λ = 8 the pairs agree in 4 of 4 rows; at Λ = 512 the shift criteria agree in 4 of 8 and the
      position criteria in 8 of 8.
    - T2 (5ee04a6): Code Cell 4 prints the same criteria over the 121 cells: 67, 59 and 13 against q's
      74, 59 and 33, the 35 cells where a shift criterion and its counterpart disagree, the four
      unmoved modes, the 5.6e-5 smallest gap, and the floors under both read-outs.
    - T3 (27a4122, prose 5a7bc8e): Code Cell C prints the tilt/width split, the plane counts and
      Eq. (24)'s halving, reported in the new Appendix C §8.
    - T6 (af971c4): Text cell 4 Parts C and D, Text cell 4b and Text cell 6 carry the criteria in
      prose, under C7's names and B10's stance.
    - Every number in this entry's *Evidence* and in the F4 and F5 findings above is therefore printed
      by a cell, and the numbers Q2 and Q6 of `thesis_outline/revisions.md` quote are sourced (C6).
  - **2026-09-23, two measurements read off the executed notebooks for `thesis_outline` 4.4, 5.1
    and B11.** Both are printed; neither is new code.
    - *The five priors at Lambda = 512, from Code Cell 2b's mode block.* The mode position
      criterion is met in all 8 printed rows and the mode shift criterion in 2 (the delta-like
      prior at theta_u\* and at its realizable theta_u). The 8 rows are 5 priors and 3 repeats at a
      realizable theta_u, so a count over rows is not a count over priors. **Both are now printed**
      (see the 2026-09-23 code finding below): over the five distinct priors, one row each at its
      own theta_u\*, **mode shift 1, mode position 5, both 1, against q's 3, 5 and 3**.
  - **2026-09-23, the code change that closed the C6 gap this finding opened.**
    `delta_readout_report` keeps the four verdicts per row and prints a second tally over distinct
    priors beside the row tally, in the same form the q blocks use, plus a line giving how many rows
    repeat a prior at a realizable theta_u and whether each repeat carries the same four verdicts as
    its theta_u\* row (it does, in both cells). The addition sits inside the existing function, so
    I10's rule holds and Code Cell E3's replay needs no new call; it is mirrored verbatim into E2
    (I7). Both notebooks re-executed. The four diffuse priors' peaks
      move **up**, to 0.9072, 0.9168, 0.8966 and 0.9168 from mode(ell_0) 0.5000, 0.5000, 0.2535 and
      0.7465, so **the delta-like prior is the only row at either Lambda whose baseline starts
      inside the cell of *all***, and the only one where meeting the mode position criterion is the
      model's doing rather than the prior's.
    - *The position criteria do part, in exactly one printed row.* This entry's evidence says they
      coincide in every cell of the plane and in Part D's rows, and `revisions.md` Q2 hedges that
      this is "measured, not proved". **Appendix A's sweep contains the row that breaks it**: the
      flat prior at Lambda = 8 and n = 2, theta_L = 1.0986, where the mode position criterion is met
      and the q position criterion is not, P(all-region) = 0.5615. The cell of *all* at n = 2 is
      s >= 0.75, wide enough to hold a majority of the mass below the peak. The hedge is now a fact,
      and it is the n guard of `sections_3-6.md` 4.2 made concrete.
  - **2026-09-23: how the paper reads these two criteria is B11**, not this entry. B8 stays a
    definition.
  - **2026-09-23, the mode is coordinate-dependent (agent, raised with the user; `agent/review_2026-09-23_proof_scope.md` PSF6, PSQ5).**
    "The grid node where the field is largest" is the mode of q in ζ. On the delta-like row under
    *some* it maps to s = 0.94685, outside the cell of *all*; the mode of the same distribution as a
    density over s, which carries the Jacobian 1/s(1−s), is at s = 0.95257, inside it. The mode
    position criterion on that row is met in ζ and not in s. No cell prints the second number.
    Selecting the argmax is also an operation beyond the delta, and its locality is not argued.
    **Extended the same day** (`agent/audits/2026-09-23-mode-coordinate/output.txt`; record PSF9-PSF12):
    read over s, the plane gives mode shift 121, mode position 39, both 39 (against 67, 59, 13 in ζ),
    and 5 of Part D's 9 rows change; in s the evaluation's priors have their modes at the excluded
    endpoints, so the s baselines sit on the grid's edge node. The user holds the question open.

### B13. The mode criteria are read over ζ, and the notebook says why
- Status: Settled
- Decided by: user (2026-09-23), on the evidence of `agent/review_2026-09-23_proof_scope.md` PSF9-PSF14
- Decision: the mode of B7/B8 stays the grid node where φ_S\* is largest, i.e. the mode of q over ζ,
  and Text cell 4 carries a paragraph, "Why the mode is read over ζ and not over s", giving the reason.
- Theoretical reason: φ_S\* is a log-density against the quadrature measure of Eq. (2), uniform in
  ζ. Read over s, a Beta(α, β) peaks inside the scale only when α > 1 and β > 1, so the flat prior
  has no s-peak and Beta(1,3), Beta(3,1) and every Beta(α, 1) peak at an endpoint the open scale
  excludes (Eq. A1); on the grid that is the outermost node, set by Z. Over ζ every Beta peaks inside,
  at log(α/β), where s is the mean α/(α+β) — the two-outcome case of MacKay (1998), read in full
  2026-09-23 (his §2, Eq. 14, and §1: the location of a maximum is not invariant under a non-linear
  reparameterization, and "the '−1' terms ... are artefacts of the choice of basis").
- Implementational reason: none new; the code already reads the argmax over grid nodes (I12).
- Bogacz status: a statistic of the delta read-out; the tutorial has no counterpart (B8).
- Depends on it: B7, B8, B11, B12; Text cell 4's paragraph; outline §3.6 ("the mode is shared, read
  over ζ").
- Evidence: `agent/audits/2026-09-23-mode-coordinate/` (output.txt, z_dependence_output.txt).

### B14. §4.1's hypothesis is global and concerns implicature; strengthening is an additional, directional finding
- Status: Settled 2026-09-30
- Decided by: the **user** (Q44, Q51; R2-70, R2-77, R2-79)
- Decision: H1 states the architecture's claim over its whole domain. Wherever the lexical entries
  hold against the base world prior, above the override threshold (nbtc 6, Eq. 40), the settled mode
  under *some* lies outside the cell of *all*; this is the mode position criterion. One counterexample
  refutes it, since the model is deterministic. The signature of strengthening, the mode shift
  criterion, is reported beside H1 as a directional prediction, not as a second hypothesis.
- Evidence: Code Cell A, `h1_domain_report`. H1 holds over its 50-cell domain at Z = 6 once the grid
  resolves the cell boundary (K ≥ 201); at K = 101, (256, 2048) is a one-node resolution effect. From
  Z = 7 it fails over most of the domain (16, 8 and 5 cells at Z = 7, 8 and 10). What moves the mode is
  the utility field's re-projection, not θ_u's growth (R2-88; see I6).

### B15. §4.2's hypothesis: extreme-favouring, judged on the literal listener against the elicited prior
- Status: Settled 2026-09-30
- Decided by: the **user** (Q45, Q55; R2-71, R2-80)
- Decision:
  - "Extreme-favouring" is this paper's term: movement toward the upper extreme, in the adjective's own
    orientation, relative to the elicited prior. Xiang et al.'s own term is "endpoint-oriented", which
    they apply to thresholds.
  - H1 is judged on q_lit, a qualitative decision, in every condition and at every n of the ladder.
  - Conjectures I and II (formerly H1 and H2, R2-78) motivate the set-up and are not tested.
- Evidence: Code Cell F, block F.8. H1 holds in all four conditions at every n. This is apparent without
  simulation, since q_lit reweights the prior away from a low-end region.

### B16. §4.2's prior is varied once: a uniform prior over the five positions, as a control (block F.14)
- Status: **Settled 2026-10-02.**
- Decided by: the **user** (2026-10-02; `thesis_outline/revision 2.md` §§18.17–18.18, JP-3, R2-168), for
  running §4.2's comparison again under a uniform prior over the five positions, and for the block's
  three parts, proposed by the agent and approved by the user (R2-171): (a) R² at F.3's located fit under both priors, by class and
  image type, for the literal listener, the tempered control and the full network; (b) the fit located
  again under the uniform prior; (c) movement from the uniform prior.
- Decision: every block of Code Cell F but F.14 runs on Experiment 1's elicited prior. F.14 gives every
  item mass 0.2 at each of the five positions, constant in s within each cell of partition R1, and
  repeats the fits and the movement from the prior. It is a control in the sense of B4 and C8, a
  configuration the network is run in, and class (c) of `agent.md` §3.3. It is labelled a control in the
  output.
- Theoretical reason: stipulation (a) of outline §4.2.1 takes the elicited prior as ℓ₀, and outline §2.5
  commits the paper to varying a stipulation where it can be. Xiang et al.'s second elicitation of the
  same image sets, by slider ratings, gave largely uniform priors (their p. 20), which names the
  variation. The ground is stated in the paper, not in the notebook (composition guide, Entry 10).
- Implementational reason: a `prior` keyword, default `"elicited"`, is threaded through `item_network`,
  `settled`, `profile_of`, `class_r_squared` and `locate_fit`, and the item cache is keyed on it. Blocks
  F.1–F.13 print the same 311 lines as before the change.
- Bogacz status: none. No operation of the model changes; the prior enters as ℓ₀, as under A3.
- Depends on it: nb appdx. F §10; outline §4.2.1, stipulation (a).
- Evidence: Code Cell F, block F.14. At F.3's located fit, uniform against elicited: maximum class, full
  network 0.992 against 0.993; minimum class, full network 0.429 against 0.456, by image type 0.069
  (shapes) and 0.824 (artefacts) against 0.094 and 0.879. Located again, the minimum class's full network
  reaches 0.478 at n = 8, Λ = 11.80. Under the uniform prior the full network's mean position in the
  minimum class is 4.58 under both image types, where the data lie at 3.59 (shapes) and 4.42 (artefacts).
- Findings added later: none.

### B17. Experiment 2 is read participant by participant from the authors' file (block F.15)
- Status: **Settled 2026-10-04.**
- Decided by: the **user** (2026-10-04; `thesis_outline/revision 2.md` §§19.4–19.6, R2-183 to R2-185):
  the per-participant data sought (Q153) and downloaded (Q155) to check option (a) of outline §5.3.2;
  the finding put into the paper (Q157); the specification N1 to N4 and OT1-5 to OT1-9 approved (Q159).
  The two readings of the participants who mark only the top image are left open (Q156).
- Decision: `data/xiang_2022/Expt2.adjTVJ.csv`, the authors' file unchanged (CC-BY, OSF nr6a4), is
  vendored beside the item aggregate. Block F.15 reads it and prints (a) the share of responses that are
  intervals [k, 5] in the adjective's own orientation; (b) per item, the total-variation distance of the
  cut distribution to the nearest unimodal one, with its p by 2,000 draws (seed 500); (c) the participants
  who cut at k = 5 on at least half their minimum items; (d) (b) without them; (e) F.12 (c)'s antonym sums
  and (f) F.13 (b)'s empirical literal listener, with and without them. The 48 participant x item cells
  whose participant id recurs are set aside where a participant's five responses are read together.
- Theoretical reason: option (a) of outline §5.3.2 predicts that each item's individual cuts cluster
  about one place, a prediction about individual responses that the aggregate cannot test. The ground is
  stated in the paper, not in the notebook (composition guide, Entry 10).
- Implementational reason: the block reads its own file and runs no model; F.1–F.14 print the same 344
  lines as before. Its mean judgements reproduce the aggregate's `tvj` to 4.5e-7, and its rows for all
  participants reproduce F.12 (c) and F.13 (b), which are its checks.
- Bogacz status: none. No operation of the model changes.
- Depends on it: nb appdx. F §11; outline §4.2.1 (*Individual responses*), §4.2.6 (*Caveats*), §5.1.5,
  §5.2.5, §5.3.2 (option (a)).
- Evidence: Code Cell F, block F.15. Unimodality is rejected for 10 of 24 minimum items and none of the
  72 others; 23 participants (9 of 56 under shapes, 14 of 57 under artefacts) mark only the top image on
  at least half their minimum items and on 95 to 100% of their relative items; without them it is
  rejected for no item, and the antonym sums at positions 1 to 4 are 0.98, 0.97, 0.95, 0.93 (shapes) and
  0.99, 0.97, 0.87, 0.77 (artefacts). §4.2.6's departure stands without them (+0.28, +0.88).
- Findings added later: **2026-10-06, part (g)** (the user, `thesis_outline/revision 2.md` §22.9 Q198 and
  §22.10, R2-217; class (b), reported statistics). The pairs of (e) are read cut by cut: if a minimum
  adjective's truth region were the complement of its maximum antonym's on the same images, a maximum cut
  at k would be a minimum cut at 7 - k. Per image set the block prints the total-variation distance
  between the minimum adjective's cuts and the maximum adjective's cuts so mapped, the share of each
  adjective's cuts at its modal cut, and whether the two modal cuts differ; it lists the sets at a
  distance of at least 0.40 without the participants of (c). Without them: distance 0.06 (shapes, 11
  sets) and 0.35 (artefacts, 12 sets), against 0.15 and 0.48 with them; modal share 0.94 against 1.00
  (shapes) and 0.79 against 0.86 (artefacts); modal cuts differ in 0 of 11 and 3 of 12 sets. No model
  enters; F.1-F.15 (f) print the same 449 lines as before, and the cell now prints 468. The ground is in
  the paper (outline §5.1.3), not in the notebook. Audit: `agent/audits/2026-10-06-asymmetry-types/`
  (twelve shape sets, where the block scores F.12 (c)'s eleven).

### B18. Degen et al.'s two elicited priors are read from the authors' repository when the cell runs (block F.16)
- Status: **Settled 2026-10-06.**
- Decided by: the **user** (2026-10-06; `thesis_outline/revision 2.md` §§22.15–22.17, R2-222 to R2-224):
  the comparison moved into the notebook (Q205, M3); the files read at run time, because the repository
  carries no licence (Q207).
- Decision: block F.16 of Code Cell F reads `priors_gan_smoothed.csv` and `priors_fourstep_smoothed.csv`
  from `github.com/thegricean/wonky_worlds` at commit 827ba46 when the cell runs, and prints, over the 90
  items, the mean expected count under each task, the median and the largest probability of the
  all-state, the number of items in which that probability exceeds one half, and the median and the
  largest difference of the expected counts item by item. The files are **not vendored**: the repository
  has no licence file and the GitHub record gives none (checked 2026-10-06). Without a connection the
  block prints `NOT RUN` and returns.
- Theoretical reason: outline §4.1.1 uses the comparison as a ground for evaluating §4.1 on no elicited
  prior. The ground is stated in the paper, not in the notebook (composition guide, Entry 10).
- Implementational reason: class (b), reported statistics of data; no model enters. The block is the
  notebook's only read from the network. F.1–F.15 print the same 468 lines as before, and the cell now
  prints 479.
- Bogacz status: none. No operation of the model changes.
- Depends on it: nb appdx. F §12; outline §4.1.1 (*No elicited prior*), §1.3.2, §2.5; the reference
  entry Degen (2019).
- Evidence: Code Cell F, block F.16: expected count 10.21 and 10.07 on average, differing item by item
  by a median of 0.91 and at most 3.94 of 15; the probability of the all-state has medians 0.352 and
  0.189 and exceeds one half in 35 and 16 items. The figures equal those of audit
  `agent/audits/2026-09-30-degen-priors/`.
- Findings added later: none.

### B19. The least n at which the mode position criterion is met is printed for every n on a range (block `atoms_threshold_report`)
- Status: **Settled 2026-10-09**, with four choices of the agent that await the user's confirmation (below).
- Decided by: agent, confirmed by user (2026-10-07, `thesis_outline/revision 2.md` §22.28, R2-234: the
  table is to be reported in the paper; 2026-10-09, §22.54, R2-260: the block is to be written and the
  notebook run).
- Decision: Code Cell A's block `atoms_threshold_report` runs every n from 2 to 40 at the settings
  (Λ, Z) = (512, 6), (128, 6), (32, 6), (8, 6), (512, 5), (512, 7), (512, 8), under Part D's four base
  world priors and Text cell 4b's delta-like one, and prints the least n at which the mode of φ_S\* under
  *some* lies outside the cell of *all*; then, at Λ = 512 and Z = 6 for n = 2..12, the status of the
  settled mode and of the literal listener's mode by base world prior, and under the default base world
  prior the mode in s, the lower end of the cell in s, the q-mass on the cell and θ_u\*.
  **The agent's choices, pending the user's confirmation:** the range 2..40; an entry of the lexicon
  holds where the largest leak over the three utterances is below 1/2 (Code Cell 2b's rule; the audit of
  2026-10-07 used *no* and *all* only, with the same asterisks); the q-mass uses the nodes above θ_L
  (`granularity_report`'s convention); the row Z = 8 is printed although the paper does not use it.
- Theoretical reason: none in the notebook, which reports statuses and takes no position (B10). The
  paper's use of the table is in outline §4.1.7 and, when applied, §6.6.
- Implementational reason: `granularity_report` runs a ladder in n, and a ladder brackets a change of
  status (O10). The least n is class (b), a reported statistic of the mode position criterion along n;
  every network the block runs is a respawn at another n, Λ, Z or base world prior, as in
  `granularity_report` and `half_width_report`. No name is added to another cell; the block reads
  `delta_like_row` (Code Cell 2b) and `NODE_SPACING` (Code Cell A).
- Bogacz status: none. No operation of the model changes.
- Depends on it: nb appdx. A (*The least n at which the mode position criterion is met*); outline §4.1.7
  (*The number of atoms*), §0 (the last sentence of the thesis statement), §3.3, §6.7 item 3.
- Evidence: Code Cell A, run of 2026-10-09 (0 errors, 8 figures, 984 s). Least n at Λ = 512, Z = 6:
  7, 8, 7, 8, 10; at Λ = 128: 5, 7, 5, 7, 14\*; at Λ = 32: 3, 5, 2, 6, 17\*; at Λ = 8: 2, 2, 2, 4\*, 19\*;
  at Z = 5, 7, 8 with Λ = 512: 5, 6, 5, 6, 7; 10, 12, 10, 12, 16; 15, 18, 15, 18, 23. In 0 of 35 entries
  is the criterion unmet at a larger n once met. The figures equal those of audit
  `agent/audits/2026-10-07-atoms-threshold/`.
- Findings added later: none.

### B10. The notebooks report the conditions and take no position on what counts as strengthening
- Status: Settled
- Decided by: user (2026-09-14)
- Decision: "we do not take a position that both conditions need to be met to count as scalar
  strengthening. We are just reporting them so that the reader can make their own judgment. (Any
  positions we take would be left to the paper, not the notebook.)" Part C's two conditions (B2) and
  the delta read-out's two criteria (B8) are reported, each and together, as measurements; no text or
  printed line in `main.ipynb` or `appendix_E.ipynb` says that meeting them, or failing them, is or is
  not scalar strengthening.
- Theoretical reason: the notebook is the measurement record; what counts as strengthening is argued
  in the paper.
- Implementational reason: none.
- Depends on it: Text cell 4 Part C (the criterion paragraph, "Neither is sufficient alone", every
  "verdict" and "criterion met"), Parts D and 4b, Text cell 6, Code Cells 2 and 2b's printed lines
  ("a scalar implicature for \"some\" requires a NEGATIVE shift", "the criterion is NOT met", "Part
  C's verdict"), Code Cell 4's summary; `agent/history.md` §6 T1 wording.
- Findings added later:
  - 2026-09-14: the existing prose and printed lines take the position in many places; listed for the
    user, not yet revised (agent/agent.md §5.4).
  - 2026-09-14, the user refined B10: "criterion is kay. Calling it a criterion does not mean we
    commit to this criterion." Naming and wording in C7. Sites revised under
    `agent/history.md` §8.

### B9. Part D's companion at a strong Λ: every prior at Λ = 512, in a cell of its own
- Status: Settled (implementation in progress)
- Decided by: user (2026-09-14), approving S-1 to S-5 and S-7 of
  `agent/history.md` §7
- Decision:
  - A new text cell and code cell ("Text cell 4b", "Code Cell 2b") follow Code Cell 2. They report
    Part D's evaluations with Λ = 512 (B3's Λ = 8α at α = 64) for all five priors and all three
    utterances, each at its own θ_u\* (A9).
  - Part D (Code Cell 2) keeps the four diffuse priors at Λ = 8. The delta-like row, and every block
    that is about it or triggered only by it, moves to Code Cell 2b: the constants and their
    derivation, the Gaussian-at-512 control, the headroom and mechanism blocks, the integrated run and
    the roundoff floor, the delta read-out's realizable rows and boundary check, and the delta-like
    figure (S-2).
  - Code Cell 2b adds two figures at Λ = 512: *no*/*some*/*all* under the Gaussian prior, and *some*
    under all five priors (S-7; reading recorded in the change record, agent, pending user
    confirmation).
  - The change precedes `delta_criteria_printing.md` T1, which then prints criteria (a) and (b) in
    both cells (S-5).
  - The argument of Parts C and D and Text cell 6 is rewritten after the code, against its outputs
    (S-6).
- Theoretical reason: the delta row alone carried Λ = 512, so Part D's table mixed two lexical
  strengths; and at Λ = 8 the diffuse priors override the entries for *no* and *all* (max leak up to
  0.91), so those columns partly measure the override that B3 says a probe must avoid.
- Implementational reason: panels and counts within one cell share one Λ.
- Bogacz status: no new operation; reported statistics of Eqs. (12), (15)–(16) as in B2 and B7.
- Depends on it: Text cell 4 Parts C and D, *Integration cost and conditioning*, Text cell 6, E.1's
  delta-like relay bound; B3, B7, B8, I10.
- Evidence: `agent/audits/2026-09-14-strong-lambda/` (F1–F8 of the change record).
- Findings added later:
  - 2026-09-14, prose pass (change record §6). **Agent drafts, pending user confirmation:** Part C's
    first commitment restated as "strengthening is relative to the prior and to the strength of the
    entry together"; two new reserved positions (the leak of *all* under the Gaussian prior at Λ = 8;
    q's conjunction against the delta read-out's peak under flat and Beta(3,1)); Part C's closing
    claim re-scoped to three of five priors at Λ = 512. Nothing here changes a settled decision.
  - 2026-09-14: **all of the above confirmed by the user**, together with the change record's T1
    implementation choices and the S-7 reading. The user added B10.

### B11. The two criteria are keyed to different parts of the construction
- Status: Settled as the **paper's** position, and stated there as a conjecture. It is an
  interpretation of B2's and B8's criteria, and changes neither. The notebooks take no position
  (B10) and are untouched.
- Decided by: user (2026-09-23)
- Decision: under guarding premises on n (and, by the same guard, on Z):
  - **Consistent shift is conjectured to be a consequence of an alternatives level**, which this
    implementation lacks. The shift criterion is met here only where the prior already puts mass on
    the all-region; it is the fragile one of the two under the five priors; it is where the two
    read-outs part; and its floor in Lambda falls with prior concentration where the position
    criterion's rises. A drain keyed to the alternative rather than to prior mass is what would
    detach it from the prior.
  - **Shift does not stand as the criterion of scalar strengthening independent of position.** The
    conjunction of B2 stands; the fragility of the shift is not itself the finding, and the paper
    does not fall back on the shift alone.
  - **Position is mostly a consequence of the architecture this implementation instantiates.** A
    mode is what commitment 3 says the system carries, so where the settled field peaks relative to
    the cell of *all* is a question this architecture answers natively, in either read-out. A shift
    is a difference of two normalized masses against a baseline, which binarity does not remove and
    no single level carries as one unit (the fourth qualification of `sections_3-6.md` 5.1).
- Theoretical reason: the two criteria are stated on different objects. One reads the settled
  field's own peak; the other compares two read-out masses against a baseline. A16's position on
  the read-outs and A17's locality argument both bear on which of the two the construction supplies.
- Implementational reason: none. **No level is built, and nothing measures what one would do.**
- Bogacz status: not an operation.
- Depends on it: `thesis_outline/sections_3-6.md` 5.1 (the five-move bullet), the central claim,
  4.2's pointer, 4.4's baseline bullet, 4.5 and 6.
- Evidence, all printed and all recorded under B8:
  - the plane, Code Cell 4: the shift criteria disagree in 35 of 121 cells, the position criteria in
    none; the position criterion holds in 59 cells under both read-outs, the shift in 74 (q) and
    67 (mode);
  - Code Cell 2b: the read-outs' shift criteria disagree in 4 of 8 rows, their position criteria in
    none; mode position 5 of 5 priors, mode shift 1 of 5;
  - Code Cell 2b's baseline columns: four of the five priors already meet the position criterion
    through ell_0 alone, so the claim is sourced on the delta-like row and on the plane's band, not
    on Part D's diffuse rows;
  - Code Cell 4's floors: past alpha = 256 the position criterion is unreachable on the grid, so
    meeting it is neither common nor cheap;
  - Appendix A: one row where the two position criteria part (flat, Lambda = 8, n = 2), which is
    why the third clause is stated as a reading of the measurements and not as a property of the
    criteria.
- Guard carried with it wherever it is stated: **where the baseline already meets a criterion,
  nothing is shown by the model meeting it.**
- **Fourth clause, added by the user 2026-09-23: what the conjecture is worth as motivation.**
  - **The complexity saving is the primary motivation for the alternatives level, and R2 stands**
    unchanged. The reason is epistemic: the saving is derived from the construction and depends on
    no prior data, so it survives a change of data.
  - **The conjecture is the secondary motivation.** The measurements show the shift criterion is
    inconsistent *in this model*, which has no within-trial competition; "inconsistent without
    within-trial competition" is the conjecture, not the measurement.
  - **A shift after the level is built would be welcome, not required.** No obligation of Sec. 5.1
    is contingent on it.
  - **Whether scalar implicature must entail a shift beyond a position change is not settled, and
    the obstacle is what the quantity is rather than what instruments reach** (the user asked for
    this to be verified; the agent's verification is the finding below). The reason the shift is
    wanted is in the first instance introspective, which is a real datum about the explanandum and
    not one that outranks a motivation needing no datum at all.
- **Finding, 2026-09-23 (agent): the verification the user asked for, and the one narrowing it
  needs.** The claim checked was that the quantitative evidence which would establish whether
  scalar implicature must entail a shift is beyond elicitation or current technology.
  - **Upheld in the form that does the work.** The shift compares two distributions over the scale
    with the prior held fixed. The settled belief is elicitable (Xiang et al., 2022, whose graded
    five-point judgments this dissertation already runs against; Chemla & Spector, 2011, for graded
    interpretation judgments as a method). The prior is elicitable (Degen, Tessler & Goodman, 2015;
    Cremers, Wilcox & Spector, 2023). **The literal listener is not.** It is defined by holding the
    prior and the truth conditions fixed while removing the pragmatic computation, and no
    behavioural condition instantiates that: a "literal" condition in the literature manipulates the
    speaker's epistemic state, which changes the inference rather than suspending it, and returns a
    rate rather than a distribution over the scale. Geurts & Pouscoulous (2009) show how far a
    measured rate moves with the task it is collected in. In every probabilistic account that has
    one, the literal listener is computed from an elicited prior and a stipulated semantics, which
    is what it is here too (A3, B1, Sec. 4.1: q_lit is a fixed point of this network).
  - **Two things strengthen it.** Degen et al.'s *Wonky worlds* shows the prior is revised by the
    utterance, so "held fixed across both" is not innocent even where the prior is measured. And a
    reported literal-versus-pragmatic gap is a model output compared with data, not a measured
    difference of two belief states.
  - **The narrowing.** Do not write "beyond any current technology". A literal *reading* can be
    manipulated experimentally, and the objection to those designs is not precision but that the
    condition is a different pragmatic state, not the absence of one. The durable claim is that
    **the baseline is a modelling construct rather than an observable**, so any empirical shift
    claim is relative to a stipulated semantics and an elicited prior. This is stronger than an
    instrument claim, which would invite waiting for better instruments; no advance changes what
    the quantity is.
  - **Not claimed:** that the shift is unmeasurable in principle, or that studies using an
    ignorant-speaker or task manipulation are uninformative. They are informative about interpretive
    differences between conditions; they do not deliver the literal listener.
  - Applied in `thesis_outline/sections_3-6.md` Sec. 5.1 (the frame and the fourth bullet) and the
    central claim, as PP10 of `revisions.md` Sec. 11.
- **2026-09-23: the third clause is now the constructive claim's lead, under B12.** B11 stays the
  reading; B12 is what the paper does with it, and the measurement that made it quotable.
- **2026-09-24, "natively" narrowed (user ruling RVQ4, `agent/history.md` §20 RVF4).** The outline's reason
  that position is native — "a mode is what commitment 3 says the system carries" — predated the
  2026-09-23 posterior/read-out repair. The construction infers a field configuration; locating
  that field's peak is a further operation (§5.6's open question on the read-out). Move 3 of §5.1
  and the central claim now say position is what the architecture "comes closest to supplying", at
  the cost of locating a peak. The reading itself is unchanged.

### B12. The constructive claim leads with the position criterion, baseline cells left out
- Status: Settled for the paper. It changes **no criterion and no measurement**: B2, B8 and C7 stand
  as written, and the notebooks take no position (B10).
- Decided by: user (2026-09-23), approving the rewrite after the reach of it was set out
- Decision: the constructive claim of `thesis_outline/sections_3-6.md` states first **what the
  network carries where its own baseline does not already carry it** — the all-region out of the
  majority, and the settled field's peak out of the cell of *all* — and states the unconditioned
  counts (three of five priors, 33 cells, and the delta read-out's one prior and 13 cells) after
  them, marked as counts in which the prior is doing part of the work. Sec. 4.4 turns on the
  delta-like row, Sec. 4.5 leads with the two conditioned counts, and Sec. 6 item 3 follows.
- Theoretical reason: B11 and the guard carried with it. Where the baseline already meets a
  criterion, nothing is shown by the model meeting it; four of the five priors already meet both
  position criteria through ell_0 alone, at either lexical strength. Conditioning on the baseline
  failing is that guard turned into a positive measurement, and it also settles the objection that
  the position criterion is cheap: it is not met unaided in these cells, and past alpha = 256 it is
  not reachable at all.
- Implementational reason: the counts were not printed, so C6 barred them from prose.
  `plane_summary` now stores `prior_mode_outside` beside `mode_outside` and prints both counts
  (see the finding below). Code Cell 4 is not mirrored into `appendix_E.ipynb`, so E2, E3 and E4
  are untouched and only `main.ipynb` was re-executed.
- Bogacz status: not an operation; reported statistics of Eqs. (12), (15)-(16) as in B2 and B8.
- Depends on it: the central claim, Sec. 4.4's opening and its delta-like bullet, Sec. 4.5's
  leading bullet and its floors bullet, Sec. 6 item 3, the Tier A row for the criterion.
- Evidence (Code Cell 4, printed 2026-09-23): of the 121 cells, q_lit holds at least half the
  all-region in 77 and the settled belief holds less than half in 15 of those; ell_0 peaks inside
  the cell of *all* in 66 and phi_S\* peaks outside it in 9 of those; the 9 are a subset of the 15;
  the q shift criterion is met in all 15 and the mode shift criterion in all 9. Alpha runs 16 to
  128 over the q count and 32 to 128 over the mode count. Part D's instance is the delta-like row
  of Code Cell 2b: q_lit 0.9568 to q_H 0.4351, peak 0.9852 inside to 0.9468 outside.
- **Why the rewrite was taken, and a correction to the first version of this entry
  (2026-09-23, same day).** This entry first recorded that the strongest reason was Z robustness:
  the shift criterion empties faster than the position criterion under the half-width, 113, 74, 24,
  0, 0 against 76, 59, 48, 25, 12, so a position-led claim would be the one surviving a wider grid.
  **That reason is wrong, and the cell added for Z shows it.** Those are the *bare* counts. The
  counts this claim actually quotes are conditioned on the baseline failing, and they run **32, 15,
  0, 0, 0** and **22, 9, 0, 0, 0** over Z = 5, 6, 7, 8, 10, which is no better than the
  conjunction's 68, 33, 0, 0, 0. **Nor could it have been**: carrying a criterion the baseline fails
  entails a shift, so a conditioned count is bounded above by the shift count, and the shift count
  is already 0 by Z = 7. What survives a wider grid is the bare position count, and that is the one
  A16's rule bars from carrying a claim, since the baseline is doing the work in it.
  **The rewrite stands on the grounds it was argued on**, none of which was Z: B11's reasons, which
  are printed, and the guard that nothing is shown by a criterion its own baseline meets. The
  Z argument was never in any section, so nothing written has to change; what changes is this
  entry, and Sec. 4.5 now states that 15 and 9 are Z = 6 figures.
- Not claimed: that the conjunction is abandoned. Sec. 4.2's criterion is unchanged and the
  unconditioned counts are still reported, in the same paragraph.

---

## C. Conventions that constrain claims
- **2026-09-24, B12's object is now the demonstration's result (C10).** The central claim was
  reframed by the background's three questions (user). The constructive claim keeps its name, its
  lead and its counts unchanged, and now sits under *What the demonstration shows*, after the three
  answers and the main demonstration; the alternatives level follows it as a proposal, not a thesis.

### C1. No Gricean reference frame
- Decided by: user (2026-09-07)
- Results are stated in the model's own terms. Naming a contrasted position is allowed, attributed
  precisely: within-trial computation over alternatives is neo-Gricean (Horn 1972; Gazdar 1979;
  Levinson 2000; Sauerland 2004; Geurts 2010), not Grice (1975).

### C2. The θ_u = 0 case is named for its parameter
- Decided by: user (2026-09-07)
- "The θ_u control" / "the tempered control", never "the truth-conditional baseline".

### C3. Three objects kept apart
- Decided by: user correction (2026-09-11)
- q_lit: θ_u = 0 and σ_S → ∞, field ℓ₀ − φ_L. Tempered control: θ_u = 0 at the model's σ, field
  ½(ℓ₀ − φ_L), the model's start. The model: θ\*. Never "the control" unqualified.
- Findings added later: 2026-09-13, q_lit is "the untempered literal listener" where the prose
  called it "the untempered literal posterior" (A16; wording proposed as `d9_delta_readout.md` DEC5,
  confirmed by the user 2026-09-13). At the first mention of *literal* the prose states, in one
  sentence and without further explanation, that what it denotes here is distinct from what it
  denotes in the RSA and Gricean literature (user, 2026-09-13).

### C4. Naming
- Decided by: not recorded (settled 2026-09-07)
- θ_L, never β (collides with `beta_world_prior`). F is Bogacz's negative free energy, maximized.
  Subscripts capitalize exactly when the level is field-valued (L, S; not y, u). κ_y = BᵀWφ_L is the
  lexical projection; c_y = BᵀW(ℓ₀ − φ_L) is Appendix B's.

### C7. The four criteria's names, the stance sentence, and two words not used
- Status: Settled
- Decided by: user (2026-09-14)
- Decision:
  - The first criterion (B2's first condition, B8's (a)) is **the shift criterion**; the second (B2's
    second, B8's (b)) is **the position criterion**. Where the read-out has to be named: **the q shift
    criterion** (Δ_some < 0), **the q position criterion** (q_H(all | some) < ½), **the mode shift
    criterion** (mode(φ_S\*) − mode(ℓ₀) < 0), **the mode position criterion** (mode(φ_S\*) outside the
    cell of *all*).
  - Calling them criteria does not commit the notebooks to them (B10).
  - The words "condition" and "verdict" are not used in the notebooks, for consistency of word choice.
  - Where the prose took a position ("we take …"), it reads, in the user's words: "the reader, in
    accordance with their own judgement, may take satisfaction of the disjunction, the conjunction,
    either one of the two alone, or even neither criteria as scalar strengthening. This notebook takes
    no position on how the criteria should be interpreted." (The instruction wrote "nether"; read as
    "neither".)
- Depends on it: every site of `agent/history.md` §8 §2; printed lines of Code Cells
  2, 2b and 4 and of E2, E2b; decisions B2, B8 keep their historical wording.
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.3–16.5, R2-68, R2-69; S4-T1).** "q criteria" became **mass criteria**:
  the mass shift criterion, the mass position criterion and the mass conjunction. This holds in the
  outline, the notebook's markdown and comments, and, since 45fea0e, its printed labels. "Peak"
  became **mode**, or "global maximum" or "local maximum" where it is not the field's mode. No
  criterion or conjunction is named bare (S4-4).

### C8. "Control" names a manipulation of the model; an algebraic one is a counterfactual manipulation
- Status: Settled
- Decided by: user (2026-09-15)
- Decision: both kinds are controls in nature. The notebooks keep **control** for a manipulation of
  the model, a configuration the network is actually run in with a parameter held off its learned
  value: Part C's θ_u control, Text cell 5's θ_u = 1 tables, the μ_u settings, the m = 1 basis. A
  quantity built by algebra on settled fields, which no setting of the model produces, is a
  **counterfactual manipulation**: Appendix C §8's two single-part fields, the tempered control plus
  the tilt part alone and plus the width part alone.
- Theoretical reason: none. The distinction is for the reader (the user: "for the sake of not
  confusing the reader").
- Implementational reason: `agent/agent.md` §3.3 keeps q_lit, the tempered control and the model apart, and
  B4 lists the retained fixed-θ_u controls in `agent/history.md` §3 §5.C. A
  field that is the tempered control plus part of the utility field would take a third name
  confusable with the second, and would enter that list without matching any run.
- Bogacz status: naming convention; no operation.
- Depends on it: Appendix C §8's prose, Code Cell C's printed block, E14's classing.
- Evidence: no setting of θ_u, Λ, μ_u or B makes the network settle on either field; each is
  φ_S\*(θ_u = 0) plus one column's share of Eq. (23)'s utility field.

### C9. The design strategy is determinacy, and it is named with that word
- Status: Settled
- Decided by: user (2026-09-24): the four points are the user's; the wording below is the agent's
  review of them, which the user approved ("Draft it in that form").
- Decision: `thesis_outline/sections_3-6.md` opens §3 with the strategy. At each choice Bogacz's
  construction leaves open, the architecture takes the option that makes its result **determinate**:
  linear-Gaussian maps, a field-valued situation level (A21), and θ_u\* as the reported parameter
  (A9). The chain is field → linearity → concavity → unique fixed point in closed form. The costs
  are named: representation (A21), timescale (A11), locality at m > 1 (A12, the relay), and the
  halting question (A19, D12).
- Wording that follows from it: never "maximally"; never "deterministic" for the property, since
  Bogacz's dynamics already are; "approaches", not "converges", for Eq. (20)'s flow; the halting
  problem's cause (batching, O2) is stated without calling it a dissolution (A19's 2026-09-22
  ruling); the stipulations that still shape results are listed (Z, n, the uniform ensemble, the
  realizable θ_u's tolerance, the read-out).
- Theoretical reason: the user's; the review corrected four points against the record — the
  causal order (concavity comes from linearity, which the field preserves: Text cell 3 §8.1), the
  name of the choice (the field, A21, is not the ζ coordinate, B13), the halting cause (D12), and
  "maximally deterministic" (overclaims, and names the wrong property).
- Implementational reason: none.
- Bogacz status: framing; the divergences it summarizes are D1, D4, D12, D13.
- Depends on it: `thesis_outline/sections_3-6.md` §3's opening; §§3.4, 3.6, 5.3, 5.6 carry the costs.
- Findings added later: **2026-09-24, the motivation (user).** The available facts do not settle
  which choices within the framework give the best-fitting, most predictive representation of the
  process; the dissertation is agnostic among them, and trying them all would be better. It starts
  from the most determinate set. Agent's adjustments, named to the user: the reason is
  **methodological**, not theoretical or empirical (a determinate model's predictions can be checked
  and its failures traced to the configuration), which reconciles "no principled reason to have
  chosen otherwise" with a rule for where to start; "always" and "most" scoped to this dissertation
  and the choices it considered; and two consequences added — every result is conditional on the
  choices, and each alternative is a comparison still owed. Wording rule: never call a choice
  forced or optimal.

### C10. The thesis is the answer to the background's three questions; scalar implicature is the main demonstration
- Status: Settled
- Decided by: user (2026-09-24); the draft is the agent's, approved by the user
- Decision: the dissertation's thesis is its answer to the three questions the background opens
  with — what computational constraint scalar resolution might obey (locality, generative); whether
  it is one pass (co-determined given the clamped entry, answered at this architecture's scope:
  the question asks *is*, a demonstration answers *can be*); and whether its patterns can be
  algorithmic-level peculiarities (yes, for strengthening without alternatives, extreme-favouring by
  parity, and the semantic/pragmatic division). Scalar implicature through the present
  implementation is the **main demonstration**, and §4.2's scale classes a second, smaller one. The
  alternatives level is **a proposal the first answer motivates, not a second thesis**.
- Theoretical reason: the background already frames the dissertation by the three questions and
  closes on one architecture answering them together; the outline's central claim had instead
  opened on the demonstration's result alone, so the two outlines announced different
  dissertations. A question is not a thesis, so the thesis is the answers; the modal wording of the
  first and third questions suits a demonstration, and the second's is answered at scope.
- Implementational reason: none. No notebook, cell or number changes.
- Bogacz status: not an operation.
- Depends on it: `thesis_outline/sections_3-6.md` *Central claim* (rewritten 2026-09-24) and §6 (to
  follow); B12, whose "constructive claim" is now the demonstration's result; R2 and B11, whose
  ordering of the level's two motivations is kept inside the proposal.
- Evidence: `agent/history.md` §21 (the instruction, the constraints the draft kept,
  the draft as approved).
- Findings added later:
  - **2026-09-24, the standing qualification restated positively (user).** The user asked what the
    point of the research is if it makes no claims about human processing. The old wording ("not
    about what human processing contains") undersold it and sat against §5.7's predictions. It now
    says the claims bear on human processing in three ways — what it **need not** contain to produce
    the effect, what it **would** contain if it runs an algorithm of this kind (§5.7), and what
    constraint it **might** obey — and not on what it **does** contain. Applied to the central claim,
    §5.1's closing bullet and the background's closing bridge. **Not repeated in §6** (user: it is
    made elsewhere).
  - **2026-09-24, the semantic/pragmatic division is not resolved at this phase (user).** "A
    resolution to that question is only after we unclamp level L." While φ_L is clamped, a semantic
    value exists before pragmatic influence by construction, so the third question's third
    sub-question waits on φ_L being inferred. The central claim answers the third question for two
    of its three patterns and says the division waits on the next phase; background §2.6 no longer
    says the demarcation problem is answered from joint settlement; §6 drops the bullet. §1.5's
    diagnosis (the dispute's criteria presuppose staging) is kept, since it resolves nothing.
  - **2026-09-24, §6 applied (user approved).** The conclusion is organized by the three answers:
    the constraint; joint settlement (the second answer's name, now also in the central claim and
    background §2.6); two patterns as algorithmic-level peculiarities (implicature without explicit
    competition and strengthening only in part; extreme-favouring, with the Xiang et al. comparison);
    the proposal. No standing qualification (user). Word table: §6 265 → 350, total 6,725 → 6,810.
  - **2026-09-24, the second answer is a negation (user).** "Joint settlement is NOT one pass. So
    the answer is negation." The decision's gloss above, "whether it is one pass (co-determined …)",
    read as if joint settlement answered yes; the agent had taken "one pass" to mean "not staged".
    **One pass** is a single forward sweep — a semantic value computed and a pragmatic one computed
    on it, which a staged pipeline is — and joint settlement is recurrent, so the answer to "Is
    scalar resolution one pass?" is **no**, at this architecture's scope (a demonstration answers
    that it need not be). The central claim and §6 item 2 now say so; the background's Opening is to
    define "one pass" before the question uses it.
  - **2026-09-24, the name and what settles jointly (user).** "One pass" is renamed **a single
    feedforward pass** (the question now asks "Is scalar resolution a single feedforward pass?"; the
    agent added "pass" for grammar). What joint settlement claims is φ_S and φ_u settling together,
    **not** φ_L with φ_S, since L is clamped. Two background sites said otherwise and are corrected:
    the closing bridge ("settles a lexical entry and a world prior jointly") and §1.8's bridge to
    Part II ("compete in a single density rather than in sequence"; the competition in one density
    stays, the settlement is now φ_S with φ_u, the entry clamped).
  - **2026-09-24, the definition corrected (user).** "A single feedforward pass computes successive
    linguistic representations in sequence" — the representations being the lexical, situational
    and utility ones. The agent's definition above ("a semantic value, then a pragmatic one computed
    on it") was inaccurate and is superseded. With φ_L clamped, only the first step is sequential;
    the answer is no because φ_S and φ_u then settle together. Applied to the central claim and §6
    item 2.
  - **2026-09-24, the semantic/pragmatic sub-question belongs to the second question (user).** It
    was listed under the third. Moved in the central claim (answer 2 now carries it, not resolved
    at this phase; answer 3 answers its two sub-questions) and in the background's Opening, which
    was rewritten the same day to carry C10 and C11: the thesis as the answer to the three
    questions, scalar resolution and scalar implicature defined before the questions use them, the
    single feedforward pass defined in question 2, the division posed and left open there. Background
    §2.6 now answers **no** outright; the closing bridge states the demonstrated result as
    implicature without explicit competition and names the division as open. Background target
    4,160 → 4,235 (Opening 245 → 320).

### C11. Scalar resolution, scalar implicature, scalar strengthening: three terms, kept apart
- Status: Settled
- Decided by: user (2026-09-24)
- Decision: **scalar resolution** is picking a value on a scale; **scalar implicature** is a
  peculiarity of scalar resolution, the position — for *some*, the resolved value outside the region
  of *all* — tested by the position criterion; **scalar strengthening** is a proposed mechanism that
  yields scalar implicature, tested by the shift criterion, whose shift is its **signature and not the
  mechanism itself** (tempering shifts mass by a finite variance alone; amplification under θ_u
  counts as strengthening only where it produces the shift). §4.1.2's conjunction is implicature
  reached by way of strengthening. This model's route to implicature is **without explicit
  competition**, never "without alternatives": the exposure ensemble {χ, ker χ} is a set of
  alternatives, used across trials through θ_u\* (A14, A18).
- Theoretical reason: the literature uses strengthening and implicature interchangeably, the
  strengthened meaning being the implicature's content; the dissertation tests the two apart, so its
  words must keep them apart. Cited constructs of other works (a strengthened parse, local
  strengthening, the strengthened interpretation) keep their authors' terms.
- Implementational reason: none. No code cell prints either word.
- Bogacz status: not an operation.
- Depends on it: background §1.1 (the definitions), the opening's first sub-question, §§1.3, 1.5, the
  closing bridge; outline central claim, §§3.6, 4.1, 4.1.2, 5.1, 5.7, §6; `main.ipynb` Text cell 4,
  including B10's stance sentence, now "… or even neither criteria as scalar implicature" (the
  user's sentence, one word changed with the user's approval). C7's criterion names are unchanged.
- Evidence: `agent/history.md` §21 §7, the site list.

### C12. The architecture's prior over the world scale is the "base world prior"; no bare "the prior"
- Status: **Settled 2026-10-06.**
- Decided by: the **user** (2026-10-06; `thesis_outline/revision 2.md` §§22.18–22.20, R2-225 to R2-227):
  "we want to align all references to the base world prior with the coined term 'base world prior'";
  "ell_0 is fine, but where possible change 'the prior' to ell_0 to avoid confusion with other priors.
  Make sure you verify which prior does each 'the prior' refer to, and avoid any such usage because it is
  ambiguous."
- Decision: in the outline and in `main.ipynb` (text cells, comments, docstrings and printed lines), a
  reference to the architecture's p_0 reads "base world prior", or the symbol ell_0 where the log field is
  meant and p_0 where the distribution is meant. A bare "the prior" is not written. Other priors are
  named: RSA's world state prior, the listener's prior, a Bayesian prior, an elicited prior, the
  terminating prior (mu_u), Bogacz's prior over v. In §4.2 and Appendix F the data object is the
  "elicited prior", which stipulation (a) takes as the base world prior.
- Implementational reason: table headers keep their column widths, so the name column of a table of base
  world priors is headed `p_0`, and derived headers follow (`E[s] p_0`, `q_lit-p_0`, `ell_0 mode s`). In
  Code Cell F the row label of three tables is `p_0`; the data key `["prior"]`, which reads the column
  of `xiang_items.csv`, and every identifier (`base_prior`, `beta_world_prior`, `BASE_WORLD_PRIORS`,
  `prior_variation_report`) are unchanged.
- Bogacz status: none. No operation of the model changes; every printed number is unchanged.
- Depends on it: every text cell and code cell of `main.ipynb`; the outline throughout.
- Evidence: `agent/audits/2026-10-06-notebook-moves/` (`ep_bwp.py` for the outline, `nb_bwp.py` for the
  text cells, `nb_bwp_code.py` for the code cells), each with every was/now pair.
- Findings added later: none.

### C6. Every number the prose quotes is computed by explicit code and printed by a code cell
- Decided by: user (2026-09-13)
- A number computed off-notebook, or only by a script recorded in a change record, does not count
  as sourced. Supersedes the allowance of I8.
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.19, R2-96; the user).** Exception: a number computed from another source's
  data (Degen et al.'s repository, in §1.3) is not printed by the notebook. The prose cites the source,
  and a committed audit script computes the number (`agent/audits/2026-09-30-degen-priors/`). Recorded
  in `agent/agent.md` §3.3.

### C5. Reader-facing text
- Decided by: not recorded (set 2026-09-07); punctuation 2026-09-08; spacing and numbering chosen by
  the user 2026-09-09
- No changelog prose or references to earlier versions. No dashes as sentence punctuation. Every
  list loose. Equation numbering scheme as in `agent/agent.md` §2.5. Code comments short, pointing to the
  markdown.
- **Finding, 2026-09-22: this entry regresses silently, and had.** The 2026-09-08 pass took the
  notebooks to zero dashes as sentence punctuation. An edit pass on 2026-09-22 found **35 em dashes**
  in `main.ipynb`'s markdown (cells 4, 6, 12, 14, 16, 20, 22) and **50 ASCII ` -- `** across both
  notebooks' code, plus **six changelog sites** in the mirrored comment blocks of Code Cell 2 and E2
  ("THAT FAILURE IS FIXED", "used to be enough", "briefly was not", "the boundary still exists").
  Nothing errors when this drifts and no check covered it, so it accumulated across every cell
  written since. **Sweep for it whenever prose is added**, with the three counts below; every list
  was still loose and no trailing whitespace had returned, so those halves of the entry held.

  ```python
  # C5 sweep: sentence dashes and changelog prose in a notebook
  import json, re
  nb = json.load(open(NOTEBOOK))
  whole = "\n".join("".join(c["source"]) for c in nb["cells"])
  print("em dashes", whole.count("\u2014"),
        "| ' -- '", len(re.findall(r"(?<= )--(?= )", whole)),
        "| changelog", len(re.findall(r"used to be|no longer (?:is|marks)|briefly was not"
                                      r"|an earlier version|still exists|was described as", whole)))
  ```

  Two cautions learned applying it. A replacement is **chosen per site** (colon, comma, semicolon,
  parentheses, or a recast), never global. And five of the ASCII sites sit inside `print` strings, so
  fixing them **changes stored output and needs both notebooks re-executed**; the other forty-five
  are comments and docstrings and do not.
- **Finding, 2026-09-22: §N.M means a headed subsection, and three sites used it for a list item.**
  Text cell 3's headed subsections are §§1-9 with §§8.1-8.6 and §§9.1-9.3 beneath them; there is no
  §3.3 and no §4.2. Three references used §N.M for "item M of the numbered list in §N" instead:
  Text cell 4 Part C's "(§3.3)" for the utility basis, item 3 of §3, and Appendix D §§3 and 5's two
  "§4.1.2" for g_L, item 2 of §4. The content was right and the pointer was unfollowable, which is
  composition guide Entry 5c: the notation was never declared and it collides with the real
  subsection numbering, so a reader who follows §4.1.2 finds nothing and cannot tell whether the
  reference or their reading is at fault. All three now read "Text cell 3 §N, item M".
  **This is the agent's reading of an undeclared convention, not the user's ruling** (agent/agent.md
  §3.1); it is recorded here rather than as its own entry because reader-facing text is what C5
  covers, and because there is no C5a in the ID scheme. Bogacz's own sections keep the "his §5.1"
  form and are untouched.

---

## I. Implementation

### I1. Closed-form θ\* and fixed points where integration is infeasible
- Status: Settled
- Decided by: **agent, adopted of necessity (2026-09-11, D5); not separately confirmed by the user**
- Decision: θ\* from Eq. (B2); fixed points from Eqs. (15)-(16). The dynamics are integrated only
  where feasible (I2), and the output says which configurations those are.
- Theoretical reason: §8.6 makes the closed forms exact.
- Implementational reason: |θ\*| reaches 1.2e4 on the plane and the φ_u rate 3.5e7 under the flat
  prior; the flow from 0 cannot be integrated to θ\* (F15).
- Bogacz status: surrogate for Eqs. (18)-(20), see D7.
- Evidence: T8 runs one criterion-meeting case end to end with nothing in closed form (F29).

### I2. FEASIBLE_STIFFNESS = 1e3
- Status: Settled
- Decided by: **agent, pending user confirmation** (T2, 2026-09-11)
- Decision: `settle()` integrates where λ_max(H) ≤ 1e3 (about 8 s per inference), else reads the
  closed form.
- Implementational reason: run time.
- Evidence needed: that no verdict depends on the threshold's exact value. Not recorded.

### I3. Stopping tolerance = DERIVATIVE_TOLERANCE_PER_RATE x lambda_max(H)
- Status: **Revised 2026-09-21** (user). Was a fixed 1e-9 from 2026-09-13 (T11), which superseded
  1e-10. The *principle* is unchanged and is the whole reason for the revision.
- Decided by: user (2026-09-21), on the measurements in `agent/history.md` §16
  H12-H18
- Implementational reason: 1e-10 sat inside the roundoff floor, so step counts were decided by
  roundoff (F34); a tolerance must sit **above** that floor. What was not known in 2026-09-13 is
  that **the floor is not a constant**: it is 4.547e-13·λ_max(H), flat to four significant figures
  from θ_u = 13.4 to 61.3. So a fixed tolerance keeps a shrinking margin — 12.2 floors at λ = 181,
  1.8 at λ = 1206, none above λ = 2177 — and F34's own pathology returns: at λ = 1206 the stopping
  step already moved **31 steps** under a change in θ_u of one part in 1e15. Keying the tolerance
  to λ_max(H) holds the margin fixed at 12.1 everywhere, and the drift measures **0**.
- The old constant is not discarded but derived: 5.5e-12·λ_max is 1e-9 at λ = 182.
- λ_max(H) is not a quantity from outside the system. `fast_time_constant` already computes it, and
  the architecture's timescale commitment is stated in terms of it (τ_error ≤ τ_state/(4λ_max(H))),
  so if this keying were illegitimate, D4 would be too.
- Consequence for the checks: the settled state is accurate to **about the tolerance**, hence
  scaling with λ, so the specification checks can no longer use a constant either. They compare
  against `TOLERANCE_MARGIN` = 2 multiples of the tolerance actually used (user's cap, H18),
  replacing three fixed 1e-8 thresholds that had 2.2x headroom at the evaluation network and failed
  outright at θ_u = 52. Measured ratios: 1.00, 1.00, 1.00, 0.04.
- The old note that the state was "two orders inside the specification checks' 1e-8" was optimistic
  even then: 1e-9 against 1e-8 is one order, not two.

- **Prose that quoted the old tolerance, found and fixed 2026-09-22.** Re-keying the tolerance left
  three live quotations of the fixed-1e-9 regime, none caught when I3 was applied:
  **Text cell 4** said the two integrated rows agree with Eqs. (15)-(16) "to 1.0e-9 and 9.9e-10"
  (now 4.5e-09 and 1.2e-09); **Text cell 6** said the two integrable cells agree "to 9.95e-10,
  which is the tolerance the integration stops at" (now 1.48e-09); and `revisions.md` §8's source
  table still listed 9.98e-10. Both notebook passages now also say **why** the figure differs
  between rows — the tolerance is keyed to lambda_max(H), so it is a property of what is being
  integrated rather than a constant — which is what stops the number going stale the same way
  again. `agent/agent.md` §3.3 gains a C6 sweep for exactly this failure: a number that *was* printed and
  silently stopped being printed.

### I4. dt = τ_ε/2 with τ_ε from `fast_time_constant()`
- Status: Settled
- Decided by: agent, implementing A11 (2026-09-11); not recorded as separately confirmed

### I5. 1e-12 zero band for sign counts on the plane
- Status: Settled
- Decided by: **agent, pending user confirmation** (F24, 2026-09-11)
- Implementational reason: the α = 1024 row is saturated roundoff at learned θ\*.

### I6. Grid K = 101, half-width 6; world state in ζ = logit s
- Status: Settled
- **2026-09-29 (the user, Q34, Q35; R2-58, R2-59).** The construction's Gaussians are over field amplitudes, so continuity of the world scale is a stipulation (motivated by one scale representation for quantifiers and gradable adjectives), and logit is a further stipulation; an unbounded coordinate is not forced (corrects R2-46, the agent's framing). The reflection-symmetry motivation for logit is dropped.
- Decided by: not recorded
- Decision: the world state is carried in ζ = logit s on a fixed trapezoidal quadrature grid of
  K = 101 nodes over [−6, 6]. Both notebooks use these defaults everywhere and vary neither.
- Theoretical reason: none recorded. ζ ∈ ℝ is unbounded, so **any** half-width is a truncation, and
  Appendix A fixes only a lower bound on it, θ_L < Z, so that *no*'s exclusion leaves a node
  unexcluded. Nothing fixes 6 in particular.
- Implementational reason: none recorded.
- **2026-09-28, the coordinate's status and reason** (revision 2 R2-46, R2-50; text cell 3 §1). That
  the state needs an unbounded coordinate is forced by the construction; that it is logit is a
  stipulation. Decided by: agent, confirmed by user (2026-09-28). Reasons: translating by θ_L in ζ
  multiplies the odds, so the threshold is a log-gain; the reflection s ↦ 1 − s is ζ ↦ −ζ, so the two
  ends are treated alike; log-odds is the standard coordinate for a proportion. Text cell 3 §1 no
  longer calls Eq. (1) "not a modelling assumption".
- Bogacz status: not an operation; the grid discretizes the integral, not the state.
- Depends on it: every reported quantity, since B is ζ and ζ² orthonormalized on [−Z, Z] and ℓ₀ is
  renormalized on the truncated grid.
- Evidence: **`agent/audits/2026-09-23-grid-half-width/` and E17, and they do not discharge what this
  entry needs.** `agent/agent.md` §3.3 makes the half-width a class (d) implementation constant, which
  requires evidence that the results it supports do not depend on its exact value. That evidence was
  never recorded — this entry held a title, a status and nothing else until 2026-09-23 — and the
  audit shows it would not have been produced: §4.1.5's conjunction runs 68, 33, 5, 0, 0 of 121 cells
  over Z = 5 to 8, and Z = 6 sits about half a unit below the turn. **The constant therefore fails
  its own class's requirement**, which is recorded rather than repaired: the verdicts are reported
  under §4.1.2's widened guard instead.
- Findings added later:
  - **2026-09-23, later the same day: this entry now has printed evidence, and it still fails its
    class.** Appendix A's cell prints the four criteria and Code Cell 4's plane at Z = 5, 6, 7, 8,
    10, and Code Cell 2's specification check prints the contrast with K. So the class (d)
    requirement is now *testable from the notebook* rather than only from an audit, and the test
    comes back the same way: the conjunction runs 68, 33, 0, 0, 0 over the ladder. **The constant's
    failure is documented in the notebook itself**, which is the useful outcome; the entry is not
    repaired by it and the verdicts stay reported under §4.1.2's guard.
  - 2026-09-23 (E17). What the verdicts track is **Z − θ_L**, the *all*-cell's width in log-odds,
    not Z and not n separately, so this entry and §4.1.2's n guard are one question. Appendix F's
    claims are unaffected because R² over profiles is a correlation; §§4.1.4–4.1.5's are affected
    because an absolute mass threshold over a truncated cell is not.
  - **2026-09-24, the K half: no cell re-evaluates the criteria at another node count, and the
    plane counts move with it** (agent, raised with the user; `agent/audits/2026-09-24-node-count/`,
    read-only, scripts not in a cell, so every number here is class (e) for prose). Where K has been
    varied before: Code Cell 2's specification check (E[s] only, the default prior, K = 51 to 801:
    |401 − 801| = 1.7e-03); Code Cell 2b's boundary check (the delta-like row's peak at 201, 401,
    801); Code Cell A's `peak_locality_report` (neighbour-rule agreement at 101, 201, 401); and the
    Z ladders, where K moves with Z at fixed spacing and so varies truncation, not accuracy.
    - **Part D:** all four criteria unchanged in all nine rows at K = 101, 201, 401, 801, 1601;
      P(all) moves at the percent level (delta-like 0.4351, 0.3625, 0.3977, 0.4157, 0.4248).
    - **The plane:** q conjunction **33, 36, 36, 34** and mode conjunction **13, 15, 15, 15** at
      K = 101, 201, 401, 801; the mode conjunction stays a subset of the q conjunction at every K.
      Five cells account for it, all moving from not met to met: (α 16, Λ 128) meets the mode
      conjunction at every finer K; (256, 2048) sits at P(all) = 0.5051 at K = 101 and meets both
      conjunctions at every finer K (0.36 to 0.46); (4, 64) and (8, 32) carry q shifts of about
      ±5e-3 whose sign changes with K, the O(h) step artefact of Code Cell 2's check; (1024, 1024)
      has a q shift at the 1e-12 zero band (I5), counted at finer K.
    - So §4.1.5's 33 and 13, and every place they are quoted, are **K = 101 counts**, conditional on
      the node count by a few cells as they are on Z (E17) — at K = 101 the q count sits at the low
      end of the range the finer grids give. Not applied anywhere; the user decides (agent.md §5.4).
    - **The coarse end, which the user asked for (2026-09-24): where results stop tracking the
      fine grid** (`coarse_ladder_output.txt`, `coarse_ladder_smooth_output.txt`; odd K only;
      agreement cell by cell with K = 801, whose own disagreement with K = 401 is 119–121 of 121).
      K = 101 and 81 (spacing h = 0.12, 0.15; 26 and 21 nodes in the cell of *all*) sit at that
      floor, with Part D 36 of 36 statuses. K = 61 (h = 0.2) is the first where Part D flips (33 of
      36). **Below that the counts are governed by where the nodes fall against θ_L = 2.944, not by
      the model**: every K with a node at ζ = 3.0, just inside the cell (41, 25, 21, 17, 13, 9, 5),
      inflates P(all) and empties the q conjunction (0 at K ≤ 21 of that group), while K without
      one (51, 31, 15, 11, 7) gives 32–39, close to the fine grid for the wrong reason. The smooth
      mask (sharpness 0.1) does not cure it: the criteria themselves cut at θ_L (the all-region mass,
      the mode position), and a mask width of 0.1 is below the spacing there. So what the ladder
      measures below K ≈ 81 is the discretization of cut-based statistics, not a representational
      minimum of the model; isolating the latter needs statistics that do not depend on node
      placement against θ_L (for instance θ_L held on a Voronoi boundary at every K). Not applied.
  - **2026-09-24, printed (NK1): the K half now has a cell, and two corrections to the finding
    above.** Code Cell A's `node_count_report` prints the floor, both ends and the smooth-mask
    control; every number above reproduces, so the finding moves from class (e) to sourced for
    prose. (1) **Seven** plane cells change status at some finer K, not five: the audit checked
    q shift, q position and the two conjunctions, and (α 16, Λ 32) and (α 32, Λ 8) move in mode
    position and mode shift alone. (2) **The node-at-3.0 account is incomplete**: K = 101, 81 and 61
    also carry a node at ζ = 3.0 and track the fine grid. The column that sorts the coarse rungs is
    the grid's **lower edge** of the all-region, the first node inside minus half the spacing (the
    trapezoidal weights, Eq. 2): below θ_L the q conjunction runs 33, 32, 29, 24, 9, 0 as the gap
    grows (K = 101, 81, 61, 41, 25, 21, then 0 on every such rung); 0.056 above it, 32 to 39 on every
    such rung. At that fixed offset, agreement still falls with the spacing (q shift 116 of 121 at
    K = 51, 76 at K = 7), so placement does not account for all of it. The user ruled (NK-D1) that
    the lower bound is **suspected, not established**, and §4.1.2's guard stays with n and Z.
  - **2026-09-24, the grid as a function of n: proposed, not implemented (user).** §5.5 proposes
    that (K, Z) be set by n jointly, and says this phase does not implement it because the
    evaluations do not need it. Evidence for the second half, class (e) and not quoted:
    `agent/audits/2026-09-24-node-count/n_by_K_output.txt`. Appendix A's n ladder at K = 101 agrees
    with K = 801 in 30 to 32 of its 32 statuses per rung, although the all-region holds 26 nodes
    at n = 10 and 1 at n = 201; holding 21 nodes in it would need K = 39747 at n = 201, which is
    why the proposal is joint. The constants stay as this entry states them.
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.7, §16.13; R2-79, R2-88).** Z = 6 is not a safe constant for §4.1's
  global H1, which holds over its domain only at Z ≤ 6. At Z = 6 it needs K ≥ 201 for one cell. The
  mode moves through the utility field's re-projection on the wider grid. At Z = 7 that is the basis's
  re-orthonormalization; from Z = 8 the wider domain enters the projection as well. θ_u*'s growth plays
  no part. Printed by Code Cell A (`h1_domain_report`); stated in outline §§4.1.0 and 4.1.3.

### I7. Appendix E's E2 mirrors main's Code Cell 2, verified by E3
- Status: Settled
- Decided by: not recorded (structure of 2026-09-08)
- Coupling rules in `agent/agent.md` §2.

### I8. Appendix C and D numbers come from a recorded script, not a cell
- Status: Superseded by C6 and I10 (2026-09-13)
- Decided by: T5.1 decision in `agent/history.md` §3; who made it not recorded
- The script is recorded verbatim in reach.md §7.1, and covers Appendix C §6 and Appendix D §1
  only. See E7.

### I9. Remaining implementation constants
- Status: Settled
- Decided by: not recorded
- Decision: τ_θ = 20, with 60 updates in the learning probe and 25 in Part A (the values
  Appendix B and Part C quote); `max_time` = 1000 in `infer`; `learn_theta_u`'s default of 50
  updates; bisection brackets and iteration counts (θ\* 1e-3 to 1e6 in 120 steps; the override
  threshold 1e-3 to 1e7 in 90; the criterion threshold 60 steps and 200 ray checks); Part A's test
  tolerances (1e-8, 1e-10, 1e-5, 1e-4, 5e-3); the K ladder 51 to 801 with smooth sharpness 0.1;
  `verify_samples` = 6; `MU_SENSITIVITY`; the radii and sectors of the μ_u plane.
- Evidence that results do not depend on the exact values: τ_θ sets the rate only (Eq. 20); for
  the rest, not recorded.

### I10. Where the numbers of C6 are printed
- Status: Settled; amended in part by I11 (2026-09-14)
- Decided by: agent, confirmed by user (2026-09-13); proposed as DEC3 of `agent/history.md` §2
- Decision: numbers quoted in Text cells 4 and 5 are printed by Code Cells 2 and 3, inside the
  functions whose output they belong to. Each of Appendices A–D is followed by its own code cell
  (Code Cells A–D; Code Cell A also prints Text cell 3 §2's numbers about g_y). Numbers Appendix
  E.1 quotes that E2 does not print are printed by Code Cell E4.
- Implementational reason: additions to Code Cell 2 go inside existing functions, so Code Cell
  E3's replay needs no new calls; each addition is mirrored into E2 verbatim.
- Findings added later:
  - **2026-09-23: the half-width's numbers, and where each went.** Three cells gained blocks, on
    the rule that each reports the Z dependence of its **own** statistic. Code Cell A takes the four
    criteria and Code Cell 4's plane, because Appendix A already owns the cell of *all* from the
    n end and the guard is one interval with two ends. Code Cell 2's `check_specification` takes
    the K-against-Z contrast, because the K half of Text cell 3 Sec. 1's claim was already a check
    there and this is its other half; it is mirrored into E2 (I7) and both notebooks were
    re-executed. Code Cell F takes F.10, because R² is its statistic and the machinery for it is
    there. Code Cells A and F are not mirrored, so E3's replay is unaffected by either.
  - **F.10 carries its own check**: it rebuilds only the Voronoi node masks per grid, and its
    Z = 6.0 row must reproduce F.3's model column, which is how a wrong rebuild would show.
  - **2026-09-23, Z7: Code Cell A's plane block also counts the reversals**, the cells where the
    mode conjunction holds and the q conjunction does not, at each half-width. Sec. 4.5 argues from
    the delta conjunction being a **subset** of the q conjunction rather than from the size of the
    gap, and a difference of two counts does not establish a subset relation; the reversal column
    does, and it is zero at every rung.
  - **2026-09-23, PS11: Code Cell A takes the neighbour-comparison counts** (agent's placement,
    confirmed by user 2026-09-24). `peak_locality_report` counts, under *some*, the local maxima of
    φ_S\* and ℓ₀ and checks the two neighbour rules against the argmax, over Part D's nine rows on
    this cell's Z and n ladders and at K = 101, 201, 401, and Code Cell 4's plane at every Z; then a
    control of Beta(1, β) priors. Code Cell A, not Code Cell 2, because the counts run over this
    cell's ladders, need Code Cell 2b's rows (Code Cell 2 runs before 2b), and Code Cell A has no
    mirror, so E2, E2b and E3 are untouched. Appendix A's closing paragraph describes the block,
    and Text cell 4 points to it.
  - **2026-09-24, NK1: Code Cell A takes the node-count ladder** (agent's placement, confirmed
    by user 2026-09-24). The same rule: the four criteria and the plane along the third grid axis sit
    beside their ladders in n and Z, and the block needs Code Cell 2b's rows. Code Cell 2's
    refinement check stays with E[s]; Code Cell A has no mirror, so E2, E2b and E3 are untouched.

### I11. Code Cell 2b, its mirror, and how E3 finds both
- Status: Settled
- Decided by: agent, confirmed by user (2026-09-14; S-3 and S-4 of
  `agent/history.md` §7)
- Decision:
  - The cells B9 adds are named "Text cell 4b" and "Code Cell 2b" (anchors `tc4b`, `code2b`), so no
    later cell is renumbered. Numbers Text cell 4b quotes are printed by Code Cell 2b.
  - `appendix_E.ipynb` mirrors Code Cell 2b verbatim as Code Cell E2b. E3 replays both and diffs each
    against main's stored output: Code Cell 2 as before (four inserted checks, the pass count),
    Code Cell 2b with no difference allowed.
  - E3 matches its baselines by `# === Code Cell 2:` and `# === Code Cell 2b:`, since "Code Cell 2b"
    also begins with the old prefix `# === Code Cell 2`.
  - E4's relay bound takes the delta-like row explicitly, since Part D's rows no longer include it.
- Implementational reason: amends I10's "E3's replay needs no new calls". E3 keeps its coverage of
  every moved block, including the integrated run, where the relay's path differs.
- Depends on it: agent/agent.md §1 (cell maps) and §2 (couplings 1, 2, 7).

### I12. The mode is the first node of an argmax, and the gap is printed
- Status: Settled
- Decided by: agent, confirmed by user (2026-09-15)
- Decision: the mode of a field is `torch.argmax`, which takes the **first** node when two nodes tie.
  Every block that reports a mode also prints the gap between the two largest values of φ_S\*, so a
  tie would print as 0. Observed smallest: 3.4e-3 over Part D's rows at Λ = 8, 7.8e-3 over Code Cell
  2b's rows, 5.6e-5 over the plane.
- Theoretical reason: none. B7 defines the mode as the largest node and is silent on ties.
- Implementational reason: a tie has to resolve somehow, and B8's mode shift criterion is a strict
  node comparison, so in a tie the tie-break would decide the criterion. Printing the gap makes the
  rule's reach visible instead of assumed.
- Bogacz status: statistic of the delta read-out (his Eq. 34); no counterpart in the tutorial.
- Depends on it: B8's two criteria; Code Cells 2, 2b, 4 and C.
- Evidence: the gaps printed in those cells; `agent/audits/2026-09-13-delta-criteria/output.txt`.

### I13. χ_some is built as the complement of χ_no, not from a margin of its own
- Status: Settled
- Decided by: user (2026-09-16), after the agent reported the divergence
- Decision: `exclusion_indicator` gives *some* no margin of its own. E_some is the complement of E_no
  (Eq. 5), so χ_some = 1 − χ_no, in the step branch and the smooth branch alike. *no* and *all* keep
  their own margins and the shared strict test. Applied to `main.ipynb` code cell 1 and to
  `appendix_E.ipynb` Code Cell E1, which carries a verbatim copy.
- Theoretical reason: Eq. (A1) writes E_some ↦ {ζ ≤ −θ_L}, **non-strict**, because Appendix A's
  Voronoi reading puts the threshold at half a cell and gives the boundary to the endpoint's cell.
  The complement form realizes that exactly, and makes χ_no + χ_some = 1 hold at every node — the
  identity Appendix C §2 and Eq. (C1) rest on — by construction rather than by coincidence.
- Implementational reason: the previous form built *some* from the negated margin of *no* and applied
  the shared `margin > 0`, which yields the **strict** ζ < −θ_L. A single shared comparison cannot
  express Eq. (A1)'s mix of one closed and two open regions; taking the complement keeps one
  comparison and one smooth map while matching Eq. (A1). In the smooth branch the two forms differ
  only as 1 − σ(x) against σ(−x), worst 2.22e-16.
- Bogacz status: no counterpart (input encoding), as A2.
- Depends on it: Eq. (6) and χ_y everywhere; Eq. (C1) and Appendix C §§2, 4; Code Cell 4's override
  threshold table; Text cell 6's quoted θ_u\* range.
- Evidence: `agent/audits/2026-09-16-exclusion-complement/`. Acceptance PASS: step branch identical over
  3000 shipped configurations, smooth branch within 2.22e-16, *no* and *all* bit-identical. At the
  one reachable coincidence χ_some goes 0 → 1, χ_no + χ_some = 1 becomes exact, and the Eq. (C1)
  residual falls from 3.0e-02 to 3.3e-16.
- Findings added later: 2026-09-16 (agent), **the change was not output-neutral, contrary to the
  agent's first report.** `override_threshold`'s `boundaries = (1.0, 2.0, 3.0)` puts θ_L = 3.0
  exactly on node 25 of the K = 101 grid, the only such coincidence anywhere in either notebook. The
  θ_u\* printed for that row moved 14946.06 → 14937.23, and Text cell 6's quoted range moved from
  "13378 to 14946" to "13378 to 14937". **The new value is the correct one**: the old was computed
  with χ_some = 0 at a node where Eq. (A1) requires 1. Every other printed line in both notebooks,
  and every figure, is unchanged.

### I14. The computational complexity is the simulation's, stated in Θ where tight and O where not
- Status: Settled
- Decided by: user (2026-09-24), except the three parts marked as the agent's below
- Decision:
  - **Scope.** The analysis is of the **simulation**: the serial arithmetic `code cell 1` performs, in
    K, m, |Y| and θ_u. It is not a complexity of the architecture, and the text says which of its
    quantities are also the architecture's: the size, Θ(K + m) units and Θ(Km) connections through
    B, and the settling time in units of τ_φ. The user asked "(correct?)"; the answer, given in
    chat before any work, was "mostly, with that qualification" (agent.md §5.4).
  - **Notation.** Θ wherever a tight bound is shown; O only where the upper bound alone is. The
    totals are O because the Euler step count is; the breakdown gives each part.
  - **Placement.** `main.ipynb` Appendix G (cell 24) and Code Cell G (cell 25), References moving
    to 26. The outline carries one bullet in §5.5's numerical-substrate group and a Tier C entry,
    no new section. The evaluation harness's own runtime is not analysed. §5.1's O(n) against
    O(log n) is a claim about an architecture not built and is left out.
  - **Name.** "Computational complexity"; "realizability" stays O7's settling-cost sense.
  - *Agent's, pending user confirmation:* (i) the step-count ladder holds θ_u **fixed as a
    control** (B4) at 2, 5, 10 and 20, since θ* cannot be set; (ii) κ(H) = λ_max/λ_min is named
    the **condition number** and kept apart from Text cell 4's stiffness ratio, with "condition"
    used only in that term (C7, with Text cell 3 §2's "condition number 21.0" as precedent);
    (iii) the wall clock is printed behind `cost:` and quoted by no sentence as a figure.
- Theoretical reason: the dissertation's cost arguments (§4.1.6, §5.3) are about the architecture;
  a complexity that did not say whose it is would let a serial machine's step count be read as a
  demand on the modelled process. Eq. (G1) is what separates the two: N = (settling time in τ_φ) ×
  8λ_max(H), and only the second factor carries θ_u².
- Implementational reason: N is data-dependent; its lower bound needs the start to excite the
  slowest mode, which Code Cell G shows for every run it prints and nothing guarantees in general.
- Bogacz status: no operation is added. Code Cell G rebuilds H as `stiffest_state_rate` does, as a
  diagnostic, and checks the two agree.
- Depends on it: `main.ipynb` Appendix G, Code Cell G; `sections_3-6.md` §5.6 and Tier C; §5.4 (A22).
- Evidence: `agent/history.md` §19, CX-F1 to CX-F8; Code Cell G's output.
- Findings added later: 2026-09-24 (user), **the scope bullet's gloss was wrong, and so was the
  theoretical reason above.** There are three things, not two: the **process**; the
  **architecture**, an algorithm claimed to represent the process; and the **simulation**, one
  instantiation of the architecture. The simulation therefore represents the process through the
  architecture, and its cost represents the process's cost. What the scope bullet gets right is
  that the complexity is this instantiation's: the simulation is not the only instantiation of the
  architecture, nor the architecture the only representation of the process, so Appendix G's
  complexity must not be read as the architecture's unique complexity. What it got wrong: it
  classed the size and the settling time as "the architecture's", took a parallel instantiation to
  be the architecture, and gave as the reason that a step count must not be read as a demand on the
  modelled process. Applied (CX6): Appendix G's opening now says the counts represent the process's
  cost through this instantiation and are not the architecture's complexity, and attributes each
  quantity to the equations every instantiation shares or to this instantiation's choices; §3's
  closing paragraph attributes the θ_u² in N to the separation commitment 7 requires and the
  constant 8, the step and the stopping rule to this instantiation; the §5.5 bullet follows.
  - 2026-09-24 (agent, at the user's instruction: CX5), **the avoidable Θ(K³) is gone.**
    `stiffest_state_rate` found λ_max(H) by a dense eigendecomposition of the (K + m)-square H, twice
    per inference. It now computes it blockwise: H couples φ_S to φ_u only through W^{1/2}B, so it
    splits into one 2 × 2 block per eigenvalue γ_j of BᵀWB (entries a = 1/σ_L + 1/σ_S,
    −θ_u√γ_j/σ_S, 1/σ_u + θ_u²γ_j/σ_S) and acts as a elsewhere; λ_max(H) is the largest block root.
    **Exact for every σ and every B**, so the method is not narrowed (the task's second requirement);
    Θ(Km²). Checked against the dense matrix to 2.1e-15 over 1,080 configurations in a scratch probe
    (K 11–201, m 1–3, five σ settings, orthonormal, random and rank-deficient bases, θ_u 0 to
    1407.77) and to 9.8e-16 and 9.6e-16 over the 45 + 90 Code Cell G prints. Applied to `code cell 1`
    and E1 by lifting (coupling 9). Appendix G §1 gains the blockwise form (unnumbered), §2's row
    becomes Θ(Km²), Eq. (G3) becomes O(Km(m + (θ_u² + 2) log(a/tol))), and the §5.6 bullet follows.
  - **2026-09-24 (agent, confirmed by user 2026-09-24; from an external review; `agent/history.md` §20 RVF6, RVF7), two corrections to §3's
    analysis, neither moving a result.** (i) `infer` updates the error units first and the states
    from the updated errors, so a step is not forward Euler on the combined system. Per eigenvalue λ
    of H the implemented step is a 2 × 2 map of determinant 1 − dt/τ_ε and trace
    2 − dt/τ_ε − dt²λ/(τ_ε τ_φ); under `infer`'s guards both factors are real and in [0, 1). Its slow
    factor predicts Code Cell G's measured decay to within 0.0002 in every row (1.0333 against
    1.0334 at κ = 6), which the leading-order 1 − 1/(8κ) did not; Code Cell G prints it, and the code
    comment in `infer` (main and E1) now argues from the recurrence. Eq. (G2) is unchanged, as the
    leading order. (ii) "n enters only through θ_u\*" was too strong: at θ_u = 5 and K = 101, n = 2,
    10, 100 give 5,296, 5,314, 5,103 steps at the same spectrum and the same start derivative a,
    because the lexical field sets the slowest mode's share a₁ (7.47, 8.12, 3.04), and
    log(a₁/tol)/(−log μ₁) + 10 reproduces each count to within one step. Code Cell G block 2b prints
    it; Appendix G's opening and §3, and the §5.6 bullet, say so.

### I15. The progress report is generated from the outline and is never edited by hand
- Status: **Settled 2026-10-09**, with choices of the agent that await the user's confirmation (below).
- Decided by: agent, pending user confirmation (the instruction: 2026-10-09,
  `thesis_outline/revision 2.md` §22.59, R2-264).
- Decision: `agent/audits/2026-10-09-progress-report/outline_to_tex.py` reads
  `thesis_outline/integrated_outline.md`, applies seven deletion rules (each anchor must occur exactly
  once), converts the result to `thesis_outline/progress_report/integrated_outline.tex` and compiles
  the file. The outline is never written. A change to the report is a change to the script or to the
  outline. **The agent's choices, pending the user's confirmation:** deletion rules D5 and D6 (editing
  notes that the instruction did not name); margins of 1 inch; "1.5 paragraph spacing" read as half a
  line of space between paragraphs; 11 pt; footnotes and tables in smaller type at their own line
  spacing; a table of contents; the PDF is left untracked.
- Implementational reason: no LaTeX distribution is installed. The script is given the path of a
  `tectonic` binary and of a package cache, and compiles offline; table widths are measured by a first
  compilation and stored in `table_measurements.json`.
- Depends on it: the .tex file and the PDF are stale after any change to the outline, until the script
  is run again.
- Evidence: revision 2 §22.59 (checks).

---

## O. Open decisions

### O1. What fixes the scale's resolution, and so θ_L
- Status: **Settled 2026-09-21** as far as this phase goes, and **dissolved for the next one**.
- Decided by: the **user** (2026-09-21), in two parts.
  1. **This phase does not answer it, and does not need to.** The question is what fixes the
     resolution for a predicate whose atoms are unstable, and no such predicate is a modelled case
     here (the modelled classes are the two absolute ones, R17/S-2). The implementation stipulates
     n = 10, and §5.2's instantiation n = 4, and both are stipulations, said to be such.
  2. **A later phase does not fix it at all.** The resolution is **not a parameter to be chosen**:
     it is a **read-out of a learned θ_L**, recovered by Eq. (A5), n = (e^{θ_L} + 1)/2. This phase
     cannot learn θ_L, because Eq. (A4)'s gradient vanishes identically while ε_y ≡ 0 (φ_L is
     clamped); unclamping the utterance level is what sets θ_L running, and the resolution is then
     whatever the learned threshold implies, per predicate. Stated as the position for the next
     phase, not as a result of this one.
- **Naming, decided in the same breath.** δ and n are **the same quantity** (n = 1/δ), and δ is
  **our own name, not Xiang et al.'s** — their models are LG, QF and ST, and none of them uses it.
  So the dissertation keeps **one name, n**, with a two-part gloss: the atoms a counting predicate
  resolves, and the distinguishable steps of a scale where no count exists, in which case n need not
  be an integer. Eq. (A6)'s separate δ form goes. Tasks: `agent/history.md` §14
  (N0–N8). The clash with the **delta read-out** (A16, B7) is a second reason: "delta" already names
  the posterior of the construction.
- Appendix A derives θ_L from the scale's resolution, ς(−θ_L) = 1/2n (Eq. A5). The implementation
  takes n = 10.
- Findings added later: 2026-09-15 (agent), **this decision is consequential, not cosmetic.** Probing
  n while holding everything else fixed (O10, `agent/history.md` §9
  F9) crosses criterion readings: under N(0,1) the q shift criterion for *some* is unmet at
  n = 2…20 and met at n = 50, and under Beta(3,1) the q position and mode position criteria are
  unmet at n = 2, 3 and met at n ≥ 4. So what fixes *n* also fixes which side of a crossing the
  reported criteria sit on. n enters only through θ_L = log(2n − 1); K does not track it (I6).
- **The reporting exists, 2026-09-22 (T14–T16).** That this decision is consequential is no longer
  a record-only finding: **Code Cell A** prints all four criteria at every (n, Λ, ℓ_0), Appendix A
  states it, and §4.1.2 carries it into the paper as a guard on how the verdicts are read, with a
  clause in §5.2. This is why O1 must be **labelled a stipulation wherever n is used** — n = 10 in
  the implementation, n = 4 in §5.2's instantiation — and it is the reason the label is not
  cosmetic. What the reporting does **not** do is bear on part 1 or part 2 of this decision: it
  says the choice matters, not what should fix it (T15's constraint).

### O2. The exposure distribution p(y) is uniform, and the paper says so
- Status: **Settled 2026-09-21**
- Decided by: the **user** (2026-09-21), choosing option (a) of the four put to them: stipulate
  uniform and label it, rather than argue it from a principle, fit it to corpus frequencies, or
  add a sensitivity sweep.
- Decision: p(y) stays **uniform**, and every result is reported at uniform exposure, said to be a
  **stipulation of this phase** and not a finding. No number moves, since uniform is what the code
  already does.
- **The user's reason, and it holds exactly.** "Essentially the same philosophy as fixing all σ at
  1." Text cell 3 §3 item 3 fixes every σ at 1 because **this phase implements no precision
  inference**, and 1 is the multiplicative identity, so every connection carries equal weight; the
  log σ terms are kept in the objective "only to mark where a later precision-bearing version would
  reintroduce them". Uniform p(y) is the same move for exposure: **this phase models no exposure
  statistics**, so every utterance carries equal weight, and in both cases the stipulated value is
  the one that makes the quantity vanish from the formula — σ = 1 makes ε_y = r_y and the log σ
  terms constant; uniform p(y) makes 3·E_{p(y)}[c_y] the bare sum Σ_y c_y of Eq. (B3).
- **One asymmetry to state, not to hide.** σ is a variable in the code with a default of 1; p(y) is
  not a variable at all, being implicit in the batched sum, so a later frequency-bearing phase adds
  a weight vector where a precision-bearing phase only changes defaults (D11 for σ ≠ 1).
- Theoretical reason: A14 — implicature through θ_u is conventionalized, so the exposure ensemble is
  the mechanism, and its weights are a claim about what a listener hears. This phase declines the
  claim rather than inventing frequencies for it.
- Depends on it: every θ_u\*, hence every reported result; §5.7's prediction that exposure frequency
  shifts strengthening, which is now explicitly a prediction **about departures from the stipulated
  uniform**; Appendix B's "prior over utterances" sentence; O8, which asks the same question about
  ensemble **membership** for §5.2's predicates and inherits this principle.
- **What is not claimed.** Nothing here measures how far a non-uniform p(y) would move θ_u\* or the
  criteria. Code Cell B's *ALTERNATIVE SPACES* block varies ensemble **membership** (θ_u\* from
  −11.2844 for *no* alone to −65.7004 for *all* alone, −28.4375 for the three together), which is
  not the same probe. The sensitivity sweep of option (d) was considered and **not** adopted.
- Tasks: `agent/history.md` §15 (X0–X5).

### O3. The outline pointer for the cost of realizability
- Status: **Settled 2026-09-22** (user). The condition this was left open on is met: the settling-cost
  argument now has a destination. `thesis_outline/revisions.md` §5 Item 2 specifies **§5.3
  (Realizability, halting, and the plausibility commitment)** with content — the cost that rises
  while the verdict stands still, what halts the flow, why θ\* stays the commitment, and A19's
  demotion with D12's unsettled locality violation.
- **What is settled is the question, not the wording.** The pointers **stay bare** and that is now
  the ruling rather than a holding position: Text cell 4's *"left where it is posed, in the
  background outline, and not pursued in this notebook"* and Appendix A's equivalent do not gain a
  section number, because **§5.3's body is still unwritten** and the notebooks do not cite thesis
  sections that do not yet exist. When §5.3 is drafted, giving the pointers a number is an ordinary
  editorial step, not a reopening of this decision.
- **Finding, 2026-09-22: the notebook was citing two thesis sections anyway.** This entry's
  principle is general ("the notebooks do not cite thesis sections that do not yet exist"), and an
  edit pass found two sites past it, both written before the ruling landed: Appendix B's *alternative
  spaces* section, "Under the level **§5.1** proposes", and Appendix F §5's close, "**§5.2** is where
  the dissertation says what it makes of them". Both are now bare, naming the level and the
  dissertation without a number. **The ruling reads as being about Text cell 4's and Appendix A's
  pointers, and it is not** — it governs every thesis-section reference in either notebook, so check
  all of them, not the two the entry names.
- **Ruling, 2026-09-22 (the user): an outline body does NOT count as drafted.** §5.3's body was
  written into `thesis_outline/sections_3-6.md` on 2026-09-22 (revisions.md §5 item 2), and the
  agent asked whether that met the condition above. It does not: **"drafted" means the prose, not
  the outline entry specifying it.** The pointers therefore **stay bare** — Text cell 4's "left
  where it is posed, in the background outline, and not pursued in this notebook" and Appendix A's
  equivalent are unchanged, and no cell cites a §5.3. The condition is unchanged and still stands;
  what is now settled is what satisfies it. Revisit when §5.3 exists as prose.
- **What closing it costs, stated plainly:** nothing is verified by this. The destination is a
  specification, not a section, and the argument §5.3 will make still owes the locality case D12
  records as unsettled.
- The complexity point (seconds of settling are an implausible cost) belongs to the outline's
  hypothesized alternative representation level (`sections_3-5_outline.md` 3.4, 3.4.3, 5.3). The
  pointer from `main.ipynb` stays bare until the background outline is finalized (reach.md A11).
- Findings added later: 2026-09-13, Appendix A's pointer to the alternatives level is bare on the
  same rule (A17).
- Findings added later: 2026-09-13 (agent), the outline is now `thesis_outline/sections_3-6.md` and
  the section numbers above no longer apply. Neither current outline contains the settling-cost
  argument this pointer defers to: §5.1's complexity case concerns branching, not settling time. The
  planned §5.3 of `thesis_outline/revisions.md` would supply the target. The pointer stays bare, and
  the term itself is O7.

### O5. Appendix B's sign sentence
- Status: **Settled** (user, 2026-09-13; record `agent/history.md` §1). Opened
  2026-09-13 from `agent/history.md` §2 F2.
- Decision: the counterfactual is both signs reversed, c_y → −c_y, maximizer +28.4375. Appendix B now
  reads "were both signs reversed the maximizer would be +28.437".
- Appendix B says that "were the two signs reversed the maximizer would be +22.578". Code Cell B
  prints: both signs reversed gives +28.4375 (the exact symmetry); ℓ₀'s sign reversed alone gives
  +22.5779; φ_L's sign reversed alone (the coupling ℓ₀ + φ_L) gives −22.5779. The sentence is left as
  written until the user restates what it should claim.

### O6. Does a relay as fast as the error units keep F monotone?
- Status: **Settled for now** (user, 2026-09-13; record `agent/history.md` §1).
  Opened 2026-09-13 from `agent/history.md` §2 F8.
- Decision: Eq. (E6) keeps τ_r ≤ τ_ε, and E.1 states the exception: at equality F is monotone under
  *some* only. E.1 also states what a strict bound would require: the largest τ_r/τ_ε at which no
  step of F decreases under any utterance, measured at every θ_u and prior claimed, with the bound
  placed at or below it (not measured). E.2 and E.3 now claim stability, not monotonicity, for a
  relay at τ_ε. `infer` keeps its strict guard, with a comment on how it differs from Eq. (E6).
- Code Cell E4 prints, at the default θ\*: under *some* no step of F falls at τ_r = τ_ε; under *no*
  and *all* three do (worst −2.9e-2). E.1 now reports both. Eq. (E6) states τ_r ≤ τ_ε, E.2 says a
  relay at the error units' own speed suffices, and `infer` already requires τ_r < τ_ε strictly.
  Options: keep ≤ and state the exception; make the bound strict; or read "monotone" to a tolerance.

### O7. "Realizability" names three different things
- Status: **Settled** (user, 2026-09-13). Sense 1 became "exact solvability", sense 3 became "collapses
  a contrast between exclusion sets", and sense 2 keeps "realizability". Opened 2026-09-13.
- Decided by: not decided. Opened on the user's instruction (2026-09-13): "The terminology clash
  needs to be handled more carefully, so mark it as open decision." Raised while planning the outline
  revision, `thesis_outline/revisions.md` §5 item 2.
- The term carries three senses across the notebooks:
  1. **Exact realizability.** Appendix B: a θ at which both residuals vanish and F = 0, which is what
     identifies θ there ("it is realizability that identifies θ"; "what μ_u ≠ 0 buys is not
     realizability"). Code Cell B prints `REALIZABILITY AT theta_u*` in this sense.
  2. **The cost of reaching the verdict.** Code Cell 2's `realizability_report` and its header
     `REALIZABILITY: WHAT THE CONJUNCTION NEEDS, AGAINST WHAT theta_u* COSTS`; the `realizable θ_u`
     rows of `delta_readout_report`; Text cell 4 Part D's reading guide (four uses); a Code Cell 4
     comment; B7; O3. Mirrored in E2 and replayed by name in E3. It covers two different quantities:
     the least |θ_u| meeting the conjunction (2.126 under the delta-like prior), and the θ_u one
     update of Eq. (20) reaches (13.3749), which is the one labelled "realizable".
  3. **Representability of a direction by exclusion sets.** Appendix C: "no exclusion set realizes
     it", "is realizable".
  "Realizing E_y" in Appendix A and in Code Cell 1's comment is ordinary usage and not part of the
  clash.
- Options, and what each would change:
  - (a) Rename sense 2. This touches Code Cell 2's function name, headers and labels; E2 (agent/agent.md §2
    item 1); E3's replay list, which calls the function by name (item 7); Text cell 4; B7 and O3.
    Both notebooks must be re-executed. A new term has to be chosen, and it should also say which of
    the two quantities it names.
  - (b) Rename sense 1: Appendix B's markdown and Code Cell B's printed header. Code Cell B is not
    mirrored in E2, so only main is re-executed. Check first whether sense 1 is the established usage
    Appendix B is borrowing, before renaming away from it.
  - (c) Keep the word and define each sense at first use.
  - Sense 3 can move to "represents" under any option.
- Needed to decide: the user's choice among (a)-(c), and the replacement term if (a) or (b).
- Interim rule: the outline revision does not introduce "realizability" in a new sense. Its new §5.3
  names the cost sense descriptively until O7 is settled.
- Depends on it: `thesis_outline/revisions.md` §5 item 2 and §3's §5.3 title; Text cell 4; Appendices
  B and C; Code Cells 2 and B; E2 and E3; B7; O3.
- Findings added later: 2026-09-13 (agent), elaborating the issue at the user's request.
  - **Senses 1 and 2 contradict each other, not only differ.** Appendix B argues that the model's
    θ_u is *not* realizable in sense 1: θ_u μ_u = c would need c ∥ μ_u, and at θ\* the residuals stay
    at ‖r_S‖ = 22.5, 15.8, 22.5 with F̃ = −420.209 rather than 0. Part D's guide and Code Cell 2 then
    call θ_u = 13.3749 "realizable", where the residuals do not vanish either. A reader who meets
    Appendix B's sense first reads Part D as asserting something Appendix B denies.
  - **The two senses have different logical types.** Sense 1 is a property of a generative model
    against data (can it fit exactly), close to learning theory's "realizable case" (to be checked
    before relying on it). Sense 2 is a property of a process (can the dynamics reach a quantity at an
    acceptable cost). Sense 3 is a property of a lattice (is a direction a combination of exclusion
    sets).
  - **Sense 2 also collides with a sense outside the notebooks.** The planned §5.4 argues about
    Marr's levels, where "realization" means implementation in a physical substrate, and the
    philosophical literature uses "multiple realizability". Read in §5.4, "realizable" would be taken
    as "physically implementable", which is near sense 2 but not the same claim: a process can be
    implementable and still cost 7.9e6 in timescale separation.
  - **Sense 2 is itself two quantities.** The least |θ_u| meeting the conjunction (2.126) is where
    the verdict first holds; the θ_u after one update (13.3749) is where the integrated run was done.
    One name for both blurs what §5.3 needs to keep apart: when the verdict is reached, and what
    learning costs after that.
  - **Every candidate replacement for sense 2 carries its own baggage.** "Reachable" (control theory:
    a state some input can drive the system to), "tractable" (complexity theory: polynomial time),
    "attainable" (weak but close), or a descriptive phrase such as "settling cost" (plain, longer).
  - **What renaming costs is uneven.** Senses 1 and 3 live in markdown plus one Code Cell B header.
    Sense 2 lives in a function name, a printed header, row labels and a docstring that E2 copies and
    E3 calls by name, so renaming it means re-running both notebooks.
- Findings added later: 2026-09-13, **senses 1 and 3 renamed by the user** (record
  `agent/history.md` §5).
  - Sense 1 → **"exact solvability"** (agent's proposal, approved by the user). Appendix B's
    preceding sentence already says θ v_p = u "is solvable". Changed: Appendix B's two sentences, and
    Code Cell B's header, now `EXACT SOLVABILITY AT theta_u*`. Rejected: "exact fit", because in the
    outline "fit" means fitting a model to data.
  - Sense 3 → **no term. The user's wording, "collapses a contrast between exclusion sets"**, matches
    existing usage (Text cell 5 Part A, "collapse {some, all}"; Appendix C's table, "collapses").
    Appendix C §7 now reads "$m=2$ collapses no contrast between exclusion sets" and "$m=1$ *does*
    collapse a contrast, the one between *some* and *all*". It is exact: every non-constant
    {−1,0,1} combination of intervals is χ_A − χ_B for two exclusion sets, and it lies in the unseen
    subspace iff the projection maps A and B to the same point. Rejected: "expressible" (Appendix C
    §1 uses it for the span, which §7 contrasts with the lattice) and "representable" (already used
    for s = 1 and in Appendix A, and the planned §5.4 argues about representation).
  - **O7 stays Open for sense 2**, which is now the only use of the word. R10 of
    `thesis_outline/revisions.md` adds that every "realizable θ_u" is located by the evaluator,
    using θ\* or Part C's criterion, not by the simulated system.
- Findings added later: 2026-09-13, **sense 2 settled by the user: the cost sense keeps
  "realizability" as it is; no change.** Code Cell 2, E2, E3, Text cell 4 Part D, B7 and O3 stay as
  written, and the interim rule above lapses. With senses 1 and 3 renamed, the word now has one sense
  in the notebooks. The outline may use it in that sense, keeping R10's point that a "realizable
  θ_u" is located by the evaluator.

### O8. θ_u\* and Λ for a single-predicate configuration (§5.2's probe)
- Status: **Settled 2026-09-21**, in both halves: Λ by the user's S-9 and the narrowing below, the
  ensemble by decision **A18**. Raised 2026-09-14.
- Decided by: not decided. Raised by the agent while re-examining `thesis_outline/sections_3-6.md`
  §5.2 (`thesis_outline/revisions.md` Q7).
- **The question.** A9 requires every configuration to carry its own θ\*, the maximizer of F̃ over an
  exposure ensemble. §5.2 evaluates predicates the notebooks do not contain (one threshold at an
  arbitrary cut), so two things are unfixed:
  1. **The exposure ensemble.**
     - Candidates: the predicate alone; the predicate and its complement; the predicate within a
       scale inventory.
     - Measured for the first two (`agent/audits/2026-09-13-scale-structure/output.txt`): |θ\*| from 4.6
       to 91 across the tested priors and cuts, and E_q[s] contributions within about 5% of Eq. (24)'s
       limit. So the verdicts there do not depend on this choice; the numbers do, slightly.
  2. **Λ.** At Λ = 8 the Gaussian priors override endpoint cuts: q-mass on the excluded states is
     0.62 to 1.0 from s_t = 0.95 up. Options:
     - hold Λ at 8 and report the leak;
     - raise Λ per configuration until the entry is held, by an override threshold analogous to
       Eq. (41), which is derived for Beta(α, 1);
     - restrict comparisons to held entries.
- **Narrowed 2026-09-21.** The old line — "the user's choice on both, before any §5.2 number is
  printed" — was too broad. The ensemble half is answered for the modelled paradigm (the finding
  below), and the Λ half is settled for §5.2 by **S-1** (Λ is fitted, for H1 alone, labelled).
  **Settled 2026-09-21 by the user:**
  1. **§5.2 fits one Λ per class, not per (class, image type).** The user's reason, recorded as
     given: *a constrained model should carry as few fitted quantities as possible*. Fitting per
     image type would entail the stipulation that lexical strength depends on both class and image
     type, **and the user does not argue that stipulation is implausible** — there is no obvious
     reason it is. The paper therefore **opts out of the extra fit; it does not claim the dependence
     is absent.** §5.2 must be worded so: never "Λ does not depend on image type", only "we did not
     fit one". The two best-fitting values within the minimum class (shapes ≈ 6, artifacts ≈ 24,
     F9) are reported as a property of the fit, not as a second fitted parameter.
  2. **Λ outside the fitted setting:** a configuration holds its own stated Λ and **reports the
     leak** (B6: headroom before shifts), rather than raising Λ per configuration until the entry
     holds or restricting comparisons to held entries.
- **The user's principle, 2026-09-21, which governs how the ensemble may be argued.** What the
  inventory contains is **independent of what a participant met in one experiment**: presence in the
  inventory follows from exposure in the experiment, but **not the converse**. An adjective absent
  from a participant's trials is still in their lexicon. So no ensemble claim may rest on the
  experimental design, in either direction.
- **Checked 2026-09-21 (F20 in the scale-classes record).** Xiang et al.'s Experiments 2 and 3
  distribute the 96 items by latin square "such that the same participant did not see both
  adjectives that were paired to the same image set", 24 trials each, artifact and shape on separate
  groups; Experiment 1 elicits the priors with **no adjective at all**. So the {χ, 1 − χ} ensemble
  **cannot be argued from exposure in the experiment**; by the principle above it does not need to
  be, and it is argued instead from the inventory a speaker has.
- **The ensemble half is closed, 2026-09-21, by the user → new decision A18.** The ensemble is
  architectural: it holds at least {χ, ker χ}, and an antonym is never needed to define an entry, so
  the no-antonym case is not a gap. {χ, 1 − χ} in Xiang et al.'s paradigm is that pair, with ant(x)
  **coinciding** with ker(x) for those absolute classes — a prediction of this phase's single θ, not
  a definition, and not transported (O9's pattern). That the inventory contains the pair at all is
  this phase's stipulation, labelled as one (O2).
- **O8 is therefore settled in both halves.** Nothing in it blocks T0–T13.
- **Implemented 2026-09-22 (T2).** The ensemble {χ, ker χ} is what Code Cell F builds for each
  class, and the cell states in its own docstring that for *some* the kernel **is** the entry for
  *no* exactly, while for *all* it is a field no utterance names — architectural, not lexical
  (A18). Appendix F §2 says the ensemble is the **inventory's**, never the experiment's.
- **Depends on it:** `sections_3-6.md` §§4.2, 5.2, §5.5, §6 item 4; `background_sections.md` §1.7.
- **Finding, 2026-09-17** (record `agent/history.md` §12, raised under
  O13). **The ensemble question has an answer wherever the predicate is tested against an antonym.**
  In Xiang et al.'s paradigm every item pairs an adjective with its antonym, and in the uttered
  adjective's own orientation that antonym is the entry's **complement**: for a minimum-standard
  adjective the partner is *no* = 1 − χ_some, for a maximum-standard one it is the O corner
  1 − χ_all. So the exposure ensemble is {χ, 1 − χ}, which is one of the two illustrative ensembles
  already measured on 2026-09-14, and no further choice is needed **for that paradigm**. It says
  nothing about a predicate heard with no antonym.
  **The Λ question is sharper, not settled.** Fitting the model to those 96 items gives a different
  best Λ for each class (max: any Λ ≥ 8; min ≈ 32; rel ≈ 16), and within the minimum class a
  different best Λ for each image type (shapes ≈ 6, artifacts ≈ 24). Holding Λ at 8 for every
  configuration is therefore a choice the data argue against, and raising Λ per configuration until
  the entry is held would erase the one prior effect the data show (F8, F9).

### O9. Is the O corner {1} as representational as {0}?
- Status: **Settled 2026-09-21**
- Decided by: the **user** (2026-09-21), on the measurement below. Raised by the user as a side
  quest 2026-09-15, with the answer wanted as a sense rather than in full. Record:
  `agent/history.md` §9.
- **Decision.** The reflection is exact (finding 1), so **this implementation predicts that the O
  corner is just as representational**. The prediction is read as a fact about the implementation as
  it stands: it is **not transported to the proposed next phase**, where {0} and {1} stop being
  fixed by the same θ and become asymmetric (**O14**, the user's instinct). Any statement of the
  prediction carries that limit with it.
- **Where it is stated:** the paper, not the notebooks (B10, C7). `thesis_outline/sections_3-6.md`
  Tier B's O-corner bullet carries it; Appendix C §4's aside stands unchanged. If the prose quotes a
  number for the equivariance, C6 requires a cell to print it first — today the 7.11e-15 lives only
  in the audit, so state the prediction qualitatively or print it.
- **The question.** Appendix C §4 records that E = {1}, the O corner, costs the architecture
  nothing. The sharper form: does an inventory {*no*, *not all*, *all*} behave exactly as the
  mirror of {*no*, *some*, *all*}?
- **What is measured** (record F1-F5). Write R for the reflection ζ → −ζ and P = diag(−1, +1) on the
  (tilt, width) coordinates.
  1. **As representation, yes, exactly.** Rb₁ = −b₁ and Rb₂ = +b₂, so RB = BP and BᵀWR = P BᵀW;
     Rχ_no = χ_all and Rχ_some = χ_not all exactly. The model built on (inventory, ℓ₀, μ_u) and the
     model built on (mirrored inventory, Rℓ₀, Pμ_u) are reflections: the same θ_u\*, and φ_S\*, φ_u\*
     related by R and P, to 7.11e-15 under N(0,1) and under Beta(3,1) ↔ Beta(1,3).
  2. **As behaviour, no, and μ_u is the only reason.** The grid, W, b₁, b₂ and the default
     ℓ₀ = N(0,1) are R-invariant or of definite parity; **μ_u = 1 is not**, since Pμ_u = (−1, +1).
     At the stipulated μ_u, θ_u\* is −28.4375 on {*no*, *some*, *all*} against −19.7219 on
     {*no*, *not all*, *all*}, and under Beta(3,1) ↔ Beta(1,3) it changes sign, +55.0081 against
     −17.0332. The settled fields differ by only about 5e-2, because Eq. (24)'s limit k → c/2 is
     independent of θ_u, its sign included.
- **Resolved against the options raised 2026-09-15:** (a) as far as the notebooks go — Appendix C
  §4's aside stands and nothing new is claimed there; the paper adds the prediction and its limit.
  Option (c), what a principled μ_u for a mirrored scale would be, is **not** taken up; finding 2
  stays on record as the measured asymmetry, with our position reserved.
- **Depends on it:** Appendix C §4's aside; A5's stipulation μ_u = 1; nothing currently printed.
- Evidence: `agent/audits/2026-09-15-side-quests/output.txt`. Class (e) under `agent/agent.md` §3.3 until a cell
  prints it (C6).

### O10. Does the number of atoms n change what the evaluation reports?
- Status: **Settled 2026-09-22.** Addressed 2026-09-21 (user: "O10–O14 already had been
  addressed"); the remaining task, that how the evaluation varies with n be **reported in both the
  notebook and the paper**, is discharged by **T14–T16** (`scale_classes_hypothesis.md`), the
  placement settled at **S-8**.
- **Printed source, so these numbers are no longer class (e).** `granularity_report` in
  **Code Cell A** of `main.ipynb` prints, for every (n, Λ, ℓ_0) — the ladder
  n ∈ {2,3,4,5,10,15,20,50,100,201} × Λ ∈ {8, 512} × all four `BASE_WORLD_PRIORS`, 80 rows —
  θ_L, ⟨μ_u, Σc⟩, θ_u\*, the q shift and P(all∣*some*), the mode step, and the **status of all
  four criteria**; then the κ separation and rank ladder, and the n = 1 refusal.
  **Paper site:** §4.1.2's second guard, with a clause in §5.2 (`thesis_outline/sections_3-6.md`).
  **Notebook prose:** Appendix A, *What n does to what the evaluation reports*.
- **What the wider sweep changed in the finding itself** (F7 qualified, F9 extended, 2026-09-22):
  the "crossings" of F9 are **threshold-test status changes**, they are **bracketed and not
  located** by a ladder, and one of them — N(0,1) at Λ = 8 — is the sign flip of a q shift decayed
  to −7.593e-07, against −9.546e-02 for *skewed high* at Λ = 512. **The crossings do move with
  Λ**, so granularity and lexical strength are not separable. Under the **flat** prior at Λ = 8,
  θ_u\* is unbounded along the ladder: it passes through **Appendix B's degenerate ray**, which is
  therefore reachable by varying n alone — harmlessly, for the reason A5 now records.
- Decided by: the measurement is the agent's, raised by the user alongside O9; same record.
- **The question.** The implementation takes n = 10 (O1). Would three atoms, or exactly two, change
  essential results, and is the model degenerate at two?
- **What is measured** (record F6-F10):
  1. **n enters in one place only:** θ_L = log(2n − 1). K does **not** track n, being an accuracy
     parameter for the quadrature and not a state space (I6, Text cell 3 §1). θ_L < the grid
     half-width caps n at 201.
  2. **Nothing structural moves.** At n ∈ {2, 3, 4, 10, 50, 100} the three χ_y have rank 3, and
     rank 2 modulo the constant, so there are still two thresholds and m = 2 stays exactly right
     (Eq. C2). θ_u\* moves smoothly and keeps its sign.
  3. **n = 2 is not degenerate.** χ_some ≠ χ_all, the two thresholds stay distinct, and 19 grid
     nodes lie strictly between them. Degeneracy is at n = 1, where θ_L = 0 and the entries for
     *some* and *all* coincide; the constructor already rejects it.
     **Finding, 2026-09-17 (under O14):** that degeneracy is a property of the **single θ**, not of
     n. Eq. (A1) built with the 0 boundary at −θ_L and the 1 boundary at an independent θ_A keeps
     χ_some ≠ χ_all and keeps the Gram rank at 3, 2 modulo the constant, at n = 1 (record F19). The
     constructor's rejection of n < 2 is right for the model as it stands and would not be for a
     separated pair.
  4. **But the reported criteria cross with n**, which is the substantive answer: see the dated
     finding under O1.
- **Needed to decide:** O1 first. Until what fixes *n* is settled, every criterion reading carries an
  unquantified dependence on a number nothing fixes.
- **Depends on it:** O1; Text cell 4 Parts C and D; Text cell 6's plane; every criterion reading.
- Evidence: as O9. Class (e) until a cell prints it (C6).

- **Finding, 2026-10-09 (revision 2 §§22.27, 22.54; decision B19).** The ladder of this entry
  brackets the change of the mode position criterion between n = 5 and n = 10 at Λ = 512. Run at every
  n, the criterion is first met at n = 7, 8, 7, 8 under Part D's four base world priors and at n = 10
  under the delta-like one (Λ = 512, Z = 6); the least n moves with Λ and with Z. Below the least n,
  from n = 3 to n = 6, the literal listener's mode meets the criterion under the four and the mode of
  φ_S\* does not. The statement "the implicature holds only when n > 3", which the user recalled on
  2026-10-07, describes one row of the ladder (Λ = 8 under *skewed high*) and not the evaluation's Λ.

### O11. Eq. (27)'s all-region is open where its own gloss, and the rest of the notebook, are closed
- Status: **Settled** (user, 2026-09-17; record `agent/history.md` §11). Opened
  2026-09-17 while applying I13.
- Decided by: user (2026-09-17), choosing option 2 below: "the formula needs to be changed".
- **Decision.** Eq. (27)'s all-region is the **closed** R = {ζ ≥ θ_L}. Applied to 23 mask sites
  (14 in main, 9 in appendix_E), 3 printed labels, and the two prose statements in Text cell 4
  (the Eq. (27) definition, and "the region ζ ≥ θ_L is s ≥ 0.95"). All four regions are now closed
  at the endpoint, the all-region is the mirror of the no-region under O9's reflection, and it
  coincides with Appendix A's cell of *all* — which O12 records as a redundancy to resolve later.
- **Measured outcome.** No printed number moved anywhere in either notebook: the only differing
  printed lines are the 5 occurrences of the two relabelled headers. All 13 figures byte-identical;
  main 0 errors, 8 figures, 14/14; appendix_E 0 errors, 5 figures, E2 18/18, E3 PASS. The change is
  inert because no grid node lands on +θ_L for any θ_L the notebooks use, at any K in the ladder.
- **The framing below is how the question was put to the user on 2026-09-17, kept unedited**
  (`agent/agent.md` §3.1: a decision's body is never rewritten after the fact). Its present tense
  describes the notebook as it stood before the change.
- **The disagreement.** Text cell 4 defines P(all-region) over R = {ζ > θ_L}, "where *all* is true".
  But *all* excludes E_all = {ζ < θ_L} (Eq. A1), so it is true on the **closed** {ζ ≥ θ_L}. Formula
  and gloss disagree at the single node ζ = θ_L.
- **The rest of the notebook already takes the closed form.** "The cell of *all*" is computed as
  `zeta >= theta_L` everywhere it appears: the mode position criterion (C7), Code Cell C's
  χ_not all, and the peak-of-ℓ₀ report. P(no-region) is closed too, R = {ζ ≤ −θ_L}. Eq. (27)'s
  all-region is the only open one of the four.
- **It also breaks the reflection of O9.** {ζ ≤ −θ_L} reflects to {ζ ≥ θ_L}, not to {ζ > θ_L}, so as
  written the no-region and the all-region are not mirror images of each other.
- **The options.**
  1. *The gloss is loose; keep the formula.* Reword "where *all* is true" to name the open region.
     Costs nothing computed, but leaves Eq. (27) inconsistent with the cell of *all* used elsewhere,
     and the two regions unmirrored.
  2. *The formula is wrong; make it R = {ζ ≥ θ_L}.* Restores the mirror, matches Eq. (A1) and the
     cell of *all*, and makes all four regions closed at the endpoint. This changes the definition of
     a **reported statistic**, and with it the q position criterion (B2, C7), which is why it is the
     user's call.
- **What option 2 would cost, measured.** Nothing printed, on the static evidence: the all-region is
  computed only at θ_L = log 19, and no grid node lands on ±log 19 at any K in the ladder (closest
  4.4e-03, at K = 201/401/801). The override table's θ_L = 1, 2, 3 — where θ_L = 3.0 *does* sit on a
  node — takes a leak from χ_no and never an all-region mass. **Authoritative confirmation is a full
  printed-output diff after the change, not this scan**: the equivalent scan gave three false
  all-clears before I13.
- **Depends on it:** Eq. (27); the q position criterion in Text cell 4 Part C and in Code Cells 2,
  2b, 4 and C; B2's conjunction; O9's symmetry statement.

### O12. The all-region and the cell of *all* are now the same set
- Status: **Settled** (user, 2026-09-17; record `agent/history.md` §11). Opened
  and settled the same day; recorded first, at the user's direction, before being acted on.
- Decided by: user (2026-09-17), in their words: "resolve the redundancy in prose. In code,
  preserve both 'upper_region' and 'inside', but add a comment next to the declaration statement of
  'upper_region' explaining that this is identical to 'inside' by implication of our theoretical
  commitment; however, it is left as a separate variable in case a reader want to experiment with
  different definitions."
- **Decision**, the second option below. **In prose**, the identity is stated once, in Text cell 4
  Part C where the all-region is introduced: the threshold of Eq. (A5) makes the all-region
  Appendix A's Voronoi cell of *all*, so the two names carry one region, *all-region* where a
  q-mass is taken over it and *cell of all* where a mode is placed against it. Part D's
  "Where the peak sits against the cell of *all*" now refers to Part C instead of re-deriving the
  cell. **In code** both variables stay, with a three-line comment at the canonical declaration of
  `upper_region` (Code Cell 2's `demonstrate`, mirrored in E2) recording that the two masks coincide
  by the threshold of Eq. (A5), and that the pair is kept so either definition can be varied on its
  own. Both names survive, so C4 is untouched.
- **The framing below is how the question was recorded on 2026-09-17, kept unedited**
  (`agent/agent.md` §3.1). Its present tense describes the notebook before the prose was resolved.
- **What happened.** O11 made Eq. (27)'s all-region R = {ζ ≥ θ_L}, which is exactly Appendix A's
  Voronoi cell of *all*. One set now carries two names and two implementations:
  - **code:** `upper_region = (zeta >= theta_L)` (14 sites in main, 9 in appendix_E) beside
    `inside = zeta >= theta_L`, the cell-of-*all* masks (3 in main, 3 in appendix_E). They now
    evaluate identically at every node.
  - **prose:** Text cell 4's "The all-region is the continuous form of the top state" and "Where the
    peak sits against the cell of *all*" define the same region twice, in the same terms.
- **Options.** Unify under one name and one helper; keep both names but state the identity once in
  prose; leave as is.
- **Needed to decide:** the user's choice of name (C4). "All-region" runs through Text cells 4, 4b
  and 6 and `thesis_outline/sections_3-6.md`; "cell of *all*" carries Appendix A's Voronoi reading
  and is what B8's mode position criterion is stated against.
- **Depends on it:** nothing computed — the two already evaluate to the same mask, so this is naming
  and duplication, not a result.

### O13. Does lexical strength follow the stability of the predicate's atomicity?
- Status: **Addressed 2026-09-21** (user). How the dissertation treats it is settled by **R16**:
  §5.2 states H1, reports match and mismatch against Xiang et al. (2022), and makes no claim about
  the nature of the mismatch. The hypothesis itself is **not adopted** as a decision about Λ, and
  the entry stays as the record of that. Implementation: T0–T13 of
  `agent/history.md` §12. Raised 2026-09-17.
- Decided by: not decided. Raised by the **user**, as a hypothesis to be checked before it is
  adopted: "1. scalar expressions with unstable atomicity are associated with weaker lexical
  strength; 2. open-scale adjectives behave similar to *some*; complete scale adjectives behave
  similar to endpoint(s)+*some*." Record: `agent/history.md` §12.
- **What it would change.** Λ and θ_L are two independently fixed quantities of Text cell 3 §3
  (A5 gives θ_L its denotation through n; §3 item 6 fixes Λ = 8 "if not said otherwise"). H1 makes
  Λ a **function of how stably the predicate fixes** n — a count where the predicate has atoms, a
  step count where it has none, one name either way since N1 (O1). That
  is a new dependency between two fixed quantities, and it would give the Λ axis of the Λ×α plane a
  linguistic reading it does not now have: a position on it would be a property of the expression.
- **H2 needs no new machinery.** In each adjective's own orientation Eq. (A1) already supplies the
  three entries: maximum-standard absolute = *all*, minimum-standard absolute = *some*, and the
  antonym the expression is paired with is that entry's complement (for *some* it is *no*, for
  *all* it is Appendix C §4's O corner). A relative adjective needs one thing the model does not
  have: a cut at a context threshold t that is neither endpoint nor 1/2n, so **t would be a second
  quantity beside θ_L**, and Appendix A's identification argument (θ_L A W X(θ_L) = I, "θ_L enters
  twice") is stated for a θ_L that is both the gain and the cut. That is the structural cost of H2.
- **What is measured — SUPERSEDED 2026-09-22 by Code Cell F; see the printed values below.** The
  list that follows is the 2026-09-17 audit's, kept for the record. Two things changed when the
  measurement entered a cell (T2): the relative class is no longer modelled (O14), and the audit had
  scored the model against 10 rows of an item that drew no Experiment 3 response at all (E16).
  Instantiating the five scale positions of Xiang, Kennedy, Xu & Leffel (2022) as the five Voronoi
  cells of n = 4:
  1. **H2's class-to-entry map is the one their data show**, class by class (F2).
  2. On their own 96 items with their own elicited priors, the model's posterior-degree R² is 0.81
     overall against their LG 0.78 and QF 0.82, and by class 0.95 / 0.40 / 0.80 (max / min / rel)
     against LG .94/.55/.69 and QF .97/.58/.78 (F3, F4). The literal listener alone gives
     .95/.09/.20, so the utility level is what earns the fit off the endpoint (F5).
  3. **H1's ordering is supported in the form "a finite Λ is required".** The maximum class's fit
     is flat from Λ = 8 to Λ = 2048; the minimum class peaks at Λ ≈ 32 and the relative class at
     Λ ≈ 16, both falling away above (F6).
  4. **H1 in a within-class form is what the one credible image-type effect asks for.** The model
     puts that effect in the minimum class and nowhere else, as the data do, but at one seventh of
     its size, and no single Λ fits both halves of that class: shapes want Λ ≈ 6, artifacts Λ ≈ 24
     (F8, F9). m = 3 and m = 4 do not help.
  5. What the model does not reproduce: the minimum class moves the belief up from the prior by the
     same ~2.1 positions in both conditions, and at fixed θ\* the model moves it to a place, not by
     a displacement (F10).
- **What Code Cell F prints (2026-09-22, T2/T7). These are the values O13 now carries**, and they
  leave class (e): the audit's numbers above do not.
  1. **H2's class-to-entry map is still the one their data show** for the two absolute classes.
  2. **By class, on the two absolute classes at one fitted Λ each:** maximum **0.993** at Λ = 8,
     minimum **0.434** at Λ = 48, pooled **0.819** over 270 scored rows. The literal listener gives
     **0.992** and **0.103**, so the utility level earns **+0.331** of R² on the minimum class and
     **+0.001** on the maximum one — that class is fitted by its entry alone.
  3. **H1's ordering survives in the form "a finite Λ is required".** The maximum class is within
     0.005 of its best from Λ = 6 to the ladder's top at 2048: these data put **no upper bound** on
     its lexical strength. The minimum class has an interior optimum, bracketed between Λ = 32
     and 48, falling to 0.351 by Λ = 2048.
  4. **The image-type difference**: measured **−0.83** in the minimum class, model **−0.18** — the
     sign and about a fifth of the size. In the maximum class, +0.09 and +0.03.
  5. **Where they part**: the minimum class's profile peaks at position 3 under shapes and the
     model's at position 5; the between-class gap is +1.33 / +0.41 measured against +0.44 / +0.22
     modelled; and the model displaces further from the elicited prior than the data do in both
     conditions (+3.37 against +2.40 under shapes, +2.43 against +2.11 under artifacts).
  **What does not change: the entry is still not adopted.** The paper states H1 and H2, reports this
  comparison, and makes no claim about what any mismatch is due to (R16). Whether Λ becomes a
  function of anything is still the user's, and still open.
- **Finding, 2026-09-22 (two probes, `agent/audits/2026-09-22-o13-options/`). O13 STAYS OPEN, and the
  entry now records why a fit statistic cannot close it.** Class (e); no cell prints any of it and
  none of it reaches prose.
  1. **H1's independent variable does not vary in Appendix F.** Both classes run at n = 4, so
     θ_L = log 7 enters χ_all and χ_some at the same magnitude. What separates them there is **which
     entry they carry**; reading that as a difference in atomicity is an interpretation of the
     result, not the result. H1 was therefore never tested by Appendix F and could not have been —
     testing it needs predicates differing in n.
  2. **A shared Λ costs 0.001 of R², and that is about identifiability, not about H1.** The classes
     do not want the same Λ: the maximum class's admissible band is Λ 6 → 2048 and the minimum
     class's is 32 → 48, and a shared value works because the first **contains** the second's
     optimum. The ordering runs in H1's direction.
  3. **The maximum class identifies almost nothing.** R² between 0.989 and 0.993 for every cut from
     ζ = −1.0 to +4.0, and q_lit, tempered and model agreeing to three decimals. It fixes a lower
     bound on Λ and nothing above it, and does **not** establish that its threshold is
     endpoint-anchored. §5.2 was softened for this (**R27**).
  4. **The minimum class splits by image type into opposite regimes, and no Λ repairs it.** At
     Λ = 48, min/shape reads q_lit 0.271, tempered 0.222, model 0.058 with θ_u\* ≈ −871;
     min/artifact reads 0.044, 0.305, **0.880** with θ_u\* ≈ +1605. Over the whole Λ ladder the best
     the model reaches on min/shape is 0.231, below q_lit's 0.271 — so the per-image-type Λ declined
     at S-9 **would not have worked either**. Where a mechanism claim would start, and it stops
     here: R16 bars §5.2 from characterizing the mismatch, and this bears on exposure (O2,
     Appendix B) rather than on lexical strength.
- **Finding, 2026-09-22 (second pass): the sign flip was not real, and what replaced it is.**
  The agent reported that θ_u\* takes opposite signs in the two image conditions of the minimum
  class (−871 against +1605) and offered it as the mismatch's mechanism. **Both halves were wrong.**
  (i) Those were **means** of a quantity whose sign varies item by item and whose magnitude diverges
  near Appendix B's ray: 11 of 12 artifact items are negative, median −769.8, and the mean is
  positive only because one near-ray item reaches +29123.3. By median the two conditions agree in
  sign (−720.9, −769.8). (ii) The sign could not have reached the belief in any case: the settled
  field is within 4.9e-03 of Eq. (24)'s limit, that limit is the same from either sign, and scoring
  it instead changes no R² in the third decimal. **What survives, and is now printed (block F.9):**
  - **Eq. (F3).** The ensemble is {χ, ker χ}, so Σ_y φ_L,y = Λ·1 and the Λ term cancels against
    BᵀW1 = 0, leaving **Σ_y c_y = 2BᵀWℓ₀** (exact to 7.4e-13 over four Λ and all 54 scored items).
    So **θ_u\*'s sign is fixed by the prior alone — independent of Λ and of which entry was
    uttered.** An architectural result, new, following from A18's ensemble and Appendix C §2.
  - **The amplification's reach.** Eq. (24) doubles the span(B) component, displacing the read-out
    up the scale by **+1.12** under shapes and **+1.39** under artifacts — near-constant — while the
    data are displaced +0.16 and +1.06; in the maximum class both are within 0.02 of zero.
- **R16's bar on §5.2 is relaxed, once, by the user (2026-09-22).** *"The R16 bar on section 5.2 is
  a soft one, so we might consider promoting a mechanism claim to be included by section 5.2 if it
  is sufficently plausible."* Applied as **R27's successor R28**: §5.2 now states that **we think**
  the near-constant displacement is the cause of the minimum class's misfit — the **one** causal
  statement the section makes, in "we think" form, and explicitly as a belief about **this phase**,
  since the class it concerns is the one whose threshold O14 would reassign to θ_A. Everything else
  in §5.2 is still reported and not explained, and the hedge is protected: §§5.1, 5.6 and 6 may not
  restate it as established. **B10/C7 is untouched** — the notebook prints the quantities and
  Appendix F §6 describes them, and no cell or appendix says what the mismatch is due to.
- **Why no position is taken, and this is the part to carry (the user, 2026-09-22).** The agent
  proposed answering (a) "no" on the strength of item 2. The user rejected it: *"H1 is posed simply
  because it sheds light on how we want to develop the model in subsequent phases… it is a bit rash
  to commit to a position that rejects H1 completely at this phase. At the end of the day, we don't
  even know if the match or mismatch at this current phase will persist for a implemention of future
  phase."* **The model does not need to adopt or reject H1 to be this phase's model**, and H1 is
  currently **partially supported**: the ordering holds, the mechanism is not isolated. A further
  reason the agent should have weighed: the minimum class's misfit sits exactly where **O14** expects
  the architecture to change — its entry is the one whose threshold is a resolution step inside the
  *other* endpoint, the boundary the instinct assigns to θ_A once the two thresholds separate.
  Rejecting H1 on min-class evidence would reject it on the strength of the part of the model that is
  slated to be rebuilt. **The dissertation states this reservation explicitly** rather than leaving
  it to inference: §5.2's *Why no position is taken* bullet, its *Calibrate the claim* bullet (which
  now guards both directions), §5.6's prediction bullet, §6 item 4, the scope-tier row, and
  Appendix F's opening.
- **Needed to decide:** the user's, on three things. (a) Whether Λ becomes a function of anything,
  or stays a fixed quantity with the classes distinguished by their entries alone. (b) If it does,
  what fixes it — the record shows the data want it to vary with the object's familiarity as well as
  with the expression, which is a context dependence Λ does not now have. (c) Whether a relative
  adjective's cut t enters the model at all, which is what H2's open-scale half requires.
- **Depends on it:** `sections_3-6.md` §§4.2, 5.2 and §5.5, `background_sections.md` §1.7, revisions.md
  Q7; the reading of the Λ axis in Text cell 6 and Code Cell 4; A5's θ_L and §3 item 6's Λ = 8.
- Evidence: **Code Cell F of `main.ipynb`** (2026-09-22), which is now the source of record;
  `agent/audits/2026-09-17-scale-classes/output.txt` and `xiang_items_output.txt` are the superseded
  audit. Everything the paper quotes is printed by the cell, so C6 is satisfied; what remains only
  in the audit — the relative class's fit, the m = 3/m = 4 comparison, the per-image-type Λ — stays
  class (e) and reaches no prose.
- **Finding, 2026-09-17 (later the same day).** The user has directed how §5.2 presents this, which
  narrows O13 without closing it: "state both H1 and H2, then report where the model's prediction
  match Xiang's data as well as where it doesn't. Refrain from making any claims on the nature of
  this mismatch. Every data quoted in this section must be reproducible. Add a new appendix F to
  main.ipynb printing the model results quoted in this section." So **the paper states H1 and H2 as
  the hypothesis under test and reports the comparison; whether the model adopts a Λ that varies
  with atomicity is still open here**, and the difference matters: a variable Λ would be a change to
  Text cell 3 §3, while a scanned Λ is a control (B4). Seven decisions block the implementation,
  listed as S-1 to S-7 in `agent/history.md` §12 §8; S-1 (whether a fitted
  Λ may be quoted, and what class of quantity it is) and S-2 (whether the relative cut *t* enters
  the model) are the two that reach back into this entry. **Both are now answered** (same record, §8): Λ is
  fitted for H1 and nowhere else, and *t* does not enter — the relative class is not modelled, so
  H2's open-scale half is stated and left untested (**O14**).
- **Finding, 2026-09-30 (`thesis_outline/revision 2.md` §16.7–16.18; R2-78, R2-80 to R2-94).** H1 and H2 are renamed **Conjectures I and
  II** in nb appdx. F and outline §4.2 (§5 under T5-4). They motivate the set-up and are not tested.
  - n is now swept with Λ (A23), so Conjecture I's variable varies across runs, though not within one.
  - The maximum class fixes neither n nor Λ from above.
  - The minimum class's full-network fit lies at n = 4, the ladder's end, with Λ = 23.11.
  - No position is taken on the conjecture; §5.2's reading of it is carried as T5-8.

### O14. Are the two endpoints symmetric, or does the 1 boundary belong to another level?
- Status: **Addressed 2026-09-21** (user), in the same sense as O13: the treatment is settled and
  the question is not. **O9 now depends on it** — this implementation's prediction that the O corner
  is just as representational is explicitly not carried into the asymmetric phase this entry
  describes. Raised 2026-09-17. **What is settled** is how the paper treats it: §5.2 points
  to it as an instinct, once, promising nothing, and the relative class is not modelled with the
  current implementation (record `agent/history.md` §12 §8, S-2).
- Decided by: the instinct is the **user's** (2026-09-17), in their words:

  > even though we currently model the two endpoint as symmetric to each other, I do not think it is
  > actually the case. Recall our motivation for an alternatives level; under this proposed
  > architecture, the 0 and the 1 would no longer be defined by the same theta, but instead theta_L
  > and theta_A. I think our current model's symmetricity is the culprit of mismatch that we have
  > with Xiang's data. My instinct is that n can be properly represented by the architecture
  > (particularly as one of theta_L or theta_A) once the two thetas are separated from each other.
  > However, we want to avoid making too many promises in the paper over things we haven't
  > implemented yet, so my take is that we point to this intinct and leave it as an instinct.

- **Which level each boundary belongs to** (the user's clarification, 2026-09-17): "theta_L is the
  lexical level's property, and only theta_A is meant to be the alternative level's property. The
  lexical level infers the boundary of 0, and the alternative level infers the boundary of 1." So
  the pair does **not** live at one level: θ_L stays where it is, and only the 1 boundary moves.
- **What the model does now.** One θ_L fixes both ends: Eq. (A1) sends *no* to {ζ > −θ_L}, *some* to
  {ζ ≤ −θ_L} and *all* to {ζ < θ_L}. The first two are the 0 boundary and would be untouched; it is
  the third that would read {ζ < θ_A}. Eq. (A5) already gives n its denotation through the **0**
  boundary, σ(−θ_L) = 1/2n, and the user confirms n stays with θ_L: "As for n, we my instinct is
  that it is still dependent on theta_L." **What the separation would represent is t**, the relative
  class's midpoint — "the midpoint t of the relative class can be properly represented by one of
  theta_L or theta_A" — the quantity S-2 found nothing in the present model fixes.
  Eq. (A2) makes θ_L the gain of g_y as well as a cut, which is what identifies it (Appendix A,
  *θ_L enters twice*); θ_A would need an identification of its own.
- **The symmetry is exact, and it holds only because one θ does both ends.** At n = 4 the entries
  for *all* and *some* have identical tilt loadings and exactly opposite width loadings (difference
  0.0e+00, sum 0.0e+00), so at the utility level the two differ in the even coordinate alone. Moving
  the 1 boundary alone destroys it: at θ_A = 1.25 θ_L the tilts differ by 0.089 and the widths no
  longer cancel (+0.091); at θ_A = 2 θ_L, 0.470 and −0.158. O9 records the neighbouring fact that
  the whole construction is equivariant under ζ → −ζ, with μ_u the single asymmetry.
- **What separating them would change.** Appendix A's sentence that Eq. (A1) excludes the states
  outside each anchored cell "symmetrically at both ends"; the identification argument, which would
  have to be given for θ_A too; Appendix C's count, which counts thresholds (C2) and would now count
  two that need not be symmetric, so Appendix C §5's parity table is rebuilt; O11 and O12, since the
  all-region R = {ζ ≥ θ_L} and the cell of *all* would both become {ζ ≥ θ_A} and their identity
  needs rechecking; and §5.1, which is where an alternatives level able to carry θ_A is proposed.
- **Which of §5.2's two classes sits on which boundary**, as Eq. (A1) already stands: the minimum
  class is *some*, fixed by the **0** boundary, and the maximum class is *all*, fixed by the **1**
  boundary. That is bookkeeping about the present model, not a claim about the instinct.
- **n = 1.** The user adds: "since an architecture with an alternatives level has different
  dynamics, it is well possible that n=1 no longer causes degeneracy." Measured (record F19):
  **representationally this already holds.** O10's degeneracy at n = 1 is a property of the single
  θ, not of n — with the boundaries separated, θ_L = 0 leaves χ_some ≠ χ_all and the Gram rank stays
  3, 2 modulo the constant, so Eq. (C2) still counts two thresholds. The dynamical half is untested
  and stays an instinct. One obstacle the rank test does not reach: θ_L is also the gain of
  Eq. (A2), so θ_L = 0 zeroes the word-form prediction unless the separation also decides which θ
  gains which row of A.
- **Needed to decide:** nothing now. This is recorded so the instinct is not lost and is not
  overclaimed. Nothing in the notebooks depends on it, and no result here rests on it.
- **Depends on it:** `sections_3-6.md` §5.2's closing sentence and its pointer to §5.1. Nothing
  computed.
- Evidence: `agent/audits/2026-09-17-scale-classes/xiang_items_output.txt` block 16(e) for the symmetry,
  and `agent/history.md` §12 F18 for what breaks it;
  the mismatch it is an instinct about is F8 to F10 and F17 of the record. **No measurement here
  tests the instinct**, and §5.2 does not say that it accounts for the mismatch (R16).

---

## D. Bogacz divergence register

**Audited 2026-09-13** against `main.ipynb` and `appendix_E.ipynb` at commit 76df22e, by the
procedure of `agent/agent.md` §3.2, reading `agent/Bogacz_2017_Free_Energy_Tutorial.md`. The scripts and their
output are in `agent/audits/2026-09-13/`; V1 to V4 below refer to `verify_output.txt` there. Every
verdict is the agent's reading and has not been confirmed by the user.
**Extended 2026-09-22** with D12, the two rows on halting, which the 2026-09-13 audit predates.

### Verdict per operation

| Operation | Where | Verdict | Substitution, or pointer |
|---|---|---|---|
| Coordinates of the field units | Eqs. (1)–(3), (13), (18)–(19) | Instance under a change of variables, not stated in the prose | D6 |
| Clamp φ_L = Λχ_y, ε_y ≡ 0 | Eqs. (6), (8) | Instance | D8 |
| g_L(φ_S) = ℓ₀ − φ_S | Eq. (9) | Instance under restriction | D3 |
| g_S(φ_u) = θ_u Bφ_u, as a map | Eq. (10) | Instance | his Eq. (42) with Θ = θ_u B̃ and h = id (B̃ of D6) |
| Prior error r_u = φ_u − μ_u | Eq. (11) | Instance under restriction | his Eqs. (10), (13), with v_p = μ_u supplied by the tonic unit of his Fig. 3; μ_u is fixed where his v_p learns by Eq. (19) (A5) |
| F | Eq. (13) | Instance under restriction | his Eqs. (37), (52) with Σ = σI, in the coordinates of D6; the count of log σ terms matches |
| Error units | Eq. (18), `infer` | Instance under restriction (σ = 1) | his Eq. (54) at Σ = 1; D11 for σ ≠ 1 |
| State units | Eq. (19), `infer` | Instance, in the coordinates of D6 | his Eq. (53) with Θ_L = −I and Θ_S = θ_u B̃; reproduced to 1.8e-15 over 400 Euler steps (V3). How the prose writes it: E2 |
| Target identities | Eqs. (14), (17) | Instance | his Eq. (57) |
| Read-out and reported statistics | Eqs. (12), (25)–(27) | Divergence; resolved by A16 | D9 |
| θ_u gradient | Eq. (20), `theta_u_gradient` | Divergence (locality) | D1 |
| θ_u update scheme | `learn_theta_u` | Instance | D2 |
| θ_u(0) = 0 | A10 | No counterpart | the tutorial is silent on initial values |
| Initial state of `infer` | φ_S = ℓ₀, φ_u = μ_u, ε = 0 | Instance | his Exercises 2–3 start φ at the prior mean and ε at 0 |
| Timescale bound | commitment 7, §8.3 | Instance under restriction | D4 |
| Halting a flow by a tolerance | Eq. (20), `infer` | **Divergence, UNSETTLED** (Bogacz has no halting rule: his parameters never converge) | D12 |
| The fast tolerance keyed to λ_max(H) | `DERIVATIVE_TOLERANCE_PER_RATE`, I3 | **Divergence, UNSETTLED** — a locality problem of the same kind as D4, and not licensed by it | D12 |
| Closed-form fixed points and θ\* | Eqs. (15)–(16), (B2), `settle` | Surrogate | D7 |
| Euler step, stopping rule, horizon | `infer` | Surrogate | dt = τ_ε/2; max\|derivative\| < 1e-9 for 10 steps; max_time 1000 (I3, I4, I9). His exercises use a fixed Δt and horizon |
| g_y, and the θ_L gradient (inactive) | Eqs. (A2)–(A4) | Map: instance. Gradient: divergence (locality), stated in Appendix A (A17) | D10 |
| Relay r = Bφ_u | Eqs. (E1)–(E4) | Divergence | D5 |
| Relay loop spectrum | Eq. (E5) | Analysis, not an operation | his §5.1 eigenvalue method (Eq. 66), applied to a different loop |
| Equations quoted in Text cells 1–2 and the pseudocode | his Eqs. 6, 50, 53–54, 59–61, 71 | Quoted accurately | the pseudocode and the last sentence of Text cell 2 describe Σ-learning the model does not perform; see E6 |

### Entries

**D1. The u → S weights are tied to one scalar.** Divergence (locality of plasticity). Bogacz's Θ
is free (Eq. 56), each entry updated by its own pre-times-post product. Tying the K·m entries to
θ_u makes Eq. (20) the chain rule of Eq. (56) onto a single direction, which pools products formed
at many synapses. Defence across K: B is one projection (A4, Appendix B *Locality*). Across m: none
in `main.ipynb`, which states the violation as Eq. (B4); Appendix E's relay supplies it (D5).
Decided by: user (A4, A12). Depends on it: Eq. (20), Appendix B, Appendix E.

**D2. How θ_u is updated.** Instance. `learn_theta_u` settles all three utterances, averages the
gradient, and steps θ_u by (τ_φ/τ_θ) times it. That is Bogacz's trial-wise parameter update (§2.4,
and the last paragraph of §3: a little per trial, after inference) with learning rate
α = τ_φ/τ_θ, batched over three trials. Eq. (20)'s continuous flow is the τ_θ ≫ τ_φ idealization of
the same scheme. Appendix B reports that per-presentation updates reach the same fixed point, from
numbers no cell prints (E7).

**D3. ℓ₀ inside g_L.** Instance under restriction. g_L(φ_S) = ℓ₀·1 − Iφ_S is his Θh(φ) acting on
(φ_S, 1), the 1 being the tonic unit that supplies v_p to his prior error node (Eq. 13, Fig. 3).
The restriction: ℓ₀ is fixed, where his v_p is plastic.

**D4. The fast-end timescale bound.** Instance under restriction. Bogacz assumes the error nodes
are fast relative to φ and states the consequence qualitatively (§5.1 after Eq. 65; Discussion).
τ_ε ≤ τ_φ/(4λ_max(H)) is a quantitative condition inside that assumption, derived here (F14). How
§8.3 attributes it is CF2.

**D5. The relay.** *Retired 2026-09-29 (R3-2): the relay does not make the update local; `appendix_E.ipynb` is in `archive/`. Kept as history.* Divergence, recorded in E.2. It is not his §5 interneuron, which removes a
matrix inverse; what carries over is the move of putting the needed quantity into one neuron's
activity. Its locality is argued from his statement of local computation. Decided by: user (A12).
Two comments in Appendix E's code still carry the reading E.2 rejects (CF5).

**D6. The field units are grid samples scaled by √w_k.** Instance under a change of variables.
With φ̃ = W^{1/2}φ, ε̃ = W^{1/2}ε, ℓ̃₀ = W^{1/2}ℓ₀, φ̃_L = W^{1/2}φ_L and B̃ = W^{1/2}B (so B̃ᵀB̃ = I),
Eq. (13) is his F with Σ = σI, and Eqs. (18)–(19) are his Eqs. (53)–(54) exactly: `infer` matches
that system to 1.8e-15 (V3). The prose never states the change of variables, and two of its
statements hold only in it (E1, E2). Decided by: not recorded.

**D7. Closed forms in place of integration.** Surrogate. Agreement where integrated: Part D
1.0e-9 and 9.9e-10, the plane 9.95e-10 (2 of 121 cells), Part A below 1e-8; θ\* against an
independent bisection 4.6e-14. Not shown: that the dynamics reach θ\* (F15). Decided by: agent, of
necessity (I1).

**D8. φ_L clamped.** Instance: φ_L plays the observed input u (v₁) of his Eq. (51). The y level
below it is inert while ε_y ≡ 0.

**D9. The read-out rereads a state vector as a log-density.** **Resolved 2026-09-13** (A16, B7,
`agent/history.md` §4): q is a comparison read-out, and the delta at the settled
state is reported beside it. The finding as audited: divergence (interpretive), not
previously registered. **Flagged to the user.** Bogacz's approximate posterior is a delta at φ
(Eq. 34), so the maximizer of F is the whole of his inference. Here that maximizer, φ_S ∈ ℝ^K, is
reread as the log-density of a distribution over s (Eq. 12), and every reported statistic is a
functional of that second distribution. No locality question arises, since the read-out is outside
the dynamics. What rests on it: the temperature ½ of Eq. (15) and so the "tempering"; the reading
of q_lit as a posterior; every verdict of Parts C–D and Text cell 6. The prose says the statistics
are not model quantities (§4.1.5, §9.1), but not that q is not the framework's variational posterior.
Decided by: not recorded.

**D10. The θ_L gradient pools across word-form units.** **Resolved 2026-09-13** (A17): Appendix A
now states that Eq. (A4) is not local and names the relay. The finding as audited: divergence (locality), not previously
registered, and contradicted by the prose. **Flagged to the user.** Eq. (A4),
∂F/∂θ_L = ε_y·AWφ_L = Σ_i ε_{y,i}⟨a_i, φ_L⟩, sums products formed at |Y| different postsynaptic
neurons. By Appendix B's own criterion for Eq. (B4) that sum is not local, yet Appendix A calls
Eq. (A4) "local on the same terms as Eq. (20)". No reported result depends on it: Eq. (A4) vanishes
while φ_L is clamped.

**D12. Halting by a tolerance, and the fast tolerance's dependence on λ_max(H).**
**Divergence, UNSETTLED** — entered 2026-09-22 at the user's instruction (A19's demotion).

- **What Bogacz says about parameter convergence** (read 2026-09-22 per `agent/agent.md` §3.2, before
  citing him either way). He states that the parameters **never converge**, because they are
  updated after each observation and successive observations differ; what he offers in place of
  convergence is the value at which the *expected* change vanishes, the neighbourhood the parameter
  is likely to occupy. He also contrasts parameter updating, nudged a little each trial, with state
  inference, driven to a free-energy optimum. So **Bogacz has no halting rule and no halting
  problem**: nothing arrives, and nothing needs stopping.
- **Why we have one.** This phase stipulates a uniform exposure ensemble over three utterances (O2)
  and batches the gradient across it, so every update is identical in expectation *and in fact*.
  That determinism turns his random walk into a monotone approach to θ\*, which never arrives, and
  a stopping question follows. **This is a divergence with an identified cause**, and it is worth
  stating as such.
- **What it does NOT license.** The agent inferred from this that the halting problem is an
  artefact of batching and would dissolve under trial-by-trial sampling. **The user rejected that
  on 2026-09-22**: halting is a problem for the organism as well as for the simulation. The Bogacz
  reading is context for the divergence, not a dissolution of it.
- **The unsettled violation.** `infer`'s stopping tolerance is keyed to λ_max(H)
  (`DERIVATIVE_TOLERANCE_PER_RATE`, I3 revised), because the roundoff floor it must sit above is
  4.547e-13·λ_max(H) rather than a constant. λ_max(H) is a **global spectral quantity**. The
  agent's defence — that D4's timescale bound τ_ε ≤ τ_φ/(4λ_max(H)) already requires it — is
  weaker than it first appears, because **D4 is itself an instance only under restriction**: Bogacz
  assumes fast error nodes qualitatively and the quantitative bound is ours (F14). So this keying
  does not inherit a settled licence; it inherits an unpaid one, **of the same kind**. Both debts
  are one debt.
- **Consequence for the paper.** Halting-by-tolerance is presented as a **direction that could
  resolve the halting problem**, with the locality violation admitted, not as a commitment. The
  slow rule |Δθ_u| < tol is clean and can be said to be; the fast keying is not.
- **Not resolved. No verdict is claimed here**, and this entry is the agent's reading of Bogacz on
  parameter convergence plus the user's decision of 2026-09-22.

**D13. The hidden variables are a log-weight field over the world state, not the world state.**
Divergence (interpretive), not an operation. Bogacz's state nodes each estimate a world quantity;
ours each carry the log-weight of one grid point of ζ (A21). Every operation stays an instance under
D6. What follows is that a statement about s has to be read off the field, which is D9's origin;
locality survives inside the network, and whether it binds the read-out is open
(`thesis_outline/sections_3-6.md` 5.5). Decided by: agent's record of a choice never entered, pending
user confirmation (A21).

**D11. The error-unit rate at σ ≠ 1.** Divergence of rate only, not exercised. `infer` integrates
τ_ε ε̇ = r/σ − ε, where his Eq. (54) is ε̇ = r − Σε: the fixed points agree and the relaxation
rates differ by the factor σ. No evaluation overrides a σ, so nothing reported depends on it. It
becomes live if a later phase unfixes σ.

### Citation findings: the tutorial as the prose cites it

| ID | Where | What the notebook says | What the tutorial says |
|---|---|---|---|
| CF1 | Text cell 3 §7, under Eq. (20) | his Eqs. (25) and (29) "are stated at the inference stage, before plasticity is introduced" | Both are in §2.5, after §2.4 *Learning model parameters*, introduced as the update rule for θ and called Hebbian. |
| CF2 | Text cell 3 §8.3 | "Bogacz gives exactly this analysis for the corresponding subsystem (his §5.1, following Eqs. 59–61)" | His eigenvalue analysis (Eq. 66) is of an error node and its interneuron with φ held constant, a subsystem this model does not have. What carries over is his statement that ε converges when φ is slower, and the method. "Exactly" and "corresponding" overstate. |
| CF3 | Appendix B, last paragraph before *Locality* | "the status of the corresponding claim in Bogacz, where inference is convex and plasticity is not" | The tutorial makes no convexity claim, and its running example g(v) = v² is non-convex in inference. |
| CF4 | Appendix A, under Eq. (A4) | Eq. (A4) is "local on the same terms as Eq. (20)" | See D10. Corrected 2026-09-13 (A17). |
| CF5 (retired 2026-09-29 with appendix_E) | Code Cell E1 `relay()` docstring; Code Cell E2 comment above the relay checks | the m-fold pooling "is the sharing Bogacz's Sec. 5 rejects for Sigma" | His §5 removes a matrix inverse. Appendix B dropped this claim for that reason and E.2 says so; the two code comments kept it. |
| CF6 | Text cell 3 Eq. (18); E.1 under Eq. (E3) | error units cite "Eqs. 53–54"; Θ tied to Θᵀ cites "Eqs. 53, 56" | Minor: the error units are his Eq. (54); Θᵀ appears in Eq. (53) and Θ in Eq. (54). |

**CF2 and CF3 resolved 2026-09-24** (agent, confirmed by user 2026-09-24; from an external review that named both; `agent/history.md` §20
RVF8). Text cell 3 §8.3 now says Bogacz gives an analysis of the same kind for a different
subsystem, an error node and its interneuron with φ held constant (his §5.1, Eq. 66), and that the
method is adopted and not the result. Appendix B now says the division matches his in form only: he
argues φ converges to values maximizing F under separated timescales (his §6) without a concavity
claim, which his g(v) = v² would not support, and his parameters never converge (his §2.4). The
same review found background §§2.2 and 2.4 and `appendix_E.ipynb` E.2 saying Rao and Ballard (1999)
did not impose locality; the tutorial (line 37) says their model fully satisfied it and Friston's
(2005) did not. Corrected at all three sites.

**CF1 resolved 2026-10-02** (the user, R2-150; `thesis_outline/revision 2.md` §17.69). Text cell 3 §7 now says
that Eqs. (25) and (29) "are stated for his single-node example (§2.5)". The same check of the
notebook's citations corrected five other attributions (Friston's variance minimum, as Bogacz reports
it; Gazdar's scalar implicature, the strong one; Katzir (2007), not a grammatical account; Grice, who
requires that an implicature be capable of being worked out; Danskin's theorem, which needs a compact
set) and is recorded in §§17.66–17.69 there.

---

## E. Quantity trace register

**Audited 2026-09-13** at the same commit, by the procedure of `agent/agent.md` §3.3, in two passes.
Every default, module constant and numeric literal in Code Cells 1–4 and E1–E3 was listed and
classed (`constants.txt`). Every number quoted in the markdown was matched against the stored
outputs of both notebooks (`prose_numbers.txt`): of 373, 273 match a stored output, 53 appear only
in `agent/history.md` §3, and 47 in neither. Setting aside section numbers and coordinate
pairs the matcher misread, 86 have no printed source. The matcher checks value and not provenance,
so a number with few significant figures can match by coincidence.

### What passes

- Every model default in code equals the value the prose states: K = 101, half-width 6, n = 10
  (θ_L = log 19), Λ = 8, μ_u = [1, 1], m = 2 with columns ζ and ζ² orthonormalized against the
  constant, every σ = 1, θ_u learned, θ_u(0) = 0, stopping tolerance 1e-9 with patience 10,
  dt = τ_ε/2, and the bound of commitment 7.
- Every closed form in code is the prose equation, generalized to arbitrary σ and G where the prose
  is written at σ = 1 and m = 1: Eqs. (15)–(16), (21)–(22), (B2).
- q_lit, the tempered control and the model are kept apart in code names (`literal_fixed_point`,
  `theta_u=0.0`, the learned θ_u) and in every printed label.
- Every fixed-θ_u evaluation in Code Cells 2–4 is labelled a control in its output, and each
  matches a row of reach.md §5.C.

### Entries

**E1. The code's H is not −∇²F, as the prose defines it.** Class (e); the code is right and the
prose would change. Text cell 3 (inventory, commitment 7, Eq. 20, §8.3) defines H = −∇²F.
`stiffest_state_rate` computes the Hessian in the coordinates of D6, the quadrature metric, which
is what §8.3's characteristic equation needs, and every quoted λ_max(H) is that one. The two
differ: 3.0000 against 2.0647 at θ_u = 1, and 810.6907 against 809.8088 at θ\* (V2). Eqs. (21)–(22)
are unaffected, since the quadratic form is the same in either coordinates.
**Finding 2026-09-24 (agent, confirmed by user 2026-09-24; external review; `agent/history.md` §20 RVF5):** that last clause holds only with
the matching pairing, and Text cell 3 wrote neither. Eqs. (21)–(22) wrote an ordinary vᵀ∇²F v while
§8 defines ∇²F as the metric operator G⁻¹∂²F/∂x², which is self-adjoint in G and not symmetric: at
θ\* the ordinary symmetric part of H has least eigenvalue −0.7109 while H's is 1.0000. The equations
now write the coordinate Hessian ∂²F/∂x², and §8 says the form equals the G-pairing of ∇²F and that
H is positive definite in G.
**Resolved 2026-09-23** (user approved the §8 restructure, `agent/review_2026-09-23_proof_scope.md` PS7): Text cell 3 §8 now states
the metric G = diag(W, I_m) and defines H in it, and commitment 7 and §8.3 cite that H.

**E2. The first line of Eq. (19) is not ∂F/∂φ_S.** Class (e); the code is right and the prose would
change. Differentiating Eq. (13) gives ∂F/∂φ_S = −W(ε_S + ε_L). Eq. (19) writes −ε_S − ε_L, which
is W⁻¹∂F/∂φ_S (V1: a gap of up to 12.2 against the plain partial, 2.2e-16 against the metric one).
Part A's gradient check divides by w_k, so it tests the metric gradient. §8.2's argument that F
rises still holds, in that metric. Stating D6 repairs both E1 and E2.
**Resolved 2026-09-23** with E1: Eq. (19) now writes ∇_{φ_S}F in the metric of §8, and the sentence
under it says the right-hand sides equal that gradient only when the error units sit at their
residuals.

**E3. The gradient at θ_u = 0 is misstated in three places.** Class (e). Its value is
⟨μ_u, Σ_y c_y⟩/(S·|Y|) = −6.8187, which the learning probe prints (V4).
- Text cell 3 §7 writes ⟨μ_u, Σ_y c_y⟩/|Y|, which is −13.64.
- The `theta_u_learning_probe` docstring writes ⟨μ_u, Σ_y c_y⟩/S, which is −20.46.
- Appendix B writes /(2|Y|) "at σ_L = σ_S": the right value at the model's σ, under the wrong
  condition. It needs S = 2; at σ_S = 3 the value is −3.41, not −6.82.

What these sentences use the value for, that it is nonzero, is unaffected.

**E4. "The elicited prior".** Class (e). **Resolved 2026-09-13** (A15, `agent/history.md` §2):
reworded at every site, and Text cell 3 §3.4 now gives the user's reason for a Gaussian default.
The finding as audited: The Gaussian of mean 0 and
precision 1 in ζ is called elicited in Text cell 3 (the inventory's "fixed (elicited)", and §3.4),
in Text cell 4 Part C three times, in Appendix B, in the `gaussian_world_prior` docstring and in one
printed line of Code Cell 2. No elicitation source for those values appears in either notebook, and
neither outline reports an elicitation having been run (`sections_3-5_outline.md` line 262 notes
that no human data exist yet). If the prior is a placeholder, calling it elicited borrows an
empirical warrant the model does not have (composition guide Entry 2a).

**E5. Part A's relaxation statistic.** Class (e), minor. Text cell 4 Part A describes the rate as
the least-squares slope of log‖φ_S − φ_S\*‖; the code fits the slope of the log of the largest
derivative over all units. Both decay at the slowest rate asymptotically, but they are different
quantities. The window's comment ("from 1e6 down to 1e3 times the settling tolerance") hard-codes
1e-10, the tolerance before T11; the tolerance is now 1e-9.

**E6. Stale numbers and quotations.** Class (e).
- E.1, under Eq. (E4a): "Code Cell E2 measures the gap at 1.78e-14". The stored output reads
  1.90e-15. Corrected 2026-09-13.
- E.3 *Revised*, sixth row, quotes Text cell 3 §7: "The only departure from Eq. (25) is the
  contraction against b…". No such sentence remains in `main.ipynb`.
- E.3 *Unaffected*: "every number in Code cells 9 and 10" uses the numbering before 2026-09-09;
  they are Code Cells 3 and 4.
- Text cell 2, last sentence: "a discrete analogue of uncertainty learning, where w plays the role
  of a scalar precision". The model learns no precision (A6), and w now names the quadrature
  weights. The pseudocode cell likewise sketches Σ-learning clamped at 1e-3, where the model fixes
  σ at the floor of 1.

**E7. Prose numbers printed by no cell and no recorded script.** **Resolved 2026-09-13** (C6, I10,
`agent/history.md` §2): every number below is now printed by a code cell. A re-run of the audit
over 365 quoted numbers finds none unsourced; its 9 unmatched are section numbers and coordinate
pairs (`agent/audits/2026-09-13/after_e7/`). Recomputing them corrected several quoted values (F1, F3–F7,
F9 there) and raised F2 and F8, now O5 and O6. The finding as audited: class (e) until sourced. ★ marks
the ones an argument rests on.
- Text cell 3 §2: Gram rank 3, condition number 21.0, θ_L AWX = I₃ to 2.4e-15. A and g_y exist
  only in the prose.
- Text cell 4 Part C: c_some = [+961.66, −529.77] and c_all = [+961.66, +208.51] under the
  delta-like prior ★ (the parity account of the some/all asymmetry); Eq. (23) exact to 1.8e-15;
  Δ_some at most −0.0664 as θ_u → 0.
- Text cell 5: B^TWℓ₀ = [0, −18.5996] (Eq. 30); along μ_u = v[1, 1], θ\* from −143.2577 to −8.8983
  and the contrast from 5.8608 to 5.8152; Δ_some from +0.0080 to +0.0109 and Δ_all from −0.3598
  to −0.2914 at θ_u = 1 across the six settings (Code Cell 3's control table prints E[s], not
  shifts).
- Appendix B: the c_y table (−12.83178, −24.36744; −21.9509, −15.2484, −3.7127); the maximizer
  +22.578 with the signs reversed; cos(μ_u, c) = −0.986, −0.414, −0.167; F̃ = −420.209 and
  ‖r_S‖ = 22.5, 15.8, 22.5; per-presentation updates agreeing with batched ones to 4e-3 at −16.73
  and 1.6e-4 at −24.83 ★ (the basis of "the batching is not load-bearing"); the exposure table of
  seven θ\* ★ (the basis of *Alternative spaces*).
- Appendix C §§3 and 5: the unseen direction [0.512, −0.485, 1.000, 0.043], and the collapses at
  ±6.9e-18. The §7.1 script covers §6 only.
- Appendix D §1: the agreements of 5.3e-15, 1.4e-14 and 4.4e-16 under the T convention. The §7.1
  script computes only ‖r_S‖.
- Appendix E.1: the relay bounds under the other Part D priors (1.18e-3, 8.26e-5, 1.26e-7,
  7.06e-9) and the counts of decreasing F steps (six, fifty-eight, worst −8.35), which appear in
  reach.md's prose and in no recorded script.
- One line of arithmetic from a formula on the page, listed for completeness and not counted:
  log 64 = 4.16; (e⁶ + 1)/2 = 202.21 with θ_L = 5.99894 and 6.00389; the stiffness
  ratios and largest dt in the *Integration cost* table; +0.0075 per unit in Text cell 5 §3.

**E8. The mask sharpness is used but never defined.** Class (a), incomplete.
`exclusion_indicator` builds the smooth mask as the logistic of margin/sharpness, at sharpness 0.1,
0.5, 1 and 2 in Part A, and commitment 6 and Appendix B list the sharpness among θ\*'s inputs. The
prose says only that χ_y becomes a profile in [0,1]^K (§9.2), and defines neither the form nor the
parameter (composition guide Entry 5c).

**E9. Comment drift, including one mirror difference E3 cannot see.** Hygiene (`agent/agent.md` §5.5),
not quantities.
- Code Cell 2 calls the Λ×α sweep "Code Cell 3" in two comments, above `DELTA_ALL_ALPHA` and above
  the third figure. E2 corrected the first and kept the second. E3 compares printed output only, so
  it cannot see comments.
- Code Cell E1's `relay()` docstring says the prose "has NOT yet been lifted to this reading; that
  edit is outstanding". The prose now carries Eq. (B4) and the pointers to Appendix E.
- Changelog wording in code cell 1 ("ell_0 has moved to g_L", "where it coupled to the sum
  ell_0 + phi_L before"), mirrored in E1, and "used to be enough" in E1's `infer` docstring; some
  comments also use " -- " as sentence punctuation.

**E10. Implementation constants not yet recorded.** Class (d); now I9.

**E11. A value that silently assumes defaults.** Class (d), minor. `mu_u_probe` prints
"+0.3333 b_j at theta_u = 1" from a hard-coded 1/3, whatever its `theta_u` argument or σ.

**E12. Code Cell 2b's quantities (added 2026-09-14, B9).** Classed by the agent, confirmed by the
user 2026-09-14.
- `STRONG_LAMBDA` = `DELTA_ALL_LAMBDA` = 512: class (c), a stated departure from the model's Λ = 8,
  justified by B3's override threshold and B9. Every row of Code Cell 2b carries it and the table
  prints it.
- The table, tempering/utility split, condition counts, realizability thresholds and delta read-out
  rows: class (b), the statistics of B2, B7, Eqs. (25)–(27) and (37), computed by Code Cell 2's
  functions.
- `strong_lambda_comparison` and `headroom_report`: class (b), the same statistics side by side
  (B6's headroom, for every row).
- `cell_margin_report`'s "nodes below" and "inside against outside": class (b) under B7's boundary
  check, extended from the delta-like row to every row. Not yet defined in prose: Text cell 4b is a
  scope paragraph until the prose pass.
- Every number Code Cell 2b prints is class (e) for prose until Text cell 4b or Parts C–D quote it
  against the executed output (`agent/history.md` §7 §5).

**E13. Part D quoted all-region masses no cell printed (found 2026-09-14, prose pass F15).** Class (e),
resolved. q_lit under *some* (0.0504 flat, 0.1368 Beta(3,1)) and the tempered control (0.0066, 0.1357,
0.2356) were quoted at four decimals and printed by no cell. `base_prior_sweep` now prints the
all-region masses of q_lit, the tempered control and the full network beside the tempering/utility
split, in Code Cells 2 and 2b (and E2, E2b).

**E14. The quantities T1-T3 added (2026-09-15).** Classed by the agent; the naming of the two
single-part fields is the user's (C8).
- Code Cells 2 and 2b (and E2, E2b): the modes in s, the mode shift in s and in grid steps k\* − k₀,
  the two mode criteria and their conjunction, the gap between the two largest nodes, and the counts
  and agreement: class (b), statistics of the delta read-out (B7, B8), defined in Text cell 4 Part D.
- The grid spacing printed in that block's legend: class (d), read from the grid of I6 rather than
  stored as a constant.
- Code Cell 4, `lambda_alpha_sweep`: per cell under *some*, the mode nodes of φ_S\*, ℓ₀ and ℓ₀ − φ_L,
  the modes of φ_S\* and ℓ₀ in s, whether φ_S\*'s mode lies outside the cell of *all*, and the
  smallest top-2 gap of the three fields: class (b). `plane_summary`'s counts, agreement, the 35-cell
  table and the six floors: class (b). Signs are read with I5's zero band.
- Code Cell C, `utility_split_report` (Appendix C §8): the tilt and width coefficients of the utility
  field, the span-B residual, the two slopes at the tempered control's mode, the modes and all-region
  masses of the four fields, the plane counts, the distances from c/2, the Gram and exact-form
  errors, and the limit field's mode and criteria: class (b), statistics of Eqs. (15), (16), (23) and
  (24) defined in Appendix C §8.
- The two single-part fields, the tempered control plus tilt alone and plus width alone:
  **counterfactual manipulations** (C8), controls in nature but not manipulations of the model, since
  no setting of θ_u, Λ or μ_u produces either. Their printed numbers are class (b). B4's list of
  retained fixed-θ_u controls is unaffected, since neither field is an evaluation the model is run in.
- Appendix C §1 writes every projection per unit Λ; §8's coefficients are the exception, each at its
  configuration's own Λ and θ_u\*, and §8 says so.
- Code Cell 2b's own quantities stay under E12, and E13's masses are unchanged.

**E15. The quantities Code Cell D's Sec. 5 adds (2026-09-18, task U3 of
`agent/history.md` §13; entered 2026-09-21 in U14, having been
missed when U3 closed).** Classed by the agent. Nothing here is class (e): every number the prose of
Appendix D Sec. 5, §3.2, §3.3 and §4.1.1 quotes is printed by this block.
- The couplings c_y under Eq. (9) and under Eq. (D5), per utterance, and the two identities
  c(g_L) − c(g_S) = 2BᵀWℓ₀ and c(g_L) + c(g_S) = −2BᵀWφ_L: **class (a)**, c_y being Eq. (16)'s
  quantity and Eq. (D7) naming the identities.
- BᵀW1, ⟨1, ℓ₀ − φ_L⟩_W per utterance, and c_y's invariance to an additive constant on the field:
  **class (a)**, projections of Eq. (3) taken on Eq. (15)'s field, defined in Appendix D Sec. 5 and
  quoted by §3.3 as R19's warning.
- The σ-limit table, max |φ_S\* − (ℓ₀ − φ_L)| at σ_S = 1e6 and σ_L = 1e6 under both placements:
  **class (a)** in the fields compared; the two σ settings are **controls (c)**, labelled as such,
  and θ_u = 1 there is a fixed-θ_u control under B4, also labelled.
- The same-φ_u agreement, the (σ_L − σ_S)ℓ₀/S difference, and the φ_u\*/φ_S\* gaps at θ_u = 1:
  **class (a)**, with the same two controls.
- Part D's five priors under both placements at Λ = 8 and Λ = 512 — θ\*, q_lit, q_H, the shift and
  the two q criteria: **class (b)**, Text cell 4's statistics (Eqs. 25–27, 37) computed by Code
  Cell 2's own `criterion_for_some`.
- **The alternative placement itself** (g_L = −φ_S with g_S = ℓ₀ + θ_u Bφ_u, Eq. D5, and every field
  and θ\* built from it): a **counterfactual manipulation (C8)**, not a control, since no setting of
  the model produces it. The cell's labels and the prose both say so, and B4's list of retained
  fixed-θ_u controls is unaffected.
- Bogacz status: Eq. (D5) has Eq. (9)'s, an instance under restriction (A3, D3), so §3.2 registers
  no new divergence.

**E16. The quantities Code Cell F adds (2026-09-22, tasks T2 and T9).** Classed by the agent.
Nothing here is class (e): every number Appendix F and §5.2 quote is printed by this cell.
- The five Voronoi cells at n = 4, θ_L = log 7, the cell boundaries, and each class's entry χ_y with
  its kernel: **class (a)**, Eqs. (A1) and (A5) evaluated at a setting. n = 4 is A20's setting; the
  default n = 10 is untouched and the cell prints its θ_u\* = −28.4375 to show it.
- The elicited prior pushed onto the grid, and the uniform-prior push-forward check
  (0.1927, 0.2003, 0.2139, 0.2003, 0.1927): **class (a)** in the field, with the departure from 1/5
  reported as the grid's rather than corrected.
- Each item's model profile at θ_u\*, and the literal listener's at the same Λ: **class (a)**, the
  fields of Eqs. (15)–(16) and `literal_fixed_point`'s baseline, read out in cells.
- Mean scale position, peak cell, and the class profiles: **class (b)**, summaries of the read-out
  in the authors' own coordinate.
- R² of Eq. (F2), by class and pooled, for the model and for q_lit: **class (b)**. It is a statistic
  of the model *against* data, which is why the data file has to be present (A20).
- **The fitted Λ per class, and the Λ ladder**: **class (c), a control with a scope**. Λ is fitted
  here and nowhere else in the project, because H1 is a claim about Λ; every printed Λ is labelled
  fitted. What the ladder yields is a bracket, not a location, and the cell prints the bracket.
- κ_y = BᵀWχ_y for *all* and *some* at n = 4, their identical tilt (differing by 0.0e+00), their
  opposite width (summing to 0.0e+00), and the midpoint cut's 1.2e-17 width: **class (a)**,
  Appendix C §5's parity argument evaluated at this n. The unweighted 0.0194 is printed beside it
  and labelled as the node's own mass, not a property of the cut.
- **A defect in the source audit, corrected here.** One image set, `curved_greenline`, drew no
  Experiment 3 response at all, for both of its adjectives. `agent/audits/2026-09-17-scale-classes/`
  scored the model against those 10 rows as measured zeros, which is a comparison against nothing.
  Dropping them moves the maximum class's R² from 0.953 to **0.993** and the minimum class's from
  0.401 to **0.434** — the maximum class crossing from below the published ST and QF values to above
  them — and the minimum class's measured image-type difference from −1.13 to **−0.83**. Code Cell F
  drops them and prints both row counts, 155 and 115. **Every number O13 recorded from that audit is
  superseded**; O13 now carries the printed values.
- Bogacz status: no new operation. The cell evaluates Eqs. (15)–(16) and (B2) at a setting, so §3.2
  registers no new divergence.

**E17. The grid half-width, and what the verdicts depend on (2026-09-23).** Classed by the agent;
raised by another agent's report that widening the logit range from ±6 to ±8 overturns the results.
Evidence: `agent/audits/2026-09-23-grid-half-width/`. **Everything the audit prints is class (e)** — no
cell varies the half-width — so none of it reaches prose, and §4.1.2's guard below is written without
a number from it.

- **The report is substantially right, and its framing is wrong.** The controlling quantity is not
  the half-width Z but **Z − θ_L, the width of the *all*-cell in log-odds**. θ_L = log(2n−1), so n
  moves one end of that cell and Z the other; at Z = 8 the conjunction returns once the cell is
  narrowed again (n = 50, 74), and likewise at Z = 10 and 12 with n = 400 and 3000. Neither Z nor n
  predicts the verdict alone. It is not an exact invariant of Z − θ_L and is not claimed to be.
- **Not numerical.** q_H equals Eq. (24)'s limit to four decimals at every Z, so the model is on its
  own amplification asymptote and this is a property of ½(I + BBᵀW)(ℓ₀ − φ_L). The entry never leaks
  (~1e-170), q_lit is flat at ≈ 0.05 across every Z, and the effect survives holding the node
  spacing fixed. The channel is that **B is ζ and ζ² orthonormalized on [−Z, Z]**, so the basis is
  rebuilt by the grid.
- **§4.1.5's plane collapses**: both conditions together in 68, 33, 5, 0, 0 of 121 cells at
  Z = 5, 6, 6.5, 7, 8, with both floors moving, so the *opposing floors* reading is Z-conditional
  too. Z = 6 returns 33 with least Λ = 64 over α = 1 to 128, which is what §4.1.5 reports, so the
  sweep computes the notebook's own quantity.
- **Appendix F's claims survive; its numbers are conditional.** H1's content — the maximum class
  unbounded in Λ, the minimum class with an interior optimum — holds at Z = 5, 6, 7, 8 alike, as do
  the maximum class's R² and the image-type signs. The minimum class's bracket and R² move. §5.2's
  H1 sentence is therefore safe and its "bracketed between 32 and 48" is not.
- **Why they differ, and the first reading of it was wrong.** It is **not** that a wider interval
  holds more mass: the settled field stays normalizable (its ζ² coefficient is negative at every Z
  measured) and the top node's share is ~0, so nothing piles at the cut. **B is orthonormalized on
  the grid, so **φ_S\*'s own shape moves with Z**: fitting it to a quadratic, its peak
  runs 1.70, 2.39, 2.78, 3.17, 3.61, 4.24 over Z = 5 to 8 and **crosses θ_L = 2.944 between Z = 6.5
  and 7, which is exactly where q_H passes ½**. That peak is the peak of φ_S\*, which Eq. (12) makes
  q's mode as well, so neither read-out escapes it; the notebook reports it in s while θ_L is a
  threshold in ζ. **The general form: a mass above a fixed cut, and the peak's own location, both
  move with the half-width; a statistic comparing shapes across items does not.** Appendix F scores
  R² over profiles across items, which is the second kind;
  it runs at Z − θ_L = 4.05, inside the region where the conjunction is already at zero cells, and
  is unaffected there.
- **The dependence sits below the criterion, which is why reformulating the criterion cannot remove
  it.** Eq. (24)'s limit is ½(I + P)f with **P = BBᵀW the W-orthogonal projection onto
  span{ζ, ζ²}**. P depends on that span and on the measure, not on which orthonormal basis of the
  span the code builds: rotating B by an arbitrary orthogonal Q moves Pf by 2.3e-13 (seeded
  2026-09-23; the figure quoted before that was from an unseeded draw and moved between runs).
  **P itself
  moves with Z**, because the projection is taken in L²([−Z, Z]) — projecting the *same* field,
  Pf at ζ = −3, −1, 0, 1, 3, 5 shifts by +53.5, −9.8, −20.5, −17.8, +7.8 and **+80.8** between
  Z = 6 and Z = 8. So what "the ζ and ζ² components of the field" *means* is truncation-dependent,
  and the amplification doubles that component. Reformulating the criterion changes only whether a
  statistic is sensitive to this; it does not remove it. Removing it would need the projection taken
  under a fixed reference measure instead of the quadrature one, which breaks **BᵀWB = I** —
  assumed by Eq. (B2)'s closed form. *The orthonormality that makes the closed forms exact is the
  same thing that ties the utility basis to the truncation.*
- **The peak-crossing is sufficient for failure, not equivalent to it, and the first write-up of
  this entry overstated it.** "peak < θ_L" is not a quantity invented here: it is **Text cell 4's
  mode position criterion verbatim**, ζ_{k\*} < θ_L, met when the mode lies outside the cell of
  *all*. So what the half-width moves is that criterion's own left-hand side. Across 32
  configurations (four priors × Λ ∈ {8, 512} × Z ∈ {5,6,7,8}), it and the q conjunction agree in
  only **13**. Every row whose peak sits above θ_L fails
  the conjunction (6 of 6), and many rows whose peak is below it fail anyway, because the *first*
  condition q_H < q_lit fails independently — it is the more fragile of the two, collapsing
  113 → **74 → 24 → 0** → 0 over Z against the second's 76 → 59 → 48 → 25 → 14 (corrected
  2026-09-23; see the finding below). By Z = 7 the shift criterion is met in **no cell of the plane**
  while the position criterion still holds in 25, so **the position criterion is the more robust of
  the two under the half-width**, not the less. **The conjunction is
  therefore not "a claim about where the peak sits"**; the peak is the channel Z acts through, and
  the two must not be identified.
- **§4.1.5's 20-cell gap between the two read-outs moves too, and the part the section argues from
  does not.** Sweeping the plane on both conjunctions — q shift ∧ q position against mode shift ∧
  mode position — Z = 6 returns **33 (q), 13 (delta), gap 20, delta a strict subset**, which is what
  §4.1.5 and R12/R14 report, and its least α at which the mode shift criterion is met anywhere is
  **16**, which is that section's "never met at α ≤ 8". Both are Z = 6 figures: the gap runs
  **31, 20, 4, 0, 0** and the least α runs **8, 16, 32, 32, 128** over Z = 5, 6, 6.5, 7, 8.
  **Robust: the delta conjunction is a strict subset of the q conjunction at every Z, with 0
  reversals in all 605 cells**, so the left arm existing only under q stands, and so does R14's
  instruction to derive no evidence for a missing level from the V. **Caution:** a gap of 0 at
  Z ≥ 7 means *both* conjunctions are empty, not that the read-outs agree.
- **Depends on it:** §§4.1.4, 4.1.5, 4.1.6 and §6 item 3 through the conjunction; §4.1.2's guard, widened
  2026-09-23; I6, which was an empty entry and now carries this as its evidence.
- **Settled by the user, 2026-09-23: the criterion's form does not change.** The options and their
  costs were put to them — report the peak instead (no robustness, the peak is what moves); state
  the criterion on φ_S contrasts (real invariance, but it stops being a claim about belief mass and
  the RSA comparison goes with it); a shape-agreement statistic (Z-robust but needs data to agree
  with, which §4.1.4 has none of); project under a fixed reference measure (removes the dependence,
  breaks BᵀWB = I). **Answer: no.** The agent's recommendation was the same, on the ground that the
  dependence sits below the criterion, so reformulating relocates it rather than removing it.
- **Finding, 2026-09-23: this entry's first-condition series was counted by the wrong rule, and
  the audit is now reconciled with the notebook cell by cell.** The audit read the q shift criterion
  met in **77** cells at Z = 6 where Code Cell 4 prints **74**. Every other column already agreed
  exactly: 59, 33, 67, 13, 20. The cause is the rule and not the grid, the audit having run at the
  notebook's own Z = 6 and K = 101. Code Cell 4 reads the shift's sign through **I5's zero band of
  1e-12**; the audit's `criterion()` read a bare `q - lit < 0`. The three cells are all α = 1024
  with q = q_lit = 1.000000 and shifts of −1.1e−16, −6.7e−16 and −4.0e−13, differences of equal
  numbers where the prior has overridden the entry, which is what I5's band exists to exclude.
  **None of the three meets the q position criterion**, so the conjunction counted 33 under either
  rule and nothing this entry argues from ever moved. The notebook is right and the error was
  confined to one column. `criterion()` now applies the band, the audit's **block 8** prints the
  reconciliation, and block 3's first column reads 113, 74, 24, 0, 0. Block 7 is unchanged. The
  random rotation of block 6 is seeded as well, so two consecutive runs of the script are
  byte-identical, which it was not before.
- **Settled by the user, 2026-09-23: Z does not need printed evidence.** The Z half of §4.1.2's guard
  stays qualitative and no cell is added to sweep the half-width. The audit remains class (e) and
  the guard quotes no number from it. **This is the disposition, not a holding position** — do not
  reopen it as an outstanding task.
- **SUPERSEDED the same day by the user, who reopened it: Z is printed.** The ruling above stands
  as the record of what was decided and is no longer the disposition. Appendix A's cell gained a
  half-width ladder beside its ladder in n, running the same four criteria and recounting Code
  Cell 4's plane at each Z; Code Cell 2's specification check gained the K-against-Z contrast; and
  Code Cell F gained F.10, R² at every half-width. **What those cells print is no longer class (e)**
  and §4.1.2's guard is sourced at both ends. The audit keeps its class for everything the cells do
  not print, which is most of this entry: the mechanism blocks, the projection measurements, the
  32-configuration agreement count and the Appendix F brackets. Recorded as Z1-Z6 of
  `thesis_outline/revisions.md` §13.
- **And the reopening corrected B12.** The counts printed at other half-widths show that the
  baseline-conditioned counts empty as fast as the conjunction does, which is the opposite of the
  Z robustness B12 first recorded as its reason. See B12's own correction; nothing in any section
  had relied on it.

**E18. The quantities `peak_locality_report` adds (2026-09-23, PS11 of
`agent/review_2026-09-23_proof_scope.md`).** Classed by the agent.
- **(b) reported statistics**, defined in Appendix A's closing paragraph: the number of strict
  local maxima of φ_S\* and of ℓ₀ under *some* (a run of equal values counting once, at its first
  node, which is the argmax's tie-break of I12), and the agreement of the two neighbour rules with
  the argmax. Nothing reads them back into the model.
- **(c) a control**, labelled as one in the output and in the prose: the Beta(1, β) priors,
  β ∈ {3, 16, 64, 256}, at Λ = 8 and STRONG_LAMBDA, configurations the network is actually run in
  and the evaluation does not use.
- **(d) no new implementation constant.** The ladders are Code Cell A's own (HALF_WIDTHS,
  NODE_SPACING, the n ladder of `granularity_report`); K = 101, 201, 401 repeats Code Cell 2's
  refinement check.
- **A finding the prototype made, recorded because it would otherwise recur.** A strict
  "larger than both neighbours" test finds **no** maximum of ℓ₀ for a prior symmetric about ζ = 0
  on a grid with an even node count: the two central nodes are exactly equal (Z = 5, 7, 8, 10 of
  the Z ladder, K = 84, 118, 134, 168). The count is therefore tie-aware, matching the argmax.

**E19. The quantities `node_count_report` adds (2026-09-24, NK1 of
`agent/history.md` §17).** Classed by the agent.
- **(b) reported statistics**: the four criteria and two conjunctions at other node counts, cell by
  cell agreement with K = 801 and between K = 401 and 801 (the floor), Part D statuses agreeing,
  the cells that change status from K = 101, and two grid descriptors per rung: the first node
  inside the all-region, and its lower edge (that node minus half the spacing), each less θ_L.
  Nothing reads them back into the model.
- **(c) a control**, labelled as one in the output: the same ladder with exclusion sharpness 0.1,
  the smooth mask of Code Cell 2's Sec. 1 check.
- **(d) two ladders**, `FINE_NODE_COUNTS` (101 to 1601, doubling) and `COARSE_NODE_COUNTS` (odd K
  from 101 to 5). Odd K only at the coarse end, since an even K ties the central nodes of a
  symmetric prior (E18). No model constant changes; K = 101 stays the default everywhere else.

**E20. The quantities Code Cell G adds (2026-09-24, CX1 of `agent/history.md` §19).**
Classed by the agent.
- **(b) reported statistics** of the simulation, defined in Appendix G: the largest gap between H's
  eigenvalues and Eq. (G1), relative to λ_max; κ(H); the stiffness ratio printed beside it for
  contrast; the Euler step count N, N/κ(H), the largest derivative's decay per step over the second
  half of a run times 8κ(H), and N dt/τ_φ. Nothing reads them back into the model.
- **(c) a control**, labelled as one in the output and justified in Appendix G §3: θ_u fixed at 2,
  5, 10 and 20 for the step counts, and at 20 for the wall clock.
- **(d) ladders**: `SPECTRUM_NODE_COUNTS` (51, 101, 201), `SPECTRUM_BASIS_DEGREES` (1, 2, 3),
  `STEP_COUNT_THETAS`, `TIMING_NODE_COUNTS` (101 to 3201). The spectrum check also evaluates H at
  θ_u = 0, 1, 10, θ* and 1000, as arguments of a matrix and not as configurations run. No model
  constant changes.
- **Wall clock** behind `cost:` (agent.md §2 item 3, §5.2).
- **Added 2026-09-24 (CX5), class (b):** the largest gap between `stiffest_state_rate` and the dense
  matrix's largest eigenvalue, relative to it, over the 45 spectrum configurations and over 90 more
  at σ (L, S, u) ∈ {(2, 1, 1), (1, 3, 1), (2.5, 4, 1.5)} with an orthonormal, a seeded random and a
  rank-deficient basis set on probe networks for the check alone; class (d): `GENERAL_SIGMAS`.

**E21. The quantities the 2026-09-24 review adds to Code Cells F and G (`agent/history.md` §20 RV1,
RV2).** Classed by the agent, confirmed by the user 2026-09-24.
- **Code Cell F, (c) a control:** the tempered control, θ_u = 0 at the model's σ, field
  ½(ℓ₀ − φ_L) (agent.md §3.3's second object), now printed in F.2's profiles, F.3's R² and F.9(d)'s
  displacements under that name. **(b) reported statistics:** F.3's "tempering" (tempered − q_lit)
  and "utility" (model − tempered) columns, which replace the single "utility gain"; F.9(d)'s
  displacements measured from the tempered control, with tempered − q_lit beside them.
- **Code Cell G, (b) reported statistics:** 'recurrence', −8κ(H) log μ₁ with μ₁ the slow factor of
  `infer`'s update order at λ_min(H) = 1 (Appendix G §3), beside the measured decay; whether every
  mode's two factors are real, and the largest in modulus; in block 2b, λ_max(H), the start's
  largest derivative a, the slowest mode's share a₁ read off the run, N, and the count predicted from
  a₁. **(c) a control:** θ_u fixed at 5 for block 2b. **(d) a ladder:** `N_LADDER` (2, 10, 100).
  No model constant changes.
