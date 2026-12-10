# Refactoring plan: from `main.ipynb` to a Python package with a C core

Status: proposal, not started. Written 10 December 2026 from a profile of the notebook at
`efbd587`.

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
  measured once the port is done, not taken as given.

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
| Appendix F's fits (`profile_of`, `field_fixed_point`, `locate_fit`) | The cost is 186k separate small linear solves. Batching them with `numpy.linalg.solve` over a stack, and memoising by (item, n, Λ), should remove most of the 41 s without C. |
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
  Appendix F's text then never re-runs the strong-Λ learning.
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
   they are. The PDF build converts the anchors to pandoc header attributes.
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

## 7. File tree after the refactoring

```
pc_scalarResolution/
├── README.md                        rewritten: install, run, test, layout
├── CONTRIBUTING.md
├── LICENSE
├── codebase_refactoring.md          this plan (remove or move to docs/ when done)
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

Dependencies afterwards: `numpy` and `matplotlib` to run; `cffi` and a C compiler to build; `pytest`
for the tests. PyTorch, `nbclient`, `nbformat` and `ipykernel` are dropped.

Building the C extension needs a compiler: Xcode Command Line Tools on macOS, `gcc` on Linux, MSVC
on Windows. Where none is available, `PCSR_PURE=1` runs the NumPy reference: same results,
about 3× faster than now.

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
2. **Replacing PyTorch with NumPy** can change digits beyond about the 10th significant one in some
   printed values. The proposal accepts that, with each change listed for review, and requires step
   counts to stay identical.
3. **Wall-clock passages.** Text cell 4's *Integration cost* and Appendix G quote seconds and the cost
   per step measured on the PyTorch loop. Operation counts and step counts stay valid; the seconds will
   not. Either re-measure and revise those sentences, or state that they describe the PyTorch
   implementation.
4. **The random number generator in Appendix F §11.** The proposal keeps Python's `random` so that the
   p-values do not change. Moving to NumPy's generator would be tidier but would change them slightly.
5. **`infer(record_history=True)` is the default** and costs about 30% per call. The proposal makes
   `False` the default and passes `True` in the five places that read the history.
