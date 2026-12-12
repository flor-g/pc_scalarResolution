# Draft 3: the prose changes the refactoring requires

Started 10 December 2026. During the refactoring (`refactoring.md`), no prose is edited: not
`docs/`, not `draft2.md`, not `short_version.md`. Every change that the refactoring makes necessary
is listed here instead, as each phase finds it. When the last phase is finished, the prose is
redone in one pass from this list, and this file becomes the third draft. *The pass was made on
11 December 2026, in place in `draft2.md` and `short_version.md` (the author's choice); this file
stays the list, and §5 gives what was done for each item and what was found.*

*`refactoring.md` was closed on 11 December 2026 and removed from the tree. Its text, which the
items below cite by section and by finding (R1–R32), is printed by
`git show 2a46dd3:refactoring.md`.*

Each item names the file and the line at the time it was listed (`docs/` at `150b0a9`, the paper
files at `3551fa9`), what changes, and the phase or finding that requires it. Counts were made by
`grep` and are stated with the pattern used where it matters.

## 1. The paper: `draft2.md` and `short_version.md`

1. **Citations of the notebook** (refactoring.md §5.1, §9 item 1). *nbtc N §k* and *nbax X §k*:
   150 citations on 99 lines of `draft2.md`, and 34 on 29 lines of `short_version.md`. The plan
   proposes *TS N §k* and *TS App. X §k* (technical supplement), with the same numbers. The section
   numbers do not change, since `docs/` keeps every anchor. *Decided by the author, 11 December
   2026 (refactoring.md §9 item 1): one TS number per unit, in hexadecimal sequence. Text cells
   1, 2, 3, 4, 4b, 5, 6 become TS1–TS7 (4b is TS5, 5 is TS6, 6 is TS7); Appendices A, B, C, D, F,
   G become TS8, TS9, TSA, TSB, TSC, TSD. Citations at present, by unit: *nbtc* 2: 4, 3: 54, 4: 11,
   4b: 9, 5: 1, 6: 8; *nbax* A: 19, B: 14, C: 12, D: 10, F: 38, G: 4. TSA–TSD are not the old
   Appendices A–D, so the rewrite is one mechanical step from the table, and `test_citations.py`
   then refuses the old forms. The units' own headings in `docs/` and the supplement's build
   (`build_tex.py`) carry the new numbers too. The appendices' equation numbers (A1)–(G3), cited in the
   paper eight times ("Eq. A2", "Eqs. B1" and the like), become unit.number (approved by the author,
   11 December 2026): (A1) → (8.1), (B2) → (9.2), (C1) → (A.1), (D9) → (B.9), (F3) → (C.3),
   (G3) → (D.3), in the `\tag`s of `docs/` and in every citation. Text-cell equations (1)–(41)
   keep their numbers.*
2. **Footnotes that name the notebook** (§9 item 6, R3): `[^repo]` and `[^terms]` in both files
   (`draft2.md` lines 19 and 21; `short_version.md` lines 331 and 333). They say "the Python
   implementation in `main.ipynb`" and "The notebook `main.ipynb` … is available at".
   *Decided by the author, 11 December 2026: `[^repo]` reads "The codebase is available at
   https://github.com/flor-g/pc_scalarResolution." In `[^terms]`, "the Python implementation in
   `main.ipynb`" becomes "the implementation in the codebase" (the agent's proposal, approved by
   the author the same day).*
3. **Numbers the paper quotes that a phase changes**: none so far (checked after phases 1 and 2;
   the paper quotes no roundoff residual). Filled in from §4 below.

## 2. The technical supplement: `docs/`

