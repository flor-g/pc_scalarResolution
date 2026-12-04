# Edit pass over the short version, 2026-12-04

The user asked for an edit pass over the entire `thesis/short_version.md` (2026-12-04). The pass follows the
composition guide's editing entries (3, 4a–4d, 5, 6): it changes wording and placement, not claims. `edits.py` in
this folder applies E1–E32 (E30–E32 were added after the first run, with `python edits.py <file> E30 E31 E32`);
each replaced text occurred exactly once. The acknowledgement was not edited.

The body went from 5,957 to 5,977 words: E11, E22 and E23 add definitions, and E27 and E30–E32 remove repetition.

E33 moves Table 1 (caption and rows) from after the first paragraph of §4.3 to after the second, which
discusses it. Table 1 did not fit on the A4 page after the first paragraph, and the gap it left pushed two lines
of the reference list onto a page of their own; after the move the A4 PDF is 20 pages again.

Every edit is listed so that any one can be reversed.

## E1 (§1): repetition and inverted construction

- **Was:** Thus arises the question of how the listener arrives at *some but not all* when the lexical meaning permits *all*.
- **Now:** The question is how the listener arrives at this reading when the lexical meaning permits *all*.

## E2 (§1): 'besides … also' doubles the addition

- **Was:** gradable adjectives are also resolved along a scale (§1.2).
- **Now:** gradable adjectives are resolved along a scale (§1.2).

## E3 (§1): non-parallel 'not derive from … but through'

- **Was:** Grammatical accounts, by contrast, do not derive the inference from the Gricean premise but through an exhaustification operator (Chierchia et al., 2012).
- **Now:** Grammatical accounts, by contrast, derive the inference through an exhaustification operator rather than from the Gricean premise (Chierchia et al., 2012).

## E4 (§1): 'therefore' marks an inference the preceding sentence does not supply (guide 4d)

- **Was:** An account of the process must therefore specify what information each operation can use.
- **Now:** An account of the process must specify what information each operation can use.

## E5 (§1): 'that is, computing' does not attach to 'pass'

- **Was:** a single feedforward pass, that is, computing lexical, situational, and utility representations in succession,
- **Now:** a single feedforward pass, which computes lexical, situational, and utility representations in succession,

## E6 (§1): elliptical 'namely produced'

- **Was:** algorithmic-level peculiarities, namely produced by a model's representations
- **Now:** algorithmic-level peculiarities, that is, as patterns produced by a model's representations

## E7 (§1): demonstrative for an adjacent antecedent

- **Was:** The questions above presume
- **Now:** These questions presume

## E8 (§1): the defined term takes no article

- **Was:** can arise from the joint settlement without
- **Now:** can arise from joint settlement without

## E9 (§1): 'the learning rule' and 'local plasticity' repeated within one sentence

- **Was:** at which the learning rule violates local plasticity (§3.4).
- **Now:** at which the rule violates this condition (§3.4).

## E10 (§1): the paper refers to its proposal, not 'my proposal' (guide 6)

- **Was:** motivates my proposal of an additional level sketched in §6.
- **Now:** motivates the additional level proposed in §6.

## E11 (§1.2): classes defined before the findings that use them; elliptical 'and minimum-standard adjectives a non-zero degree'; short names introduced (guide 5)

- **Was:** Xiang et al. (2022) found distinct patterns of scalar interpretation across adjective classes. When participants inferred an object's degree from an utterance containing a gradable adjective, maximum-standard adjectives elicited choices concentrated at the maximum, and minimum-standard adjectives elicited choices across the non-minimal degrees (Xiang et al., 2022, Section 2.3.2). Maximum-standard adjectives conventionally require the maximal degree of a property, and minimum-standard adjectives a non-zero degree (Kennedy, 2007; Kennedy & McNally, 2005, p. 356). Thresholds reconstructed from mean truth judgements concentrated at the maximum for maximum-standard adjectives and at the first non-zero degree for minimum-standard adjectives.
- **Now:** Among absolute adjectives, maximum-standard adjectives conventionally require the maximal degree of a property, and minimum-standard adjectives require a non-zero degree (Kennedy, 2007; Kennedy & McNally, 2005, p. 356); below, they are called maximum and minimum adjectives. Xiang et al. (2022) found distinct patterns of scalar interpretation across these classes. When participants inferred an object's degree from an utterance containing a gradable adjective, maximum adjectives elicited choices concentrated at the maximum, and minimum adjectives elicited choices across the non-minimal degrees (Xiang et al., 2022, Section 2.3.2). Thresholds reconstructed from mean truth judgements concentrated at the maximum for maximum adjectives and at the first non-zero degree for minimum adjectives.

## E12 (§1.2): 'they' and 'their' have two candidate antecedents (guide 4a)

- **Was:** The RSA models they examined fitted the degree judgements relatively well, but their fits to truth-value judgements
- **Now:** The RSA models that Xiang et al. examined fitted the degree judgements relatively well, but the models' fits to truth-value judgements

## E13 (§2): 'both purposes' names its referents

- **Was:** explains how one objective serves both purposes.
- **Now:** explains how one objective serves both inference and learning.

## E14 (§3.1): Oxford comma

