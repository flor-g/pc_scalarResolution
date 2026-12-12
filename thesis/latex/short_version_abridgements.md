# What the short version abridges from Draft 2

Sicong Flora Gu, 3 December 2026; revised 4 December 2026

The submitted short version, *A Predictive Coding Model of Scalar Resolution*, has a body of 5,979 words. It is condensed from Draft 2, *Scalar Resolution under Local Computation*, whose body runs to about 36,000 words. The short version is a new text, not a selection of Draft 2's sections: each section of the short version draws on one or more sections of Draft 2 and restates them in compressed form. Draft 2 remains the complete statement of the argument, and the notebook `main.ipynb` reproduces every number that either text reports.

This report lists, section by section, what the short version keeps from Draft 2 and what it leaves out. Section numbers prefixed "D" refer to Draft 2, and section numbers prefixed "S" to the short version.

## Overview

| Short version | Words | Draft 2 source | Words in Draft 2 |
|---|---:|---|---:|
| S1 Introduction (S1.1 RSA and prior-based strengthening; S1.2 Absolute adjectives) | 1,097 | D0, D1 | 5,412 |
| S2 Predictive coding under the free-energy principle | 443 | D2 | 2,005 |
| S3 Proposed architecture | 1,695 | D3 | 5,399 |
| S4 Scalar implicature | 799 | D4.1 | 4,429 |
| S5 Absolute adjectives from Xiang et al. (2022) | 706 | D4.2 | 4,213 |
| S6 An additional level representing alternatives | 697 | D5 | 9,917 |
| S7 Discussion and conclusion | 500 | D6 | 4,523 |

Word counts are of body prose and exclude headings, captions, displayed equations, tables, footnotes and references; each inline formula counts as one word, and tokens without a letter or digit, such as dashes, are not counted. The short version's counts are those of 11 December 2026, after its citations of the technical supplement were shortened to TS1–TSD; Draft 2's are those of 4 December 2026. The cuts are proportionally smallest in the architecture and the two evaluations, and largest in the conjectures (D5) and the discussion (D6). Draft 2's conclusion already places the conjectures outside the thesis about the present architecture, so the short version reduces them to a statement of the proposal, its readings of *some*, its motivations, and one sentence for each conjecture.

## S1 Introduction (from D0 and D1)