1. **A first line in each file naming its code, output and command** (§5 rule 3), for example
   *Code: `src/pcsr/reports/appb_gain.py` · Output: `results/appb_gain.txt` · Run:
   `python -m pcsr run appb`*. 14 files; `README.md` (the contents) gets the note on *nbtc*/*nbax*
   instead (§5.1).
2. **References to the notebook and its cells.** "notebook" occurs 19 times in 8 files, and
   "code cell" (any case) 59 times in 12 files, 11 of them in `README.md`, the contents. After phase 7
   there is no notebook: each reference becomes the report module or the command. Counts by file:
   - "notebook": tc4_evaluation 6, appf_xiang 4, appb_gain 2, appg_complexity 2, tc3_network 2,
     appc_utility_basis 1, tc1_scalar_inference 1, tc2_bogacz_construction 1;
   - "code cell": README 11, tc5_after_evaluation 10, tc4_evaluation 9, appc_utility_basis 5,
     appf_xiang 4, appg_complexity 4, tc4b_strong_lambda 4, appa_threshold 3, tc3_network 3,
     appb_gain 2, appd_exclusion 2, tc6_lambda_alpha_sweep 2.
3. **The code-cell anchors** (R9): `<a id="code1">` … `<a id="codeg">` close Text cell 3 …
   Appendix G and mark the place of a code cell that is no longer there. Keep them, so that old
   links still resolve, or point them at the modules. *Decided by the author, 11 December 2026:
   point them at the report modules. Each anchor's place names and links the module that now
   prints what the code cell printed (`src/pcsr/reports/…`).*
4. **Wall-clock passages** (§9 item 3): `tc4_evaluation.md` lines 510–511 ("seconds rather than
   milliseconds on the machine that ran this notebook"), 554–555 (the wall-clock budget) and 590
   ("The seconds the cell reports are wall clock"); `appg_complexity.md` line 178 ("At the sizes
   this notebook runs, the time per Euler step"). After phase 3 the seconds and the cost per step
   are not those of PyTorch. Re-measure and revise, or state that they describe the PyTorch
   implementation. Step and operation counts stay valid.
5. **Roundoff residuals quoted in the text** (R5, decision I18): 37 quotations on 35 lines, as
   $3.6\times10^{-15}$ and the like (pattern `10^{-1[2-8]}`). By file: tc5_after_evaluation 11,
   appd_exclusion 5, appc_utility_basis 4, appf_xiang 4, appg_complexity 3, tc4_evaluation 3,
   appb_gain 2, tc3_network 1, tc4b_strong_lambda 1, tc6_lambda_alpha_sweep 1. Phases 2 and 3
   change their digits. Either quote the new values or write each as a bound ("below
   $10^{-14}$"). The values from each phase are listed in §4. *Decided by the author, 11 December
   2026: each is written as a bound. The bound is the power of ten above the largest value its
   candidate sources print (§4, phase 2), so that it holds under PyTorch, NumPy and the C core;
   the two quotations no report prints get a source first.*
6. **PyTorch in the pseudocode** (`tc2_bogacz_construction.md` lines 79–82, `torch.zeros`). The
   listing is pseudocode, not the implementation; it can stay as it is. Listed so that the choice is
   made. *Decided by the author, 11 December 2026: rewritten without PyTorch (`zeros(B, D2)` in
   place of `torch.zeros(B, D2)`, and the same for the other three lines).*
7. **Appendix D's autograd Hessian**: phase 2 replaces it with the analytic Hessian. Any sentence
   that says how the Hessian is computed is listed in §4 when phase 2 runs. *Phase 2: none. The
   prose says only that Appendix D solves Eq. (13) "by the same Newton step Sec. 1 uses"
   (`appd_exclusion.md` line 191), which stays true. No text in `docs/` or the paper mentions
   autograd.*

## 3. Repository documents

These describe how to run the code, so they cannot wait for the last phase without being wrong in
between. *Decided by the author, 10 December 2026: they are updated in phase 7, not in the final
pass. They stay listed here so that the final pass reads them once more.*

1. `README.md`: §"The model: `main.ipynb`" (line 26 on), the run instructions (`runnb.py`,
   lines 50–54, "about 16 minutes"), the file table (line 94). Phase 3 adds: the `Makefile`
   (`make build`, `test`, `results`, `clean`), what to do when the C core fails to link
   (refactoring.md R17), and that `PCSR_PURE=1` or a missing build runs on `reference.py`.
2. `figures/README.md`: lines 3, 15, 21, 32, 46, 57 describe the figures as reading `main.ipynb`
   through `nbenv.py` (phase 6 changes that).
3. `CONTRIBUTING.md`: lines 19, 22, 36, 53, 75 name `main.ipynb` as where the work is. These
   describe the history of the work and may stay true as written.

## 4. Changes found by each phase

Each phase adds what its run changes in the printed output that the prose quotes: the line in
`results/`, the old and the new value, and every place in `docs/` or the paper that quotes the old
value.

- Phase 0 (10 December 2026): none. The text is extracted verbatim.
- Phase 1 (10 December 2026): none. All 10 reports give the baseline's text; only wall-clock
  values moved, and the prose quotes none of them as exact.
- Phase 2 (10 December 2026; NumPy, refactoring.md P2 process). Old → new, as printed in
  `results/`.
  - **Non-residual values that changed** (decision I19): tc4 line 9 (−2.262e-01 → −2.324e-01),
    line 10 (7.7e-07 → 7.8e-07), line 11 (5.47e-08 → 5.41e-06), line 26 (138390 → 138389 steps);
    tc6 line 36 (59 → 60 cells); appf line 80 (Λ 38.61 → 39.61); appg line 42 (18592 → 18591 steps,
    decay 1.0019 → 1.0018). **None is quoted** in `docs/` or the paper. `appg_complexity.md` line
    133 quotes line 42's N / κ, 182.3, which is unchanged.
  - **Residual quotations** (§2 item 5) whose printed source changed. Sources are found by value in
    the report the file documents; where a value is printed on more than one line, every candidate
    is given, and the final pass decides which one the sentence quotes.
    - `appb_gain.md` 98: 3.3e-16 (∂F̃/∂θ_u at θ_u*) ← appb 6 (1.5e-15).
    - `appc_utility_basis.md` 129 and 130: 6.9e-18 ← appc 19, 20 (+3.5e-17, −6.9e-18); 245:
      1.2e-15 ← appc 102 (1.5e-15).
    - `appd_exclusion.md` 55: 5.6e-16 ← appd 4 (1.2e-15), and 1.4e-14 ← appd 4 (1.4e-14, unchanged
      on that line; 39 and 40 print 1.2e-14); 66: 8.9e-16 ← appd 6 (2.5e-14); 192: 3.6e-15 ← appd
      22 (8.3e-14); 201: 1.1e-14 ← appd 5 or 31 (1.2e-13, 1.4e-14).
    - `appf_xiang.md` 238: 1.9e-12 ← appf 200 (2.4e-12); 268: 1.1e-16 ← appf 185–186 (that column
      unchanged; the column beside it now prints −7.8e-16 where it printed 0.0e+00); 269: 2.8e-17
      ← appf 187 (−8.0e-16); 274: 1.2e-17 ← appf 189 (−3.9e-16).
    - `appg_complexity.md` 45: 2.1e-15 ← appg 14 or 17 (3.0e-15); 63: 9.8e-16 ← appg 16 or 17
      (4.2e-16, 7.0e-16); 64: 9.6e-16 ← appg 19 (1.4e-15).
    - `tc4_evaluation.md` 13 and `appb_gain.md` 150: 4.6e-14 ← tc4 14 (1.1e-13); `tc4_evaluation.md`
      263: 5.3e-15 ← tc4 168 (2.7e-15).
    - `tc5_after_evaluation.md` 122, 130, 132, 277, 341, 354, 357: 3.6e-15 ← tc5 40 or 64
      (1.78e-15, 1.8e-15; lines 99–100 also print 3.6e-15, unchanged); 156: −1.4e-17 ← tc5 19
      (−3.47e-17); 157: −3.6e-16 ← tc5 20 (−9.09e-16).
  - **Residual quotations whose source is unchanged**: `appc_utility_basis.md` 178 (8.9e-16),
    `appd_exclusion.md` 201 (2.8e-14), `tc3_network.md` 155 (3.3e-15, appa 3),
    `tc4b_strong_lambda.md` 60 (1.1e-13), `tc5_after_evaluation.md` 204 (7.1e-15),
    `tc4_evaluation.md` 183 (1.8e-15, tc4b 114).
  - **Residual quotations no report prints**: `appd_exclusion.md` 203 (1.8e-15) and
    `tc5_after_evaluation.md` 118 (2.6e-15, "Code Cell 3"). The final pass finds their source
    or writes them as bounds.
  - The 37th, `tc6_lambda_alpha_sweep.md` 208 ("of order $10^{-16}$"), quotes no value.
- Phase 3 (10 December 2026; the C loop, refactoring.md P3 process). Old (phase 2) → new.
  - appg line 42 returns to the baseline's values (18591 → 18592 steps, decay 1.0018 → 1.0019), so
    phase 2's entry for that line no longer applies.
  - tc4 line 8, `max |1 - q-mass|` (0.00e+00 → 2.22e-16), and tc4b line 228, the floor per unit of
    λ_max(H) (4.548e-13 → 4.547e-13): **neither is quoted.** `docs/` gives the floor per rate
    as a value in none of its forms (4.547, 4.548, $\times10^{-13}$).
  - No residual quotation's source changed beyond phase 2's entry above.
  - The wall-clock values all move (tc4b lines 181–182, 200–201, 219–220: about 1 µs per step
    in place of 16–17; appg lines 61–64): §2 item 4.
- Phase 4 (11 December 2026; the C unimodal fit and the batched fits, refactoring.md P4 process):
  none. `results/appf_xiang.txt` is byte-identical to phase 3's, every p-value of F.15 included,
  and the other reports change only in their wall-clock lines. `appf_xiang.md` line 379's
  description of the test (2,000 draws) stays true; the draws are still Python's `random`, with
  the seed the report prints (500).
- Phase 5 (11 December 2026; `numbers.json` and `test_paper_numbers`, refactoring.md P5 process):
  none. Every report's text is identical to phase 4's except the wall-clock lines. For the final
  pass: `tests/test_paper_numbers.py` reads 247 quotations from `draft2.md` and
  `short_version.md` as they stand and checks each against `results/numbers.json`. After the
  prose is redone, run it: a changed number fails, and a rewritten sentence fails as "not
  found", which means its entry is moved to the new wording. Quotations it does not cover yet
  are listed in refactoring.md R22.
- Phase 6 (11 December 2026; the figures and the notebook's plots, refactoring.md P6
  process): nothing in the paper. Every figure draws the same values as before (to within
  1.6e-13 relative; the located fits of Figs. 4 and 10 now at full precision), so no caption or
  quoted value changes. For the other
  passes:
  - `docs/` (§5 rule 4): the notebook's eight plots are now
    `figures/diagnostics/tc4_evaluation_plot1.png` and `_plot2.png`,
    `tc4b_strong_lambda_plot1.png` to `_plot3.png` and `tc6_lambda_alpha_sweep_plot1.png` to
    `_plot3.png`. Link them from `tc4_evaluation.md`, `tc4b_strong_lambda.md` and
    `tc6_lambda_alpha_sweep.md`, where the notebook showed them (after Code Cells 2, 2b and 4).
  - `figures/README.md` (§3 item 2, phase 7), besides the lines listed there: the install line
    (`pip install torch …`; now `make build`); "Run from the repository root, next to
    `main.ipynb`" (any folder now); the options table (`--refresh` is gone; `--refit`'s "otherwise
    the paper's values are used … in `common.FIT`" now reads them from `results/numbers.json`);
    "A full run takes about 30 s" (about 5 s); the files table's `nbenv.py` row; `make figures`.
  - `figures/out/` was redrawn on 11 December (refactoring.md R23; the old files are in
    `archive/old_figures/`). Against the PDFs built before then, Figs. 2, 3, 3s, 6, 7 and 8 are
    1–15 px wider, Figs. 1 and 9 set their text slightly differently, and Fig. 4's curves move
    by at most 0.4% of a value; check the figures' placement in the next PDF build.
- Phase 7 (11 December 2026; the supplement, the checks, the notebook moved to `archive/`,
  refactoring.md P7 process): nothing in the paper's numbers. For the final pass:
  - §1 items 1 and 2 stand: the 184 citations and the four footnotes still name the notebook,
    which is no longer in the tree (it is at the tag `notebook-final`, R26). `tests/test_citations.py`
    reads *nbtc*/*nbax* and *TS*/*TS App.* alike, so it checks the citations before and after the
    rewrite; run it after the pass.
  - `thesis/contribution_statement.md` line 9 ("in the accompanying notebook, `main.ipynb`"),
    which the short version's build appends (R28).
  - `docs/README.md`: the note that the paper cites these sections as *nbtc*/*nbax* (§5.1), and its
    11 "code cell" references (§2 item 2).
  - The supplement PDF (`make supplement`) shows what `docs/` holds: link the eight diagnostic
    plots (phase 6 above) and they appear in it; break `tc3_network.md` Eq. (11) and
    `appd_exclusion.md`'s three listener equations (the display after "write the literal
    listener, the speaker and the pragmatic listener") over lines, since both run into the margin
    (R27).
  - `python tools/prose_numbers.py` lists 52 decimals in `docs/` that no result prints as written;
    most are rounded or derived quotations. Read the list in the pass.
  - §3 items 1–3 were done in phase 7 (README, `figures/README.md`, the two links of
    `CONTRIBUTING.md`); read them once more in the final pass.
