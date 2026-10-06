# Integrated dissertation outline

This document consolidates `background_sections.md` and `sections_3-6.md`. It incorporates the current decisions recorded in `revisions.md` but excludes revision history, internal task identifiers, and superseded drafting notes. The reference list at the end of this document is the paper's only bibliography (moved from `background_sections.md` on 2026-09-27).

## Indicative word allocation

| Part | Outline now | Share | Target |
|---|---:|---:|---:|
| Section 0. Introduction | 830 words | 2.5% | 490 words |
| Section 1. Scalar resolution and the limits of the existing division | 7,225 words | 21.4% | 4,270 words |
| Section 2. Predictive coding under the free-energy principle | 3,516 words | 10.4% | 2,080 words |
| Section 3. Proposed architecture | 4,844 words | 14.3% | 2,860 words |
| Section 4. Evaluation | 7,999 words | 23.6% | 4,730 words |
| Section 5. Conjectures regarding an additional level | 6,114 words | 18.1% | 3,610 words |
| Section 6. Limitations and conclusion | 3,308 words | 9.8% | 1,960 words |
| **Total** | **33,836 words** | **100%** | **20,000 words** |

*Outline metadata, not part of the paper. Re-derived on 2026-10-02 (`revision 2.md` §18.4; the method is that of §§17.54–17.55). "Outline now" counts this outline's own words per section, with headings and footnotes and without the reference list. "Target" applies each section's share to a total of 20,000 words, the working aim for the paper's length; it is 59 per cent of the outline's present length.*

---

# 0. Introduction: three questions and the level at which they are asked

- Scalar interpretation requires listeners to integrate lexical meaning, alternatives, assumptions about speakers, and prior world knowledge. It therefore provides a useful test case for theories of inference.
- Introduce the scale \(\langle\textit{some},\textit{all}\rangle\). Although *some* is semantically compatible with *all*, it is often interpreted as *some but not all*.
- Introduce Marr's distinction through RSA. RSA specifies the goal of recovering a posterior over states by inverting a speaker model, but it does not specify the resources, representations, or information available to individual units. Our proposed model makes claims at both the free-energy-normative and predictive-coding-style algorithmic levels, but not at the neural-circuit level.
- Call the reader's attention to the status of Marr's levels. It cannot be taken for granted that a computational goal can be well defined while agnostic of the algorithm that achieves it, or that an algorithmic specification can be well defined while agnostic of the implementation that realizes it. Marr's three levels are therefore at best a conjecture that works around the present bounds of observability. Since no better alternative is available, this paper adopts the three-level distinction.
- Clarify that an algorithmic-level result does not refute a computational-level theory. It identifies a pattern or question that the computational goal alone does not determine.
- Cite Marr (1982), Grice (1975), Goodman and Frank (2016), Chierchia et al. (2012), Spratling (2013), and Aitchison and Lengyel (2017).

This paper asks three questions about scalar resolution and answers them through one predictive-coding architecture. Scalar implicature is the main demonstration; the comparison with Xiang et al. (2022) provides a secondary test involving gradable adjectives.

1. **What computational constraint might scalar resolution obey?** The proposed answer is locality in Bogacz's (2017) two senses: a unit updates from its own afferents, and a synapse updates from the activities it connects. Locality is treated as a design constraint that generates architectural structure.
2. **Is scalar resolution a single feedforward pass?** A single feedforward pass is a sequence in which lexical, situational, and utility representations are computed successively. In our present architecture, scalar resolution is not one. The utterance clamps the lexical representation, after which the situation and utility states settle jointly as the unique maximizer of one objective (see §3.4; notebook text cell 3 of main.ipynb, hereafter nbtc 3, §§4, 8.1). Our present architecture therefore does not first settle a literal interpretation and then revise it pragmatically. This conclusion concerns our present architecture, not all possible architectures or human processing in general. The related question of how to draw the semantic–pragmatic boundary remains open because the lexical representation is supplied rather than inferred (see §3.3; nbtc 3 §4).
3. **Can patterns in scalar resolution arise as algorithmic-level peculiarities?** Our present architecture supports two qualified claims. First, scalar implicature can arise without explicit within-trial competition among alternatives. Second, our present architecture links extreme-favouring interpretations on complete scales to the even, width-sensitive coordinate of its utility basis (see §§3.5 and 4.2.5; main.ipynb appendix C, hereafter nb appdx. C, §8). An algorithmic account also settles questions about representation, processing time, and halting that a computational-level account leaves unspecified (see §6.4).

**Thesis.** This study proposes that the process of scalar resolution can be represented by a predictive coding network under the locality constraint and the free-energy objective, which then generates the structure of our present architecture; that in such an architecture scalar resolution is not a single feedforward pass but a joint settlement of the situation and utility states once the lexical state is clamped; and that scalar implicature and extreme-favouring posterior can arise from that settlement as an algorithmic-level peculiarity, without explicit within-trial competition among alternatives. The present architecture meets the locality constraint in inference, and in learning at one utility dimension; at the two dimensions it runs, the update of its one plastic parameter departs from it (§3.4). The departure is stated, not repaired. The implicature result is conditional on the stipulated grid half-width (§4.1.0).

The claims bear on what human scalar processing need not contain to produce an effect, what it would contain if it used this kind of algorithm, and what constraint it might obey. They do not establish what human processing actually contains.

## Core terminology

- **Scalar resolution** is the selection of a value on a scale.
- **Scalar implicature** is a pattern of scalar resolution in which the interpretation of *some* falls outside the region associated with *all* (see §4.1.2; nbtc 4, Part C).
- **Scalar strengthening** is a proposed mechanism for producing that implicature by shifting belief away from the stronger alternative.
- **Computational-level theories** specify a goal but do not determine the representations or resources used to achieve it.
- **Algorithmic-level theories** specify representations and a process operating under resource constraints.
- Under the adopted distinction, an **algorithmic-level peculiarity** is a pattern not entailed by the computational goal. The term also covers questions that the computational level leaves unspecified but an algorithm must settle.

## Roadmap

- **Sections 1 and 2** give the background. Section 1 sets out scalar resolution, the division between Bayesian pragmatic and grammatical accounts and its limits, and what the literature leaves open about alternatives and scales. Section 2 sets out predictive coding under the free-energy principle, from Bogacz's construction to the challenges it faces, and the paper's position on elicitation and stipulations.
- **Section 3** specifies the architecture and the design strategy that selects among its options.
- **Section 4** evaluates it on scalar implicature (§4.1) and on the scale classes of gradable adjectives, against Xiang et al. (2022) (§4.2).
- **Section 5** proposes further refinement of the model in addition to the presently implemented architecture. Every claim of the thesis holds of the present architecture. Two findings go beyond it: the update of its one plastic parameter departs from local plasticity at the two utility dimensions it runs (§3.4), and the minimum and maximum adjective classes behave asymmetrically in a way the architecture does not predict (§§4.2.1, 4.2.4, 4.2.6). These motivate an additional level that represents alternatives (§5.2) and four conjectures (§5.3). The conjectures are not part of the thesis. They are the proposal's positive heuristic in Lakatos's (1970) sense: suggestions for how the architecture is to be developed, each stated with what it rests on and what remains to be derived (§5.4).
- **Section 6** discusses further implications of this study, including how the scale-class comparison is to be read (§6.1), realizability and halting (§6.2), cost in the dynamics (§6.3), what the algorithm specifies (§6.4), its limitations (§6.5) and its predictions (§6.6), followed by the conclusion (§6.7).

---

# 1. Scalar resolution and the limits of the existing division

## 1.0 The explananda

- State what Section 1 reports. The object is scalar resolution, the selection of a value on a scale (§0). Four patterns of it are established or disputed in the literature:
  1. **The implicature of *some*.** *Some* is resolved outside the region of *all* (§1.1), and the resolution depends on the listener's prior less than a Bayesian baseline predicts (§1.3.1).
  2. **Endpoint-oriented thresholds.** The thresholds of absolute gradable adjectives lie at or near an endpoint of their scale, and such adjectives are interpreted towards it (§§1.7.3–1.7.4).
  3. **Degrees that neither antonym is true of.** Whether a pair of antonymous absolute adjectives divides its scale without remainder is disputed (§1.7.3).
  4. **The unlexicalized O corner.** Of the four corners of the square of opposition, *not all* has no single word (§1.7.2).
- The first two patterns are evaluated in §4.1 and §4.2. The third arises in §4.2's data and, with the fourth, is the subject of conjectures in §5.
- Define the explananda as graded. The evaluations ask where on the scale a belief settles and whether it has moved, not whether a reading is present or absent (see §§4.1.2 and 4.2.0).
- The rest of Section 1 reports what the literature holds about what computes these patterns: the probabilistic account and its liabilities (§§1.2–1.3), the grammatical account (§1.4), the classification that divides the two (§1.5), the alternatives both use (§1.6), the scales over which the patterns are stated (§1.7), and the status of a statement that is not false (§1.8).

## 1.1 Scalar implicature

- The inference from *some \(P\)* to *not all \(P\)* is systematic but defeasible (Levinson, 2000, pp. 16, 42): it can be cancelled explicitly, by a rider, or implicitly, by the context (Geurts, 2010, p. 19, after Grice). It should not be encoded as the invariant truth-conditional meaning of *some*.
- Contrast the prejacent meaning, \(\exists x\,P(x)\), with the strengthened interpretation, \(\exists x\,P(x)\wedge\neg\forall x\,P(x)\).
- Present the Gricean account: if an informed speaker could truthfully have uttered *all* but chose *some*, the listener may infer that *all* is not assertable (Grice, 1975, pp. 45–46, for the maxim of Quantity; Katzir, 2007, p. 672, for the derivation with *some*).
- Distinguish the two inferences this account yields. The reasoning by itself gives the weak, or primary, inference that the speaker does not believe that all, which is compatible with the speaker's ignorance. The strong, or secondary, inference that the speaker believes that not all needs a further step, the epistemic step, which the maxims do not supply (Sauerland, 2004, pp. 383, 388; Chierchia et al., 2012, p. 2300). Grammatical accounts derive the strong inference by exhaustification and not by reasoning about the speaker (Chierchia et al., 2012, pp. 2297, 2300; §1.4).
- Report how the two differ in behaviour. The Gricean reasoning yields ignorance implicatures throughout, that the speaker is not sure of an alternative, as with each disjunct of *p or q* (Chierchia, 2017, pp. 246–248). To reach the scalar implicature the speaker must be assumed opinionated, and the assumption has to single out the scalar alternatives: applied to the disjuncts it yields a contradiction (p. 249). A scalar implicature can still be drawn where the maxim of quantity is plainly suspended, as from a quiz host who knows the answer, and an ignorance implicature cannot (Fox, 2014, as reported by Chierchia, 2017, p. 250). A scalar implicature is also cancelled more easily than an ignorance implicature (p. 253). On the grammatical view the ignorance implicature is either left to Gricean reasoning or obtained by exhaustifying over what the speaker believes, and the two can coexist (p. 257).
- How the paper tests for the implicature, and for strengthening as a mechanism that would produce it, is stated in §4.1.2 (nbtc 4, Parts C and D).
- Address the lexical alternative, on which *some* is ambiguous and means *some but not all* on one of its readings. Gazdar argued that multiplying lexical ambiguities misses a generalization (as reported by Chierchia et al., 2012, p. 2309), and where a pragmatic account covers the same facts it is preferred, since it derives from general principles what a lexical account stipulates (Geurts, 2010, p. 16, on Grice's Modified Occam's Razor). An account has in any case to preserve the weak meaning, for cancellation, and to determine where enrichment applies, for embedded readings (§1.4).

## 1.2 RSA as a computational-level theory

