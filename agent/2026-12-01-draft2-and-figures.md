# Change record: draft2, its figures, and the nbax acronym

Opened 2026-11-30, closed 2026-12-01. Worked in a cloud session, first on copies outside this
repository (the uploaded `thesis_outline/draft1.md`, the uploaded composition guide, and
`main.ipynb` as published on the user's site), then brought in here. Every copy was checked
byte-identical to this repository's file before the work was moved: `main.ipynb`,
`thesis_outline/draft1.md`, `agent/composition guide.md`, `data/xiang_2022/Expt2.adjTVJ.csv`.
To be folded into `agent/history.md` (§5.3); nothing in `agent/decisions.md` was changed.

## 1. The user's instructions (verbatim, in order)

1. "I want to shorten my section 1 and 2. Refer to the papers on nature for how they present background literature and suggest how I can trim down sections 1 and 2."
2. "start a background_trim.md and list all the planned changes with task numbers." Then "look at the composition guide and start A1-A12", "start B1-B15", "start C1-C9", "start D".
3. "rename nb appdx to nbax. Then do an overall edit pass for the full draft and list any edit problems that needs my ruling. Fix the small issues yourself."
4. Rulings: "R1-R3 goes with your recommendations. R4: check what the reference list says R5: yes, add the year R6: delete them from the list R7: keep it R8: no action needed". Then "do another edit pass on sections 3-6"; "S1 is approved. I agree with you on S2, but the sentence needs a bit more thought. Firstly, a negation may occur at different constituent levels, which Katzir already discussed. This lies outside of our scope. Secondly, within a constituent, a negation may resolve along several possible scales. For our paper, we naively assume one unique scale."
5. "now review the paper and see where data visualization is needed"; "draft the plotting code and save them all in a folder"; "you shouldn't put that many words on the top of the chart. Put words in legend."
6. "all figures are approved besides the first visualization of the network. Now compile the draft2.tex with the approved figures in them. The tables are no longer needed if the information is already visualized."
7. "access the Xiang et al. figure from their repo"; "give the tex a title page with date"; "push to the pc repo".

## 2. What was added

| Path | What |
|---|---|
| `thesis_outline/draft2.md` | Draft 2, the source of the LaTeX. §§1–2 shortened (§1 7,821 → 3,925 words, §2 3,842 → 1,982); material relocated to §§3–6 and to the notebook (§5 below); two edit passes; ten figure pointers and placement markers; four tables replaced by figures. |
| `thesis_outline/latex/build_tex.py` | Builds `draft2.tex` from `draft2.md` (pandoc) and compiles it (XeLaTeX, STIX). Title page from the site's thesis title, dated. |
| `thesis_outline/latex/draft2.tex`, `draft2.pdf` | The compiled draft, 79 pages with the title page. |
| `figures/` | Plotting code (one module per figure), `nbenv.py` (loads main's definitions without running its reports), `common.py`, `make_figures.py`, `README.md` (status, numbering, captions), `figure_plan.md`, and the rendered `out/*.pdf`, `out/*.png`. `out/cache/` is generated and not committed. |
| `agent/composition guide.md` | Entry 9: the appendix acronym is *nbax*, not *nb appdx.* (instruction 3). |

## 3. Verification

- **Quantifier figures** (paper Figs. 1–7) regenerate from this repository's `main.ipynb` and reproduce the paper's numbers: §4.1.4 θ\*, modes, criteria and all-region masses; §4.1.5 counts 66 / 9 / 59 / 13 / 33 / 77 / 15, 50 domain cells, the half-width table row for row, the floor crossing between α = 8 and 16; §4.1.6 onsets 2.024 and 2.126, halt at 34.695 after 7 updates, separations 4,823 and 7.9×10⁶; §4.1.7 least n 7, 8, 7, 8, 10 and the 117 moving cells.
- **Adjective figures** (paper Figs. 8–10) from `data/xiang_2022/`: scored rows 155 / 115; R² 0.993 / 0.990 / 0.993 and 0.108 / 0.253 / 0.456; 0.094 / 0.879 by image type; `locate_fit` re-locates n = 16, Λ = 7.22 and n = 4, Λ = 23.11; the 23 participants (9 + 14); the §4.2.6 sums and TVDs 0.06 / 0.35 and 0.15 / 0.48.
- **LaTeX:** no missing glyphs, no unresolved references, one overfull box of 4 pt in a table.

## 4. Findings

- **F1. `curved_greenline` is a join artefact, not an absence of responses.** Experiments 2 and 3 name the set `curved-greenline`; Experiment 1 names it `curved_greenline`. The authors' Experiment 3 file holds responses for it (35 participants for *straight*, about 20–30 per position for *curved*), and their Experiment 2 file holds its truth judgements. `data/xiang_2022/README.md` ("Ten of the 480 item × position cells drew no response") and §4.2.1 ("received no Experiment 3 response for either adjective") describe the result of joining on the underscore name. The same join left the set's `tvj` empty, which is why §4.2.6 counts 11 shape sets. **Open, for the user's ruling:** keep the item file as shipped, or rebuild it with the set's responses, which changes the scored rows, the fits and §§4.2.1–4.2.6.
- **F2. The item file can be re-derived.** A rebuild from the OSF node (osf.io/nr6a4: `Model.predictions/Expt1.prior.df.smoothed.csv`, `Expt2.adjTVJ.csv`, `Expt3.posterior_degrees/adj.posterior.judgment.results.csv`) matches `xiang_items.csv` in every key, to within 1e-5, including the ten blank cells of F1. The README says the derivation is not re-runnable here; the script that does it (`fetch_xiang_data.py`) was **not** added, because the user settled on 2026-09-22 to ship the aggregate, and its default output path would overwrite the shipped file. **Open:** whether to add it, with an output path that cannot overwrite.
- **F3. The notebook's own figures plot densities in s.** Text cells 4 and 4b divide by ds/dζ, so a visible peak is not the ζ-mode the mode criteria use (§3.6). The paper's figures plot over ζ.
- **F4. Two notebook figures are at Λ = 8** (Text cell 4), which the paper uses only as an override example.
- **F5. The paper states the limit condition loosely.** Draft 1 §1.5.2 and draft 2 §1.5 say that, at a fixed prior and costs, exclusion of the all-state is approached only as α_rsa → ∞ "and then only where *all* is an optimal utterance" at that state. The exact condition is that *some* is **not** an optimal utterance there: if *all* and *some* tie, *all* is optimal and *some* keeps positive probability at every α_rsa. Appendix D §6 (Eq. D8 and the paragraph after it) states the exact condition. **Open, for the user (agent.md §5.4):** whether to reword §1.5 of the paper to match.

## 5. Material moved out of the paper, to be merged into `main.ipynb`

Under Entry 10, the derivations removed from §§1.4–1.5 and §2.2 belong in the notebook: the context-set/prior kernel construction (nbax D §6, which the draft already cited), the RSA kernel-preservation derivation (Eqs. 1.7–1.8 of draft1; **not yet in nbax D §6**, which §1.5 of draft2 now cites twice), and Bogacz's scalar construction with Eqs. 2.2–2.7 (nbtc 2). The removed text survives in `thesis_outline/draft1.md` §1.4.3, §1.5.2 and §2.2 (the session's working copy, `moved_to_notebook.md`, was deleted on 2026-12-01). **Done 2026-12-01 (the user's instruction "add the RSA derivation to nbax D §6"):** Appendix D §6 now derives Eq. (D8), RSA's pragmatic listener has the literal listener's support and kernel, and Eq. (D9), exhaustification's truth set, and states when the kernel grows. Its pointer to the paper now reads §1.5. Prose only: no code cell changed and the notebook was not re-executed; the dangling-reference check of §2 (coupling 5) returns [] and the file validates at nbformat 4.5.

## 6. Open items

1. F1 and F2 above.
2. ~~The RSA derivation into nbax D §6 (§5).~~ Done; see §5. F5 is new.
3. Fold this record into `agent/history.md`.
4. ~~`figures/out/cache/` shows as untracked after a run.~~ Done in `059814c` (*git: ignore the figures' generated plane cache*); confirmed 2026-12-01. Ignoring it needs a `.gitignore` change, which needs the user's approval (`agent/agent.md` §4.5).
5. The author line of the title page is empty; `build_tex.py --author` fills it. **The user, 2026-12-01: the author is "Sicong Gu"; pandoc 3.14 installed; rebuild the PDF only after the F1 replacement (item 8) and the review of its prose changes.**
6. **F5 closed (2026-12-01; the user: "work on F5").** Draft 2 §1.5 now reads "With the prior and costs held fixed, the pragmatic listener's probability for the all-state can fall to zero only as $\alpha_{\mathrm{rsa}}\to\infty$; even as $\alpha_{\mathrm{rsa}}\to\infty$, exclusion of the all-state requires that *some* not be an optimal utterance at the all-state. Where *some* and *all* are equally optimal at the all-state, the pragmatic listener assigns the all-state positive probability at every finite $\alpha_{\mathrm{rsa}}$ and as $\alpha_{\mathrm{rsa}}\to\infty$" (first wording, with "and then only where", rejected by the user as not academic register; second wording revised under composition guide Entry 4a, reference words), matching nbax D §6 after Eq. (D8). Draft 1 is left as it was. `draft2.tex` and `draft2.pdf` still carry the old wording: `build_tex.py` needs pandoc, which is not installed on this machine.
7. **F1, rebuild run on scratch copies (2026-12-01; the user: "rebuild and show me the results").** The four OSF files were re-downloaded (`Expt2.adjTVJ.csv` hash-equal to the vendored copy). The rebuild with the shipped (underscore) join reproduces `xiang_items.csv` in all 480 rows; with `-` mapped to `_`, the 40 `curved_greenline` cells fill (curved: 29 / 24 responses; straight: 35 / 35) and nothing else changes. `main.ipynb` executed on both data files: RUNNER OK, 0 errors, 8 figures each; the shipped-data run reproduces every stored output, and the rebuilt-data run differs in Code Cell F only (109 lines). Headline moves: scored rows 155 / 115 → 160 / 120; minimum class R² model 0.456 → 0.442, q_lit 0.108 → 0.112, tempered 0.253 → 0.255; located fits n = 16, Λ 7.22 → 7.19 and n = 4, Λ 23.11 → 21.55 (band 21.72–26.91 → 19.03–23.57); minimum shapes / artefacts 0.094 / 0.879 → 0.101 / 0.870; §4.2.6 shape sets 11 → 12, TVD with all participants 0.15 → 0.14. **One sign flips** (§5.4): model − data mean position, minimum class, artefacts, +0.03 → −0.02 (not quoted in draft 2). Nothing in the repository's data, notebook or prose was changed; awaiting the user's ruling.
8. **Queued (the user, 2026-12-01: "queue the replacement as task"). Apply the F1 rebuild to the repository**, in this order, checkpoint first (agent.md §4.2): (a) add the rebuild script to `agent/audits/` with an output path that cannot overwrite the shipped file (settles F2); (b) replace `data/xiang_2022/xiang_items.csv` with its output, update the README's sha256 and its "Ten of the 480 … drew no response" paragraph, and run `check_data.py`; (c) re-execute `main.ipynb` in place and confirm Code Cell F matches item 7's rebuilt run; (d) redraw Figs. 4, 5 and 10 with `--refit` and set the new located fits (n = 16, Λ = 7.19; n = 4, Λ = 21.55) in `figures/common.FIT`, and update `figures/README.md`'s status table; (e) list the draft 2 prose sites (§§4.2.1–4.2.6, §5.2.5, §5.3.1, the uniform-prior paragraph) against the executed outputs for the user's rulings before rewriting them; the sign flip of item 7 goes to the user with that list.