- **Was:** integration path or an arbitrary stopping tolerance
- **Now:** integration path, or an arbitrary stopping tolerance

## E15 (§3.1): '; thus' replaced by the plain consequence

- **Was:** Every variance $\sigma$ is fixed at one; thus the architecture performs no precision inference.
- **Now:** Every variance $\sigma$ is fixed at one, so the architecture performs no precision inference.

## E16 (§3.2): 'which … since' chain; 'its' has two candidate antecedents

- **Was:** which makes the entry defeasible, since a sufficiently concentrated base world prior can override its penalty.
- **Now:** which makes the entry defeasible: a sufficiently concentrated base world prior can override the entry's penalty.

## E17 (§3.4): states when utility is disconnected

- **Was:** With utility disconnected, the equilibrated field is the *tempered control*
- **Now:** At this value utility is disconnected, and the equilibrated field is the *tempered control*

## E18 (§3.5): a one-sentence paragraph joined to the paragraph it completes

- **Was:** (`main.ipynb` appendix D, hereafter nbax D, §5).

The dependence of $L_1$ on $L_0$
- **Now:** (`main.ipynb` appendix D, hereafter nbax D, §5). The dependence of $L_1$ on $L_0$

## E19 (§4.3): 'it' has two candidate antecedents

- **Was:** whereas under the concentrated prior it holds most of the mass.
- **Now:** whereas under the concentrated prior the cell holds most of the mass.

## E20 (§4.3): the quantity named as elsewhere

- **Was:** Settlement reduces the mass on *all* from 0.96 to 0.44,
- **Now:** Settlement reduces the mass on the cell of *all* from 0.96 to 0.44,

## E21 (§4.4): 'it' resolved

- **Was:** the stronger an entry must be to withstand it,
- **Now:** the stronger an entry must be to withstand the prior,

## E22 (§5.1): the image types named at first use

- **Was:** H2 is assessed on the literal listener in all four conditions, the two absolute classes under two image types, at every sampled $n$.
- **Now:** H2 is assessed on the literal listener in all four conditions (the two absolute classes under two image types, shapes and artefacts) at every sampled $n$.

## E23 (§5.1): the three experiments introduced before §5 cites them by number; the relative items counted

- **Was:** The data contain 96 items from Xiang et al. (2022). The 56 items of the absolute classes are modelled, whereas the relative adjectives require
- **Now:** Xiang et al. (2022) elicited priors (Experiment 1), truth-value judgements (Experiment 2), and degree choices (Experiment 3) for 96 items. The 56 items of the absolute classes are modelled, whereas the 40 items of relative adjectives require

## E24 (§5.1): 'the account' names this paper

- **Was:** which the account takes to be unstable for gradable predicates
- **Now:** which this paper takes to be unstable for gradable predicates

## E25 (§5.2): 'this' and 'It' resolved

- **Was:** The lexical entry alone explains this. It makes the lower part of the scale less probable,
- **Now:** The lexical entry alone explains this movement: the entry makes the lower part of the scale less probable,

## E26 (§5.2): 'question' as a verb of doubt is 'call into question'

- **Was:** The truth judgements also question the assumption
- **Now:** The truth judgements also call into question the assumption

## E27 (§7): repeats §3.4's sentence on the departure

- **Was:** but fails at the two implemented, and this paper states the departure without repairing it.
- **Now:** but fails at the two implemented (§3.4).

## E28 (§7): 'whose' has two candidate antecedents

- **Was:** motivated by locality and by the asymmetry between antonyms, whose algebra and empirical consequences remain to be developed.
- **Now:** motivated by locality and by the asymmetry between antonyms; the algebra and empirical consequences of this level remain to be developed.

## E29 (footnote qmass): repeats footnote q, which §3.5 already cites

- **Was:** Normalizing the exponential of the field is the additional read-out convention described in §3.5, distinct from the delta approximation over inferred field variables.
- **Now:** (deleted)

## E30 (§3.4): §3.1 already states that results are reported at the asymptotic gain

- **Was:** Results are reported at the asymptote $\theta_u^\ast$, which is finite under
- **Now:** The asymptote $\theta_u^\ast$ (§3.1) is finite under

## E31 (§4.4): the paragraph's first two sentences state one finding twice

- **Was:** The implicature does not depend on learning the gain to its asymptote. Under $\mathrm{Beta}(64,1)$, every criterion is satisfied long before the gain reaches its asymptote. Further learning
- **Now:** Under $\mathrm{Beta}(64,1)$, every criterion is satisfied long before the gain reaches its asymptote, so the implicature does not depend on learning the gain to completion. Further learning

## E32 (§6): repeats §3.5's sentence on the gain; the pointer suffices

- **Was:** The extension also changes where an alternative enters interpretation. In the present architecture, other entries influence interpretation only through the gain learned across exposure (§3.5), so an implicature produced through the gain is conventionalized:
- **Now:** The extension also changes where an alternative enters interpretation. Because other entries act only through the learned gain (§3.5), an implicature produced through the gain is conventionalized:

## E33 (§4.3): Table 1 placed after the paragraph that discusses it

- **Was:** Fig. 3, first paragraph, Table 1, second paragraph ("The masses in Table 1 show the same pattern…").
- **Now:** Fig. 3, first paragraph, second paragraph, Table 1.
