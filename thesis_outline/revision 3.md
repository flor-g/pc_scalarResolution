# Revision 3: the relay does not make the update of \(\theta_u\) local

Opened 2026-09-29. This file records what is known about one finding. It proposes no plan yet.
Procedure as in `revision 2.md`: every change is specified here first, and nothing is applied
without the user's word. Nothing has been applied under this file.

## 0. The user's instruction (verbatim, 2026-09-29)

> Start a new revision3.md for this new finding on relay. We wouldn't want to hide anything. List
> what we currently know in it and we will figure out a plan from there.

The file is named `revision 3.md`, following `revision 2.md`.

## 1. How the finding arose

- On 2026-09-29 the user pasted an external review of Section 3. Its point 7 said:
  - the relay's learning rule, \(\tau_\theta\dot\theta_u=\sum_kw_k\varepsilon_{S,k}r_k\), pools
    products across \(K\) relay/error pairs;
  - calling the connection "one projection" states an interpretation without a mechanism.
- The agent checked the claim against appendix B's own criterion for locality and found the problem
  more serious than the review states (`revision 2.md` §15, S3R7).
- The user asked what the violation implies for the commitment to locality, and what conditional
  wording would cost. The agent's answer, given in chat, is summarized in §§4–6 below.
- **S3R7 of `revision 2.md` is superseded by this file.** Its "conditional" wording is not to be
  applied; the agent withdrew it (§6.1). Q39 moves here.

## 2. The finding

### 2.1 The equations involved

Throughout, \(m=2\), \(B=[b_1,\dots,b_m]\in\mathbb R^{K\times m}\), and \(\langle\cdot,\cdot\rangle\)
is the quadrature inner product (text cell 3, Eq. 2).

- **Without the relay** (`main.ipynb`), the gradient of the one scalar gain is
  \[
  \frac{\partial\mathcal F}{\partial\theta_u}=\sum_{j=1}^m\varphi_{u,j}\langle\varepsilon_S,b_j\rangle
  \qquad\text{(Eq. B4)}.
  \]
  Each summand is a Hebbian product at utility unit \(j\); the sum spans \(m\) units. Appendix B
  states that this violates local plasticity, and `main.ipynb` implements it as such (decision A12).
- **With the relay** (`appendix_E.ipynb`):
  - relay units: \(\tau_r\dot r=B\varphi_u-r\), so \(r^\ast=B\varphi_u\) (Eq. E1);
  - prediction: \(g_S=\theta_ur\) (Eq. E2);
  - ascending path: \(\tau_\varphi\dot\varphi_u=-\varepsilon_u+\theta_u\big(\langle b_1,\varepsilon_S\rangle,\dots,\langle b_m,\varepsilon_S\rangle\big)^{\mathsf T}\) (Eq. E3);
  - learning rule: \(\tau_\theta\dot\theta_u=\langle\varepsilon_S,r\rangle=\sum_kw_k\varepsilon_{S,k}r_k\) (Eq. E4);
  - identity: \(\langle\varepsilon_S,B\varphi_u\rangle=\sum_j\varphi_{u,j}\langle\varepsilon_S,b_j\rangle\) (Eq. E4a).

### 2.2 Why the relay does not make Eq. (E4) local

1. **Appendix B's defence at \(m=1\) rests on a pooled signal present at one site.** In appendix B's
   words (*What fails at \(m>1\)*), the single-projection commitment "licenses pooling across the
   \(K\) terminals of *one* projection, and it does so because Eq. (19) already obliges
   \(\langle\varepsilon_S,b\rangle\) to exist as one signal at one site. Nothing obliges the sum over
   \(j\) to exist anywhere". At \(m=1\) the site is the one utility unit. It holds \(\varphi_u\) and
   receives \(\langle\varepsilon_S,b\rangle\) through the ascending path, so both factors of Eq. (20)
   are there (but see U1 in §7).
2. **With the relay, no unit receives \(\langle\varepsilon_S,r\rangle\).**
   - The ascending path, Eq. (E3), delivers \(\langle b_j,\varepsilon_S\rangle\) to utility unit
     \(j\), one per unit.
   - Eq. (E4) needs \(\langle\varepsilon_S,r\rangle\), which by Eq. (E4a) is
     \(\sum_j\varphi_{u,j}\langle b_j,\varepsilon_S\rangle\).
   - That is Eq. (B4)'s sum over \(j\), unchanged. The criterion appendix B applies at \(m>1\)
     ("Nothing obliges the sum over \(j\) to exist anywhere") applies to Eq. (E4) as well.
3. **The relay projection is not one neuron's projection.**
   - Appendix B's "one projection" at \(m=1\) is the axon of one presynaptic unit, with terminal
     profile \(b\).
   - The \(r\to\varepsilon_S\) connection runs from \(K\) relay units to \(K\) error units.
   - A gain shared across those \(K\) synapses is shared across synapses on different neurons. That
     is appendix B's own definition of weight sharing: "the update of a single parameter reads
     products formed at synapses on several different neurons".
4. **The forward sum needed no relay.** Without the relay, error unit \(k\) receives
   \(\theta_u\sum_jB_{kj}\varphi_{u,j}\) as a weighted sum of its own afferents from the \(m\)
   utility units. That is already local computation. The relay therefore makes nothing local that
   was not local before. Its only purpose was the learning rule (appendix_E, E.0: "It inserts one
   node, and resolves the violation by relocating the sum"), and it does not achieve it.

### 2.3 Where appendix_E's argument went wrong

E.2 answers "the obvious objection" (that the nonlocality has been relabelled) for the *dendritic*
sum \(\sum_jB_{kj}\varphi_{u,j}\), which local computation does permit. It does not address the
*plasticity* sum, which is a sum of products across units. Two sentences carry the error.

- **E.1, under Eq. (E4):** "\(r\) is the presynaptic activity at the \(\theta_u\) synapse and
  \(\varepsilon_S\) the postsynaptic error; the sum runs over the \(K\) terminals of that one
  projection." This treats a \(K\)-to-\(K\) population connection as one synapse.
- **E.2 and E.3 (Reinforced):** "Eq. (E3) obliges the pooled signals to exist for inference; Eq. (E4)
  reads one of them at one synapse." Eq. (E3)'s pooled signals are the \(m\) quantities
  \(\langle b_j,\varepsilon_S\rangle\). Eq. (E4) reads none of them; it reads their
  \(\varphi_u\)-weighted sum.

The error dates from the relay's design (memory `relay-node-locality`, 2026-09-08; decision A12,
settled by the user on the agent's argument). The agent made it. It was not caught by:
- the proof-scope review of 2026-09-23, which checked the relay's *dynamics*;
- the Bogacz audit, which classified the relay as a divergence (D5) and did not recheck its
  locality.

## 3. What stands

- **Every number.** The relay changes no prediction, fixed point or learned parameter, and Code
  Cell E3 checks this line by line. Nothing in `main.ipynb`'s results depends on the relay (A12).
- **Inference is local at every \(m\).** Every state and error unit updates from its own afferents
  (text cell 3 §7, Eqs. 18–19), with or without the relay.
- **Plasticity is local at \(m=1\),** under appendix B's single-projection reading (the user's
  decision, 2026-09-07), subject to U1 in §7.
- **The relay's dynamical findings are true as findings.** They are the stability sweep, the bound
  \(\tau_r\le\tau_\varepsilon\), and the monotonicity counts under *some*, *no* and *all* (E.1, E4).
  What they no longer have is a purpose.
- **Appendix B's fixed-point analysis**, Eqs. (B1)–(B3), \(\theta_u^\ast\), the coupling condition
  and the free-matrix argument, is unaffected.
- **The conventionalized-implicature argument** rests on \(\theta_u\) being a cross-trial average
  shaped by exposure (appendix B, *Alternative spaces*), and it survives. The supporting phrase "one
  synapse, one scalar, one pooled error signal" was literally true only at \(m=1\) before the relay,
  and E.3 claimed the relay made it true at \(m=2\). That claim falls, and the phrase goes back to
  holding at \(m=1\) only.