- RSA formalizes pragmatic interpretation as Bayesian inversion of a speaker model (Goodman & Frank, 2016, pp. 819–820; the utterance cost is a refinement of the speaker's utility, their Box 1, p. 822):
  - \(L_0(s\mid u)\propto \llbracket u\rrbracket(s)P(s)\).
  - \(S_1(u\mid s)\propto \exp\{\alpha_{\mathrm{rsa}}[\log L_0(s\mid u)-C(u)]\}\).
  - \(L_1(s\mid u)\propto S_1(u\mid s)P(s)\).
- Use \(\alpha_{\mathrm{rsa}}\) for speaker optimality and reserve \(\alpha\) for the concentration of the \(\mathrm{Beta}(\alpha,1)\) prior used later.
- Alternatives enter through the normalization of \(S_1\). The listener's posterior therefore depends on utterances that were not observed. Our present architecture removes this within-trial dependency: no term in its objective refers to an unobserved utterance (see §5.2.1; nb appdx. B, *Alternative spaces*).
- Scalar implicature arises because a cooperative speaker in an all-state has a more informative expression available than *some*. Hearing *some* consequently reduces the posterior probability of that state (Goodman & Frank, 2016, pp. 820–821, for the reasoning in a reference game, and pp. 823–824 for *some*).
- Treat RSA as a substantive baseline rather than a straw theory. It has captured pragmatic effects in reference games (Frank & Goodman, 2012) and in implicature tasks that vary what the speaker knows (Goodman & Stuhlmüller, 2013, as reported by Goodman & Frank, 2016, pp. 823–824).
- An independently elicited prior makes an empirical prediction. Flattening the prior after observing the result would describe the data without explaining when or why such flattening occurs.

## 1.3 Prior-based strengthening and its liabilities

### 1.3.1 Prior insensitivity

- A strongly concentrated prior can dominate the pragmatic listener because weak *some* removes only the zero-state and competition with *all* targets only the all-state.
- Degen et al. (2015) found that independently elicited priors affected interpretation less than standard RSA predicted. Even high-prior items retained low posterior probability for the all-state after *some*. Filler conditions indicate that participants did not simply ignore world knowledge.
- The finding is tied to Degen et al.'s task and to the baseline they tested. Wonky-world RSA (§1.3.2) is the authors' own response to the mismatch: it lets the listener infer that the elicited prior may not apply. The mismatch therefore bears on the baseline taken together with the assumption that the elicited prior is the prior used in interpretation (cf. §2.5). In our present architecture, retaining a not-all majority under a concentrated prior requires a minimum lexical strength, and that minimum rises with prior concentration (see §4.1.5; nbtc 6).

### 1.3.2 Wonky-world RSA and the inverse comparison

- Wonky-world RSA introduces a latent variable \(w\). Under the ordinary setting, \(P(s\mid w)\) is the elicited prior; under the wonky setting, it is a uniform fallback. The listener becomes
  \[
  L_1(s,w\mid u)\propto S_1(u\mid s,w)P(s\mid w)P(w).
  \]
- The elicited prior is collected one response per participant. After a one-sentence scenario (fifteen marbles thrown into a pool, say), each participant judges on a slider from 0 to 15 how many of the objects showed the effect. Each item's 12 to 29 judgements are pooled and smoothed into a distribution over the sixteen counts, which serves as the ordinary prior. The speaker's optimality \(\lambda\) and the prior probability of wonkiness \(P(w)\) are fitted to the comprehension data by mean squared error (Degen et al., 2015).
- The authors' public repository holds a second elicitation of the same 90 items, which the paper does not report. Participants gave a lowest count, a highest count, a best guess and a confidence rating, and the prior built from the best guesses alone, smoothed in the same way, is again pooled from one response per participant (Degen, 2019). Our computation from the repository's files: the two priors nearly agree on the expected count, 10.21 against 10.07 on average, with a median difference per item of 0.91 of 15. They disagree on the all-state: its probability exceeds one half in 35 items under the slider task and in 16 under the four-step task, with medians 0.352 and 0.189. The elicited prior thus varies with the task that elicits it (see §2.5), and most at the all-state, the state the implicature of *some* concerns.
- Wonky-world RSA makes the prior defeasible against the utterance. Our present architecture makes the lexical entry defeasible against the prior through finite lexical strength \(\Lambda\) (see §3.2; nbtc 3 §4).
- With the utility level disconnected from the situation level, and the situation level keeping no prior of its own, the settled field of our present architecture is a literal listener whose read-out is the world prior softened by the lexical entry, normalized. As \(\Lambda\to\infty\), the softening becomes exclusion, and the read-out becomes RSA's literal listener (see §3.2; nbtc 4, Parts B and C). Letting \(\Lambda\to\infty\) alone recovers the hard exclusion but not the literal listener, since the situation level's own prior still tempers the field. At finite \(\Lambda\), however, no RSA parameter directly parallels the override law of our present architecture: the lexical strength needed to resist the prior grows approximately linearly with prior concentration at a rate set by predicate granularity (see §4.1.5; nbtc 6, Eq. (41)).
- The utility level of our present architecture reads a linear projection of the same softened log quantity that RSA's speaker model reads (see §3.3; nb appdx. D §5). This is only a projection, not an equivalence. The projection discards the constant component that contains \(L_0\)'s normalizer, whereas RSA's informativity depends on that normalizer.

### 1.3.3 Anti-exhaustivity

- Under a sufficiently skewed prior, baseline RSA can predict anti-exhaustivity: a pragmatic listener more confident in the state that the exhaustive reading excludes than the prior warrants (Cremers et al., 2023). This differs from the problem in Degen et al.'s (2015) data, where the baseline left the all-state too probable after *some* without raising it (Cremers et al., 2023). Cremers et al. tested exhaustivity with a conjunctive alternative (*the sandwich* against *the sandwich and the soup*), not with *some* against *all*. They found no anti-exhaustivity effect, although message choice was sensitive to priors, and the best-fitting models were those with an encapsulated exhaustivity mechanism.
- This result does not by itself establish a covert grammatical operator, but it provides an independent reason to question whether strengthening should be computed directly from the listener's current prior.
- A parallel direction appears in the normalized read-out of our present architecture (see §4.1.4; nbtc 4b). The mechanisms differ: tempering produces the direction here, whereas the prior acts through the speaker model in RSA.

## 1.4 Grammatical exhaustification and embedded readings

### 1.4.1 What "grammatical" names: the operator and its insertion sites

- Grammatical accounts represent scalar alternatives compositionally and allow a covert exhaustivity operator, \(\mathsf{Exh}\), to occur at different syntactic or semantic positions.
- Define what "grammatical" names, following Chierchia et al. (2012). Scalar implicatures are derived "within grammar and not by a theory of language use" (p. 2297): the semantics–pragmatics divide is lined up with the divide between compositional and postcompositional processes, and a compositional process applies automatically, "blind to external considerations" such as speaker intentions and contextual knowledge (p. 2298). Three points follow from the chapter:
  1. **The mechanism** is a covert exhaustivity operator, which the chapter writes O, "akin to *only*". Given a sentence \(S\) and a set of alternatives ALT, \(O_{\mathrm{ALT}}(S)\) conjoins \(S\) with the negation of every member of ALT that \(S\) does not entail (their (15), p. 2304). The chapter gives this definition first. Where alternatives are symmetric, as the disjuncts of *p or q* are, negating every non-entailed alternative yields a contradiction, and the chapter redefines O to negate only the innocently excludable alternatives: those in every maximal set of alternatives that can be denied consistently with \(S\) (their (53), pp. 2314–2315). Where the first definition gives a consistent result, the two coincide (p. 2315). Because O is part of logical form, it can occur at embedded sites.
  2. **Blind, but not independent of context.** "Sentence meaning is blind to context, but not independent of it" (p. 2298): variables in a logical form, such as a quantificational domain, take their values from context by a postcompositional process. The alternatives are generated by grammatical principles and, in the most typical cases, lexically constrained by Horn scales (pp. 2299, 2301).[^contextblind]
  3. **Encapsulation.** The notion of informativity that scalar-implicature computation uses is logical entailment, "rather than entailment given contextual knowledge", so the module that computes it is encapsulated from contextual knowledge (pp. 2319–2321, citing Fox & Hackl, 2006, and Magri, 2009).
- For a prejacent \(p\) and alternatives \(Alt(p)\), \(\mathsf{Exh}(p)\) asserts \(p\) and negates relevant excludable alternatives. Applied to *some*, it produces the strengthened truth conditions by excluding *all*.
- Because \(\mathsf{Exh}\) is an LF operator, global and embedded insertion sites may yield different truth conditions. Candidate sites are compared, and interpretations that add information are generally preferred; weakening may be licensed when coherence requires it (Chierchia, 2017, p. 259, his parsing condition (34)).
- A conditional illustrates the contrast. Exhaustification in the consequent may strengthen the whole conditional, whereas exhaustification in a downward-entailing antecedent may weaken it. Context can nevertheless force a locally exhaustified interpretation when the unexhaustified interpretation is contradictory (Chierchia, 2017, pp. 258–259; Chierchia et al., 2012, pp. 2306–2307).[^local]
- The property relevant to this paper is distinct from locality: exhaustification applies at logical form and does not depend on the listener's current probabilistic beliefs about the world.

### 1.4.2 Where world knowledge enters

- Pose the question this raises. Grammatical accounts present the computation as blind to, and encapsulated from, contextual knowledge; if the process avoids reference to a prior, what identifies an interpretation that "adds information", and what identifies "coherence"? The chapter supplies an answer to each:
  1. "Adds information" is logical strength. The chapter's candidate principle for choosing among parses is the Strongest Meaning Hypothesis (their (85), p. 2327, after Dalrymple et al., 1998): a sentence without an occurrence of O is preferred to the sentence with it if it is logically stronger. Logical strength needs a set of worlds and no measure over them.
  2. That principle does not decide every case. In upward-entailing contexts it expresses no preference between matrix and embedded insertion sites, and "more general considerations (such as, for instance, the plausibility of a given reading) might create a preference" (p. 2327). Plausibility is world knowledge.
  3. "Coherence" is non-contradiction. Because O applies blindly, its output can contradict what the context establishes, and the chapter takes the resulting oddness as evidence for the view (their (62), pp. 2319–2321). The contradiction is detected against the context, after O has applied.
- State the position. The claim of blindness is accurate as a claim about the operator: O computes over logical entailment and consults no measure and no contextual knowledge. It does not hold of the process of interpretation as a whole, on the chapter's own account: contextual variables take their values from context, contradiction is judged against the context, and plausibility decides where logical strength does not. World knowledge therefore enters grammatical accounts too, at the points where readings are chosen and judged rather than where they are generated.

### 1.4.3 The context set and the Bayesian prior

- Relate the context set to a Bayesian prior. The context set by which Stalnaker (1978/1999, p. 84) represents the common ground is not a priori. To check that a proposition \(x\) is presupposed, that is, that every world in the context set is an \(x\)-world, the identity of \(x\), its content, must be resolved against prior knowledge. That being said, that context must be resolved against some prior does not equate the context set with the Bayesian prior.
  - A context set is a set of worlds, \(C\subseteq W\). A Bayesian prior is a probability measure \(P\) on (a \(\sigma\)-algebra over) \(W\). They are different kinds of object, so by definition neither is an instance of the other.
  - They are related by a many-to-one map. Every prior determines a set, its support (in a finite \(W\), the worlds with \(P(w)>0\)). A set determines only the family of priors supported on it, not one of them. The context set is thus the support-level coarsening of a prior, and a prior is a refinement of a context set by a measure. A uniform prior over \(C\) is one refinement among many, which the context set does not choose.
  - On a finite \(W\), update commutes with the map. Stalnakerian update intersects: \(C\mapsto C\cap[\![p]\!]\). Bayesian conditioning gives \(P(\cdot\mid[\![p]\!])\), whose support is \(\operatorname{supp}P\cap[\![p]\!]\) whenever \(P([\![p]\!])>0\). Context-set update is the support of Bayesian conditioning. The two part where \(P([\![p]\!])=0\), that is, where \([\![p]\!]\) lies in the kernel the two share when \(C=\operatorname{supp}P\) (defined below): conditioning is undefined, while updating the context set with \(p\) empties it, which is where contradiction lives. Presupposition failure is different: \(p\) is presupposed when \(C\subseteq[\![p]\!]\), and the presupposition fails when that inclusion fails while worlds remain in \(C\).
  - What the measure supplies beyond the set is grading. A context set ranks no world above another in it, so it cannot by itself supply the plausibility that Chierchia et al. (2012, p. 2327) appeal to where logical strength does not decide (§1.4.2). A probability measure is one way to supply a grading; an ordering of worlds that assigns no probabilities is another, as with Kratzer's (1981, pp. 47–48) ordering source or Spohn's (1988, p. 115) ordinal conditional functions. Ranking readings by plausibility needs, in addition, a rule that lifts a grading of worlds to a ranking of readings. The discussion therefore bears on the position of §1.4.2: plausibility needs more than a context set, though not necessarily a measure.
  - Literature that joins the two: RSA's literal listener, \(L_0(s\mid u)\propto[\![u]\!](s)\,P(s)\) (§1.2), is exactly an intersection with a truth set followed by a measure (Goodman & Frank, 2016); probabilistic treatments of context add probabilistic structure to the common ground: Yalcin (2012, pp. 131, 135–136) represents a conversational state by sets of probability spaces, where the elementary picture has a set of propositions.
  - The context set and the Bayesian prior share the same kernel. The kernel of a homomorphism is the part of its domain that it sends to zero, and both objects act as homomorphisms on propositions, the subsets of \(W\). The context set acts by restriction, \(h_C(A)=A\cap C\), a homomorphism of Boolean algebras from the propositions of \(W\) onto those of \(C\), and \(h_C\) is Stalnakerian update itself. Its kernel is the propositions it sends to \(\varnothing\), those incompatible with \(C\): the subsets of \(W\setminus C\), an ideal generated by \(W\setminus C\). A probability measure is not itself a Boolean homomorphism, but the propositions it sends to zero, those with \(P(A)=0\), form an ideal, which is the kernel of the quotient homomorphism onto the measure algebra of \(P\) (Givant & Halmos, 2009, pp. 153, 178, 291–292). On a finite \(W\) that homomorphism is restriction to the support, \(h_{\operatorname{supp}P}\), so its kernel is generated by the worlds \(P\) assigns probability zero. When the context set is the support of the prior, \(C=\operatorname{supp}P\), the two kernels are one ideal.[^linear] The context set and the prior then exclude the same propositions and differ only on the worlds they admit, which the prior grades and the context set does not. On a continuous space the null ideal need not be generated by a single set of worlds: under a uniform density on \([0,1]\) every world is null but \([0,1]\) is not. The comparison is therefore stated for a finite \(W\).

### 1.4.4 The empirical record on embedded readings

- Review the mixed empirical record. Hurford-type disjunctions and contextually supported conditionals support subsentential exhaustification. Geurts and Pouscoulous (2009), Clifton and Dube (2010), Chemla and Spector (2011), Ippolito (2010), and Magri (2011) reach different conclusions depending on task and construction. The literature has not converged on a unique semantic or pragmatic assignment.
- Local readings do not uniquely establish a covert grammatical operator. Lexical-uncertainty RSA can derive embedded implicatures pragmatically by representing uncertainty about lexical meanings.

[^local]: In the grammatical literature, *local* describes exhaustification applied at an embedded constituent rather than at the root of the sentence, as in "local implicatures" (Chierchia et al., 2012, p. 2310). This sense differs from the locality argued for in this paper, which is Bogacz's (2017): a unit's update uses only quantities available at that unit, and a synapse's update uses only the activities it connects (see §2.2). It also differs from locality in Chomskian syntax, where the term names constraints on how far a syntactic dependency may reach (e.g. Rizzi, 2001, p. 89). One might nonetheless find a similar conceptual motivation behind Chomskian locality and the locality in question; this paper notes the resemblance and reserves its position on it (see §2.3 for the literatures in which a locality condition bounds computation).

[^contextblind]: By this definition of context-blindness, \(\mu_u\), the terminating prior of the utility state in our present architecture, is also context-blind: it is a fixed value that no speaker intention or contextual knowledge sets (see §3.3; nbtc 3 §3, item 5). Our present architecture therefore need not commit itself on whether the true process it represents is compositional or post-compositional. Moreover, the resolution of O's output against the context is analogous to the feedback path between the lexical and situation levels, where the lexical entry meets the world prior in one residual (see §3.2; nbtc 3 §4; nb appdx. D §5). This returns us to the question whether the three properties above suffice to identify grammar.

[^linear]: The same holds in linear algebra. On the real-valued functions on a finite \(W\), read the context set as multiplication by its indicator, \(f\mapsto\mathbf 1_C f\), and the prior as multiplication by its mass function, \(f\mapsto Pf\). Both maps are linear. The kernel of the first is the functions that vanish on \(C\); the kernel of the second is the functions that vanish wherever \(P>0\). When \(C=\operatorname{supp}P\), both kernels are the subspace of functions supported on \(W\setminus C\).

## 1.5 The demarcation problem

### 1.5.1 The classification, and the tension between the two accounts

- Debates about scalar implicature commonly assume that a pattern belongs either to semantics or pragmatics and that evidence can determine the assignment.
- Three criteria are often combined: truth-conditionality, conventionality, and contextual constancy. They cross-cut. Literal content and conversational implicature receive relatively stable classifications, but indexicals, pragmatic enrichment, and expressive content do not (Gutzmann, 2021; Jaszczolt, 2012).
- Scalar implicature occupies the contested region. Cancellability and conversational derivation support a pragmatic classification, whereas truth-conditional effects under embedding have been used to support a semantic classification. Pragmatic, lexical, and grammatical analyses therefore remain live options (Sauerland, 2012).
- State the tension between grammatical accounts and standard RSA point by point, as the concrete instance of the dispute (cf. §§1.2 and 1.4):

  | | Standard RSA | Grammatical accounts |
  |---|---|---|
  | Locus | After composition: recursive reasoning over whole-utterance alternatives (Goodman & Frank, 2016) | Inside composition: the operator O at logical form (Chierchia et al., 2012) |
  | Embedding | No embedded implicature without added machinery, such as lexical uncertainty (Potts et al., 2016; Bergen et al., 2016) | Embedded implicature is available wherever O can be inserted; which insertion site is chosen is decided as §1.4 describes |
  | Alternatives | A set the modeller stipulates | Structurally generated (Katzir, 2007) |
  | World knowledge | A measure, the prior \(P(s)\), entering \(L_0\) and \(L_1\) (§1.2); its support plays the part of a context set | O consults none. Coherence consults the context set, a set; plausibility, where logical strength does not decide, needs a grading, which the context set alone does not supply (§1.4) |
  | What the implicature does to the kernel | Leaves it unchanged: the implicature lowers the all-state's probability but never to zero, so no world is excluded that the literal listener admits | Enlarges it: O(*some*) is false at the all-worlds, so updating the context set with it excludes them |
  | Output | A graded posterior: a measure | A reading per insertion site: a set of worlds, which updates the context set by intersection |

### 1.5.2 The tension read through the kernel, and what the classification leaves open

- Derive the kernel row from §1.2's equations, for \(0<\alpha_{\mathrm{rsa}}<\infty\), finite costs, and \(P([\![u]\!])>0\), so that \(L_0(\cdot\mid u)\) is defined. Wherever \(L_0(s\mid u)>0\), \(\log L_0\) is finite, so for finite \(\alpha_{\mathrm{rsa}}\) and finite cost \(S_1(u\mid s)>0\), and hence \(L_1(s\mid u)>0\) wherever \(P(s)>0\); wherever \(L_0(s\mid u)=0\), \(S_1(u\mid s)=0\) and \(L_1(s\mid u)=0\). So \(L_1(\cdot\mid u)\) and \(L_0(\cdot\mid u)\) share a kernel, and standard RSA's scalar implicature is a regrading within it, approaching exclusion only in the limit \(\alpha_{\mathrm{rsa}}\to\infty\), and there only where *all* is the speaker's optimal utterance at the all-state, given the costs. Exhaustification changes the truth set itself, \([\![O(\textit{some})]\!]=[\![\textit{some}]\!]\setminus[\![\textit{all}]\!]\), so its implicature is a change of kernel.
- Read the tension through §1.4.3's comparison of a context set with a Bayesian prior:
  1. The tension over world knowledge is narrower than "prior-dependent versus prior-blind". When the context set is the support of RSA's prior, the two accounts exclude the same worlds before the utterance, since the context set and the prior share the same kernel. They differ in what they do beyond the kernel: RSA grades the admitted worlds, and the grammatical account does not.
  2. The two accounts implement scalar implicature at different levels of the same object: the grammatical account as a change of kernel, RSA as a regrading that leaves the kernel as it was. That is the precise sense of the contrast between discrete readings and a graded posterior.
  3. At the one point where the grammatical account needs grading, plausibility, it needs something the context set alone does not supply. RSA's measure is one grading that would serve, and the chapter does not say which kind it appeals to. The tension is therefore not symmetric at that point: the grammatical account appeals to a grading, and RSA already represents one.
- Note attempts to combine the two, so the tension is not read as an either–or choice: grammatically generated readings as the hypothesis space of a probabilistic choice (Franke & Bergen, 2020); RSA over exhaustified meanings (Champollion et al., 2019). Both combine readings generated at the level of sets with a measure over them. The comparison above describes what each account does; it does not decide between them.
- This paper does not decide which classification is correct. It isolates what the classification leaves open. Assigning a pattern to semantics or to pragmatics classifies kinds of content and states that a pragmatic value depends on a semantic one, as RSA's \(L_1\) depends on \(L_0\) through \(S_1\). The classification does not by itself determine the processing architecture: in particular, it does not determine whether that dependency is computed in successive stages.
- Our present architecture is one recurrent implementation of downstream interpretation, which it does not stage (see §3.4; nbtc 3 §8). Its recurrence cannot by itself adjudicate the classification. Moreover, because the lexical entry is clamped before recurrent inference begins, the full semantic–pragmatic question cannot be resolved until the lexical level is itself inferred.

## 1.6 The source and bounds of alternatives

- Suppose scalar resolution involves an alternatives set. Pose four questions, and the main proposals on each:
  1. **Does the set have a minimum and a maximum cardinality?** Minimum: the prejacent and at least one stronger alternative, otherwise nothing is excluded; this is definitional for Horn (1972) and Gazdar (1979). No proposal known to this paper sets a numeric maximum. Katzir (2007) bounds the set by structural complexity: an alternative is obtained from the prejacent by a finite series of deletions, contractions, and replacements of constituents with constituents of the same category from the substitution source ((19)–(20), p. 678). With the lexicon as the source (his first version, (18)), no alternative is more complex than the prejacent, and the set is finite for a finite lexicon. The final version adds the prejacent's own subtrees to the source ((41), p. 685), which admits an alternative "even though it is strictly more complex" than the prejacent (p. 685); the definition then no longer bounds an alternative by the prejacent's size. The symmetry problem forces some restriction (Fox & Katzir, 2011; Breheny et al., 2018). The problem is that, if every stronger sentence counts as an alternative, each stronger alternative has a symmetric partner that licenses the opposite inference: for *some*, both *all* and *some but not all*. Given the utterance the two cannot both be false, so a hearer could infer only that the speaker is ignorant of both, whereas the attested inference is *not all*; *some but not all* has therefore to be kept out of the set (Katzir, 2007, pp. 672–674). Evidence that numerals compete with *some* (Degen & Tanenhaus, 2015) shows sets larger than a two-member scale. In RSA the set is fixed by the modeller (Goodman & Frank, 2016).
  2. **Does the set contain every lexical entry on the given scale?** On lexical-scale accounts every scale-mate is an alternative (Horn, 1972). Scalar diversity (van Tiel et al., 2016) shows that implicature rates differ across scales. The difference need not come from which alternatives a set contains: differences in accessibility, relevance, cost or lexical semantics could produce it under one membership rule, and van Tiel et al. relate it to properties of the scales, such as whether the stronger term is bounded and how distant the two terms are in meaning. On Katzir's (2007) account the answer is no, in the other direction: replacement admits any constituent of the same category from the substitution source, so the candidate set is broader than a Horn scale, and only the stronger, weakly assertable alternatives count when the set is used (his conversational principle (21), p. 679).
  3. **If not, by what process are the members selected?** Alternative sets depend on context rather than on the uttered expression alone (Rooth, 1985, 1992; Kratzer & Shimoyama, 2002). Candidate sets are structurally constrained rather than arbitrary, and competition resolves among candidates instead of generating them (Katzir, 2007; Fox & Spector, 2018): structural complexity generates the candidates, which strength and assertability filter when the set is used. Relevance restricts them further (Fox & Katzir, 2011). Alternative accessibility behaves like an exposure-sensitive quantity, whereas contextual relevance governs inference rates (Ronai & Xiang, 2024).
  4. **Computing the set takes effort: what motivates a system to compute it?** Cooperation (Grice, 1975); speaker and hearer economy (Horn, 1984); defaults that spare recomputation (Levinson, 2000): a generalized implicature is one that an utterance carries unless unusual contextual assumptions defeat it (p. 16), and a scalar one is drawn over a contrast set of salient alternates, such as ⟨*all*, *some*⟩ (p. 36), so the default is keyed to an alternative set and is defeasible (p. 42); an effort-and-effect trade-off, under which enrichment is derived only when relevant (Sperber & Wilson, 1995); the processing cost measured for scalar implicature (Bott & Noveck, 2004). Whether a system can infer the cost of its own computation is taken up in §6.3.

## 1.7 Scales: definition, structure, thresholds, and extreme-favouring interpretation

### 1.7.1 What a scale is

- Pose two questions about how a scale is formally defined. First, what kind of object is a scale, and what makes a scale one identifiable scale? Second, what makes a lexical item belong to a given, uniquely identifiable scale? Survey the answers by the category each proposal assigns. The categories answer different questions (how alternatives are generated, how expressions are ordered, how degrees are structured, which operations a measurement supports), so they are largely compatible rather than competing answers to one question:

  | Category | Proposal | Identity and membership on that proposal |
  |---|---|---|
  | A set of alternatives, no order needed | Katzir (2007) | No scale as a primitive. Alternatives are generated structurally, so membership is derivability, not scale identity. |
  | A linear order of expressions (an ordered *n*-tuple) | Horn (1972); Gazdar (1979) | Ordered by asymmetric entailment. Membership conditions include belonging to the same semantic field and, for Matsumoto (1995), sharing the direction of scalarity: all positively or all negatively scalar (as quoted by Katzir, 2007, p. 676); see also Levinson (2000). |
  | A partial order of expressions or values | Hirschberg (1985, p. 125) | Any partially ordered set can license a scalar inference; order-theoretic terms from Davey and Priestley (2002). |
  | A Boolean structure of propositions | The entailment view underlying both of the above | Entailment is the order of the Boolean algebra of propositions; a scale is a chain within it. |
  | A set of degrees with an order and a dimension, isomorphic to a real interval | Kennedy and McNally (2005, pp. 351, 354); Kennedy (2007) | A scale is a triple of a set of degrees, an ordering relation, and a dimension, and scales can differ in any of the three: *tall* and *short* share degrees and dimension and differ in ordering. By whether the degrees have a minimum and a maximum, scales are totally open, lower closed, upper closed, or totally closed, represented as (0, 1), [0, 1), (0, 1] and [0, 1]. Membership is lexical: the entry of a gradable adjective specifies its scale. |
  | A measurement scale (ordinal, interval, ratio) | Sassoon (2010); R. van Rooij (2011) | The operations a scale supports are fixed by its measurement type. Interval and ratio measurement are represented in the reals, but do not require the degrees themselves to form an ordered field. |

- Keep two distinctions. A scale of expressions (Horn) and a scale of values (degrees, proportions) are different objects: scalar implicature is usually stated over the first, threshold semantics over the second. For quantifiers over a finite domain of \(n\) individuals, the values of the proportion scale are the rationals \(k/n\), a finite set, so a dense scale is an idealization.

### 1.7.2 The square of opposition and its unlexicalized corner

- The square of opposition is in essence a pair of scales, ⟨*all*, *some*⟩ and ⟨*none*, *not all*⟩, with the strong members at its A and E corners and the weak ones at I and O (Levinson, 2000, p. 65; his *none* is the *no* of this paper's inventory). Two statements are *contraries* if they cannot both be true and can both be false, and *contradictories* if they can neither both be true nor both be false (pp. 64–65). *All* and *none* are contraries; *all* and *not all* are contradictories, as are *none* and *some* (pp. 65–66). The modals and the connectives map onto the same square (pp. 66–67).
- The O corner, *not all*, is not lexicalized as one word, in the quantifiers or in the other categories that have such a square (Horn, 1972, as reported by Katzir & Singh, 2013; Levinson, 2000, p. 69, reporting Horn, 1989). English has no *nall*, *nand* or *noth* beside *none*, *nor* and *neither*.
- For Horn the O corner need not be lexicalized because *some* implicates it. By the same reasoning *some* need not be lexicalized if the O corner is, and the tie is broken by counting negations: of two inventories that cover the same ground, the one with fewer negations is lexicalized (Katzir & Singh, 2013). Levinson (2000, p. 70) gives the account in two steps: what a generalized implicature conveys is not lexicalized, and of two terms that carry the same load the positive one is taken as basic, negation being the more complex.

### 1.7.3 Degree semantics: standards, classes and antonym pairs

- In degree semantics, a gradable predicate relates a degree to a threshold. Maximum-standard absolute adjectives have closed scales and conventional endpoint standards; relative adjectives have open scales and context-dependent thresholds (Kennedy, 2007). A maximum-standard adjective is true of what has the maximal degree of its property, and a minimum-standard adjective of what has a non-zero degree of it (Kennedy & McNally, 2005, p. 356; Xiang et al., 2022, §1.1).
- Whether a pair of antonymous absolute adjectives divides its scale without remainder is disputed: in the terms of §1.7.2, whether the pair are contradictories or contraries. Rotstein and Winter (2004, pp. 259, 265, 280) propose that a pair of a total and a partial adjective, such as *dry* and *wet*, is complementary only by default. The total adjective's standard is fixed at the lower bound of the partial adjective's scale, the partial adjective's standard can lie anywhere on that scale, and in some contexts an object is neither: a moist towel may be deemed neither wet nor dry. Kennedy and McNally (2005, p. 359) hold the opposite for such pairs: *the door is not open* entails *the door is closed*.

### 1.7.4 Xiang et al. (2022): materials, models and findings

- Xiang et al. (2022) test two Bayesian pragmatic models of the RSA family against judgements of gradable adjectives. In LG (Lassiter & Goodman, 2017) the threshold is a free variable that the pragmatic listener infers jointly with the degree, from a uniform prior over thresholds. In QF (Qing & Franke, 2014, as implemented by Xiang et al.) the threshold distribution is derived from its expected communicative success, as a convention a community settles on, and the listener reasons about a speaker who already knows that distribution. Both take an elicited prior as the listener's prior, and both carry a rationality parameter \(\lambda\) and an utterance cost (their §1.2.2).
- The materials are 48 sets of five images, 24 of artefacts and 24 of geometric shapes; within a set the images differ in the degree to which they show one property (their §2.1.1). Each set is paired with two antonymous adjectives, which gives 96 items. For each image type the adjectives are six maximum-standard, six minimum-standard and nine relative, in twelve antonym pairs (their §2.2.1). Positions are numbered in each adjective's own orientation, from the least degree of its property to the greatest, so an antonym pair orders one image set in opposite directions (their §2.1.2).
- Three experiments use these materials. Experiment 1 elicits a prior without naming an adjective: participants choose the one image that is "most likely", and the proportion of choices at each position, pooled over participants, serves as the prior over the five positions (their §§2.1.1–2.1.2). Experiment 2 elicits truth-value judgements: participants mark every image that a sentence such as *It is striped* "appropriately describes" (their §2.2.1). Experiment 3 elicits posterior degree judgements: after "I saw an X. It was ADJ", participants guess how ADJ the X was by choosing exactly one of the five images (their §2.3.1). In Experiments 2 and 3 shapes and artefacts were tested on separate groups, and no participant saw both adjectives of an image set.
- Xiang et al. (2022) found that maximum-standard adjectives elicit categorical responses near the scalar maximum, minimum-standard adjectives elicit responses across non-minimal positions, and relative adjectives produce an approximately constant increase across scale positions.
- Their contrast concerns novel geometric shapes and familiar artefacts, not prior sharpness. The elicited priors for artefacts are less categorical than those for shapes.
- The two models fit communicated meanings well but fit threshold judgements poorly, especially for absolute adjectives. Xiang et al. reverse-engineer a threshold distribution from Experiment 2 and call the thresholds of the closed-scale adjectives *endpoint-oriented* (their §4). They conclude that Bayesian inference must be combined with semantic conventions governing thresholds.
- The open question is what mechanism produces endpoint orientation. §§4.2 and 6.1 examine the issue without claiming a complete answer (see also nb appdx. F).

## 1.8 Borderline cases: supervaluation, stable atoms, and affirmable assertions

- Pose the question whether a statement that is not false is thereby true. Two accounts in the literature answer that it is not, on different grounds.
- **Supervaluation.** A vague predicate has a positive extension, a negative extension and a gap between them, and a statement is definitely true when it is true on every way of making the context fully precise (Chierchia, 2010, pp. 118–119). What is not false is then not thereby definitely true, and a case in the gap is neither.
- **Stable atoms.** Chierchia (2010, pp. 120–122) defines atomicity on that basis: a property's atoms are stable when they are its atoms in every precisification of the context, and unstable otherwise. Counting requires a property with stable minimal entities, "the same ones in every precisification" (p. 122), and numerals presuppose such a property (p. 124). Measuring does not: with a property whose atoms are vaguely specified, "we don't know what to count, not even in principle (although we will of course be able to measure)" (p. 118). Chierchia's claim concerns which nouns combine with numerals.
- **Affirmative and refutative assertions.** Vickers (1989, pp. 6–8) gives a formal account for assertions judged on finite observations. An assertion is *affirmative* if it is true precisely in the circumstances in which it can be affirmed, and the sets corresponding to its truth are then open. It is *refutative* if it is false precisely in the circumstances in which it can be refuted, and those sets are then closed. Negation turns affirmative assertions into refutative ones and the reverse, and an assertion with a boundary case becomes affirmative or refutative as the boundary is excluded or included. His example is a height of exactly six feet, which can be refuted and never affirmed.
- **How the two differ.** They treat negation differently. Under supervaluation negation is classical on each way of making the context precise, so a tautology is definitely true even where the predicate has no stable value. On Vickers's account negation turns an affirmative assertion into a refutative one (1989, p. 8), so the negation of what can be affirmed is not itself something that can be affirmed.

## 1.9 Section 1 synthesis

- Existing accounts compute strengthening over a represented alternative set but disagree about where the computation occurs and which information it uses.
- Prior-based accounts inherit empirical liabilities associated with the magnitude and direction of prior effects. Grammatical accounts avoid direct prior dependence, but the evidence about semantic and pragmatic assignment has not converged.
- Grammatical accounts are blind to context at the operator, but world knowledge enters them where readings are chosen and judged. When a context set is the support of a Bayesian prior, which is a modelling assumption rather than a given, the two share a kernel and differ in grading, so RSA's implicature regrades within an unchanged kernel while exhaustification changes the kernel.
- The literature leaves open the cardinality, membership, selection, and motivation of an alternatives set, and what kind of object a scale is and what makes an item belong to one.
- The literature also leaves open why one corner of the square of opposition goes unlexicalized, beyond a tie-break by counting negations; whether a pair of antonymous absolute adjectives divides its scale without remainder; and, between supervaluation and Vickers's account, what a statement that is not false still lacks.

---

# 2. Predictive coding under the free-energy principle: foundations, development, and evidence

## 2.1 The Gaussian density and the Bayesian brain hypothesis

- Define the univariate Gaussian density,
  \[
  f(x;\mu,\sigma^2)=\frac{1}{\sqrt{2\pi\sigma^2}}\exp\Big\{-\frac{(x-\mu)^2}{2\sigma^2}\Big\},
  \]
  with mean \(\mu\) and variance \(\sigma^2>0\). Bogacz (2017) writes it \(f(x;\mu,\Sigma)\) (his Eq. 2).
- State the space it lives in. Its support is the whole real line \(\mathbb R\), and its parameters range over \(\mathbb R\times\mathbb R_{>0}\). Bogacz remarks on the support himself: a normal density for light intensity includes negative numbers, and he keeps it for simplicity (Bogacz, 2017, §2).
- Describe the family as a whole. The univariate Gaussians form a two-parameter exponential family, with natural parameters \((\mu/\sigma^2,\,-1/(2\sigma^2))\) and sufficient statistics \((x,x^2)\). Taken as a space in its own right, the family is the half-plane of pairs \((\mu,\sigma)\) with \(\sigma>0\); under the Fisher information metric it is a space of constant negative curvature, a hyperbolic plane (Amari & Nagaoka, 1993/2000, p. vii; Amari, 2016, p. vi).
- Note that the log-density is quadratic in \(x\). This is the property on which §2.2 turns.
- Present the Bayesian brain hypothesis: perception as probabilistic inference, in which the brain represents uncertainty and combines a prior with a likelihood (Knill & Pouget, 2004; Friston, 2010). Aitchison and Lengyel (2017) separate the hypothesis from predictive coding: Bayesian inference does not require predictive coding, and predictive coding does not require Bayesian inference. That separation is why the construction of §2.2 has to be set out on its own terms.

## 2.2 Bogacz's construction in one dimension

- Follow Bogacz's (2017) own sequence, in his scalar notation throughout.
  1. **Two constraints.** Bogacz states two constraints that a model would need to satisfy to be considered biologically plausible: local computation, in which a neuron computes only from the activity of its inputs and the weights of those inputs, and local plasticity, in which a synapse changes only on the basis of its pre-synaptic and post-synaptic activity (Bogacz, 2017, §1). §2.3 returns to their place in the literature.
  2. **The problem** (§2, Eqs. 1–3). An organism infers the size \(v\) of a food item from a light intensity \(u\). The likelihood is \(p(u\mid v)=f(u;g(v),\Sigma_u)\) and the prior \(p(v)=f(v;v_p,\Sigma_p)\).
  3. **Exact inference** (§2.1, Eqs. 4–5). The exact posterior requires the normalizing integral \(p(u)\), which is what makes exact inference hard. For a discrete distribution, circuits in the basal ganglia have been proposed to compute the normalization (Bogacz & Gurney, 2007, as reported by Bogacz, 2017, §2.1).
  4. **The most likely value** (§2.2, Eqs. 6–9). The estimate \(\phi\) is found by gradient ascent on \(F=\ln p(\phi)+\ln p(u\mid\phi)\), which moves it towards a maximum of \(F\); with a nonlinear \(g\), the ascent can stop at a local maximum. The gradient (Eq. 8) is a sum of two terms, weighted by the reliabilities of the prior and of the input.
  5. **Prediction errors** (§2.3, Eqs. 10–14). The two terms are named prediction errors, \(\varepsilon_p\) and \(\varepsilon_u\) (Eqs. 10–11), and a network of nodes computes them with local operations. In that network the prior mean \(v_p\) is the weight of a connection from a tonically active neuron (§2.3).
  6. **Learning the parameters** (§2.4, Eqs. 15–21). \(v_p\), \(\Sigma_p\) and \(\Sigma_u\) are learned by ascending \(F\), with rules of Hebbian form. They are updated after each observation and, the observations differing, never converge; they stay near the values at which the expected change is zero (§2.4). The variances are where precision learning enters (§2.4).
  7. **Learning a relationship between levels** (§2.5, Eqs. 22–29), of the form \(g(v)=\theta h(v)\). In the linear case, \(g(v)=\theta v\), the rule for \(\theta\) is the product of an error and a state activity, \(\partial F/\partial\theta=\varepsilon_u\phi\) (Eq. 25).
  8. **Free energy** (§3, Eqs. 30–35). The posterior is approximated by a distribution \(q(v)\) chosen to minimize the Kullback–Leibler divergence from the true posterior. Since the divergence is non-negative, the negative free energy of a suitable \(q\) is a lower bound on \(\ln p(u)\), so maximizing it both fits \(q\) and learns the parameters: one objective serves inference and learning. Bogacz then takes \(q\) to be a delta at \(\phi\) and drops the term \(-\int q\ln q\), which does not depend on \(\phi\) (his Eq. 34). For a delta the dropped term is not finite, so what remains, the \(F\) of step 4, is not itself the bound: the reduction yields the objective of maximum a posteriori inference, whose gradient in \(\phi\) is the limit of the bound's gradient in the centre of a Gaussian \(q\) whose width tends to zero.
  9. **A hierarchy** (§4.2, Eqs. 51–56), each level predicting the one below; it is stated here with one scalar per level. In the vector form the weights between two levels are a matrix, each entry learned by its own product of an error and a state activity (Eq. 56), and the same matrix carries the prediction down and, transposed, the error up (Eqs. 53–54).
  10. **Local plasticity for the variances** (§5, Eqs. 57–66). In the vector form the rules that learn the variances contain a matrix inverse, so the change of one weight would depend on the weights of other synapses. Bogacz removes the inverse by adding to each prediction-error node an interneuron whose activity holds the quantity the rule needs (§5.1, Eqs. 59–63). The error nodes are assumed to settle much faster than the rest of the network, and under that separation they converge to stable fixed points (§§5.1, 6).
- Present both standard decompositions of the free energy, of which the second is Bogacz's Eq. (33) rearranged:
  \[
  \mathcal F(q)=D_{KL}[q(v)\|p(v)]-\mathbb E_q[\log p(u\mid v)],
  \]
  \[
  \mathcal F(q)=D_{KL}[q(v)\|p(v\mid u)]-\log p(u).
  \]
  Free energy therefore upper-bounds surprisal.
- Clarify the sign convention. The quantity above is minimized; Bogacz's \(F\) is its negative and is maximized (his Eqs. 32–35). This paper follows his sign (nbtc 3, preamble item 4).
- Distinguish prediction error, surprisal, and variational free energy. Prediction error is a mismatch; surprisal is \(-\log p(u)\); free energy is an optimizable bound on surprisal.
- Note that the delta is a further approximation of Bogacz's, not a consequence of Gaussianity. A Laplace approximation can retain both a mode and a covariance (Friston et al., 2007).
- Note that Bogacz's model has no separate read-out stage: the activities of its state units are the represented quantities.
- State what the construction assumes to be Gaussian, and why it breaks without it.
  - What is assumed Gaussian is the generative model's densities: the prior over the hidden variable and the likelihood of the input (Eqs. 1–3). The posterior need not be Gaussian. Bogacz's own \(g(v)=v^2\) makes it non-Gaussian, which is why he approximates it; the posterior "may have a complicated shape" (§3, recalling §2.1).
  - A Gaussian log-density is quadratic in the difference between an activity and its prediction, so the gradient (Eq. 8) is a sum of such differences, each divided by a variance, the likelihood's term multiplied by \(g'(\phi)\). Each difference is what an error node computes by subtraction (Eqs. 10–11), and it is why each update reads only its own afferents (Eqs. 7–11). Under another family the score, and with it the rules that learn the variances, generally changes, so Bogacz's displayed equations would have to be re-derived.
  - For the Gaussian, the normalizers collect into terms in \(\ln\Sigma\) and a constant, so they drop out of the gradient in \(\phi\) (Eq. 7).
  - The rules that learn the variances are derived from the Gaussian's dependence on \(\Sigma\) (§2.4, Eqs. 15–21; §5.1, Eqs. 57–66).
  - The delta approximation keeps only a mode of the posterior (§3, Eqs. 30–34).

## 2.3 From Rao and Ballard to the free-energy principle

- Begin with Rao and Ballard (1999), the canonical hierarchical network of visual cortex. Higher levels send predictions down, lower levels send residual errors up, and the network accounts for extra-classical receptive-field effects such as end-stopping. Predictions descend through generative mappings, and precision-weighted errors ascend to update the estimates of latent states.
- State what the free-energy principle adds (Friston, 2005, 2008, 2010). It offers a variational account of how an adaptive system may maintain a generative model and infer the hidden causes of its observations, with predictive coding as one proposed process implementation. It adds a single variational objective for inference and learning; learned variances and covariances, that is, precision, with attention cast as precision (Feldman & Friston, 2010); hierarchical dynamic models (Friston, 2008); an extension to action as active inference (Friston et al., 2010); and the ambition of a unified brain theory (Friston, 2010).
- Describe its reception. The framework has been influential (Millidge et al., 2021, as a review). It has also been criticized: for whether the principle is falsifiable or a modelling framework (Colombo & Wright, 2021; Gershman, 2019), for whether the theory is articulated enough to test (Kogo & Trengove, 2015), and for the gap between theory and implementation (Spratling, 2013).
- Place Bogacz's construction in the landscape. Bogacz (2017) restates Friston (2005) in minimal form, modified and extended so that it satisfies both locality constraints. It is therefore the locality-satisfying presentation of free-energy predictive coding, and the construction this paper builds against (see §3; nbtc 3, preamble item 4).

### 2.3.1 Notions of locality

- Locality conditions serve two purposes, and the literatures divide accordingly.
- **Biological plausibility.** Bogacz (2017, p. 199) requires a biologically plausible model to satisfy two constraints. *Local computation* requires that a neuron compute only from the activity of its input neurons and from the weights of the synapses that carry those inputs. *Local plasticity* requires that a synapse change only on the basis of the activity of the two neurons that it connects. Rao and Ballard's (1999) model satisfied both constraints and Friston's (2005) model did not (p. 199), so locality is a substantive choice and not a defining property of predictive coding.
- **A bound on computation.** Other literatures use a locality condition to limit the information that a computation must consult. In syntax, subjacency has been derived from a parser with a bounded left context (Berwick & Weinberg, 1984, as reported by Smith, 1986, pp. 224–225), and Chomsky (2008, pp. 138, 143) relates the Phase Impenetrability Condition to minimal computation and binary Merge to a restriction of computational resources. In cognitive architecture, encapsulated modules are fast because they consult limited information (Fodor, 1983, p. 70), and the subsystems of a nearly decomposable hierarchy are approximately independent of one another in the short run (Simon, 1962, p. 474). In probabilistic inference, each node of a belief network computes from the messages of its neighbours (Pearl, 1988, pp. 145–146; Lauritzen & Spiegelhalter, 1988). Cognitive models are also required to be tractable (I. van Rooij, 2008), and the tractability of predictive processing depends on the number of competing hypotheses at each level (Kwisthout & van Rooij, 2020).

### 2.3.2 The notions compared in form

- These notions share a name but restrict different things. This paper classifies them by what each one restricts.

  | What is restricted | Notions |
  |---|---|
  | The information that the update of a unit may read | Bogacz's local computation; Pearl's propagation |
  | The information that the update of a parameter may read | Bogacz's local plasticity |
  | The connections that exist between subsystems | encapsulation; near-decomposability |
  | The portion of its own history that a process may read | subjacency; the Phase Impenetrability Condition |
  | The number of objects that one operation combines | binary Merge |
  | The difficulty of computing the function | tractability |

- Form and motive do not coincide. Local computation and Pearl's propagation impose the same kind of restriction for different reasons, whereas the notions that bound computation take four different forms. Local computation is the stricter of the two: a neuron may read only the weights of its own input synapses, whereas Pearl's processors may also read the parameters of their neighbours (1988, p. 145). Local plasticity is the only notion considered here that restricts learning.
- Bogacz's two constraints determine what constitutes a violation of locality in this literature, and three kinds of violation recur.
  - *A parameter is used at a site where it is not stored.* In Friston's (2005) model, a unit receives errors scaled by a parameter that is stored on other connections (Bogacz, 2017, p. 209). The weight-transport problem is of the same kind: predictive coding with local Hebbian plasticity approximates backpropagation, but its formulation requires symmetric weights (Whittington & Bogacz, 2017, p. 1254), as backpropagation does (Lillicrap et al., 2016, p. 2). Later work removes this requirement (Millidge et al., 2020).
  - *The update of one parameter reads another parameter.* Learning a covariance requires its inverse, so the change of one weight depends on the value of another weight, a dependence that Bogacz removes by modifying the network (2017, p. 207).
  - *One parameter is updated from many sites.* This kind of violation is weight sharing (§2.3.3).
- None of these three kinds of violation breaches any of the other notions of locality.[^otherforms]

### 2.3.3 Weight sharing

- Weight sharing is held to be implausible on two grounds. First, its update is not local: a shared weight receives contributions from every position at once (Millidge et al., 2022, Appendix A), which is something that biological networks, "for which weight updates must be local, can't do" (Pogodin et al., 2021, p. 1). Second, identical connection strengths are difficult to realize over distance in a physical system and difficult to maintain over time (Ott et al., 2020). The second ground applies regardless of the learning rule.
- Three kinds of observed phenomenon nevertheless resemble weight sharing.
  - *Development applies a single rule at many sites.* In the visual system of the fly, fifteen columnar cell types recur in nearly every column of the medulla (Nern et al., 2025, p. 1226), and a genome must compress a wiring diagram into rules because it cannot specify the diagram explicitly (Zador, 2019, p. 1).
  - *A single factor acts on many synapses and is set from one site.* Examples are synaptic scaling (Turrigiano et al., 1998), gain modulation (Salinas & Thier, 2000), and the neuromodulatory signal of three-factor learning rules (Frémaux & Gerstner, 2016, p. 8). These factors are driven by the level of activity or by modulatory input, and not by a Hebbian product.
  - *The function of weight sharing is obtained without shared weights.* Untied weights become approximately equal when a network is trained on translated input (Ott et al., 2020), or they can be equalized by lateral connections, Hebbian plasticity and a sleep-like phase (Pogodin et al., 2021).
- The implausible case and the observed cases differ in the direction of the dependence. A single source that sets many synapses has been observed, whereas a single plastic weight that is updated from many sites has not. The departure from locality in the present architecture is of the second kind (§3.4).

## 2.4 Challenges to the framework

- Predictive coding and the free-energy principle are influential but contested frameworks rather than established descriptions of cortical computation.
- **Incomplete implementation-level validation.**
  - The negative-firing-rate problem illustrates the gap between an algorithmic error signal and a neural circuit. Gaussian subtraction produces signed errors, whereas spiking neurons cannot represent negative firing rates directly. Proposed solutions use separate signed populations or alternative normalization schemes.
  - Circuit-level proposals associate feedforward and feedback pathways with error and prediction signals (Bastos et al., 2012; Keller & Mrsic-Flogel, 2018; Furutachi & Hofer, 2026), and the distance between theory and implementation remains (Spratling, 2013). For language, a predictive-coding account has been proposed of the beta and gamma oscillations observed during sentence-level comprehension (Lewis & Bastiaansen, 2015, p. 155).
  - Synapse-resolved connectomes now exist for the whole adult fly brain (Schlegel et al., 2024), for a cubic millimetre of mouse visual cortex with functional recordings (MICrONS Consortium, 2025), and for a cubic millimetre of human temporal cortex without them (Shapson-Coe et al., 2024). None covers a language network, and no circuit is known to implement scalar resolution, so no wiring diagram yet exists against which a circuit-level claim about scalar resolution could be checked. Even complete coverage would not settle the matter by itself, since a wiring diagram underdetermines the computation it supports (Bargmann & Marder, 2013).
  - The free-energy principle constrains inference and learning but does not provide lexical semantics, scalar alternatives, or communicative goals, so a linguistic application has to supply them.
- **Underconstrained precision learning.** Predictive-coding models commonly use precision weighting to modulate the influence of priors and errors. Precision is learned (§2.2, steps 6 and 10) and can be assigned per level and per population, so a model can accommodate an observation after the fact. This is the concern that predictive-coding models can be made overly accommodating through unconstrained precision and population assignments (Litwin & Miłkowski, 2020; Colombo & Wright, 2021; Walsh et al., 2020).
- **Limited empirical support for the Gaussian and locality stipulations.** No independent evidence establishes Gaussian cortical representations. Locality is stipulated rather than established. Three-factor learning rules and multiplicative factors that act on a whole unit (§2.3.3) show that biological plasticity is not confined to strictly two-factor rules. A broadcast signal can nonetheless be physically present at the synapse, so the evidence bears on the universality of Bogacz's two-factor form and leaves open whether a locality constraint of some form holds.

## 2.5 Elicitation, falsifiability, and stipulations

- **Is elicitation a good choice for learning what happened during inference?** The available data are offline elicitation (truth-value judgements and slider ratings; e.g. Degen et al., 2015; Xiang et al., 2022) and online measures (response times: Bott & Noveck, 2004; visual-world eye-tracking: Huang & Snedeker, 2009; event-related potentials: Nieuwland et al., 2010; mouse-tracking: Tomlinson et al., 2013). An elicited response reports the state of inference at the time of response, filtered through a decision and response process, and not its trajectory. For the elicitation of a prior, Franke et al. (2016) model that process as a link function from a latent belief to the response, with a different function for each task. It bears on where inference stands when the response is made, which is where it settles only if it has settled by then; it bears on the order in which representations are computed, which is what question 2 asks, only through the differences in outcome that competing orders predict.
- **Does an elicited prior match the prior used in inference?** Three things are kept apart here: a prior given to an observer explicitly, a prior belief the observer reports, and the prior the observer uses in interpretation. Explicitly given priors are weighted less, and enter different computations, than priors learned implicitly (Bévalot & Meyniel, 2024; Thakur et al., 2021), and the same probabilities are weighted differently when described than when experienced (Hertwig et al., 2004; Wu et al., 2009). Reported confidence has been modelled as a second-order readout of the first-order state it concerns (Fleming & Daw, 2017), and the prior elicited for one set of items varies with the task that elicits it (§1.3). A difference between tasks need not be a difference between beliefs: Franke et al. (2016) model slider ratings over bins, a single number, and choices between two bins as responses to one belief per participant, and conclude that the three measures are consistent. Their conclusion is conditional on the link functions. A single number tends to the mode of the belief, and it is the mean slider rating that they find to approximate the population's belief. Xiang et al. (2022, §2.1.2) raise the doubt about their own elicited prior, which is pooled from single choices and which they liken to Franke et al.'s single-number task: the prompt was unnatural, an aggregate of single choices may not correspond to any individual's prior, and a slider task on the same image sets gave largely uniform priors. They leave the validity of elicitation methods to future work and remain confident in their task (§1.7.4). This evidence motivates testing the link between a reported prior and the prior used in interpretation, but does not establish that they differ. Whether a prior reported offline for a set of items departs from the prior operative in online interpretation of the same items has not, to our knowledge, been tested, and this paper suspends its stance on it.
- **What philosophy of falsifiability, given the observations available?** Present falsifiability (Popper, 1959/2002, p. 18); the underdetermination of theory by evidence (Quine, 1951); the mimicry of representation and process, by which different pairs of representation and process can predict the same behavioural record (Anderson, 1978, p. 263); the point that a good fit is not by itself evidence (Roberts & Pashler, 2000; Pitt & Myung, 2002); and the flexibility of Bayesian models (Jones & Love, 2011; Bowers & Davis, 2012). The assumption that an observation can single out one construction among its rivals is the assumption behind the idea of a crucial experiment (Bacon, 1620/1902, Book II, aphorism 36), which Duhem rejects (1954, p. 188, as reported by Popper, 1959/2002, p. 58). On these grounds it fails whenever several constructions predict the same observation.
- **How should stipulations be treated when judging whether a construction represents appropriately?** Stipulations are auxiliary hypotheses in the sense of Lakatos (1970), a protective belt around a hard core. Three practices follow from treating them so: stipulations are declared; they are varied where they can be; and each result is stated with the stipulations it depends on.
- State the position. This paper does not accept the assumption of a crucial experiment, that an observation can single out one construction among its rivals: an elicited outcome is compatible with several constructions, and a good fit does not by itself select among them. The distinction that matters is between a construction the available data do not discriminate from its rivals and a construction that is not empirically testable: observations can reject a construction, and can favour it over a rival that predicts them less well, without identifying a unique one. Identifiability is therefore judged relative to specified observations and to the auxiliary assumptions that link them to a construction. The suspended question above is enough on its own to support the rejection for elicited priors: while it is open, an elicited prior does not fix which prior an inference used. Rejecting the assumption is not rejecting observation. It acknowledges that inquiry is bounded by observability, and that any standard of falsifiability beyond this bound is made null by the bound (cf. §0, where Marr's levels are adopted as a conjecture that works around the same bound). Stipulations are therefore treated as auxiliary hypotheses. A construction is judged representationally appropriate only relative to its declared stipulations, each result is reported with the stipulations it depends on, and a stipulation is varied wherever it can be. Elicitation is taken as evidence about the state inference has reached when the response is made, not about how it got there.[^terms]

[^otherforms]: Pearl's processors may read the parameters of their neighbours (1988, p. 145), and his account concerns inference with fixed parameters. For Simon (1962, p. 474), dependence on many subsystems only in aggregate is characteristic of long-run behaviour. A sum over two units satisfies a restriction to binary operations, and neither a sum nor a matrix inversion affects tractability.

[^terms]: In this paper, "the simulation", "the architecture" and "the model" are not used interchangeably. All three are part of the paper's proposal, and they differ in generality. *The simulation* is the Python implementation of the architecture in `main.ipynb`. *The architecture* is the mathematical model as presently specified and defined; it comprises the simulation together with every convergence and identifiability claim that does not depend on the simulation. *The model* is the collection of all mechanisms this paper proposes, whether specified or underspecified. *The construction* is used in the notebook's sense: the general constraints that the free-energy principle imposes on a predictive-coding network, as explicated by Bogacz (2017) (nbtc 3, preamble item 4). Each narrower term is an instantiation of the broader: the simulation instantiates the architecture, the architecture instantiates the model, and the model instantiates the construction. *The process*, finally, is the true process of scalar resolution that the proposal is about, and it is not part of the proposal. The architecture is an algorithm claimed to represent the process, and the simulation, as an instantiation of the architecture, represents the process through it. Neither representation is unique: the simulation is not the only possible instantiation of the architecture, nor is the architecture the only possible representation of the process.


---

# 3. Proposed architecture

## 3.0 Design strategy: determinacy

- When Bogacz's construction permits several choices, the architecture selects the option that gives its predictions a determinate reporting target: a value the configuration fixes, rather than one set by initialization, integration path, or an arbitrary stopping time. That learning reaches this target is conditional on the learning protocol: the start \(\theta_u(0)=0\), the exposure ensemble, and equilibration of the fast subsystem between updates (§3.4; nb appdx. B).
- This preference is methodological, not empirical. This paper does not claim that the selected options are uniquely correct. Results remain conditional on them, and competing choices are identified as future comparisons.
- Three choices implement the strategy:
  1. Linear-Gaussian mappings make \(\mathcal F\), at fixed \(\theta_u\), a strictly concave and coercive quadratic in the state. It therefore has a unique maximizer, which solving its linear stationarity equations gives in closed form (nbtc 3 §§6, 8.1).
  2. A field-valued situation level keeps the mappings affine, which choice 1 requires (nbtc 3 §§1, 8.1).
  3. Results are reported at the asymptotic parameter \(\theta_u^\ast\), which is fixed by the configuration and does not depend on a stopping tolerance (nbtc 3 §8.5; nb appdx. B, Eq. B2). \(\mathcal F\) is not jointly concave in \((\theta_u,\varphi_u)\), and from other starts the flow need not reach \(\theta_u^\ast\) (nb appdx. B).
- In a small state space, exact Bayesian computation would be possible. The variational formulation is used because it defines explicit recurrent dynamics whose implementation properties can be tested, and the closed forms make that test exact (nbtc 3 §8.6).
- The strategy's costs are explicit. The field-valued situation level (choice 2) makes the network represent a value at every grid node (nbtc 3 §1). Reporting at \(\theta_u^\ast\) (choice 3) means reading configurations whose stiffness grows as \(\theta_u^2\), so the separation of timescales the dynamics assert grows with it (nbtc 3 §8.3). The flow that learns \(\theta_u\) has no principled halting rule, which is why its asymptote rather than a halted value is reported (nbtc 3 §8.5).

## 3.1 Design commitments

- The architecture rests on commitments of two kinds, and each is declared where it is introduced: those the construction forces, and those this paper stipulates without the construction forcing them. Both kinds are stipulations about the process (cf. §2.5). What follows from them is stated as a consequence, never as a stipulation.
- Interpretation is listener-side model inversion: the world state is latent and the utterance is observed. This bidirectional inference is not RSA's recursive social reasoning (cf. §1.2).
- Three commitments are forced by the construction:
  1. One objective serves inference and learning. State units follow the ascent dynamics of \(\mathcal F\), and the one plastic parameter follows its gradient (§2.2, step 8; nbtc 3 §§5, 7). This is what gives the concavity and closed forms below their meaning.
  2. Computation and plasticity are local in Bogacz's two senses (§2.2, step 1). Locality is imposed before the architecture is built and fixes which messages and plasticity rules are admissible. The architecture follows Whittington and Bogacz's (2017) standard of local Hebbian plasticity. At \(m=2\), the architecture departs from this commitment in one rule: the update of its one plastic parameter is not local (§3.4).
  3. The generative densities are Gaussian, so the network's state variables, the field amplitudes and the utility coordinates, are real-valued (§3.2). Gaussianity constrains the values these variables take, not the domain that labels the field's components.
- Four commitments are stipulated:
  1. World knowledge constrains interpretation without making lexical meaning indefeasible. The evidence of §1.3 motivates it, and finite lexical strength implements it (§3.2).
  2. The stationary point is available in closed form, so that the recurrent dynamics can be tested rather than assumed to converge (§3.0; nbtc 3 §8.6).
  3. This phase performs no precision inference: every variance is fixed at one (nbtc 3 §3, item 1).[^sigma] The restriction narrows the architecture and removes one source of post hoc flexibility, but it does not answer the wider concern of §2.4.
  4. The remaining commitments are declared in the subsections that introduce them: a continuous world scale, the log-odds coordinate and the field-valued situation level (§3.2), exclusion-set entries (§3.2), utility as the final level, the gain of one projection and the coupling condition (§3.3), and a two-dimensional utility basis (§3.5).

## 3.2 Continuous scale, the base world prior, and the soft lexical field

- The construction's Gaussian densities are over the network's state variables, the field amplitudes \(\varphi_S\in\mathbb R^K\) and the utility coordinates \(\varphi_u\in\mathbb R^m\) (nbtc 3 §5, Eq. 13), and that these are real-valued is forced. The world scale is not a state variable: the proportion \(s\) labels the field's components, and the construction does not constrain the domain of those labels. That the scale is continuous is therefore stipulated. It is motivated by §1.7: quantifiers and gradable adjectives both organize meaning over scales, so one continuous representation serves both, and a counted predicate's \(n+1\) proportions are points of it (nb appdx. A).
- The complete scale is the closed interval \([0,1]\) on which every entry is defined (nbtc 3 §3, item 2, Eq. 5): a totally closed scale in Kennedy and McNally's (2005, p. 354) typology, with *no* and *all* anchored at its endpoints. Kennedy and McNally's dimension, what a predicate's scale measures, corresponds here to the one world quantity a configuration represents, the proportion \(s\).
- The coordinate on the scale is stipulated as well: this paper carries it in log-odds, \(\zeta=\operatorname{logit}(s)\) (nbtc 3 §1, Eq. 1). Its unbounded range is not required by the construction, and the grid truncates it at \(\pm Z\) in any case (see below). The choice matters, since the grid is uniform in \(\zeta\), the mode is read over \(\zeta\), and the lexical threshold acts in it. It is motivated by two properties of log-odds: translating by \(\theta_L\) in \(\zeta\) multiplies the odds, so the threshold is a log-gain (nb appdx. A); and in \(\zeta\) every Beta prior has its mode inside the scale, which the mode criteria need (§3.6). Logit is a bijection only on \((0,1)\), so the open interval belongs to the coordinates and not to the scale.
- The hidden state is the pair \((\varphi_S,\varphi_u)\). A quadrature grid approximates integrals over \(\zeta\); it does not make the state categorical. Its node count \(K\) is an accuracy parameter, and refining it converges the settled fields. Its half-width \(Z\) truncates the state space, is stipulated, and has no analogous convergence target (nbtc 3 §1).
- This paper stipulates that the situation level carries a field: its units hold the log-weight of the world state at each grid node, and \(s\) appears only as a unit's label. Three reasons motivate the stipulation (nbtc 3 §1). An entry is a region of the scale: the single-unit alternative examined in nbtc 3 §1 takes the region in through a step-shaped log-likelihood, which leaves \(\mathcal F\) non-concave, with two maxima wherever the excluded region holds the base world prior's mode; other scalar encodings are not examined. The evaluation's criteria are statements about where the belief lies on the scale, by its mode and by its mass. And the utility level acts on the shape of the belief.[^field]
- Each utterance \(y\) is associated with an exclusion set \(E_y\), the states its entry rules out (nbtc 3 §3, item 2, Eq. 5); this exclusion coding is stipulated. Its lexical field is \(\varphi_L=\Lambda\chi_y\), where \(\chi_y\) indicates the excluded region on the grid and \(\Lambda\) is the lexical strength (Eq. 6). Exclusion coding is motivated by the map that carries an entry into a field: it maps a tautological entry to the zero field, so "no lexical information" and "no lexical field" coincide (nb appdx. D §3).
- Lexical strength is finite, the stipulation that implements the first stipulated commitment of §3.1, hereafter the **override stipulation** (nbtc 3 §3, item 6; nbtc 6). Finite \(\Lambda\) makes the lexicon defeasible: a sufficiently concentrated base world prior may override the entry.
- Write \(p_0\) for the base world prior and \(\ell_0=\log p_0\) for its log on the grid (nbtc 3 §3, item 4). In this architecture \(\ell_0\) occupies one position: it is the constant of the generative function \(g_L(\varphi_S)=\ell_0-\varphi_S\), which maps the situation field \(\varphi_S\) to the lexical field \(\varphi_L\) (nbtc 3 §4, Eq. 9). The placement is stipulated, not forced. It is preferred because the entry and \(\ell_0\) then meet in one lexical residual, the activity of one error unit, which makes \(\ell_0\) and lexical strength explicit counterforces, and because the network reaches the literal-listener field when the utility level is disconnected and the situation level's own error term is removed, \(\theta_u=0\) and \(\sigma_S\to\infty\); disconnecting the utility level alone gives the tempered control, \(\tfrac12(\ell_0-\varphi_L)\) (nbtc 3 §7; nb appdx. D §5).[^ell0]
- The situation field \(\varphi_S\) carries the network's log-weights over world states; it is a variational quantity that settles jointly with \(\varphi_u\). The generative model's prior at the situation level is the Gaussian centred on the utility level's prediction \(g_S(\varphi_u)\) (nbtc 3 §4, Eqs. 7 and 11): a distribution over field configurations, not over world states. \(\ell_0\) enters the prediction of the lexical level, not this prior.
- Compare RSA. There the world state prior \(P(s)\) is a fixed distribution that multiplies the truth set in \(L_0\) and the speaker model in \(L_1\) (§1.2). Wonky-world RSA makes it defeasible: the listener infers whether the elicited prior or a uniform fallback applies (§1.3). Here the base world prior is fixed and enters only through \(g_L\), and what is inferred is the belief \(\varphi_S\). The two framings coincide in one limit: with the utility level disconnected and the situation level keeping no prior of its own, \(\varphi_S=\ell_0-\varphi_L\), the literal listener, where \(\ell_0\) plays exactly the part of RSA's \(P(s)\) (§1.3; nbtc 4, Part C).
- The field \(\ell_0-\Lambda\chi_y\) is a softened version of \(\log L_0\), up to normalization. As \(\Lambda\to\infty\), the soft lexical penalty approaches a hard truth-conditional constraint (nbtc 4, Part B).
- The construction's Gaussian assumption concerns the latent fields: the residuals of the three levels are Gaussian (nbtc 3 §5, Eq. 13). \(p_0\) is a distribution over the world coordinate, not over any state variable, and it enters as the constant of \(g_L\); the derivation therefore survives a non-Gaussian \(p_0\), and in the evaluation \(p_0\) is not Gaussian (§4.1.4). One requirement remains: \(\ell_0\) must be finite at every grid node, so \(p_0\) must be positive on the represented grid. Where no elicited \(p_0\) is supplied, the default is \(\mathcal N(0,1)\) in \(\zeta\), a stipulation motivated by three properties: it is symmetric about the scale's midpoint, so it favours neither end; it is unimodal; and it is positive at every node, so \(\ell_0\) is finite on the grid (nbtc 3 §3, item 4). The construction's Gaussian assumption does not motivate it, since that assumption concerns a different object.[^gauss][^neglight]

## 3.3 Prediction chain and lexical threshold

- The prediction chain is
  \[
  y\leftarrow\varphi_L\leftarrow\varphi_S\leftarrow\varphi_u\leftarrow1
  \]
  (nbtc 3 §4, Eq. 7). The levels, and utility as the final level, are stipulated (nbtc 3, preamble item 1).
- The utterance clamps \(\varphi_L\) (nbtc 3 §4, item 1), a stipulation motivated by the scope of this study. A fixed decoder \(A\) can be chosen so that the word form it predicts equals the observed one at each clamp; the utterance-level error is then zero (Eq. 8), a consequence of the clamp together with that decoder (nb appdx. A, Eq. A2). The model's more general proposal is that, for predicates of unstable atomicity (§1.8), \(\theta_L\) is learned as the generative scalar of the map from the lexical field to the word form (nb appdx. A, Eqs. A2 and A4). \(\theta_L\) enters that map twice, as the decoder's gain and as the threshold that builds \(\chi_y\), and Eq. (A4) is the gradient through the gain alone; it would not by itself show the boundary being learned. The present architecture does not demonstrate this conjecture.
- Since the error factor of Eq. (A4) is zero at the clamp, the gradient vanishes (nb appdx. A, Eq. A4), and the threshold is defined as a function of \(n\), where \(n\) is the number of atoms the predicate resolves or, where nothing is counted, the number of distinguishable steps the scale affords. The definition is a stipulation, not forced by the construction, and it is chosen for one property. The scale's \(n+1\) counts divide it into Voronoi cells, each holding the proportions nearer one count than any other; \(\theta_L\) is defined so that, given \(n\), the region *all* leaves open is exactly the Voronoi cell of the count \(n\), and the region *no* leaves open is the cell of the count \(0\). Given equally spaced counts \(s_k=k/n\) and cells of nearest neighbours measured in \(s\), that property fixes the function uniquely: the cell boundary lies half a cell from the endpoint, so \(\varsigma(-\theta_L)=1/(2n)\) and \(\theta_L=\log(2n-1)\) (nb appdx. A, Eq. A5). Defining \(\theta_L\) and \(n\) as functions of each other introduces a claim about the dependency between the number of atoms a predicate resolves and the threshold of a gradable adjective. The value \(n=10\) is stipulated as well; what fixes \(n\) is left open (nb appdx. A).
- Two facts about the endpoints are kept apart. Exact 0 and exact 1 have no logit coordinate, whatever \(n\) is (nb appdx. A). Separately, at finite \(n\), the region *no* leaves open is the cell of the count 0, of width \(1/(2n)\), and the architecture does not distinguish exact 0 from the rest of that cell; *all* is alike at the other end. This indistinguishability is a consequence of the stipulation, not a stipulation. That natural language cannot represent exact zero would need a further hypothesis, that the architecture's resolution limit is the language user's; this paper states it as a conjecture of the model and does not test it (nb appdx. A). In the present implementation the two ends are symmetric, because one \(\theta_L\) fixes both; the symmetry need not survive an alternatives level that fixes them separately (§5.2.5).
- The utility level predicts the situation field through \(g_S(\varphi_u)=\theta_uB\varphi_u\) (nbtc 3 §4, item 3), with \(\theta_u\) one scalar and \(B\) a fixed profile, stipulated. Bogacz's weights between levels are a free matrix, each entry learned by its own Hebbian product (Bogacz, 2017, Eq. 56); here they are tied to one scalar. At \(m=1\) the learning rule stays local only because \(B\) is read as the fixed profile of one projection whose gain is \(\theta_u\), applied at the utility unit to its output and to its input pooled through \(B\): a commitment of this architecture, which extends Bogacz's statement of local plasticity, made for synapses, to the gain of a projection (nb appdx. B, *Locality*). At \(m=2\) the rule is not local (§3.4). The base world prior does not enter this map.
- The architecture inherits the construction's reciprocal weights: \(B\) carries the prediction down and \(B^{\mathsf T}W\) pools the error up, both under \(\theta_u\) (nbtc 3 §7, Eq. 19). \(B\) is fixed, so no learned value is transported; the gain is applied at the one unit in both directions, so at \(m=1\) the tie holds by construction.
- The learning optimum this paper reports is established for configurations whose coupling \(\langle\mu_u,\sum_yc_y\rangle\) is nonzero (nb appdx. B). This implies \(\mu_u\neq0\), but is stronger: a nonzero \(\mu_u\) orthogonal to \(\sum_yc_y\) violates it, and varying \(n\) or \(\ell_0\) alone can reach that case. Where the coupling vanishes, the flow from \(\theta_u(0)=0\) does not move. \(\theta_u=0\) is then a maximum, a minimum or a point of a constant objective, depending on the remaining coefficient (nb appdx. B). The restriction is stipulated, not forced by the construction. Bogacz's learning rule remains defined at \(v_p=0\); what fails there is a finite optimum of his linear example (cf. Bogacz, 2017, §2.5, Eq. 25; nb appdx. B). The value \(\mu_u=\mathbf 1\) is stipulated.[^muu]
- At the stipulated unit variances, with the utterance level's zero term dropped, the objective is
  \[
  \mathcal F=-\tfrac12\lVert\varphi_S-(\ell_0-\varphi_L)\rVert_W^2
  -\tfrac12\lVert\varphi_S-\theta_uB\varphi_u\rVert_W^2
  -\tfrac12\lVert\varphi_u-\mu_u\rVert^2+C
  \]
  (nbtc 3 §5, Eq. 13), where \(\lVert\cdot\rVert_W\) is the quadrature norm (nbtc 3 §1, Eq. 2). The basis satisfies \(B^{\mathsf T}WB=I\), its columns orthonormal under the quadrature, which gives the learning analysis its scalar form (nb appdx. B, Eqs. B1–B2), and \(B^{\mathsf T}W\mathbf 1=0\), no constant component (nb appdx. D).
- The utility level reads
  \[
  c_y=B^{\mathsf T}W(\ell_0-\varphi_L),
  \]
  a linear projection of the softened \(\log L_0\) (nb appdx. C). By \(B^{\mathsf T}W\mathbf 1=0\) the projection is invariant to the constant component, but the full architecture is not.

## 3.4 Dynamics, convergence, learning, and locality

- Error units relax towards residuals, state units follow the ascent dynamics of \(\mathcal F\), which are its gradient only in the limit of instantaneous errors (nbtc 3 §8.2(i)), and \(\theta_u\) follows the slow learning rule (nbtc 3 §7, Eqs. 18–20).
- The architecture assumes
  \[
  \tau_\varepsilon\le \frac{\tau_\varphi}{4\lambda_{\max}(H)}\ll \tau_\varphi\ll \tau_\theta .
  \]
  The critical-damping bound is a commitment of this architecture, derived here and not Bogacz's. It tightens as \(\theta_u^2\) and makes every mode non-oscillatory: a precondition of monotonic ascent under the implemented start, not a guarantee of it, and not needed for convergence (nbtc 3, preamble item 7; §8.3).[^timescale] The learning rate is the ratio \(\tau_\varphi/\tau_\theta\): the architecture carries no step size set apart from its ordering of timescales (nbtc 3 §7).
- Keep four results distinct: the state objective has a unique optimum; ascent follows when errors equal their residuals; the fast subsystem converges at every admissible separation; and monotonic ascent under the implemented start is measured rather than proved (nbtc 3 §§8.1–8.2).
- At fixed \(\theta_u\), \(\mathcal F\) is strictly concave in \((\varphi_S,\varphi_u)\) for every \(\Lambda\), basis \(B\), and utility dimension \(m\). The closed forms therefore identify the global solution (nbtc 3 §§8.1, 8.4). This is a consequence of the linear maps, the clamped lexical field and the finite variances (nbtc 3 §8.6).
- At fixed \(\theta_u\), the lexical field does not enter the Hessian, so convergence does not depend on the entry's shape (nbtc 3 §8.1). Through learning it does: the entries fix each \(c_y\), hence \(\theta_u^\ast\), and with it the conditioning and the timescales required (nb appdx. B, Eq. B2).
- The stiffness ratio grows as \(\theta_u^2\). Strict concavity guarantees the destination, but conditioning determines the cost of reaching it (nbtc 3 §8.3).
- Predictions descend and errors ascend, but bidirectionality alone does not rule out staged processing. The stronger result is joint settlement: given the clamped lexical field, \(\varphi_S\) and \(\varphi_u\) are inferred together as the unique maximizer of an objective strictly concave in both. Concavity ensures a unique solution but does not prove that no staged algorithm could reach the same solution; the claim concerns how this architecture computes the interpretation (nbtc 3 §§6, 8.1).
- \(\theta_u\) follows the Hebbian gradient of \(\mathcal F\), as the construction prescribes (nbtc 3 §7, Eq. 20), and results are reported at its asymptote \(\theta_u^\ast\) (§3.0; nb appdx. B, Eq. B2).[^converge] The flow starts at \(\theta_u(0)=0\), a stipulation: there the utility level is disconnected and the network sits at the tempered control, so the utility level's effects are displacements from a state the network passes through (nbtc 3 §7).
- The asymptote depends on the exposure ensemble, and two properties of that ensemble are stipulated. Exposure is uniform: this phase models no exposure statistics, so every utterance is weighted alike, as every connection is by fixing the variances (nb appdx. B; nbtc 3, preamble item 3). And the inventory contains at least one entry together with its kernel, \(\{\chi,\ker\chi\}\): antonymy is not a primitive of the architecture, and the kernel is the partner the architecture defines (nb appdx. D §1; nb appdx. B). The quantifier inventory meets it with *some* and *no*, each the other's kernel; *all* is a further member (nb appdx. D §1). Under the alternatives level of §5.2.2, each level would contain a pair and only a pair, each the kernel of the other. A non-uniform exposure would move \(\theta_u^\ast\); how far is not tested (nb appdx. B).
- Two commitments meet in the learning rule: \(\theta_u\) is one scalar (§3.3) and the utility basis has two dimensions (§3.5). The scalar is chosen over a free matrix of weights for two reasons, both specified in nb appdx. B: it lets \(B\) be read as one projection, which keeps the learning rule local at \(m=1\) (§3.3), and a free matrix, though local, has no maximizer: \(\mu_u\) anchors only one of its \(m\) directions, and unless every settled \(\varphi_u\) lies on \(\mu_u\)'s ray, learning drives its weights off to infinity (nb appdx. B, *Locality*). At \(m>1\) the scalar's gradient is a sum of \(m\) Hebbian products formed at \(m\) units, and no unit receives it (nb appdx. B, Eq. B4). At the \(m=2\) that the architecture runs, the update of \(\theta_u\) is therefore not local. One parameter is updated from two sites, which is weight sharing in form, and the update is implausible in its present form on both of the grounds given in §2.3.3. This is a departure from a forced commitment (§3.1), which is stated and not repaired.[^sharedgain] At \(m=1\), the pooled error reaches the single utility unit before the product is formed, so the update is made from one site. The form of this update has a precedent in the unit-wide factors of §2.3.3. Its learning rule has no such precedent, because those factors are not driven by a Hebbian product. A relay that forms \(B\varphi_u\) in \(K\) units, the repair modelled on Bogacz's §5, does not remove the departure: the update becomes a sum over \(K\) relay synapses that no unit receives either, and the forward sum it relocates was already local (nb appdx. B).[^relay] The conjectures of Section 5 offer a route to resolving the departure: one opposition per level, with one utility dimension, \(m=1\) (§5.2.4).

## 3.5 Utility basis: tilt and width

- The utility basis has two dimensions, \(m=2\), a stipulation motivated by giving tilt and width independent coordinates (nbtc 5, Part A). Separation alone could use one dimension, but it would combine the two effects.
- The odd basis vector is a monotone ramp that moves log-density between endpoints. It represents tilt (nbtc 5, Part A).
- The even basis vector raises both tails relative to the centre. It is the width coordinate; how far it moves normalized variance, or the preference between central and extreme interpretations, depends on its coefficient and on the rest of the field (nbtc 5, Part A).
- Appendix C's result is narrower than a necessity claim. Within bases whose columns have definite parity, on a grid symmetric about \(\zeta=0\), \(m\ge2\) is forced exactly when the inventory contains two pairs of entries whose differences have opposite parity; with symmetric thresholds that takes three utterances, as here (nb appdx. C). It does not show that every separating architecture requires \(m=2\). What becomes of the two coordinates under one utility dimension is conjectured in §5.2.2.

## 3.6 Two read-outs

- Three objects are kept distinct: the posterior over field configurations, the delta at the settled field configuration, and the normalized read-out \(q(\zeta)\) over the world coordinate (nbtc 3 §4, item 5).
- The settled state is the pair \(x^\ast=(\varphi_S^\ast,\varphi_u^\ast)\). Two read-outs are available.
- **Delta read-out.** Under the construction's delta approximation, the posterior over field configurations is a point mass at \(x^\ast\) (nbtc 3 §4, item 5). Reading it out takes no operation of its own: it is the settled activity of the state units. It differs from Bogacz's read-out in what that activity is. In his examples a state unit estimates the world quantity, so the delta at its settled activity is the most likely value of that quantity (Bogacz, 2017, §§2.2 and 3). Here the state units carry log-weights over the world state, so the delta is at the most likely *field*: it gives no value of \(s\) and no mass over a region of the scale, and a statement about \(s\) has to be read off the field (nbtc 3 §1).
- One scalar can be read off the settled field without normalization: the position of its **mode**, the node where \(\varphi_S^\ast\) is largest, that is, its global maximum on the grid. Reading it requires a selection operation, an argmax over the grid, which is not local and which the network does not implement. Where the field has a single local maximum, comparing neighbours suffices. Under *some*, every configuration the audit covered has one (measured, not shown; nb appdx. A), but a network comparing neighbours would still need lateral access it does not have (§6.5).
- The evaluation reads the mode against the Voronoi cells that the definition of \(\theta_L\) was stipulated to produce (§3.3): the mode position criterion asks whether the mode lies outside the cell of *all* (nbtc 4, Part D). The mode is read over \(\zeta\), a stipulation, since a mode depends on the coordinate it is read in (§2.2). Two reasons motivate \(\zeta\). The grid's measure is uniform in it. And over \(\zeta\) every \(\mathrm{Beta}(\alpha,\beta)\) prior has its mode inside the scale, at the point where \(s\) equals its mean, the two-outcome case of MacKay's (1998, p. 80) result for the softmax basis; over \(s\) the flat prior has no mode, and the skewed and delta-like priors of §4.1.1 have theirs at an endpoint, which the logit coordinate excludes (nbtc 4, Part D).
- **Normalized read-out.** Define \(q(\zeta)\propto e^{\varphi_S^\ast(\zeta)}\) (nbtc 3 §4, item 5, Eq. 12). This read-out is stipulated, kept for comparability with probabilistic accounts, and lies outside the construction.[^q] It supplies masses and expectations and permits comparison with RSA. It requires exponentiation at every node, which is local, and a normalization across the grid, which is not (cf. §2.2, step 3, on a circuit proposed for the normalization of a discrete distribution); neither is part of the architecture's dynamics.
- Both read-outs share the same mode, taking \(q\) as a density in \(\zeta\) under the grid's measure, because exponentiation and normalization preserve the position of the maximum; as a density in \(s\), \(q\)'s mode would move by the logit map's Jacobian. They differ in their sensitivity to tempering: halving \(\varphi_S\) changes normalized masses but not the mode.
- The delta read-out is the object the dynamics settle to. The headline criterion, the mode position criterion, evaluates it by its mode, which needs a selection operation the network does not implement, as \(q\) needs a normalization it does not implement. Neither operation is local without qualifications, and the two differ in reach. Under a single local maximum, which is measured and not shown, the mode can be found by comparing neighbours, through lateral access the network does not have, whereas normalization always needs a sum over the whole grid; and the mode is invariant to tempering, where masses are not. On these grounds this paper takes the mode as the better-motivated evaluation of the architecture's settled state.
- Results from both read-outs are reported. The mode position criterion, read off the delta read-out, is the headline criterion (§4.1.2); the mass criteria on \(q\), the mass shift and mass position criteria, are stated as auxiliary, for comparison with RSA and other probabilistic accounts. Agreement between the read-outs does not make either result stronger, and disagreement does not make one a correction of the other.

[^sigma]: Bogacz learns the variances, by the rules of his §2.4 and, with an interneuron, §5 (cf. Bogacz, 2017, §2.4, Eqs. 20–21; §5).

[^field]: In Bogacz's examples a state unit estimates the world quantity itself, and its settled activity is that quantity's most likely value (cf. Bogacz, 2017, §2.2).

[^ell0]: Structurally \(\ell_0\) is a weight on a tonic unit, as Bogacz's prior mean \(v_p\) is; it is fixed where his is learned (cf. Bogacz, 2017, §§2.3–2.4, Eq. 19).

[^gauss]: Bogacz's prior over his world quantity is Gaussian (cf. Bogacz, 2017, §2, Eqs. 1–3); here the world quantity is not a state variable (see above), which is why its prior need not be.

[^neglight]: Bogacz keeps a Gaussian over light intensity although it admits negative values, for simplicity (cf. Bogacz, 2017, §2). The one Gaussian over the world coordinate here is the default base world prior, which in \(\zeta\) puts no mass outside the scale.

[^muu]: Bogacz's prior mean is learned (cf. Bogacz, 2017, §2.4, Eq. 19); \(\mu_u\) is fixed.

[^timescale]: Bogacz assumes that error nodes are fast relative to the state units and states the consequence qualitatively (cf. Bogacz, 2017, §§5.1, 6); the bound here is a quantitative condition inside that assumption.

[^converge]: Bogacz's parameters are updated after every observation and never converge (cf. Bogacz, 2017, §2.4); the asymptote is this paper's reporting choice.

[^sharedgain]: Two remedies are reported for weight sharing. Giving each position its own weights (Millidge et al., 2022, Appendix A) corresponds here to giving each utility unit its own gain. Equalizing untied weights by local means (Pogodin et al., 2021; §2.3.3) has not been tested for units with different profiles, such as the two utility units of this architecture.

[^relay]: Bogacz's §5 interneuron removes a matrix inverse by putting the quantity a rule needs into one neuron's activity (cf. Bogacz, 2017, §5, Eqs. 59–63). The relay applies the same move to a sum, and fails because the sum it moves is not the one the rule needs.

[^q]: Bogacz's approximate posterior is the delta; he rereads no state as a density (cf. Bogacz, 2017, §3, Eq. 34).

---

# 4. Evaluation

§4 contains two evaluations under different configurations. §4.1 tests scalar implicature under *some* at \(n=10\). §4.2 compares the architecture's threshold semantics with Xiang et al.'s (2022) adjective judgements, with \(n\) and \(\Lambda\) swept. Both run the architecture at two utility dimensions, \(m=2\), the configuration at which the update of \(\theta_u\) departs from locality (§§3.4–3.5); every \(\theta_u^\ast\) below is learned there.

## 4.1 Scalar implicature

### 4.1.0 Hypotheses

- **H1.** In the present architecture, wherever the lexical entries hold against the base world prior, the settled belief under *some* has its mode outside the cell of *all*: the architecture predicts the scalar implicature. The domain is the configurations above the override threshold (§3.2; nbtc 6, Eq. 40): where the base world prior overrides an entry, the utterance fixes no literal meaning for an implicature to enrich.
- **H0.** At some configuration where the lexical entries hold, the settled mode under *some* lies inside the cell of *all*: the architecture does not predict the implicature.
- The hypothesis concerns implicature, which the mode position criterion tests (§4.1.2). The signature of strengthening, which the mode shift criterion tests, is reported beside it as an additional finding, stated as a directional prediction.
- **What the results support.** Empirically,[^empirical] H1 holds over its whole domain at the stipulated half-width \(Z=6\): under all five base world priors at \(\Lambda=512\) (§4.1.4), and in all 50 cells of the \(\mathrm{Beta}(\alpha,1)\) plane where the entries hold, once the grid resolves the cell boundary (\(K\ge201\); nb appdx. A). At the default \(K=101\) one cell, \((\alpha,\Lambda)=(256,2048)\), is not resolved: its mode lies one node inside the cell, by a margin of 0.0086 in \(\varphi_S^\ast\). In 40 of the 50 cells the literal listener's mode already lies outside the cell; in the other 10 the settlement moves it out.
- The support is conditional on the truncation, as every result of §4.1 is (§4.1.2; cf. §2.5). From \(Z=7\), H0 holds over most of the domain: the settled mode lies outside the cell in 16, 8 and 5 of the domain's cells at \(Z=7\), 8 and 10, and the settlement moves no literal mode out of the cell (nb appdx. A). What moves the mode is the utility field's re-projection on the wider grid, not the growth of \(\theta_u^\ast\) (§4.1.3).
- **Additional finding: strengthening, as a directional prediction.** Empirically, at \(Z=6\), over the plane and under the base world priors of nbtc 4, Part D, the utility level moves the settled mode under *some* downward, meeting the mode shift criterion, where the literal listener's mode lies above \(s=0.9405\), and upward where it lies below; at \(s=0.9405\), the grid node just below the cell of *all*, it leaves the mode in place (nb appdx. C §8). The direction is the sign of the utility field's slope at the literal listener's mode, a first-order displacement that follows from the construction; where the boundary node lies is shown by simulation. From either side, the settlement moves the mode toward the lower boundary of the cell of *all*.

### 4.1.1 Set-up

- **Two comparison states.**
  - \(q_{\mathrm{lit}}\), obtained from \(\varphi_S=\ell_0-\varphi_L\), is the baseline of both shift criteria. The mode shift criterion compares the settled mode with the mode of \(\ell_0\), which under *some* is \(q_{\mathrm{lit}}\)'s mode; the mass shift criterion compares \(q_H\)'s mass on the cell of *all* with \(q_{\mathrm{lit}}\)'s (§4.1.2; nbtc 4, Parts C and D). It is a state of this network: the field it settles to with the utility level disconnected and the situation level keeping no prior of its own, \(\theta_u=0\) and \(\sigma_S\to\infty\). That it is one rests on the stipulated placement of \(\ell_0\) in \(g_L\) (§3.2).
  - The tempered control, \(\tfrac12(\ell_0-\varphi_L)\) at \(\theta_u=0\) and the model's \(\sigma\), is the state from which learning starts, \(\theta_u(0)=0\), a stipulation (§3.4). It splits \(\Delta_{\textit{some}}\) into the tempering's share, from \(q_{\mathrm{lit}}\) to the tempered control, and the utility level's, from the tempered control to the settled field (nbtc 4, Part C). Its temperature, one half, follows from the stipulated unit variances (§3.3).
- **Two choices of baseline, both stipulated.**
  - *\(q_{\mathrm{lit}}\) rather than the tempered control.* The tempered control already includes the situation level's own prior term, part of this network's inference and of no RSA listener's. Measured from it, a shift would credit the network with the utility level's share only, and leave out the tempering's share, which takes either sign (§4.1.4). \(q_{\mathrm{lit}}\) is also the one comparison state with a counterpart in RSA (below).
  - *\(q_{\mathrm{lit}}\) rather than the base world prior.* The shift criteria ask what inference does beyond the literal meaning. Measured from the prior, a shift would include the entry's own exclusion, which literal conditioning produces with no pragmatic contribution. Under *some* the two baselines nearly coincide, since the entry excludes only the cell of the count 0. The mode of \(\ell_0\) is \(q_{\mathrm{lit}}\)'s mode. Their masses on the cell of *all* agree within 0.0001 under four of the five priors in §4.1.4's table, and under \(\mathrm{Beta}(1,1)\) they are 0.0479 against 0.0504. The choice matters where the entry excludes more. §4.2 judges its H1 against the elicited prior instead, because that H1 asks whether belief moves toward an extreme, and literal conditioning is part of that movement.
- **What calling \(q_{\mathrm{lit}}\) "the literal listener" entails.**
  - The name makes \(q_{\mathrm{lit}}\) the counterpart of RSA's literal listener \(L_0\) (§1.2), and carries three stipulations:
    - \(\ell_0\) plays the part of RSA's world state prior \(P(s)\) (§3.2).
    - "Literal" means the entry applied to the prior at finite \(\Lambda\): a softened truth set, which coincides with \(L_0\)'s hard one only as \(\Lambda\to\infty\) (nbtc 4, Parts B and C).
    - Through the override stipulation, the literal meaning is itself defeasible: a sufficiently concentrated prior overrides the entry (§3.2; §4.1.5).
  - Contrast with RSA and wonky-world RSA. \(L_0\) excludes the states outside the truth set outright, so no prior overrides a literal meaning. Wonky-world RSA makes the prior defeasible against the utterance, through a latent choice between the elicited prior and a uniform fall-back that only the pragmatic listener reasons about (§1.3). Here the direction is reversed: the entry is defeasible against a fixed prior, and nothing in the network revises the prior.
  - Justification. \(q_{\mathrm{lit}}\) is what this network computes with its pragmatic part removed, so shifts measured from it are the network's own contribution. It coincides with \(L_0\) in the limit, which keeps the mass criteria comparable with RSA's. And in every probabilistic account the literal listener is computed from a prior and a stipulated semantics, not measured: the baseline is a modelling construct, and a shift claim is relative to it (cf. §2.5).
- **The lexical strength.** \(\Lambda=512\), because all entries hold under all five base world priors there (nbtc 4b). At \(\Lambda=8\), diffuse base world priors override *no* and *all*, so a result there would combine lexical override with the criteria.
- **The five base world priors.**
  - \(\mathcal N(0,1)\) in \(\zeta\), that is, \(s\) logit-normal: the stipulated default, symmetric about the scale's midpoint, unimodal, and positive at every node (§3.2; nbtc 4, Part D).
  - \(\mathrm{Beta}(1,1)\), flat in \(s\), which is not flat in \(\zeta\) (nbtc 4, Part D).
  - \(\mathrm{Beta}(1,3)\) and \(\mathrm{Beta}(3,1)\), a pair of skewed priors, low and high, each the other's mirror image under \(s\mapsto1-s\).
  - \(\mathrm{Beta}(64,1)\), read as delta-like: the family \(\mathrm{Beta}(\alpha,1)\) approaches a point mass at \(s=1\) as \(\alpha\to\infty\), and a literal point mass is not representable, since \(s\) lies in the open interval and \(\ell_0\) would be \(-\infty\) off the point (nbtc 4b; nbtc 6, Eq. 36). At \(\alpha=64\) the mode of \(\ell_0\) lies at \(\zeta=\log64=4.16\), inside the cell of *all* and clear of the grid ceiling, with 95.7 percent of the prior mass in the all-region; \(\Lambda=8\alpha=512\) is about \(2.7\,\Lambda_{\mathrm{crit}}\). It is the case in which the literal listener's mode lies inside the cell of *all*, where RSA's prior insensitivity bites (§1.3), and the only row in which the architecture changes the mode position outcome that literal conditioning gives (§4.1.4).
  - §4.1.5's \(\mathrm{Beta}(\alpha,1)\) plane extends the last row along the axis of concentration.
- **No elicited prior.** This evaluation is model-primitive: its priors are defined in the architecture's own terms, and none is taken from an elicitation. H1 permits this: the implicature of *some* is defined without reference to elicited data (§1.1), so whether the architecture produces it can be tested over families of priors. Degen et al.'s (2015) elicited priors, with which RSA's prior insensitivity was found, are not used, for the reasons of §2.5:
  - each is pooled from one slider response per participant, a spread of individual guesses rather than any listener's prior;
  - an elicited prior varies with the task that elicits it. On Degen et al.'s own items, a second task in their repository agrees with the first on the expected count but not at the all-state, the state §4.1's criteria turn on (§1.3). With their priors, H1 would be decided where the elicited prior is least stable.

  Using no elicited prior spares §4.1 the question of how one should be interpreted. The cost is that H1 is not tested on priors outside the families above. Elicited priors enter only in §4.2, on the ground stated there (§4.2.1).
- The settled field \(\varphi_S^\ast\) is read two ways (§3.6): by its mode, the delta read-out's statistic, and through the normalized read-out as \(q_H\), the counterpart of RSA's pragmatic listener \(L_1\) (nbtc 4, Parts C and D). Both are read-outs of where inference settles, compared as evidence about that settled state (cf. §2.5).
- RSA and wonky-world RSA are analytic baselines, not implemented competitors. §4.2, not §4.1, compares the architecture quantitatively with human data.

### 4.1.2 Evaluation criteria

- The target region under *some* is the cell of *all*, \(\zeta\ge\theta_L\), the Voronoi cell of the count \(n\) (§3.3; nb appdx. A). The mode criteria place the settled mode against it; the mass criteria take \(q\)'s mass over it, where it is called the all-region (nbtc 4, Part C).
- Write \(k^\ast\) for the grid node where \(\varphi_S^\ast\) is largest and \(k_0\) for the node where \(\ell_0\) is largest (nbtc 4, Part D).
  - **Mode position criterion**, the headline criterion: \(\zeta_{k^\ast}<\theta_L\). The settled mode lies outside the cell of *all*. It tests for the implicature.
  - **Mode shift criterion:** \(k^\ast<k_0\). The settled mode lies below the mode of \(\ell_0\), which under *some* is also the literal listener's mode and the tempered control's. It tests for the signature of strengthening.
  - **Mass position criterion**, auxiliary: \(q_H(\text{all}\mid\textit{some})<\tfrac12\).[^qmass]
  - **Mass shift criterion**, auxiliary: \(q_H(\text{all}\mid\textit{some})<q_{\mathrm{lit}}(\text{all}\mid\textit{some})\); with \(\Delta_{\textit{some}}=q_H-q_{\mathrm{lit}}\), the criterion is \(\Delta_{\textit{some}}<0\).
- The mode conjunction is the two mode criteria together, and the mass conjunction the two mass criteria together. The mass criteria are kept for comparison with RSA and other probabilistic accounts (§3.6). Neither mass criterion is sufficient alone: literal conditioning can satisfy the mass position criterion, and a downward mass shift can leave *all* the most probable single state. Meeting a criterion does not by itself establish the mechanism or the trajectory by which the implicature was reached.
- The mass criteria apply to \(q\)-masses after exponentiation. They do not inherit linear invariances of the settled field, and tempering changes them where it leaves the mode criteria unchanged (§3.6).
- Every result is conditional on the cell of *all*'s boundaries (cf. §2.5). The lower boundary is fixed by \(n\) through \(\theta_L\); the upper boundary is the grid half-width \(Z\). Both are stipulated. At the default \(n=10\) and \(Z=6\), the cell is \([\theta_L,Z]\).
- The flat base world prior, \(\mathrm{Beta}(1,1)\), illustrates the dependence on \(Z\): at \(\Lambda=512\) the mode position criterion and both mass criteria hold at \(Z=5\) and 6, and none of them holds from \(Z=7\) (nb appdx. A).
- Failure of the mode position criterion entails failure of the mode conjunction. Empirically, the mode position criterion and the mass position criterion agree on every configuration evaluated (121 of 121 cells of the plane; nbtc 6), so there its failure also coincides with failure of the mass conjunction; that coincidence is shown by simulation, not entailed.

### 4.1.3 Specification checks

- Report the numerical checks as a table: closed forms versus integrated dynamics, algebraic identities, Hessian and relaxation rates, local messages versus finite differences, and grid behaviour (nbtc 3 §8; nbtc 4, *Reporting statistics*).
- Express agreement relative to the stopping tolerance rather than as an isolated absolute error.
- Refining \(K\) stabilizes \(\mathbb E[s]\); widening \(Z\) at fixed spacing does not. \(K\) is therefore a resolution parameter, and \(Z\) a truncation that carries a substantive commitment (§§3.2 and 6.5; nbtc 3 §1; nbtc 4, Part C), both varied where they can be (cf. §2.5).
- What the commitment is: \(B\) is orthonormalized under the truncated grid's measure (§3.3), so widening \(Z\) re-projects the utility field and moves the settled mode, the mode position criterion's own left-hand side. Empirically, the growth of \(\theta_u^\ast\) with \(Z\) plays no part: the settled field is at the large-gain limit of Eq. (24) at every \(Z\), and holding \(\theta_u\) at its \(Z=6\) value changes no mode position. Extending the \(Z=6\) utility field onto the wider grid leaves the mode outside the cell; re-orthonormalizing the basis on the wider grid moves it in, and from \(Z=8\) the wider domain entering the projection adds to that (nb appdx. A).
- Results track the fine grid down to \(K=81\) and first differ at \(K=61\), but this does not establish a minimum node count because node placement and field resolution have not been separated (nb appdx. A).

### 4.1.4 Five base world priors at \(\Lambda=512\)

| Base world prior | \(\theta_u^\ast\) | Mode of \(\ell_0\) (\(s\)) | Settled mode (\(s\)) | Mode position | Mode shift | \(P_0\)(all) | \(q_{\mathrm{lit}}\) | \(q_H\) | \(\Delta_{\textit{some}}\) | Tempering | Utility | Mass shift | Mass position |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(\mathcal N(0,1)\) in \(\zeta\) | 1580.81 | 0.5000 | 0.9072 | Yes | No | 0.0016 | 0.0016 | 0.0088 | +0.0071 | +0.0175 | -0.0104 | No | Yes |
| \(\mathrm{Beta}(1,1)\) | 1521.48 | 0.5000 | 0.9168 | Yes | No | 0.0479 | 0.0504 | 0.0357 | -0.0146 | +0.0857 | -0.1003 | Yes | Yes |
| \(\mathrm{Beta}(1,3)\) | 1589.49 | 0.2535 | 0.8966 | Yes | No | 0.0001 | 0.0001 | 0.0091 | +0.0089 | +0.0065 | +0.0024 | No | Yes |
| \(\mathrm{Beta}(3,1)\) | 1499.37 | 0.7465 | 0.9168 | Yes | No | 0.1367 | 0.1368 | 0.0413 | -0.0955 | +0.0989 | -0.1943 | Yes | Yes |
| \(\mathrm{Beta}(64,1)\) | 1407.77 | 0.9852 | 0.9468 | Yes | Yes | 0.9568 | 0.9568 | 0.4351 | -0.5217 | -0.0586 | -0.4631 | Yes | Yes |

- **Mode results, the headline.** The mode position criterion holds under all five. Under the four diffuse base world priors the mode of \(\ell_0\), which is the literal listener's mode under *some*, already lies outside the cell of *all*, and the settled mode lies 19, 20, 27 and 11 grid nodes above it, so the mode shift criterion fails. Under \(\mathrm{Beta}(64,1)\) the mode of \(\ell_0\) lies inside the cell and the settled mode outside it, 11 nodes below: the mode conjunction holds, and the network changes the mode position outcome that literal conditioning gives. The margin is one grid node; on grids of 201, 401 and 801 nodes the settled mode stays outside (nbtc 4b). The directions are those of §4.1.0's additional finding.
- **Mass results, for comparison with RSA.** The mass position criterion holds under all five, and the mass shift criterion under \(\mathrm{Beta}(1,1)\), \(\mathrm{Beta}(3,1)\) and \(\mathrm{Beta}(64,1)\), so the mass conjunction holds under those three. No base world prior satisfies the mass shift criterion alone.
- The two read-outs agree on position under all five and part on shift under \(\mathrm{Beta}(1,1)\) and \(\mathrm{Beta}(3,1)\), where the all-region mass falls while the mode moves up. The mode conjunction therefore holds under one base world prior and the mass conjunction under three.
- Decompose \(\Delta_{\textit{some}}\) into tempering and utility contributions (nbtc 4, Part C). Where the mass conjunction holds, the utility contribution outweighs tempering. The utility contribution is negative under four base world priors and positive under \(\mathrm{Beta}(1,3)\).
- The positive mass shifts under \(\mathcal N(0,1)\) and \(\mathrm{Beta}(1,3)\) parallel RSA's anti-exhaustive direction, but tempering, rather than the world state prior acting through RSA's speaker model, produces them here.
- The mechanism is amplification. Relative to the tempered control,
  \[
  \varphi_S^\ast(\theta_u)-\varphi_S^\ast(0)=\frac{\theta_u}{2}B\varphi_u^\ast.
  \]
  As \(|\theta_u|\) grows, the network doubles the control field's component in \(\operatorname{span}B\) (nbtc 4, Part C, Eqs. 23–24; nb appdx. C §8). Under \(\mathrm{Beta}(64,1)\), doubling a negative width coordinate lowers both tails, including the all-region.

### 4.1.5 Lexical strength by the concentration of the base world prior

- On the \(11\times11\) grid over \((\alpha,\Lambda)\) of \(\mathrm{Beta}(\alpha,1)\) base world priors (nbtc 6), the mode of \(\ell_0\) lies inside the cell of *all* in 66 cells, and the settled mode lies outside it in 9 of those; the mode shift criterion holds in all 9. Over the whole grid the mode position criterion holds in 59 cells and the mode conjunction in 13.
- For comparison, the literal listener holds at least half its mass in the all-region in 77 cells, and the network moves 15 of those below one half; the mass shift criterion holds in all 15, and the 9 are a subset of the 15. The mass conjunction holds in 33 of 121 cells, from \((\alpha,\Lambda)=(1,512)\) to \((128,2048)\), and the mode conjunction's 13 are a subset of the 33.
- These counts are at \(Z=6\) and \(K=101\) (cf. §2.5). Across the half-widths \(Z=5\), 6, 7, 8 and 10 the mode position criterion holds in 77, 59, 26, 14 and 12 cells, the mode conjunction in 37, 13, 0, 0 and 0, and the mass conjunction in 68, 33, 0, 0 and 0 (nb appdx. A). The conditioned counts become empty from \(Z=7\), since a position criterion carried by the network entails its shift criterion.
- **Floors, the mode criteria first.** The mode position criterion's floor coincides with the mass position criterion's at every \(\alpha\): \(\Lambda=2\) at \(\alpha\le8\), then 64, 256, 512 and 1024 at \(\alpha=16\), 32, 64 and 128, and unreachable on the evaluated grid from \(\alpha=256\). Empirically, from \(\alpha=16\) to 128 it equals the override threshold. The mode shift criterion never holds at \(\alpha\le8\); its floor is 256 at \(\alpha=16\), 16 at \(\alpha=32\), and 2 from \(\alpha=64\). The mode conjunction's floor is therefore absent at \(\alpha\le8\) and 256, 256, 512 and 1024 at \(\alpha=16\) to 128 (nbtc 6).
- The mass shift and mass position criteria have opposing floors. As the base world prior sharpens, the mass shift criterion's floor falls because more all-region mass is available to remove, and the mass position criterion's floor rises because a stronger entry is required to overcome the base world prior. The two floors cross between \(\alpha=8\) and 16. The least \(\Lambda\) satisfying the mass conjunction forms a V across \(\alpha\); the mode conjunction keeps its right arm, set by the position criteria, and loses its left (nbtc 6).
- The override threshold is approximately
  \[
  \Lambda_{\mathrm{crit}}\approx\alpha\log(2n).
  \]
  The law is derived with the utility level severed and confirmed there within 4 percent (nbtc 6, Eq. 41): lexical strength must rise approximately linearly with the concentration of the base world prior, with a slope determined by predicate granularity. Empirically, re-learning \(\theta_u^\ast\) increases the measured slope by 36–45 percent relative to the tempered control.
- The band is reached by manipulating an unelicited lexical parameter (i.e. \(\Lambda\), lexical strength). Hence, the legality of this manipulation is and only is a consequence of the architecture's override stipulation (§3.2).

### 4.1.6 Where the conjunctions first hold, and integration cost

- Under \(\mathrm{Beta}(64,1)\) at \(\Lambda=512\), the mode position criterion and the mode conjunction first hold at \(|\theta_u|=2.024\), where \(\lambda_{\max}(H)=6.1\), and the mass conjunction at \(|\theta_u|=2.126\), where \(\lambda_{\max}(H)=6.5\) and the required timescale separation is 26. The slow rule crosses both values in one update, and all three hold from there to \(\theta_u^\ast\) (nbtc 4, Part C and *Integration cost and conditioning*; nbtc 4b).
- With the implemented tolerance, the slow flow halts at \(\theta_u=34.695\) after seven updates. The integrated dynamics satisfy the mode conjunction and the mass conjunction there, with a required separation of 4,823 (nbtc 4b).
- The asymptotic value is \(\theta_u^\ast=1407.77\). An inference there would require approximately \(3.98\times10^8\) integration steps and a separation of \(7.9\times10^6\) (nbtc 4, *Integration cost and conditioning*).
- Empirically, the mode conjunction and the mass conjunction therefore hold much earlier than the parameter reaches its asymptote. Later learning leaves them unchanged while making each inference more expensive.

## 4.2 Scale classes and Xiang et al. (2022)

### 4.2.0 Hypotheses

- **H1.** The model as instantiated by the present architecture predicts extreme-favouring behaviour in complete-scale adjectives, conditional on fitting \(\Lambda\). *Extreme-favouring* is this paper's term: belief moves toward the upper extreme of the scale, in the adjective's own orientation, relative to the elicited prior. Xiang et al. (2022) do not use it. Their term is *endpoint-oriented*, which they apply to the thresholds they reverse-engineer from truth-value judgements (their §4; §1.7.4). H1 is judged on the literal listener \(q_{\mathrm{lit}}\) against the elicited prior, in every condition: both absolute classes, both image types, at every \(n\) of the ladder (§4.2.1). Judging it on the literal listener is a qualitative decision, taken under the stipulations on elicitation stated in §4.2.1.
- **H0.** In some condition the literal listener does not move toward the upper extreme relative to the elicited prior.
- **What H1 is conditional on.** The class-to-entry map, which is a stipulation of the set-up (§4.2.1), and a lexical strength fitted per class. Two conjectures stand behind the set-up and neither is tested here. Conjecture I is the reason \(n\) and \(\Lambda\) are swept and fitted per class (§4.2.1; discussed in §5.3.1). Conjecture II concerns what form the classes' truth regions take; it is stated in §5.3.2, in the form the discussion arrives at. Neither is accepted or rejected.
- **What the results support.** H1 holds in all four conditions at every \(n\) of the ladder. In mean scale position the literal listener moves \(+0.67\) (shapes) and \(+1.41\) to \(+1.45\) (artefacts) in the maximum class, and \(+2.24\) to \(+2.26\) and \(+1.04\) to \(+1.07\) in the minimum class (nb appdx. F §4). This is apparent without simulation. The literal listener is the elicited prior reweighted by a factor that is smaller on the entry's excluded region, and in the adjective's own orientation that region lies at the lower end of the scale; so its mean position rises wherever the prior puts mass there. The simulation supplies the magnitudes. The data also move upward in all four conditions (\(+0.60\), \(+1.32\), \(+2.40\), \(+2.11\)), and so does the full network (\(+0.67\), \(+1.43\), \(+3.05\), \(+2.14\)) (§§4.2.3–4.2.4).

### 4.2.1 Set-up

- **Scope.** This evaluation concerns gradable adjectives, not quantifiers: the 96 items of Xiang et al. (2022), with their elicited priors. The relative class is not modelled. Its entry would need a context threshold that neither endpoint supplies, and the inventory has none, so its 40 items carry no prediction. What follows covers the two absolute classes, 56 items (nb appdx. F §2). As in §4.1, the architecture runs at \(m=2\).
- **The class-to-entry map.** Stipulated: maximum-standard ↦ \(\chi_{\textit{all}}\), minimum-standard ↦ \(\chi_{\textit{some}}\), each in the adjective's own orientation (nb appdx. F §1, Eq. F1). The ground is the two classes' standards, the maximal degree and a non-zero degree (§1.7.3). In the architecture these are the two entries anchored at the ends of the closed scale (*The threshold*, below). Xiang et al. assign no entry to a class: they reverse-engineer a threshold distribution from Experiment 2 (their §4). How this map relates to the form each class's truth region takes is taken up in §5.3.2.
- **The threshold.** \(\theta_L=\log(2n-1)\), a function of the number of atoms \(n\) the predicate resolves (§3.3; nb appdx. A, Eq. A5). It is defined so that the region *all* leaves open is exactly the Voronoi cell of the count \(n\), and the region *no* leaves open the cell of the count \(0\). The entries are therefore anchored at the two ends of the closed scale, and this anchoring is primitive to the architecture: it is its scale structure (§§3.2–3.3). Xiang et al. attribute the endpoint-oriented thresholds of closed-scale adjectives to a semantic convention. That convention coincides with the architecture's scale structure; the architecture does not add it. \(\theta_L\) itself is not a convention: it is fixed by the atomicity \(n\).
- **Why \(n\) and \(\Lambda\) are swept.**
  - \(n\) is the predicate's atomicity. The five-point measurement does not fix it, and for gradable adjectives it is unstable. The architecture clamps \(\varphi_L\), so \(n\) cannot yet vary within the model (§3.3: that \(\theta_L\) is learned is a conjecture the present architecture does not demonstrate). The sweep stands in for that variation. Whether the options a task offers can affect an unstable atomicity is a fair question, but the translation does not assume that they fix it.
  - \(\Lambda\) is lexical strength. Conjecture I, that predicates with unstable atomicity (Chierchia, 2010; §1.8) have weaker lexical strength (§5.3.1), is a claim about \(n\) and \(\Lambda\) together, so a comparison that did not vary both could not bear on it. That \(\Lambda\) may be varied at all rests on the override stipulation (§3.2).
  - Both are swept on powers of two: \(n\in\{2^2,\dots,2^7\}\) and \(\Lambda\in\{2^2,\dots,2^{10}\}\), at \(Z=6\). From \(n=2^8\), \(\theta_L\) is no longer below \(Z\) (nb appdx. F §2). The fit is located between the plane's neighbouring points and reported apart from the plane, one \((n,\Lambda)\) per class and not one per image type (nb appdx. F §3). These are the only fitted quantities in the paper.
  - Once \(\varphi_L\) is unclamped, the sweep is to be compared with the result of a model in which \(n\) varies; that comparison is left to future work.
- **How the architecture differs from Xiang et al.'s models**, to the extent that it bears on reading the results.
  - Xiang et al. test two Bayesian pragmatic models of the RSA family, LG and QF (§1.7.4). In LG the pragmatic listener infers the threshold; in QF the threshold distribution is a convention the speaker already knows. Both take the elicited prior as the listener's prior.
  - In the architecture no threshold is inferred and none is distributed: \(\theta_L\) is fixed once \(n\) is. No speaker is modelled within a trial. The utility level carries exposure statistics across trials (§§3.4, 5.2.1), not a speaker's reasoning about the current one. The fitted quantity is lexical strength, per class, not a rationality or a cost.
  - Two consequences for reading the results follow. First, the architecture has no counterpart of a threshold distribution: its entry's boundary is fixed, and a finite \(\Lambda\) softens the penalty, not the boundary's location. Second, \(R^2\) is computed as Xiang et al. compute theirs (nb appdx. F, Eq. F2), but the models set their thresholds by different means, so their statistics and these are not set side by side (nb appdx. F §2).
- **The five positions.**
  - Experiment 3 asks for a guess of the degree among five unlabelled images per scale (§1.7.4). On the absolute scales one extreme image is exactly degree zero, a straight nail or a plain circle. It is position 5 in the maximum adjective's orientation and position 1 in the minimum adjective's. The other extreme is not evidently the end of a closed scale, and the spacing of the images is not stated.
  - The mapping is partition R1 (nb appdx. F §2). The degree-zero image takes the Voronoi cell of its endpoint count at the given \(n\): \([1-\tfrac1{2n},1]\) in the maximum adjective's orientation and \([0,\tfrac1{2n}]\) in the minimum adjective's, exactly the region *all* keeps and *some* excludes. The other four positions take four cells of equal width over the rest of the scale. The partition is the elicited prior's support, uniform in \(s\) within each cell, and gives the read-out's five bins; Experiment 3's proportions are compared with the normalized read-out's mass in those bins.
  - Why this mapping. The degree-zero image is the one extreme the stimuli show to be a scale's end, so it takes the cell the architecture assigns to that end. The entry's boundary then falls on a cell boundary at every \(n\), so how the prior spreads within a cell does not decide how much of a cell an entry keeps. The far image is given no endpoint status, because the stimuli do not show it to be one. The four remaining cells are of equal width, because the spacing is not stated. Equally spaced images with nearest-neighbour cells, the alternative, would put the far image at the other endpoint.
  - Each minimum item's image set is its maximum antonym's in reverse order, so the two classes' partitions are one physical partition, mirrored. One image set, `curved_greenline`, drew no Experiment 3 response for either adjective and is scored nowhere, which leaves 155 rows in the maximum class and 115 in the minimum class (nb appdx. F §3).
- **Elicitation, and how the method differs from Xiang et al.'s.**
  - This paper's position (§2.5): an elicited response reports the state inference has reached when the response is made, not how it got there. The paper suspends its stance on whether an elicited prior matches the prior used in interpretation. Stipulations are declared, varied where they can be, and each result is stated with the stipulations it depends on.
  - Xiang et al.'s position: they enter Experiment 1's aggregate as their models' prior, with caveats of their own (§§1.7.4, 2.5). They read Experiment 3 as a posterior update conditioned on the utterance (their footnote 7), and they link Experiment 2's truth judgements to their models through two linking hypotheses (their §3.2).
  - The stipulations here. (a) The elicited prior is \(\ell_0\), a use that coincides with theirs but is declared as a stipulation under §2.5's suspended stance. The stipulation carries the doubt that led §4.1 to use no elicited prior (§4.1.1). Xiang et al.'s prior is also pooled from one response per participant, and so is a spread of individual choices rather than any listener's prior, a caveat they raise themselves (§2.5). The doubt is no weaker here than for Degen et al.'s prior: a slider task on the same image sets gave largely uniform priors (§2.5). §4.2 takes the prior as \(\ell_0\) nevertheless, because its data carry patterns that cannot be examined without them, among them the asymmetry between the two absolute classes (§4.2.4), and a comparison item by item requires a prior for each item. Every result below is conditional on that identification, to different degrees. H1 is a direction of movement that holds for any prior with mass on the entry's excluded region (§4.2.0). The fits and the mismatches could depend on the prior's shape, so the stipulation is varied once: every item is given one prior, uniform over the five positions, the case their slider task points to. The maximum class's fit is unchanged (0.992 against 0.993). The minimum class's full-network fit is 0.429 against 0.456 at the same \(n\) and \(\Lambda\), and 0.478 located again; by image type it is 0.069 under shapes and 0.824 under artefacts, against 0.094 and 0.879 (nb appdx. F §10). (b) Experiment 3's five proportions are compared with the settled belief's mass in the five cells of R1. The proportions pool one choice per participant, so the comparison assumes a choice drawn in proportion to that mass, whereas on Franke et al.'s (2016) analysis a single response tends to the mode of the belief (§2.5). Whether the task elicits a literal or a pragmatic judgement is not settled: a question about degree does not by itself call for a utility level. So the literal listener and the full network are both reported, with the tempered control where the decomposition needs it (§4.1.1). (c) H1 is judged on the literal listener against the elicited prior.
  - Beyond the differences the models entail, the method differs in four ways:
    - Xiang et al. assess their models by comparative fit, by-item \(R^2\) against Experiments 2 and 3, first at \(\lambda=3\) and cost 2 and then over 110 settings (their §3). Here the hypothesis is qualitative, a direction of movement judged against the elicited prior, and \(R^2\) describes fit and where it lies in \((n,\Lambda)\); it is not the test.
    - They fit pragmatic parameters shared across classes. Here a lexical pair, \((n,\Lambda)\), is fitted per class, because Conjecture I is about those.
    - They compare one read-out, the pragmatic listener's posterior, with Experiment 3. Here two are compared, because the nature of the task is not settled.
    - They use Experiment 2 to reverse-engineer a threshold distribution and to build a model with semantic thresholds (their §4). Here the threshold is fixed by \(n\), and Experiment 2 enters only through the antonym relation below.
  - Everything in this section is conditional on stipulations (a) to (c) about how the elicited data are interpreted.
- **The exposure ensemble.** Each entry is paired with its kernel, \(\{\chi,\ker\chi\}\), as §3.4 stipulates for any entry (nb appdx. D §1). For \(\chi_{\textit{some}}\) the kernel is \(\chi_{\textit{no}}\); for \(\chi_{\textit{all}}\) it is a field that no utterance of the inventory names. The ensemble is the inventory's, not the experiment's: in Xiang et al.'s design no participant saw both adjectives of an image set (§1.7.4). For the two absolute classes, the antonym paired with each item in the experiment coincides with that kernel. This is a consequence of one \(\theta_L\) fixing both endpoints, not a general claim about antonymy (nb appdx. F §2).
- **The antonym relation.**
  - What the architecture predicts: at every \(n\) of the ladder, \(\chi_{\textit{some}}\) is the reflection \(s\mapsto1-s\) of \(\ker\chi_{\textit{all}}\), node for node. On one physical scale, a minimum adjective's truth region is therefore exactly its maximum antonym's excluded region, and every degree falls in exactly one of the two. The two regions are complementary; in the terms of §1.7.2 the pair are contradictories, as *all* and *not all* are. Read at the five positions of R1, the truth values of a maximum adjective and its minimum antonym sum to 1 at every position. The prediction is apparent without simulation. Both full and empty are maximum-standard, so for that pair the architecture predicts contraries, as *all* and *no* are: a sum of 1 at the two ends and 0 between (nb appdx. F §8).
  - Experiment 2 contradicts it. Mean truth judgements, read as the truth value of the image's cell (a linking stipulation), sum to 1.01 at the shared endpoint but fall below 1 beneath it. In the maximum adjective's orientation, positions 1 to 4 sum to 0.93, 0.87, 0.84 and 0.80 under shapes, and 0.96, 0.76, 0.63 and 0.56 under artefacts. Images there are judged neither: at position 4 under artefacts, the maximum adjective is judged true at 0.10 and the minimum at 0.46. The gap comes from the minimum adjective, whose truth falls off toward the shared endpoint. The full–empty pairs are within 0.05 of their prediction except at position 4, where they sum to 0.18 (shapes) and 0.34 (artefacts) (nb appdx. F §8).
  - **Individual responses.** Each participant judged all five images of an item, so each response gives a cut. In the adjective's own ordering, 91 to 100% of responses, by class and image type, are true from a cut up to the top. A test of unimodality rejects a single place for the cuts of 10 of the 24 minimum items and of none of the 72 others: for those minimum items the cuts lie just above zero and at the top. The second place comes from 23 participants, 9 of 56 under shapes and 14 of 57 under artefacts, who mark only the top image for at least half their minimum items, and for 95 to 100% of their relative items. Without them the test rejects a single place for no item, and the sums at positions 1 to 4 are 0.98, 0.97, 0.95 and 0.93 under shapes and 0.99, 0.97, 0.87 and 0.77 under artefacts. Under shapes the gap comes almost wholly from these participants; under artefacts part of it remains (nb appdx. F §11). How their responses are to be read is left open (§5.3.2).
  - Whether each class's posterior follows its own truth judgements, and how a minimum adjective's judgements fare when read through its antonym, are reported in §4.2.6.

### 4.2.2 Where the fit lies

- \(R^2\) is computed over item-by-position rows at every \((n,\Lambda)\) of the ladders. The fit is then located between the plane's neighbouring points, with a band: the points within 0.005 of the located maximum, the width the search resolves. Each located coordinate is read as interior, at the ladder's end, flat over the searched range, or with its band reaching the searched range's edge; only an interior coordinate is bounded on both sides by the data (nb appdx. F §3).
- **Maximum class.** Both read-outs reach \(R^2=0.993\): the full network at \(n=16\), \(\Lambda=7.22\), and the literal listener at \(n=128\), \(\Lambda=7.75\). Neither fit is located. For both, \(n\) is flat over the searched range, and the \(\Lambda\) band reaches the upper edge of the searched range. Every cell of the plane with \(\Lambda\ge16\) reads 0.992 for both read-outs at every \(n\). Below that, the full network falls away at large \(n\): at \(n=128\) it reads 0.829 at \(\Lambda=8\) and 0.276 at \(\Lambda=4\). The data are consistent with the hard entry of the \(\Lambda\to\infty\) limit and put only a lower bound on \(\Lambda\) (nb appdx. F §4).
- **Minimum class, full network.** \(R^2=0.456\) at \(n=4\), the ladder's end, and \(\Lambda=23.11\), an interior value with the band 21.72 to 26.91. In the plane, the row \(n=4\) reaches 0.446 at \(\Lambda=32\), while the row \(n=128\) is still rising at the top of the ladder, 0.342 at \(\Lambda=1024\) (nb appdx. F §4).
- **Minimum class, literal listener.** \(R^2=0.119\) at \(n=9\), with \(\Lambda\) flat over the searched range, 32 to 128. In the plane it reads 0.104 to 0.112 at every \(n\) for every \(\Lambda\ge8\) (nb appdx. F §5).
- **At the located fit**, the two steps between the literal listener and the full network (nb appdx. F §4):
  - In the minimum class, the literal listener reaches 0.108, the tempered control 0.253 and the full network 0.456. Tempering earns 0.146 and the utility level 0.203.
  - In the maximum class all three reach 0.990 to 0.993, so the entry alone accounts for the fit.
  - Pooled over both classes, the full network reaches 0.859, the tempered control 0.831 and the literal listener 0.769. The two classes are fitted very differently, so the pooled figure is reported beside the per-class figures, not in place of them.
- **Half-width.** At the located fit, the maximum class reads 0.992 to 0.993 at every \(Z\) from 5 to 10. The minimum class reads 0.418 at \(Z=5\), 0.456 at \(Z=6\) and 7, and 0.459 and 0.460 at \(Z=8\) and 10 (nb appdx. F §3).
- Empirically, then, the maximum class fixes neither \(n\) nor \(\Lambda\) from above, while the minimum class's full-network fit lies at the smallest \(n\) of the ladder with a finite \(\Lambda\). What this means for Conjecture I is not decided here (§5.3.1).

### 4.2.3 Matches

- **The class-to-entry map.** The map is what the data also suggest: each absolute class's measured profile is the profile of the entry the map assigns it. The maximum class's mass sits in the top cell: 0.960 under shapes and 0.929 under artefacts. The minimum class's is spread over every cell but the bottom one, which holds 0.019 and 0.015, the region \(\{\zeta\le-\theta_L\}\) excludes (nb appdx. F §4).
- **Movement toward the upper extreme (H1).** The literal listener, the full network and the data all move up the scale from the elicited prior in all four conditions (§4.2.0; nb appdx. F §4).
- **The sign of the image-type difference, for the full network.** In the minimum class the measured mean position is lower under shapes than under artefacts, by \(-0.83\). The full network's difference has the same sign, \(-0.20\). In the maximum class the data, the literal listener and the full network are all near zero: \(+0.09\), \(+0.03\) and \(+0.05\) (nb appdx. F §4).
- **The minimum class's displacement under artefacts, for the full network.** It moves \(+2.14\) from the elicited prior, where the data move \(+2.11\) (nb appdx. F §5).
- The full–empty pairs are near the contraries the architecture predicts (§4.2.1).

### 4.2.4 Mismatches

- **The minimum class's fit.** The full network reaches 0.456 and the literal listener 0.119, against 0.993 for the maximum class (§4.2.2). Split by image type, the full network's \(R^2\) is 0.094 under shapes and 0.879 under artefacts. The measured profile has its global maximum at position 3 under shapes and at position 5 under artefacts. The literal listener's is at position 3 in both conditions, and the full network's at position 5 in both. Each read-out matches one condition's global maximum and not the other's (nb appdx. F §5).
- **The image-type difference in the minimum class.** The data give \(-0.83\). The full network gives \(-0.20\), the right sign and about a quarter of the magnitude. The literal listener gives \(+0.08\), the opposite sign. The elicited priors differ by \(-1.12\) (nb appdx. F §5).
- **The gap between the classes.** Measured, the maximum class sits \(+1.33\) above the minimum under shapes and \(+0.41\) under artefacts. The literal listener gives \(+1.56\) and \(+1.61\), nearly the same in both conditions, and the full network \(+0.75\) and \(+0.50\). The elicited priors are \(+3.13\) and \(+1.21\) apart. All four orderings agree; the spans do not (nb appdx. F §5).
- **The minimum class's displacement from the prior.** The literal listener stays short of the data in both conditions: \(+2.24\) against \(+2.40\) under shapes, and \(+1.05\) against \(+2.11\) under artefacts. The full network overshoots them under shapes, \(+3.05\) (nb appdx. F §5).
- **The antonym relation.** The complementary truth regions the architecture predicts for a maximum adjective and its minimum antonym are contradicted by Experiment 2 (§4.2.1). Beyond the truth regions, the minimum class's posterior departs from its own truth judgements, and the maximum class's does not (§4.2.6).

### 4.2.5 Reach of the utility level

- **The sign of \(\theta_u^\ast\) is fixed by the base world prior.** For an ensemble \(\{\chi,\ker\chi\}\), \(\sum_y\varphi_{L,y}=\Lambda\mathbf 1\), and the lexical term cancels from the aggregate drive against \(B^{\mathsf T}W\mathbf 1=0\), so \(\sum_yc_y=2B^{\mathsf T}W\ell_0\) (nb appdx. F, Eq. F3). By Eq. (B2), and under the coupling condition stipulated in §3.3, the sign of \(\theta_u^\ast\) is therefore independent of \(n\), of \(\Lambda\) and of the current entry. This is apparent without simulation; the simulation confirms it to \(1.9\times10^{-12}\) over six \(n\), four \(\Lambda\) and all 54 scored items (nb appdx. F §6).
- **The sign follows the prior, item by item.** At the located fit, every minimum item's \(\theta_u^\ast\) is negative (medians \(-144.8\) under shapes and \(-168.7\) under artefacts). Every maximum item's under shapes is positive (median \(+20.9\)), and the maximum items under artefacts split, 7 negative and 9 positive (median \(+23.8\)). \(\lvert\theta_u^\ast\rvert\) diverges near nb appdx. B's degenerate ray and reaches 967.7 here, so medians and sign counts are reported, not means (nb appdx. F §6).
- **The sign does not reach the belief.** The settled field lies within \(1.7\times10^{-2}\) (shapes) and \(1.0\times10^{-2}\) (artefacts) of the large-gain limit of Eq. (24) in the minimum class, and within \(3.3\times10^{-2}\) and \(9.3\times10^{-2}\) in the maximum class. That limit is the same from either sign, and scoring it instead of the settled field changes no condition's \(R^2\) in the third decimal (nb appdx. F §6).
- **The utility level's displacement**, measured from the tempered control in mean scale position. In the minimum class it is \(+0.58\) under shapes and \(+0.83\) under artefacts, while the data lie \(-0.08\) and \(+0.80\) from the tempered control. The tempering's own step, from the literal listener to the tempered control, is \(+0.23\) and \(+0.25\). In the maximum class the two steps nearly cancel: the tempering's is \(-0.06\) and \(-0.22\), and the utility level's \(+0.06\) and \(+0.20\) (nb appdx. F §6).
- **Parity.** At every \(n\) of the ladder, the maximum and minimum entries have identical tilt and differ only in the sign of the even, width coordinate (nb appdx. F §7). This parity relation, rather than a fitted trend, links complete-scale orientation to the utility basis.

### 4.2.6 The antonym flip

- **The flip.** Every minimum adjective in the set has a maximum antonym on the same images: *bent* and *curved* with *straight*, *open* with *closed*, *striped* and *spotted* with *plain*, and *bumpy* with *smooth*. Positions are ordered in each adjective's own orientation, so a minimum item's scale is its antonym's read in reverse, and its degree zero is the image at which its antonym is maximal. The elicited priors follow suit: each minimum item's prior is its antonym's in reverse order (largest difference 0.000; nb appdx. F §9). A maximum adjective's truth region contains its own upper endpoint. Under the class-to-entry map, a minimum adjective's truth region is everything but its own zero point, the endpoint at which its antonym is true. Only the minimum class therefore involves the flip, the step by which a truth region is the complement of an endpoint read in reverse. *Full* and *empty*, both maximum-standard, reverse orientation without changing class, and serve as a control.
- **Each class against its own truth judgements.** This comparison is between data and data; no model enters it. For each item, an empirical literal listener is built from the elicited prior and the item's own Experiment 2 judgements: the prior times the mean truth judgement at each position, normalized over the five positions. Reading a mean judgement as a truth value is the linking stipulation of the antonym relation (§4.2.1). Against Experiment 3, over item-by-position rows, the empirical literal listener reaches \(R^2=0.995\) (shapes) and 0.960 (artefacts) in the maximum class, and 0.196 and 0.261 in the minimum class. By adjective, every maximum adjective reaches 0.92 to 1.00, *full* (0.987) and *empty* (0.997) included, and every minimum adjective 0.00 to 0.57 (nb appdx. F §9).
- **The direction of the departure.** In mean scale position, the measured posterior lies above the empirical literal listener for every minimum adjective, by \(+0.30\) (*spotted*) to \(+0.70\) (*bent*), and slightly below it for every maximum adjective, by \(0.03\) to \(0.13\). Pooled by image type, the minimum class's posterior lies \(+0.30\) above its empirical literal listener under shapes and \(+0.78\) under artefacts (nb appdx. F §9).
- **Through the flip.** If a minimum adjective's truth value were the complement of its antonym's, it would be \(1-\mathrm{TVJ}_{\max}(6-k)\) at position \(k\). An empirical literal listener built that way reaches \(R^2=0.244\) under shapes and 0.062 under artefacts, against 0.196 and 0.261 from the minimum adjective's own judgements. Built the other way round, from the minimum antonym's judgements, the maximum class's reaches 0.996 and 0.655, against 0.996 and 0.949 from its own; these figures are over the 11 and 12 antonym pairs, so *full* and *empty* are not among them. Neither the minimum adjective's own truth judgements nor its antonym's, read through the flip, account for its posterior (nb appdx. F §9).
- **What the departure is bound to.** It is bound to the minimum standard, not to the reversal of orientation: *full* and *empty* reverse orientation, and both lie at their empirical literal listeners. The data cannot separate it further. Every minimum adjective in the set has a maximum antonym on the same images, so no minimum item comes without a flip.
- **What it means for the architecture.** In the architecture the flip is exact: \(\chi_{\textit{some}}\) is the reflection of \(\ker\chi_{\textit{all}}\) under one \(\theta_L\) (§4.2.1), so the architecture cannot produce Experiment 2's gap between antonyms. The direction of the minimum class's departure, upward beyond its literal listener and with no counterpart in the maximum class, is the direction in which the tempering and the utility level move the settled belief (§§4.2.4–4.2.5). The empirical literal listener and the architecture's are built differently, so only the directions are compared. Whether the minimum class's departure arises at the flip, and what mechanism would act there, is taken up in §5.1.
- **Caveats.** Each adjective has three to eight items. Experiments 2 and 3 were run with different participants. A mean truth judgement treated as a soft truth function is itself a literal listener marginalized over the population's thresholds, so the empirical literal listener is not any one participant's. The departure does not depend on the 23 participants of §4.2.1: without them the minimum class's posterior lies \(+0.28\) (shapes) and \(+0.88\) (artefacts) above its empirical literal listener (nb appdx. F §11).


[^empirical]: "Empirical" in this paper qualifies what could not have been known by reasoning alone. Human data (§4.2) and simulation results are empirical in this sense alike; where the difference matters, the text says which.

[^qmass]: \(q\) names the posterior over situations, the counterpart of RSA's listeners: \(q_H\) of the pragmatic listener \(L_1\), \(q_{\mathrm{lit}}\) of the literal listener \(L_0\) (§1.2). Written as \(q\), the posterior is read out as mass, the normalized exponential of the settled field (§3.6; nbtc 3 §4, item 5, Eq. 12), and the criteria on that read-out are the mass criteria.

---

# 5. Conjectures regarding an additional level

## 5.0 The conjectures

- This section states four conjectures. The evaluations of §4 were not designed to test them; one prediction of Conjecture II has since been checked against Experiment 2's individual responses (§§4.2.1, 5.3.2). Each is stated with what it rests on and with what remains to be derived for it.
- **Conjecture I.** Predicates with unstable atomicity have weaker lexical strength (§5.3.1).
- **Conjecture II.** In its own ordering, an adjective of any class is true from a cut up to the top of its scale, and the classes differ in where the cut lies (§5.3.2).
- **Conjecture III.** An adjective and its antonym occupy the same scale without partitioning it (§5.3.3).
- **Conjecture IV.** An entry of the type of a quantifier requires a settled literal reading to be lexicalized, and an adjective does not; the O corner, *not all*, has no such reading (§5.3.4).
- Conjecture I concerns the lexical level of the present architecture. Conjecture III is denied by the present architecture, in which an antonym pair partitions the scale (§5.1.3). Conjectures II and IV are stated in terms of an additional level, the alternatives level, which §5.2 specifies and which is not implemented. §5.1 locates the asymmetry that this level is one way of resolving.

## 5.1 The problem of asymmetry between zero and one

### 5.1.1 Zero, one, and a scale's identity

- **Zero and one.** Zero and one are the two endpoints of a scale. An adjective and its antonym occupy the same scale, the same degrees along the same dimension, and order it in opposite directions (Kennedy & McNally, 2005, p. 351). What makes the scale shared is its identity, not the presence of both adjectives in one ensemble during inference. In its own ordering, a minimum-class adjective is true above zero and a maximum-class adjective is true at one. The reflection \(R\colon s\mapsto1-s\) exchanges the two, so an asymmetry between the two classes is an asymmetry between zero and one. For a minimum adjective and its maximum antonym, the one's zero and the other's one are the same degree, the absence of the substance the scale measures. Whether such a pair partitions the scale is the subject of Conjecture III (§5.3.3).
- **What a scale's identity is.** A scale can be identified in more than one way, and each way is well defined once it names the maps under which two scales count as the same. For a set of degrees the maps are the bijections; for an order without a direction, the monotone bijections, increasing or decreasing, which for an interval are also the homeomorphisms; for an order with a direction, the increasing bijections; and for a scale with a metric, the isometries. A notion is well defined under an identity when those maps preserve it.
  - An entry's truth region, its kernel, and whether two entries partition the scale need only the set.
  - Whether a truth region is open or closed, and whether two cuts coincide, need the order without a direction.
  - Which endpoint is zero needs the direction. Under the order without a direction the reversal is an isomorphism and exchanges the endpoints, so nothing can be said of zero that is not said of one.
  - The reflection \(R\) and the mirror image of a cut need the metric, which the architecture's grid supplies.

### 5.1.2 Two reversals and the flip

- **Two reversals.** The truth values and the scale each have a reversal. On \(\{0,1\}\) it is negation, \(\neg\), which exchanges 0 and 1. On \([0,1]\) it is the reflection \(R\). \(\{0,1\}\) is the two-element Boolean algebra. Its dual is the algebra in which conjunction and disjunction change places, as do 0 and 1, and negation is a dual isomorphism: it carries the algebra onto its dual (Givant & Halmos, 2009, pp. 20–22, 100). Negation is the only map that does, since the one other bijection of \(\{0,1\}\) is the identity. The scale is not a Boolean algebra: it is a chain in which only 0 and 1 have complements. Many maps reverse its order, and \(R\) is the one among them that also preserves distances and midpoints. Each reversal is a homeomorphism, a map continuous in both directions, provided that every set of truth values counts as open.
- **The flip.** A lexical entry assigns a truth value to each degree, so it is a map \(\chi\) from the scale to the truth values. The flip sends \(\chi\) to \(\neg\circ\chi\circ R\): reverse the scale, then negate. In the architecture, a minimum adjective's entry is its maximum antonym's entry, flipped, at every \(n\) (§4.2.1).

### 5.1.3 Locating the asymmetry by elimination

- **The architecture is symmetric under the flip.** The grid and its measure are unchanged by \(R\), the two columns of the utility basis have definite parity (nb appdx. C), one \(\theta_L\) fixes both endpoints, and a minimum item's elicited prior is its antonym's reversed (§4.2.6). A minimum item is therefore its antonym's item, reflected, under the kernel of its antonym's entry. On the shared scale the flip leaves negation alone, so in the architecture an antonym pair is \(\{\chi,\ker\chi\}\) and partitions the scale. The partition follows from the single \(\theta_L\) (§4.2.1), not from antonymy, and Conjecture III denies it (§5.3.3). One consequence is that the reflected O corner, \(\{1\}\), is as representable as \(\{0\}\); why no language has a word for that corner is the subject of Conjecture IV (§5.3.4). Two things are not mirrored. One is \(\mu_u\), the terminating prior, whose sign does not reach the belief here (§4.2.5). The other is the pair \((n,\Lambda)\) fitted per class, which belongs to the comparison and not to the architecture (§4.2.2).
- **The argument.** Whatever a model computes from structure the flip preserves, it computes for a flipped item as the flip of what it computes for the original. A model symmetric under the flip therefore cannot treat a maximum adjective and its minimum antonym differently, except in ways the flip itself carries over. An asymmetry observed between the two is thereby located: it rests on some structure the flip does not preserve. That the flip is a homeomorphism says little by itself, because a homeomorphism preserves only which sets are open. The argument's force comes from how much more \(R\) preserves: distance, midpoints, uniform measure, and the order up to a consistent reversal. Few structures are left to look at.
- **Which asymmetry.** §4.2 found two.
  - The minimum class's posterior departs from its own truth judgements, and the maximum class's does not (§4.2.6). This asymmetry does not require a broken symmetry. The flip does not preserve the size of a truth region: it sends a region of measure \(r\) to one of measure \(1-r\). A maximum adjective keeps the endpoint's cell, and literal conditioning leaves nothing further to settle. Its flip keeps everything but one cell. The architecture, whose flip is exact, produces the direction of this asymmetry (§§4.2.4–4.2.5).
  - The truth regions of a maximum adjective and its minimum antonym are not complementary: some images are judged neither (§4.2.1). A model symmetric under the flip cannot produce this. It is the asymmetry the argument locates.

### 5.1.4 First candidate: truth and falsity are not interchangeable

- **Affirmability.** In Boolean logic whatever is not false is true, and some statements are true only vacuously. To affirm a statement asks for more: that it is not false does not suffice to affirm it as true. Affirmability can be mapped to Boolean logic and is not reduced to it. Negation is a dual isomorphism only if truth and falsity are treated alike, and on this view they are not.
- **Two formal accounts.** Vickers's (1989) affirmative and refutative assertions and supervaluation (Chierchia, 2010) each give a formal account of such a distinction (§1.8). What follows uses Vickers's terms, and no choice is made between the two accounts.
- **The two classes.** On this reading a maximum adjective and its minimum antonym are assertions of different kinds. On a continuous scale a maximum adjective is true at the endpoint alone. Like Vickers's example of a height of exactly six feet, it can be refuted and never affirmed, and its truth region is closed, with no interior. A minimum adjective, true of whatever exceeds its zero, is affirmative, with an open truth region.
- **The boundary.** In topological terms, only \(\{\text{true}\}\) is then an open set of truth values, and negation is not continuous. If each adjective is read affirmatively, what can be affirmed of each is an open region, and the two regions omit the boundary between them. At a finite resolution the endpoint's region has a width, and so does the boundary that belongs to neither adjective.
- **In the architecture.** The architecture's grid makes every cell both open and closed. That erases the distinction, which is why its flip is exact.

### 5.1.5 Second candidate, and how the two relate

- **Second candidate: the two cuts are not mirror images.** \(R\) sends a cut at \(t\) to a cut at \(1-t\). With one \(\theta_L\), a maximum adjective's cut and its minimum antonym's are reflections of each other, so on the scale they share they are the same cut seen from its two sides. If the two cuts are fixed separately they need not coincide, and the degrees between them belong to neither adjective. This candidate changes nothing about truth values.
- **How the candidates relate.** Either suffices for a gap between antonyms. The first places the gap at the boundary and gives it the width of the resolution. The second gives it whatever width separates the cuts. Nothing prevents a model from having both: two separate cuts are two open regions with a region of positive width between them. Whether the two are essentially the same solution is left open (§5.3.2).
- **What the data add.** The gap comes from the minimum adjective, whose judged truth falls off toward the shared endpoint, while the maximum adjective is judged true at the endpoint image only. The gap spans several positions and is wider under artefacts (§4.2.1). Under shapes it comes almost wholly from 23 participants who mark only the top image; under artefacts part of it remains without them (§4.2.1). Neither candidate predicts its width. *Full* and *empty*, both maximum-standard, are related by \(R\) alone, without negation, and they lie near the contraries the architecture predicts (§4.2.1). Every minimum adjective in the data has a maximum antonym on the same images, so the data cannot separate the flip from the minimum standard (§4.2.6).
- **No position is taken** between the candidates. §5.2 introduces an alternatives level and identifies it as one resolution of the asymmetry (§5.2.5), and Conjecture II connects the two candidates (§5.3.2).

## 5.2 The proposal: an additional level representing alternatives

### 5.2.1 The present gain

- The learned gain \(\theta_u^\ast\) depends on the exposure ensemble, but it is shared across trials and consulted identically for each current utterance. Any implicature produced through this route is conventionalized across exposure rather than computed through current alternatives.
- Within a trial, the lexical field depends only on the observed utterance, the utility level reaches the belief only through \(\varphi_u\), and the objective contains no unobserved utterance. These facts establish the absence of explicit within-trial competition in the present architecture, not in human processing.
- Alternative accessibility behaves like an exposure-sensitive quantity, whereas contextual relevance governs inference rates (Ronai & Xiang, 2024; §1.6). The present architecture can encode exposure across trials in a learned weight but cannot encode contextual relevance within a trial.
- Levinson's (2000) default generalized conversational implicatures are the nearest precedent for an inference that is not recomputed from scratch. They still differ from the present gain, because they remain keyed to an alternative set at the utterance and are defeasible within the trial (§1.6).

### 5.2.2 Design: one opposition per level

- **The design.** The flat three-member inventory is replaced by a cascade of complementary pairs. Each level holds a pair, and only a pair, of entries, each the kernel of the other (§3.4). Each level then contains one opposition, and the utility level requires one dimension, \(m=1\).
- A binary opposition can be represented by one log-odds coordinate. Complementation becomes an affine, order-reversing map \(x\mapsto c-x\), so no softmax normalization over alternatives is required.
- Affine maps preserve the concavity proof if every new direction has a finite-variance anchor. An unanchored direction would remain flat. The alternative cut may not keep this property: if the lexical cuts attract it, \(\mathcal F\) need not be concave in \(\theta_A\) (§5.3.2).
- The mass position criterion is already binary: \(q_H(\textit{all}\mid\textit{some})<1/2\) is equivalent to negative log-odds for the all-region against its complement. A level representing that opposition could report the criterion through the sign of one unit rather than through a global normalization.
- This saving is partial. The cell log-odds still requires sums within the two regions unless the level directly represents the aggregate. The mass shift criterion also remains a comparison between two normalized beliefs and has no corresponding one-unit form.
- What becomes of tilt and width (§3.5) is a conjecture, not a derived result. Within one level of three utterances, a single utility dimension either loses one of the two coordinates or fuses them in a ratio its column fixes (nb appdx. C §§5–6, 9). In a cascade, each opposition is carried by the log-odds unit of its own alternatives level. The conjecture is that tilt and width become patterns across those units: shifting the log-odds at the cut \(-\theta_L\) and at the cut \(+\theta_L\) towards the same end is a tilt, and shifting both outwards, or both inwards, is a change of width. Because the log-odds units are states inferred within the trial rather than learned gains, width would then be settled within the trial rather than fixed by a column. Whether the units' effects compose this simply depends on what remains to be derived (§5.4).

### 5.2.3 The alternative as a cut

- **Binarity: two examples.** By construction an alternative set has two members: a meaning \(u'\) of the utterance \(u\), and its negation \(\neg u'\), the alternative. What varies is how \(\neg u'\) is solved.
  - *Mary came.* The example is not a case of scalar resolution; it shows that a compound expression admits several solutions. With negation on the predicate, the alternative is *Mary did not come*, or *Mary left*. With negation on the subject, it is *someone else came*. With negation on both, it is *someone else did not come*. Each solution is still a single alternative.
  - *Some.* Scalar resolution needs negation along one axis only, the scale. The alternative still has more than one solution, and each is a position of the alternative cut \(\theta_A\), which for *some* is the upper end of the resolved region. The cut is inclusive: the region contains the degree at which the cut sits. If the alternative is *all*, \(\theta_A\) lies below \(+\theta_L\), and *some* is interpreted as \([-\theta_L,\theta_A]\), with *all* excluded. If it is *not all*, \(\theta_A\) sits at \(+\theta_L\), and *some* is interpreted as \([-\theta_L,\theta_L]\), with *all* admitted. Both are valid interpretations of *some*.[^ignorance]
  - *A third solution.* The alternative can also be solved so that the negation takes in both *all* and *not all*, as the third solution for *Mary came* negates both constituents. The cut then sits at \(-\theta_L\), and the resolved region is false everywhere on the scale. This is not a contradiction: at high lexical strength, whatever the solution of \(\theta_A\), the alternatives level does not readmit the region below \(-\theta_L\), which the lexical level excludes. The conjecture is that the utility level resists this outcome, to be verified when the dynamics of the alternatives level are derived (§5.4, item 7).
  - *Where the cut sits.* The structure does not force the negation to cut at *all*. It could cut at any point of the domain on which the entry is true. Cuts that are not lexicalized are hard to obtain in inference, so the cut usually falls at a lexicalized one. There are exceptions: with some effort, *some* can be read as not (*most* and *all*), a cut at *most*. How accessible a cut is belongs with exposure (§5.2.1), and what anchors the cut within a trial is not derived (§5.4, item 7). The cut as a state is the subject of Conjecture II (§5.3.2).

### 5.2.4 Motivations from the design: locality and complexity

- Four considerations motivate the design, on grounds of unequal strength. Each is stated with its ground and with how far that ground can be relied on. Two are properties of the design and are stated here; two are findings of the evaluation (§5.2.5).
- **Locality.** *Ground.* The result is derived: one opposition per level requires one utility dimension (§5.2.2), and at \(m=1\) the plasticity rule is local (nb appdx. B). Binary branching is therefore the route this paper proposes to remove the departure of §3.4: one cut per level, and one gain for the architecture. *How far it holds.* The result concerns the present learning rule at \(m=1\), for a fixed pair. The alternative of an entry can be solved in more than one way (§5.2.3), and the claim requires that the solutions be positions of one cut, taken one at a time, not entries held together at a level. That one column serves the pair at every position of the cut is not derived, and neither is that a cascade's composed maps preserve the result (§5.4, items 2 to 4, 6 and 7). Two further routes are available: giving each utility unit its own gain, and equalizing untied gains by local means. It has not been tested whether the second route transfers to units with different profiles (§3.4).
- **Complexity.** *Ground.* The ground is a conditional design argument. Complexity is the same problem as locality, seen from its other side. Locality limits what a unit computes to its own afferents, and so bounds the work done at a level, as locality conditions do in other literatures (§2.3); the complexity argument asks how many such levels a resolution needs.
  - Scalar resolution is treated as a negative search over the scale. Semantic content excludes a region, and pragmatic strengthening would exclude again within the remaining domain.
  - The search space contains \(n+1\) distinguishable states. The inventory at a level determines the branching factor.
  - A cascade of balanced binary cuts would resolve the scale in \(O(\log n)\) levels, provided that each level performs bounded work and cuts remain balanced at every depth.
  - *How far it holds.* The argument is neither a derived bound nor an empirical result. The current inventory \(\langle\textit{no},\textit{some},\textit{all}\rangle\) does not demonstrate the logarithmic saving, because its two cuts remove endpoint cells and leave the interior unresolved. An inventory containing *most*, whose threshold lies at the log-odds midpoint, is the first relevant test of a balanced interior cut.

### 5.2.5 Motivations from the evaluation: the asymmetry and consistent strengthening

- **The asymmetry between antonyms.** *Ground.* The ground is an observation and an argument. Experiment 2's truth judgements leave a gap between antonyms (§4.2.1), and §5.1.3 shows that no model symmetric under the flip can produce it. An alternatives level brings a threshold of its own, \(\theta_A\), and two ways of placing it are open.
  - In the first, \(\theta_L\) fixes one endpoint and \(\theta_A\) the other: a minimum adjective is true on \([\theta_A,\theta_L]\), with \(\theta_A\) at its zero end. The two cuts are then fixed separately, which is the second candidate (§5.1.5), and the asymmetry is resolved. The reflection no longer leaves the architecture unchanged, so the equal representability of \(\{0\}\) and \(\{1\}\) need not survive. Whether this option also gives consistent strengthening is not established.
  - In the second, both lexical cuts are kept, at \(-\theta_L\) and \(+\theta_L\), and \(\theta_A\) is a further cut between them. The cut then lies inside the domain the entry leaves open, whatever the base world prior, so this option would give consistent strengthening. The flip remains a symmetry, and the asymmetry is not resolved.
  - The choice between them is left open. *How far the ground holds.* The argument is exact. The observation depends on reading a mean judgement as a truth value and rests on 11 and 12 image sets; under shapes it comes almost wholly from 23 participants (§4.2.1). Neither placement is derived.
- **Consistent strengthening.** *Ground.* The ground is an inference from measured floors.
  - The mode position criterion is what the present architecture supplies: at \(Z=6\), H1 holds over its whole domain (§4.1.0). The settled field already determines a mode, subject to the further operation of locating it (§3.6). The shift criteria compare the settled belief with a constructed literal baseline and therefore require more machinery.
  - The shift criteria are not met consistently. The utility level moves the settled mode downward only where the literal listener's mode lies near the cell of *all*, and upward elsewhere (§4.1.0). Across the concentration plane, sharpening the base world prior lowers the floor of the shift criteria and raises the floor of the position criteria, for the mode and for the mass read-out alike (§4.1.5). A drain keyed to an alternative rather than to the base world prior's mass could lower the first without raising the second.
  - *How far it holds.* The inference is drawn at \(Z=6\), not from an implemented alternatives level. The working conjecture is relative to the present architecture: consistent shift is what the present architecture cannot supply and an alternatives level might supply. One architecture cannot establish that within-trial competition is necessary in general. The literal listener cannot be directly observed as a behavioural condition: it is computed from an elicited world state prior and stipulated semantics in every account that uses it, so empirical claims about strengthening are relative to those assumptions (§4.1.1).

### 5.2.6 The four questions about alternatives, and the symmetry problem

- §1.6 puts four questions to any account that uses an alternatives set. The proposal answers them as follows.
  1. *Cardinality.* The set has exactly two members, a meaning of the utterance and its negation. Two is both the minimum and the maximum.
  2. *Every entry on the scale?* The set does not contain every entry: a level holds one pair, and the scale's other entries belong to other levels of the cascade.
  3. *Selection.* The alternative is selected by where negation cuts the domain on which the entry is true. The structure does not fix the cut: a lexicalized cut is readily obtained, and others only with effort (§5.2.3).
  4. *Motivation.* The set is computed because one opposition per level is what a local learning rule supports, and, under the conditional argument of §5.2.4, because a cascade of binary cuts is the cheaper search.
- **The symmetry problem** (§1.6) does not arise here.
  - *Cardinality.* The set here has two members, the meaning the utterance is resolved to and its negation, so the two are not two alternatives.
  - *No readmission.* The solution that denies both exists here too, as the third solution of §5.2.3, and it is not a contradiction. In Katzir's case the contradiction arises because denying *some but not all* reaches outside *some*, into what the utterance excludes. Here, at high lexical strength, the denial stays inside the domain the lexical level leaves open. At low lexical strength the lexical exclusion is itself defeasible (§3.2), and the cut may still cross \(-\theta_L\).
  - *Kernel.* Katzir's two alternatives are *all* and its kernel within the domain of *some*. Here that pair is the alternative set itself.
  - *Affirmability.* The contradiction is Boolean: denying *not all* is taken to affirm *all*. If denying a statement does not affirm its negation (§5.1.4), denying *not all* leaves *all* not excluded and does not affirm it. This is stated and not derived.

### 5.2.7 Beside Katzir's structural alternatives

- Katzir (2007, pp. 678–679) builds the alternatives of an utterance by deleting constituents and by replacing them with items of the same category from the lexicon.
  - *Shared.* The two interpretations of *some* in §5.2.3 answer to his two symmetric alternatives. Both accounts admit a non-default alternative at a cost: he admits material from outside the lexicon when it is present in the utterance or nearby (pp. 685–686), and here a cut that is not lexicalized is obtained with effort.
  - *One alternative, not a set.* His set has no fixed size. With the lexicon as source it holds every determiner that can replace *some*, and for a compound expression every substitution at every constituent together. Here each solution is one alternative.
  - *A kernel, not a lexical item.* His alternatives are built from the lexicon. Here the alternative of an entry is its kernel, whether or not a word names it. The alternative of *bent* is *not bent*, which under Conjecture III (§5.3.3) is not *straight*. In his system *straight*, an item of the same category, is in the set.
  - *Most.* In his system *most* enters the set by the substitution that admits *all*, so *some* implicates *not most* by default. Here a cut at *most* is a position of the one cut and is obtained with effort. The two accounts differ in what they predict, and the difference is not evaluated here.
  - *Graded, not categorical.* His bound is a definition: a structure is in the set or it is not. Here a cut that is not lexicalized is hard to obtain, not impossible.

## 5.3 The four conjectures

### 5.3.1 Conjecture I: atomicity and lexical strength

- **Conjecture I.** Predicates with unstable atomicity have weaker lexical strength. Atomicity here follows Chierchia's (2010) definition of stable and unstable atoms (§1.8). In the architecture's quantities, the atoms a predicate resolves number \(n\) (§3.3), and lexical strength is \(\Lambda\).
- **No position is taken on it.** The comparison sweeps \(n\), but only across runs: the architecture clamps \(\varphi_L\), so no run varies a predicate's atomicity, and how stably a predicate fixes \(n\), which is what Conjecture I concerns, is not a quantity of any run (§4.2.1).
- **What the sweep reports** is where each class's fit lies in \((n,\Lambda)\). The maximum class is bounded from above in neither. The minimum class's full-network fit lies at the smallest \(n\) of the ladder, with a finite \(\Lambda\) of 23.11 (§4.2.2). This difference is reported and is read neither for nor against the conjecture. The minimum class is poorly fitted, at \(R^2=0.456\), and the finite \(\Lambda\) appears only in the full network: the literal listener, the read-out on which H1 is judged, leaves \(\Lambda\) flat over the searched range.
- **One observation may bear on the conjecture.** Judged truth for a minimum adjective falls off toward the endpoint it shares with its antonym, which suggests that its cut does not sit at its own zero point (§5.1.5).
- **What is suspended.** A conclusion is suspended until \(\varphi_L\) is unclamped, so that \(n\) can vary within the model, and until the difference between the classes can be viewed together with the relative class, which the present inventory does not model (§4.2.1).

### 5.3.2 Conjecture II: the alternative cut and the scale classes

- **Conjecture II.** In its own ordering, an adjective of any class is true from a cut up to the top of its scale, the form \([\theta_A,\theta_L]\) of a flipped *some*. The classes differ in where the cut lies: just above zero for the minimum class, in the interior for the relative class, probably as for *most*, and at one for the maximum class, where the form coincides with *all*. On the scale an antonym pair shares, the minimum adjective then has the form of a flipped *some* and its maximum antonym the form of *some*. The conjecture follows the comparison of §4.2 and is not tested by it. What §4.2 ran is the class-to-entry map (§4.2.1), which has no alternatives level: it is the case of the conjecture in which each class's cut rests on a lexical cut.
- **The cut as a state.** The alternative cut \(\theta_A\) is a state settled within the trial. For a minimum adjective it lies at the zero end, with the lexical cut at the other: that is the point of the flip (§5.1.2), which the minimum class involves and the maximum class does not. The non-affirmable character of zero may be realized in that cut: a \(\theta_A\) that hovers near zero without resting on it. How \(\theta_A\) approaches zero may then differ from how it approaches one, because zero cannot be affirmed.
- **What this connects.** A cut that hovers has the non-affirmability of the first candidate (§5.1.4) realized in the cut of the second (§5.1.5).
- **What places the cut.** Nothing in the architecture marks an item's class: an item carries its atomicity \(n\), its lexical strength \(\Lambda\), its base world prior and its entry, and the class must emerge from these. The proposal is that the lexical cuts \(-\theta_L\) and \(+\theta_L\) attract \(\theta_A\): each is a point at which the ascent on \(\mathcal F\) can rest, the more firmly the greater \(\Lambda\).[^attractor] A resting point between them needs a further term, and the finite-variance prior that every new direction needs (§5.2.2) is one. Where the lexical terms dominate, \(\theta_A\) rests at a lexical cut, as for the absolute classes: at one it rests, and zero it can only approach, which is the hovering above. Where the further term dominates, \(\theta_A\) rests in the interior and moves with the prior, as a relative standard depends on context (Kennedy & McNally, 2005, p. 361).
- **Two options.** Neither is derived.
  - (a) *One resting point per item.* Each item's quantities leave one resting point, and the classes are regimes of one landscape. Determinacy (§3.0) then holds item by item, although the concavity proof need not extend. The option makes an explicit prediction: listeners who share an item's quantities share its cut, so for each item the individual cuts cluster about one place, and a graded mean truth judgement comes from differences between listeners in those quantities. Experiment 2's individual responses are consistent with it once 23 participants are set aside who mark only the top image for minimum and relative adjectives alike; with them, the minimum class's cuts lie at two places (§4.2.1). Two readings of those participants are left open. If they read the task as asking for the image that fits best, they fall outside what the prediction concerns. If they are listeners whose quantities put \(\theta_A\) at \(+\theta_L\) in every class, option (a) allows them, as listeners whose quantities differ.
  - (b) *Several resting points.* An item's quantities can leave more than one, and where \(\theta_A\) starts decides which is reached. The start cannot be set by the class; it must be set by the item or the trial. Determinacy does not then hold for \(\theta_A\). Although determinacy was adopted as a methodological preference for the present architecture (§3.0), a later phase may still give it up given sufficient motivation. Listeners who share an item's quantities could settle at different cuts, so a graded mean judgement could arise from sharp individual ones. The option allows individual cuts to cluster about more than one place and does not fix how many.
- **What is suspended.** This paper claims neither that the two candidates are essentially one solution nor that they are distinct. Which holds could be established only after the dynamics of the alternatives level are derived in full and compared with what Vickers (1989) proposes about affirmability.
- **What it leaves open.** If the cut is such a state, it is unclear whether the lexical cuts \(-\theta_L\) and \(+\theta_L\) form a tight bound on \(\theta_A\), or whether \(\theta_A\) may cross them while it is being resolved. The proposal is that at high lexical strength a crossing of either cut is resisted, and that at low lexical strength it is possible. At the lower cut this is the design's refusal to readmit (§5.2.3). Neither half of the proposal is derived (§5.4, item 7).

### 5.3.3 Conjecture III: antonyms share a scale without partitioning it

- **Conjecture III.** A minimum adjective and its maximum antonym occupy the same scale without partitioning it: a partition of the scale rests on an entry and its kernel, \(\{\chi,\ker\chi\}\) (§3.4), not on antonymy. The literature on such pairs is divided (§1.7.3).[^regions]
- **What it denies.** In the present architecture an antonym pair partitions the scale, because one \(\theta_L\) fixes both endpoints (§5.1.3).
- **What it follows.** Experiment 2's truth judgements leave some images judged neither (§4.2.1). The conjecture follows that observation and is not tested by it.
- **What it does not depend on.** Whether two entries partition a scale needs only the scale as a set of degrees (§5.1.1). The conjecture is therefore independent of which identity of the scale is chosen.
- **What remains.** Either candidate of §5.1 gives a pair that does not partition the scale. Which one does, and with what width, is not derived (§5.4, item 7).

### 5.3.4 Conjecture IV: the O corner

- **The gap.** The O corner of the square of opposition, *not all*, is not lexicalized as one word (§1.7.2).
- **What the corner is here.** *Not all* is the reflection of *some*, and the kernel of *all* (§5.1.3). *Some* is resolved as \([-\theta_L,\theta_A]\), with the lexical cut at the zero end and the alternative cut, inclusive, towards one. Its reflection is \([\theta_A,\theta_L]\): the lexical cut at the *all* end, and the alternative cut towards zero. That is the form of a minimum adjective (Conjecture II, §5.3.2). In the present architecture the two are equally representable (§5.1.3), so the gap is not produced by it.
- **Conjecture IV.** *Some* and *not all* differ in what their literal readings require. *Some* admits *all* when \(\theta_A\) sits at \(+\theta_L\), and the cut can sit there. *Not all* admits *none* only when \(\theta_A\) sits at \(-\theta_L\). If the alternative cut hovers near zero without resting on it, as conjectured in §5.3.2, the literal reading of *some* can be settled and that of *not all* cannot. The conjecture is that an entry of the type of a quantifier requires a settled literal reading to be lexicalized, and that an adjective does not. A minimum adjective has the form of *not all*, and its cut hovers in the same way. Being an adjective, it is lexicalized all the same.
- **Beside Horn's account.** Horn's account, with its tie-break by counting negations (§1.7.2), takes as given which corners are the negative ones. On Conjecture IV the choice of *some* over the O corner would follow from the asymmetry between zero and one.
- **What remains to be derived for it.**
  - That \(\theta_A\) can rest at \(+\theta_L\) and cannot rest at \(-\theta_L\) belongs to the dynamics of the alternative cut, which are not derived (§5.4, item 7).
  - It is not derived why an entry of the type of a quantifier requires a settled literal reading and an adjective does not. The architecture does not distinguish the two types: under Conjecture II a quantifier and an adjective take entries of one form on a scale. Conjecture I (§5.3.1) may bear on the difference; the link is not derived either.[^countmeasure]
  - What it is for an entry to be lexicalized is not specified. In the present architecture the inventory is stipulated and the lexical level is clamped (§3.3), so nothing in it says which entries a lexicon holds. The conjecture needs an account of how an entry is acquired, in which a quantifier whose literal reading cannot be settled fails to be acquired.
  - The conjecture needs a criterion for which end of a scale is zero that does not rest on which items are lexicalized. §5.1.1 takes zero to be the absence of the substance the scale measures; what fixes the substance is not specified.
  - It is not explained why the complex form *not all* is available while a single word is not.
  - It is open whether the conjecture carries over to the connectives and the modal verbs, which have the same gap (§1.7.2) and are not scales of degrees in the architecture.

## 5.4 What remains to be derived

- Let \(\varphi_a\) be the real-valued log-odds state of the alternatives level, and let \(\chi_D\) identify the domain selected by its sign. The following elements remain unspecified:
  1. the reference point of the affine involution on the restricted domain;
  2. the new form and Jacobian of \(g_L\);
  3. whether the alternatives level carries exclusion as the lexical level does, that is, whether the exclusion-coding argument re-anchors at the new level;
  4. the new error unit, variance, and proof that the composed maps remain affine and strictly concave;
  5. the terminating prior: with one utility dimension, \(\mu_u\) is a single real value, and if the exposure ensemble is one complementary pair, the lexical term cancels from the aggregate drive (§4.2.5), so that a learned gain exists only if both \(\mu_u\) and the base world prior's projection on the one column are nonzero;
  6. what the one utility dimension does in a cascade: on which domain its single column is defined, and which contrast it carries once the oppositions are carried by the alternatives levels' log-odds units, given that one column separates one complementary pair on one domain (nb appdx. C §2);
  7. the dynamics of the alternative cut \(\theta_A\), on which Conjecture II depends (§5.3.2):
     - the terms of the free energy that \(\theta_A\) enters: whether the lexical cuts attract it, and which term holds a resting point between them (§5.3.2);
     - where \(\theta_A\) is placed relative to \(\theta_L\), in either of the two placements of §5.2.5;
     - whether its approach to zero differs from its approach to one;
     - whether \(\pm\theta_L\) bound it (§5.3.2);
     - whether an item's quantities leave one resting point or several, options (a) and (b) of §5.3.2;
     - whether the utility level resists the solution in which \(\theta_A\) sits at \(-\theta_L\) and the resolved region is empty (§5.2.3);
     - whether the involution of item 1 plays a part in breaking the symmetry of the flip (§5.1.2);
     - whether the derived dynamics are what Vickers (1989) proposes about affirmability, that is, whether §5.1's two candidates are essentially one solution; and
  8. for Conjecture IV, the points listed with it (§5.3.4).
- The alternatives level is therefore a specification with a proposed design, not an implemented result. No evaluation result depends on it.

[^ignorance]: The literature distinguishes a scalar implicature, on which the speaker believes that not all, from an ignorance implicature, on which the speaker is not sure whether all, and attributes both to the speaker's beliefs (§1.1). This paper does not give the listener a second representation, of what the speaker knows, beside the listener's own: on its conjecture the representation is variational and is one quantity. In its terms the first is the solution that excludes *all*, and the second the solution that admits *all* without affirming it (§5.2.6).

[^attractor]: The picture is taken from mechanics, with energy read as \(-\mathcal F\), since this paper maximizes \(\mathcal F\). Between two attracting bodies the point of balance, the Lagrangian point \(L_1\), is an equilibrium but an unstable one: a body displaced from it falls towards one of the two. The lexical cuts play the two bodies, and a stable resting point between them needs a further term.

[^regions]: The conjecture is stated of truth regions and does not call the pair contraries: contraries can both be false (§1.7.2), and whether a degree that neither adjective is true of is one of which both are false, or one of which neither can be affirmed, is where the two candidates of §5.1 differ.

[^countmeasure]: A precedent for a difference of this kind is Chierchia's (2010) contrast between counting, which requires stable atoms, and measuring, which does not (§1.8). The comparison takes a quantifier to count atoms and an adjective to measure a degree, which is this paper's reading. Chierchia's claim concerns which nouns combine with numerals, not which quantifiers are lexicalized, and he does not discuss the O corner.

---

# 6. Limitations and conclusion

## 6.1 Interpretation of the scale-class comparison

- **The maximum class.** Both read-outs reach \(R^2=0.993\), and every \(\Lambda\ge16\) reads 0.992 at every \(n\) (§4.2.2). The data are consistent with the hard entry of the \(\Lambda\to\infty\) limit. They put a lower bound on \(\Lambda\) and do not fix \(n\). The result does not independently show that the threshold is anchored at an endpoint: partition R1 gives the degree-zero image the endpoint's cell by stipulation (§4.2.1).
- **The minimum class.** The misfit is concentrated under shapes. Under artefacts the full network reaches \(R^2=0.879\) and lies \(+0.03\) from the data in mean scale position. Under shapes it reaches 0.094 and lies \(+0.65\) above them (§4.2.4; nb appdx. F §6). Measured from the tempered control, the utility level's displacement is \(+0.58\) under shapes and \(+0.83\) under artefacts, where the data lie \(-0.08\) and \(+0.80\) (§4.2.5). Under artefacts the data therefore lie at the full network. Under shapes they lie near the tempered control, as if the utility level contributed nothing. The architecture has no means of making the utility level's contribution depend on the image type. The suspect is the elicited prior, the one input of the model that differs between the two conditions. Under shapes it is concentrated at degree zero, with 0.923 of its mass at position 1 against 0.461 under artefacts (nb appdx. F §4), and the data's own departure from their truth judgements is likewise smaller there, \(+0.30\) against \(+0.78\) (§4.2.6). A prior pooled from single choices would overstate such a concentration if each choice tends to the mode of the participant's belief (§2.5). A truer prior would then be less concentrated. A uniform prior, the case Xiang et al.'s slider task points to, does not improve the fit under shapes. It lowers \(R^2\) from 0.094 to 0.069 and moves the full network's mean position from 4.25 to 4.58, further above the data at 3.59 (nb appdx. F §10). The control therefore does not support the reading that a less concentrated prior would repair the fit. The comparison holds no evidence that establishes the prior as the cause. It rests on one contrast between two conditions, and the image types may differ in ways the prior does not record.
- **Semantic convention and scale structure.** Xiang et al. argue that Bayesian reasoning must be combined with semantic conventions about thresholds. In the architecture, the endpoint orientation they attribute to convention is not an addition: it is the scale structure, whose entries are anchored at the two ends of the closed scale as the Voronoi cells of the counts \(0\) and \(n\) (§§3.2–3.3, 4.2.1). \(\theta_L\) itself is not a convention; it is fixed by the atomicity \(n\). The models set their thresholds by different means, so no statistic of theirs is set beside these (§4.2.1). The broader value of the comparison is architectural: it locates what the scale structure reproduces without a threshold being inferred, the maximum class's profile, and what it does not, the minimum class and the relation between antonyms.
- **What limits the inference.** \((n,\Lambda)\) are fitted per class and are the only fitted quantities in the paper. Every result is conditional on stipulations (a) to (c) and on partition R1 (§4.2.1). The fit is located to a band of 0.005 in \(R^2\), and only an interior coordinate is bounded on both sides by the data: of the four located coordinates of the full network, only the minimum class's \(\Lambda\) is interior, and its \(n\) lies at the ladder's end (§4.2.2). The minimum class's fit also depends on the grid half-width below \(Z=6\): 0.418 at \(Z=5\), and 0.456 to 0.460 from \(Z=6\) to 10 (§4.2.2).
- **The asymmetry between antonyms.** With one \(\theta_L\) the architecture's flip is exact, and Experiment 2 contradicts the complementary truth regions it predicts (§4.2.1). §5.1 locates that asymmetry and lists two candidates for it, and §5.2 proposes one resolution.

## 6.2 Realizability, halting, and plausibility

- The halting issue concerns the slow plasticity rule across exposures, not the termination of one fast inference.
- The slow objective flattens towards \(\theta_u^\ast\), so its flow approaches the asymptote without reaching it in finite time. Nothing in the objective supplies an earlier stopping event (§3.0; nbtc 3 §8.5).
- The implementation halts when the update magnitude falls below a tolerance (nbtc 3 §8.5). At \(m=1\) this rule is locally readable where the gain is applied. At \(m=2\), which the architecture runs, the update is a sum that no unit receives (§3.4), so its magnitude is not locally readable. In both cases the chosen tolerance is ad hoc. This paper therefore proposes tolerance-based halting as a direction rather than a commitment.
- The fast loop's tolerance is keyed to the global spectral quantity \(\lambda_{\max}(H)\), which creates a separate and unresolved locality problem.
- Bogacz's setting has no analogous halting problem because parameters receive nonidentical observations and need not converge (cf. Bogacz, 2017, §2.4). Batching a uniform ensemble makes the present flow monotonic and creates the issue (§3.4; nbtc 3 §8.5).
- The mode position criterion and both conjunctions first hold early and hold from there to \(\theta_u^\ast\) (§4.1.6), whereas the critical-damping bound tightens as \(\theta_u^2\) and makes each later inference more expensive (§3.4). This paper reports \(\theta_u^\ast\) because the asymptote is fixed by the configuration and carries no tolerance (§3.0), not because the dynamics reach it.
- The empirical plausibility cost lies in the required timescale separation and the resulting integration steps: at \(\theta_u^\ast=1407.77\), a separation of \(7.9\times10^6\) and approximately \(3.98\times10^8\) steps for one inference (§4.1.6). An alternatives level (§5.2) would need either a reachable slow optimum or criteria whose outcome does not depend on an increasingly costly gain.

## 6.3 Cost in the dynamics

- **Halting.** Turing (1936) opened the question of halting: no general process decides, of an arbitrary machine, whether it ever prints a given symbol (p. 248).
- **The architecture halts without cost.** Each of its loops stops when the size of its last update falls below a tolerance (§6.2). Cost is not necessary to the architecture as it is now defined.
- **Cost as a stopping rule in pragmatics.** Pragmatic accounts give cost several roles (§§1.2, 1.6). In Relevance Theory it is a stopping rule: effect and effort govern how far a hearer processes an utterance, and a satisfactory interpretation is adopted (Sperber & Wilson, 1995, as reported by Bott & Noveck, 2004, p. 439).
- **The question.** What would it take for an inference system to represent its own cost? The true cost is a functional of the completed trajectory, so cost-inference is an instance of self-inference.
- **The bound.** Wolpert (2008) defines an inference device as the structure shared by devices that observe, predict or recall. A device infers a quantity if it can be set up to answer correctly every yes-or-no question about it. No device infers its own conclusion, because none can be set up to conclude the negation of what it concludes. The result holds whatever the physical laws, and Wolpert likens it to the halting theorem. Complete self-inference is therefore impossible for an inference device, and cost-inference is bounded with it.[^selfref]
- **Within the bound, two positions.** Both keep the cost outside the running system.
  - Russell and Subramanian (1995) set aside Good's type II rationality, expected utility net of deliberation costs, as a criterion applied decision by decision, because pricing each deliberation is itself an expensive metalevel computation (pp. 576, 578–579). Bounded optimality moves the pricing to design. The designer chooses the program that does best with its architecture's resources, and the agent does not represent its cost (pp. 575–576, 583).
  - Griffiths et al. (2015; see also Lieder & Griffiths, 2020) readmit Good's criterion as a description: a resource-rational computation maximizes the expected utility of its result minus its cost (p. 224). The cost is posited by the analyst, not inferred by the system (pp. 223–224). The optimization is credited to evolution, development and learning, and whether the mind learns it is left open (pp. 224–225).
  - The network is in the same position. An analyst can compute its true cost in advance (nb appdx. G), but the network cannot while it runs. A cost term inserted into the dynamics is therefore a proxy, except at a fixed point \(C=\mathrm{cost}(\text{dynamics given }C)\).
- **How a self-referring device may be plausible.** Three accounts let a device refer to itself without inferring itself. They differ in what stands for the self.
  - For Rosen (1985), a separate internal model. The system acts on the model's prediction of its future, not on its future (pp. 8–10; see also Abramsky et al., 2026). No model is perfect, so the system is only quasi-anticipatory (p. 13).
  - For Kauffman (2005), nothing separate. The self is an eigenform, the fixed point \(J=F(J)\) of its own recursion. The price moves from error to convergence, since the recursion may oscillate (pp. 133–134).
  - For Hofstadter (1979), a loop across levels, with Gödel's self-referential statement as the central case (Introduction). The reference is legitimate, and it is the construction that yields incompleteness, so here plausibility meets the bound.
- **What the architecture could adopt.** It has no anticipatory model. A configuration-level proxy, such as \(\kappa(H)=\theta_u^2+2\) (nb appdx. G, Eq. G1), is fixed before inference. A cross-trial proxy would feed the realized cost of completed inferences back through the slow timescale, given a halting signal (§6.2). It would reach the fixed point as an eigenform if the map is a contraction. Neither proxy is implemented.

## 6.4 What the algorithm specifies

- A computational goal does not settle which variables are represented or how they are read. The normalized read-out \(q\) over the world coordinate and the delta at the settled state \((\varphi_S^\ast,\varphi_u^\ast)\) concern different variables and impose different operations (§3.6).
- A computational goal fixes the optimum but not the time required to approach it. The gap between where the criteria first hold and the costly asymptote is therefore algorithmic (§4.1.6).
- A computational goal specifies no running computation and hence no stopping condition. Halting becomes a question only once an algorithm is supplied (§6.2).
- Resource-rational analysis (§6.3) does not contradict this point. It incorporates the costs of a computation only by specifying a computation to be priced.

## 6.5 Limitations

### Numerical substrate

- The grid truncates \(\zeta\in\mathbb R\) to \([-Z,Z]\). Because the basis \(B\) is orthonormalized under the grid's measure, changing \(Z\) re-projects the utility field and moves the settled mode. The dependence is not merely a clipped tail (§4.1.3; nb appdx. A).
- Every criterion of §4.1 therefore depends on \(Z\). H1 holds over its whole domain at \(Z=6\). From \(Z=7\), H0 holds over most of the domain, and neither conjunction holds anywhere on the plane (§§4.1.0, 4.1.5). In the scale-class comparison, the maximum class reads 0.992 to 0.993 at every \(Z\) from 5 to 10, and the minimum class 0.418 at \(Z=5\), 0.456 at \(Z=6\) and 7, and 0.459 and 0.460 at \(Z=8\) and 10 (§4.2.2).
- Refining \(K\) stabilizes the fields (§3.2), but cut-based criteria can change when a grid node crosses \(\theta_L\): at the default \(K=101\) one cell of the plane is not resolved, and from \(K=201\) it is (§4.1.0). Results track the fine grid down to \(K=81\) and first differ at \(K=61\). This does not establish a minimum node count, because node placement and field resolution have not been separated (§4.1.3; nb appdx. A).
- Future work should separate node placement from resolution, express minimum resolution relative to \(n\) and the width of the cell of *all*, and use smooth statistics where possible.
- A principled grid could make \((K,Z)\) a function of \(n\). This would replace two stipulated constants with a representational rule, but the present phase does not implement it. On the present grid, from \(n=2^8\) the threshold \(\theta_L\) is no longer below \(Z=6\) (§4.2.1).
- The simulation cost of one integrated inference is
  \[
  O\!\left(Km\left[m+(\theta_u^2+2)\log(a/\mathrm{tol})\right]\right)
  \]
  (nb appdx. G, Eq. G3). This is the complexity of one implementation of the architecture, not a general complexity bound for the architecture itself.

### Architectural limits

- At fixed \(\theta_u\) the state objective has a unique maximizer, and the fast subsystem converges to it (§3.4). \(\mathcal F\) is not jointly concave in \((\theta_u,\varphi_u)\). That learning reaches \(\theta_u^\ast\) is conditional on the start \(\theta_u(0)=0\), the exposure ensemble, the coupling condition and equilibration of the fast subsystem between updates; from other starts the flow need not reach it (§§3.0, 3.3; nb appdx. B).
- The linear-Gaussian design makes the recurrent dynamics testable but also makes them an implementation claim rather than a computational necessity (§3.0).
- At \(m=2\) the update of the one plastic parameter is not local, a departure from a forced commitment (§3.4); the relay tried as a repair does not remove it (nb appdx. B).
- The choice \(m=2\) is motivated by independent tilt and width coordinates; its sufficiency is not established (§3.5); what becomes of the two coordinates in a cascade is conjectured in §5.2.2.
- In its current form the architecture does not reach predicates that are both sharply bounded and multidimensional in the sense that their dimensions must be inferred jointly (nbtc 3 §9.3).[^multidim]
- The architecture does not learn \(\Lambda\), \(\theta_L\), \(B\), \(\mu_u\), \(\ell_0\), the variances, or the inventory (§§3.1–3.3). The lexical field is clamped, so \(n\) cannot vary within the model. The sweep of §4.2 stands in for that variation and is to be compared with a model in which \(n\) varies (§4.2.1).
- The inventory has no context threshold, so the relative class is not modelled (§4.2.1).

### Open read-out question

- It remains unclear whether a read-out is part of the system and must therefore satisfy locality.
- Computing \(q\) requires a global sum. Finding the mode may require only neighbour comparisons when the field has a single local maximum, as it has in every configuration under *some* that the audit covered (§3.6; nb appdx. A), but it requires a grid-wide comparison when several local maxima exist.
- A locally implemented mode read-out could assume a single local maximum and compare neighbouring state units. This reproduces the reported *some* results but is stipulated, requires new lateral access, and fails to guarantee the global mode for fields with several local maxima.

## 6.6 Predictions

- Non-uniform exposure to scalar entries would move \(\theta_u^\ast\); how far is not tested (§3.4). In the configurations evaluated, the settled field lies at its large-gain limit (§§4.1.3, 4.2.5), and in the one configuration where it was measured the criteria hold from \(|\theta_u|\) near 2 to \(\theta_u^\ast\) (§4.1.6). A change of interpretation is therefore predicted only if exposure brings \(|\theta_u^\ast|\) down to where the criteria first hold. Whether any exposure does is not tested.
- Predicate granularity should shift the lexical override threshold according to \(\Lambda_{\mathrm{crit}}\approx\alpha\log(2n)\). The law is derived with the utility level severed, for \(\mathrm{Beta}(\alpha,1)\) base world priors; with \(\theta_u^\ast\) re-learned, the measured slope is 36–45 percent higher (§4.1.5).
- Scales with interior cuts should partition log-odds space approximately uniformly. *Most* at \(\zeta=0\) is the first test of the proposed balanced search. The prediction rests on the conditional complexity argument, which is not a derived bound (§5.2.4).
- Under Conjecture I, predicates with unstable atomicity should require a finite \(\Lambda\), where predicates with stable atomicity place no upper bound on it (§5.3.1). The comparison of §4.2 does not test this, since no run varies a predicate's atomicity. What it reports is read neither for nor against the conjecture: the maximum class places no upper bound on \(\Lambda\), and the minimum class's full-network fit has a finite \(\Lambda\) (§4.2.2). This paper takes no position on the conjecture.
- Conjectures II to IV concern an alternatives level that is not implemented. They are not predictions of the present architecture, and what each would predict depends on what remains to be derived (§5.4).

## 6.7 Conclusion

1. **Locality structures the architecture.** It motivates local error-driven inference. It exposes a departure at \(m>1\), where the update of the one plastic parameter is not local, which this paper states rather than repairs (§3.4). It also supports the proposal of one opposition per level, with one utility dimension, which would remove that departure (§5.2.4).
2. **Scalar resolution is jointly settled after the lexical entry is clamped.** In the present architecture, the situation and utility states reach one jointly determined optimum rather than forming a literal interpretation that is subsequently revised (§3.4). The model does not yet resolve how the lexical entry itself should be divided between semantics and pragmatics, because the entry is supplied rather than inferred (§3.3).
3. **Scalar implicature does not require explicit within-trial competition in this implementation.** At the stipulated half-width \(Z=6\), wherever the lexical entries hold against the base world prior, the settled belief under *some* has its mode outside the cell of *all* (§4.1.0). Under the delta-like base world prior, the literal listener's mode lies inside the cell and the settlement moves it out, and the normalized mass on the cell falls below one half (§4.1.4). The result is conditional on the truncation: from \(Z=7\) it fails over most of the domain (§4.1.0). The effect arises by amplifying the observed entry's projection under a gain learned from earlier exposure, and the objective contains no unobserved utterance (§§4.1.4, 5.2.1). Strengthening is not consistent. Where the network changes the position outcome that literal conditioning gives, the corresponding shift criterion holds (§4.1.5). However, the utility level moves the settled mode downward only where the literal listener's mode lies above the node just below the cell of *all*, and upward where it lies below (§4.1.0), and the two read-outs part on shift under two of the five base world priors (§4.1.4).
4. **Complete-scale orientation is linked to the utility basis.** At every \(n\) of the ladder, the maximum and minimum entries have identical tilt and differ only in the sign of the even, width coordinate (§4.2.5). The literal listener moves toward the upper extreme relative to the elicited prior in both absolute classes and under both image types, as do the data and the full network (§4.2.0). The maximum class is consistent with a hard entry: both read-outs reach \(R^2=0.993\), and the data put only a lower bound on \(\Lambda\). The minimum class's full-network fit reaches 0.456, at the smallest \(n\) of the ladder and a finite \(\Lambda\) (§4.2.2). The complementary truth regions the architecture predicts for a maximum adjective and its minimum antonym are contradicted by Experiment 2 (§4.2.1). These results are conditional on the stipulations of §4.2.1.
5. **The proposed alternatives level is a next-step specification.** Four considerations motivate it, on grounds of unequal strength: locality, derived at \(m=1\); a conditional complexity saving; one resolution of the asymmetry between antonyms; and the conjecture that an explicit alternative could supply consistent shift (§§5.2.4–5.2.5). Four conjectures are stated beside it; apart from one prediction of Conjecture II, checked against Experiment 2's individual responses, none is tested (§5.0). Its algebra and empirical consequences remain to be developed (§5.4).

[^selfref]: These limits bound the problem; the argument for this network does not rest on them, nor on Gödel's incompleteness theorems. Its dynamics are predictable from outside to within constants (nb appdx. G, Eq. G2), and the argument needs only the weaker, temporal premise that the true cost is not available before the trajectory is complete. For self-reference treated as a process unfolding in time, see Abramsky et al. (2026).

[^multidim]: A multidimensional adjective is one whose application depends on several dimensions at once, as *healthy* depends on blood pressure and cholesterol (Sassoon, 2013). If the dimensions are inferred jointly, the derivations carry over, but a grid over \(d\) scales costs \(K^d\) nodes, and the parametric representations that would avoid that cost cannot represent sharp lexical exclusions (nbtc 3 §9.3). A factored treatment, in which each dimension keeps its own scale and a quantifier binds the dimensions, as in Sassoon's typology, is not examined.

---

# Reference list

**Scope: the whole paper.** This is the paper's only reference list. It covers the background, Sections 3–6, **and the appendices as `main.ipynb` carries them**, so a work cited anywhere in the paper has an entry here. `main.ipynb` keeps its own References cell for its own text, cell 26 (`agent/agent.md` §1, coupling 11). *Moved here from `background_sections.md` on 2026-09-27 at the user's instruction, unchanged apart from this paragraph.* *Two divergences left standing, both wanting one pass across all
three: Friston is "Friston, K." for 2005 and "Friston, K. J." for 2007-2010, and the notebooks set
page ranges with en dashes where this list uses hyphens.*
 
Abramsky, S., Banzhaf, W., Caves, L. S. D., Levin, M., Machado, P., Ofria, C., Stepney, S., & White, R. (2026). Open questions about time and self-reference in living systems. *Royal Society Open Science, 13*, 261059. https://doi.org/10.1098/rsos.261059
 
Aitchison, L., & Lengyel, M. (2017). With or without you: Predictive coding and Bayesian inference in the brain. *Current Opinion in Neurobiology, 46*, 219-227. https://doi.org/10.1016/j.conb.2017.08.010
 
Amari, S. (2016). *Information geometry and its applications*. Springer. https://doi.org/10.1007/978-4-431-55978-8
 
Amari, S., & Nagaoka, H. (2000). *Methods of information geometry* (D. Harada, Trans.). American Mathematical Society; Oxford University Press. (Original work published 1993)
 
Anderson, J. R. (1978). Arguments concerning representations for mental imagery. *Psychological Review, 85*(4), 249-277. https://doi.org/10.1037/0033-295X.85.4.249
 
Bacon, F. (1902). *Novum organum* (J. Devey, Ed.). P. F. Collier & Son. (Original work published 1620)
 
Bargmann, C. I., & Marder, E. (2013). From the connectome to brain function. *Nature Methods, 10*(6), 483-490. https://doi.org/10.1038/nmeth.2451
 
Bastos, A. M., Usrey, W. M., Adams, R. A., Mangun, G. R., Fries, P., & Friston, K. J. (2012). Canonical microcircuits for predictive coding. *Neuron, 76*(4), 695-711. https://doi.org/10.1016/j.neuron.2012.10.038
 
Bergen, L., Levy, R., & Goodman, N. D. (2016). Pragmatic reasoning through semantic inference. *Semantics and Pragmatics, 9*(20). https://doi.org/10.3765/sp.9.20
 
Bévalot, C., & Meyniel, F. (2024). A dissociation between the use of implicit and explicit priors in perceptual inference. *Communications Psychology, 2*, Article 111. https://doi.org/10.1038/s44271-024-00162-w
 
Bogacz, R. (2017). A tutorial on the free-energy framework for modelling perception and learning. *Journal of Mathematical Psychology, 76*, 198-211. https://doi.org/10.1016/j.jmp.2015.11.003
 
Bogacz, R., & Gurney, K. (2007). The basal ganglia and cortex implement optimal decision making between alternative actions. *Neural Computation, 19*(2), 442-477. https://doi.org/10.1162/neco.2007.19.2.442
 
Bott, L., & Noveck, I. A. (2004). Some utterances are underinformative: The onset and time course of scalar inferences. *Journal of Memory and Language, 51*(3), 437-457. https://doi.org/10.1016/j.jml.2004.05.006
 
Bowers, J. S., & Davis, C. J. (2012). Bayesian just-so stories in psychology and neuroscience. *Psychological Bulletin, 138*(3), 389-414. https://doi.org/10.1037/a0026450
 
Breheny, R., Klinedinst, N., Romoli, J., & Sudo, Y. (2018). The symmetry problem: Current theories and prospects. *Natural Language Semantics, 26*(2), 85-110. https://doi.org/10.1007/s11050-017-9141-z
 
Champollion, L., Alsop, A., & Grosu, I. (2019). Free choice disjunction as a rational speech act. *Semantics and Linguistic Theory, 29*, 238-257. https://doi.org/10.3765/salt.v29i0.4608
 
Chemla, E., & Spector, B. (2011). Experimental evidence for embedded scalar implicatures. *Journal of Semantics, 28*(3), 359-400. https://doi.org/10.1093/jos/ffq023
 
Chierchia, G. (2004). Scalar implicatures, polarity phenomena, and the syntax/pragmatics interface. In A. Belletti (Ed.), *Structures and beyond: The cartography of syntactic structures* (Vol. 3, pp. 39-103). Oxford University Press. https://doi.org/10.1093/oso/9780195171976.003.0003
 
Chierchia, G. (2010). Mass nouns, vagueness and semantic variation. *Synthese, 174*, 99-149. https://doi.org/10.1007/s11229-009-9686-6
 
Chierchia, G. (2017). Scalar implicatures and their interface with grammar. *Annual Review of Linguistics, 3*, 245-264. https://doi.org/10.1146/annurev-linguistics-011516-033846
 
Chierchia, G., Fox, D., & Spector, B. (2012). Scalar implicature as a grammatical phenomenon. In C. Maienborn, K. von Heusinger, & P. Portner (Eds.), *Semantics: An international handbook of natural language meaning* (Vol. 3, pp. 2297-2331). De Gruyter Mouton. https://doi.org/10.1515/9783110253382.2297
 
Chomsky, N. (2008). On phases. In R. Freidin, C. P. Otero, & M. L. Zubizarreta (Eds.), *Foundational issues in linguistic theory: Essays in honor of Jean-Roger Vergnaud* (pp. 133-166). MIT Press. https://doi.org/10.7551/mitpress/9780262062787.003.0007
 
Clifton, C., Jr., & Dube, C. (2010). Embedded implicatures observed: A comment on Geurts and Pouscoulous (2009). *Semantics and Pragmatics, 3*, Article 7, 1-13. https://doi.org/10.3765/sp.3.7
 
Colombo, M., & Wright, C. (2021). First principles in the life sciences: The free-energy principle, organicism, and mechanism. *Synthese, 198*(Suppl. 14), S3463-S3488. https://doi.org/10.1007/s11229-018-01932-w
 
Cremers, A., Wilcox, E. G., & Spector, B. (2023). Exhaustivity and anti-exhaustivity in the RSA framework: Testing the effect of prior beliefs. *Cognitive Science, 47*(5), e13286. https://doi.org/10.1111/cogs.13286
 
Danskin, J. M. (1967). *The theory of max-min and its application to weapons allocation problems*. Springer. https://doi.org/10.1007/978-3-642-46092-0
 
Davey, B. A., & Priestley, H. A. (2002). *Introduction to lattices and order* (2nd ed.). Cambridge University Press. https://doi.org/10.1017/CBO9780511809088
 
Degen, J. (2019). *wonky_worlds* [Data, experiments and analysis scripts for Degen, Tessler & Goodman, 2015; commit 827ba46]. GitHub. https://github.com/thegricean/wonky_worlds **[Repository record checked 2026-09-30; the computation quoted in §1.3 is `agent/audits/2026-09-30-degen-priors/`.]**
 
Degen, J., & Tanenhaus, M. K. (2015). Processing scalar implicature: A constraint-based approach. *Cognitive Science, 39*(4), 667-710. https://doi.org/10.1111/cogs.12171
 
Degen, J., Tessler, M. H., & Goodman, N. D. (2015). Wonky worlds: Listeners revise world knowledge when utterances are odd. In D. C. Noelle et al. (Eds.), *Proceedings of the 37th Annual Meeting of the Cognitive Science Society* (pp. 548-553). Cognitive Science Society.
 
Feldman, H., & Friston, K. J. (2010). Attention, uncertainty, and free-energy. *Frontiers in Human Neuroscience, 4*, Article 215. https://doi.org/10.3389/fnhum.2010.00215
 
Fleming, S. M., & Daw, N. D. (2017). Self-evaluation of decision-making: A general Bayesian framework for metacognitive computation. *Psychological Review, 124*(1), 91-114. https://doi.org/10.1037/rev0000045
 
Fodor, J. A. (1983). *The modularity of mind*. MIT Press. https://doi.org/10.7551/mitpress/4737.001.0001
 
Fox, D., & Katzir, R. (2011). On the characterization of alternatives. *Natural Language Semantics, 19*(1), 87-107. https://doi.org/10.1007/s11050-010-9065-3
 
Fox, D., & Spector, B. (2018). Economy and embedded exhaustification. *Natural Language Semantics, 26*(1), 1-50. https://doi.org/10.1007/s11050-017-9139-6
 
Frank, M. C., & Goodman, N. D. (2012). Predicting pragmatic reasoning in language games. *Science, 336*(6084), 998. https://doi.org/10.1126/science.1218633
 
Franke, M., & Bergen, L. (2020). Theory-driven statistical modeling for semantics and pragmatics: A case study on grammatically generated implicature readings. *Language, 96*(2), e77-e96. https://doi.org/10.1353/lan.2020.0034
 
Franke, M., Dablander, F., Schöller, A., Bennett, E., Degen, J., Tessler, M. H., Kao, J., & Goodman, N. D. (2016). What does the crowd believe? A hierarchical approach to estimating subjective beliefs from empirical data. In *Proceedings of the 38th Annual Conference of the Cognitive Science Society* (pp. 2669-2674). Cognitive Science Society.
 
Frémaux, N., & Gerstner, W. (2016). Neuromodulated spike-timing-dependent plasticity, and theory of three-factor learning rules. *Frontiers in Neural Circuits, 9*, Article 85. https://doi.org/10.3389/fncir.2015.00085
 
Friston, K. (2005). A theory of cortical responses. *Philosophical Transactions of the Royal Society B: Biological Sciences, 360*(1456), 815-836. https://doi.org/10.1098/rstb.2005.1622
 
Friston, K. J. (2008). Hierarchical models in the brain. *PLOS Computational Biology, 4*(11), e1000211. https://doi.org/10.1371/journal.pcbi.1000211
 
Friston, K. J. (2010). The free-energy principle: A unified brain theory? *Nature Reviews Neuroscience, 11*(2), 127-138. https://doi.org/10.1038/nrn2787
 
Friston, K. J., Daunizeau, J., Kilner, J., & Kiebel, S. J. (2010). Action and behavior: A free-energy formulation. *Biological Cybernetics, 102*(3), 227-260. https://doi.org/10.1007/s00422-010-0364-z
 
Friston, K., Mattout, J., Trujillo-Barreto, N., Ashburner, J., & Penny, W. (2007). Variational free energy and the Laplace approximation. *NeuroImage, 34*(1), 220-234. https://doi.org/10.1016/j.neuroimage.2006.08.035
 
Furutachi, S., & Hofer, S. B. (2026). Rethinking predictive processing. *Annual Review of Neuroscience, 49*, 471-494. https://doi.org/10.1146/annurev-neuro-102124-031410
 
Gazdar, G. (1979). *Pragmatics: Implicature, presupposition, and logical form*. Academic Press.
 
Gershman, S. J. (2019). What does the free energy principle tell us about the brain? *Neurons, Behavior, Data analysis, and Theory, 2*(3). https://doi.org/10.51628/001c.10839
 
Geurts, B. (2010). *Quantity implicatures*. Cambridge University Press. https://doi.org/10.1017/CBO9780511975158
 
Geurts, B., & Pouscoulous, N. (2009). Embedded implicatures?!? *Semantics and Pragmatics, 2*, Article 4, 1-34. https://doi.org/10.3765/sp.2.4
 
Givant, S., & Halmos, P. (2009). *Introduction to Boolean algebras*. Springer. https://doi.org/10.1007/978-0-387-68436-9
 
Goodman, N. D., & Frank, M. C. (2016). Pragmatic language interpretation as probabilistic inference. *Trends in Cognitive Sciences, 20*(11), 818-829. https://doi.org/10.1016/j.tics.2016.08.005
 
Goodman, N. D., & Stuhlmüller, A. (2013). Knowledge and implicature: Modeling language understanding as social cognition. *Topics in Cognitive Science, 5*(1), 173-184. https://doi.org/10.1111/tops.12007
 
Grice, H. P. (1975). Logic and conversation. In P. Cole & J. L. Morgan (Eds.), *Syntax and semantics: Vol. 3. Speech acts* (pp. 41-58). Academic Press.
 
Griffiths, T. L., Lieder, F., & Goodman, N. D. (2015). Rational use of cognitive resources: Levels of analysis between the computational and the algorithmic. *Topics in Cognitive Science, 7*(2), 217-229. https://doi.org/10.1111/tops.12142
 
Gutzmann, D. (2021). Semantics vs. pragmatics. In D. Gutzmann, L. Matthewson, C. Meier, H. Rullmann, & T. E. Zimmermann (Eds.), *The Wiley Blackwell companion to semantics* (pp. 1-31). Wiley. https://doi.org/10.1002/9781118788516.sem049 **[Year unresolved: Crossref records the chapter and the volume as 2020 (online); the print volume is dated 2021. Pick one and use it for every Companion chapter cited.]**
 
Hertwig, R., Barron, G., Weber, E. U., & Erev, I. (2004). Decisions from experience and the effect of rare events in risky choice. *Psychological Science, 15*(8), 534-539. https://doi.org/10.1111/j.0956-7976.2004.00715.x
 
Hirschberg, J. B. (1985). *A theory of scalar implicature* [Doctoral dissertation, University of Pennsylvania]. ProQuest Dissertations & Theses.
 
Hofstadter, D. R. (1979). *Gödel, Escher, Bach: An eternal golden braid*. Basic Books.
 
Horn, L. R. (1972). *On the semantic properties of logical operators in English* [Unpublished doctoral dissertation]. University of California, Los Angeles.
 
Horn, L. R. (1984). Toward a new taxonomy for pragmatic inference: Q-based and R-based implicature. In D. Schiffrin (Ed.), *Meaning, form, and use in context: Linguistic applications* (pp. 11-42). Georgetown University Press.
 
Huang, Y. T., & Snedeker, J. (2009). Online interpretation of scalar quantifiers: Insight into the semantics–pragmatics interface. *Cognitive Psychology, 58*(3), 376-415. https://doi.org/10.1016/j.cogpsych.2008.09.001
 
Ippolito, M. (2010). Embedded implicatures? Remarks on the debate between globalist and localist theories. *Semantics and Pragmatics, 3*, Article 5, 1-15. https://doi.org/10.3765/sp.3.5
 
Jaszczolt, K. M. (2012). Semantics/pragmatics boundary disputes. In C. Maienborn, K. von Heusinger, & P. Portner (Eds.), *Semantics: An international handbook of natural language meaning* (Vol. 3, pp. 2333-2360). De Gruyter Mouton.
 
Jones, M., & Love, B. C. (2011). Bayesian Fundamentalism or Enlightenment? On the explanatory status and theoretical contributions of Bayesian models of cognition. *Behavioral and Brain Sciences, 34*(4), 169-188. https://doi.org/10.1017/S0140525X10003134
 
Katzir, R. (2007). Structurally-defined alternatives. *Linguistics and Philosophy, 30*(6), 669-690. https://doi.org/10.1007/s10988-008-9029-y
 
Katzir, R., & Singh, R. (2013). Constraints on the lexicalization of logical operators. *Linguistics and Philosophy, 36*(1), 1-29. https://doi.org/10.1007/s10988-013-9130-8
 
Kauffman, L. H. (2005). EigenForm. *Kybernetes, 34*(1/2), 129-150. https://doi.org/10.1108/03684920510575780
 
Keller, G. B., & Mrsic-Flogel, T. D. (2018). Predictive processing: A canonical cortical computation. *Neuron, 100*(2), 424-435. https://doi.org/10.1016/j.neuron.2018.10.003
 
Kennedy, C. (2007). Vagueness and grammar: The semantics of relative and absolute gradable adjectives. *Linguistics and Philosophy, 30*(1), 1-45. https://doi.org/10.1007/s10988-006-9008-0
 
Kennedy, C., & McNally, L. (2005). Scale structure, degree modification, and the semantics of gradable predicates. *Language, 81*(2), 345-381.
 
Knill, D. C., & Pouget, A. (2004). The Bayesian brain: The role of uncertainty in neural coding and computation. *Trends in Neurosciences, 27*(12), 712-719. https://doi.org/10.1016/j.tins.2004.10.007
 
Kogo, N., & Trengove, C. (2015). Is predictive coding theory articulated enough to be testable? *Frontiers in Computational Neuroscience, 9*, Article 111. https://doi.org/10.3389/fncom.2015.00111
 
Kratzer, A. (1981). The notional category of modality. In H. J. Eikmeyer & H. Rieser (Eds.), *Words, worlds, and contexts: New approaches in word semantics* (pp. 38-74). De Gruyter. https://doi.org/10.1515/9783110842524-004
 
Kratzer, A., & Shimoyama, J. (2002). Indeterminate pronouns: The view from Japanese. In Y. Otsu (Ed.), *Proceedings of the 3rd Tokyo Conference on Psycholinguistics* (pp. 1-25). Hituzi Syobo.
 
Kwisthout, J., & van Rooij, I. (2020). Computational resource demands of a predictive Bayesian brain. *Computational Brain & Behavior, 3*(2), 174-188. https://doi.org/10.1007/s42113-019-00032-3
 
Lakatos, I. (1970). Falsification and the methodology of scientific research programmes. In I. Lakatos & A. Musgrave (Eds.), *Criticism and the growth of knowledge* (pp. 91-196). Cambridge University Press. https://doi.org/10.1017/CBO9781139171434.009
 
Lassiter, D., & Goodman, N. D. (2017). Adjectival vagueness in a Bayesian model of interpretation. *Synthese, 194*(10), 3801-3836. https://doi.org/10.1007/s11229-015-0786-1 **[Volume, issue, pages and DOI verified 2026-09-22 against Crossref. Still open: whether Xiang et al. (2022) build their LG model on this paper or on Lassiter & Goodman (2013, SALT 23) — that is a question about their paper, not about this entry.]**
 
Lauritzen, S. L., & Spiegelhalter, D. J. (1988). Local computations with probabilities on graphical structures and their application to expert systems. *Journal of the Royal Statistical Society: Series B (Methodological), 50*(2), 157-194. https://doi.org/10.1111/j.2517-6161.1988.tb01721.x
 
Levinson, S. C. (2000). *Presumptive meanings: The theory of generalized conversational implicature*. MIT Press. https://doi.org/10.7551/mitpress/5526.001.0001
 
Lewis, A. G., & Bastiaansen, M. (2015). A predictive coding framework for rapid neural dynamics during sentence-level language comprehension. *Cortex, 68*, 155-168. https://doi.org/10.1016/j.cortex.2015.02.014
 
Lieder, F., & Griffiths, T. L. (2020). Resource-rational analysis: Understanding human cognition as the optimal use of limited computational resources. *Behavioral and Brain Sciences, 43*, Article e1. https://doi.org/10.1017/S0140525X1900061X
 
Lillicrap, T. P., Cownden, D., Tweed, D. B., & Akerman, C. J. (2016). Random synaptic feedback weights support error backpropagation for deep learning. *Nature Communications, 7*, Article 13276. https://doi.org/10.1038/ncomms13276
 
Litwin, P., & Miłkowski, M. (2020). Unification by fiat: Arrested development of predictive processing. *Cognitive Science, 44*(7), Article e12867. https://doi.org/10.1111/cogs.12867
 
MacKay, D. J. C. (1998). Choice of basis for Laplace approximation. *Machine Learning, 33*(1), 77-86. https://doi.org/10.1023/A:1007558615313
 
Magri, G. (2011). Another argument for embedded scalar implicatures based on oddness in downward-entailing environments. *Semantics and Pragmatics, 4*, Article 6, 1-51. https://doi.org/10.3765/sp.4.6
 
Marr, D. (1982). *Vision: A computational investigation into the human representation and processing of visual information*. W. H. Freeman.
 
MICrONS Consortium. (2025). Functional connectomics spanning multiple areas of mouse visual cortex. *Nature, 640*, 435-447. https://doi.org/10.1038/s41586-025-08790-w
 
Millidge, B., Seth, A., & Buckley, C. L. (2021). *Predictive coding: A theoretical and experimental review*. arXiv. https://doi.org/10.48550/arXiv.2107.12979
 
Millidge, B., Tschantz, A., & Buckley, C. L. (2022). Predictive coding approximates backprop along arbitrary computation graphs. *Neural Computation, 34*(6), 1329-1368.
 
Millidge, B., Tschantz, A., Seth, A., & Buckley, C. L. (2020). *Relaxing the constraints on predictive coding models*. arXiv. https://doi.org/10.48550/arXiv.2010.01047
 
Nern, A., Loesche, F., Takemura, S., Burnett, L. E., Dreher, M., Gruntman, E., Hoeller, J., Huang, G. B., Januszewski, M., Klapoetke, N. C., Koskela, S., Longden, K. D., Lu, Z., Preibisch, S., Qiu, W., Rogers, E. M., Seenivasan, P., Zhao, A., Bogovic, J., ... Reiser, M. B. (2025). Connectome-driven neural inventory of a complete visual system. *Nature, 641*, 1225-1237. https://doi.org/10.1038/s41586-025-08746-0
 
Nieuwland, M. S., Ditman, T., & Kuperberg, G. R. (2010). On the incrementality of pragmatic processing: An ERP investigation of informativeness and pragmatic abilities. *Journal of Memory and Language, 63*(3), 324-346. https://doi.org/10.1016/j.jml.2010.06.005
 
Ott, J., Linstead, E., LaHaye, N., & Baldi, P. (2020). Learning in the machine: To share or not to share? *Neural Networks, 126*, 235-249.
 
Pearl, J. (1988). *Probabilistic reasoning in intelligent systems: Networks of plausible inference*. Morgan Kaufmann.
 
Pitt, M. A., & Myung, I. J. (2002). When a good fit can be bad. *Trends in Cognitive Sciences, 6*(10), 421-425. https://doi.org/10.1016/S1364-6613(02)01964-2
 
Pogodin, R., Mehta, Y., Lillicrap, T. P., & Latham, P. E. (2021). Towards biologically plausible convolutional networks. *Advances in Neural Information Processing Systems, 34*, 13924-13936.
 
Popper, K. (2002). *The logic of scientific discovery*. Routledge. (Original work published 1959)
 
Potts, C., Lassiter, D., Levy, R., & Frank, M. C. (2016). Embedded implicatures as pragmatic inferences under compositional lexical uncertainty. *Journal of Semantics, 33*(4), 755-802. https://doi.org/10.1093/jos/ffv012
 
Qing, C., & Franke, M. (2014). Gradable adjectives, vagueness, and optimal language use: A speaker-oriented model. *Semantics and Linguistic Theory, 24*, 23-41. https://doi.org/10.3765/salt.v24i0.2412 **[As cited by Xiang et al. (2022); verify against the source.]**
 
Quine, W. V. (1951). Two dogmas of empiricism. *The Philosophical Review, 60*(1), 20-43. https://doi.org/10.2307/2181906
 
Rao, R. P. N., & Ballard, D. H. (1999). Predictive coding in the visual cortex: A functional interpretation of some extra-classical receptive-field effects. *Nature Neuroscience, 2*(1), 79-87. https://doi.org/10.1038/4580
 
Rizzi, L. (2001). Relativized minimality effects. In M. Baltin & C. Collins (Eds.), *The handbook of contemporary syntactic theory* (pp. 89-110). Blackwell. https://doi.org/10.1002/9780470756416.ch4
 
Roberts, S., & Pashler, H. (2000). How persuasive is a good fit? A comment on theory testing. *Psychological Review, 107*(2), 358-367. https://doi.org/10.1037/0033-295X.107.2.358
 
Ronai, E., & Xiang, M. (2024). What could have been said? Alternatives and variability in pragmatic inferences. *Journal of Memory and Language, 136*, 104507. https://doi.org/10.1016/j.jml.2024.104507
 
Rooth, M. (1985). *Association with focus* [Doctoral dissertation, University of Massachusetts Amherst].
 
Rooth, M. (1992). A theory of focus interpretation. *Natural Language Semantics, 1*(1), 75-116. https://doi.org/10.1007/BF02342617
 
Rosen, R. (1985). *Anticipatory systems: Philosophical, mathematical and methodological foundations*. Pergamon Press.
 
Rotstein, C., & Winter, Y. (2004). Total adjectives vs. partial adjectives: Scale structure and higher-order modifiers. *Natural Language Semantics, 12*, 259-288.
 
Russell, S., & Subramanian, D. (1995). Provably bounded-optimal agents. *Journal of Artificial Intelligence Research, 2*, 575-609. https://doi.org/10.1613/jair.133
 
Salinas, E., & Thier, P. (2000). Gain modulation: A major computational principle of the central nervous system. *Neuron, 27*(1), 15-21. https://doi.org/10.1016/S0896-6273(00)00004-0
 
Sassoon, G. W. (2010). Measurement theory in linguistics. *Synthese, 174*(1), 151-180. https://doi.org/10.1007/s11229-009-9687-5
 
Sassoon, G. W. (2013). A typology of multidimensional adjectives. *Journal of Semantics, 30*(3), 335-380. https://doi.org/10.1093/jos/ffs012
 
Sauerland, U. (2004). Scalar implicatures in complex sentences. *Linguistics and Philosophy, 27*(3), 367-391. https://doi.org/10.1023/B:LING.0000023378.71748.db
 
Sauerland, U. (2012). The computation of scalar implicatures: Pragmatic, lexical or grammatical? *Language and Linguistics Compass, 6*(1), 36-49. https://doi.org/10.1002/lnc3.321
 
Schlegel, P., Yin, Y., Bates, A. S., Dorkenwald, S., Eichler, K., Brooks, P., Han, D. S., Gkantia, M., Dos Santos, M., Munnelly, E. J., Badalamente, G., Serrano Capdevila, L., Sane, V. A., Pleijzier, M. W., Tamimi, I. F. M., Dunne, C. R., Salgarella, I., Javier, A., Fang, S., … Jefferis, G. S. X. E. (2024). Whole-brain annotation and multi-connectome cell typing of *Drosophila*. *Nature, 634*, 139-152. https://doi.org/10.1038/s41586-024-07686-5
 
Shapson-Coe, A., Januszewski, M., Berger, D. R., Pope, A., Wu, Y., Blakely, T., Schalek, R. L., Li, P. H., Wang, S., Maitin-Shepard, J., Karlupia, N., Dorkenwald, S., Sjostedt, E., Leavitt, L., Lee, D., Troidl, J., Collman, F., Bailey, L., Fitzmaurice, A., ... Lichtman, J. W. (2024). A petavoxel fragment of human cerebral cortex reconstructed at nanoscale resolution. *Science, 384*(6696), Article eadk4858. https://doi.org/10.1126/science.adk4858
 
Simon, H. A. (1962). The architecture of complexity. *Proceedings of the American Philosophical Society, 106*(6), 467-482.
 
Smith, N. V. (1986). [Review of the book *The grammatical basis of linguistic performance: Language use and acquisition*, by R. C. Berwick & A. S. Weinberg]. *Journal of Linguistics, 22*(1), 222-229. https://doi.org/10.1017/S0022226700010690
 
Sperber, D., & Wilson, D. (1995). *Relevance: Communication and cognition* (2nd ed.). Blackwell.
 
Spohn, W. (1988). Ordinal conditional functions: A dynamic theory of epistemic states. In W. L. Harper & B. Skyrms (Eds.), *Causation in decision, belief change, and statistics* (Vol. 2, pp. 105-134). Kluwer Academic Publishers. https://doi.org/10.1007/978-94-009-2865-7_6
 
Spratling, M. W. (2013). Distinguishing theory from implementation in predictive coding accounts of brain function. *Behavioral and Brain Sciences, 36*(3), 231-232. https://doi.org/10.1017/S0140525X12002178
 
Stalnaker, R. C. (1999). Assertion. In *Context and content: Essays on intentionality in speech and thought* (pp. 78-95). Oxford University Press. https://doi.org/10.1093/0198237073.003.0005 (Original work published 1978)
 
Thakur, V. N., Basso, M. A., Ditterich, J., & Knowlton, B. J. (2021). Implicit and explicit learning of Bayesian priors differently impacts bias during perceptual decision-making. *Scientific Reports, 11*, Article 16932. https://doi.org/10.1038/s41598-021-95833-7
 
Tomlinson, J. M., Jr., Bailey, T. M., & Bott, L. (2013). Possibly all of that and then some: Scalar implicatures are understood in two steps. *Journal of Memory and Language, 69*(1), 18-35. https://doi.org/10.1016/j.jml.2013.02.003
 
Turing, A. M. (1936). On computable numbers, with an application to the Entscheidungsproblem. *Proceedings of the London Mathematical Society, s2-42*(1), 230-265. https://doi.org/10.1112/plms/s2-42.1.230
 
Turrigiano, G. G., Leslie, K. R., Desai, N. S., Rutherford, L. C., & Nelson, S. B. (1998). Activity-dependent scaling of quantal amplitude in neocortical neurons. *Nature, 391*(6670), 892-896. https://doi.org/10.1038/36103
 
van Rooij, I. (2008). The tractable cognition thesis. *Cognitive Science, 32*(6), 939-984. https://doi.org/10.1080/03640210801897856
 
van Rooij, R. (2011). Measurement and interadjective comparisons. *Journal of Semantics, 28*(3), 335-358. https://doi.org/10.1093/jos/ffq018
 
van Tiel, B., van Miltenburg, E., Zevakhina, N., & Geurts, B. (2016). Scalar diversity. *Journal of Semantics, 33*(1), 137-175. https://doi.org/10.1093/jos/ffu017
 
Vickers, S. (1989). *Topology via logic*. Cambridge University Press.
 
Walsh, K. S., McGovern, D. P., Clark, A., & O'Connell, R. G. (2020). Evaluating the neurophysiological evidence for predictive processing as a model of perception. *Annals of the New York Academy of Sciences, 1464*(1), 242-268. https://doi.org/10.1111/nyas.14321
 
Whittington, J. C. R., & Bogacz, R. (2017). An approximation of the error backpropagation algorithm in a predictive coding network with local Hebbian synaptic plasticity. *Neural Computation, 29*(5), 1229-1262. https://doi.org/10.1162/NECO_a_00949
 
Wolpert, D. H. (2008). Physical limits of inference. *Physica D: Nonlinear Phenomena, 237*(9), 1257-1281. https://doi.org/10.1016/j.physd.2008.03.040
 
Wu, S.-W., Delgado, M. R., & Maloney, L. T. (2009). Economic decision-making compared with an equivalent motor task. *Proceedings of the National Academy of Sciences, 106*(15), 6088-6093. https://doi.org/10.1073/pnas.0900102106
 
Xiang, M., Kennedy, C., Xu, W., & Leffel, T. (2022). Pragmatic reasoning and semantic convention: A case study on gradable adjectives. *Semantics and Pragmatics, 15*, Article 9. https://doi.org/10.3765/sp.15.9
 
Yalcin, S. (2012). Bayesian expressivism. *Proceedings of the Aristotelian Society, 112*(2), 123-160. https://doi.org/10.1111/j.1467-9264.2012.00329.x
 
Zador, A. M. (2019). A critique of pure learning and what artificial neural networks can learn from animal brains. *Nature Communications, 10*, Article 3770. https://doi.org/10.1038/s41467-019-11786-6
 
**Dropped with this revision:** Cover & Thomas (2006), which supported the KL-versus-communicative-utility discussion cut from §2.3.
