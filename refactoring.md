# Refactoring plan: from `main.ipynb` to a Python package with a C core

Status: phases 0 and 1 done (10 December 2026); phase 2 not started. The plan was written 10 December
2026 from a profile of the notebook at `efbd587`; progress is recorded in §10.5.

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

6. **The paper's footnotes name the notebook.** `[^repo]` and `[^terms]` in both `draft2.md` and
   `short_version.md` say "the Python implementation in `main.ipynb`" and "The notebook `main.ipynb`
   … is available at". The *nbtc*/*nbax* rewrite (item 1) does not touch them. They need new
   wording, or they stay true only of the `notebook-final` tag.
7. **Block F.16 and the Degen et al. data.** Decision B18 says nothing from the authors' repository
   is vendored, because it carries no licence. The tree's "cached locally" in `data/degen.py` must
   therefore mean `results/cache/`, which is git-ignored, and never a committed file. Without a
   connection the block prints `NOT RUN`, so the baseline comparison must run with a connection or
   mask that block. Confirm that this reading of B18 holds.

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
- [ ] P2 NumPy
- [ ] P3 C `settle`
- [ ] P4 C `nearest_unimodal`; Appendix F's fits
- [ ] P5 cache, `numbers.json`, `test_paper_numbers`
- [ ] P6 figures
- [ ] P7 supplement, citations, deletion, README, `agent/agent.md`
- [ ] P8 runtime measured; timing passages

Findings (from the inspection of 10 December 2026):

- R1. The plan's figures check against `efbd587`: 27 cells (16 text, 11 code), 168 `torch.` calls,
  one autograd Hessian, 8 inline plots, one `random.Random(500)`, 128 *nbtc*/*nbax* citations
  (99 in `draft2.md`, 29 in `short_version.md`). *Corrected 10 December 2026: 99 and 29 are the
  lines that cite; the citations number 150 and 34 (`grep -o`), the files unchanged since
  `3551fa9`.*
- R2. `record_history` occurs 12 times in the code cells. The five call sites that read the history
  (§9 item 5) are to be listed by name before the default is changed.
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
  commits, each checked against the baseline.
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