## 4. What is now incorrect: every place the claim appears

### 4.1 `appendix_E.ipynb`

- **Cell 0 (introduction):**
  - "It inserts one node, and resolves the violation by relocating the sum rather than by changing
    the arithmetic."
  - "What is left in the rule is pooling across the \(K\) terminals of one projection, at any \(m\),
    which is exactly the pooling Appendix B already commits to and defends."
  - "The relay buys locality and nothing else."
- **E.1:**
  - under Eq. (E4): "This is a product of pre- and post-synaptic activity, and \(m\) does not appear
    in it";
  - under Eq. (E4a): "Only the right side is nonlocal, so it is the architecture and not the
    arithmetic that had to change".
- **E.2:**
  - "The obvious objection, and why it is not fatal";
  - "Eq. (19) already obliged the pooled signals to exist … so the relay is cheaper than it looks";
  - "The relay makes the architecture local; it does not make it cleverer";
  - the weight-transport paragraph (U2 in §7);
  - "Where this sits", which places the relay under Whittington and Bogacz's (2017) standard.
- **E.3:**
  - Revised table, row "Text cell 3 §7, Eq. (20)": "local at every \(m\)";
  - Reinforced table: the four rows on appendix B's *Locality* and "The price", which cite the relay
    as the defence;
  - Reinforced table, row "Appendix B, Alternatives": "it is now literally true at the \(m=2\) the
    model runs at".
- **Code Cell E1** `relay()` docstring and **Code Cell E2** comment (decisions CF5 already flags them
  as carrying an older reading).

### 4.2 `main.ipynb`

- **Table of contents:** "The fully local implementation is a separate notebook, `appendix_E.ipynb`".
- **Text cell 3 §3 item 1:** "for an auxiliary node introduced on quite different grounds, Appendix E".
  This one is neutral and may stand.
- **Text cell 3 §7, closing note:** "see Appendix E for the resolution of this locality violation".
- **Appendix A**, under Eq. (A4): "resolving it would take a relay of the kind Appendix E gives
  \(\theta_u\)". By the same argument a relay would not resolve it (decision A17).
- **Appendix B:**
  - *What fails at \(m>1\)*, last sentence: "Appendix E forms the sum in a neuron rather than in the
    rule, and reports what that costs".
  - The paragraph's own argument, just before that sentence, is correct and is what §2.2 applies.
- **Appendix G §3:** the relay's step cost, \(\Theta(Km)\) and \(\mathrm dt\le\tau_r\). The
  arithmetic is correct; only its motivation goes.

### 4.3 `thesis_outline/integrated_outline.md` (at c02c905)

| Line | Text | Status |
|---|---|---|
| 24 | "generally not at the neural-circuit level; the exception is a relay node (see §3.4; appendix_E.ipynb, E.2)" | loses its example |
| 31 | Q1: "The proposed answer is locality in Bogacz's (2017) two senses" | holds for inference; plasticity at \(m=2\) fails |
| 35 | Thesis: "represented by a predictive coding network under the locality constraint … which then generates the structure of our present architecture" | the present architecture does not meet the constraint in one rule |
| 265 | `[^terms]`: "Appendix E's relay belongs to both" | stands as a statement of membership |
| 289 | 3.1, forced commitment 2: "Computation and plasticity are local in Bogacz's two senses" | the architecture departs from it at \(m=2\) |
| 345 | 3.4: "Appendix E's relay forms that sum in one neuron's dendrite; the sum is relocated, not eliminated … The relay is the one circuit-level proposal this paper makes" | incorrect |
| 382 | `[^relay]`: not Bogacz's §5 interneuron | true, but no longer does work |
| 512 | 5.x: "At \(m=1\), the plasticity rule is local without Appendix E's relay. Binary branching therefore turns the locality problem into a structural argument for one cut per level" | stands; see §5 |
| 594 | 5.x limits: "The relay restores local plasticity at the cost of an additional timescale" | incorrect |
| 616 | 6, item 1: "creates the relay problem at \(m>1\)" | incomplete: the problem is created and not solved |
| 620 | 6, item 5: "a conditional complexity and locality saving" | stands; see §5 |

### 4.4 Agent records

- **`agent/decisions.md`:**
  - A12: "Appendix E, which makes it local with a descending relay";
  - A17: the relay suggested for Eq. (A4);
  - D5: "Its locality is argued from his statement of local computation";
  - line 1202: "locality at \(m>1\) (A12, the relay)";
  - line 2437: "Appendix E's relay supplies it (D5)".
- **`agent/agent.md` line 34:** "the same model made fully local with a relay node".
- **Memory:** `relay-node-locality` ("makes Eq. (18) local at m > 1"), `b-single-projection-locality`
  (the relay "closes" the \(m\) case), `appendix-e-is-a-bonus`.

## 5. What the finding implies for the commitment to locality

- **The commitment is intact; the architecture's compliance is not.** 3.1 lists locality as forced
  by the construction, "imposed before the architecture is built". At \(m=2\), the architecture's one
  plastic parameter follows a rule that the commitment excludes. The departure is confined to one
  learning rule on the slow timescale; inference is local.
- **The instantiation chain is affected at one link.** By `[^terms]`, the architecture instantiates
  the model and the model instantiates the construction. At \(m=2\), the architecture's learning rule
  is not an instance of the construction under locality.
- **The alternatives level becomes the only proposed route to compliance with scalar gains.** With one
  opposition per level, \(m=1\) and each level's gain is local by appendix B's argument (outline line
  512). Before this finding, the relay was a second route; now there is one. This strengthens the
  motivation of §5's proposal and of conclusion item 5, but it remains a proposal: it is not
  implemented.
- **Nothing measured changes.** The finding concerns what the architecture can claim about its
  learning rule, not what it computes.

## 6. Options known so far (not a plan)

### 6.1 Conditional wording, withdrawn

"Local, conditional on a mechanism that delivers \(\langle\varepsilon_S,r\rangle\) to one plastic
site" is not a middle position: any non-local rule is local on that condition. The agent withdrew it
on 2026-09-29, and it should not be used to describe the finding.

### 6.2 (i) State the departure

