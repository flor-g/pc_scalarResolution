# Integrated dissertation outline

This document consolidates `background_sections.md` and `sections_3-6.md`. It incorporates the current decisions recorded in `revisions.md` but excludes revision history, internal task identifiers, and superseded drafting notes. The reference list at the end of this document is the paper's only bibliography (moved from `background_sections.md` on 2026-09-27).

## Dissertation thesis and structure

The dissertation asks three questions about scalar resolution and answers them through one predictive-coding architecture. Scalar implicature is the main demonstration; the comparison with Xiang et al. (2022) provides a secondary test involving gradable adjectives.

1. **What computational constraint might scalar resolution obey?** The proposed answer is locality in Bogacz's (2017) two senses: a unit updates from its own afferents, and a synapse updates from the activities it connects. Locality is treated as a design constraint that generates architectural structure.
2. **Is scalar resolution a single feedforward pass?** In this architecture, it is not. The utterance clamps the lexical representation, after which the situation and utility states settle jointly as the unique maximizer of one objective. The model therefore does not first settle a literal interpretation and then revise it pragmatically. This conclusion concerns the present architecture, not all possible architectures or human processing in general. The related question of how to draw the semantic–pragmatic boundary remains open because the lexical representation is supplied rather than inferred.
3. **Can patterns in scalar resolution arise as algorithmic-level peculiarities?** The model supports two qualified claims. First, scalar implicature can arise without explicit within-trial competition among alternatives. Second, the model links extreme-favouring interpretations on complete scales to the even, width-sensitive coordinate of its utility basis. An algorithmic account also settles questions about representation, processing time, and halting that a computational-level account leaves unspecified.

The claims bear on what human scalar processing need not contain to produce an effect, what it would contain if it used this kind of algorithm, and what constraint it might obey. They do not establish what human processing actually contains.

### Core terminology

- **Scalar resolution** is the selection of a value on a scale.
- **Scalar implicature** is a pattern of scalar resolution in which the interpretation of *some* falls outside the region associated with *all*.
- **Scalar strengthening** is a proposed mechanism for producing that implicature by shifting belief away from the stronger alternative.
- **Computational-level theories** specify a goal but do not determine the representations or resources used to achieve it.
- **Algorithmic-level theories** specify representations and a process operating under resource constraints.
- An **algorithmic-level peculiarity** is a pattern not entailed by the computational goal. The term also covers questions that the computational level leaves unspecified but an algorithm must settle.

### Indicative word allocation

| Part | Target |
|---|---:|
| Opening and background, Sections 1–2 | 4,235 words |
| Section 3. Proposed architecture | 1,530 words |
| Section 4. Evaluation | 2,470 words |
| Section 5. Discussion | 2,460 words |
| Section 6. Conclusion | 350 words |
| **Total** | **11,045 words** |

---

# Opening: three questions and their explanatory level

- Scalar interpretation requires listeners to integrate lexical meaning, alternatives, assumptions about speakers, and prior world knowledge. It therefore provides a useful test case for theories of inference.
- Introduce the scale \(\langle\textit{some},\textit{all}\rangle\). Although *some* is semantically compatible with *all*, it is often interpreted as *some but not all*.
- State the three dissertation questions in the order given above. Define a single feedforward pass as a sequence in which lexical, situational, and utility representations are computed successively.
- Introduce Marr's distinction through RSA. RSA specifies the goal of recovering a posterior over states by inverting a speaker model, but it does not specify the resources, representations, or information available to individual units. The present model makes claims at both the free-energy-normative and predictive-coding-style algorithmic levels, but generally not at the neural-circuit level.
- Clarify that an algorithmic-level result does not refute a computational-level theory. It identifies a pattern or question that the computational goal alone does not determine.
- Cite Marr (1982), Grice (1975), Goodman and Frank (2016), Chierchia et al. (2012), Spratling (2013), and Aitchison and Lengyel (2017).

---

# 1. Scalar resolution and the limits of the existing division

## 1.1 Scalar implicature and the target explanandum

- The inference from *some \(P\)* to *not all \(P\)* is systematic but defeasible. It should not be encoded as the invariant truth-conditional meaning of *some*.
- Contrast the prejacent meaning, \(\exists x\,P(x)\), with the strengthened interpretation, \(\exists x\,P(x)\wedge\neg\forall x\,P(x)\).
- Present the Gricean account: if an informed speaker could truthfully have uttered *all* but chose *some*, the listener may infer that *all* is not assertable.
- Distinguish the ignorance inference, in which the speaker does not know that all, from the scalar inference, in which the speaker believes that not all. Grammatical accounts treat the latter as exhaustification rather than ordinary mind-reading.
- Define the dissertation's explanandum as graded. The evaluation asks where belief mass settles relative to the *all* region and whether it moved away from that region.
- Explain the two evaluation criteria introduced in Section 4.1.2. The position criterion tests for implicature; the shift criterion tests for the signature of strengthening. Their conjunction identifies an implicature reached through strengthening.
- Address the lexical alternative. A default meaning of *some but not all* is inadequate because cancellation and embedded readings require a mechanism that preserves the weak meaning and determines where enrichment applies.

## 1.2 RSA as a computational-level theory

- RSA formalizes pragmatic interpretation as Bayesian inversion of a speaker model:
  - \(L_0(s\mid u)\propto \llbracket u\rrbracket(s)P(s)\).
  - \(S_1(u\mid s)\propto \exp\{\alpha_{\mathrm{rsa}}[\log L_0(s\mid u)-C(u)]\}\).
  - \(L_1(s\mid u)\propto S_1(u\mid s)P(s)\).
- Use \(\alpha_{\mathrm{rsa}}\) for speaker optimality and reserve \(\alpha\) for the concentration of the \(\mathrm{Beta}(\alpha,1)\) prior used later.
- Alternatives enter through the normalization of \(S_1\). The listener's posterior therefore depends on utterances that were not observed. The present architecture removes this within-trial dependency: no term in its objective refers to an unobserved utterance.
- Scalar implicature arises because a cooperative speaker in an all-state has a more informative expression available than *some*. Hearing *some* consequently reduces the posterior probability of that state.
- Treat RSA as a substantive baseline rather than a straw theory. It has captured pragmatic effects in reference games and knowledge-sensitive implicature tasks.
- An independently elicited prior makes an empirical prediction. Flattening the prior after observing the result would describe the data without explaining when or why such flattening occurs.

## 1.3 Prior-based strengthening and its liabilities

### Prior insensitivity

- A strongly concentrated prior can dominate the pragmatic listener because weak *some* removes only the zero-state and competition with *all* targets only the all-state.
- Degen, Tessler, and Goodman (2015) found that independently elicited priors affected interpretation less than standard RSA predicted. Even high-prior items retained low posterior probability for the all-state after *some*. Filler conditions indicate that participants did not simply ignore world knowledge.
- The relevant generalization is that human scalar implicature is comparatively robust to prior concentration. In the present model, retaining a not-all majority under a concentrated prior requires a minimum lexical strength, and that minimum rises with prior concentration.

### Wonky-world RSA and the inverse comparison

- Wonky-world RSA introduces a latent variable \(w\). Under the ordinary setting, \(P(s\mid w)\) is the elicited prior; under the wonky setting, it is a uniform fallback. The listener becomes
  \[
  L_1(s,w\mid u)\propto S_1(u\mid s,w)P(s\mid w)P(w).
  \]
- Wonky-world RSA makes the prior defeasible against the utterance. The present architecture makes the lexical entry defeasible against the prior through finite lexical strength \(\Lambda\).
- In the hard limit, \(\Lambda\to\infty\), the model recovers the field corresponding to RSA's literal listener, up to normalization. At finite \(\Lambda\), however, no RSA parameter directly parallels the model's override law: the lexical strength needed to resist the prior grows approximately linearly with prior concentration at a rate set by predicate granularity.
- The model's utility level reads a linear projection of the same softened log quantity that RSA's speaker model reads. This is only a projection, not an equivalence. The projection discards the constant component that contains \(L_0\)'s normalizer, whereas RSA's informativity depends on that normalizer.

### Anti-exhaustivity

- Under a sufficiently skewed prior, baseline RSA can make a pragmatic listener more confident in the excluded state than the literal listener. Cremers, Wilcox, and Spector (2023) found no corresponding human effect.
- This result does not establish a covert grammatical operator, but it provides an independent reason to question whether strengthening should be computed directly from the listener's current prior.
- Section 4.1.4 reports a parallel direction in the present model's normalized read-out. The mechanisms differ: tempering produces the direction here, whereas the prior acts through the speaker model in RSA.

