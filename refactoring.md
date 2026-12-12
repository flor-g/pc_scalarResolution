# Refactoring plan: from `main.ipynb` to a Python package with a C core

Status: phases 0, 1, 2, 3, 4, 6, 7 and 8 done, and phase 5 except its cache (10–11 December 2026;
the cache is not built, decision I23, confirmed by the author; I24 and I25 confirmed). The plan was written 10 December
2026 from a profile of the notebook at `efbd587`; progress is recorded in §10.5. The prose pass was
made on 11 December 2026 (`thesis/draft3.md` §5); the closing of this record waits for the author.

## 1. Summary

- `main.ipynb` becomes three things, each with its own place in the repository:
  - the code, in a Python package `pcsr` (under `src/pcsr/`), with a small C core (under `csrc/`);
  - the text cells, as Markdown files under `docs/`, one per text cell, also built into a PDF
    technical supplement;
  - the outputs, as text files under `results/`, which are committed and reviewed like any
    other file.
- Only two functions are rewritten in C: the Euler loop inside `infer` and `nearest_unimodal`.
  Together they take about 95% of the run. Everything else stays in Python, and PyTorch is replaced
  by NumPy.
- Nothing in the repository runs a notebook any more. `main.ipynb`, `runnb.py` and
  `figures/nbenv.py` are deleted. A git tag keeps the last notebook version for the submitted paper.
- The expected full run drops from about 16 minutes to about 1–2 minutes. That estimate is to be
  measured once the port is done, not taken as given. *Measured in phase 8: 31 s for `make
  results`, against about 870 s for the same reports on PyTorch on the same machine (R15).*

## 2. Evidence: where the time goes

Profiled with cProfile on the notebook at `efbd587`; every cell ran without an error output. The
total was 1,443 s, of which 233 s were matplotlib building its font cache, a one-off. The README's
unprofiled figure is 965 s.

| Code cell | Time (profiled) | Main cost |
|---|---|---|
| 1 (model definitions) | 1.5 s | — |
| 2 (evaluation) | 229 s | `infer`, via `check_specification`, `realizability_report` |
| 2b (strong Λ) | 1,060 s | `infer`, via `learn_theta_u` in `realizability_report`; includes the 233 s font cache |
| 3, 4, A, B, C, D | 0.1–6 s each | closed forms |
| F (Xiang et al.) | 72 s | `profile_of`/`locate_fit` (41 s, 186k small linear solves); unimodality bootstrap (28 s) |
| G (complexity) | 63 s | `infer` |

- **`infer` accounts for 1,351 s of the 1,443 s.** It is called 228 times, and each call runs up to
  hundreds of thousands of Euler steps on a 101-node grid.
- **The cost is PyTorch's fixed overhead on about 15 tiny tensor calls per step, not arithmetic.**
  `isfinite().all()` on every step alone costs 185 s; the `abs().max()` stopping test costs 195 s.

The same loop, benchmarked on `infer('some')` at the default configuration, gave the same step
count (138,389) and agreed with PyTorch to 4e-15 in every version:

| Implementation | Time | Speed-up |
|---|---|---|
| PyTorch (current) | 8.3 s | 1× |
| NumPy | 2.5 s | 3× |
| Numba | 0.23 s | 37× |
| C, called through ctypes | 0.11 s | 73× |
| closed form (`closed_form_fixed_point`) | 0.8 ms | — |

## 3. What is rewritten in C

### 3.1 `settle`: the Euler loop of `infer` (Eqs. 18–19)

| | |
|---|---|
| Replaces | the `for step in range(max_steps)` loop in `LexicalPredictiveCodingNetwork.infer` |
| Inputs | K, m; basis B (K×m); quadrature weights w; ℓ₀; φ_L; μ_u; θ_u; σ_L, σ_S, σ_u; dt, τ_error, τ_state; max_steps; derivative tolerance; patience; finiteness-check stride; optional history buffers |
| Outputs | converged flag, step count, φ_S, φ_u, the three error units; if asked, per-step free energy, max derivative and φ_u |
| Stays in Python | every guard and every choice of constants: `fast_time_constant`, `stiffest_state_rate` (an eigenvalue problem), the default tolerance, the timescale checks, and the construction of the result dictionary |

Requirements:

1. **Same update order as now.** Error units first, then states from the updated errors. Appendix G
   §3's stability analysis is about this order.
2. **Same step counts, exactly.** Appendix G and Text cell 4 report step counts. They are stable under
   roundoff because the tolerance sits 12.1× above the floating-point floor
   (`DERIVATIVE_TOLERANCE_PER_RATE`). The C code is still compiled without `-ffast-math` and with
   `-ffp-contract=off`, so the compiler cannot fuse or reorder floating-point operations.
3. **History without Python per step.** History is written into preallocated arrays, which Python
   allocates at `max_steps` or at a stride. The free energy is computed in C.
4. **Finiteness checked every N steps, not every step.** The default is every 1,000 steps, plus once at
   the end. The error message stays the same. This is a behaviour change: a blow-up is reported up to
   N steps later. It cannot change a reported number, because a converged run never goes non-finite.
5. **No allocation inside the loop, and no dependency beyond `libm`.**

`learn_theta_u` (Eq. 20) stays in Python and calls `settle` once per utterance per update. It makes
at most 50 updates, so its Python overhead is negligible. Its guards and halting rule are part of the
model's specification and are easier to read in Python.

### 3.2 `nearest_unimodal`: the unimodality test of Appendix F §11

| | |
|---|---|
| Replaces | `nearest_unimodal` and its inner `monotone` (pool-adjacent-violators on each side of each candidate mode) |
| Inputs / outputs | a distribution over the six cuts → the total-variation distance and the nearest unimodal distribution |
| Stays in Python | the bootstrap's draws. `random.Random(500).choices` keeps generating the samples, so every p-value is reproduced exactly. Only the 382,000 calls of the fit move to C. |

### 3.3 Considered and not moved to C

| Code | Why not |
|---|---|
| Appendix F's fits (`profile_of`, `field_fixed_point`, `locate_fit`) | The cost is 186k separate small linear solves. Batching them with `numpy.linalg.solve` over a stack, and memoising by (item, n, Λ), should remove most of the 41 s without C. *Measured in phase 4, 11 December 2026: memoising would save 0.5% of the calls, so the fits are batched only (R19, decision I22).* |
| Closed forms, the Hessian spectrum, θ_u\* (Eq. B2) | Each takes milliseconds, and LAPACK already does the work |
| Reports, criteria, priors, data readers, plots | No measurable time. In C they would be harder to read and to check. |
| `learn_theta_u` | See 3.1 |

## 4. What stays in Python, and changes

- **PyTorch is replaced by NumPy throughout.** About 160 `torch.` calls become NumPy ones. The model uses
  no GPU and only one gradient: Appendix D's `torch.autograd.functional.hessian`. F is quadratic, so
  that check uses the analytic Hessian that Appendix G already defines (`state_hessian`), plus a
  finite-difference check in the tests. Dropping PyTorch removes a dependency of more than 1 GB.
- **The code is split by topic, not by cell** (§7). The links between cells become explicit arguments.
  - `evaluation_network` is built by `pcsr.network.default_network()`.
  - Appendix C receives the Λ×α grids from `tc6_lambda_alpha_sweep` instead of reading the global
    `sweep_grids`.
  - Code cell 2b receives `prior_rows` from code cell 2's report.
- **Each report function returns its numbers as well as printing them.** `results/numbers.json`
  collects them. The figures read their inputs from there; for example, `figures/common.FIT` stops
  being hard-coded.
- **Slow results are cached on disk.** The learned θ_u for each configuration and the Λ×α grids go in
  `results/cache/`, which is git-ignored and keyed by a hash of the configuration. Editing
  Appendix F's text then never re-runs the strong-Λ learning. *Measured in phase 5, 11 December
  2026: after phases 3 and 4 a cache could save about 1.3 s of a 31.5 s run, and the rest of the
  strong-Λ time is runs the report times on purpose; no cache is built (R21, decision I23).*
- **Data paths are resolved from the package**, so nothing has to be run from the repository root.
  `--data-root` still overrides them.
- **One command runs everything**: `python -m pcsr run [all | tc4 | appf …] [--plots] [--refresh]`.

## 5. Where the text cells go

The 16 Markdown cells hold about 47,000 words, with 85 display equations and 877 decimal numbers.
They become `docs/`, one file per text cell. Each file's base name matches its report module and its
results file, so the description, the code and the output share one base name:

| Notebook cell | Words | Text → | Code → | Output → |
|---|---|---|---|---|
| Table of contents | 1,126 | `docs/README.md` (index) | — | — |
| Text cell 1: scalar inference as predictive coding | 198 | `docs/tc1_scalar_inference.md` | — | — |
| Text cell 2: Bogacz's construction, and the pseudocode cell | 1,394 | `docs/tc2_bogacz_construction.md` | — | — |
| Text cell 3: the three-level network | 7,353 | `docs/tc3_network.md` | `grid.py`, `priors.py`, `network.py`, `csrc/settle.c` | — (definitions) |
| Text cell 4: evaluation | 7,756 | `docs/tc4_evaluation.md` | `reports/tc4_evaluation.py`, `criteria.py` | `results/tc4_evaluation.txt` |
| Text cell 4b: Part D at a strong Λ | 1,284 | `docs/tc4b_strong_lambda.md` | `reports/tc4b_strong_lambda.py` | `results/tc4b_strong_lambda.txt` |
| Text cell 5: notes after the evaluation | 3,605 | `docs/tc5_after_evaluation.md` | `reports/tc5_probes.py` | `results/tc5_probes.txt` |
| Text cell 6: the Λ×α sweep | 3,547 | `docs/tc6_lambda_alpha_sweep.md` | `reports/tc6_lambda_alpha_sweep.py` | `results/tc6_lambda_alpha_sweep.txt` |
| Appendix A: the threshold θ_L | 3,671 | `docs/appa_threshold.md` | `reports/appa_threshold.py` | `results/appa_threshold.txt` |
| Appendix B: the stationary point of θ_u | 4,297 | `docs/appb_gain.md` | `reports/appb_gain.py` | `results/appb_gain.txt` |
| Appendix C: utility directions | 2,634 | `docs/appc_utility_basis.md` | `reports/appc_utility_basis.py` | `results/appc_utility_basis.txt` |
| Appendix D: emission is exclusion | 3,154 | `docs/appd_exclusion.md` | `reports/appd_exclusion.py` | `results/appd_exclusion.txt` |
| Appendix F: Xiang et al. (2022) | 5,033 | `docs/appf_xiang.md` | `reports/appf_xiang.py`, `data/xiang.py`, `data/degen.py`, `csrc/unimodal.c` | `results/appf_xiang.txt` |
| Appendix G: computational complexity | 1,698 | `docs/appg_complexity.md` | `reports/appg_complexity.py` | `results/appg_complexity.txt` |
| References | 501 | `docs/references.md` | — | — |

Rules for the move:

1. **The text is moved verbatim by a script** (`tools/extract_notebook.py`), not by hand, and a check
   confirms that the words are identical. Any rewording is a separate, later commit.
2. **Section numbers and anchors are kept.** `<a id="tc3-7">` and the rest stay, so existing deep links
   and the paper's section references still resolve. GitHub renders the anchors and the `$…$` math as
   they are. The PDF build converts the anchors to pandoc header attributes. *Superseded for the anchors
   on 11 December 2026, on the author's word (§10): they follow the units, `#ts3-7`. The section
   numbers stay.*
3. **Each file opens with one line** naming its code, its output and its command, for example: *Code:
   `src/pcsr/reports/appb_gain.py` · Output: `results/appb_gain.txt` · Run: `python -m pcsr run appb`*.
   Each report module's docstring links back to its `docs/` file.
4. **The notebook's 8 inline plots** (two in code cell 2, three in 2b, three in code cell 4) become PNGs in
   `figures/diagnostics/`, drawn by `pcsr.plots`. They are linked from the `docs/` files that showed
   them, so the docs show everything the notebook did.
5. **The docs are also built into a PDF.** `thesis/latex/build_tex.py --doc supplement` builds
   `technical_supplement.pdf` from `docs/` in the paper's style, so a reader of the paper has a
   PDF to cite and print.
6. **A script flags numbers in the prose that no result contains.** Of the 877 decimals in the text,
   most are copied from outputs. `tools/prose_numbers.py` lists each one that no file in `results/`
   contains, so a stale number shows up when a result changes. It helps review; it does not fail the
   build, because some numbers in the prose are derived by hand.

Alternatives considered:
- **Long docstrings.** The prose is about 47,000 words and is about the model, not the code.
- **Merging the text into the thesis.** The thesis already has 36,000 words, and the supplement has a
  different reader.
- **A documentation site (MkDocs).** It can be added later on top of `docs/`, since GitHub already
  renders the files.

### 5.1 How the paper cites them

The paper cites the notebook 128 times, as *nbtc N §k* (notebook text cell) and *nbax X §k*
(notebook appendix). With no notebook, those labels no longer describe anything. The proposal:

- Cite the new files as *TS N §k* and *TS App. X §k* (technical supplement), with the same numbers. The
  rewrite is mechanical: a script replaces `nbtc` → `TS` and `nbax` → `TS App.` in
  `thesis/draft2.md` and `thesis/short_version.md`, and a check confirms that every cited section exists
  as an anchor in `docs/`.