- Scope the locality claims to inference at every \(m\), and to plasticity at \(m=1\).
- State the \(m=2\) violation as a limitation of the present architecture.
- Let the alternatives level carry the locality argument.
- Appendix E stays as the record of a repair that does not succeed, with the reason stated.
- **Cost:** prose only (§4's list); no code, no numbers. The paper loses its one circuit-level
  proposal (line 24, line 345), and the thesis (line 35) needs its scope stated.

### 6.3 (ii) A gain per column

\(\theta_u=\operatorname{diag}(\theta_1,\dots,\theta_m)\), so that \(g_S=\sum_j\theta_jb_j\varphi_{u,j}\).

- **Locality.** Each \(\theta_j\) sits on the projection of one utility unit, so appendix B's \(m=1\)
  argument applies column by column (subject to U1).
- **A maximizer.** The reparametrization that removes a free matrix's maximizer,
  \((M,\varphi_u)\mapsto(MC^{-1},C\varphi_u)\) with \(C\mu_u=\mu_u\), must keep the gain diagonal.
  That forces \(C\) diagonal, and with every \(\mu_{u,j}\neq0\), \(C=I\). This excludes that route
  only; it does not prove a maximizer exists.
- **What was measured.** On 2026-09-11, in scratch only (memory `matrix-theta-u`), diagonal gains gave
  results within 0.003 of the scalar's on \(\Delta_{\textit{some}}\). This is not in either notebook
  and has not been rechecked.
- **Costs:**
  - two plastic parameters instead of one;
  - Appendix B's scalar quadratic, Eqs. (B1)–(B2), is replaced by an \(m\)-dimensional problem, with
    no closed form established;
  - every \(\theta_u^\ast\) is reprinted;
  - the "one scalar" wording of the conventionalized-implicature argument is restated;
  - weight transport covers \(m\) learned numbers instead of one;
  - the relay is dropped.
- The memory records that the agent once rejected this option as "a different model" (2026-09-08).
  That judgement was made while the relay was believed to work.

### 6.4 (iii) \(m=1\) per level through the alternatives level

This is §5's binary-branching proposal. It is local by appendix B's argument, but it is not
implemented, and appendix C shows that \(m=1\) is degenerate for the present three-member
inventory. It is a direction for the next phase, not a repair of this one.

### 6.5 Mechanisms outside the construction

A neuromodulatory broadcast, or a unit forming \(\sum_j\varphi_{u,j}\langle b_j,\varepsilon_S\rangle\),
would need either a signal outside Bogacz's scheme or a unit that multiplies two of its inputs.
Bogacz's local computation is a weighted sum of inputs. Not researched.

## 7. Open questions, not yet checked

- **U1. Does appendix B's \(m=1\) defence itself hold?**
  - Through the ascending path, the utility unit receives \(\theta_u\langle\varepsilon_S,b\rangle\):
    the error pooled through synapses whose weights carry the gain (Eq. 19). The rule needs
    \(\langle\varepsilon_S,b\rangle\) without the gain.
  - At \(\theta_u(0)=0\), the start of every learning run, the dendritic input is zero while the
    gradient is not.
  - Whether the \(m=1\) argument needs the pooled signal before the gain, and whether Bogacz's own
    argument for his \(\theta\) on two connections carries over to \(K\) terminals, has not been
    examined. His \(\theta\) links one pair of neurons, and each of its synapses has the product
    \(\varepsilon_u\phi\) locally.
  - If U1 fails, the finding reaches \(m=1\) as well.
- **U2. Weight transport.**
  - With or without the relay, \(\theta_u\) also scales the ascending synapses, \(K\times m\) of
    them.
  - E.2 argues that the scalar makes weight transport cheaper. That is a separate claim from
    locality and has not been rechecked.
- **U3. The literature.** Whether predictive-coding work proposes a local mechanism for a gain shared
  across a population projection has not been searched. Candidates to check include the
  gain-modulation literature E.2 already cites (Ferguson & Cardin, 2020) and the locality survey of
  Millidge et al. (2021).
- **U4. Appendix A's \(\theta_L\).** Eq. (A4) pools over \(|\mathcal Y|\) word-form units. The same
  argument applies, and decision A17's "a relay … would be required" becomes "a relay would not
  suffice". Under the alternatives level with one log-odds unit per pair, Eq. (A4) has one term (A17),
  subject to U1.

## 8. Decisions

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

## 9. Is there any reason to keep the relay? (the user's question, 2026-09-29)

Each reason the notebooks give for the relay, checked against the finding. **A reason survives only
if it belongs to the relay rather than to the scalar gain or to the fixed profile \(B\).**

| Reason given | Where | Belongs to the relay? |
|---|---|---|
| Locality of the update of \(\theta_u\) at \(m>1\) | E.0–E.3 | No: it fails (§2) |
| Locality of the forward sum \(\sum_jB_{kj}\varphi_{u,j}\) | E.0, E.2 | No: already local computation without it (§2.2, item 4) |
| Driver/modulator reading: \(B\) fixed and content-bearing, \(\theta_u\) a plastic gain | E.2 | No: without the relay each weight is \(\theta_uB_{kj}\), the same fixed profile under the same gain |
| Smaller weight transport, one learned number instead of \(K\times m\) | E.2 | No: a property of the scalar gain (and U2 is unchecked) |
| A testable prediction: a slow relay gives a non-monotone transient | E.2 | Yes, but about a component with no remaining function, which gives no reason to posit it |
| Fewer synapses share the gain, \(K\) instead of \(K\times m\) | implicit in E.1 | Yes, but the criterion concerns the kind of sharing, not the count, so nothing is gained |
| Code Cell E3 reproduces `main.ipynb`'s printed output | E3 | Yes, but E1 copies 964 of main's 1006 architecture lines, so it is not an independent check; it shows only that the relay changes nothing |
| **The obvious repair, and why it fails** | none yet | **Yes.** The relay is the natural repair, Bogacz's §5 move of putting a needed quantity into one neuron's activity. Showing why it fails makes two things plain: the violation is weight sharing as such, not a missing neuron; and one gain per opposition (\(m=1\) per level, the alternatives level) is the proposal that answers it |

**What keeping appendix_E costs** (`agent/agent.md`, couplings 7 and 9):
- Code Cell E1 must mirror every edit to `main.ipynb`'s code cell 1, by hand. Nothing diffs the two.
- Code Cell E2 copies Code Cell 2.
- Code Cell E3 depends on Code Cell 2's header string and replay list.
- The timescale ordering carries an extra term, \(\tau_r\le\tau_\varepsilon\) (Eq. E6).
- Appendix G carries a relay cost paragraph.
- A notebook titled "the same model, implemented locally" would have to be reframed throughout,
  since its title and thesis are false.

**Agent's assessment.** Only the last row of the table belongs to the relay, and it needs a
paragraph, not a notebook. Recommended:
- Retire `appendix_E.ipynb` from the paper's materials. Git history keeps it.
- Add one paragraph at the end of appendix B's *What fails at \(m>1\)*. It would state the relay
  \(r=B\varphi_u\) as the repair tried, Eq. (E4a)'s identity as the reason it fails, and that no unit
  receives the sum.
- Refer to that paragraph from the outline's limitation.

This is not hiding: the departure is stated in the paper, and the tried repair is stated with its
reason. The user decides whether to delete or archive (Q-R3-1).

### Questions

- **Q-R3-1.** Retire the relay (recommended) or keep appendix_E reframed as a negative result? If
  retired: delete `appendix_E.ipynb` with `git rm` (history keeps it), or move it to an archive
  folder outside the paper's materials?

## 10. Plan of changes (specified 2026-09-29; nothing applied)

The plan follows from R3-1 and R3-2:
- the departure is stated, at the \(m=2\) the architecture runs;
- the relay appears once, as the repair tried and why it fails;
- nothing else refers to `appendix_E.ipynb`.

No code changes behaviour and no number moves.

### 10.0 U1 first: where the gain sits

The departure is stated relative to \(m=1\), where the rule is claimed to be local. That claim needs
U1 settled.

- **The problem.** Appendix B says the utility unit "already receives the pooled
  \(\langle\varepsilon_S,b\rangle\) as dendritic input". Eq. (19)'s input is
  \(\theta_u\langle\varepsilon_S,b\rangle\), which is zero at \(\theta_u(0)=0\).
- **Proposed resolution (agent; to confirm, Q-R3-2).** Make explicit what appendix B's
  single-projection commitment already implies: \(\theta_u\) is the gain of the one projection as a
  whole, applied at the utility unit.
  - The unit's output is \(\theta_u\varphi_u\), distributed through the fixed profile \(b\).
  - Its ascending input is pooled through the same fixed profile into \(\langle\varepsilon_S,b\rangle\)
    before the gain is applied.
  - Eq. (19) is unchanged, since the gain multiplies the pooled signal.
  - The unit then holds both factors of Eq. (20), \(\varphi_u\) and \(\langle\varepsilon_S,b\rangle\),
    at every \(\theta_u\), zero included.
- **What this costs.** The plastic quantity is a gain of the unit's projection, not a synaptic
  weight. Bogacz's local plasticity speaks of synapses, so the reading is an extension of it, and it
  is stated as a commitment. At \(m=2\) the same reading gives each of the two utility units its own
  product, and one shared gain still needs their sum, so the departure stands as stated.
- If Q-R3-2 is not confirmed, the departure reaches \(m=1\) as well, and §§10.1–10.2 change to say
  so.

### 10.1 `main.ipynb` (markdown, plus comments in one code cell; not re-executed)

**M1. Table of contents (cell 0).** Delete: "The fully local implementation is a separate notebook,
`appendix_E.ipynb`, which carries (E1)–(E6) and is meant to be read after this one."

**M2. Text cell 3 §3 item 1.** Delete the clause "; for an auxiliary node introduced on quite
different grounds, Appendix E (`appendix_E.ipynb`)". The sentence ends at "see Appendix B."

**M3. Text cell 3 §7, closing note.** "See Appendix B for this violation stated in exact terms; see
Appendix E for the resolution of this locality violation." becomes: "The implementation runs at
\(m=2\), so the rule as implemented departs from the locality of plasticity that the construction
imposes. This departure is stated, not repaired: Appendix B states it in exact terms, says why a relay
does not repair it, and names what would."

**M4. Appendix B, *The commitment: \(b\) is a single projection*** (Q-R3-2). After "*not* \(K\)
independently modifiable synapses sharing a gain", insert: "\(\theta_u\) is the gain of that
projection as a whole, applied at the \(\varphi_u\) unit: the unit's output \(\theta_u\varphi_u\) is
distributed through \(b\), and its ascending input is pooled through the same \(b\) into
\(\langle\varepsilon_S,b\rangle\) before the gain is applied, which is the order Eq. (19) writes. The
plastic quantity is therefore a gain of the projection rather than a synaptic weight, which extends
Bogacz's statement of local plasticity, made for synapses, and is a commitment of this phase."

**M5. Appendix B, *What fails at \(m>1\)*.** The last sentence, "Appendix E forms the sum in a neuron
rather than in the rule, and reports what that costs.", is replaced by a paragraph headed "**A relay
does not repair it.**":

> The natural repair is Bogacz's move in his §5: put the quantity a rule needs into one neuron's
> activity. Here that means a descending relay of \(K\) units, \(r=B\varphi_u\), each forming
> \(\sum_jB_{kj}\varphi_{u,j}\) in its own dendrite, with \(\theta_u\) moved onto the relay's
> projection to \(\varepsilon_S\). The update then reads \(\langle\varepsilon_S,r\rangle\). But
> \(\langle\varepsilon_S,r\rangle=\sum_j\varphi_{u,j}\langle\varepsilon_S,b_j\rangle\), which is
> Eq. (B4) again, and no unit receives it: the ascending path delivers
> \(\langle\varepsilon_S,b_j\rangle\) to each \(\varphi_{u,j}\) separately. The relay's projection
> runs from \(K\) units to \(K\) units, so a gain shared across it is shared across synapses on
> different neurons, which is the weight sharing defined above. And the sum the relay relocates, the
> forward prediction, was already local computation, since each error unit sums its own afferents.
> A relay therefore makes nothing local that was not local already. The relay was implemented and
> is retired; it moves no number.
>
> **The departure, stated.** At the \(m=2\) this implementation runs, the update of \(\theta_u\) is
> not local, and this phase does not repair it. What would remove it is one opposition per level,
> \(m=1\) at each, which the accompanying paper proposes as its alternatives level; Appendix C shows
> why \(m=1\) cannot serve the present three-member inventory at one level.

**M6. Appendix B, *Alternative spaces*.** "under the single-projection commitment above there is no
anatomy in which such a comparison could take place: one synapse, one scalar, one pooled error
signal" becomes: "no two entries are compared at any moment: \(\theta_u\) is one scalar, updated
from signals averaged across presentations. At \(m=1\) there is moreover no anatomy in which such a
comparison could take place, one projection, one scalar, one pooled error signal; at \(m=2\) the
update is not local (*Locality*), but it is still one scalar averaged across trials." The
conventionalized-rather-than-computed position is unchanged.

**M7. Appendix A, under Eq. (A4).** "this is the same violation Eq. (B4) states for \(\theta_u\) at
\(m>1\), and resolving it would take a relay of the kind Appendix E gives \(\theta_u\)" becomes
"this is the same violation Eq. (B4) states for \(\theta_u\) at \(m>1\), and a relay would not
resolve it, for the reason Appendix B gives". The sentence on the alternatives level stays: "Eq. (A4)
has a single term and no relay is needed" becomes "Eq. (A4) has a single term and the question does
not arise".

**M8. Appendix G §3.** Delete the paragraph "With the relay of `appendix_E.ipynb` (Eq. E1) … by the
factor \(\tau_\varepsilon/(2\tau_r)\)."

**M9. Code Cell 2 (cell 7), comments only.** Two comment blocks; no code, no output. A backup goes to
`backups/` first (agent.md: checkpoint before code-cell edits).
- "…moved the count by hundreds, and Appendix E, forming the same gradient in a different summation
  order, reported a different number for the same trajectory." becomes "…moved the count by
  hundreds, and forming the same gradient in a different summation order gave a different number
  for the same trajectory."
- "Appendix E's Code Cell E3 compares … getting there." becomes "A second implementation reaching the
  same fixed point along a slightly different path would spend a different number of steps getting
  there, which is why they are tagged."
- "which is the same number in Appendix E, so the line below is too" is deleted.

**M10. Revision 2's pending notebook tasks are adjusted.**
- S3R-NB6 is superseded by M1–M9.
- S3R-NB7's E.1 edit is moot.
- S3R-NB7's appendix B heading edit stays.

### 10.2 `thesis_outline/integrated_outline.md`

Line numbers at c02c905. These edits overlap the pending S3R round of `revision 2.md` at lines 289,
332–345 and 382. The agent recommends applying both together, with this plan superseding S3R7 and the
relay bullet of S3R8.

**O1. Line 24 (Section 0, Marr).** "…but generally not at the neural-circuit level; the exception is a
relay node (see §3.4; appendix_E.ipynb, E.2)." becomes "…but not at the neural-circuit level."

**O2. Line 35 (Thesis).** Keep the thesis and add after it: "The present architecture meets the
locality constraint in inference, and in learning at one utility dimension; at the two dimensions it
runs, the update of its one plastic parameter departs from it (§3.4). The departure is stated, not
repaired."

**O3. Line 31 (Q1).** No change. The question and its proposed answer concern the process; the
departure concerns the present architecture and is stated at O2 and §3.4.

**O4. Line 265 (`[^terms]`).** "*The simulation* is the Python implementation of the architecture in
`main.ipynb` and `appendix_E.ipynb`." becomes "…in `main.ipynb`." Delete "Appendix E's relay belongs
to both."

**O5. Line 289 (3.1, forced commitment 2).** Append: "At \(m=2\), the architecture departs from this
commitment in one rule: the update of its one plastic parameter is not local (§3.4)."

**O6. Line 322 (3.3).** "the learning rule stays local only because \(B\) is read as the fixed profile
of one projection (nb appdx. B, *Locality*)" becomes "at \(m=1\) the learning rule stays local only
because \(B\) is read as the fixed profile of one projection whose gain is \(\theta_u\) (nb appdx. B,
*Locality*); at \(m=2\) it does not (§3.4)".

**O7. Line 345 (3.4), from "At \(m>1\) the scalar's gradient…" to the end of the bullet**
(supersedes S3R7):

> At \(m>1\) the scalar's gradient is a sum of \(m\) Hebbian products formed at \(m\) units, and no
> unit receives it (nb appdx. B, Eq. B4). At the \(m=2\) the architecture runs, the update of
> \(\theta_u\) is therefore not local. This is a departure from a forced commitment (§3.1), stated and
> not repaired. A relay that forms \(B\varphi_u\) in \(K\) units, the repair modelled on Bogacz's §5,
> does not remove it: the update becomes a sum over \(K\) relay synapses that no unit receives
> either, and the forward sum it relocates was already local (nb appdx. B).[^relay] One opposition
> per level, \(m=1\) at each, would remove the departure (§5.x, *Binary branching and locality*).

The first part of the bullet stays, amended by S3R11(d): the scalar is chosen for the single
projection at \(m=1\) and for having a maximizer.

**O8. Line 382 (`[^relay]`)**, replaced: "Bogacz's §5 interneuron removes a matrix inverse by putting
the quantity a rule needs into one neuron's activity (cf. Bogacz, 2017, §5, Eqs. 59–63). The relay
applies the same move to a sum, and fails because the sum it moves is not the one the rule needs."

**O9. Line 512 (§5, *Binary branching and locality*).** "At \(m=1\), the plasticity rule is local
without Appendix E's relay. Binary branching therefore turns the locality problem into a structural
argument for one cut per level." becomes "At \(m=1\), the plasticity rule is local (nb appdx. B).
Binary branching is therefore the route this paper proposes to remove the departure of §3.4: one cut,
and one gain, per level."

**O10. Line 594 (§5, *Architectural limits*).** "The relay restores local plasticity at the cost of an
additional timescale." becomes "At \(m=2\) the update of the one plastic parameter is not local, a
departure from a forced commitment (§3.4); the relay tried as a repair does not remove it (nb appdx.
B)."

**O11. Line 616 (Conclusion 1).** "It motivates local error-driven inference, creates the relay
problem at \(m>1\), and supports the proposal for binary branching at one dimension per alternatives
level." becomes "It motivates local error-driven inference; it exposes a departure at \(m>1\), where
the update of the one plastic parameter is not local, which this paper states rather than repairs;
and it supports the proposal for binary branching at one dimension per alternatives level, which
would remove that departure."

**O12. Line 620 (Conclusion 5).** "Its primary motivation is a conditional complexity and locality
saving" becomes "Its primary motivation is that it would remove the locality departure of §3.4, with
a conditional complexity saving besides". This is Q-R3-3: the change reorders the user's stated
motivations.

**O13. Line 626 (reference-list scope).** "and the appendices as `main.ipynb` and `appendix_E.ipynb`
carry them … `main.ipynb` cell 26, `appendix_E.ipynb` cell 9" becomes "and the appendices as
`main.ipynb` carries them … `main.ipynb` cell 26".

**O14. Reference list.** Delete the five entries cited only by `appendix_E.ipynb`: Åström & Murray
(2008), Ferguson & Cardin (2020), Grossberg (1987), Sherman & Guillery (1998), and Strogatz (1994).
Checked: none is cited in the outline's text or in `main.ipynb`. Lillicrap et al. (2016) and Millidge
et al. (2021) stay; the background cites them.

**O15. S3R8's relay bullet** (revision 2 §15, "These results concern the network without the relay
…") is withdrawn. With the relay retired, 3.4's convergence results need no relay scope.

### 10.3 Agent records (housekeeping, same pass)

- **`agent/agent.md`:**
  - line 34 (the file table): the row becomes "`archive/appendix_E.ipynb`: retired 2026-09-29, not
    part of the paper's materials";
  - the mirroring couplings (7, 9, and the E3 notes at lines 62, 64, 77–109, 123, 133) are marked
    retired;
  - the runner notes lose appendix_E.
- **`agent/composition guide.md`** lines 3 and 208: drop `appendix_E.ipynb` from the scope, and the
  file-name rule for it.
- **`agent/decisions.md`:**
  - A12 is superseded by R3-1/R3-2, with a dated finding;
  - A17 gets "a relay would not suffice";
  - D5 and CF5 are marked retired;
  - line 1202's "(A12, the relay)" is noted as superseded.
- **Memory:** `relay-node-locality` (retired), `appendix-e-is-a-bonus` (retired), and
  `b-single-projection-locality` (the relay no longer closes the \(m\) case; Q-R3-2's reading).

### 10.4 Order

1. Q-R3-2 (U1) settled.
2. `main.ipynb`, M1–M9, one commit after a backup.
3. Agent records.
4. The outline, O1–O15, together with the pending S3R round.
5. Verify:
   - no "appendix_E", "Appendix E" or "relay" remains outside the planned sentences;
   - main.ipynb's JSON round-trips;
   - no reference entry is orphaned.

### 10.5 Questions

- **Q-R3-2 (U1).** Confirm the reading of §10.0: \(\theta_u\) is the gain of the one projection,
  applied at the utility unit after pooling, and stated as a commitment that extends Bogacz's
  synaptic formulation. If not, the departure reaches \(m=1\).
- **Q-R3-3 (O12).** Should conclusion 5 lead with removing the locality departure, ahead of the
  complexity saving?
- **Q-R3-4.** Apply the outline part (§10.2) together with the pending S3R round (recommended), or
  separately?

## 11. Application log (2026-09-29)

"Sections 1–3" is read to include Section 0 (the introduction and thesis), which precedes Section 1,
together with the footnotes of Sections 2–3 and the reference list, which belong to no numbered
section. It also covers the notebook changes the plan names, since the notebook is not divided into
the paper's sections. The pending S3R round of `revision 2.md` was applied in the same pass (Q-R3-4,
as recommended; its log is `revision 2.md` §15.3).

**Checkpoint.** The tree was clean at fec4a68, which served as the checkpoint (agent.md §4.2,
step 2). The agent also copied the two files into `backups/2026-09-29-pre-S3R/` and committed them.
That was against agent.md §4.7 (new backup folders only for files outside the repository), so the
folder was removed in 6ca4a7a.

**Commits.**
- 1eb0212: outline, Sections 0–3 and the reference list.
- 6554e93: `main.ipynb`, markdown and comments only, not re-executed.
- 6ca4a7a: agent records.

**Outline (1eb0212).**
- O1: line 24.
- O2: the thesis gains the scope sentence.
- O4: `[^terms]`.
- O5: 3.1, forced commitment 2.
- O6: 3.3, with R3-3's commitment written in.
- O7: 3.4, superseding S3R7; the pointer is §5.1, *Binary branching and locality*.
- O8: `[^relay]`.
- O13: reference-list scope.
- O14: five entries deleted. The doubled separator lines this left were collapsed.
- O15: S3R8's relay bullet was not applied.
- 3.1 stipulated item 4 also lists "the gain of one projection and the coupling condition (§3.3)",
  so that both new stipulations are declared where the list promises.

**`main.ipynb` (6554e93).**
- M1–M9 as specified, with M4 per R3-3.
- M3 is in text cell 3 §7.
- M9 changed comments only. The agent checked that every code cell's non-comment lines and outputs
  are identical to the previous commit.
- The JSON round-trips.
- No "Appendix E", "appendix_E" or "(E…)" remains. "relay" remains only in text cell 3 §7, appendix
  A under Eq. (A4), and appendix B's new paragraph, as planned.

**Agent records (6ca4a7a).**
- `agent.md`:
  - the file table row becomes `archive/`;
  - the mirror notes on Code Cells 2 and 2b are marked retired;
  - the appendix_E section is marked retired;
  - couplings 1–4, 7 and 9 are marked retired;
  - coupling 5's check reads main only;
  - coupling 11 says two lists;
  - the §4.3 example no longer names appendix_E.
- Composition guide: the scope line and Entry 9's file-name rule.
- `decisions.md`, dated findings:
  - A12: status superseded;
  - A17 and A4 (R3-3, and "no maximizer");
  - A5 (Q37) and I6 (Q34, Q35);
  - D5 and CF5 marked retired.
- Memory: `relay-node-locality`, `appendix-e-is-a-bonus` and `b-single-projection-locality`.

### 11.1 Pending tasks for Sections 4–6 (to be applied in those rounds)

- **R3-T1 (§5.1, *Binary branching and locality*; O9).** "At \(m=1\), the plasticity rule is local
  without Appendix E's relay. Binary branching therefore turns the locality problem into a structural
  argument for one cut per level." becomes "At \(m=1\), the plasticity rule is local (nb appdx. B).
  Binary branching is therefore the route this paper proposes to remove the departure of §3.4: one
  cut, and one gain, per level." In the same pass, "a cascade of complementary pairs" is checked
  against R2-61: each level holds a pair and only a pair, each the kernel of the other.
- **R3-T2 (§5.6, *Architectural limits*; O10).** "The relay restores local plasticity at the cost of
  an additional timescale." becomes "At \(m=2\) the update of the one plastic parameter is not local,
  a departure from a forced commitment (§3.4); the relay tried as a repair does not remove it (nb
  appdx. B)."
- **R3-T3 (§6, item 1; O11).** "…creates the relay problem at \(m>1\)…" becomes "…it exposes a
  departure at \(m>1\), where the update of the one plastic parameter is not local, which this paper
  states rather than repairs; and it supports the proposal for binary branching at one dimension per
  alternatives level, which would remove that departure."
- **R3-T4 (§6, item 5; O12; Q-R3-3 answered yes, R3-5).** "Its primary motivation is a conditional
  complexity and locality saving" becomes "Its primary motivation is that it would remove the locality
  departure of §3.4, with a conditional complexity saving besides".
- **R3-T5 (Sections 4–6, general).** A sweep for any claim resting on the relay, on "local at every
  \(m\)", or on the retired wording of S3R (the endpoints as "unrepresentable", a forced \(\mu_u\neq0\),
  a free matrix "not identified", "for any entry"). The agent's scan of 2026-09-29 found no such claim
  beyond R3-T1 to R3-T3; the sweep repeats it on the text as it stands at that round.