## 1.4 Grammatical exhaustification and embedded readings

- Grammatical accounts represent scalar alternatives compositionally and allow a covert exhaustivity operator, \(\mathsf{Exh}\), to occur at different syntactic or semantic positions.
- For a prejacent \(p\) and alternatives \(Alt(p)\), \(\mathsf{Exh}(p)\) asserts \(p\) and negates relevant excludable alternatives. Applied to *some*, it produces the strengthened truth conditions by excluding *all*.
- Because \(\mathsf{Exh}\) is an LF operator, global and embedded insertion sites may yield different truth conditions. Candidate sites are compared, and interpretations that add information are generally preferred; weakening may be licensed when coherence requires it.
- A conditional illustrates the contrast. Exhaustification in the consequent may strengthen the whole conditional, whereas exhaustification in a downward-entailing antecedent may weaken it. Context can nevertheless force a locally exhaustified interpretation when the unexhaustified interpretation is contradictory.
- The property relevant to this dissertation is distinct from locality: exhaustification applies at logical form and does not depend on the listener's current probabilistic beliefs about the world.
- Review the mixed empirical record. Hurford-type disjunctions and contextually supported conditionals support subsentential exhaustification. Geurts and Pouscoulous (2009), Clifton and Dube (2010), Chemla and Spector (2011), Ippolito (2010), and Magri (2011) reach different conclusions depending on task and construction. The literature has not converged on a unique semantic or pragmatic assignment.
- Local readings do not uniquely establish a covert grammatical operator. Lexical-uncertainty RSA can derive embedded implicatures pragmatically by representing uncertainty about lexical meanings.

## 1.5 The demarcation problem

- Debates about scalar implicature commonly assume that a pattern belongs either to semantics or pragmatics and that evidence can determine the assignment.
- Three criteria are often combined: truth-conditionality, conventionality, and contextual constancy. They cross-cut. Literal content and conversational implicature receive relatively stable classifications, but indexicals, pragmatic enrichment, and expressive content do not (Gutzmann, 2021; Jaszczolt, 2012).
- Scalar implicature occupies the contested region. Cancellability and conversational derivation support a pragmatic classification, whereas truth-conditional effects under embedding have been used to support a semantic classification. Pragmatic, lexical, and grammatical analyses therefore remain live options (Sauerland, 2012).
- The dissertation does not decide which classification is correct. It isolates a shared assumption: assigning a pattern to one of two levels presupposes a staged architecture in which a semantic value is computed before a pragmatic value is computed from it.
- The proposed model does not stage the downstream interpretation in this way. However, because the lexical entry is clamped before recurrent inference begins, the full semantic–pragmatic question cannot be resolved until the lexical level is itself inferred.

## 1.6 The source and bounds of alternatives

- Alternative sets depend on context rather than on the uttered expression alone (Rooth, 1985, 1992; Kratzer & Shimoyama, 2002).
- Candidate sets are structurally constrained rather than arbitrary, and competition resolves among candidates instead of generating them (Katzir, 2007; Fox & Spector, 2018).
- Alternative accessibility behaves like an exposure-sensitive quantity, whereas contextual relevance governs inference rates (Ronai & Xiang, 2024). The present model can encode exposure across trials in a learned weight but cannot encode contextual relevance within a trial.
- Levinson's (2000) default generalized conversational implicatures are the nearest precedent for an inference that is not recomputed from scratch. They still differ from the present proposal because they remain keyed to an alternative set at the utterance and defeasible within the trial.

## 1.7 Scale structure, thresholds, and extreme-favouring interpretation

- In degree semantics, a gradable predicate relates a degree to a threshold. Maximum-standard absolute adjectives have closed scales and conventional endpoint standards; relative adjectives have open scales and context-dependent thresholds (Kennedy, 2007).
- Xiang et al. (2022) found that maximum-standard adjectives elicit categorical responses near the scalar maximum, minimum-standard adjectives elicit responses across non-minimal positions, and relative adjectives produce an approximately constant increase across scale positions.
- Their contrast concerns novel geometric shapes and familiar artifacts, not prior sharpness. The elicited priors for artifacts are less categorical than those for shapes.
- Xiang et al.'s Bayesian pragmatic models fit communicated meanings well but fit threshold judgments poorly, especially for absolute adjectives. They conclude that Bayesian inference must be combined with semantic conventions governing thresholds.
- The open question is what mechanism produces endpoint orientation. Sections 4.2 and 5.2 examine the issue without claiming a complete answer.
- Quantifiers and gradable adjectives both organize meanings over scales. This common structure motivates a continuous state representation rather than a finite set of categories.

## 1.8 Part I synthesis

- Existing accounts compute strengthening over a represented alternative set but disagree about where the computation occurs and which information it uses.
- Prior-based accounts inherit empirical liabilities associated with the magnitude and direction of prior effects. Grammatical accounts avoid direct prior dependence, but the evidence about semantic and pragmatic assignment has not converged.
- None of these approaches tests whether an explicit alternative set is required for the effect, what algorithm fixes the scale's structure, or whether the standard two-stage division is appropriate.
- Predictive coding provides an explicit implementation constraint under which the prior and lexical entry can compete in one density and downstream representations can settle jointly.

---

# 2. Predictive coding and the constraint that structures the model

## 2.1 Free energy, generative models, and model inversion

- The free-energy principle provides a variational account of how an adaptive system may maintain a generative model and infer hidden causes of observations. Predictive coding is one proposed process implementation (Friston, 2008, 2010; Bogacz, 2017).
- Define the observation \(u\), hidden cause \(s\), prior \(p(s)\), likelihood \(p(u\mid s)\), and posterior \(p(s\mid u)\). A generative model describes how hidden causes produce observations; perception inverts that mapping.
- In the proposal, the world state is latent, the utterance is observed, and interpretation consists of listener-side model inversion. This bidirectional inference should not be equated with RSA's recursive social reasoning.
- The dissertation makes a free-energy-normative claim and a predictive-coding-style algorithmic claim. It does not generally claim that a particular neural circuit implements the model. Appendix E's relay is the limited exception.
- The free-energy principle constrains inference and learning but does not provide lexical semantics, scalar alternatives, or communicative goals.

## 2.2 Three commitments of the canonical framework

| Commitment | Content | Role in the dissertation |
|---|---|---|
| **Unified objective** | Perception and learning minimize one variational free-energy functional. | It places state inference and parameter learning under one objective and makes the model's concavity and closed forms theoretically meaningful. |
| **Local computation and plasticity** | Units use their afferents, and synapses use the activities they connect. | It is the model's main design constraint and the answer to the first dissertation question. |
| **Gaussian machinery** | Densities are Gaussian or treated under a Laplace approximation. | It yields linear, precision-weighted errors and a quadratic objective. The model inherits this machinery while fixing all variances at one. |

- These commitments are methodological, not established facts about cortex. Canonical models differ in how strictly they satisfy locality, and no independent evidence establishes Gaussian cortical representations.
- Bogacz adds a further approximation: the posterior over hidden variables is represented by a delta at its most likely value. This is not a consequence of Gaussianity. A Laplace approximation can retain both a mode and covariance.
- Keep three objects distinct: the posterior over field configurations, the delta approximation at the settled field configuration, and the normalized read-out \(q(\zeta)\) over the world coordinate.

## 2.3 Variational free energy

- Present both standard decompositions:
  \[
  \mathcal F(q)=D_{KL}[q(v)\|p(v)]-\mathbb E_q[\log p(u\mid v)],
  \]
  \[
  \mathcal F(q)=D_{KL}[q(v)\|p(v\mid u)]-\log p(u).
  \]
  Free energy therefore upper-bounds surprisal.
- Clarify the sign convention. This background quantity is minimized; Bogacz and the implementation use its negative, also denoted \(\mathcal F\), and maximize it.
- Distinguish prediction error, surprisal, and variational free energy. Prediction error is a mismatch; surprisal is \(-\log p(u)\); free energy is an optimizable bound on surprisal.
- The hidden state is the pair of fields \(x=(\varphi_S,\varphi_u)\). The situation field \(\varphi_S\) is sampled on a fixed quadrature grid over \(\zeta=\operatorname{logit}(s)\). The grid approximates an integral over \(\zeta\); it does not turn the hidden state into a categorical variable.
- In a small state space, exact Bayesian computation would be possible. The variational formulation is used because it defines explicit recurrent dynamics whose implementation properties can be tested.

## 2.4 Local, error-driven message passing