- `docs/README.md` states that the submitted paper cites these sections as *nbtc*/*nbax* and that the
  numbering is unchanged.
- Before `main.ipynb` is deleted, tag the commit `notebook-final`, so the submitted PDF's references
  can always be read against the notebook as it was.

**This is the author's decision**, since `short_version.pdf` is the submitted paper.

## 6. Numerical-equivalence contract

The port is done when all of these hold:

| Check | Tolerance |
|---|---|
| C `settle` against `reference.py` (a pure NumPy version of the same loop), over priors × Λ × θ_u including the strong-Λ cases | identical `converged` and step count; \|Δ\| ≤ 1e-12 on every state |
| `settle`'s fixed point against `closed_form_fixed_point` | within the derivative tolerance, as the `infer` docstring states |
| C `nearest_unimodal` against the Python version, on random and edge-case inputs | \|Δ\| ≤ 1e-14; identical p-values in Appendix F §11 |
| Every `results/*.txt` against `results/baseline/` (the notebook's stored outputs at `efbd587`) | identical text, except wall-clock lines (masked) and digits beyond the 10th significant one, each listed for review |
| The figures' `--verbose` values against the current figures | identical |

`results/baseline/` is extracted directly from the outputs stored in `main.ipynb`, so the reference
needs no PyTorch run.

*Amended 10 December 2026 (phase 2, decision I19, the author's word): the last row also allows a
right-aligned column's padding to follow its number's width, and lets the values at the sites of
`UNSTABLE` change within each site's bound, each change listed. Those sites include two step
counts (each within 2 steps), so §8's "step counts identical" holds everywhere except at listed
sites, each traced to its cause before it was listed.*

## 7. File tree after the refactoring

```
pc_scalarResolution/
├── README.md                        rewritten: install, run, test, layout
├── CONTRIBUTING.md
├── LICENSE
├── refactoring.md                   this plan (folded into agent/history.md when done, §10.1)
├── pyproject.toml                   package, pinned dependencies, builds the C extension
├── Makefile                         build · test · results · figures · supplement
├── csrc/                            the C core: C99, libm only, no allocation in the loops
│   ├── pcsr_core.h                  the C interface
│   ├── settle.c                     Euler integration of Eqs. (18)–(19)
│   ├── unimodal.c                   nearest unimodal fit (pool-adjacent-violators)
│   └── test_core.c                  C-only checks: stopping rule, history, non-finite detection
├── src/pcsr/
│   ├── __init__.py
│   ├── _build_core.py               cffi build script: csrc/ → pcsr._core
│   ├── core.py                      Python face of the C core; PCSR_PURE=1 uses reference.py
│   ├── reference.py                 NumPy versions of the C kernels: their specification
│   ├── grid.py                      build_grid, logistic, exclusion_indicator
│   ├── priors.py                    Gaussian, Beta and uniform priors; BASE_WORLD_PRIORS
│   ├── network.py                   LexicalPredictiveCodingNetwork: closed forms,
│   │                                time constants, guards, infer → core.settle, learn_theta_u
│   ├── criteria.py                  the criteria of Text cell 4, thresholds, read-outs
│   ├── cache.py                     on-disk cache keyed by configuration
│   ├── plots.py                     the notebook's 8 diagnostic plots
│   ├── data/
│   │   ├── xiang.py                 readers for data/xiang_2022/
│   │   └── degen.py                 Degen et al. (2015) at the pinned commit, cached locally
│   ├── reports/                     one module per text cell; each prints and returns its numbers
│   │   ├── tc4_evaluation.py
│   │   ├── tc4b_strong_lambda.py
│   │   ├── tc5_probes.py
│   │   ├── tc6_lambda_alpha_sweep.py
│   │   ├── appa_threshold.py
│   │   ├── appb_gain.py
│   │   ├── appc_utility_basis.py
│   │   ├── appd_exclusion.py        including TruthSetNetwork, UtilityPlacementNetwork
│   │   ├── appf_xiang.py
│   │   └── appg_complexity.py
│   └── __main__.py                  python -m pcsr run [all | tc4 | appf …] [--plots] [--refresh]
├── docs/                            the text cells (§5)
│   ├── README.md                    index; the nbtc/nbax → TS note
│   ├── tc1_scalar_inference.md
│   ├── tc2_bogacz_construction.md
│   ├── tc3_network.md
│   ├── tc4_evaluation.md
│   ├── tc4b_strong_lambda.md
│   ├── tc5_after_evaluation.md
│   ├── tc6_lambda_alpha_sweep.md
│   ├── appa_threshold.md
│   ├── appb_gain.md
│   ├── appc_utility_basis.md
│   ├── appd_exclusion.md
│   ├── appf_xiang.md
│   ├── appg_complexity.md
│   └── references.md
├── results/                         committed: where the paper's numbers come from
│   ├── tc4_evaluation.txt … appg_complexity.txt
│   ├── numbers.json                 machine-readable values for the figures and the tests
│   ├── baseline/                    the notebook's outputs at efbd587, extracted once
│   └── cache/                       git-ignored
├── tests/
│   ├── test_core_equivalence.py     C against reference.py (§6)
│   ├── test_unimodal.py
│   ├── test_closed_form.py
│   ├── test_paper_numbers.py        values the paper quotes; slow cases marked
│   └── test_against_baseline.py     results/ against results/baseline/
├── figures/
│   ├── README.md
│   ├── common.py                    FIT read from results/numbers.json
│   ├── fig01_architecture.py … fig11_network.py   import pcsr instead of nbenv
│   ├── make_figures.py
│   ├── diagnostics/                 the notebook's inline plots, linked from docs/
│   └── out/
├── data/
│   └── xiang_2022/                  unchanged
├── thesis/
│   ├── draft2.md, short_version.md  citations nbtc/nbax → TS (§5.1)
│   ├── contribution_statement.md, reply_goodman_stuhlmuller_2013.md
│   └── latex/
│       ├── build_tex.py             adds --doc supplement
│       └── technical_supplement.pdf
└── tools/
    ├── extract_notebook.py          the one-off move: text → docs/, outputs → results/baseline/
    └── prose_numbers.py             numbers in docs/ that no result contains
```

Removed: `main.ipynb`, `runnb.py`, `figures/nbenv.py`, `figures/requirements.txt` (merged into
`pyproject.toml`), and the notebook entries in `.gitattributes`.

*Not built, as the tree stands at the end (11 December 2026):* `criteria.py`, `data/xiang.py` and
`data/degen.py` (the split, dropped on the author's word, R13); `cache.py`, `results/cache/` and
`--refresh` (no cache, decision I23); `csrc/test_core.c` and `tests/test_closed_form.py` (dropped
on the author's word, 11 December 2026: the C core is tested through Python in
`tests/test_core_equivalence.py`, which checks the C loop against `reference.py` bit for bit, the
fixed point against the closed form, the history across chunks, the step cap and the reporting of a
blow-up; and the closed forms in `tests/test_hessian.py` and `test_core_equivalence.py`). The
notebook was moved to `archive/` rather than deleted, and `.gitattributes` kept its notebook
entries (R25). Added beyond the tree: `numbers.py`, `tests/test_appf_fits.py`,
`tests/test_citations.py`, `tests/test_figures.py`, `tests/test_hessian.py` and
`tools/move_cells.py`.

Dependencies afterwards: `numpy` and `matplotlib` to run; `cffi` and a C compiler to build; `pytest`
for the tests. PyTorch, `nbclient`, `nbformat` and `ipykernel` are dropped.

Building the C extension needs a compiler: Xcode Command Line Tools on macOS, `gcc` on Linux, MSVC
on Windows. Where none is available, `PCSR_PURE=1` runs the NumPy reference: same results, in
about 6 minutes (360 s; phase 8), about 2.4× faster than the same reports on PyTorch (about 870 s,
R15). The plan's estimate here was "about 3× faster".

## 8. Order of work

Each phase ends with every check so far passing. Commit each phase separately.

| Phase | Work | Done when |
|---|---|---|
| 0 | Tag `notebook-final`. Extract the stored outputs into `results/baseline/` and the text cells into `docs/`. | The extracted text is word-for-word identical to the cells |
| 1 | Move the code into `src/pcsr/`, still on PyTorch. Make the links between cells explicit. Add `python -m pcsr run`. | `test_against_baseline` passes with identical text |
| 2 | Replace PyTorch with NumPy, and Appendix D's autograd Hessian with the analytic one | `test_against_baseline` passes (§6 tolerances); step counts identical |
| 3 | Add `reference.py` and the C `settle`; `infer` calls it | `test_core_equivalence` passes; baseline still passes |
| 4 | C `nearest_unimodal`; batch and memoise Appendix F's fits | Appendix F's text identical, p-values included |
| 5 | Add the cache, `numbers.json` and `test_paper_numbers` | A second `run all` uses the cache; the tests pass |
| 6 | Move the figures to `import pcsr` and the notebook's plots to `figures/diagnostics/` | `make_figures.py --verbose` values identical |
| 7 | Build the PDF supplement; rewrite the citations (if the author agrees, §5.1); delete the notebook; rewrite the README | Every TS citation resolves to an anchor in `docs/` |
| 8 | Measure the new runtime; review the timing passages (§9, item 3) | The README states the measured time |

## 9. Decisions for the author

1. **The citation labels** (§5.1): rename *nbtc*/*nbax* to *TS* in the repository's copies of the paper,
   or keep them.
   *Decided by the author, 11 December 2026: every unit of the supplement is cited as TS with one
   number, in sequence, in hexadecimal, the appendices continuing after the text cells (the
   author's answer: "use hex numbering continue the sequence: 8, 9, A, B, C, D"):*

   | Old | Text cell 1 | 2 | 3 | 4 | 4b | 5 | 6 | App. A | B | C | D | F | G |
   |---|---|---|---|---|---|---|---|---|---|---|---|---|---|
   | New | TS1 | TS2 | TS3 | TS4 | TS5 | TS6 | TS7 | TS8 | TS9 | TSA | TSB | TSC | TSD |

   *Done in the prose pass (11 December 2026, `c9a70c3`, `7642836`), with `tests/test_citations.py` taught the new form. The
   appendices' equations, (A1)–(G3) at present, become unit.number (approved by the author,
   11 December 2026): (A1) → (8.1), (B2) → (9.2), (C1) → (A.1), (D9) → (B.9), (F3) → (C.3),
   (G3) → (D.3). Hazard: TSA–TSD are not
   Appendices A–D (TSA is the old Appendix C), so every old citation is rewritten in one mechanical
   step from this table, and the test then refuses any old form.*
2. **Replacing PyTorch with NumPy** can change digits beyond about the 10th significant one in some
   printed values. The proposal accepts that, with each change listed for review, and requires step
   counts to stay identical.
3. **Wall-clock passages.** Text cell 4's *Integration cost* and Appendix G quote seconds and the cost
   per step measured on the PyTorch loop. Operation counts and step counts stay valid; the seconds will
   not. Either re-measure and revise those sentences, or state that they describe the PyTorch
   implementation.
   *Re-measured in phase 8 (P8 process); each passage, its old and new value, and which sentences
   no longer hold are listed in `draft3.md` §4, phase 8. The choice is made in the prose pass.
   One question it raises comes first (R30).*
4. **The random number generator in Appendix F §11.** The proposal keeps Python's `random` so that the
   p-values do not change. Moving to NumPy's generator would be tidier but would change them slightly.
   *Decided by the author, 11 December 2026 ("use Python random"): Python's `random` stays, seed
   500, so the p-values do not change.*
5. **`infer(record_history=True)` is the default** and costs about 30% per call. The proposal makes
   `False` the default and passes `True` in the five places that read the history.
   *Approved by the author, 10 December 2026 ("section 9 item 5 approved"); made in phase 3. The
   places are listed under R2.*

6. **The paper's footnotes name the notebook.** `[^repo]` and `[^terms]` in both `draft2.md` and
   `short_version.md` say "the Python implementation in `main.ipynb`" and "The notebook `main.ipynb`
   … is available at". The *nbtc*/*nbax* rewrite (item 1) does not touch them. They need new
   wording, or they stay true only of the `notebook-final` tag.
   *Decided by the author, 11 December 2026 ("the codebase is available at <github_link>"):
   `[^repo]` reads "The codebase is available at https://github.com/flor-g/pc_scalarResolution.",
   the address the footnote already gives (the `origin` remote). `[^terms]`'s "the Python
   implementation in `main.ipynb`" becomes "the implementation in the codebase" (the agent's
   wording, approved by the author, 11 December 2026: "terms approved"). The address shows the package only once
   the branch is merged and pushed; until then it shows the notebook.*
7. **Block F.16 and the Degen et al. data.** Decision B18 says nothing from the authors' repository
   is vendored, because it carries no licence. The tree's "cached locally" in `data/degen.py` must
   therefore mean `results/cache/`, which is git-ignored, and never a committed file. Without a
   connection the block prints `NOT RUN`, so the baseline comparison must run with a connection or
   mask that block. Confirm that this reading of B18 holds.
   *Confirmed by the author, 11 December 2026: nothing from Degen et al. is committed. No cache
   was built (I23), so F.16 reads the repository on every run and prints a notice without a
   connection; `results/appf_xiang.txt` holds its output, which is this repository's own.*

## 10. How I will work through it

This section is the working method. It applies `agent/agent.md` to this change. Written
10 December 2026.

### 10.1 Records

