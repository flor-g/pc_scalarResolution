# Figures for the paper

Plotting code for the ten figures in `figure_plan.md`. Every figure draws on **the package `pcsr`** (`src/pcsr/`): the network class, the criteria, the priors, and Appendix F's readers and fits, with the located fits read from `results/numbers.json`. The figures therefore use the same quantities the paper reports, and they update when the package or its results change.

## Running

After `make build` (see the repository's README):

```bash
make figures                     # or: python figures/make_figures.py
```

It runs from any folder; Appendix F's data are read from `data/xiang_2022/` in the repository. Options:

| Option | Effect |
|---|---|
| `--only 2 3 7` | draw selected figures |
| `--data-root DIR` | read `data/xiang_2022/` from `DIR` instead of the repository root |
| `--refit` | recompute each class's located full-network fit with Appendix F's `locate_fit`; otherwise the fits that `python -m pcsr run appf` recorded in `results/numbers.json` (block F.3) are used, at full precision (max n = 16, Λ = 7.19; min n = 4, Λ = 21.55, to two decimals) |
| `--no-z` | skip the supplementary plane at five half-widths |
| `--verbose` | print the values each figure shows |

Output goes to `out/figNN_*.pdf` (for the paper) and `.png` (for preview). A full run takes about 5 s.

## Files

| File | Purpose |
|---|---|
| `common.py` | Shared style and visual encoding, read-out helpers, the located fits from `results/numbers.json`, and the Λ×α plane (computed on each call, about 0.02 s) with the definitions of the four criteria, the conjunctions, the domain and the floors. |
| `fig01_architecture.py` … `fig11_network.py` | One module per figure, each with `make(args)`. |
| `make_figures.py` | Command-line runner. |
| `diagnostics/` | The notebook's eight diagnostic plots, drawn by `pcsr.plots` when `python -m pcsr run all --plots` (`make results`) runs; not figures of the paper. |

## Status

| Fig. | Paper § | Status | Checked against the paper |
|---|---|---|---|
| 1 Architecture | 3.3 | Drawn (diagram), **not approved**; not used in the paper | — |
| 2 Five priors at Λ = 512 | 4.1.4 | **Drawn** | θ\*, literal and settled modes, mode criteria and all-region masses match both §4.1.4 tables exactly. |
| 3 Λ×α plane (+ fig03s by Z) | 4.1.5 | **Drawn** | 66 / 9 / 59 / 13 / 33 / 77 / 15 match §4.1.5; 50 domain cells; the Z = 5, 6, 7, 8, 10 counts match the §4.1.5 table row for row; the floors show the crossing between α = 8 and 16 and the V. |
| 4 Degree profiles | 4.2.3–4.2.4 | **Drawn** | Scored rows 160 / 120; full-network R² 0.993 / 0.442, and 0.101 (shapes) / 0.870 (artefacts) for the minimum class; profile shares 0.962, 0.929, 0.017, 0.015 (nbax F after the 2026-12-01 rebuild; the paper's prose is under review). |
| 5 Antonym relation | 4.2.6 | **Drawn** | 23 participants (9 + 14); 12 shape and 12 artefact sets; the sums at positions 1–4 with and without them; mean TVD 0.06 / 0.35 without and 0.14 / 0.48 with them (nbax F after the 2026-12-01 rebuild). |
| 6 Scale and utility basis | 3.2–3.3, 3.5 | **Drawn** | Exclusion regions come from `pcsr.grid.exclusion_indicator`; basis parity is checked numerically. |
| 7 Direction of mode displacement | 4.1.7 | **Drawn** | 117 plane cells where the mode moves, as in §4.1.7; the transition lies near s = 0.9405. |
| 8 Least number of atoms | 4.1.7 | **Drawn** | Least n = 7, 8, 7, 8, 10 at Λ = 512, Z = 6; the Λ = 8–128 rows and asterisks match the table. |
| 9 Learning and cost | 4.1.6, 6.2–6.3 | **Drawn** | Onsets at \|θ_u\| = 2.024 (λ_max 6.1) and 2.126 (6.5); halt at 34.695 after 7 updates; separations 4,823 and 7.9×10⁶. |
| 10 R² landscape | 4.2.2 | **Drawn** | `--refit` re-locates n = 16, Λ = 7.19 and n = 4, Λ = 21.55 (after the 2026-12-01 rebuild). |
| 11 Network (Bogacz's convention) | short version 3.3 | Drawn from the user's sketch, 2026-12-02; φ_S→ε_L excitatory and ε_L→φ_S inhibitory (g_L = ℓ₀ − φ_S); ℓ₀ not drawn (constant of g_L); each direction labelled, g on the prediction and g′ on the error; legend with the definitions on the right | nbtc 3 §7, Eqs. 18–19 |

**Numbering in the paper.** Fig. 1 is not used. `thesis/latex/draft2.pdf` numbers the others by first mention: Fig. 6 here is the paper's Fig. 1 and Fig. 11 its Fig. 2, then Figs. 2, 3, 3s, 9, 8, 7, 10, 4 and 5 here are the paper's Figs. 3–11. The short version (`thesis/latex/short_version.pdf`) uses Figs. 6, 11, 2, 8 and 4 here as its Figs. 1–5.

## Design choices you may want to revisit

- **Coordinate:** densities are drawn over ζ, where the mode criteria are defined. The notebook's own plots (now `diagnostics/`) divide by ds/dζ and show densities in s, where peaks can sit elsewhere (§3.6). Ticks in s appear on the top axis.
- **Text on the charts:** a panel carries at most a letter or a condition name above it. Everything else (masses, R², parameter values, the meaning of markers and lines) is in the legends, and settings shared by a whole figure (Λ, n, Z, K, θ\*) are in the captions.
- **Encoding**, shared across figures: base prior grey, literal listener dashed blue, tempered control dotted green, full network solid orange, data black; the cell of *all* is shaded light red.
- **Fig. 3:** panel (b) offsets overlapping floor lines slightly so all four stay visible. The code asserts that the mode-position and mass-position floors coincide, as §4.1.5 states; it will stop with an error if a change to the model breaks this.
- **Fig. 5:** both rows compute means from the individual responses, so "all" and "without" are comparable. These can differ slightly from the aggregate `tvj` column that F.12 uses.
- **Sizes:** one-column 3.5 in and two-column 7.2 in widths (`common.SINGLE`, `common.DOUBLE`), 7–8 pt type. Adjust these to the target journal.

## Draft captions

**Fig. 1 | The architecture as units and connections.** The prediction chain \(y\leftarrow\varphi_L\leftarrow\varphi_S\leftarrow\varphi_u\leftarrow1\) (Eq. 3.4). Solid arrows carry predictions and dashed arrows carry errors. The utterance clamps the lexical field \(\varphi_L=\Lambda\chi_y\). The base log-prior \(\ell_0\) enters \(g_L\) as fixed weights from a tonic unit (Eq. 3.3). Utility predicts the situation field through the fixed profile \(B\) and the single gain \(\theta_u\), and receives errors through \(\theta_uB^{\mathsf T}W\) (Eq. 3.6). \(\theta_u\) is the only plastic parameter; at \(m=2\) its update pools products formed at two units (Eq. 3.10; §3.4).

**Fig. 2 | *some* under five base world priors at Λ = 512.** Densities over \(\zeta=\mathrm{logit}\,s\) (log scale) of the base world prior, the literal listener \(q_{\mathrm{lit}}\) and the full network \(q_H\), each at its own \(\theta_u^\ast\); \(n=10\), \(Z=6\), \(K=101\). Shading: the cell of *all*, \([\theta_L,Z]\). Triangles: literal and settled modes. Panel legends give each read-out's mass on the cell of *all*; \(\theta_u^\ast\) values are in the §4.1.4 table. Under the four diffuse priors the mode moves upwards and stays outside the cell; under Beta(64, 1) it moves downwards out of the cell (§4.1.4; nbtc 4b).

**Fig. 3 | The concentration–lexical-strength plane.** (a) Criteria satisfied under *some* in each cell of the Beta(α, 1) × Λ plane at \(Z=6\), each cell at its own \(\theta_u^\ast\). Hatching: the entry for *no* is overridden (outside H1's domain). Dots: the base-prior mode lies inside the cell of *all*. (b) Least sampled Λ from which each criterion holds at every larger Λ (§4.1.5; nbtc 6).

**Fig. 4 | Degree profiles by class and image type.** Mean mass at each image position, in the adjective's own ordering: Experiment 1's elicited prior, the literal listener, the tempered control, the full network, and Experiment 3's response proportions, at each class's located full-network fit (§§4.2.2–4.2.4; nbax F §§4–5).

**Fig. 5 | The antonym relation in Experiment 2.** Top: summed mean truth judgements of a maximum adjective at position \(k\) and its minimum antonym at \(6-k\), against complementarity, with and without the participants who mark only the top image for minimum adjectives. Bottom: after that exclusion, minimum-adjective cuts against maximum-adjective cuts mapped by \(k\mapsto7-k\) (§4.2.6; nbax F §§8, 11).

**Fig. 6 | The represented scale.** (a) The logit coordinate on \([-Z,Z]\) with Voronoi boundaries between the counts \(k/n\) at \(n=10\), the threshold \(\pm\theta_L=\pm\log(2n-1)\), and the region each entry excludes. (b) The two columns of the utility basis: the odd (tilt) and even (width) columns (§§3.2–3.3, 3.5).

**Fig. 7 | Direction of mode displacement under *some*.** Displacement of the settled mode from the literal mode, in grid nodes, against the literal mode's location, for every plane cell where the mode moves (filled: in domain; open: entry overridden), coloured by Λ. Diamonds: the four diffuse priors at Λ = 512. Displacements are upwards below \(s\approx0.9405\) and downwards above it (§4.1.7; nbax C §8).

**Fig. 8 | The least number of atoms.** (a) Full-network mass on the cell of *all* against \(n\) at Λ = 512, \(Z=6\). Filled: the mode position criterion holds. Ticks: each prior's least \(n\). (b) Least \(n\) against Λ. Open: a lexical entry fails to hold at that \(n\) (§4.1.7; nbax A).

**Fig. 9 | Where the criteria first hold, and what learning costs.** Under Beta(64, 1) at Λ = 512, the timescale separation required by Eq. (3.9) along the gain ray, with the condition number of Eq. (6.2). Markers: onset of the mode and mass conjunctions, the halt of the slow flow under the implemented tolerance, and \(\theta_u^\ast\) (§4.1.6; nbtc 4, 4b; nbax G).

**Fig. 10 | The R² landscape.** \(R^2\) against Experiment 3 over Appendix F's ladder of \(n\) and Λ, for each class and read-out. Outlined: cells within 0.005 of the maximum. Star: the located full-network fit (§4.2.2; nbax F §3).