- Higher levels send predictions downward through generative mappings. Lower levels compute prediction errors, and precision-weighted errors travel upward to update latent-state estimates.
- Locality is imposed before the architecture is built. It determines which messages and plasticity rules are admissible.
- The model follows Whittington and Bogacz's standard of local Hebbian plasticity. The broader literature contains canonical models on both sides of the locality constraint, which shows that locality is a substantive choice rather than a definitional property of predictive coding.
- The utility basis has two dimensions for tilt and width. At more than one utility dimension, a shared scalar weight is not locally learnable without additional machinery. Appendix E restores locality with a relay that sums the utility profiles in one dendrite, at the cost of another timescale.
- This pressure motivates the binary cascade proposed in Section 5.1. One complementary opposition per level requires only one utility dimension and therefore avoids the relay.
- Bogacz's model has no separate read-out stage. His state-unit activities are the represented quantities. A normalized posterior would require a global integral or sum; whether a read-out must itself satisfy locality remains open.
- Circuit-level proposals associate feedforward and feedback pathways with error and prediction signals, but the dissertation does not adopt those circuit identifications.

## 2.5 Excluded machinery

- Predictive-coding models commonly use precision weighting to modulate the influence of priors and errors. The present architecture does not. Every variance is fixed at one, so there is no precision learning.
- This restriction narrows the model and avoids one source of post hoc flexibility. It does not resolve the broader concern that predictive-coding models can be made overly accommodating through unconstrained precision and population assignments.

## 2.6 Timescales, recurrence, and joint settlement

- The model assumes
  \[
  \tau_\varepsilon\le \frac{\tau_\varphi}{4\lambda_{\max}(H)}\ll \tau_\varphi\ll \tau_\theta.
  \]
  Error units relax toward residuals, state units ascend the objective, and the slow parameter follows its learning rule.
- The critical-damping bound is a commitment of this architecture, not Bogacz's. It tightens as \(\theta_u^2\) and secures monotonic ascent under the implemented initial conditions, not convergence by itself.
- The learning rate is the ratio \(\tau_\varphi/\tau_\theta\). The model does not introduce a separate step-size parameter, although the ratio performs the same function.
- Learning begins at \(\theta_u(0)=0\), where the network equals the tempered control. This makes the reported utility effects displacements from a state the model passes through.
- Predictions descend and errors ascend, but bidirectionality alone does not rule out staged processing. The stronger result is joint settlement: given the clamped lexical field, \(\varphi_S\) and \(\varphi_u\) are inferred together as the unique maximizer of an objective strictly concave in both.
- Concavity ensures a unique solution but does not prove that no staged algorithm could reach the same solution. The claim concerns how this architecture computes the interpretation.

## 2.7 Limits of the framework and the level of the claim

- Predictive coding and the free-energy principle are influential but contested frameworks rather than established descriptions of cortical computation.
- The negative-firing-rate problem illustrates the gap between an algorithmic error signal and a neural circuit. Gaussian subtraction produces signed errors, whereas spiking neurons cannot represent negative firing rates directly. Proposed solutions use separate signed populations or alternative normalization schemes.
- Connectome-scale evidence does not bridge this gap for language. Existing synapse-resolved connectomes do not cover a system known to implement scalar implicature or vagueness resolution.
- The model is therefore presented as an algorithmic predictive-coding architecture. Appendix E's relay is a limited circuit-level proposal. The model's substantive commitments include the continuous log-odds coordinate, exclusion-set lexical representation, utility as the final level, unit variances, and a two-dimensional utility basis.

---

# 3. Proposed architecture

## Section strategy: determinacy

- When Bogacz's construction permits several choices, the model selects the option that makes its predictions determinate from the configuration rather than from initialization, integration path, learning history, or an arbitrary stopping time.
- This preference is methodological, not empirical. The dissertation does not claim that the selected options are uniquely correct. Results remain conditional on them, and competing choices are identified as future comparisons.
- Three choices implement the strategy:
  1. Linear-Gaussian mappings yield a unique fixed point in closed form at fixed \(\theta_u\).
  2. A field-valued situation level keeps the mappings affine. Linearity yields concavity, and concavity yields a unique fixed point and closed-form solution.
  3. Results are reported at the asymptotic parameter \(\theta_u^\ast\), which is fixed by the configuration and does not depend on a stopping tolerance.
- The resulting costs are explicit: the model represents a value at every grid node, requires increasingly separated timescales as \(\theta_u\) grows, needs a relay for local learning at \(m>1\), and lacks a principled halting rule for the slow flow.

## 3.1 Design requirements

1. The world state is a proportion on a dense scale and must be represented as a field rather than a finite category.
2. World knowledge must constrain interpretation without making lexical meaning indefeasible.
3. Computation and plasticity must satisfy Bogacz's locality conditions.
4. The stationary point must be available in closed form so that recurrent dynamics can be tested rather than assumed to converge.

## 3.2 Continuous state and soft lexical field

- Represent the world state as \(s\in(0,1)\) in logit coordinates, \(\zeta=\operatorname{logit}(s)\). A quadrature grid approximates integrals over \(\zeta\).
- Distinguish the grid parameters. The node count \(K\) controls numerical resolution and converges under refinement. The half-width \(Z\) truncates the state space and has no analogous convergence target.
- Associate each utterance \(y\) with an exclusion set \(E_y\). Its lexical field is \(\varphi_L=\Lambda\chi_y\), where \(\chi_y\) indicates the excluded region and \(\Lambda\) controls lexical strength.
- Exclusion coding maps a tautological entry to zero, so “no lexical information” and “no lexical field” coincide.
- Let \(\ell_0=\log p_0\) denote the log prior on the grid. The field \(\ell_0-\Lambda\chi_y\) is a softened version of \(\log L_0\), up to normalization. As \(\Lambda\to\infty\), the soft lexical penalty approaches a hard truth-conditional constraint.
- Finite \(\Lambda\) makes the lexicon defeasible. A sufficiently concentrated prior may override the entry.
- The architecture places the prior in \(g_L(\varphi_S)=\ell_0-\varphi_S\), so prior and entry meet in one lexical residual. This placement is a commitment rather than a consequence of locality. It is preferred because the contest is represented by one error unit, it makes the prior and lexical strength explicit counterforces, and it allows the network to reach the literal-listener field when the utility prediction is removed.

## 3.3 Prediction chain and semantic threshold

- The prediction chain is
  \[
  y\leftarrow\varphi_L\leftarrow\varphi_S\leftarrow\varphi_u\leftarrow1.
  \]
  The utterance clamps \(\varphi_L\), so the utterance-level error is zero. If \(\varphi_L\) were inferred, the utterance-level weight would become learnable.
- The lexical threshold \(\theta_L\) has a semantic interpretation. Setting \(\varsigma(-\theta_L)=1/(2n)\) gives \(\theta_L=\log(2n-1)\), where \(n\) is the number of atoms or distinguishable steps resolved by the predicate.
- The utility level predicts the situation field through \(g_S(\varphi_u)=\theta_uB\varphi_u\). The prior does not enter this map.
- Require \(\mu_u\neq0\). Otherwise, the terminal contribution vanishes and \(\theta_u\) becomes unidentifiable.
- The utility level reads
  \[
  c_y=B^{\mathsf T}W(\ell_0-\varphi_L),
  \]
  a linear projection of the softened \(\log L_0\). The projection is invariant to the constant component, but the full model is not.

## 3.4 Dynamics, convergence, and locality

- Error units relax toward residuals, state units ascend \(\mathcal F\), and \(\theta_u\) follows the slow learning rule.
- Keep four results distinct: the state objective has a unique optimum; ascent follows when errors equal their residuals; the fast subsystem converges at every admissible separation; and monotonic ascent under the implemented start is measured rather than proved.
- At fixed \(\theta_u\), \(\mathcal F\) is strictly concave in \((\varphi_S,\varphi_u)\) for every \(\Lambda\), basis \(B\), and utility dimension \(m\). The closed forms therefore identify the global solution.
- The lexical field does not enter the Hessian, so convergence does not depend on the entry's shape.
- The stiffness ratio grows as \(\theta_u^2\). Strict concavity guarantees the destination, but conditioning determines the cost of reaching it.
- The shared scalar \(\theta_u\) creates a locality problem when \(m>1\), because the plasticity rule would otherwise require a synapse to read activity from other utility units. Appendix E's relay moves this sum into one dendrite. The sum is relocated, not eliminated.

## 3.5 Utility basis: tilt and width

- Use \(m=2\) so that tilt and width occupy independent coordinates. Separation alone could use one dimension, but it would combine the two effects.
- The odd basis vector is a monotone ramp that moves log-density between endpoints. It represents tilt.
- The even basis vector raises both tails relative to the centre. It represents width and therefore controls movement between central and extreme interpretations.
- The necessity of two dimensions holds only for definite-parity bases containing three utterances at one level. It does not show that every separating architecture requires \(m=2\).