- Phase 8 (11 December 2026; the runtime measured, refactoring.md P8 process): nothing in the
  paper. The paper quotes step counts and separations, never seconds (`draft2.md` line 534 and the
  short version's counterpart), and Fig. 9 draws the separation. Measured on an Apple M2 Max: one
  Euler step at $K=101$ takes $0.9$ µs (the baseline's PyTorch, $45.5$ µs), and the three
  integrated rows of Code Cell 2b take about $0.5$, $0.5$ and $0.2$ s (baseline $26.75$, $24.98$
  and $11.12$ s). Each wall-clock passage of §2 item 4, read against `results/` as it now prints:
  - `tc4_evaluation.md` lines 508–512: $138{,}390$ to $138{,}398$ steps "is seconds rather than
    milliseconds on the machine that ran this notebook". **No longer true**: at $0.9$ µs a step
    that is about $0.12$ s. The last sentence (step counts quoted so that comparisons survive a
    change of machine) stands, and this change of implementation is an instance of it.
  - `tc4_evaluation.md` line 564: $3.98\times10^{8}$ steps, "about $5.0$ hours". **Now about
    360 s** (`results/tc4b_strong_lambda.txt` line 220, "about 360 s"; the baseline printed
    "about 5.1 h"). The step count stands. Not in §2 item 4's list; added here.
  - `tc4_evaluation.md` lines 554–555: the bound $\lambda_{\max}(H)\le3\times10^{3}$
    (`FEASIBLE_STIFFNESS` in `src/pcsr/reports/tc4_evaluation.py`) is "a wall-clock budget on the
    machine that ran this". The sentence stays true of the bound, but the budget was set on
    PyTorch: Code Cell 2b's flat row, at $\lambda_{\max}(H)=2964.5$ just under the bound, takes
    $574{,}120$ steps, which took $26.75$ s in the baseline and takes about $0.5$ s now. Raising the bound would integrate rows that
    are now in closed form and change the printed results, so it is a choice for the author, not
    part of the refactoring (refactoring.md §10.4). The prose either keeps the bound and says it
    was set on the notebook's implementation, or the bound moves first and the prose follows.
    *The author, 11 December 2026: the bound is kept for now (R30), so the prose pass keeps it and
    says on what implementation it was set.*
  - `tc4_evaluation.md` line 590 ("The seconds the cell reports are wall clock and stand in for
    two quantities that are not") stays true; only "the cell" changes (§2 item 2).
  - `appg_complexity.md` lines 178–182: the time per step "grows far more slowly than $K$ from
    $K=101$ to $K=3201$ … because a fixed overhead per operation outweighs the arithmetic at these
    sizes". **No longer true.** `results/appg_complexity.txt` lines 61–64 now give $0.9$, $3.7$,
    $15.7$ and $32.4$ µs (varying between runs by up to $1.1$ µs, at $K=3201$): a
    factor of about $36$ over a factor of $31.7$ in $K$, so the time grows in proportion to $K$, as
    the $\Theta(K)$ cost per step in the table above predicts. The baseline's $45.5$ to $70.5$ µs
    (a factor of $1.55$) is what the sentence described. The conclusion, that step counts are
    quoted wherever a comparison has to survive a change of machine, stands.
  - Printed text and comments that give PyTorch's durations, not prose but read with it:
    `results/tc6_lambda_alpha_sweep.txt` line 49 prints "What costs hours is theta_u*, not the mass
    conjunction" (`src/pcsr/reports/tc6_lambda_alpha_sweep.py` line 358). At $\lambda_{\max}(H)$
    from $3.5\times10^{4}$ to $3.6\times10^{7}$ that is from seconds to about two hours now, so "hours" holds
    only at the top of the range. Changing the line changes a report's text, so it waits for the
    author with the prose. The comments in `src/pcsr/reports/tc4_evaluation.py` lines 84–88
    ("hundreds of hours"), 1146–1148 ("one inference is hours") and 1163 ("the machine that ran the
    notebook") are revised with it.
- After phase 8 (11 December 2026; the numbers R22 listed as uncovered, checked by hand against
  `results/`; refactoring.md R22): every number quoted on those lines of `draft2.md` is printed as
  quoted or rounds to it, apart from a derived ratio, a count from the source data and one bound
  checked at full precision (R22 gives each). One wording for the pass: `draft2.md` line 549
  ("From three to six atoms, below the respective thresholds, each of the four diffuse priors
  places the literal mode outside *all* while the settled mode lies inside *all*"). Appendix A's
  table around the least n (`results/appa_threshold.txt`, "AROUND THE LEAST n") shows that reversal
  at n = 2 as well, and at n = 7 under the flat and skewed-high priors; "from two to six atoms",
  or "up to the respective thresholds", would match it. *Decided by the author, 11 December 2026:
  "from two to six atoms".*

## 5. The prose pass (11 December 2026)

Made in place, on the author's word ("Now the prose pass"); each item above, by commit.

- §1 item 1, the citations: `c9a70c3`, with `7642836` for four references in `docs/` that a line
  break had split. 184 citations as TS1–TSD; the paper's two introductions of the label say how
  the units are numbered; the appendix equations as (8.1)–(D.3), in `docs/`' tags and every
  citation; `docs/`' own 112 "Text cell N" and 80 "Appendix X" renumbered too. `test_citations`
  reads the TS form only and refuses the former forms, across line breaks.
- §1 item 2, the footnotes: `c9a70c3`, as decided; `contribution_statement.md` reads "in the
  accompanying codebase"; the paper's six other "notebook"s name the codebase (checks) or the
  technical supplement (reports, notation).
- After phase 8, line 549: "From two to six atoms", `c9a70c3`.
- §2 items 1–3 and 6: `d699596`. Header lines on the eleven units with code (TS1 and TS2 have
  none); "Code Cell X" as "the report" or "TSn's report"; "this notebook" as "this supplement" or
  "this codebase"; the code anchors kept, each followed by a line linking its module; the contents
  table by unit; `zeros(...)` in TS2's pseudocode.
- §4 phase 6, the diagnostic plots: shown after the anchors of TS4, TS5 and TS7 (`d699596`), and
  in the supplement PDF (`64c5a33`).
- §2 item 4 and §4 phase 8, the wall clock: `ed11748`, with the tc6 line and the three comments of
  `tc4_evaluation.py`; `test_against_baseline` lists the tc6 line as reworded (rule 5).
- §2 item 5, the residuals: `bfb40d3`, 36 quotations as bounds. Both quotations listed as having
  no printed source have one (appd line 55, tc5_probes line 30).
- §4 phase 7: the overfull displays and the supplement PDF, `64c5a33`; `prose_numbers`' list read,
  `dd1c53a`; the paper PDFs and the short version's word count (5,937), `e3dd22a`; §3 items 1–3
  read again, with the README's note on the citations rewritten (this commit).

Found in the pass and corrected:

- `docs/README.md` gave TSB's equations as (B.1)–(B.7); it has nine, §6 holding (B.8) and (B.9).
- Three quotations of values that phase 2 changed, which §4 above had recorded as quoted nowhere:
  `tc4_evaluation.md` 22 (7.7 → 7.8 × 10⁻⁷) and 511 (138,390 → 138,389 steps),
  `tc6_lambda_alpha_sweep.md` 95 (59 → 60 cells).
- `tc4_evaluation.md` 595: the separation where the flow halts, for the three rows the sentence
  names, runs to 1.2 × 10⁴, not 1.5 × 10⁴ (the skewed-low row's).
- TS6 §1: "fifteen orders of magnitude" above the roundoff is about twelve, and 3.6 × 10⁻¹⁵ is not
  machine epsilon; both now read against the bound.

Left for the author:

- `tc4_evaluation.md` 134 quotes a learning probe ($\theta_u=-7.567$ after $60$ updates,
  gradient $-0.627$) that neither `results/` nor `results/baseline/` prints. *Done the same day, on
  the author's word ("Reproduce the number somewhere"): TS4's report runs Eq. (20) on past its halt
  to 60 updates and prints the three values (`results/tc4_evaluation.txt` line 77). The sentence no
  longer calls this the probe's endpoint, which is its halt, after 15 updates.*
- The code and the reports' printed text still name the units the notebook's way: 35 printed
  lines (in `results/`) and 172 lines of `src/pcsr/`, in comments and print statements.
  Rewording a printed line changes a report's text, as the tc6 line did. *The printed lines are done
  ("change printed lines to match"): 81, with the headings and the equation numbers. The comments and
  docstrings are done too ("change the comments and docstrings to match too"), in `src/pcsr/`,
  `csrc/`, `figures/` and `tests/`; and so are the five
  function names (`appendix_b_report` is `ts9_report`). Then the modules, the run
  commands and the files named after them, `docs/` included: `tc4b_strong_lambda` is
  `ts5_strong_lambda`, `appf_xiang` is `tsc_xiang`. The file names above are those of their time;
  `docs/README.md` has the present ones. The anchors of `docs/` and the file names in
  `results/baseline/` follow too.*
- `short_version_abridgements.pdf` was printed from a browser and is not rebuilt; its source, the
  `.md`, has the new counts.
- Four overfull boxes in the supplement PDF (18.0 pt and less) and one in the short version's
  (a 244 pt vbox at output) were there before the pass.