- **R3-T9 (§5.1, "What remains to be derived", new item 6; R3-10).** What the one utility dimension
  does in a cascade: on which domain its single column is defined, and which contrast it carries once
  the oppositions are carried by the alternatives levels' log-odds units (R3-9, §11.4). Nb appdx.
  C §2 establishes that one column separates one complementary pair on one domain; it does not say
  how one column serves several domains. The round states the item. If it can be derived then, it
  is derived; otherwise it is added to §5.1's list of unspecified elements.
- **Also for Section 5's turn:** R3-T7 (tilt and width conjecture, restated in §11.4) and R3-T8
  (\(\mu_u\) a single real value, with the coupling point, §11.4), together with R3-T1's wording
  fix.

### 11.2 Still open

- **Q36** (`revision 2.md`): the default base world prior's motivation. Held. The outline reads "a
  stipulation (nbtc 3 §3, item 4)", and text cell 3 §3 item 4 still carries the old sentence (task
  S3R-NB2).
- **Q-R3-3**, with R3-T4.
- **U2** and **U3**: examined in §12 (R3-6).

## 12. U2 and U3 examined (2026-09-29, the user's instruction, R3-6)

Sources were checked on the web on 2026-09-29. Each entry below states what was verified. Bogacz's
tutorial was read in `agent/Bogacz_2017_Free_Energy_Tutorial.md`.