## 3.6 Two read-outs

- The settled state is the pair \(x^\ast=(\varphi_S^\ast,\varphi_u^\ast)\). Two read-outs are available.
- **Delta read-out.** The approximate posterior over field configurations is a point mass at \(x^\ast\). This read-out requires no normalization and is local, but it supplies no probability mass over regions of the world scale. Its nearest scalar statistic is the Voronoi cell containing the peak of \(\varphi_S^\ast\).
- **Normalized read-out.** Define \(q(\zeta)\propto e^{\varphi_S^\ast(\zeta)}\). This supplies masses and expectations and permits comparison with RSA. It requires exponentiation at every node and a normalization across the grid, neither of which is part of the model's dynamics or locally available to one unit.
- Both read-outs share the same mode because exponentiation and normalization preserve the position of the maximum. They differ in their sensitivity to tempering: halving \(\varphi_S\) changes normalized masses but not the mode.
- The dissertation treats the delta read-out as the better-motivated read-out of the architecture because it is the object the dynamics settle to and avoids a global normalization that the network never performs.
- The evaluation nevertheless states its mass-based criterion on \(q\) for comparability with probabilistic accounts. Results from both read-outs are reported. Agreement between them does not make either result stronger, and disagreement does not make one a correction of the other.

---

# 4. Evaluation

Section 4 contains two evaluations under different configurations. Section 4.1 tests scalar implicature under *some* at \(n=10\). Section 4.2 tests the model's threshold semantics against Xiang et al.'s (2022) adjective judgments at \(n=4\), with \(\Lambda\) fitted by scale class.

## 4.1 Scalar implicature

### 4.1.1 Comparison states

- \(q_{\mathrm{lit}}\) is the untempered literal listener obtained from \(\varphi_S=\ell_0-\varphi_L\). At finite \(\Lambda\), “literal” here differs from its hard-semantic use in RSA, although the two coincide as \(\Lambda\to\infty\).
- The tempered control is \((\ell_0-\varphi_L)/2\) at \(\theta_u=0\). It isolates the effect of tempering and is the state from which learning begins.
- \(q_H\) is the settled field interpreted through the normalized read-out.
- RSA and wonky-world RSA are analytic baselines, not implemented competitors. Section 4.2, not Section 4.1, compares the model quantitatively with human data.

### 4.1.2 Evaluation criterion

- Let the all-region mass under *some* be the target statistic.
- The **shift criterion**, \(q_H<q_{\mathrm{lit}}\), tests whether the network reduces that mass. With \(\Delta_{\textit{some}}=q_H-q_{\mathrm{lit}}\), the criterion is \(\Delta_{\textit{some}}<0\).
- The **position criterion**, \(q_H<1/2\), tests whether the not-all interpretation becomes the majority outcome.
- The dissertation uses the conjunction to identify an implicature reached by strengthening. Neither condition is sufficient alone: literal conditioning can satisfy the position criterion, and a downward shift can leave *all* dominant.
- These criteria apply to \(q\)-masses after exponentiation. They do not automatically inherit linear invariances of the settled field.
- Every verdict is conditional on the all-cell's boundaries. The lower boundary is fixed by \(n\) through \(\theta_L\); the upper boundary is the grid half-width \(Z\). Both are stipulated. At the default \(n=10\) and \(Z=6\), the all-region is \([\theta_L,Z]\).
- The flat-prior case illustrates the dependence on \(Z\): at \(\Lambda=512\), both \(q\) criteria hold at \(Z=5\) and \(6\), and neither holds from \(Z=7\).
- Failure of the mode position criterion entails failure of the conjunction, but satisfying the mode criterion does not guarantee the conjunction because the shift may still fail.

### 4.1.3 Specification checks

- Report the numerical checks as a table: closed forms versus integrated dynamics, algebraic identities, Hessian and relaxation rates, local messages versus finite differences, and grid behavior.
- Express agreement relative to the stopping tolerance rather than as an isolated absolute error.
- Refining \(K\) stabilizes \(\mathbb E[s]\); widening \(Z\) at fixed spacing does not. This confirms that \(K\) is a resolution parameter and \(Z\) is a substantive truncation.
- Results track the fine grid down to \(K=81\) and first differ at \(K=61\), but this does not establish a minimum node count because node placement and field resolution have not been separated.

### 4.1.4 Five priors at \(\Lambda=512\)

| Prior | \(\theta_u^\ast\) | \(P_0\)(all) | \(q_{\mathrm{lit}}\) | \(q_H\) | \(\Delta_{\textit{some}}\) | Tempering | Utility | Shift | Position |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Gaussian | 1580.81 | 0.0016 | 0.0016 | 0.0088 | +0.0071 | +0.0175 | -0.0104 | No | Yes |
| Flat | 1521.48 | 0.0479 | 0.0504 | 0.0357 | -0.0146 | +0.0857 | -0.1003 | Yes | Yes |
| \(\mathrm{Beta}(1,3)\) | 1589.49 | 0.0001 | 0.0001 | 0.0091 | +0.0089 | +0.0065 | +0.0024 | No | Yes |
| \(\mathrm{Beta}(3,1)\) | 1499.37 | 0.1367 | 0.1368 | 0.0413 | -0.0955 | +0.0989 | -0.1943 | Yes | Yes |
| Delta-like | 1407.77 | 0.9568 | 0.9568 | 0.4351 | -0.5217 | -0.0586 | -0.4631 | Yes | Yes |

- Use \(\Lambda=512\) because all entries hold under all five priors. At \(\Lambda=8\), diffuse priors override *no* and *all*, so the result combines lexical override with the criterion.
- Under \(q\), the conjunction holds for the flat, \(\mathrm{Beta}(3,1)\), and delta-like priors. The position criterion holds for all five, and no prior satisfies the shift criterion alone.
- The delta-like row carries the constructive claim. Its baseline gives the all-region a majority and places the peak inside the all-cell; the network moves the mass below one half and the peak outside the cell. Under the other four priors, both position criteria already hold before the model runs.
- Decompose \(\Delta\) into tempering and utility contributions. Where the conjunction holds, the utility contribution outweighs tempering. The utility contribution is negative under four priors and positive under \(\mathrm{Beta}(1,3)\).
- The positive shifts under the Gaussian and \(\mathrm{Beta}(1,3)\) priors parallel RSA's anti-exhaustive direction, but tempering rather than a speaker-model prior effect produces them here.
- The mechanism is amplification. Relative to the tempered control,
  \[
  \varphi_S^\ast(\theta_u)-\varphi_S^\ast(0)=\frac{\theta_u}{2}B\varphi_u^\ast.
  \]
  As \(|\theta_u|\) grows, the model doubles the control field's component in \(\operatorname{span}B\). Under the delta-like prior, doubling a negative width coordinate lowers both tails, including the all-region.
- Under the delta read-out at the same lexical strength, the conjunction holds only for the delta-like prior. The diffuse priors' peaks move upward even when their normalized all-region mass falls. The change in read-out therefore preserves the central position result but narrows the conjunction from three priors to one.

### 4.1.5 Lexical strength by prior concentration

- On the \(11\times11\) grid over \((\alpha,\Lambda)\), the baseline has at least half its mass in the all-region in 77 cells. The network moves 15 of those below one half. The prior mode lies inside the all-cell in 66 cells, and the network moves 9 of those outside. The 9 are a subset of the 15, and the shift criterion holds in all 15 and all 9.
- These conditioned counts identify cases in which the model changes a verdict that the baseline fails. They are also specific to \(Z=6\) and become empty from \(Z=7\) because any carried position criterion entails a shift.
- Without conditioning on the baseline, the \(q\) conjunction holds in 33 of 121 cells. The band runs from \((\alpha,\Lambda)=(1,512)\) to \((128,2048)\).
- The shift and position criteria have opposing lexical-strength floors. As the prior sharpens, the shift floor falls because more all-region mass is available to remove. The position floor rises because a stronger entry is required to overcome the prior. The floors cross between \(\alpha=8\) and \(16\), and the position criterion becomes unreachable on the evaluated grid by \(\alpha=256\).
- The least \(\Lambda\) satisfying both criteria forms a V across \(\alpha\). Under the delta read-out, the conjunction holds in 13 cells rather than 33. The delta conjunction remains a subset of the \(q\) conjunction across the tested half-widths.
- The override threshold is approximately
  \[
  \Lambda_{\mathrm{crit}}\approx\alpha\log(2n).
  \]
  Lexical strength must therefore rise approximately linearly with prior concentration, with a slope determined by predicate granularity. Re-learning \(\theta_u^\ast\) increases the measured slope by 36–45 percent relative to the tempered control.