- **This file is the change record** (agent.md §5.3). Each phase of §8 gets a task line below,
  closed as `[x] Pn (date): what changed; acceptance result; commit hash`. Findings go in §10.5 the
  moment they appear. When the work closes, the record is folded into `agent/history.md` and this
  file is removed from the tree.
- **Decisions go in `agent/decisions.md`.** The ones I have to make myself (for example the
  finiteness stride, or the history default if the author does not answer §9 item 5) are recorded as
  `agent, pending user confirmation` and named to the author.
- **`agent/agent.md` describes the notebook.** Its file map (§1), cell map, couplings (§2) and
  execution procedure (§5.1) all assume `main.ipynb`. At phase 7 they are rewritten for the
  package, as a listed task, not in passing. Rewriting agent.md is a high-risk change (§4.1).

### 10.2 Before phase 0

1. **The working tree is not clean, and the changes are not mine.** `.gitignore` adds `agent/`;
   `pc_scalarResolution.zip` is untracked. I will not commit, move or delete either. The author
   decides whether the `.gitignore` change is committed first (changing `.gitignore` needs the
   author's approval, agent.md §4.5). *Resolved before phase 0: the author committed the
   `.gitignore` change in `bd5f0e8`. The zip is still untracked and has not been touched.*
2. **Answers needed before the phases that depend on them:** §9 item 2 before phase 2; item 5 before
   phase 3; item 4 before phase 4; items 1, 3 and 6 before phase 7; item 7 before phase 0's baseline is
   final. Phases 0 and 1 can start without any answer.
3. **The tag.** Creating `notebook-final` locally at the start of phase 0 is safe. Pushing it, like
   any push, waits for the author's word.

### 10.3 How each phase is run

- **One branch, `refactoring-codebase`, one commit per phase or smaller.** Paths staged explicitly;
  the message carries `Why:` and a `Verified:` line (agent.md §4.3).
- **The baseline comes first and does not move.** Phase 0 extracts `results/baseline/` from the
  outputs stored at `efbd587` and commits it before any code is touched. Every later phase is
  measured against that commit, never against the output of the previous phase, so small drifts
  cannot accumulate.
- **Equivalence is checked by a script, not by eye.** `tests/test_against_baseline.py` is written
  in phase 0, before there is anything to compare, so that the comparison rule (masked wall-clock
  lines, the 10th-digit rule) is fixed before any result is seen.
- **The slow cells run in the background.** Until phase 3, a full run takes about 16 minutes
  (Code cell 2b alone about 14). I run cells 2b and G as background jobs, and check the fast reports
  first.
- **Code moves before it is improved.** Phase 1 is a move only: same PyTorch code, same printed
  text, with only the links between cells made explicit. Renaming, tidying or rewording waits for a
  separate commit, so a diff never mixes a move with a change.
- **The text is never edited by hand during the move.** Phase 0's extraction is checked word for
  word against the cells. Any change of wording, including the "Each file opens with one line"
  header of §5 rule 3, is a separate commit that adds lines and changes none.

### 10.4 Where I stop and ask

On top of agent.md §5.4:

- **Any change in a step count**, at any phase. The plan requires them identical; a change means
  the update order or a summation order moved, and the cause is found before going on.
- **Any baseline line that differs beyond the 10th significant digit**, or any line that changes
  whether a criterion is met.
- **Any p-value of Appendix F §11 that changes.**
- **Any test that cannot be written without changing the model**: for example, if the analytic
  Hessian of phase 2 disagrees with Appendix D's autograd Hessian beyond roundoff.
- **Before deleting `main.ipynb`, `runnb.py` and `figures/nbenv.py`** (phase 7), and before
  rewriting citations or footnotes in `draft2.md` or `short_version.md`. Both paper files are fetched
  first, since the author edits them in Obsidian.

### 10.5 Tasks and findings

Instructions (the author, verbatim):

- 10 December 2026: "start P0 in refactoring.md. Record your process in refactoring.md"
- 10 December 2026: "I16: confirmed"
- 10 December 2026: "R6: rewrite approved; now start phase 1"
- 10 December 2026: "I17: confirmed; R11: add it to .gitignore; R5: what do you suggest? shall we
  give the error a name?"
- 10 December 2026: "approved. For the docs, don't change them. Any update will go in a new draft3.
  I suggest that you create a draft3.md for now and put a list of everything to be changed in
  there. Then after all phases are finished, we redo the prose in one go."
- 10 December 2026: "update them in phase 7; now start phase 2"
- 10 December 2026: "write the rule and finish phase 2"
- 10 December 2026: "section 9 item 5 approved"
- 10 December 2026: "start phase3"
- 10 December 2026: "adding bothnumbers approved. R17: How do we update the Command Line Tools?
  R18: add to .gitignore but also you should probably write a makefile with a make clean
  functionality."
- 11 December 2026: "can you say more about the fixed order of summation? All other are approved.
  The cli tools should be updated now."
- 11 December 2026: "I21 item 1 approved." (with `xcode-select --install`'s reply: the tools are
  already installed)
- 11 December 2026: "use Python random; now start phase 4"
- 11 December 2026: "I22 confirmed"
- 11 December 2026: "start phase 5"
- 11 December 2026: "I23 approved. Now start phase 6"
- 11 December 2026: "I24 confirmed. redraw commited figures and move existing ones to
  archive/old_figures. Remove line from gitignore"
- 11 December 2026: "start phase 7"; then, asked whether to delete `main.ipynb`, `runnb.py`,
  `figures/nbenv.py` and `figures/requirements.txt` and remove the `.ipynb` lines of
  `.gitattributes`: "move notebook to archive"; asked how `CONTRIBUTING.md`'s links to
  `main.ipynb` should read: "Link to the tag (Recommended)"
- 11 December 2026: "I25 confirmed. No splitting needed."
- 11 December 2026: "start phase 8"
- 11 December 2026: "R30: keep as before for now, since changing might need a change to the prose.
  R31: tell matplotlib not to remake the figure every time."
- 11 December 2026: "nothing from Degen et al. shoudl be commited. All botebook text cell citations
  become TS1...n, so renumber all the appendixes. Record the spli as dropped.Record planned test
  files as dropped. Check the uncovered numbers and udate stale estimate. Hold on with 3 and 4."
  (3 and 4: the prose pass and the closing of the record.)
- 11 December 2026, on the decisions the prose pass waits for: "1. the codebase is available at
  <github_link>; 2."from two to six"; 3. point at repot modules; 4. write each as bound; 5. rewrite
  without PyTorch" (1: the footnotes, §9 item 6; 2: `draft2.md` line 549; 3: the code-cell
  anchors, R9; 4: the roundoff residuals, R5; 5: the pseudocode in `tc2_bogacz_construction.md`;
  each recorded in `thesis/draft3.md`)
- 11 December 2026: "terms approved; how do you plan to reword the tc6 line"
- 11 December 2026: "all rewordings approved. Now the prose pass" (the tc6 line, "What exceeds the
  integration bound is theta_u*, not the mass conjunction.", and the three comments of
  `tc4_evaluation.py` in the same terms); then, asked where the paper's changes go: "Edit in place
  (Recommended)": `draft2.md` and `short_version.md` are edited, and `thesis/draft3.md` stays the
  list of changes, each item marked done.
- 11 December 2026: the prose pass made (`c9a70c3` to `e3dd22a` and the commit that records it;
  `thesis/draft3.md` §5 gives each item, what was found, and what is left for the author)
- 11 December 2026: "change printed lines to match. Reproduce the number somewhere." (the two items
  the prose pass left). The reports, the raised messages and one figure title now use TS1–TSD, the
  equations' new numbers, and "this supplement" or "this report": 77 lines of `results/`, the 35
  counted before plus the headings in capitals and the equation numbers. `test_against_baseline`
  gains rule 6 (the new names are put into the baseline's line, then the line is compared as before)
  and rule 7 (a line added after the baseline, by its exact text). The learning probe of
  `tc4_evaluation.md` line 134 is reproduced by Eq. (20) at τ_θ = 20, run on past its halt to 60
  updates; `results/tc4_evaluation.txt` line 77 and `numbers.json` hold it. No other number changed.
- 11 December 2026: "change the comments and docstrings to match too". Done in `src/pcsr/`, `csrc/`,
  `figures/` and `tests/`, with the figure scripts' messages and four printed lines of
  `results/appa_threshold.txt` ("in every other cell", missed before). The places that
  mean the former notebook itself are kept. `test_citations` now refuses the former names in the code.
- 11 December 2026: "rename the function names too." `appendix_b_report`, `appendix_c_report`,
  `appendix_d_report`, `appendix_f_report` and `appendix_f_network` are `ts9_report`, `tsa_report`,
  `tsb_report`, `tsc_report` and `tsc_network`.
- 11 December 2026: "rename the module names, run commandds, and the constants". `tc4`, `tc4b`, `tc5`,
  `tc6`, `appa`, `appb`, `appc`, `appd`, `appf`, `appg` are `ts4` to `ts9` and `tsa` to `tsd`, in the
  modules (`tc4b_strong_lambda.py` is `ts5_strong_lambda.py`), in `python -m pcsr run`, and in what is
  named after a module: `results/*.txt`, the keys of `numbers.json`, `figures/diagnostics/` and the
  files of `docs/` (`tc1` to `tc3` there are `ts1` to `ts3`). The constants in `_F` end in `_TSC`.
  Kept: `results/baseline/`, never regenerated, whose files `test_against_baseline` finds through
  `BASELINE_FILE`; the anchors of `docs/` (`#tc3-7`, `#codeb`), by §5 rule 2; the block labels (F.3);
  and the one-off tools, which write the notebook's names. This plan and its log keep the names of
  their time.
- 11 December 2026: "change the anchors and old names in resukts/baseline". The 97 anchors of `docs/`
  follow the units: `#tc3-7` is `#ts3-7`, `#appb-locality` is `#ts9-locality`, and the code anchors
  `#code1` to `#codeg` are `#ts3-code` to `#tsd-code` (`#toc`, `#references` and `#pseudocode` as they
  were). The files of `results/baseline/` and the names in its manifest are the reports' present ones;
  their contents are byte for byte what the notebook printed, with its own unit names, and
  `tools/extract_notebook.py --check` still finds them identical to the notebook. `BASELINE_FILE` is
  gone from the test.

**Standing rule from the last instruction: no prose is edited during the refactoring.** `docs/`,
`thesis/draft2.md` and `thesis/short_version.md` stay as they are. Every prose change a phase
makes necessary goes into `thesis/draft3.md` (§4 there, per phase), and the prose is redone in
one pass after phase 8. This replaces §5 rule 3 (the header lines), §5.1's citation rewrite and
§9 items 1, 3 and 6 as phase-7 work: they are listed in `draft3.md` instead. Phase 7 keeps the PDF
build, the deletion of the notebook (after the author's word) and the rewrite of
`agent/agent.md`. The repository documents (`README.md`, `figures/README.md`, `CONTRIBUTING.md`)
are updated in phase 7, as the author decided on 10 December 2026 (`draft3.md` §3).

Checkpoint: `bd5f0e8` (the plan's commit; the tree was clean except the untracked
`pc_scalarResolution.zip`). The notebook's blob there is `b05ae3e`, the same as at `efbd587`, so the
profile and the baseline describe the same notebook.

- [x] P0 (10 December 2026): tag, baseline, docs, comparison test. Acceptance: the extracted text is
  byte-identical and word-identical to the cells, and the word counts equal §5's table; the
  comparison rule's own tests pass. Commits `2720ee6` (baseline), `4365115` (docs), `d9b1db9`
  (test); this record in the commit that follows them. Process below.
- [x] P1 (10 December 2026): the code moved to `src/pcsr/` on PyTorch; `python -m pcsr run`.
  Acceptance: `test_against_baseline` passes, 17/17; 8 of the 10 reports are byte-identical to the
  baseline, and the other two differ only in their 10 wall-clock lines; the 8 plots are
  pixel-identical; tc4b also passes when run alone. Commits `e3d6fd4` (move), `63ea2fe` (runner), `e71bbda` (results); this record
  in the commit that follows them. Process below.
- [x] P2 (10 December 2026): PyTorch replaced by NumPy throughout; Appendix D's Newton step takes
  the analytic Hessian. Acceptance: `test_against_baseline` passes, 24/24, under the rule as
  amended by I19 (§6); `tests/test_hessian.py` passes, 2/2; every step count is identical except
  two, which move by one step for a traced reason (process step 5); 6 of the 8 plots are
  pixel-identical, and the other two differ only where a zero's sign changed. The package imports
  and runs with PyTorch blocked. This record and the code are in one commit. Process below.
- [x] P3 (10 December 2026): the C `settle` (`csrc/`), its specification `reference.py`, and
  `infer` calling it; history off by default (I20); a `Makefile`. Acceptance:
  `test_core_equivalence` passes, 6/6, C and reference.py bit for bit on 76 configurations;
  `test_against_baseline` passes, 25/25, with two sites added on the author's word (process
  step 7); every step count is identical to phase 2's except appg line 42, which returns to the
  baseline's; the 8 plots are pixel-identical to the notebook's; `run all --plots` takes 46 s.
  I21 confirmed by the author, 11 December 2026. This record and the code are in one commit.
  Process below.
- [x] P4 (11 December 2026): the C `nearest_unimodal` (`csrc/unimodal.c`), its specification
  moved unchanged into `reference.py`, and Appendix F's fits batched by class (I22); the draws
  stay with Python's `random`, seed 500 (§9 item 4). Acceptance: Appendix F's text is
  byte-identical to phase 3's, so every p-value is unchanged; `test_unimodal` passes, 5/5,
  C and reference.py bit for bit; `test_appf_fits` passes, 6/6, the batch and `profile_of` bit
  for bit; `test_against_baseline` passes, 25/25, with the same counts as in phase 3;
  Appendix F takes 4 s (19 s at phase 3's head, run the same way), and `run all --plots` takes
  31.5 s. This record and
  the code are in one commit. I22 confirmed by the author, 11 December 2026. Process
  below.
- [x] P5 (11 December 2026), except the cache: `pcsr.numbers` and `results/numbers.json`, which
  holds the values of the five reports the paper quotes from; `tests/test_paper_numbers.py`, 247
  quotations (50 in `short_version.md`, every number there that a report computes; 197 in
  `draft2.md`) and one slow test. No cache (R21, decision I23, confirmed by the author
  11 December 2026). Acceptance: every
  report's text is identical to phase 4's except the wall-clock lines; `make test` passes,
  292/292, the slow test included; `test_against_baseline` passes with the same counts as in
  phase 4; `numbers.json` is byte-identical under `PCSR_PURE=1`. The plan's "a second `run all`
  uses the cache" does not apply under I23. Coverage still to do in `draft2.md`: R22. Process
  below.
- [x] P6 (11 December 2026): the notebook's eight plots in `pcsr.plots`, returned by their
  reports and saved by the runner; the paper's figures import `pcsr` (no `nbenv`, no torch, no
  plane cache) and read the located fits from `numbers.json`; Appendix F's data found from the
  package; `make figures`; `tests/test_figures.py`. Decision I24, confirmed by the author 11 December
  2026. Acceptance:
  `make_figures.py --verbose` prints the same values as the notebook-based figures; every value
  the twelve figures draw agrees with theirs to within 1.6e-13 relative (apart from one value
  at a zero crossing, 2e-17, off by 1.1e-16), and eleven of the twelve PNGs are pixel-identical
  to theirs drawn today, Fig. 6 differing in 68 pixels by at most 2 of 255 (corrected 11
  December; step 4); the eight diagnostic PNGs are byte-identical to phase 5's; every report's text
  is identical to phase 5's except the wall-clock lines; `make test` passes, 304/304; `test_against_baseline` has
  the same counts as in phase 5. `figures/out/` redrawn on the author's word, the old files in
  `archive/old_figures/` (R23, step 7). Process below.
- [x] P7 (11 December 2026): the technical supplement built from `docs/` (`build_tex.py --doc
  supplement`, `make supplement`, `technical_supplement.pdf`, 90 pages); `tests/test_citations.py`
  and `tools/prose_numbers.py`; the notebook and its three helper files moved to `archive/` on the
  author's word (R25); `README.md`, `figures/README.md`, `CONTRIBUTING.md`'s two links and
  `data/xiang_2022/` rewritten for the package; `agent/agent.md` rewritten (git-ignored; its
  checkpoint in `archive/backups/`). Decision I25, confirmed by the author 11 December 2026. Not done, by the standing rule: the
  citation rewrite (§5.1) and the footnotes (§9 items 1, 6), listed in `draft3.md`. Acceptance:
  every one of the paper's 184 citations resolves to an anchor in `docs/` (317 anchors, 23
  equations); `make test` 308 passed; `test_against_baseline` with phase 6's counts;
  `tools/extract_notebook.py --check` identical. Commits `605f08a` (supplement, and the removal of
  the four moved files from the index, R29), `8ef9838` (checks), and the commit that records this.
  Process below.