### 12.1 U2: weight transport

**What the question is.**
- **Backpropagation.** The backward pass reuses the forward weights, so each synapse's value would
  have to be known at a second site. Grossberg (1987) called this weight transport; Lillicrap et al.
  (2016) is the reference the outline already uses.
- **Predictive coding.** The same issue appears as the assumption that the prediction is sent down
  through \(\Theta\) and the error comes up through \(\Theta^{\mathsf T}\).
  - Bogacz ties them in his own examples: \(\theta\) sits on both connections, \(\varphi\to\varepsilon_u\)
    and \(\varepsilon_u\to\varphi\) (§2.5, Fig. 4).
  - He notes only that the rule is local for both. For the second connection, "It would be
    interesting to investigate how such a plasticity rule could be realized".
  - The two Hebbian updates are the same product, \(\varepsilon_uh(\phi)\), so in exact arithmetic
    the two copies stay equal if they start equal. The construction assumes that they do.

**Verified, the literature on relaxing it.**
- **Millidge, Tschantz, Seth and Buckley (2020)**, "Relaxing the constraints on predictive coding
  models", arXiv:2010.01047.
  - The abstract names "identical forward and backward weights" among the "potentially neurally
    implausible features" of standard implementations.
  - It reports that they "can be removed either directly or through learning additional sets of
    parameters with Hebbian update rules without noticeable harm to learning performance".
  - The learning rule itself was not read; only the abstract was checked.
