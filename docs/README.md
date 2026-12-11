# <a id="toc" name="toc"></a>Table of contents

The supplement has thirteen units, numbered in hexadecimal: TS1 to TS7, then TS8, TS9 and TSA to
TSD. The paper cites them in this form (TS3 §4, TSC §3). Equation numbers run in one sequence,
(1)–(41), through TS3 to TS7; each of TS8 to TSD numbers its own equations after the unit, (8.1),
(9.1), (A.1) and so on.

| Cell | | Equations |
|---|---|---|
| 1 | [**TS1.** Scalar inference as predictive coding](tc1_scalar_inference.md#tc1) |  |
| 2 | [**TS2.** High-level predictive-coding pseudocode (reference implementation plan)](tc2_bogacz_construction.md#tc2) |  |
|  | &emsp;[Bogacz's construction in one dimension, step by step](tc2_bogacz_construction.md#tc2-bogacz) |  |
| 3 | &emsp;[the pseudocode listing itself](tc2_bogacz_construction.md#pseudocode) |  |
| 4 | [**TS3.** Three-level predictive-coding network over a continuous world state](tc3_network.md#tc3) | **(1)–(22)** |
|  | &emsp;[1. State space and numerical substrate](tc3_network.md#tc3-1) | (1)–(3) |
|  | &emsp;[2. Inventory of quantities](tc3_network.md#tc3-2) | (4) |
|  | &emsp;[3. Fixed quantities and their algebraic dependencies](tc3_network.md#tc3-3) | (5), (6) |
|  | &emsp;[4. Generative model](tc3_network.md#tc3-4) | (7)–(12) |
|  | &emsp;[5. Free energy](tc3_network.md#tc3-5) | (13) |
|  | &emsp;[6. Targets of the variational quantities](tc3_network.md#tc3-6) | (14)–(17) |
|  | &emsp;[7. Dynamics](tc3_network.md#tc3-7) | (18)–(20) |
|  | &emsp;[8. Convergence](tc3_network.md#tc3-8) |  |
|  | &emsp;&emsp;[8.1 $F$ is strictly concave in $x$](tc3_network.md#tc3-8-1) | (21) |
|  | &emsp;&emsp;[8.2 The fast subsystem converges](tc3_network.md#tc3-8-2) |  |
|  | &emsp;&emsp;[8.3 The error units do not disturb this](tc3_network.md#tc3-8-3) |  |
|  | &emsp;&emsp;[8.4 The proof does not depend on dimension or basis](tc3_network.md#tc3-8-4) | (22) |
|  | &emsp;&emsp;[8.5 The slow parameter](tc3_network.md#tc3-8-5) |  |
|  | &emsp;&emsp;[8.6 A note on what the convergence in this section does and does not show](tc3_network.md#tc3-8-6) |  |
|  | &emsp;[9. Foreseen extensions](tc3_network.md#tc3-9) |  |
|  | &emsp;&emsp;[9.1 The flat direction: resolved, with a standing requirement](tc3_network.md#tc3-9-1) |  |
|  | &emsp;&emsp;[9.2 One-dimensional dense-scale predicates](tc3_network.md#tc3-9-2) |  |
|  | &emsp;&emsp;[9.3 Multidimensional predicates](tc3_network.md#tc3-9-3) |  |
| 5 | [**Code cell 1.** The three-level network over a continuous world state. **Architecture**](tc3_network.md#code1) |  |
| 6 | [**TS4.** Evaluation](tc4_evaluation.md#tc4) | **(23)–(28)** |
|  | &emsp;[Part A](tc4_evaluation.md#tc4-parta) |  |
|  | &emsp;[Part B](tc4_evaluation.md#tc4-partb) |  |
|  | &emsp;[Part C](tc4_evaluation.md#tc4-partc) | (23), (24) |
|  | &emsp;[Part D](tc4_evaluation.md#tc4-partd) |  |
|  | &emsp;[Reporting statistics](tc4_evaluation.md#tc4-reporting-statistics) | (25)–(27) |
|  | &emsp;[Integration cost and conditioning](tc4_evaluation.md#tc4-integration-cost) | (28) |
| 7 | [**Code cell 2.** Specification checks, the demonstration, and the semantic question. **Evaluation**](tc4_evaluation.md#code2) |  |
| 8 | [**TS5.** Part D at a strong $\Lambda$](tc4b_strong_lambda.md#tc4b) |  |
| 9 | [**Code cell 2b.** Part D's evaluations with every base world prior at $\Lambda=512$. **Evaluation**](tc4b_strong_lambda.md#code2b) |  |
| 10 | [**TS6.** Notes after the evaluation](tc5_after_evaluation.md#tc5) | **(29)–(35)** |
|  | &emsp;[Part A. the utility basis dimension $m$](tc5_after_evaluation.md#tc5-parta) | (29), (30) |
|  | &emsp;&emsp;[$m=1$ is degenerate](tc5_after_evaluation.md#tc5-m1-degenerate) | (31) |
|  | &emsp;[Part B. probe report on the terminating prior $\mu_u$](tc5_after_evaluation.md#tc5-partb) |  |
|  | &emsp;&emsp;[1. The structural result](tc5_after_evaluation.md#tc5-1) | (32), (33) |
|  | &emsp;&emsp;[2. What each position of the ordered pair does](tc5_after_evaluation.md#tc5-2) | (34) |
|  | &emsp;&emsp;[3. The six settings](tc5_after_evaluation.md#tc5-3) |  |
|  | &emsp;&emsp;[4. Why we do not read the contrast drift as a pragmatic effect](tc5_after_evaluation.md#tc5-4) |  |
|  | &emsp;&emsp;[5. Disposition](tc5_after_evaluation.md#tc5-5) |  |
|  | &emsp;&emsp;[6. The sweep on the shape the constraints license](tc5_after_evaluation.md#tc5-6) | (35) |
| 11 | [**Code cell 3.** The probes reported in TS6. **Evaluation**](tc5_after_evaluation.md#code3) |  |
| 12 | [**TS7.** The $\Lambda\times\alpha$ sweep](tc6_lambda_alpha_sweep.md#tc6) | **(36)–(41)** |
|  | &emsp;[Quantities swept](tc6_lambda_alpha_sweep.md#tc6-quantities-swept) | (36) |
|  | &emsp;[Statistics](tc6_lambda_alpha_sweep.md#tc6-statistics) | (37)–(41) |
|  | &emsp;[Where both of Part C's mass criteria hold](tc6_lambda_alpha_sweep.md#tc6-conjunction) |  |
| 13 | [**Code cell 4.** The $\Lambda\times\alpha$ sweep. **Evaluation**](tc6_lambda_alpha_sweep.md#code4) |  |
| 14 | [**TS8.** The utterance level and the threshold $\theta_L$](appa_threshold.md#appa) | **(8.1)–(8.5)** |
| 15 | [**Code cell A.** The numbers TS8 and TS3 §2 quote. **Evaluation**](appa_threshold.md#codea) |  |
| 16 | [**TS9.** The stationary point of $\theta_u$, its locality, and alternative spaces](appb_gain.md#appb) | **(9.1)–(9.4)** |
|  | &emsp;[Locality](appb_gain.md#appb-locality) | (9.4) |
|  | &emsp;[Alternative spaces](appb_gain.md#appb-alternative-spaces) |  |
| 17 | [**Code cell B.** The numbers TS9 quotes. **Evaluation**](appb_gain.md#codeb) |  |
| 18 | [**TSA.** How many utility directions an inventory needs](appc_utility_basis.md#appc) | **(A.1)–(A.3)** |
|  | &emsp;[1. Two readings of the criterion, which come apart](appc_utility_basis.md#appc-1) |  |
|  | &emsp;[2. Complementation costs nothing](appc_utility_basis.md#appc-2) | (A.1) |
|  | &emsp;[3. The count is thresholds, not utterances](appc_utility_basis.md#appc-3) | (A.2) |
|  | &emsp;[4. A fourth utterance: the complement of *all*](appc_utility_basis.md#appc-4) |  |
|  | &emsp;[5. Inventories of two, and the parity each demands](appc_utility_basis.md#appc-5) |  |
|  | &emsp;[6. What an odd $m=1$ basis costs](appc_utility_basis.md#appc-6) | (A.3) |
|  | &emsp;[7. Separation is not spanning](appc_utility_basis.md#appc-7) |  |
|  | &emsp;[8. Which part of the utility field moves the mode](appc_utility_basis.md#appc-8) |  |
|  | &emsp;[9. What this appendix does not settle](appc_utility_basis.md#appc-9) |  |
| 19 | [**Code cell C.** The numbers TSA quotes. **Evaluation**](appc_utility_basis.md#codec) |  |
| 20 | [**TSB.** Why emission is exclusion, and where $\ell_0$ enters](appd_exclusion.md#appd) | **(B.1)–(B.9)** |
|  | &emsp;[1. The two representations, and what the network sees of the difference](appd_exclusion.md#appd-1) | (B.1)–(B.3) |
|  | &emsp;[2. As sets, $E$ and $T$ are symmetric](appd_exclusion.md#appd-2) |  |
|  | &emsp;[3. The asymmetry lies in the representation map](appd_exclusion.md#appd-3) | (B.4) |
|  | &emsp;[4. What the exclusion convention settles, and what it leaves](appd_exclusion.md#appd-4) |  |
|  | &emsp;[5. Where $\ell_0$ enters](appd_exclusion.md#appd-5) | (B.5)–(B.7) |
|  | &emsp;[6. A context set and a Bayesian prior as kernels](appd_exclusion.md#appd-6) | (B.8), (B.9) |
| 21 | [**Code cell D.** The numbers TSB quotes. **Evaluation**](appd_exclusion.md#coded) |  |
| 22 | [**TSC.** The scale-class comparison with Xiang et al. (2022)](appf_xiang.md#appf) | **(C.1)–(C.3)** |
|  | &emsp;[1. The class-to-entry map](appf_xiang.md#appf-1) | (C.1) |
|  | &emsp;[2. What is instantiated, and what is not](appf_xiang.md#appf-2) |  |
|  | &emsp;[3. What is measured](appf_xiang.md#appf-3) | (C.2) |
|  | &emsp;[4. What matches](appf_xiang.md#appf-4) |  |
|  | &emsp;[5. What does not match](appf_xiang.md#appf-5) |  |
|  | &emsp;[6. How far the utility level reaches](appf_xiang.md#appf-6) | (C.3) |
|  | &emsp;[7. The parity of the two entries, at every resolution](appf_xiang.md#appf-7) |  |
|  | &emsp;[8. The antonym relation](appf_xiang.md#appf-8) |  |
|  | &emsp;[9. The antonym flip](appf_xiang.md#appf-9) |  |
|  | &emsp;[10. The base world prior varied](appf_xiang.md#appf-10) |  |
|  | &emsp;[11. Individual responses](appf_xiang.md#appf-11) |  |
|  | &emsp;[12. Two elicitations of one prior: Degen et al. (2015)](appf_xiang.md#appf-12) |  |
| 23 | [**Code cell F.** The numbers TSC quotes. **Evaluation**](appf_xiang.md#codef) |  |
| 24 | [**TSD.** The computational complexity of the simulation](appg_complexity.md#appg) | **(D.1)–(D.3)** |
|  | &emsp;[1. The spectrum of $H$ in closed form](appg_complexity.md#appg-1) | (D.1) |
|  | &emsp;[2. The cost, operation by operation](appg_complexity.md#appg-2) |  |
|  | &emsp;[3. How many Euler steps](appg_complexity.md#appg-3) | (D.2) |
|  | &emsp;[4. The total](appg_complexity.md#appg-4) | (D.3) |
| 25 | [**Code cell G.** The numbers TSD quotes. **Evaluation**](appg_complexity.md#codeg) |  |
| 26 | [**References**](references.md#references) |  |
