# <a id="toc" name="toc"></a>Table of contents

The supplement has thirteen units, numbered in hexadecimal: TS1 to TS7, then TS8, TS9 and TSA to
TSD. The paper cites them in this form (TS3 §4, TSC §3). Equation numbers run in one sequence,
(1)–(41), through TS3 to TS7; each of TS8 to TSD numbers its own equations after the unit, (8.1),
(9.1), (A.1) and so on.

| Unit | | Equations |
|---|---|---|
| TS1 | [Scalar inference as predictive coding](ts1_scalar_inference.md#tc1) |  |
| TS2 | [High-level predictive-coding pseudocode (reference implementation plan)](ts2_bogacz_construction.md#tc2) |  |
|  | &emsp;[Bogacz's construction in one dimension, step by step](ts2_bogacz_construction.md#tc2-bogacz) |  |
|  | &emsp;[the pseudocode listing itself](ts2_bogacz_construction.md#pseudocode) |  |
| TS3 | [Three-level predictive-coding network over a continuous world state](ts3_network.md#tc3) | **(1)–(22)** |
|  | &emsp;[1. State space and numerical substrate](ts3_network.md#tc3-1) | (1)–(3) |
|  | &emsp;[2. Inventory of quantities](ts3_network.md#tc3-2) | (4) |
|  | &emsp;[3. Fixed quantities and their algebraic dependencies](ts3_network.md#tc3-3) | (5), (6) |
|  | &emsp;[4. Generative model](ts3_network.md#tc3-4) | (7)–(12) |
|  | &emsp;[5. Free energy](ts3_network.md#tc3-5) | (13) |
|  | &emsp;[6. Targets of the variational quantities](ts3_network.md#tc3-6) | (14)–(17) |
|  | &emsp;[7. Dynamics](ts3_network.md#tc3-7) | (18)–(20) |
|  | &emsp;[8. Convergence](ts3_network.md#tc3-8) |  |
|  | &emsp;&emsp;[8.1 $F$ is strictly concave in $x$](ts3_network.md#tc3-8-1) | (21) |
|  | &emsp;&emsp;[8.2 The fast subsystem converges](ts3_network.md#tc3-8-2) |  |
|  | &emsp;&emsp;[8.3 The error units do not disturb this](ts3_network.md#tc3-8-3) |  |
|  | &emsp;&emsp;[8.4 The proof does not depend on dimension or basis](ts3_network.md#tc3-8-4) | (22) |
|  | &emsp;&emsp;[8.5 The slow parameter](ts3_network.md#tc3-8-5) |  |
|  | &emsp;&emsp;[8.6 A note on what the convergence in this section does and does not show](ts3_network.md#tc3-8-6) |  |
|  | &emsp;[9. Foreseen extensions](ts3_network.md#tc3-9) |  |
|  | &emsp;&emsp;[9.1 The flat direction: resolved, with a standing requirement](ts3_network.md#tc3-9-1) |  |
|  | &emsp;&emsp;[9.2 One-dimensional dense-scale predicates](ts3_network.md#tc3-9-2) |  |
|  | &emsp;&emsp;[9.3 Multidimensional predicates](ts3_network.md#tc3-9-3) |  |
|  | &emsp;[**Code:** `network.py`, the three-level network over a continuous world state](ts3_network.md#code1) |  |
| TS4 | [Evaluation](ts4_evaluation.md#tc4) | **(23)–(28)** |
|  | &emsp;[Part A](ts4_evaluation.md#tc4-parta) |  |
|  | &emsp;[Part B](ts4_evaluation.md#tc4-partb) |  |
|  | &emsp;[Part C](ts4_evaluation.md#tc4-partc) | (23), (24) |
|  | &emsp;[Part D](ts4_evaluation.md#tc4-partd) |  |
|  | &emsp;[Reporting statistics](ts4_evaluation.md#tc4-reporting-statistics) | (25)–(27) |
|  | &emsp;[Integration cost and conditioning](ts4_evaluation.md#tc4-integration-cost) | (28) |
|  | &emsp;[**Code:** `ts4_evaluation.py`, specification checks, the demonstration, and the semantic question](ts4_evaluation.md#code2) |  |
| TS5 | [Part D at a strong $\Lambda$](ts5_strong_lambda.md#tc4b) |  |
|  | &emsp;[**Code:** `ts5_strong_lambda.py`, Part D's evaluations with every base world prior at $\Lambda=512$](ts5_strong_lambda.md#code2b) |  |
| TS6 | [Notes after the evaluation](ts6_after_evaluation.md#tc5) | **(29)–(35)** |
|  | &emsp;[Part A. the utility basis dimension $m$](ts6_after_evaluation.md#tc5-parta) | (29), (30) |
|  | &emsp;&emsp;[$m=1$ is degenerate](ts6_after_evaluation.md#tc5-m1-degenerate) | (31) |
|  | &emsp;[Part B. probe report on the terminating prior $\mu_u$](ts6_after_evaluation.md#tc5-partb) |  |
|  | &emsp;&emsp;[1. The structural result](ts6_after_evaluation.md#tc5-1) | (32), (33) |
|  | &emsp;&emsp;[2. What each position of the ordered pair does](ts6_after_evaluation.md#tc5-2) | (34) |
|  | &emsp;&emsp;[3. The six settings](ts6_after_evaluation.md#tc5-3) |  |
|  | &emsp;&emsp;[4. Why we do not read the contrast drift as a pragmatic effect](ts6_after_evaluation.md#tc5-4) |  |
|  | &emsp;&emsp;[5. Disposition](ts6_after_evaluation.md#tc5-5) |  |
|  | &emsp;&emsp;[6. The sweep on the shape the constraints license](ts6_after_evaluation.md#tc5-6) | (35) |
|  | &emsp;[**Code:** `ts6_probes.py`, the probes reported in TS6](ts6_after_evaluation.md#code3) |  |
| TS7 | [The $\Lambda\times\alpha$ sweep](ts7_lambda_alpha_sweep.md#tc6) | **(36)–(41)** |
|  | &emsp;[Quantities swept](ts7_lambda_alpha_sweep.md#tc6-quantities-swept) | (36) |
|  | &emsp;[Statistics](ts7_lambda_alpha_sweep.md#tc6-statistics) | (37)–(41) |
|  | &emsp;[Where both of Part C's mass criteria hold](ts7_lambda_alpha_sweep.md#tc6-conjunction) |  |
|  | &emsp;[**Code:** `ts7_lambda_alpha_sweep.py`, the $\Lambda\times\alpha$ sweep](ts7_lambda_alpha_sweep.md#code4) |  |
| TS8 | [The utterance level and the threshold $\theta_L$](ts8_threshold.md#appa) | **(8.1)–(8.5)** |
|  | &emsp;[**Code:** `ts8_threshold.py`, the numbers TS8 and TS3 §2 quote](ts8_threshold.md#codea) |  |
| TS9 | [The stationary point of $\theta_u$, its locality, and alternative spaces](ts9_gain.md#appb) | **(9.1)–(9.4)** |
|  | &emsp;[Locality](ts9_gain.md#appb-locality) | (9.4) |
|  | &emsp;[Alternative spaces](ts9_gain.md#appb-alternative-spaces) |  |
|  | &emsp;[**Code:** `ts9_gain.py`, the numbers TS9 quotes](ts9_gain.md#codeb) |  |
| TSA | [How many utility directions an inventory needs](tsa_utility_basis.md#appc) | **(A.1)–(A.3)** |
|  | &emsp;[1. Two readings of the criterion, which come apart](tsa_utility_basis.md#appc-1) |  |
|  | &emsp;[2. Complementation costs nothing](tsa_utility_basis.md#appc-2) | (A.1) |
|  | &emsp;[3. The count is thresholds, not utterances](tsa_utility_basis.md#appc-3) | (A.2) |
|  | &emsp;[4. A fourth utterance: the complement of *all*](tsa_utility_basis.md#appc-4) |  |
|  | &emsp;[5. Inventories of two, and the parity each demands](tsa_utility_basis.md#appc-5) |  |
|  | &emsp;[6. What an odd $m=1$ basis costs](tsa_utility_basis.md#appc-6) | (A.3) |
|  | &emsp;[7. Separation is not spanning](tsa_utility_basis.md#appc-7) |  |
|  | &emsp;[8. Which part of the utility field moves the mode](tsa_utility_basis.md#appc-8) |  |
|  | &emsp;[9. What this appendix does not settle](tsa_utility_basis.md#appc-9) |  |
|  | &emsp;[**Code:** `tsa_utility_basis.py`, the numbers TSA quotes](tsa_utility_basis.md#codec) |  |
| TSB | [Why emission is exclusion, and where $\ell_0$ enters](tsb_exclusion.md#appd) | **(B.1)–(B.9)** |
|  | &emsp;[1. The two representations, and what the network sees of the difference](tsb_exclusion.md#appd-1) | (B.1)–(B.3) |
|  | &emsp;[2. As sets, $E$ and $T$ are symmetric](tsb_exclusion.md#appd-2) |  |
|  | &emsp;[3. The asymmetry lies in the representation map](tsb_exclusion.md#appd-3) | (B.4) |
|  | &emsp;[4. What the exclusion convention settles, and what it leaves](tsb_exclusion.md#appd-4) |  |
|  | &emsp;[5. Where $\ell_0$ enters](tsb_exclusion.md#appd-5) | (B.5)–(B.7) |
|  | &emsp;[6. A context set and a Bayesian prior as kernels](tsb_exclusion.md#appd-6) | (B.8), (B.9) |
|  | &emsp;[**Code:** `tsb_exclusion.py`, the numbers TSB quotes](tsb_exclusion.md#coded) |  |
| TSC | [The scale-class comparison with Xiang et al. (2022)](tsc_xiang.md#appf) | **(C.1)–(C.3)** |
|  | &emsp;[1. The class-to-entry map](tsc_xiang.md#appf-1) | (C.1) |
|  | &emsp;[2. What is instantiated, and what is not](tsc_xiang.md#appf-2) |  |
|  | &emsp;[3. What is measured](tsc_xiang.md#appf-3) | (C.2) |
|  | &emsp;[4. What matches](tsc_xiang.md#appf-4) |  |
|  | &emsp;[5. What does not match](tsc_xiang.md#appf-5) |  |
|  | &emsp;[6. How far the utility level reaches](tsc_xiang.md#appf-6) | (C.3) |
|  | &emsp;[7. The parity of the two entries, at every resolution](tsc_xiang.md#appf-7) |  |
|  | &emsp;[8. The antonym relation](tsc_xiang.md#appf-8) |  |
|  | &emsp;[9. The antonym flip](tsc_xiang.md#appf-9) |  |
|  | &emsp;[10. The base world prior varied](tsc_xiang.md#appf-10) |  |
|  | &emsp;[11. Individual responses](tsc_xiang.md#appf-11) |  |
|  | &emsp;[12. Two elicitations of one prior: Degen et al. (2015)](tsc_xiang.md#appf-12) |  |
|  | &emsp;[**Code:** `tsc_xiang.py`, the numbers TSC quotes](tsc_xiang.md#codef) |  |
| TSD | [The computational complexity of the simulation](tsd_complexity.md#appg) | **(D.1)–(D.3)** |
|  | &emsp;[1. The spectrum of $H$ in closed form](tsd_complexity.md#appg-1) | (D.1) |
|  | &emsp;[2. The cost, operation by operation](tsd_complexity.md#appg-2) |  |
|  | &emsp;[3. How many Euler steps](tsd_complexity.md#appg-3) | (D.2) |
|  | &emsp;[4. The total](tsd_complexity.md#appg-4) | (D.3) |
|  | &emsp;[**Code:** `tsd_complexity.py`, the numbers TSD quotes](tsd_complexity.md#codeg) |  |
|  | [**References**](references.md#references) |  |