- The band is reached by increasing an unelicited lexical parameter, but the override law makes the required increase a prediction rather than an arbitrary adjustment.

### 4.1.6 Verdict threshold and integration cost

- Under the delta-like prior at \(\Lambda=512\), the conjunction first holds at \(|\theta_u|=2.126\), where \(\lambda_{\max}(H)=6.5\) and the required timescale separation is 26. The slow rule crosses this value in one update.
- With the implemented tolerance, the slow flow halts at \(\theta_u=34.695\) after seven updates. The integrated dynamics satisfy both criteria there, with a required separation of 4,823.
- The asymptotic value is \(\theta_u^\ast=1407.77\). An inference there would require approximately \(3.98\times10^8\) integration steps and a separation of \(7.9\times10^6\).
- The implicature verdict therefore arrives much earlier than the parameter's asymptote. Later learning leaves the verdict unchanged while making each inference more expensive.

## 4.2 Scale classes and Xiang et al. (2022)

### 4.2.1 Test and configuration

- This evaluation concerns gradable adjectives, not quantifiers. It uses five scale positions, \(n=4\), \(\theta_L=\log7\), and one fitted \(\Lambda\) per scale class. It compares profile shape with human judgments using \(R^2\).
- **H1:** Predicates with unstable atomicity have weaker lexical strength. In the model, \(\Lambda\) depends on how stably the predicate fixes \(n\).
- **H2:** Open-scale adjectives behave like *some*, whereas complete-scale adjectives behave like an endpoint plus *some* in the appropriate orientation.
- Neither hypothesis is accepted or rejected. The comparison is conducted at one value of \(n\), and the architecture fixes both endpoints with one \(\theta_L\).
- The open-scale half of H2 is not tested because the model has no independently inferred contextual threshold.
- Each entry is paired with its kernel in the exposure ensemble. For the two absolute classes, this pairing coincides with the antonym used in the experiment, but the model does not make a general claim about antonymy.

### 4.2.2 Matches

- The class-to-entry mapping follows the data. Maximum-standard judgments concentrate in the top cell, whereas minimum-standard judgments occupy all but the bottom cell.
- The maximum class reaches \(R^2=0.993\) and places no upper bound on \(\Lambda\): every tested value from 6 to 2048 is within 0.005 of the best fit.
- The minimum class requires a finite \(\Lambda\). Its fit peaks at \(R^2=0.434\), with the optimum bracketed between 32 and 48, and declines to 0.351 by \(\Lambda=2048\).
- The maximum-class fit is unchanged across the tested half-widths. The minimum-class fit ranges from 0.397 to 0.434, and the pooled fit from 0.762 to 0.827.
- For the minimum class, the literal listener reaches \(R^2=0.103\), the tempered control 0.227, and the full model 0.434. Tempering contributes 0.123 of the total improvement and the utility level contributes 0.207. For the maximum class, all three models score approximately 0.992–0.993, so the lexical entry alone accounts for the fit.
- The image-type effect has the correct sign but a smaller magnitude than the observed effect.

### 4.2.3 Mismatches

- The minimum-class profile remains poorly fit relative to the maximum class. Under shapes, the observed profile peaks at position 3 while the model peaks at position 5.
- The model underestimates the image-type difference and the between-class contrast.
- It moves belief farther from the elicited prior than participants do in both image conditions.
- Pooled across classes, the full model does not improve on the tempered control: \(R^2=0.819\) versus 0.830.

### 4.2.4 Reach of the utility level

- For an ensemble \(\{\chi,\ker\chi\}\), the lexical term cancels from the aggregate drive. The sign of \(\theta_u^\ast\) is therefore fixed by the prior and is independent of \(\Lambda\) and the current entry.
- The sign has little effect on the belief because the settled field lies within \(4.9\times10^{-3}\) of the large-gain limit, which is the same from either sign.
- Relative to the tempered control, the utility level displaces the minimum-class read-out by +0.92 for shapes and +1.17 for artifacts. The corresponding observed displacements are -0.04 and +0.84. The nearly constant model displacement is therefore insensitive to the experimental manipulation.
- At \(n=4\), the maximum- and minimum-standard entries have identical tilt and differ only in the even width coordinate. This parity relation, rather than a fitted trend, links complete-scale orientation to the utility basis.

---

# 5. Discussion

## 5.1 Specification of an alternatives level

### Primary motivation: a conditional complexity saving

- Treat scalar resolution as a negative search over the scale. Semantic content excludes a region, and pragmatic strengthening would exclude again within the remaining domain.
- The search space contains \(n+1\) distinguishable states. The inventory at a level determines the branching factor.
- A cascade of balanced binary cuts would resolve the scale in \(O(\log n)\) levels, provided that each level performs bounded work and cuts remain balanced at every depth. This is a conditional design argument, not a derived bound or an empirical result.
- The current inventory \(\langle\textit{no},\textit{some},\textit{all}\rangle\) does not demonstrate the logarithmic saving because its two cuts remove endpoint cells and leave the interior unresolved. An inventory containing *most*, whose threshold lies at the log-odds midpoint, is the first relevant test of a balanced interior cut.

### Binary branching and locality

- Replace a flat three-member inventory with a cascade of complementary pairs. Each level then contains one opposition and requires \(m=1\).
- At \(m=1\), the plasticity rule is local without Appendix E's relay. Binary branching therefore turns the locality problem into a structural argument for one cut per level.
- A binary opposition can be represented by one log-odds coordinate. Complementation becomes an affine, order-reversing map \(x\mapsto c-x\), so no softmax normalization over alternatives is required.
- Affine maps preserve the concavity proof if every new direction has a finite-variance anchor. An unanchored direction would remain flat.
- The position criterion is already binary: \(q_H(\textit{all}\mid\textit{some})<1/2\) is equivalent to negative log-odds for the all-region against its complement. A level representing that opposition could report the criterion through the sign of one unit rather than through a global normalization.
- This saving is partial. The cell log-odds still requires sums within the two regions unless the level directly represents the aggregate. The shift criterion also remains a comparison between two normalized beliefs and has no corresponding one-unit form.

### What remains to be derived

- Let \(\varphi_a\) be the real-valued log-odds state of the alternatives level, and let \(\chi_D\) identify the domain selected by its sign. The following elements remain unspecified:
  1. the reference point of the affine involution on the restricted domain;
  2. the new form and Jacobian of \(g_L\);
  3. whether the exclusion-coding argument re-anchors at the new level; and
  4. the new error unit, variance, and proof that the composed maps remain affine and strictly concave.
- The alternatives level is therefore a specification with a proposed design, not an implemented result. No evaluation result depends on it.

### Secondary motivation: consistent strengthening

- Across the concentration plane, increasing prior concentration lowers the shift floor but raises the position floor. A drain keyed to an alternative rather than to prior mass could reduce the first without increasing the second. This is an inference from the measured floors, not a result from an implemented alternatives level.
- The working conjecture is model-relative: consistent shift is what the present architecture cannot supply and an alternatives level might supply. One architecture cannot establish that within-trial competition is necessary in general.
- Position is the result the present architecture comes closest to supplying because the settled field already determines a mode, subject to the additional operation of locating its peak. Shift compares two normalized distributions against a constructed literal baseline and therefore requires more machinery.
- The literal listener cannot be directly observed as a behavioral condition. It is computed from an elicited prior and stipulated semantics in every account that uses it. Empirical claims about strengthening are therefore relative to those assumptions.

### Status of the present gain

- The learned gain \(\theta_u^\ast\) depends on the exposure ensemble, but it is shared across trials and consulted identically for each current utterance. Any implicature produced through this route is conventionalized across exposure rather than computed through current alternatives.
- Within a trial, the lexical field depends only on the observed utterance, the utility level reaches the belief only through \(\varphi_u\), and the objective contains no unobserved utterance. These facts establish the absence of explicit within-trial competition in the model, not in human processing.

## 5.2 Interpretation of the scale-class comparison

