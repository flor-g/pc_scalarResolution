# Figure plan for the paper

**Sources:** `draft2.md`, now `draft3.md` (the paper currently has **no figures**) and `main.ipynb` as published at flor-g.github.io/thesis (27 cells, **8 figures**, all in Text cells 4, 4b and 6; the appendices nbax A–G have none).

**Recommendation in one line:** five figures are essential: an architecture schematic, the five-prior comparison, the Λ×α plane, the adjective degree profiles, and the antonym comparison. Only one of them can be adapted from an existing notebook figure.

---

## 1. What the notebook already has

| Notebook figure | Shows | Usable in the paper? |
|---|---|---|
| Text cell 4, figure 1 | q(s) for *no*, *some*, *all* under one prior: base prior, literal listener, full network; *all* region shaded | No. It is at Λ = 8, which the paper mentions only as an override example (§4.1.1). |
| Text cell 4, figure 2 | *some* under four priors at Λ = 8 | No, for the same reason. |
| Text cell 4b, figure 1 | Three utterances under the Gaussian prior at Λ = 512, log scale | Supplementary at most. |
| **Text cell 4b, figure 2** | ***some* under all five priors at Λ = 512**, log scale, shift per panel | **Yes: the basis for Fig. 2 below**, with the changes listed there. |
| Text cell 4b, figure 3 | Three utterances under Beta(64,1) at Λ = 512 | Supplementary; could be a second row of Fig. 2. |
| Text cell 6, figure 1 | Λ×α heat maps of mass on the excluded region ("leak") for *no*, *some*, *all* | Supplementary. It shows where the entry holds (H1's domain), not the criteria. |
| Text cell 6, figure 2 | Λ×α heat maps of 𝔼[s] per utterance, plus the spread between utterances | Supplementary. |
| Text cell 6, figure 3 | Λ×α heat maps of the shift in P(all) per utterance, plus shift(*some*) − shift(*no*) | Partly. The *some* panel is the mass-shift quantity of §4.1.5, but the paper's argument is about the four criteria and their floors (Fig. 3 below). |

**Issues to fix in any reused notebook figure:**
- **Coordinate.** The plotting code converts every density to s (`to_s_density`, dividing by ds/dζ), so the visible peaks are modes in s. The mode criteria are defined over ζ (§§3.6 and 4.1.2), and §3.6 says the Jacobian "can move this mode". A paper figure should either plot over ζ or mark the ζ-mode explicitly. Otherwise a reader can see a peak in a different place from the mode the text reports.
- **Labels written for the notebook:** "leak", "ell_0", "What the model believes", "delta (all)" for Beta(64,1), and "(39)", which is the notebook's own equation number. Use the paper's terms: mass on the excluded region, \(\ell_0\), Beta(64,1), the mass-shift criterion.
- **Consistency:** keep the notebook's encoding across all paper figures (base prior grey, literal listener dashed blue, full network solid orange, *all* cell shaded). It is already consistent within the notebook and reads well.

---

## 2. Essential figures (the argument is hard to follow without them)

### Fig. 1: Architecture schematic (§3.3)
- **Shows:** the prediction chain \(y\leftarrow\varphi_L\leftarrow\varphi_S\leftarrow\varphi_u\leftarrow1\) as units and connections. Include the error units at each level, the clamp on \(\varphi_L\), \(\ell_0\) entering \(g_L\) as a weight from a tonic unit, \(\theta_uB\) descending and \(B^{\mathsf T}W\) ascending, and the terminating prior \(\mu_u\). Mark the one plastic parameter and the place where the \(m=2\) update pools across units.
- **Why:** §§3.2–3.4 introduce about 15 symbols in prose. A schematic would let readers check the locality claims (§3.4) and the joint-settlement claim (§0) at a glance.
- **Source:** a diagram drawn from Eqs. (3.3)–(3.7) and (3.10). No data needed.
- **Text it could shorten:** parts of §3.3's description of the reciprocal mappings, and §3.4's description of the three timescales.

### Fig. 2: *some* under the five base world priors at Λ = 512 (§4.1.4)
- **Shows:** five panels with the base prior, \(q_{\mathrm{lit}}\) and \(q_H\), the cell of *all* shaded, and the literal and settled modes marked. The marks show the four diffuse priors moving the mode upwards and Beta(64,1) moving it down and out of the cell.
- **Why:** both §4.1.4 tables report the outcome, but the key observation is directional (upward shifts under four priors, a downward shift under one), and a figure shows that at once. It also makes the disagreement between mode and mass under Beta(1,1) and Beta(3,1) visible.
- **Source:** Text cell 4b, figure 2. **Change:** plot over ζ, or keep s on the axis and add vertical marks at the ζ-modes; relabel "delta (all)"; put Λ = 512 and \(\theta_u^\ast\) in the caption.
- **Text it could shorten:** the prose restating the first table.

### Fig. 3: The concentration–lexical-strength plane (§4.1.5)
- **Shows:**
  - Panel (a): a categorical map of the 11×11 plane. Mark cells outside the domain (entry overridden), and within the domain mode position only, mode conjunction, and mass conjunction.
  - Panel (b): the sampled Λ floors against α for mode position, mass position, mass shift and the two conjunctions, on log₂ axes. Readers should be able to see the crossing between α = 8 and 16, the "V" of the mass conjunction, and the shared ascending branch from α = 32.
- **Why:** §4.1.5 carries the plane in counts (66, 9, 59, 13, 33, 77, 15) and in words ("traces a V", "crossing between", "lacks the descending branch"). That is the paper's densest passage of numbers, and a floor plot states it directly.
- **Source:** nbtc 6 (the same sweep as Text cell 6). New figure; the existing heat maps supply the layout.
- **Optional panel (c):** small multiples of panel (a) at Z = 5, 6, 7, 8, 10, to replace the §4.1.5 table and support §4.1.7's half-width argument.

### Fig. 4: Degree profiles by class and image type (§§4.2.3–4.2.4)
- **Shows:** a 2×2 grid (maximum/minimum class × shapes/artefacts) over image positions 1–5, comparing Experiment 3 response proportions with the elicited prior, \(q_{\mathrm{lit}}\) and the full network, at the located fits.
- **Why:** this is the paper's main comparison with human data, but it currently appears only as \(R^2\) values and mean displacements. The mismatch in §4.2.4 is about the shape of the profiles: the observed profile peaks at position 3 for shapes and 5 for artefacts, the literal listener at 3 in both, and the full network at 5 in both. That is easy to see in a figure and hard to absorb from prose.
- **Source:** nbax F §§4–5 (data and read-outs at the located parameters). New figure.
- **Text it could shorten:** the profile-peak sentences in §4.2.4; the displacement table could become an annotation.

### Fig. 5: The antonym relation (§4.2.6)
- **Shows:**
  - Panel (a): the maximum + minimum truth-judgement sums at positions 1–4, against the complementarity line at 1, for shapes and artefacts, with and without the 23 participants.
  - Panel (b): cut distributions for minimum adjectives against the reflected maximum cuts (7 − k), by image type, after the exclusion.
- **Why:** the departure from complementarity is the motivation for Conjecture III and most of §5. The four lists of sums and the two TVD values in §4.2.6 make an argument that is about trends across positions.
- **Source:** nbax F §§8 and 11. New figure.

---

## 3. Helpful figures (they clarify a step but are not essential)

| # | Section | Shows | Source | Note |
|---|---|---|---|---|
| Fig. 6 | §§3.2–3.3 | The complete scale against ζ = logit s: Voronoi cells of counts 0…n, \(\pm\theta_L=\pm\log(2n-1)\), the excluded regions \(\chi\) of *no*, *some* and *all*, and the truncation at ±Z | Computed from Eqs. (3.1) and (3.5) | Makes the endpoint-cell stipulation and the role of Z (§§4.1.3, 6.5.1) concrete. Could share a figure with the two utility-basis columns of §3.5 (tilt ramp, even width column). |
| Fig. 7 | §4.1.7, last paragraph | Settled-mode displacement against the literal mode location over the plane cells, coloured by Λ, with the transition near s = 0.9405 | nbax C §8 | Supports the conclusion that "strengthening … is not consistent" (§6.7), now stated only in prose. |
| Fig. 8 | §4.1.7 | Mass in the *all* region and mode position against n (2–40) for the five priors at Λ = 512, Z = 6, with the least n marked | nbax A | Shows the least-atoms result and the sharp Gaussian fall (0.98 → 0.01 between n = 5 and 10). Could replace the first rows of the least-n table. |
| Fig. 9 | §4.1.6, §§6.2–6.3 | Against \(\lvert\theta_u\rvert\) on log axes: required timescale separation, or \(\kappa(H)=\theta_u^2+2\), with markers where the criteria first hold (≈2), where the slow flow halts (34.7) and at the asymptote (1407.77) | nbtc 4, 4b; nbax G | Illustrates the cost argument: criteria are met early, and the remaining learning only raises cost. |
| Fig. 10 | §4.2.2 | The \(R^2\) landscape over (n, Λ) for each class, with the 0.005 score band outlined | nbax F §3 | Shows the maximum-class plateau against the bounded minimum-class band, which §6.1 relies on. |

## 4. Optional or supplementary

- Mass decomposition into tempering and utility per prior (the second §4.1.4 table) as diverging bars. The table already works; use this only if Fig. 2 has space.
- The empirical literal listener's departure per adjective (§4.2.6), as a dot plot.
- A schematic of the flip and the cut configurations in §§5.1–5.3: the reverse-and-complement operation, \((\theta_A,\theta_L]\) against \([\theta_A,\theta_L)\), and the gap between separately placed cuts. It is a diagram, not data, but §5 is the paper's most abstract section and has no visual anchor.
- The three Text cell 6 heat maps and Text cell 4b, figures 1 and 3, relabelled, as supplementary figures.

## 5. When adding figures

- Every figure needs a "Fig. n" reference in the text and a caption that states its parameters (Λ, n, Z, K, prior). The guide currently has no rule for figure references; Entry 9's pointer form, e.g. "(Fig. 2; nbtc 4b)", would fit.
- Under Entry 10, the plotting code and any diagnostic variants stay in the notebook; the paper carries the figure and its caption.
- Apart from Fig. 1 (a diagram) and Fig. 2 (adapted from Text cell 4b), every figure needs new plotting code. The data behind the essential Figs. 3, 4 and 5 are already computed in nbtc 6 and nbax F, so no new simulations are needed.