- **Kolen and Pollack (1994)**, "Backpropagation without weight transport", *Proc. IEEE ICNN'94*, 3,
  1375–1380. A reciprocal layer trained with weight decay comes to copy the forward weights.
- **Akrout, Wilson, Humphreys, Lillicrap and Tweed (2019)**, "Deep learning without weight
  transport", *NeurIPS 32*. A weight-mirror circuit and a modified Kolen–Pollack rule learn the
  feedback weights.

**What this means for the architecture.**
1. **Where the assumption sits.** The architecture inherits the construction's reciprocal weights.
   Descending, the prediction \(\theta_uB\varphi_u\); ascending, the pooled errors
   \(\theta_uB^{\mathsf T}W\varepsilon_S\) (text cell 3 §7, Eq. 19). Both use the same \(B\) and the
   same \(\theta_u\).
2. **\(B\) needs no transport.** \(B\) is fixed anatomy (decision A4). Its reciprocity is a
   structural assumption, of the same kind as the construction's \(\Theta\)/\(\Theta^{\mathsf T}\)
   tie, and no learned value has to be copied across.
3. **Under R3-3, the gain needs none at \(m=1\).** \(\theta_u\) is applied at the utility unit, to its
   output and to its pooled input. One unit uses its own gain in both directions, so the tie holds by
   construction.
4. **At \(m=2\) the gain is shared by two units.** Keeping it equal across them is the departure
   already stated (§5). Weight transport adds no further problem.
5. **E.2's weight-transport claim did not hold as stated.** It said the scalar "buys back a far weaker
   version" of the assumption than a free matrix, whose \(K\times m\) learned numbers would have to be
   transported. In Bogacz's scheme a learned weight and its reciprocal get the same local update, so a
   free matrix needs symmetric initialization, not transport. The scalar's real advantage is point 3,
   which depends on R3-3, not on the count. The claim was in archived text only.
6. **A finding in the background, outline line 243.** "Locality also connects predictive coding to
   the credit-assignment problem: predictive coding with local Hebbian plasticity approximates
   backpropagation (Whittington & Bogacz, 2017), against the weight-transport problem of
   backpropagation itself (Lillicrap et al., 2016)."
   - "against" can be read as saying that predictive coding avoids weight transport.
   - Standard predictive coding keeps the problem, as identical forward and backward weights
     (Millidge et al., 2020, above).

**Proposed (U2-1, §2.3, line 243; Q-R3-5).** Replace the sentence with: "Locality also connects
predictive coding to the credit-assignment problem: predictive coding with local Hebbian plasticity
approximates backpropagation (Whittington & Bogacz, 2017). In its standard form it still assumes
identical forward and backward weights, a version of backpropagation's weight-transport problem
(Lillicrap et al., 2016), and later work relaxes that assumption (Millidge et al., 2020)." Add
Millidge, Tschantz, Seth and Buckley (2020) to the reference list. That Whittington and Bogacz's
network uses transposed backward weights is the standard reading; the agent has not checked it
against their paper (to verify at application).

**Proposed (U2-2, §3.3; Q-R3-5).** After the bullet on the single projection, add: "The architecture
inherits the construction's reciprocal weights: \(B\) carries the prediction down and \(B^{\mathsf T}W\)
pools the error up, both under \(\theta_u\) (nbtc 3 §7, Eq. 19). \(B\) is fixed, so no learned value
is transported; the gain is applied at the one unit in both directions, so at \(m=1\) the tie holds by
construction."

### 12.2 U3: literature on a gain shared across a projection

**Verified.**
1. **Weight sharing is recognized in predictive coding as a violation of locality.** Millidge,
   Tschantz and Buckley (2022), "Predictive coding approximates backprop along arbitrary computation
   graphs", *Neural Computation, 34*(6), 1329–1368; arXiv:2006.04182, Appendix A.
   - On a predictive-coding CNN (paraphrased; read in the arXiv PDF): because one filter is shared
     across image positions, its update pools contributions from every position, and this "violates
     the locality condition".
   - Their fix is to give each position its own filter, removing the sharing.
   - This is the architecture's departure in another setting. Their fix is option (ii) of §6.3, one
     gain per column.