- No position is taken on H1. The comparison uses one value of \(n\), so the quantity H1 concerns does not vary across classes. It also depends on architectural commitments that a later phase may revise.
- The maximum-class result establishes only a lower bound on \(\Lambda\). It does not independently show that the threshold is anchored at an endpoint.
- The current interpretation is that the utility level's nearly constant displacement contributes to the minimum-class misfit. It overshoots the observed displacement by 0.97 for shapes and 0.32 for artifacts. This is a qualified causal judgment about the present implementation, not an established result.
- The broader value of the comparison is architectural. Xiang et al. argue that Bayesian reasoning must be combined with semantic threshold conventions; the present model already combines a fixed semantic threshold \(\theta_L\) with free-energy inference.
- The fitted \(\Lambda\), stipulated \(n=4\), and default-grid half-width limit the inference. A grid search brackets an optimum rather than locating it exactly.
- A possible next phase would separate the lexical threshold from an alternatives-level threshold, using \(\theta_L\) for one endpoint and \(\theta_A\) for the other. This is a design intuition, not a derived commitment.

## 5.3 Realizability, halting, and plausibility

- The halting issue concerns the slow plasticity rule across exposures, not the termination of one fast inference.
- The slow objective flattens toward \(\theta_u^\ast\), so its flow approaches the asymptote without reaching it in finite time. Nothing in the objective supplies an earlier stopping event.
- The implementation halts when the update magnitude falls below a tolerance. This rule is locally readable by the slow unit, but the chosen tolerance is ad hoc. The dissertation therefore proposes tolerance-based halting as a direction rather than a commitment.
- The fast loop's tolerance is keyed to the global spectral quantity \(\lambda_{\max}(H)\), which creates an unresolved locality problem. The slow rule \(|\Delta\theta_u|<\mathrm{tol}\) does not share that problem.
- Bogacz's setting has no analogous halting problem because parameters receive nonidentical observations and need not converge. Batching a uniform ensemble makes the present flow monotonic and creates the issue.
- The implicature verdict arrives early, whereas commitment 7 makes later inference increasingly expensive. The model reports \(\theta_u^\ast\) because the asymptote is tolerance-free, not because the dynamics reach it.
- The empirical plausibility cost lies in the required timescale separation and the resulting integration steps. An alternatives level would need either a reachable slow optimum or a verdict that does not depend on an increasingly costly gain.

## 5.4 Cost in the dynamics

- Neo-Gricean pragmatics, Relevance Theory, and RSA all assign a role to cost. The relevant question here is what cost could mean inside the model's dynamics.
- The true cost is a functional of the completed trajectory. Given the start, dynamics, and stopping rule, an external analyst can compute it in advance, but the network contains no mechanism that computes or reads that cost while inference is running.
- Making the present state depend on the completed trajectory would require an anticipated future state. The system contains no such anticipatory mechanism.
- A cost term inserted into the dynamics is therefore a proxy rather than the true cost of the modified system, except at a fixed point satisfying \(C=\mathrm{cost}(\text{dynamics given }C)\).
- Two proxy forms are available but unimplemented. A configuration-level proxy such as \(\kappa(H)=\theta_u^2+2\) is fixed before inference. A cross-trial proxy could feed the realized cost of completed inferences into the slow timescale, provided that a halting signal is available.
- Bounded optimality and resource-rational analysis optimize a process against externally represented costs. They do not show that a running process computes its own completed cost.

## 5.5 What the algorithm specifies

- A computational goal does not settle which variables are represented or how they are read. The normalized distribution \(q\) and the delta over \((\varphi_S,\varphi_u)\) concern different variables and impose different operations.
- A computational goal fixes the optimum but not the time required to approach it. The gap between the early verdict and the costly asymptote is therefore algorithmic.
- A computational goal specifies no running process and hence no stopping condition. Halting becomes a question only once an algorithm is supplied.
- Resource-rational analysis does not contradict this point. It incorporates process costs only by specifying a process to be priced.

## 5.6 Limitations

### Numerical substrate

- The grid truncates \(\zeta\in\mathbb R\) to \([-Z,Z]\). Because the basis \(B\) is orthonormalized under the grid's measure, changing \(Z\) reshapes the settled field and moves its peak. The dependence is not merely a clipped tail.
- The position criteria and the conjunction therefore depend on \(Z\). The scale-class \(R^2\) comparison is less sensitive because it evaluates profile shape across items rather than mass above a fixed cut.
- Refinement in \(K\) stabilizes the fields, but cut-based criteria can change when a grid node crosses \(\theta_L\). The evidence suggests, but does not establish, a useful lower range near \(K=61\)–81 at \(Z=6\).
- Future work should separate node placement from resolution, express minimum resolution relative to the all-region's width and \(n\), and use smooth statistics where possible.
- A principled grid could make \((K,Z)\) a function of granularity \(n\). This would replace two stipulated constants with a representational rule, but the present phase does not implement it.
- The simulation cost of one integrated inference is
  \[
  O\!\left(Km\left[m+(\theta_u^2+2)\log(a/\mathrm{tol})\right]\right).
  \]
  This is the complexity of one implementation of the architecture, not a general complexity bound for the architecture itself.

### Architectural limits

- Convergence is global for \((\varphi_S,\varphi_u)\) at fixed \(\theta_u\), but only local convergence to a stationary point is guaranteed for the reduced slow objective.
- The linear-Gaussian construction makes the recurrent dynamics testable but also makes them an implementation claim rather than a computational necessity.
- The relay restores local plasticity at the cost of an additional timescale.
- The choice \(m=2\) is motivated by independent tilt and width coordinates; its sufficiency is not established.
- The architecture is not compatible with multidimensional semantics and sharp lexical boundaries in its current form.
- The model does not learn \(\Lambda\), \(\theta_L\), \(B\), \(\mu_u\), or the inventory.

### Stipulations

- Exposure is uniform. Nonuniform exposure is a prediction for future work, not a tested condition.
- Each inventory is assumed to contain an entry and its kernel. The quantifier inventory contains *some* and *no* as a complementary pair, while *all* is an additional unpaired member.
- Exact zero is unrepresentable at finite granularity; *no* means below the resolution limit.
- The reflected O-corner is equally representable in the current implementation, but this symmetry need not survive a future asymmetric alternatives level.

### Open read-out question

- It remains unclear whether a read-out is part of the system and must therefore satisfy locality.
- Computing \(q\) requires a global sum. Finding the mode may require only neighbor comparisons when the field is unimodal, as it is for the reported *some* configurations, but it requires a grid-wide comparison when several local maxima exist.
- A locally implemented mode read-out could assume unimodality and compare neighboring state units. This reproduces the reported *some* results but is stipulated, requires new lateral access, and fails to guarantee the global mode for multimodal fields.

## 5.7 Predictions

- Nonuniform exposure to scalar entries should shift \(\theta_u^\ast\) and therefore change scalar interpretations.
- Predicate granularity should shift the lexical override threshold according to \(\Lambda_{\mathrm{crit}}\approx\alpha\log(2n)\).
- Scales with interior cuts should partition log-odds space approximately uniformly. *Most* at \(\zeta=0\) is the first test of the proposed balanced search.
- Predicates anchored at their scale's endpoint should behave like hard entries and place no upper bound on \(\Lambda\). Predicates whose thresholds depend on information not supplied by the scale should require finite \(\Lambda\). This is a prediction of H1, on which the dissertation remains neutral.

---

# 6. Conclusion

1. **Locality structures the architecture.** It motivates local error-driven inference, creates the relay problem at \(m>1\), and supports the proposal for binary branching at one dimension per alternatives level.
2. **Scalar resolution is jointly settled after the lexical entry is clamped.** The situation and utility states reach one jointly determined optimum rather than forming a literal interpretation that is subsequently revised. The model does not yet resolve how the lexical entry itself should be divided between semantics and pragmatics.
3. **Scalar implicature does not require explicit within-trial competition in this implementation.** Where the delta-like prior initially favors *all* in both mass and mode, the utility level moves the normalized mass below one half and the peak outside the all-cell. The effect arises by amplifying the observed entry's projection under a gain learned from prior exposure. Strengthening accompanies every baseline-conditioned position change but is not consistent across priors or read-outs.
4. **Complete-scale orientation is linked to the utility basis.** At \(n=4\), the two absolute entries differ only on the even width coordinate. The maximum class is fit by a hard entry, whereas the minimum class requires finite lexical strength and remains poorly fit.
5. **The proposed alternatives level is a next-step specification.** Its primary motivation is a conditional complexity and locality saving; its secondary motivation is the conjecture that an explicit alternative could supply consistent shift. Its algebra and empirical consequences remain to be developed.

---

# Reference list

**Scope: the whole paper.** This is the paper's only reference list. It covers the background, Sections 3–6, **and the appendices as `main.ipynb` and `appendix_E.ipynb` carry them**, so a work cited anywhere in the paper has an entry here. Each notebook keeps its own References cell for its own text — `main.ipynb` cell 26, `appendix_E.ipynb` cell 9 (`agent/agent.md` §1, coupling 11). *Moved here from `background_sections.md` on 2026-09-27 at the user's instruction, unchanged apart from this paragraph.* *Two divergences left standing, both wanting one pass across all
three: Friston is "Friston, K." for 2005 and "Friston, K. J." for 2007-2010, and the notebooks set
page ranges with en dashes where this list uses hyphens.*
 
