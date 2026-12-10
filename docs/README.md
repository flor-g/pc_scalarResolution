# <a id="toc" name="toc"></a>Table of contents

Equation numbers run in one sequence, (1)–(41), through Text cells 3 to 6; each appendix restarts
with its own letter.

| Cell | | Equations |
|---|---|---|
| 1 | [**Text cell 1.** Scalar inference as predictive coding](#tc1) |  |
| 2 | [**Text cell 2.** High-level predictive-coding pseudocode (reference implementation plan)](#tc2) |  |
|  | &emsp;[Bogacz's construction in one dimension, step by step](#tc2-bogacz) |  |
| 3 | &emsp;[the pseudocode listing itself](#pseudocode) |  |
| 4 | [**Text cell 3.** Three-level predictive-coding network over a continuous world state](#tc3) | **(1)–(22)** |
|  | &emsp;[1. State space and numerical substrate](#tc3-1) | (1)–(3) |
|  | &emsp;[2. Inventory of quantities](#tc3-2) | (4) |
|  | &emsp;[3. Fixed quantities and their algebraic dependencies](#tc3-3) | (5), (6) |
|  | &emsp;[4. Generative model](#tc3-4) | (7)–(12) |
|  | &emsp;[5. Free energy](#tc3-5) | (13) |
|  | &emsp;[6. Targets of the variational quantities](#tc3-6) | (14)–(17) |
|  | &emsp;[7. Dynamics](#tc3-7) | (18)–(20) |
|  | &emsp;[8. Convergence](#tc3-8) |  |
|  | &emsp;&emsp;[8.1 $F$ is strictly concave in $x$](#tc3-8-1) | (21) |
|  | &emsp;&emsp;[8.2 The fast subsystem converges](#tc3-8-2) |  |
|  | &emsp;&emsp;[8.3 The error units do not disturb this](#tc3-8-3) |  |
|  | &emsp;&emsp;[8.4 The proof does not depend on dimension or basis](#tc3-8-4) | (22) |
|  | &emsp;&emsp;[8.5 The slow parameter](#tc3-8-5) |  |
|  | &emsp;&emsp;[8.6 A note on what the convergence in this section does and does not show](#tc3-8-6) |  |
|  | &emsp;[9. Foreseen extensions](#tc3-9) |  |
|  | &emsp;&emsp;[9.1 The flat direction: resolved, with a standing requirement](#tc3-9-1) |  |
|  | &emsp;&emsp;[9.2 One-dimensional dense-scale predicates](#tc3-9-2) |  |
|  | &emsp;&emsp;[9.3 Multidimensional predicates](#tc3-9-3) |  |
| 5 | [**Code cell 1.** The three-level network over a continuous world state. **Architecture**](#code1) |  |
| 6 | [**Text cell 4.** Evaluation](#tc4) | **(23)–(28)** |
|  | &emsp;[Part A](#tc4-parta) |  |
|  | &emsp;[Part B](#tc4-partb) |  |
|  | &emsp;[Part C](#tc4-partc) | (23), (24) |
|  | &emsp;[Part D](#tc4-partd) |  |
|  | &emsp;[Reporting statistics](#tc4-reporting-statistics) | (25)–(27) |
|  | &emsp;[Integration cost and conditioning](#tc4-integration-cost) | (28) |
| 7 | [**Code cell 2.** Specification checks, the demonstration, and the semantic question. **Evaluation**](#code2) |  |
| 8 | [**Text cell 4b.** Part D at a strong $\Lambda$](#tc4b) |  |
| 9 | [**Code cell 2b.** Part D's evaluations with every base world prior at $\Lambda=512$. **Evaluation**](#code2b) |  |
| 10 | [**Text cell 5.** Notes after the evaluation](#tc5) | **(29)–(35)** |
|  | &emsp;[Part A. the utility basis dimension $m$](#tc5-parta) | (29), (30) |
|  | &emsp;&emsp;[$m=1$ is degenerate](#tc5-m1-degenerate) | (31) |
|  | &emsp;[Part B. probe report on the terminating prior $\mu_u$](#tc5-partb) |  |
|  | &emsp;&emsp;[1. The structural result](#tc5-1) | (32), (33) |
|  | &emsp;&emsp;[2. What each position of the ordered pair does](#tc5-2) | (34) |
|  | &emsp;&emsp;[3. The six settings](#tc5-3) |  |
|  | &emsp;&emsp;[4. Why we do not read the contrast drift as a pragmatic effect](#tc5-4) |  |
|  | &emsp;&emsp;[5. Disposition](#tc5-5) |  |
|  | &emsp;&emsp;[6. The sweep on the shape the constraints license](#tc5-6) | (35) |
| 11 | [**Code cell 3.** The probes reported in Text cell 5. **Evaluation**](#code3) |  |
| 12 | [**Text cell 6.** The $\Lambda\times\alpha$ sweep](#tc6) | **(36)–(41)** |
|  | &emsp;[Quantities swept](#tc6-quantities-swept) | (36) |
|  | &emsp;[Statistics](#tc6-statistics) | (37)–(41) |
|  | &emsp;[Where both of Part C's mass criteria hold](#tc6-conjunction) |  |
| 13 | [**Code cell 4.** The $\Lambda\times\alpha$ sweep. **Evaluation**](#code4) |  |
| 14 | [**Appendix A.** The utterance level and the threshold $\theta_L$](#appa) | **(A1)–(A5)** |
| 15 | [**Code cell A.** The numbers Appendix A and Text cell 3 §2 quote. **Evaluation**](#codea) |  |
| 16 | [**Appendix B.** The stationary point of $\theta_u$, its locality, and alternative spaces](#appb) | **(B1)–(B4)** |
|  | &emsp;[Locality](#appb-locality) | (B4) |
|  | &emsp;[Alternative spaces](#appb-alternative-spaces) |  |
| 17 | [**Code cell B.** The numbers Appendix B quotes. **Evaluation**](#codeb) |  |
| 18 | [**Appendix C.** How many utility directions an inventory needs](#appc) | **(C1)–(C3)** |
|  | &emsp;[1. Two readings of the criterion, which come apart](#appc-1) |  |
|  | &emsp;[2. Complementation costs nothing](#appc-2) | (C1) |
|  | &emsp;[3. The count is thresholds, not utterances](#appc-3) | (C2) |
|  | &emsp;[4. A fourth utterance: the complement of *all*](#appc-4) |  |
|  | &emsp;[5. Inventories of two, and the parity each demands](#appc-5) |  |
|  | &emsp;[6. What an odd $m=1$ basis costs](#appc-6) | (C3) |
|  | &emsp;[7. Separation is not spanning](#appc-7) |  |
|  | &emsp;[8. Which part of the utility field moves the mode](#appc-8) |  |
|  | &emsp;[9. What this appendix does not settle](#appc-9) |  |
| 19 | [**Code cell C.** The numbers Appendix C quotes. **Evaluation**](#codec) |  |
| 20 | [**Appendix D.** Why emission is exclusion, and where $\ell_0$ enters](#appd) | **(D1)–(D7)** |
|  | &emsp;[1. The two representations, and what the network sees of the difference](#appd-1) | (D1)–(D3) |
|  | &emsp;[2. As sets, $E$ and $T$ are symmetric](#appd-2) |  |
|  | &emsp;[3. The asymmetry lies in the representation map](#appd-3) | (D4) |
|  | &emsp;[4. What the exclusion convention settles, and what it leaves](#appd-4) |  |
|  | &emsp;[5. Where $\ell_0$ enters](#appd-5) | (D5)–(D7) |
|  | &emsp;[6. A context set and a Bayesian prior as kernels](#appd-6) |  |
| 21 | [**Code cell D.** The numbers Appendix D quotes. **Evaluation**](#coded) |  |
| 22 | [**Appendix F.** The scale-class comparison with Xiang et al. (2022)](#appf) | **(F1)–(F3)** |
|  | &emsp;[1. The class-to-entry map](#appf-1) | (F1) |
|  | &emsp;[2. What is instantiated, and what is not](#appf-2) |  |
|  | &emsp;[3. What is measured](#appf-3) | (F2) |
|  | &emsp;[4. What matches](#appf-4) |  |
|  | &emsp;[5. What does not match](#appf-5) |  |
|  | &emsp;[6. How far the utility level reaches](#appf-6) | (F3) |
|  | &emsp;[7. The parity of the two entries, at every resolution](#appf-7) |  |
|  | &emsp;[8. The antonym relation](#appf-8) |  |
|  | &emsp;[9. The antonym flip](#appf-9) |  |
|  | &emsp;[10. The base world prior varied](#appf-10) |  |
|  | &emsp;[11. Individual responses](#appf-11) |  |
|  | &emsp;[12. Two elicitations of one prior: Degen et al. (2015)](#appf-12) |  |
| 23 | [**Code cell F.** The numbers Appendix F quotes. **Evaluation**](#codef) |  |
| 24 | [**Appendix G.** The computational complexity of the simulation](#appg) | **(G1)–(G3)** |
|  | &emsp;[1. The spectrum of $H$ in closed form](#appg-1) | (G1) |
|  | &emsp;[2. The cost, operation by operation](#appg-2) |  |
|  | &emsp;[3. How many Euler steps](#appg-3) | (G2) |
|  | &emsp;[4. The total](#appg-4) | (G3) |
| 25 | [**Code cell G.** The numbers Appendix G quotes. **Evaluation**](#codeg) |  |
| 26 | [**References**](#references) |  |