2. **Sharing can be approximated by local mechanisms.** Pogodin, Mehta, Lillicrap and Latham (2021),
   "Towards biologically plausible convolutional networks", *NeurIPS 34*; arXiv:2106.13031.
   - The abstract says weight sharing is "something real neurons simply cannot do".
   - They propose "lateral connectivity to a locally connected network", learned "via Hebbian
     plasticity", which "requires the network to pause occasionally for a sleep-like phase of 'weight
     sharing'".
   - For this architecture, it suggests a route: untied per-column gains (option ii), brought towards
     a common value by lateral coupling. That would recover an approximate scalar by local means.
   - Their setting (filters of neurons in a pool that receive identical inputs) differs from two
     utility units with different profiles \(b_j\). Whether the method transfers is not examined.
3. **Unit-wide multiplicative factors are established biology.** This supports the *form* of R3-3,
   not its rule.
   - Turrigiano, Leslie, Desai, Rutherford and Nelson (1998), "Activity-dependent scaling of quantal
     amplitude in neocortical neurons", *Nature, 391*, 892–896: plasticity that "increases or
     decreases the strength of all of a neuron's synaptic inputs as a function of activity",
     multiplicatively (synaptic scaling).
   - Desai, Rutherford and Turrigiano (1999), *Nature Neuroscience, 2*, 515–520: neurons regulate
     intrinsic excitability with activity.
   - Salinas and Thier (2000), "Gain modulation: A major computational principle of the central
     nervous system", *Neuron, 27*, 15–21.
   - Ferguson and Cardin (2020), already cited by the archived E.2.
   - **The limit.** These factors are driven by a neuron's activity level (homeostasis) or by
     modulatory input. None is driven by the Hebbian product of activity and pooled error that
     Eq. (20) requires. They show that a unit-wide gain is a real object; they do not supply its
     learning rule. R3-3 remains a commitment.
4. **Three-factor rules do not supply the missing sum.** Frémaux and Gerstner (2016), "Neuromodulated
   spike-timing-dependent plasticity, and theory of three-factor learning rules", *Frontiers in
   Neural Circuits, 9*, 85.
   - A broadcast neuromodulatory factor gates plasticity at many synapses at once, which could
     deliver one scalar to every site of a shared gain.
   - The scalar would still have to be computed somewhere, and that computation is
     \(\sum_j\varphi_{u,j}\langle b_j,\varepsilon_S\rangle\) again.
   - In that framework the third factor carries reward or novelty, not a computed error product.
   - This is noted as a non-solution.

**Not found.** No work was found that makes a gain shared across several units local within a
predictive-coding scheme. The search was brief (five queries), so this is a report of what was found,
not a claim that nothing exists.

**Conclusions.**
- The departure is a known issue under another name. Citing Millidge et al. (2022, Appendix A) where
  §3.4 states it shows that it is a recognized consequence of weight sharing, not an oversight of
  this architecture.
- Two known routes exist, both beyond this phase:
  - untying, option (ii), which is Millidge et al.'s fix;
  - untying plus dynamic weight sharing (Pogodin et al., 2021), which recovers an approximate scalar.
- They sit beside the alternatives level (option iii) as ways to remove the departure.
- R3-3's form has biological precedent; its learning rule does not.

### 12.3 Proposals (specified; nothing applied)

- **U3-1 (§3.4, the departure bullet; Q-R3-6).** After "stated and not repaired.", insert: "The
  violation is that of weight sharing, which Millidge, Tschantz and Buckley (2022, Appendix A)
  identify in predictive-coding convolutional networks and remove by untying the shared weights."
  Add Millidge, Tschantz and Buckley (2022) to the reference list.
- **U3-2 (§3.3, the R3-3 sentence; Q-R3-6).** After "to the gain of a projection", add: "Unit-wide
  multiplicative factors are established, as in synaptic scaling (Turrigiano et al., 1998) and gain
  modulation (Salinas & Thier, 2000), but those are driven by activity level or modulatory input, not
  by the product Eq. (20) requires." Add both to the reference list. Appendix B's commitment paragraph
  gets the matching sentence and the same two entries in main's References cell 26.
- **R3-T6 (Sections 5–6, pending, to join R3-T1 and R3-T2).** §5.1 or §5.6 names the two further
  routes beside the alternatives level:
  - untied per-column gains (Millidge et al., 2022);
  - dynamic weight sharing (Pogodin et al., 2021), whose transfer to units with different profiles is
    untested.

### 12.4 Questions

- **Q-R3-5 (U2).** Apply U2-1 (the background sentence on weight transport, §2.3) and U2-2 (declare the
  inherited reciprocal weights in §3.3)?