**Kept.**
- The opening question: why *some*, which is compatible with *all*, is often understood as *some but not all*, with the working definitions of scalar resolution, scalar implicature and scalar strengthening.
- Absolute adjectives as the second phenomenon.
- The Gricean, grammatical and RSA explanations, each in one sentence, and the point that assigning content to semantics or pragmatics does not fix the process.
- The three questions (the computational constraint, feedforward or recurrent resolution, and algorithmic-level peculiarities), with Marr's distinction stated in one sentence.
- The thesis statement and the features that delimit it (the dependence on the number of atoms and on the represented scale's boundary, the clamped lexical entry, and the locality departure at two utility dimensions).
- RSA's three equations (D1.2) and the dependence of prior-based strengthening on the world state prior, with Degen et al. (2015) and Cremers et al. (2023) (D1.3).
- Xiang et al.'s (2022) findings for the absolute classes, and the dispute over whether antonyms divide a scale without remainder (D1.7.3).

**Left out.**
- The qualification of Marr's levels as a conjectural response to limits of observability, and the distinctions between Bayesian inference and predictive coding and between theory and circuit implementation (D0).
- The paragraph on the many-to-one relation between architectures and behaviour (D0); one sentence of it survives in S7.
- The Lakatos framing of the conjectures and the roadmap paragraph (D0).
- The Gricean derivation and the effect of form on the inference (D1.1).
- Wonky-world RSA, and the anti-exhaustive direction of belief change beyond its mention with Cremers et al. (D1.3).
- Grammatical exhaustification and embedded readings (D1.4).
- Context sets, priors and the demarcation problem, including the limit condition on RSA's exclusion of the all-state (D1.5).
- The source and bounds of alternatives (D1.6).
- What a scale is, and the square of opposition with its unlexicalized O corner (D1.7.1–D1.7.2).
- The RSA models fitted by Xiang et al. in detail (D1.7.3).
- Borderline cases: supervaluation, stable atoms and affirmable assertions (D1.8).

## S2 Predictive coding (from D2)

**Kept.**
- Rao and Ballard's (1999) architecture and Friston's free-energy framework, each in one sentence.
- Bogacz's (2017) two conditions, local computation and local plasticity.
- Bogacz's scalar example, the prediction errors as gradients of one objective, and learning by the same objective.
- The variational formulation and the sign convention (Bogacz's $F$ is maximized).
- The ways in which locality can fail, including the shared parameter that arises in S3.

**Left out.**
- The Bayesian brain hypothesis (D2.1).
- Bogacz's delta point estimate and its relation to the variational bound (D2.2). His interneuron construction for covariance learning appears only in a footnote.
- Other notions of locality, from message passing and encapsulation to phases and tractability (D2.3).
- The challenges to the framework, including precision weighting (D2.4); S7 keeps one clause on the contested status of predictive coding.
- Elicitation, falsifiability and stipulations (D2.5).

## S3 Proposed architecture (from D3)

**Kept.**
- The design strategy of determinacy and its three choices (D3.0).
- The hidden state, the complete scale $[0,1]$ in the logit coordinate, and the grid with its half-width (D3.2).
- The lexical field, the base world prior and the finite lexical strength (D3.2).
- The prediction chain and the threshold set by the number of atoms (D3.3).
- The utility map with one plastic gain, the two-column basis and the parity argument for two columns (D3.3, D3.5).
- The objective, the unique maximizer at a fixed gain, and the closed form of the settled field (D3.3–D3.4, D3.7).
- The locality of each state update, shown with the figure of the network (also Fig. 2 of Draft 2).
- Learning from the zero start, the reported asymptote, and the critical-damping bound on the three timescales (D3.4).
- The failure of local plasticity at two utility dimensions, stated without repair (D3.4).
- The two read-outs (D3.6).
- The differences from RSA: no unobserved utterance in the objective, the literal listener as a limit of the architecture, the treatment of *some*, and recurrent rather than staged processing (D3.7).

**Left out.**
- The exact-Bayesian alternative (D3.0) and the list of commitments as a separate section (D3.1).
- The rationale for discretization and the reasons for the field representation (D3.2).
- The decoder at the utterance level, the derivation of the threshold formula and the endpoint cells (D3.3).
- The reciprocal mappings, the projection's invariance to constant shifts and the analysis of the coupling condition (D3.3).
- The objections to weight sharing and the biological mechanisms reviewed against them, the second motivation for a single gain, and the descending relay (D3.4).
- The detail of the read-outs: density values against masses, and the coordinate dependence of the mode (D3.6).
- The role of world knowledge in the two accounts, and the relation between the tempered field and RSA's literal listener (D3.7).

## S4 Scalar implicature (from D4.1)

**Kept.**
- H1 and the domain restriction (D4.1.0).
- The literal listener and the tempered control as baselines, and the five base world priors at $\Lambda=512$ (D4.1.1).
- The mode and mass criteria (D4.1.2).
- The specification checks, in one sentence (D4.1.3).
- The results under the five priors, with the mass table (D4.1.4).
- The override law $\Lambda_{\mathrm{crit}}\approx\alpha\log(2n)$ (D4.1.5).
- The cost of learning beyond the onset of the criteria (D4.1.6).
- What the results support: H1 at $Z=6$ and its failure at wider half-widths, the least number of atoms, and the inconsistent direction of strengthening (D4.1.7).

**Left out.**
- The decomposition of the total change and the choice between the prior and the literal listener as baseline (D4.1.1).
- The comparison of Degen et al.'s two prior elicitations (D4.1.1).
- The cell boundaries' effect on the criteria (D4.1.2).
- The grid and gain controls in detail (D4.1.3).
- The large-gain limit as an equation, and the anti-exhaustive comparison (D4.1.4).
- The concentration–strength plane in detail, with its floors (D4.1.5).
- The detail of the least-atom values at other half-widths and of the all-region masses by $n$, and the first-order analysis of the direction of displacement (D4.1.7).
- Figures: the concentration–strength plane, the plane at five half-widths, the cost figure and the direction figure (D Figs. 4, 5, 6 and 8).

## S5 Absolute adjectives from Xiang et al. (2022) (from D4.2)

**Kept.**
- H2 (D4.2.0).
- The data, the class-to-entry map, the fitted parameters and the stipulated links between the data and the model (D4.2.1).
- The uniform-prior control, in one sentence (D4.2.1).
- The located fits and the contributions of tempering and utility (D4.2.2).
- The matches, with the table of upward movement (D4.2.3).
- The mismatches in the minimum class (D4.2.4).
- The tilt and width projections of the two entries, in one sentence (D4.2.5).
- The departure of Experiment 2 from complementarity, the 23 participants who mark only the top image on at least half of their minimum-item responses, and the empirical literal listener's fits (D4.2.6).

**Left out.**
- The comparison with Xiang et al.'s parameterization and fitting procedure (D4.2.1).
- The mechanics of the partition of the five images, what the elicited responses measure, and the exposure ensemble (D4.2.1).
- The plateau of the maximum-class fit and the half-width dependence of the scores (D4.2.2).
- The gaps between classes by image type (D4.2.4).
- The sign of the learned gain and its cancellation identity, and the movement from the tempered control in detail (D4.2.5).
- The individual cut distributions and their comparison, except the unimodality check that S6 reports for Conjecture II, the flip, and the antonym-based construction of the minimum truth function (D4.2.6).
- Figures: the $R^2$ landscape and the antonym relation (D Figs. 9 and 11).

## S6 An additional level representing alternatives (from D5)

**Kept.**
- The two open problems that motivate the level: the locality departure and the antonym gap.
- The proposal in outline: a cascade of binary oppositions with one utility dimension per level, and the alternative as a cut inferred within the trial.
- The present gain as conventionalized alternatives: other entries act only through the gain learned across exposure, so no alternative is selected for the current utterance (D5.2.1).
- The two readings of *some*: a cut below $+	heta_L$ gives the exhaustive reading, and a cut at $+	heta_L$ gives the reading of ignorance, so that scalar and ignorance implicatures differ within one belief (D5.2.3).
- Affirmability as the selection between the two readings, with focus and the partitive entailing affirmation (D5.2.3).
- The motivation from the quantifier evaluation: a cut below the cell of *all* could make mass shift hold where settlement now raises the mass on this cell, but would not supply mode shift (D5.2.5).
- The four conjectures, one sentence each, and their status (not implemented).
- The check of Conjecture II against Experiment 2's individual cuts: unimodality rejected for some minimum items with the participants who mark only the top image, and for no item without them (D5.3.2).

**Left out.**
- The problem of asymmetry between zero and one: scale identity, the two reversals and the flip, the elimination argument, and the two candidate explanations, including the topology of affirmable assertions (D5.1).
- The log-odds representation of an opposition, its involution, and the composition of tilt and width across levels (D5.2.2).
- The empty region at the lower lexical boundary, cuts at unlexicalized positions such as *most*, the partitive's scale, the objection from *some of the apples, and maybe all of them*, and the distinction between affirmed, presupposed and inferred content (D5.2.3).
- The motivations from locality and complexity, and the motivation from the antonym asymmetry beyond the gap (D5.2.4–D5.2.5).
- The four questions about alternatives, the symmetry problem, and the comparison with Katzir's structural alternatives (D5.2.6–D5.2.7).
- The premises and derivational requirements of each conjecture, including the two options for the cut dynamics (D5.3).
- The eight requirements that remain to be derived (D5.4).

## S7 Discussion and conclusion (from D6)

**Kept.**
- The conditional answers to the three questions (D6.7).
- The implicature result with its conditions, and the prediction of a least number of atoms (D6.6–D6.7).
- The interpretation of the scale-class comparison, including the elicited prior as a candidate source of the minimum-class discrepancy, the uniform-prior control, and the contrast with Xiang et al.'s threshold convention (D6.1).
- The limit on what a fit establishes, the contested status of predictive coding, and the main limitations (D6.5, D6.7).

**Left out.**
- The antonym issue as a separate discussion (D6.1).
- Realizability and halting (D6.2).
- Cost in the dynamics and the proposed cost proxies (D6.3).
- What the algorithm specifies (D6.4).
- The numerical substrate in detail, multidimensional adjectives, and the open read-out question (D6.5).
- The conditional predictions other than the least number of atoms, and the predictions of the extension (D6.6).
- The passage on falsifiability and underdetermination (Popper, Quine, Duhem) (D6.7).

## Figures, equations and footnotes

- **Figures.** The short version has five of Draft 2's eleven figures: the represented scale, the network, *some* under the five base world priors, the least number of atoms, and the degree profiles (D Figs. 1, 2, 3, 7 and 10). Their captions are shortened.
- **Equations.** The short version numbers 15 equations, against Draft 2's 33. The norm, the threshold formula and the override law appear inline. The omitted equations belong to the omitted material: the utility projection, the large-gain limit, the fit statistic, the gain-sign identity, the empirical literal listener, the equations of D5 and the cost equations of D6.
- **Footnotes.** The short version keeps 13 of Draft 2's 22 footnotes, adapted to its section numbers. The nine omitted footnotes belong to omitted material: grammatical locality, the kernel of a context set, the relay, scalar implicature against ignorance, the common ground, the attractor analogy, contrary regions, counting against measuring, and multidimensional adjectives.

## Differences other than abridgement

- **Title.** The short version is titled *A Predictive Coding Model of Scalar Resolution*.
- **Additions for the submission.** An acknowledgement, a linked contents page, and a contribution statement after the references.