Abramsky, S., Banzhaf, W., Caves, L. S. D., Levin, M., Machado, P., Ofria, C., Stepney, S., & White, R. (2026). Open questions about time and self-reference in living systems. *Royal Society Open Science, 13*, 261059. https://doi.org/10.1098/rsos.261059
 
Aitchison, L., & Lengyel, M. (2017). With or without you: Predictive coding and Bayesian inference in the brain. *Current Opinion in Neurobiology, 46*, 219-227. https://doi.org/10.1016/j.conb.2017.08.010
 
Åström, K. J., & Murray, R. M. (2008). *Feedback systems: An introduction for scientists and engineers*. Princeton University Press.
 
Bastos, A. M., Usrey, W. M., Adams, R. A., Mangun, G. R., Fries, P., & Friston, K. J. (2012). Canonical microcircuits for predictive coding. *Neuron, 76*(4), 695-711. https://doi.org/10.1016/j.neuron.2012.10.038
 
Bogacz, R. (2017). A tutorial on the free-energy framework for modelling perception and learning. *Journal of Mathematical Psychology, 76*, 198-211. https://doi.org/10.1016/j.jmp.2015.11.003
 
Bogacz, R., & Gurney, K. (2007). The basal ganglia and cortex implement optimal decision making between alternative actions. *Neural Computation, 19*(2), 442-477. https://doi.org/10.1162/neco.2007.19.2.442
 
Chemla, E., & Spector, B. (2011). Experimental evidence for embedded scalar implicatures. *Journal of Semantics, 28*(3), 359-400. https://doi.org/10.1093/jos/ffq023
 
Chierchia, G. (2004). Scalar implicatures, polarity phenomena, and the syntax/pragmatics interface. In A. Belletti (Ed.), *Structures and beyond: The cartography of syntactic structures* (Vol. 3, pp. 39-103). Oxford University Press.
 
Chierchia, G. (2017). Scalar implicatures and their interface with grammar. *Annual Review of Linguistics, 3*, 245-264. https://doi.org/10.1146/annurev-linguistics-011516-033846
 
Chierchia, G., Fox, D., & Spector, B. (2012). Scalar implicature as a grammatical phenomenon. In C. Maienborn, K. von Heusinger, & P. Portner (Eds.), *Semantics: An international handbook of natural language meaning* (Vol. 3, pp. 2297-2331). De Gruyter Mouton.
 
Clifton, C., Jr., & Dube, C. (2010). Embedded implicatures observed: A comment on Geurts and Pouscoulous (2009). *Semantics and Pragmatics, 3*, Article 7, 1-13. https://doi.org/10.3765/sp.3.7
 
Colombo, M., & Wright, C. (2021). First principles in the life sciences: The free-energy principle, organicism, and mechanism. *Synthese, 198*(Suppl. 14), S3463-S3488. https://doi.org/10.1007/s11229-018-01932-w
 
Cremers, A., Wilcox, E. G., & Spector, B. (2023). Exhaustivity and anti-exhaustivity in the RSA framework: Testing the effect of prior beliefs. *Cognitive Science, 47*(5), e13286. https://doi.org/10.1111/cogs.13286
 
Danskin, J. M. (1967). *The theory of max-min and its application to weapons allocation problems*. Springer. https://doi.org/10.1007/978-3-642-46092-0
 
Davey, B. A., & Priestley, H. A. (2002). *Introduction to lattices and order* (2nd ed.). Cambridge University Press. https://doi.org/10.1017/CBO9780511809088
 
Degen, J., Tessler, M. H., & Goodman, N. D. (2015). Wonky worlds: Listeners revise world knowledge when utterances are odd. In D. C. Noelle et al. (Eds.), *Proceedings of the 37th Annual Meeting of the Cognitive Science Society* (pp. 548-553). Cognitive Science Society.
 
Feldman, H., & Friston, K. J. (2010). Attention, uncertainty, and free-energy. *Frontiers in Human Neuroscience, 4*, Article 215. https://doi.org/10.3389/fnhum.2010.00215
 
Ferguson, K. A., & Cardin, J. A. (2020). Mechanisms underlying gain modulation in the cortex. *Nature Reviews Neuroscience, 21*(2), 80-92. https://doi.org/10.1038/s41583-019-0253-y
 
Fox, D., & Spector, B. (2018). Economy and embedded exhaustification. *Natural Language Semantics, 26*(1), 1-50. https://doi.org/10.1007/s11050-017-9139-6
 
Frank, M. C., & Goodman, N. D. (2012). Predicting pragmatic reasoning in language games. *Science, 336*(6084), 998. https://doi.org/10.1126/science.1218633
 
Franke, M. (2011). Quantity implicatures, exhaustive interpretation, and rational conversation. *Semantics and Pragmatics, 4*, Article 1, 1-82. https://doi.org/10.3765/sp.4.1
 
Friston, K. (2005). A theory of cortical responses. *Philosophical Transactions of the Royal Society B: Biological Sciences, 360*(1456), 815-836. https://doi.org/10.1098/rstb.2005.1622
 
Friston, K. J. (2008). Hierarchical models in the brain. *PLOS Computational Biology, 4*(11), e1000211. https://doi.org/10.1371/journal.pcbi.1000211
 
Friston, K. J. (2010). The free-energy principle: A unified brain theory? *Nature Reviews Neuroscience, 11*(2), 127-138. https://doi.org/10.1038/nrn2787
 
Friston, K., Mattout, J., Trujillo-Barreto, N., Ashburner, J., & Penny, W. (2007). Variational free energy and the Laplace approximation. *NeuroImage, 34*(1), 220-234. https://doi.org/10.1016/j.neuroimage.2006.08.035
 
Furutachi, S., & Hofer, S. B. (2026). Rethinking predictive processing. *Annual Review of Neuroscience, 49*, 471-494. https://doi.org/10.1146/annurev-neuro-102124-031410
 
Gazdar, G. (1979). *Pragmatics: Implicature, presupposition, and logical form*. Academic Press.
 
Geurts, B. (2010). *Quantity implicatures*. Cambridge University Press.
 
Geurts, B., & Pouscoulous, N. (2009). Embedded implicatures?!? *Semantics and Pragmatics, 2*, Article 4, 1-34. https://doi.org/10.3765/sp.2.4
 
Goodman, N. D., & Frank, M. C. (2016). Pragmatic language interpretation as probabilistic inference. *Trends in Cognitive Sciences, 20*(11), 818-829. https://doi.org/10.1016/j.tics.2016.08.005
 
Goodman, N. D., & Stuhlmüller, A. (2013). Knowledge and implicature: Modeling language understanding as social cognition. *Topics in Cognitive Science, 5*(1), 173-184. https://doi.org/10.1111/tops.12007
 
Grice, H. P. (1975). Logic and conversation. In P. Cole & J. L. Morgan (Eds.), *Syntax and semantics: Speech acts* (Vol. 3, pp. 41-58). Academic Press.
 
Griffiths, T. L., Lieder, F., & Goodman, N. D. (2015). Rational use of cognitive resources: Levels of analysis between the computational and the algorithmic. *Topics in Cognitive Science, 7*(2), 217-229. https://doi.org/10.1111/tops.12142
 
Grossberg, S. (1987). Competitive learning: From interactive activation to adaptive resonance. *Cognitive Science, 11*(1), 23-63.
 
Gutzmann, D. (2021). Semantics vs. pragmatics. In D. Gutzmann, L. Matthewson, C. Meier, H. Rullmann, & T. E. Zimmermann (Eds.), *The Wiley Blackwell companion to semantics* (pp. 1-31). Wiley. https://doi.org/10.1002/9781118788516.sem049 **[Year unresolved: Crossref records the chapter and the volume as 2020 (online); the print volume is dated 2021. Pick one and use it for every Companion chapter cited.]**
 
Hofstadter, D. R. (1979). *Gödel, Escher, Bach: An eternal golden braid*. Basic Books.
 
Horn, L. R. (1972). *On the semantic properties of logical operators in English* [Unpublished doctoral dissertation]. University of California, Los Angeles.
 
Horn, L. R. (1984). Toward a new taxonomy for pragmatic inference: Q-based and R-based implicature. In D. Schiffrin (Ed.), *Meaning, form, and use in context: Linguistic applications* (pp. 11-42). Georgetown University Press.
 