- [x] P8 (11 December 2026): the runtime measured on the C core and the timing passages read
  against it. `make results` 31.3–32.0 s over three runs on an Apple M2 Max, of which Code Cell
  2b's report about 15 s; `PCSR_PURE=1` 359.6 s, about 6 minutes (the fallback, identical results); `make figures` 4.7 s. The README states the
  measured time. Two passages of `docs/` no longer hold and a third quotes 5.0 hours for what is now
  about 360 s; all listed in `draft3.md` §4, none edited (the standing rule). Acceptance: the
  README states the measured time; the timed runs change only wall-clock lines (`results/`) and
  PDF creation dates (`figures/out/`); `make test` and `test_against_baseline` as in phase 7.
  Process below.

Findings (from the inspection of 10 December 2026):

- R1. The plan's figures check against `efbd587`: 27 cells (16 text, 11 code), 168 `torch.` calls,
  one autograd Hessian, 8 inline plots, one `random.Random(500)`, 128 *nbtc*/*nbax* citations
  (99 in `draft2.md`, 29 in `short_version.md`). *Corrected 10 December 2026: 99 and 29 are the
  lines that cite; the citations number 150 and 34 (`grep -o`), the files unchanged since
  `3551fa9`.*
- R2. `record_history` occurs 12 times in the code cells. The five call sites that read the history
  (§9 item 5) are to be listed by name before the default is changed. *Listed 10 December 2026,
  in `src/pcsr` at `3219118`: the history is read five times, by four `infer` calls.
  `check_specification` (tc4 line 199) is read at line 224 (the F trace) and line 292 (the
  derivative trace); the floor measurement (tc4 lines 1503–1504) at line 1505, and it already
  passes `record_history=True`; `complexity_report`'s step-count table (appg line 133) at line 137,
  and its n ladder (appg line 165) at line 168. So three calls rely on the default and must pass
  `True` when it changes: tc4 199, appg 133, appg 165. Every other `infer` call passes `False`
  already, `learn_theta_u` included (network.py line 832).*
- R3. Both paper files name `main.ipynb` in two footnotes each (§9 item 6).
- R4. The plan named itself `codebase_refactoring.md`; the file is `refactoring.md`. Fixed in §7.

Findings (from phase 0, 10 December 2026):

- R5. **The baseline prints 109 roundoff-level numbers** (exponent e-11 or below), for example
  "Eq. (23) holds to 1.8e-15" and Appendix G's residuals against Eq. (G1). Under §6's rule each
  one fails if any printed digit changes, and a change of summation order (phase 2, NumPy) is likely
  to change many of them. The test labels such a failure `[roundoff]` (both values below 1e-10) but still fails it. Before phase 2 the author
  decides whether roundoff residuals get their own rule, for example "both below 1e-10, or both
  below the same stated bound": this belongs with §9 item 2. *10 December 2026: the author confirmed
  I16, whose choice (iii) keeps such a change a failure. Until the author sets a separate rule, each
  `[roundoff]` failure in phase 2 is reported to the author under §10.4.*
  *Analysis, 10 December 2026, at the author's request. The 109 numbers are of four kinds:*
  - *80 roundoff residuals: numbers that measure a quantity which is exactly zero in exact
    arithmetic (two computations of one quantity, the defect of an identity, a derivative at a
    stationary point). Examples: "Eq. (23) holds to 1.8e-15", "B^T W B = I to 2.2e-16",
    appg's 45 spectrum gaps, "|dF~/dtheta_u| = 5.5e-16";*
  - *18 tiny model quantities, which are not residuals: the leak masses of tc4b (1.7e-177 …
    2.65e-139, 16 numbers), tc4's leak at Λ = 64 (5.03e-20), and appa's last row (−3.855e-11).
    They are computed to full relative precision, so a change in them would mean something;*
  - *3 measurements of the roundoff floor (tc4b, "4.547e-13" per unit of λ_max(H)), together with
    the floors themselves (1.348e-09, 1.234e-09, 5.483e-10), which are above 1e-10 and so outside
    the 109. They depend on the arithmetic, and `DERIVATIVE_TOLERANCE_PER_RATE`'s margin
    (12.1 floors) is read from them;*
  - *8 constants and stated bounds that cannot change (5.500e-12 three times, "better than
    1e-13" three times, "1e-74", "< 1e-12").*
  *`docs/` quotes 37 numbers between 10^-12 and 10^-18 (as $3.6\times10^{-15}$ and the like), and
  neither `draft2.md` nor `short_version.md` quotes any. The suggestion to the author is in the reply
  of 10 December 2026, and nothing has been applied.*
  *Resolved 10 December 2026, decision I18 (the author approved the proposal): the name is
  **roundoff residual**. `tests/test_against_baseline.py` lists 43 sites and 93 cells, which are the 80
  residuals and 13 exact zeros printed in the same columns. A listed residual may change if both
  values are below 1e-10, and each change is listed. Everything else stays under I16. Each site
  applies only at its listed lines: appc line 32 has line 31's words but a real value (3.7e+00),
  which a site keyed to the words alone would have covered. The quoted values in `docs/` are not
  edited (the standing rule above); they are item 2.5 of `thesis/draft3.md`.* Count by file: tc4b 31,
  appg 21, tc5 17, appd 14, appc 10, appf 6, tc4 5, appa 2, appb 2, tc6 1.
- R6. **The 96 links of the table of contents now cross files.** All 96 are in `docs/README.md`
  (the ToC cell). They have the form `](#tc3-7)`; each id exists, but in another file, so on GitHub
  none of them leads anywhere. No other text cell links to an anchor. The fix is mechanical
  (`](#id)` → `](file.md#id)`), but it changes bytes, so `tools/extract_notebook.py --check` would
  have to apply the same rewrite before comparing. Proposed as a separate commit after the
  author's word, together with §5 rule 3's header line. *Approved and done 10 December 2026
  (`150b0a9`): the rewrite is part of the extraction, and `--check` also undoes it and compares
  each file with its cells byte for byte. All 96 links were rewritten, none was left in the old
  form, and every target exists. §5 rule 3's header line is still to come.*
- R7. **Block F.16 ran with a connection in the baseline.** `appf_xiang.txt` holds its numbers
  (90 items, the give-a-number and four-step summaries). So §9 item 7 no longer affects the
  baseline: it affects only how the comparison runs offline. The test compares F.16 by default and
  masks it only with `PCSR_MASK_F16=1`, listing the masked lines. The strict default was confirmed
  with I16 (10 December 2026). Item 7's reading of decision B18 is still to be confirmed.
  **Resolved:** confirmed by the author, 11 December 2026 (§9 item 7).
- R8. **pytest is not installed in `.venv`.** The test file therefore also runs as a script
  (`python tests/test_against_baseline.py [-v]`), with the same tests and a skip for reports that
  do not exist yet. pytest is to be installed with the package's dependencies in phase 1, not before.
- R9. **The code-cell anchors sit at the end of the text cells.** `<a id="code1">` … `<a id="codeg">`
  close Text cell 3 … Appendix G, so in `docs/` they mark the end of each file rather than any code.
  They are kept (§5 rule 2); what they should point to once the code is in `src/pcsr/` is for phase 7.

#### P0 process (10 December 2026)

1. **State checked.** `git status`: clean except the untracked zip, which was left alone. The
   notebook was unchanged from `efbd587` to `bd5f0e8` (`git diff --stat` touched only `.gitignore`
   and this file). The cell map was read from the stored notebook: 27 cells, 16 markdown and 11 code,
   with no attachments in any markdown cell and no error or stderr output. Code cell 1 prints nothing,
   and the other 10 code cells hold 8 PNG plots between them (2 in Code cell 2, 3 in 2b, 3 in Code cell 4).
2. **Tag.** `notebook-final` is an annotated tag on `efbd587`, not on `bd5f0e8`, because every
   reference in this plan (profile, baseline, §6) is to `efbd587`, and the two commits hold the same
   notebook. The tag is local; pushing it waits for the author (§10.2 item 3).
3. **Extraction tool.** `tools/extract_notebook.py` reads `main.ipynb` from git at a revision
   (default `efbd587`), never from the working file. Before writing anything it checks that the cell
   map still holds: the cell count, each cell's type, the string each cell starts with, and that
   every cell is mapped exactly once. A shifted cell therefore stops the extraction instead of
   landing in the wrong file. The rules:
   - each `docs/` file is the cell's source plus one final newline. Text cell 2 and the
     pseudocode cell are joined by one blank line (§5's table puts them in one file). No cell
     source ends in a newline; the tool asserts it, so the joining rule is exact;
   - each `results/baseline/<name>.txt` is the cell's stdout streams concatenated, byte for byte;
   - each plot is decoded to `results/baseline/<name>_plot<k>.png`;
   - `manifest.json` records the commit and blob, each file's sha256 and line count, and for each
     plot the line of text it followed, so the interleaving is not lost.
4. **Checks of the extraction.** `--check` redoes the extraction in memory and compares every file
   byte for byte, and each `docs/` file word for word with its cells (the plan's own criterion).
   Result: 34 files (15 docs, 19 baseline) identical. Word counts per file equal §5's table, row by
   row (47,251 in all). Tested in the failing direction too: a one-word edit to `appb_gain.md` and a
   one-byte append to `appg_complexity.txt` were each reported, with exit status 1, and then
   regenerated.
5. **Comparison test, written before any result exists** (§10.3). `tests/test_against_baseline.py`
   states the rule in its docstring. Choices made in writing it, which §6 left open (recorded as
   `agent/decisions.md` I16; confirmed by the author on 10 December 2026):
   - *wall clock*: masked only in lines whose first text is `cost:`, and only the numbers followed by
     a unit of time (s, h, ms, min, us/step, microseconds). The step counts in those lines (for
     example "574120 Euler steps") are still compared, because §6 requires them identical. These
     are the 10 `cost:` lines of the baseline: 6 in tc4b (3 measured, 3 derived from the measured
     cost per step, "about 5.8 h"), 4 in appg;
   - *10th digit*: two numbers agree if |a − b| ≤ 0.5 × 10^(e − 9), with e the decimal exponent of
     the larger. Such a pair is listed for review and passes, and so is the same value printed
     differently (−0.0 against 0.0). Every other changed number fails, as does any change in the
     text between numbers, or in the line count;
   - *signs*: a sign belongs to a number unless it follows a letter, a digit or a closing bracket,
     so "Eqs. (18)-(19)" is text and "shift -0.5217" a signed number;
   - *roundoff* (R5) and *F.16* (R7) as above.
   Results: 7 tests of the rule pass, on the baseline's own lines; the 10 report tests skip, since
   `results/` has no reports yet. End to end, on a copy of `tc4b_strong_lambda.txt` put in
   `results/` and then deleted: with changed wall-clock values it passes (6 lines masked), and
   with θ_u\* changed in its 8th digit it fails at each of the 5 lines that print it.
6. **Commits.** Three, staged by explicit path: baseline with its tool first, then docs, then the
   test, so the baseline's commit contains nothing that could have been tuned to it.
7. **Not done in P0, deliberately**: no link rewrite (R6); no header line in the docs files (§5
   rule 3: a separate commit); no `.gitignore` entry for `results/cache/` (phase 5, needs the
   author's approval); nothing pushed, the tag included.

Findings (from phase 1, 10 December 2026):

- R10. **From phase 1 on, the code exists twice.** `main.ipynb` is frozen at `notebook-final`
  until phase 7 deletes it; every change to the code goes to `src/pcsr/` only. Two things still
  read the notebook: `figures/nbenv.py` (until phase 6) and `agent/agent.md`'s procedures (until
  phase 7, §10.1).
- R11. **The package runs from `PYTHONPATH=src`, not from an installed copy.** `pip install -e .`
  would write `src/pcsr.egg-info/`, which `.gitignore` does not cover, and a change to
  `.gitignore` needs the author's approval. Until then the command is
  `PYTHONPATH=src python -m pcsr run …`, and pytest finds the package through
  `pythonpath = ["src"]` in `pyproject.toml`. Question for the author: add `*.egg-info/` to
  `.gitignore`, or keep `PYTHONPATH`? *Decided 10 December 2026: `.gitignore` gains `*.egg-info/`,
  and the package is installed editable in `.venv` (`pip install --no-build-isolation --no-deps
  -e .`, offline). The command is now `python -m pcsr run …`, from any folder except for appf
  (R12). This setuptools (82.0.0) wrote no `egg-info` folder into the tree, so the line is a
  safeguard for other setups. Checked: `pcsr` imports from outside the repository, and
  `run appb appd` without `PYTHONPATH` is byte-identical to the baseline.*
- R12. **Data paths are still relative to the working directory.** Appendix F reads
  `data/xiang_2022/…` as `os.path.join("data", …)`, so `python -m pcsr run appf` must be run from
  the repository root. §4's resolution from the package is a code change, not a move: it is left
  for the commit that creates `pcsr/data/xiang.py`.
- R13. **Phase 1 split code cell 1 by topic, and kept every other cell whole.** §7's `criteria.py`,
  `plots.py`, `data/xiang.py` and `data/degen.py` do not exist yet. The later reports import what
  they used from earlier report modules, chiefly from `reports/tc4_evaluation.py`, which provides
  10 names to seven later modules. Splitting these out moves code between modules, so it gets its own
  commits, each checked against the baseline. **Resolved: the split is dropped** (the author, 11
  December 2026). `plots.py` was made in phase 6; `criteria.py`, `data/xiang.py` and
  `data/degen.py` are not made. The reports keep importing the shared names from
  `reports/tc4_evaluation.py`, and Appendix F finds its data through `DATA_ROOT` in
  `reports/appf_xiang.py` (R12's problem, solved there in phase 6).
- R14. **`run`'s `global` lines are long** (32 names in `tc4b_strong_lambda`). They are the move's
  mechanical guarantee that each statement binds what it bound in the notebook. Most of the names
  are loop variables of the plotting code, and only `evaluation_network` is read by a function
  (Appendix F's). They are shortened when the plotting moves to `pcsr.plots` (phase 6).
- R15. **Runtime, unprofiled, on this machine: about 870 s for `run all --plots`** (tc4 141 s,
  tc4b 656 s, appf 30 s, appg 36 s, the rest under 5 s each), against the README's 965 s for the
  notebook. The difference is not claimed as a gain; §8 phase 8 measures it.
- R16. **pytest prints one deprecation warning**, from the anyio plugin installed in `.venv`, not
  from these tests.

#### P1 process (10 December 2026)

1. **Couplings found by analysis, not by reading.** `symtable` over each cell gives the names it
   reads but does not bind. Besides functions and constants, three objects crossed cells:
   `evaluation_network` (built in code cell 2, read by every later cell, and, as a global, by
   Appendix F's `appendix_f_network` and `appendix_f_report`), `prior_rows` (2 → 2b) and
   `sweep_grids` (4 → C). No cell changes a network after building it (no attribute is assigned
   outside code cell 1). All use of the global random state is inside `check_specification`, which
   seeds it first, and no module prints when it is imported. A report can therefore run alone.
2. **The move is a script**, `tools/move_cells.py`, run on `main.ipynb` at `efbd587`:
   - code cell 1 is split at its own numbered sections: §§1–2 → `grid.py`, §3 → `priors.py`, and §4
     with the header and the stopping tolerance → `network.py`. `network.default_network()` is
     added; it returns `LexicalPredictiveCodingNetwork()`, the expression code cell 2 used;
   - every other cell becomes `reports/<name>.py`, whole. Its driver statements (the calls that
     ran the reports, listed by line in the script and asserted to be neither definitions nor
     imports) move, in order and with the comment lines directly above them, into
     `run(network, …)` at the end of the module;
   - additions only: imports for the names that crossed cells; a `global` line in `run` for every
     name a driver binds; `evaluation_network = network` in place of code cell 2's
     `evaluation_network = LexicalPredictiveCodingNetwork()`; keyword arguments `base_prior_rows`
     (tc4b) and `lambda_alpha_grids` (appc); and `return` of `prior_rows` (tc4) and
     `sweep_grids` (tc6).
   No driver contains a triple-quoted string, so indenting it into `run` changes no printed text.
3. **The move is checked by AST.** `--check` regenerates and compares the files, then compares
   each module's own statements and each `run`'s moved statements with the cell's, in order, by
   `ast.dump`, once the additions are set aside; every comment line of a cell must appear in its
   module. Result: 14 modules, "the move changes no statement". Tested in the failing direction:
   one edited argument in `appb_gain.run` was reported, with exit status 1, and regenerated.
4. **Runner.** `python -m pcsr run [all | tc4 … appg] [--plots]` builds one network, runs the
   reports in the notebook's order, and tees each report's stdout into `results/<name>.txt`.
   When tc4b or appc runs without its producer, the passed object is recomputed by the same call,
   `base_prior_sweep(network)` or `lambda_alpha_sweep(network)`, with its printing discarded.
   `pyplot.show` is replaced: with `--plots` it saves the open figures to
   `figures/diagnostics/<name>_plot<k>.png`, and otherwise it closes them. This replacement lasts
   until `pcsr.plots` (phase 6).
5. **Acceptance.** `PYTHONPATH=src python -m pcsr run all --plots`, from the repository root, with
   a network connection (block F.16 ran):
   - `tests/test_against_baseline.py`: 17 passed, under pytest 9.2.0 and as a script;
   - byte-identical to `results/baseline/`: tc4, tc5, tc6, appa, appb, appc, appd, appf. tc4b and
     appg differ in their `cost:` lines only (6 and 4 lines, all wall clock), with every step count
     identical;
   - the 8 plots are pixel-identical to the notebook's (PIL, `ImageChops.difference`). The PNGs
     stay untracked in `figures/diagnostics/` until phase 6;
   - the six fast reports, run alone (`run tc5 tc6 appa appb appc appd`), are byte-identical,
     including appc with `sweep_grids` recomputed. tc4b alone, with `prior_rows` recomputed: see
     step 7.
6. **Commits.** The move and its script (`e3d6fd4`); the runner and `pyproject.toml` (`63ea2fe`);
   the results (`e71bbda`). After the full run, one line of the runner's log message changed
   (a path outside the repository can be printed), which affects stderr only.
7. **tc4b alone.** `run tc4b`, written to a scratch folder so the committed results stay as they
   are: `prior_rows` was recomputed with its printing discarded, and the comparison with the
   baseline gives 0 failures, 0 numbers for review, and 6 masked wall-clock lines (657 s). So
   every report that reads another's object gives the baseline's text both in `run all` and alone.
8. **Decisions.** The choices of steps 2 and 4 are `agent/decisions.md` I17, `agent, pending user
   confirmation`. Questions for the author: R11 (`.gitignore` or `PYTHONPATH`), and I17. *Both
   answered 10 December 2026: I17 confirmed; R11 as recorded there.*

#### P2 process (10 December 2026)

1. **The conversion is a script, then hand edits.** A one-off rewriter (not kept in the
   repository) turned the 167 `torch.*` calls and the tensor methods into NumPy, by rule:
   `torch.mv(A, x)` → `A @ (x)`, `x.abs()` → `np.abs(x)`, `.clone()` → `.copy()`, `.to(dtype)` →
   `.astype(dtype)`, `dim=` → `axis=`, and so on. `device` and `@torch.no_grad()` were removed.
   Sites with their own meaning were edited by hand:
   - **the grid.** `np.linspace` differs from `torch.linspace` by up to 1.8e-15 at K = 101, Z = 6.
     `grid._nodes` builds PyTorch's nodes, each rounded once from the nearer end (−Z + k h below the
     middle, Z − (K − 1 − k) h from it on), and is bit-identical to `torch.linspace` on all 54 grids
     tried (K from 3 to 3201, Z from 5 to 10);
   - **`softplus`** (`priors.py`) keeps PyTorch's convention of returning x itself above x = 20;
     `logistic` is 1 / (1 + e^{−x}). Both differ from PyTorch's by one ulp at a few nodes (exp's
     own last bit), which is what §9 item 2 expected;
   - **`topk`, `nonzero`, `sigmoid` of a scalar** became `np.sort(...)[::-1][:2]`,
     `np.flatnonzero`, `logistic(x)`;
   - **the random draws**: `np.random.default_rng(seed)` for `torch.manual_seed` (tc4's
     specification checks) and for `torch.Generator().manual_seed(0)` (appg). Python's `random` in
     Appendix F §11 is untouched (§9 item 4).
   Three faults were found by running, and fixed: the rewrite of `torch.mv(B.T, w * f)` lost the
   parentheses (`B.T @ w * f`), `eigvalsh(...).clamp(min=0)` was missed, and `float()` of a
   one-element array, which NumPy 2 refuses (tc6). After the fixes a scan of every method name the
   package calls against `np.ndarray`'s found nothing else missing.
2. **Appendix D without autograd.** `settle_by_newton` takes its Hessian as −D H D, with H
   Appendix G's `state_hessian` and D = diag(√w, 1). It takes its gradient from central differences
   of F at unit step, exact for a quadratic up to roundoff, so the solver still does not use the
   messages whose closed forms it is checked against. `tests/test_hessian.py` checks the Hessian
   against F's second differences, and the Newton maximizer against the closed forms, for the
   three classes the solver is used on, at unit and at general variances. It fails on a wrong
   θ_u and on a missing √w. The residuals of Appendix D's Newton lines grow from about 1e-15 to
   about 1e-13 (line 2: 7.1e-15 → 3.1e-13), because the gradient now carries the roundoff of F's
   value; all stay far below I18's bound.
3. **`pyproject.toml`** no longer lists torch. Every run below imported the package with
   `sys.modules["torch"] = None`, so any import of PyTorch would have failed.
4. **The first comparison stopped under §10.4** (one step count, digits beyond the 10th, a count),
   and each case was traced before anything was proposed:
   - **step counts**, tc4 line 26 (138390 → 138389) and appg line 42 (18592 → 18591). The two
     implementations were run side by side (the P1 package from `git archive HEAD`). Their traces
     of the largest derivative agree to 2.6e-3 and 1.3e-3. Near the fixed point that derivative
     moves in quanta of about that size (1.15e-11 at tc4's tolerance 4.46e-9, where it holds at
     exactly 4.469995753e-9 for 16 steps), and a one-ulp difference in the basis or in θ_u*
     moves the step on which it first falls below the tolerance by one. tc4 line 10 (the rates'
     relative spread, 7.7e-07 → 7.8e-07) and appg line 42's decay (1.0019 → 1.0018) are fitted
     on the same traces;
   - **the random draws**, tc4 line 9 (−2.262e-01 → −2.324e-01): fed PyTorch's draws, the NumPy
     code prints the baseline's value exactly. Line 11 (5.47e-08 → 5.41e-06; 1.10e-06 with
     PyTorch's draws) is a central difference of the quadratic F at step 1e-6, so it is roundoff as
     well as draws;
   - **a flat maximum**, appf line 80 (Λ = 38.61 → 39.61). R² differs by less than 1e-16 over
     Λ in [36, 128] in both implementations, since e^{−Λ} is below 1e-13 there; the line below it
     already reads "Lambda: flat over the searched range", and R² is unchanged;
   - **a tie**, tc6 line 36 (59 → 60): in the cell (α, Λ) = (10, 3) the shift is zero, so
     |tempering| and |utility| are equal (2.35e-12), and roundoff decides which is larger;
   - **the comparison's own rule**: appf line 20 prints an exact zero (the partition defect, now
     3.6e-15) that R5 had not listed, and tc4b line 76 and appf lines 182–186 differ only in the
     padding of a right-aligned column whose number gained a minus sign.
   The author approved a rule for all of these: decision I19, `realigned` and `UNSTABLE` in the
   test, with tests of the rule in both directions. appf line 20 joined `RESIDUALS` (94 cells).
5. **Acceptance**, from one `run all --plots` of the final code (354 s; tc4b 258 s, against 657 s
   on PyTorch run alone in phase 1):
   - `tests/test_against_baseline.py`: 24 passed, as a script and under pytest (26 with
     `test_hessian.py`). appa is byte-identical. The rest: 61 residuals changed, every one below
     1e-10; 8 unstable values (the cases of step 4); 6 realigned lines; 5 signed zeros for review;
     the 10 wall-clock lines masked;
   - every step count printed is identical except the two of step 4;
   - plots: 6 of 8 pixel-identical. tc4b plot 1 differs in a panel title, "shift +0.0000" →
     "shift -0.0000", the signed zero listed for review at line 76. tc6 plot 3 differs by one
     colour level (246 against 247) in 19,335 pixels: 50 shift cells and 6 differential cells, each
     at most 4.4e-16 in magnitude, changed sign, and the diverging map's neutral midpoint colours the two signs one
     level apart;
   - `tools/extract_notebook.py --check`: identical. `tools/move_cells.py --check` now fails on
     the modules phase 2 edited, as it must: it checks phase 1's move, which `e3d6fd4` records.
6. **Prose.** Nothing in `docs/` or the paper was edited. `thesis/draft3.md` §4 lists the quoted
   values phase 2 changes: none of the non-residual numbers of step 4 is quoted, and up to 28 of the 37
   residual quotations sit on lines whose value changed (some match more than one printed line;
   `draft3.md` gives the candidates). Appendix D's prose says only "the same
   Newton step", which stays true (`draft3.md` §2 item 7).
7. **Decisions.** I19 (the rule, the author's). The agent's choices in steps 1–2 (PyTorch's grid
   nodes kept bit for bit; softplus's threshold; NumPy's generator; the Hessian from
   `state_hessian` with the gradient from differences of F) are recorded here and in the code's
   docstrings; none changes a model quantity.

Findings (from phase 3, 10 December 2026):

- R17. **On this machine, nothing links with the default SDK.** The Command Line Tools are
  26.6, and their linker (ld-1267) cannot read the `.tbd` files of the default SDK,
  `MacOSX27.0.sdk` ("unknown architecture arm64e.x1"); a two-line C program fails the same way. With
  `SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk` it links. This is the
  machine's toolchain, not the package. The install command here is
  `SDKROOT=…/MacOSX26.5.sdk pip install --no-build-isolation --no-deps -e .`; the README of phase 7
  should say what to do when the build fails, and that `PCSR_PURE=1` runs without a compiler.
  *Traced further, 10 December 2026: `xcrun` picks the newest SDK on disk, and
  `MacOSX27.0.sdk` (installed 30 August, with no matching tools) is newer than the tools; the
  `MacOSX.sdk` link itself points at 26.5. Software Update offers no newer Command Line Tools for
  macOS 26.6.2. The remedy is the author's to run (it needs an administrator password): reinstall
  the tools, `sudo rm -rf /Library/Developer/CommandLineTools` then `xcode-select --install`; or,
  without reinstalling, keep passing the SDK (`make build SDKROOT=…/MacOSX26.5.sdk`).*
  *Checked 11 December 2026, after the author's report that the tools were updated: the tools
  are unchanged (`CLTools_Executables` 26.6.0.0.1781586589), `MacOSX26.5.sdk` is gone (the SDKs
  folder changed on 10 December at 23:56, so `MacOSX.sdk` and `MacOSX26.sdk` now point at
  nothing), and `MacOSX27.0.sdk` is still there. The default build still fails, and the 26.5
  workaround with it. `MacOSX15.4.sdk` links: built with `make build
  SDKROOT=…/MacOSX15.4.sdk`, `make results` prints the committed text except the wall-clock
  lines, and `make test` passes, 33/33.*
  *Resolved 11 December 2026: the author removed the tools and reinstalled them
  (`xcode-select --install`). The reinstalled tools are still 26.6.0.0.1781586589, now with SDKs
  15.4 and 26.5 only (`MacOSX27.0.sdk` is gone), and `xcrun` picks `MacOSX.sdk` → 26.5. After
  `make clean`, `make build` links with no `SDKROOT`; `make results` prints the committed text
  except the wall-clock lines; `make test` passes, 33/33. The Makefile keeps its note on
  `SDKROOT` for a machine where the default SDK does not link.*
- R18. **The build leaves `src/pcsr/_core.abi3.so` in the tree, and `.gitignore` does not cover
  it.** An editable install puts the compiled module beside the sources. Built by hand
  (`python src/pcsr/_build_core.py`), it also leaves `_core.c` and `_core.o` there. A change to
  `.gitignore` needs the author's approval; proposed: `*.so`, `*.o`, `src/pcsr/_core.c`. Until then
  the file stays untracked and is never staged.
  *Decided by the author, 10 December 2026: the three lines are added, and a `Makefile` gets a
  `clean` target. Done: the `Makefile` has §7's targets that exist so far, `build` (the editable
  install), `test`, `results` and `clean` (`figures` and `supplement` come with phases 6 and 7);
  `clean` removes the compiled module, cffi's generated files, `build/`, the egg-info,
  `.pytest_cache` and the `__pycache__` folders under `src/`, `tests/` and `tools/`, and
  nothing under `results/` or `figures/`. Testing it showed that the hand build above never
  worked: cffi compiles from inside `src/`, where the relative source paths do not resolve (it
  left an empty `src/csrc/` and a `_core.c`, both removed). The hand build is gone from
  `_build_core.py`; `make build` is the one route.*

#### P3 process (10 December 2026)

1. **The orders of phase 2's sums, measured.** NumPy here calls Accelerate. On random inputs, at K
   from 21 to 3201 and m = 1, 2, 3: `B @ phi_u` equals a left-to-right, unfused sum over the m
   directions, every time; `np.sum` equals NumPy's pairwise summation (8 partial sums, blocks of
   128), every time; `B.T @ x` equals a left-to-right fused multiply-add at m = 2, but not at m = 1,
   nor at m = 3 with K = 3201. The last one cannot be written in NumPy, nor relied on elsewhere,
   so both products got a stated order: left to right, unfused (decision I21 item 1). `np.sum`'s
   order is copied into C for the history's F only.
2. **The code.** `csrc/pcsr_core.h` and `csrc/settle.c` (C99, libm only, no allocation; state carried
   across calls, so the history can be taken in chunks); `src/pcsr/reference.py`, the specification;
   `src/pcsr/core.py`, which runs the C code, or reference.py under `PCSR_PURE=1` or when the
   extension is not built; `src/pcsr/_build_core.py` and `setup.py` (cffi, `-ffp-contract=off`,
   no fast-math); cffi in `pyproject.toml`. `infer` keeps every guard and choice of constant and
   calls `core.settle`. Around it: the history is three arrays and the five readers take
   `.tolist()`; `record_history=False` is the default and tc4 199, appg 133 and appg 165 pass `True`
   (I20); `infer` refuses a subclass that overrides Eqs. (9)–(11); `free_energy_normalizer` is
   split out of `free_energy`, same expression. The finiteness check every 1,000 steps is §3.1
   item 4 (I21 item 2).
3. **The build.** The extension compiles and links with the 26.5 SDK (R17); its module is left
   untracked (R18).
4. **Equivalence** (`tests/test_core_equivalence.py`, 6 tests, 12 s). 76 configurations: every
   base world prior at Λ = 8 and at Λ = 512, at θ_u*, 0 and 3, under the three utterances, plus
   (K, m) = (21, 1), (101, 1), (101, 3), (401, 2); runs capped at 20,000 steps, so 52 converge and
   24 reach the cap. C and reference.py agree **bit for bit** on `converged`, the step count, every
   state, every error unit and the history (F to 1e-12 relative, the rest exactly). Also: the fixed
   point against Eqs. (15)–(16) (§6's second row), the history across chunk joins, the cap at 1, 2,
   999, 1000 and 1001 steps, a blow-up (both raise the old message), and `PCSR_PURE=1`. In the
   failing direction: with phase 2's BLAS projection put back into reference.py, 51 of the 76
   configurations differ, the first by 1.8e-15.
5. **Against phase 2, on the default network.** Step counts identical (138398, 138389, 138398);
   states within 3.6e-15. One `infer` takes 0.13 s in C, 3.2 s in reference.py.
6. **Acceptance run** (`run all --plots`, PyTorch blocked): **45.6 s**, against 354 s in phase 2.
   - The plots: **8 of 8 pixel-identical to the notebook's**, the two that differed in phase 2
     included.
   - `tests/test_against_baseline.py`: 8 of 10 reports pass. Against phase 2's results, besides
     wall clock, three lines changed: appg line 42 is back at the baseline's values (18592 steps,
     decay 1.0019), and two lines fail, which stopped the phase under §10.4. Both were traced by
     running phase 2's package (`git archive HEAD`) and this one side by side:
     - **tc4 line 8**, `max |1 - q-mass| = 0.00e+00` → `2.22e-16`. Eq. (12) normalizes q by the
       same sum this measures, so the quantity is exactly zero in exact arithmetic: a roundoff
       residual that R5's list missed, as it missed appf line 20 in phase 2. Per utterance,
       1 − Σ w q is 0, 0, 0 in phase 2 and −2.2e-16, +2.2e-16, 0 now: one ulp of 1, from states
       that moved by 3.6e-15;
     - **tc4b line 228**, the floor per unit of λ_max(H), 4.548e-13 → 4.547e-13. Over the last
       2,000 steps past convergence, the largest derivative takes 3 values in phase 2 (largest
       5.4834004e-10) and 1 value now (5.4831162e-10, phase 2's smallest): the floor is one
       derivative quantum (2.8e-14) lower. Over λ_max(H) = 1205.76 that gives 4.54765e-13 against
       4.54742e-13, on either side of 4.5475e-13. It is the roundoff floor, which by definition the
       arithmetic decides (R5 kept the floor measurements under I16 so that such a change would
       be seen). The other two floors print 4.547e-13 in both phases.
   - The rest, under the rules: roundoff residuals changed 61, unstable values 6 (all of phase
     2's except appg line 42), the wall-clock lines masked 10, values for review 11.
   - Every step count printed is identical to phase 2's, except appg line 42, which returns to the
     baseline's.
   - `tests/test_hessian.py` 2/2; `tools/extract_notebook.py --check` identical.
7. **Proposed to the author**: tc4 line 8's column joins `RESIDUALS`; tc4b line 228's
   third number becomes an `UNSTABLE` site, bound 2e-16, cause "the roundoff floor: its largest
   value over the band moves by a derivative quantum". Also I21 to confirm, and R18. *Both sites
   approved by the author, 10 December 2026; R18 decided (above). I21 is not yet confirmed.*
8. **Applied.** `tests/test_against_baseline.py`: the q-mass column joins `RESIDUALS` (an exact
   zero in the baseline, so the classified count becomes 80 + 8 + 5 + 1 + 1); the floor ratio
   joins `UNSTABLE`, and the module docstring names its kind of cause; a new test,
   `test_rule_unstable_floor_ratio`, checks that the site passes 4.548e-13 → 4.547e-13 and fails
   beyond its bound or at the floor itself. The first run caught a wrong column: the "1" of
   `1 - q-mass` is a number too, so the residual is the third. `.gitignore` and the `Makefile`
   (R18). Then `make clean`, which left the package running on reference.py, and `make build`,
   which restored the C core; `make results`: 46 s, and the 10 reports' text identical to step 6's
   except the wall-clock lines; `make test`: 33 passed (`test_against_baseline` 25,
   `test_core_equivalence` 6, `test_hessian` 2). Under the rules: roundoff residuals changed 62,
   unstable values 7, wall-clock lines masked 10, values for review 11.
   `tools/extract_notebook.py --check`: identical.

Findings (from phase 4, 11 December 2026):

- R19. **Memoising Appendix F's fits saves almost nothing.** Counted over one run of the report:
  `profile_of` is called 406,068 times with 404,122 distinct arguments, and `class_r_squared`
  13,214 times with 13,187 distinct ones. `locate_fit` already keeps its own memo (`seen`), and
  the other blocks evaluate the ladder's points once each. Batching alone takes `class_r_squared`
  from 16.4 s to 3.9 s under cProfile (decision I22).
- R20. **Two operations change their last bits when they are stacked.** On a class's items at one
  (n, Λ): `phi_u @ basis.T` differs from `basis @ phi_u` row by row (512 of 3,232 values at
  `absolute_max`, n = 4, Λ = 37.3, uniform prior, by up to 6.9e-18); and `q[:, mask]` comes out in
  column-major order, so its row sums take another order than `q[mask].sum()` (331 of 500 rows
  in a random check). The batch writes B φ_u as a left-to-right, unfused sum over the m
  directions, and makes each masked block contiguous before summing it. The products
  Bᵀ W f, the 2×2 solves, the dot products over m and the read-out's normalizing sum gave equal
  bits stacked and alone.

#### P4 process (11 December 2026)

1. **The profile, at phase 3's head.** Appendix F took 19 s, and 40 s under cProfile: the unimodality
   bootstrap 22.8 s (`nearest_unimodal` 18.8 s over 382,191 calls, `random.choices` 3.0 s), the
   fits about 16 s (406,068 calls of `profile_of`). Python is 3.11, whose `sum()` over floats
   adds left to right, so the C code can copy it.
2. **The C fit.** `nearest_unimodal` moved from `appf_xiang.py` to `reference.py` unchanged, as
   the specification. `csrc/unimodal.c` copies its merge sequence (the step back after each
   merge included), its float / int divisions, its left-to-right sums and its strict `<` between
   candidate modes. `core.nearest_unimodal` runs it, or reference.py under `PCSR_PURE=1`.
   `unimodality_test` and the draws are unchanged: `random.Random(500).choices`.
3. **The C fit against reference.py** (`tests/test_unimodal.py`, 5 tests, 1 s): every
   distribution of counts out of 4 on six cuts (15,624), 17 edge cases, 20,000 random inputs
   (half of them bootstrap-like count vectors) and the bootstrap itself on five count vectors
   give equal bits: the same distance, the same distribution, the same p. In the failing
   direction, three mutations of the C code each fail the test: summing q right to left,
   letting a later mode win a tie, and dropping the step back after a merge.
4. **The batched fits.** `class_profiles` (R19, R20, I22); `class_r_squared` calls it.
   `tests/test_appf_fits.py` (6 tests): both classes, all items and each image type, the three
   read-outs, both base world priors, five n and five Λ, against `profile_of`, equal bits. Its first
   run failed at the model read-out (R20's B φ_u), which the written-out sum fixed. Then the
   whole report was run with each of the 13,214 batched calls (404,936 item profiles) checked
   against `profile_of`: all equal, and the text identical to phase 3's.
5. **Acceptance run** (`make build`, then `run all --plots`): **31.5 s** (tc4 3 s, tc4b 14 s,
   appf 4 s, appg 4 s, the rest 0–2 s), against 45.6 s in phase 3.
   - `results/appf_xiang.txt` is byte-identical to phase 3's, so every p-value of F.15 is
     unchanged; so is the run with `PCSR_PURE=1` (11 s). Phase 3's package (`git archive HEAD`),
     run beside it, takes 19 s for the same text.
   - Every other report's text is identical to phase 3's except the wall-clock lines.
   - Under the rules: roundoff residuals changed 62, unstable values 7, wall-clock lines masked 10,
     values for review 11, the same as in phase 3.
   - `make test`: 44 passed (`test_against_baseline` 25, `test_core_equivalence` 6,
     `test_hessian` 2, `test_unimodal` 5, `test_appf_fits` 6); `tools/extract_notebook.py
     --check` identical.
   - No report that draws a plot changed in this phase.

Findings (from phase 5, 11 December 2026):

- R21. **A cache has little left to save.** Timed at phase 4's head, each call by its caller:
  `learn_theta_u` runs five times in `run all`. The two calls in tc4 (`check_specification`,
  `theta_u_learning_probe`) take 0.15 s and 0.14 s. The three in tc4b (1.58 s, 1.46 s, 2.79 s)
  are inside `realizability_report`'s end-to-end runs, which time the learning and the settling
  and print both on `cost:` lines; served from a cache, those lines would report the time of a
  file read. Code cell 4's Λ×α grids take about 1 s (tc6 in full: 1 s). The plan's cache was
  for the 14 minutes the strong-Λ learning took in the notebook; phase 3 removed them. So
  phase 5 builds no cache (decision I23).
- R22. **What `test_paper_numbers` does not cover yet.** Found by listing every line of the two
  files that holds a decimal number outside a section, equation or page reference, and reading
  it. `short_version.md`: nothing; its configuration values ($n=10$, $Z=6$, $\Lambda=512$) are
  inputs, not results. `draft2.md`, by line at `95f4d87`: 409 ("approximately 2.7 times" the
  override estimate); 411 (Degen et al.'s counts: F.16, which needs a connection, §9 item 7);
  459 (the node-count ladder, $K=81$, $K=61$); 508 (the Λ×α plane's counts, tc6, and their
  half-width ladder, appa); 549 (the reversal from three to six atoms); 612 and 957 (the
  plateau's 0.992 at every ladder point with $\Lambda\ge16$); 675 ("no condition's $R^2$ by more
  than 0.001"); 683, 685 (all but the participant counts), 687, 693, 703, 705 and 961's
  +0.28 / +0.78 (Appendix F's F.12, F.13 and F.15); 963 (0.005, the search's resolution, a
  setting). Lines that quote only whole numbers were not listed this way, so counts quoted in
  words or digits elsewhere in `draft2.md` may be missing as well.
  *Checked 11 December 2026, on the author's word, against `results/` as phase 8 left it
  (`draft2.md` unchanged since `95f4d87`): every number on the listed lines is printed by a
  report as quoted, or rounds to it, with three kinds of exception, none an error.* Derived from
  printed or configured values: line 409's "approximately 2.7 times" (512 / (64 log 20) = 2.67,
  derived the same way in `docs/tc4b_strong_lambda.md` line 21). Taken from the source data, not
  computed by any report: line 411's "12 to 29 judgements" per item (F.16 reads only the smoothed
  priors). Bounded only at the printed precision, then computed: line 675's "no condition's R² by
  more than 0.001" (F.10 (c) prints three decimals; `numbers.json` gives the largest change as
  3.1e-4, absolute_min artifact). Line 508's "subset" is printed (tc6 line 44, "True"). One wording
  goes beyond the table it cites, listed in `draft3.md` §4 for the prose pass: line 549 puts the
  reversal "from three to six atoms", and appa's table shows it at n = 2 as well, and at n = 7
  under the flat and skewed-high priors. Not done: the counts quoted in whole numbers or in words
  outside these lines, and adding these lines to `test_paper_numbers`.
- R23. **The committed figures were drawn in another environment.** The old, notebook-based
  figure code, run today on `main.ipynb` with torch and without `--refit`, draws Figs. 4, 5,
  10 and 11 pixel-identical to `figures/out/`; Figs. 2, 3, 3s, 6, 7 and 8 with the same
  content but 1–15 px wider than the committed PNGs (the legend text is set slightly wider
  today); and Figs. 1 and 9 at the same size but with their text set differently (24,855 and
  29,890 pixels; side by side, the same text in the same places). The first version of this
  entry called Figs. 1 and 9 pixel-identical; the check had not compared them (corrected 11
  December). The committed files date from 1–4 December. **Resolved:** the author asked for a
  redraw, 11 December; step 7 of the P6 process.
- R24. **`.gitignore` kept `figures/out/cache/`**, which nothing writes any more (I24 item 3).
  **Resolved:** removed on the author's word, 11 December.

Findings (from phase 7, 11 December 2026):

- R25. **The notebook was moved, not deleted.** The author's answer to the deletion question was
  "move notebook to archive". `main.ipynb` is in `archive/`, which `.gitignore` excludes, so the
  commit removes it from the tree and the file stays on this machine; the history and the local
  tag `notebook-final` keep it. The agent moved `runnb.py`, `figures/nbenv.py` and
  `figures/requirements.txt` with it, to `archive/runnb.py` and `archive/figures/`, since they
  only serve the notebook and keep their relative paths there (I25 item 1). `.gitattributes` keeps
  its two `.ipynb` lines: the answer did not approve that change, and they are harmless.
- R26. **The tag `notebook-final` is local.** `CONTRIBUTING.md` now links `main.ipynb` at
  `github.com/flor-g/pc_scalarResolution/blob/notebook-final/main.ipynb`, and `README.md` names
  the tag. Both hold only once the tag is pushed, which waits for the author's word (§10.2 item 3).
- R27. **What the supplement PDF does not show yet.** The eight diagnostic plots are not linked
  from `docs/` (§5 rule 4; the link is a prose change, `draft3.md` §4 phase 6), so the PDF does not
  show them. Two one-line displays run into the margin, `tc3_network.md` Eq. (11) (104 pt) and
  `appd_exclusion.md`'s three listener equations (75 pt): the build sets each `$$…$$` as written.
- R28. **Prose that still names the notebook, outside the paper.**
  `thesis/contribution_statement.md` line 9 ("in the accompanying notebook, `main.ipynb`") is part
  of the short version's build; `figures/figure_plan.md` is a plan of 1 December that describes the
  notebook as it was. Neither is changed: the first is the paper's prose (listed in `draft3.md`),
  the second a dated record.
- R29. **`605f08a` holds more than its message says.** The four moved files were removed from the
  index (`git rm --cached`) before the supplement was committed, and `git commit` takes the whole
  index, so `605f08a` also removes `main.ipynb`, `runnb.py`, `figures/nbenv.py` and
  `figures/requirements.txt` from the tree; its message names only the supplement. The content is
  as intended and nothing is pushed. Rewriting the commit needs the author's approval (agent.md
  §4.5). **Resolved:** the author answered "No splitting needed" (11 December); this entry is the
  record. Lesson: check `git diff --cached
  --stat` before every commit, not only the paths just added.
- R30. **The integration bound is a PyTorch budget.** `FEASIBLE_STIFFNESS = 3.0e3`
  (`src/pcsr/reports/tc4_evaluation.py` line 89) decides which rows are integrated and which are
  read from Eqs. (15)–(16); `tc4_evaluation.md` calls it "a wall-clock budget on the machine that
  ran this". It was set when a step cost about 46 µs. Code Cell 2b's flat row, just under the
  bound, now takes 0.5 s in place of 26.75 s, and its delta-like row at θ_u* (λ_max(H) about
  2×10⁶, 3.98×10⁸ steps), which the bound refuses, would take about 6 minutes in place of 5 hours. Keeping the bound keeps
  every result; raising it would integrate rows now in closed form and change the printed text,
  which is not part of the refactoring (§10.4). For the author, before the prose pass: keep it,
  and say in the prose that it was set on the notebook's implementation, or move it first.
  **Resolved:** kept as it is for now, since a change might need a change to the prose (the
  author, 11 December 2026). `draft3.md` §4, phase 8, carries the decision.
- R31. **`make figures` rewrites every PDF in `figures/out/`** with a new `/CreationDate`, so each
  run leaves 12 modified files that differ from `HEAD` in that field alone (checked by comparing
  the files with the field removed). Phase 8's timing run left them so; they are not committed.
  matplotlib's `metadata={"CreationDate": None}` would make the PDFs reproducible; that is a code
  change for a later commit, on the author's word. **Resolved** on the author's word (11 December
  2026): `figures/common.py`'s `save` passes it for the PDFs (the PNGs carry no date). Two runs of
  `make figures` now give byte-identical files. The 12 committed PDFs were redrawn once without
  the date: each is 40 bytes shorter and its content streams are unchanged; `test_figures` 12
  passed.
- R32. **The working copy of this file was emptied, and rebuilt.** Recording R30 and R31, a
  script opened `refactoring.md` for writing before reading it (`open(p, "w").write(f(open(p).read()))`
  truncates first), so the file was left empty; its pattern check then failed and nothing else was
  written. HEAD held every line of the agent's; the author's uncommitted §3.2 table reformat was
  rebuilt from the copy of the working file that phase 6 kept in the scratchpad, and the rebuilt
  file differed from HEAD in that table's five lines only, as the working copy had before.
  Lesson: read, then open for writing; never both in one expression.

#### P5 process (11 December 2026)

1. **What a cache would save** (R21): each `learn_theta_u` call timed with its caller, and tc4,
   tc4b and tc6 profiled together. Settling is 16.3 s of their 19.9 s, almost all of it in
   runs whose times the reports print. No cache (I23).
2. **`numbers.json`.** `pcsr.numbers.record(path..., value=...)` beside each printed value that
   the paper quotes or a table around it holds; `collect()` gathers one report's records, and
   the runner writes each report's entry, keeping the entries of reports not run. Recorded:
   tc4 and tc4b's base world prior sweep and realizability rows, the step count at θ_u\*;
   Appendix A's least-n table; Appendix C's directions of mode movement over the plane;
   Appendix F's F.2–F.8, F.10, F.11, F.14 and F.15 (c). Values at full precision; no wall
   clock, so the file changes only when a result does. `numbers.json` holds 5 reports.
3. **`test_paper_numbers`** (I23 item 3): each entry finds its line by an anchor, reads the
   number at a template or a table column, and compares it with the recorded value as the paper
   formats it (signs, per cent, words up to ten, $m\times10^e$, lower bounds). The first run
   failed 5 entries, all the test's own: a template that matched an earlier number on its line,
   and two table rows whose labels also stand in another table's header row. Both fixed; then the ladder
   ranges of §4.2.3 and the least-n range of §6 were added.
4. **The test fails when it should.** On copies, with the paper and the code left alone: a
   result moved by 0.001 fails the three quotations of it; Λ moved from 21.55 to 21.56 fails
   both; a table cell, an R² and a count changed in the paper fail one entry each; a sentence
   rewritten around its number fails as "not found".
5. **The slow test** recomputes the five reports' numbers in memory and requires
   `numbers.json` exactly: passes, 23 s. The same five reports run with `PCSR_PURE=1` (5 min
   36 s) write a byte-identical `numbers.json`.
6. **Acceptance run** (`make results`, then `make test`): the same per-report times as in
   phase 4 (tc4 3 s, tc4b 14 s, appf 4 s, appg 4 s, the rest 0–2 s); every report's text
   identical to phase 4's except the wall-clock lines; `make test` 292 passed in 36 s
   (`test_paper_numbers` 248, of them 1 slow); under the rules of `test_against_baseline`:
   roundoff residuals changed 62, unstable values 7, wall-clock lines masked 10, values for
   review 11, as in phase 4; `tools/extract_notebook.py --check` identical. `pyproject.toml`
   registers the `slow` marker.

#### P6 process (11 December 2026)

1. **The reference is the old figure code, run today.** The committed `figures/*.py` at
   `ac921b0` (with `nbenv.py`) were copied to the scratchpad and run on `main.ipynb` with torch,
   `--refresh --refit --verbose` and again without `--refit`, under a recorder that, before each
   figure is saved, draws its canvas and stores every value it shows: line and collection
   vertices, image arrays, patch corners, texts, titles, labels, limits, ticks and legend texts.
   12.6 s. Against `figures/out/`: R23.
2. **The plots move to `pcsr.plots`** by a script that cuts the plotting statements out of
   tc4's and tc4b's `run` and tc6's `plot_lambda_alpha_sweep`, pastes them into
   `evaluation_figures`, `strong_lambda_figures` and `lambda_alpha_figures`, and turns each
   `plt.show()` into `figures.append(...)`. Checked by AST: 19, 37 and 29 statements, the same
   as before apart from the appends. The reports return the figures; the runner saves them with
   `--plots` (`figures/diagnostics/<name>_plot<k>.png`, as before) or closes them; the
   `pyplot.show` stand-in of phase 1 is gone, and the `global` lines of `run` lose the
   plotting names (no function outside `run` read them, checked with `symtable`).
   `run all --plots`: every report's text identical to phase 5's except the wall-clock lines;
   `numbers.json` and the eight PNGs byte-identical.
3. **The figures import `pcsr`.** A script rewrote `figures/fig01`–`fig11`: `make(args)`;
   each `ns["name"]` replaced by the package's object (Appendix F's names through
   `common.appf()`, which returns the module, or None without the data); `C.np_` by
   `np.asarray`. `common.py` and `make_figures.py` by hand: torch out; `network()`;
   `located_fits()` from `numbers.json`; the plane computed on each call (0.02 s; no
   `out/cache/`, no `--refresh`, no `--notebook`); `--data-root` sets `PCSR_DATA_ROOT`, which
   `appf_xiang` now reads, with the repository root as default, instead of paths relative to
   the working directory. Four code comments that named the notebook now name `pcsr.plots` or
   the code cell.
4. **Acceptance.** The new figure code, run the same way (5.4 s): the `--verbose` lines are
   identical to the old code's; against the old run with `--refit` (the same fits), Figs. 1,
   3, 3s, 5, 7 and 11 are identical in every recorded value, and Figs. 2, 4, 6, 8, 9 and 10
   differ by at most 1.6e-13 relative, apart from one value of Fig. 6's basis at its zero
   crossing (2e-17, differing by 1.1e-16); with `--refit` the same. Against the old default
   (the rounded fits), Figs. 4 and 10 also move by the fits' rounding (I24 item 4). Eleven of
   the twelve PNGs are pixel-identical to the old code's with `--refit`; Fig. 6 differs in 68
   pixels by at most 2 of 255, the antialiasing of its basis curve near the zero crossing above.
   Against the old default, Fig. 4 also differs in 4,435 pixels by at most 7 of 255 (the fits'
   rounding). The first version of this step said all twelve were pixel-identical, with and
   without `--refit` (corrected 11 December, when the redraw of step 7 was checked). `--data-root` with
   the data elsewhere draws Fig. 4; with no data, Figs. 4, 5 and 10 are skipped. The runner
   and the figures also run from outside the repository.
5. **`tests/test_figures.py`** (12 tests) holds the figures' own computations to the reports'
   records, exactly: Fig. 2's θ_u\* (5 priors) to tc4b's sweep, Fig. 8 (b)'s least n and
   asterisks (4 Λ × 5 priors) to Appendix A's table, Fig. 9's onsets, halt and θ_u\* to tc4b's
   realizability row, Fig. 4's R² to F.14 (a); one slow test draws every figure into a
   temporary folder. On copies of the records, a least n, θ_u\* moved by 1e-9, the halt's
   update count and an R² moved in its last bit each fail.
6. **Acceptance run.** `make test` 304 passed in 40 s (two slow tests); `test_against_baseline`:
   roundoff residuals changed 62, unstable values 7, wall-clock lines masked 10, values for
   review 11, as in phase 5; `tools/extract_notebook.py --check` identical. The `Makefile` gains
   `figures`. `figures/out/` is left as committed (R23).
7. **The redraw (11 December, on the author's word).** I24 confirmed. The 24 committed files of
   `figures/out/` moved to `archive/old_figures/` (git-ignored; they stay in the history at
   `f28342d`), and `make figures` drew them again (5.2 s). Against the archive: Figs. 5, 10 and
   11 pixel-identical; Figs. 2, 3, 3s, 6, 7, 8 wider and Figs. 1 and 9 with their text set
   differently (R23); Fig. 4 in 4,435 pixels by at most 7 of 255 (the fits at full precision,
   I24 item 4). Every PNG is pixel-identical to the new code's run of step 4. Every PDF changes
   (also its creation date). The `.gitignore` line `figures/out/cache/` removed (R24).

#### P7 process (11 December 2026)

1. **What still read the notebook.** `grep` over the tree: `runnb.py`, `figures/nbenv.py`, the
   two one-off tools (`extract_notebook.py`, `move_cells.py`, which read it from git at a
   revision), `data/xiang_2022/check_data.py`'s docstring, and the documents (`README.md`,
   `figures/README.md`, `CONTRIBUTING.md`, `data/xiang_2022/README.md`,
   `thesis/contribution_statement.md`, `figures/figure_plan.md`, the paper). The package, the
   tests and the figures read nothing of it. The author was asked before anything moved (§10.4).
2. **The supplement** (`605f08a`). `build_tex.py --doc supplement` concatenates the 14 files of
   `docs/` in the notebook's order (the contents file is replaced by LaTeX's), without changing
   their text: each file's headings are shifted so that its first is a section (outside code
   blocks, where `#` is a comment), the anchors become pandoc identifiers on their headings or
   empty spans elsewhere, links between the files become links within the PDF, and each file
   starts a page. 90 pages, 6 s with tectonic. Every anchor of `docs/` is a `\label` in the
   `.tex`; no glyph is missing; R27. `draft2.tex` and `short_version.tex` rebuilt by the edited
   script differ from the committed ones in the date line only. `make supplement` added.
3. **The checks** (`8ef9838`). `tests/test_citations.py` parses every *nbtc*/*nbax* citation (and
   *TS*/*TS App.*, for after the rewrite) in `draft2.md` and `short_version.md`, with its sections,
   ranges, parts, named subsections and equations, and requires each anchor in `docs/` and each
   equation as a `\tag` in the unit's file. 184 citations, the same as `draft3.md` §1 item 1's
   count (150 + 34); 317 anchors and 23 equations, all present. The parser counts every label it
   meets, so a citation it cannot read fails the test. `tools/prose_numbers.py` (§5 rule 6): 980
   decimals in `docs/` (section numbers, headings, links and DOIs excluded), 52 that no
   `results/*.txt` prints as the same token. It fails nothing.
4. **The move** (R25). `main.ipynb`, `runnb.py`, `figures/nbenv.py` and
   `figures/requirements.txt`, each unchanged from `HEAD`, moved to `archive/` and removed from
   the index (committed with `605f08a`, R29); `archive/README.md` describes them. Afterwards: `make test` 308 passed (the four new
   citation tests included); `test_against_baseline` 25/25, with roundoff residuals 62, unstable 7,
   masked 10, review 11, as in phase 6; `extract_notebook.py --check`: 34 files identical against
   the notebook at `efbd587`, read from git.
5. **The repository documents** (`draft3.md` §3). `README.md`: the supplement in the paper's
   table; *The model* now the package and `docs/`, with the notebook's place (the tag, the
   baseline, *nbtc*/*nbax* → `docs/`); install, `make build`/`results`/`test`/`figures`, the run
   time (about 30 s, phase 6's measurement; phase 8 re-measures), `PCSR_DATA_ROOT`, `PCSR_PURE=1`,
   the SDK remedy (R17); the PDF build with `--doc supplement`; the layout table.
   `figures/README.md`: the items `draft3.md` lists for phases 6 and 7. `CONTRIBUTING.md`: the two
   links to the tag (the author's choice; R26), wording unchanged. `data/xiang_2022/README.md` and
   `check_data.py`'s docstring: Code Cell F is `src/pcsr/reports/appf_xiang.py`.
6. **`agent/agent.md`** (§10.1; a high-risk change, checkpoint
   `archive/backups/2026-12-11-agent-md-before-phase7/` with its sha256, since `agent/` is not
   tracked). The intro (the package; the no-prose rule until the refactoring closes); §1's tree
   (`docs/`, `src/pcsr/`, `csrc/`, `results/`, `tests/`, `figures/`, `tools/`, the `Makefile`,
   this file; `runnb.py` gone) and the cell map, now a table of parts (former cell, `docs/` file,
   code, what it holds); §2: couplings 6, 10, 11 for `docs/` and the package, 8 retired, and new
   couplings 12 (the baseline), 13 (C core and `reference.py`), 14 (`numbers.json`), 15 (the
   reports' arguments, which replace the notebook's loud dependencies); §3's authority and §3.3's
   scope (with `tools/prose_numbers.py` as the C6 sweep); §4.1's high-risk list; §4.3's commit
   rules; §4.6 (nbdime now for the archive); §5.1, execution with `make` and the baseline counts;
   §5.5; §6's checklists. The notebook-era sections are kept, marked as history.

#### P8 process (11 December 2026)

1. **The machine.** Apple M2 Max, 12 cores, macOS 26.6.2; Python 3.11.15, NumPy 2.4.6; the C core
   loaded (`pcsr._core`). Load average about 1.3 before the runs. Every run is single-threaded
   (user time within 1.5 s of real time).
2. **The full run.** `make results` (`python -m pcsr run all --plots`) three times in a row: 32.03,
   31.28 and 31.45 s real. By report, from the run's own `pcsr:` lines: tc4 4 s, tc4b 14 s, appf
   5 s, appg 4 s, appb 2 s, the other five 1 s or less. Timed one at a time in separate processes
   they sum to 34.0 s (tc4b 15.1 s). Against R15, the same reports on PyTorch on this machine, about
   870 s: a factor of about 28. `make figures`: 4.7 s.
3. **The fallback.** `PCSR_PURE=1` on a copy of `src/`, `data/` and `results/` in the scratchpad,
   with the compiled module removed, so that the repository's `results/` was not written: 359.6 s
   (tc4b 266 s, tc4 58 s, appg 18 s, appf 11 s). Its `results/*.txt` are identical to the C core's
   except the wall-clock `cost:` lines of tc4b and appg, and its `numbers.json` is byte-identical.
4. **The per-step cost** (appg lines 61–64, three runs): 0.9 µs at K = 101; 3.7–3.9, 15.7–16.3 and
   32.4–33.5 µs at K = 401, 1601 and 3201. Proportional to K, where the baseline's PyTorch was
   nearly flat (45.5 to 70.5 µs). Code Cell 2b's integrated rows: 0.51–0.52, 0.47–0.48 and 0.22 s,
   against 26.75, 24.98 and 11.12 s in the baseline.
5. **The timing passages** (§9 item 3; `draft3.md` §2 item 4). Each read against `results/` as it
   now prints; the verdicts, with old and new values, are `draft3.md` §4, phase 8. Two sentences no
   longer hold (`tc4_evaluation.md` lines 508–512, "seconds rather than milliseconds";
   `appg_complexity.md` lines 178–182, the time per step growing far more slowly than K); one value
   is PyTorch's (`tc4_evaluation.md` line 564, "about 5.0 hours", now about 360 s, a passage
   §2 item 4 had missed); two stand (lines 554–555 in form, with R30; line 590). The paper quotes
   step counts and separations only, and Fig. 9 draws the separation: nothing there. Not prose but
   read with it: tc6's printed "What costs hours is theta_u*" and three comments in
   `tc4_evaluation.py`, listed in the same entry. Nothing edited, by the standing rule.
6. **The README** states the measured time: 31 to 32 s on an Apple M2 Max, half of it in tc4b,
   against about 15 minutes on the notebook's PyTorch code; `PCSR_PURE=1` about 6 minutes.
   `figures/README.md`'s "about 5 s" stands (4.7 s).
7. **What the runs left.** `results/appg_complexity.txt` and `results/tc4b_strong_lambda.txt` differ
   from `HEAD` in their `cost:` lines only, and the 12 PDFs of `figures/out/` in `/CreationDate`
   only (R31); none is committed.
8. **Checks.** `make test`: 308 passed in 40.6 s. `test_against_baseline`: 25/25, with roundoff
   residuals 62, unstable 7, masked 10, review 11, as in phases 6 and 7.