- **Q-R3-6 (U3).** Apply U3-1 (cite the known weight-sharing violation at the departure) and U3-2
  (precedent for R3-3's form, with its limit), and record R3-T6 for the Section 5 round?

### 12.5 Application (2026-09-29, R3-7)

- **U2-1, §2.3 (outline line 243).** Verified first against Whittington and Bogacz (2017), Discussion:
  - "the mathematical formulation of the predictive coding model requires symmetric weights in the
    recurrent network, while there is no evidence for such a strong symmetry in cortex";
  - their weight updates "maintain the symmetry of the connections".

  The sentence now reads: "predictive coding with local Hebbian plasticity approximates backpropagation
  (Whittington & Bogacz, 2017). Its mathematical formulation still requires symmetric forward and
  backward weights (Whittington & Bogacz, 2017), a version of backpropagation's weight-transport
  problem (Lillicrap et al., 2016), and later work relaxes that requirement (Millidge et al., 2020)."
  The citation is now to their own admission rather than only to Millidge et al.
- **U2-2, §3.3.** Added as specified, as a new bullet after the single-projection bullet.
- **U3-1 and U3-2, in the outline.** Merged into the footnote `[^sharedgain]`, attached to 3.4's
  "stated and not repaired". It covers:
  - Millidge, Tschantz and Buckley (2022, Appendix A);
  - Pogodin et al. (2021), with its untested transfer;
  - synaptic scaling and gain modulation as precedent in form, with the limit that neither supplies
    the rule.
- **U3-2, in `main.ipynb`.** Appendix B's commitment paragraph gains the sentence as specified.
  Salinas and Thier (2000) and Turrigiano et al. (1998) are added to References cell 26, with en
  dashes, as that list uses.
- **Reference list (outline).** Five entries added:
  - Millidge, Tschantz and Buckley (2022);
  - Millidge, Tschantz, Seth and Buckley (2020);
  - Pogodin et al. (2021), marked "[verify pages]";
  - Salinas and Thier (2000) and Turrigiano et al. (1998), each marked "[verify issue number]". The
    volumes and pages were confirmed on the web; the issue numbers are the agent's and were not.
- **R3-T6 (pending, Section 5 round).** §5.1 or §5.6 names untied per-unit gains (Millidge et al.,
  2022) and dynamic weight sharing (Pogodin et al., 2021) as further routes beside the alternatives
  level, pointing to `[^sharedgain]`.

### 11.3 Notes for the Section 5.1 round (recorded 2026-09-29, R3-8)

**R3-T7. Tilt and width at one dimension per level: a conjecture presented to the reader.**

*Why.* Tilt and width are introduced in §3.5 and recur in:
- §4.1 (line 448, the delta-like row's negative width coordinate);
- §4.2 (line 504, the absolute entries differ only in width at \(n=4\));
- §5.6 (line 605);
- §6, item 4.

§5.1 then proposes one dimension per level without saying what becomes of the two coordinates. The
thread ends abruptly.

*What is established* (nb appdx. C §§2, 5–6, 9), within one level holding three utterances at
\(m=1\):
- **An odd column** loses width. *Some* and *all* project to one point, and their field contrast is
  independent of \(\theta_u\) (Eq. C3).
- **An even column** loses tilt. *No* and *all* collapse.
- **A column of no definite parity** separates all three, but fuses tilt and width in a ratio fixed by
  the column.
- **In a cascade of complementary pairs**, each level separates its pair with one column orthogonal
  to its domain's indicator (Eq. C1 on a domain, nb appdx. C §2). No level needs a parity, so tilt and
  width are not coordinates of any level.

*The conjecture* (the agent's, 2026-09-29; in neither notebook). Tilt and width become patterns across
levels.
- A level cutting at \(-\theta_L\) and a level cutting at \(+\theta_L\) each move mass across their
  own cut.
- Moving mass across both towards the same end is a tilt. Moving it outwards across both, or inwards,
  is a change of width.
- Width would then be the relative sign of two levels' learned gains, not a fixed column. That would
  remove the fixed ratio of the single-level case.
- It is untested. No cascade is built, and whether the levels' effects compose this simply depends on
  items 1–4 of "What remains to be derived".

*Proposed text.*
1. **§5.1, *Binary branching and locality*,** after "Each level then contains one opposition and
   requires \(m=1\).", two bullets:
   > - What becomes of tilt and width (§3.5) at one dimension per level is a conjecture, not a derived
   >   result. Within a single level of three utterances, one column either loses a coordinate (an
   >   odd column cannot separate *some* from *all*, an even one cannot separate *no* from *all*) or
   >   fuses the two in a ratio the column fixes (nb appdx. C §§5–6, 9). In a cascade the question
   >   changes: each level separates one complementary pair with one column (nb appdx. C §2), so no
   >   level needs a parity, and tilt and width are coordinates of no level.
   > - The conjecture is that they become patterns across levels. A level cutting at \(-\theta_L\)
   >   and a level cutting at \(+\theta_L\) each move mass across their own cut. Moving mass across
   >   both towards the same end is a tilt; moving it outwards across both, or inwards, is a change
   >   of width. Width would then be the relative sign of two levels' learned gains rather than a
   >   fixed column, which would remove the fixed ratio of the single-level case. Whether the levels'
   >   effects compose this simply depends on the items below that remain to be derived.
2. **Forward pointers, applied in the same round.**
   - §3.5, last bullet: append "What becomes of the two coordinates at one dimension per level is
     conjectured in §5.1."
   - §5.6, line 605: append "; what becomes of the two coordinates in a cascade is conjectured in
     §5.1".

**R3-T8. \(\mu_u\) at \(m=1\): corrected 2026-09-29 after the user's objection.**

The user: "There is only one mu_u in the architecture, which is the terminating prior. What do you mean
by per level?" The agent's first note (168f3fd) read §5.1's "Each level then contains one opposition
and requires \(m=1\)" as giving each alternatives level a utility level of its own, each with its own
terminating prior. The architecture has one utility level and one terminating prior, so that reading,
and the stacked-versus-parallel question drawn from it, are withdrawn.

*What holds.*
1. There is one \(\mu_u\): the weights from the tonic unit to the one utility level, one weight per
   utility dimension, so \(\mu_u\in\mathbb R^m\).
2. It is a single real value exactly when the utility level has one dimension. Whether it does under
   an alternatives level depends on what "\(m=1\) per level" means (Q-5.1-a):
   - **(a)** The utility level has one dimension in total. Then \(\mu_u\) is one real value.
   - **(b)** The utility level has one dimension for each level of the cascade. Then \(\mu_u\) is still
     one prior, with one component per cascade level, so it is not a single real value.
     - Locality then needs each dimension to have its own gain. One scalar \(\theta_u\) shared across
       them would be the departure of §3.4 again (Eq. B4).
3. **The coupling point stands in either reading.** For a dimension whose exposure ensemble is one
   complementary pair, the lexical term cancels from the aggregate drive (§4.2, line 501), leaving
   \(2\,b^{\mathsf T}W\ell_0\). A learned gain on that dimension therefore needs both a nonzero
   \(\mu_u\) component and a nonzero projection of the base world prior on its column.
   - A nonzero \(\mu_u\) is not enough.
   - The projection vanishes when \(\ell_0\) is orthogonal to the column. Examples: a prior constant
     in \(\zeta\) on the domain, which is not the evaluation's flat prior, uniform in \(s\); or a prior
     symmetric about the domain's centre with a column odd about it.
   - This is the agent's algebra from Eqs. (C1) and (B2), unchecked numerically.

*Proposed text* (§5.1, "What remains to be derived", item 5), to be fixed once Q-5.1-a is answered:
> 5. the dimension of the utility level, and with it of the terminating prior \(\mu_u\): one real value
>    if the utility level has one dimension, one component per cascade level otherwise, each with its
>    own gain if the update is to stay local. For a dimension whose ensemble is one complementary
>    pair, the lexical term cancels from the aggregate drive (§4.2), so a learned gain exists only if
>    both its \(\mu_u\) component and the base world prior's projection on its column are nonzero.

*Q-5.1-a (replaces the withdrawn question).* Does "\(m=1\) per level" mean one utility dimension in
total (a), or one per cascade level (b)?

### 11.4 After R3-9: \(m=1\) for the whole architecture (2026-09-29)

**R3-T8, settled.** There is one utility level with one dimension, so the terminating prior
\(\mu_u\) is a single real value.
- The coupling point stands at that one dimension. If the exposure ensemble is one complementary
  pair, the lexical term cancels from the aggregate drive, so a learned gain needs both
  \(\mu_u\neq0\) and a nonzero projection of the base world prior on the one column. This is the
  agent's algebra, unchecked numerically.
- Proposed text (§5.1, "What remains to be derived", item 5): "the terminating prior. With one
  utility dimension, \(\mu_u\) is a single real value. If the exposure ensemble is one complementary
  pair, the lexical term cancels from the aggregate drive (§4.2), so a learned gain exists only if
  both \(\mu_u\) and the base world prior's projection on the one column are nonzero; a nonzero
  \(\mu_u\) is not enough."
- **R3-T1 gains a wording fix.** "Each level then contains one opposition and requires \(m=1\)"
  becomes "Each level then contains one opposition, and the utility level requires one dimension,
  \(m=1\)". Otherwise it can be read as one utility dimension per level, the reading R3-9 rejects.

**R3-T7, restated.** The conjecture of §11.3 relied on the rejected reading. It had two levels'
*learned gains* moving mass across their own cuts, and it drew on appendix C §2's "one column per
level". With \(m=1\) for the whole architecture, the cut-specific work cannot be done by utility
columns.

In §5.1's design it would be done by the alternatives levels themselves: each is one real-valued
log-odds unit \(\varphi_a\) for one opposition, and its sign selects the domain. Restated:

> What becomes of tilt and width (§3.5) is a conjecture, not a derived result. Within one level of
> three utterances, a single utility dimension either loses one of the two coordinates or fuses them
> in a ratio its column fixes (nb appdx. C §§5–6, 9). In a cascade, each opposition is carried by
> the log-odds unit of its own alternatives level. The conjecture is that tilt and width become
> patterns across those units: shifting the log-odds at the cut \(-\theta_L\) and at the cut
> \(+\theta_L\) towards the same end is a tilt, and shifting both outwards, or both inwards, is a
> change of width. Because the log-odds units are states inferred within the trial rather than
> learned gains, width would then be settled within the trial rather than fixed by a column.
> Whether the units' effects compose this simply depends on the items below that remain to be
> derived.

The two forward pointers of §11.3 (§3.5 and §5.6) are unchanged.

**What this restatement changes, and one new open item.**
- Width moves from a learned utility coordinate to within-trial states. That fits §5.1's secondary
  motivation, that alternatives would be computed within the trial rather than conventionalized
  across exposure (appendix B, *Alternative spaces*). The restated conjecture should therefore be
  read alongside §5.1, *Status of the present gain*.
- **New open item (for "What remains to be derived", item 6).** What the one utility dimension does
  in a cascade: on which domain its column is defined, and which contrast it carries once the
  oppositions are carried by the alternatives levels. Appendix C §2 establishes the one-column
  result per pair on a domain. It does not say how one column serves several domains.