Ippolito, M. (2010). Embedded implicatures? Remarks on the debate between globalist and localist theories. *Semantics and Pragmatics, 3*, Article 5, 1-15. https://doi.org/10.3765/sp.3.5
 
Jaszczolt, K. M. (2012). Semantics/pragmatics boundary disputes. In C. Maienborn, K. von Heusinger, & P. Portner (Eds.), *Semantics: An international handbook of natural language meaning* (Vol. 3, pp. 2333-2360). De Gruyter Mouton.
 
Katzir, R. (2007). Structurally-defined alternatives. *Linguistics and Philosophy, 30*(6), 669-690. https://doi.org/10.1007/s10988-008-9029-y
 
Kauffman, L. H. (2005). EigenForm. *Kybernetes, 34*(1/2), 129-150. https://doi.org/10.1108/03684920510575780
 
Keller, G. B., & Mrsic-Flogel, T. D. (2018). Predictive processing: A canonical cortical computation. *Neuron, 100*(2), 424-435. https://doi.org/10.1016/j.neuron.2018.10.003
 
Kennedy, C. (2007). Vagueness and grammar: The semantics of relative and absolute gradable adjectives. *Linguistics and Philosophy, 30*(1), 1-45. https://doi.org/10.1007/s10988-006-9008-0
 
Kogo, N., & Trengove, C. (2015). Is predictive coding theory articulated enough to be testable? *Frontiers in Computational Neuroscience, 9*, Article 111. https://doi.org/10.3389/fncom.2015.00111
 
Kratzer, A., & Shimoyama, J. (2002). Indeterminate pronouns: The view from Japanese. In Y. Otsu (Ed.), *Proceedings of the 3rd Tokyo Conference on Psycholinguistics* (pp. 1-25). Hituzi Syobo.
 
Lassiter, D., & Goodman, N. D. (2017). Adjectival vagueness in a Bayesian model of interpretation. *Synthese, 194*(10), 3801-3836. https://doi.org/10.1007/s11229-015-0786-1 **[Volume, issue, pages and DOI verified 2026-09-22 against Crossref. Still open: whether Xiang et al. (2022) build their LG model on this paper or on Lassiter & Goodman (2013, SALT 23) — that is a question about their paper, not about this entry.]**
 

 
Levinson, S. C. (2000). *Presumptive meanings: The theory of generalized conversational implicature*. MIT Press.
 
Lewis, A. G., & Bastiaansen, M. (2015). A predictive coding framework for rapid neural dynamics during sentence-level language comprehension. *Cortex, 68*, 155-168. https://doi.org/10.1016/j.cortex.2015.02.014
 
Lieder, F., & Griffiths, T. L. (2020). Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources. *Behavioral and Brain Sciences, 43*, Article e1. https://doi.org/10.1017/S0140525X1900061X
 
Lillicrap, T. P., Cownden, D., Tweed, D. B., & Akerman, C. J. (2016). Random synaptic feedback weights support error backpropagation for deep learning. *Nature Communications, 7*, Article 13276. https://doi.org/10.1038/ncomms13276
 
MacKay, D. J. C. (1998). Choice of basis for Laplace approximation. *Machine Learning, 33*(1), 77-86. https://doi.org/10.1023/A:1007558615313
 
Magri, G. (2011). Another argument for embedded scalar implicatures based on oddness in downward-entailing environments. *Semantics and Pragmatics, 4*, Article 6, 1-51. https://doi.org/10.3765/sp.4.6
 
Marr, D. (1982). *Vision: A computational investigation into the human representation and processing of visual information*. W. H. Freeman.
 
MICrONS Consortium. (2025). Functional connectomics spanning multiple areas of mouse visual cortex. *Nature, 640*, 435-447. https://doi.org/10.1038/s41586-025-08790-w
 
Millidge, B., Seth, A., & Buckley, C. L. (2021). *Predictive coding: A theoretical and experimental review*. arXiv. https://doi.org/10.48550/arXiv.2107.12979
 
Potts, C., Lassiter, D., Levy, R., & Frank, M. C. (2016). Embedded implicatures as pragmatic inferences under compositional lexical uncertainty. *Journal of Semantics, 33*(4), 755-802. https://doi.org/10.1093/jos/ffv012
 
Rao, R. P. N., & Ballard, D. H. (1999). Predictive coding in the visual cortex: A functional interpretation of some extra-classical receptive-field effects. *Nature Neuroscience, 2*(1), 79-87. https://doi.org/10.1038/4580
 
Ronai, E., & Xiang, M. (2024). What could have been said? Alternatives and variability in pragmatic inferences. *Journal of Memory and Language, 136*, 104507. https://doi.org/10.1016/j.jml.2024.104507
 
Rooth, M. (1985). *Association with focus* [Doctoral dissertation, University of Massachusetts Amherst].
 
Rooth, M. (1992). A theory of focus interpretation. *Natural Language Semantics, 1*(1), 75-116. https://doi.org/10.1007/BF02342617
 
Rosen, R. (1985). *Anticipatory systems: Philosophical, mathematical and methodological foundations*. Pergamon Press.
 
Russell, S., & Subramanian, D. (1995). Provably bounded-optimal agents. *Journal of Artificial Intelligence Research, 2*, 575-609. https://doi.org/10.1613/jair.133
 
Sauerland, U. (2004). Scalar implicatures in complex sentences. *Linguistics and Philosophy, 27*(3), 367-391. https://doi.org/10.1023/B:LING.0000023378.71748.db
 
Sauerland, U. (2012). The computation of scalar implicatures: Pragmatic, lexical or grammatical? *Language and Linguistics Compass, 6*(1), 36-49. https://doi.org/10.1002/lnc3.321
 
Schlegel, P., Yin, Y., Bates, A. S., Dorkenwald, S., Eichler, K., Brooks, P., Han, D. S., Gkantia, M., Dos Santos, M., Munnelly, E. J., Badalamente, G., Serrano Capdevila, L., Sane, V. A., Pleijzier, M. W., Tamimi, I. F. M., Dunne, C. R., Salgarella, I., Javier, A., Fang, S., … Jefferis, G. S. X. E. (2024). Whole-brain annotation and multi-connectome cell typing of *Drosophila*. *Nature, 634*, 139-152. https://doi.org/10.1038/s41586-024-07686-5
 
Sherman, S. M., & Guillery, R. W. (1998). On the actions that one nerve cell can have on another: Distinguishing "drivers" from "modulators". *Proceedings of the National Academy of Sciences, 95*(12), 7121-7126. https://doi.org/10.1073/pnas.95.12.7121
 
Sperber, D., & Wilson, D. (1995). *Relevance: Communication and cognition* (2nd ed.). Blackwell.
 
Spratling, M. W. (2013). Distinguishing theory from implementation in predictive coding accounts of brain function. *Behavioral and Brain Sciences, 36*(3), 231-232. https://doi.org/10.1017/S0140525X12002178
 
Strogatz, S. H. (1994). *Nonlinear dynamics and chaos: With applications to physics, biology, chemistry, and engineering*. Addison-Wesley.
 
Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society, s2-42*(1), 230-265. https://doi.org/10.1112/plms/s2-42.1.230
 
Walsh, K. S., McGovern, D. P., Clark, A., & O'Connell, R. G. (2020). Evaluating the neurophysiological evidence for predictive processing as a model of perception. *Annals of the New York Academy of Sciences, 1464*(1), 242-268. https://doi.org/10.1111/nyas.14321
 
Whittington, J. C. R., & Bogacz, R. (2017). An approximation of the error backpropagation algorithm in a predictive coding network with local Hebbian synaptic plasticity. *Neural Computation, 29*(5), 1229-1262. https://doi.org/10.1162/NECO_a_00949
 
Wolpert, D. H. (2008). Physical limits of inference. *Physica D: Nonlinear Phenomena, 237*(9), 1257-1281. https://doi.org/10.1016/j.physd.2008.03.040
 
Xiang, M., Kennedy, C., Xu, W., & Leffel, T. (2022). Pragmatic reasoning and semantic convention: A case study on gradable adjectives. *Semantics and Pragmatics, 15*(9). https://doi.org/10.3765/sp.15.9
 
**Dropped with this revision:** Cover & Thomas (2006), which supported the KL-versus-communicative-utility discussion cut from §2.3.
 
## Project materials consulted
 
Gu, S. (2026a). *Another way to wonky worlds? Generative models and prior precision in scalar inference via the Free Energy Principle* [Unpublished presentation slides]. University College London.
 
Gu, S. (2026b). *Scalar implicature as predictive coding (discrete state space)* [Unpublished Jupyter notebook].
