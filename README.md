# A Predictive Coding Model of Scalar Resolution

Sicong Flora Gu · Undergraduate thesis BA Linguistics UCL· Supervisor: Yasutada Sudo

Although *some* is compatible with *all*, a listener who hears *some* often understands *some but not
all*. This project asks how a listener might arrive at that reading under local computation. It
proposes a predictive-coding network, built on Bogacz's (2017) formulation of the free-energy
framework, in which the utterance clamps a lexical field over a continuous scale and the situation
and utility states settle jointly as the unique maximizer of one objective. The thesis is that such an
architecture can account for scalar implicature through joint settlement, without explicit
competition among alternative utterances within the trial, while also predicting the extreme-favouring
interpretation of absolute adjectives from its scale structure. The model is evaluated by simulation,
and against the adjective judgements of Xiang, Kennedy, Xu and Leffel (2022).

## The paper

| File | What it is |
|---|---|
| [`thesis/latex/short_version.pdf`](thesis/latex/short_version.pdf) | The submission: about 6,000 words, with figures, footnotes and a contribution statement |
| [`thesis/latex/draft3.pdf`](thesis/latex/draft3.pdf) | The full draft (Draft 3), about 36,000 words, with eleven figures |
| [`thesis/latex/technical_supplement.pdf`](thesis/latex/technical_supplement.pdf) | The technical supplement: the specification of the model, its evaluation and its appendices, in thirteen units cited as TS1 to TSD (numbered in hexadecimal), built from [`docs/`](docs/README.md) |
| [`thesis/latex/short_version_abridgements.md`](thesis/latex/short_version_abridgements.md) | What the short version keeps from the full draft, and what it leaves out, section by section. It calls Draft 3 by its earlier name, Draft 2 |

The PDFs are built from Markdown sources, [`thesis/short_version.md`](thesis/short_version.md),
[`thesis/draft3.md`](thesis/draft3.md) and `docs/`; see *Building the PDFs* below.

## The model: `src/pcsr/` and `docs/`

The model is the Python package `pcsr`, with a C core, and its specification is the technical
supplement in [`docs/`](docs/README.md). Each report prints the numbers that one part of the supplement
quotes, into `results/`.

| Supplement (`docs/`) | Report (`src/pcsr/reports/`) | Output (`results/`) | Contents |
|---|---|---|---|
| `ts1_scalar_inference.md`, `ts2_bogacz_construction.md`, `ts3_network.md` | — (the model: `grid.py`, `priors.py`, `network.py`, `csrc/`) | — | Scalar inference as predictive coding; Bogacz's construction; the three-level network over a continuous world scale, with its derivations, convergence and locality |
| `ts4_evaluation.md`, `ts5_strong_lambda.md`, `ts6_after_evaluation.md`, `ts7_lambda_alpha_sweep.md` | `ts4_evaluation.py`, `ts5_strong_lambda.py`, `ts6_probes.py`, `ts7_lambda_alpha_sweep.py` | the same names, `.txt` | The evaluation of scalar implicature: specification checks, the five base world priors, the strong-Λ comparison, and the Λ × α sweep |
| `ts8_threshold.md` … `tsb_exclusion.md` | `ts8_threshold.py` … `tsb_exclusion.py` | the same names, `.txt` | The threshold and the number of atoms; the learned gain and its locality; the utility basis; exclusion coding and the relation to RSA |
| `tsc_xiang.md` | `tsc_xiang.py` | `tsc_xiang.txt` | The comparison with Xiang et al. (2022) |
| `tsd_complexity.md` | `tsd_complexity.py` | `tsd_complexity.txt` | The computational complexity of the simulation |

`results/numbers.json` holds the same numbers in machine-readable form, for the figures and the
tests.

**The notebook.** The model was first written as a Jupyter notebook, `main.ipynb`, in PyTorch. The
supplement keeps the notebook's text and section numbers in thirteen units, which the paper
cites as TS1 to TSD, numbered in hexadecimal: the notebook's text cells 1, 2, 3, 4, 4b, 5 and 6 are
TS1 to TS7, and its Appendices A, B, C, D, F and G are TS8, TS9 and TSA to TSD. So *TS3 §7* is §7
of `docs/ts3_network.md` and *TSC §11* is §11 of `docs/tsc_xiang.md`; earlier drafts cited them as
*nbtc 3 §7* and *nbax F §11*. The notebook was retired on 11 December 2026; it is kept in the git history at the tag `notebook-final`, and
`results/baseline/` holds the outputs it printed, with its own names for the units, against which the package is tested. Appendix E,
a descending relay, was retired earlier and is not part of the public repository.

## Reproducing the results

Python 3.11 with NumPy, Matplotlib and cffi, and a C compiler (on macOS the Xcode Command Line
Tools, on Linux `gcc`). The results were produced with numpy 2.4.6, matplotlib 3.11.1 and cffi 2.1.1,
the versions `pyproject.toml` pins. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy==2.4.6 matplotlib==3.11.1 cffi==2.1.1 setuptools pytest
make build      # compile the C core and install the package in editable mode
make results    # run every report: results/*.txt, results/numbers.json, figures/diagnostics/
make test       # the tests, including the comparison with the notebook's outputs
```

`make results` runs `python -m pcsr run all --plots` and takes 31 to 32 seconds on an Apple M2 Max
(measured 11 December 2026), half of it in the strong-Λ report, `ts5`; the same reports took about
15 minutes on the notebook's PyTorch code. One report can be run on its own, for example `python -m pcsr run tsc`; `python -m pcsr run --help` lists
them. The package finds `data/xiang_2022/` from its own location, so it runs from any folder;
`PCSR_DATA_ROOT` names another folder that holds `data/xiang_2022/`. One block of TSC, F.16,
reads the elicited priors of Degen, Tessler and Goodman (2015) from the authors' GitHub repository at
a pinned commit; without a connection it prints a notice and is skipped.

**Without a compiler.** If the C core is not built, or with `PCSR_PURE=1` in the environment, the
package runs on `src/pcsr/reference.py`, a NumPy version of the same loops. The results are the
same, and the run takes about 6 minutes. Without `make`, run `pip install --no-build-isolation --no-deps -e .`
in place of `make build`.

**When the build does not link on macOS.** If the linker cannot read the default SDK, which happens
when an SDK newer than the Command Line Tools is installed, pass an SDK that matches the tools:

```bash
make build SDKROOT=/Library/Developer/CommandLineTools/SDKs/MacOSX15.4.sdk
```

with one of the SDKs listed in `/Library/Developer/CommandLineTools/SDKs/`. Reinstalling the Command
Line Tools also resolves it.

The paper's figures are drawn by [`figures/`](figures/README.md), which reads the package and
`results/numbers.json`:

```bash
make figures    # figures/out/, about 5 seconds
```

`make clean` removes what the build and the tests write, and keeps `results/` and `figures/`.

## Building the PDFs

The build needs [pandoc](https://pandoc.org) and either XeLaTeX (TeX Live) or
[Tectonic](https://tectonic-typesetting.github.io), and the STIX fonts (macOS ships them).

```bash
cd thesis/latex
python3 build_tex.py                   # draft3.tex and draft3.pdf
python3 build_tex.py --doc short       # short_version.tex and short_version.pdf
python3 build_tex.py --doc supplement  # technical_supplement.tex and .pdf, from docs/
```

`make supplement` runs the last of these from the repository root.

## Data

[`data/xiang_2022/`](data/xiang_2022/README.md) holds an item-level aggregate derived from Xiang et
al.'s (2022) Experiments 1–3, and their Experiment 2 responses unchanged. Both come from the authors'
OSF repository, [osf.io/nr6a4](https://osf.io/nr6a4/), licensed CC-BY. `check_data.py` verifies the
files against their recorded hashes, and
[`data/xiang_2022/rebuild/`](data/xiang_2022/rebuild/README.md) rebuilds
the aggregate from the source files. Please cite the article:

> Xiang, M., Kennedy, C., Xu, W., & Leffel, T. (2022). Pragmatic reasoning and semantic convention: A
> case study on gradable adjectives. *Semantics and Pragmatics, 15*, Article 9.
> https://doi.org/10.3765/sp.15.9

## Repository layout

```text
.
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── Makefile                           make build, test, results, figures, supplement, clean
├── pyproject.toml, setup.py           the package's metadata and the build of the C core
│
├── src/pcsr/                          THE MODEL AND ITS EVALUATION (the Python package)
│   ├── grid.py                        the grid over the world scale, and the lexicon
│   ├── priors.py                      the base world priors
│   ├── network.py                     the three-level network: closed forms, settling, learning
│   ├── core.py                        calls the C core, or reference.py without it
│   ├── reference.py                   the same loops in Python, which specify the C core
│   ├── reports/                       one report per evaluated unit of the supplement
│   │   ├── ts4_evaluation.py
│   │   ├── ts5_strong_lambda.py
│   │   ├── ts6_probes.py
│   │   ├── ts7_lambda_alpha_sweep.py
│   │   ├── ts8_threshold.py
│   │   ├── ts9_gain.py
│   │   ├── tsa_utility_basis.py
│   │   ├── tsb_exclusion.py
│   │   ├── tsc_xiang.py
│   │   └── tsd_complexity.py
│   ├── plots.py                       the reports' eight diagnostic plots
│   ├── numbers.py                     records the printed numbers in results/numbers.json
│   ├── __init__.py, __main__.py       the command line, python -m pcsr run
│   └── _build_core.py                 compiles csrc/
├── csrc/                              THE C CORE
│   ├── settle.c                       the Euler integration of the network's dynamics
│   ├── unimodal.c                     the nearest unimodal fit of TSC
│   └── pcsr_core.h
│
├── docs/                              THE TECHNICAL SUPPLEMENT, one file per unit
│   ├── README.md                      its table of contents
│   ├── ts1_scalar_inference.md
│   ├── ts2_bogacz_construction.md
│   ├── ts3_network.md                 the specification of the network
│   ├── ts4_evaluation.md
│   ├── ts5_strong_lambda.md
│   ├── ts6_after_evaluation.md
│   ├── ts7_lambda_alpha_sweep.md
│   ├── ts8_threshold.md
│   ├── ts9_gain.md
│   ├── tsa_utility_basis.md
│   ├── tsb_exclusion.md
│   ├── tsc_xiang.md
│   ├── tsd_complexity.md
│   └── references.md
├── results/                           THE REPORTS' OUTPUT
│   ├── ts4_evaluation.txt … tsd_complexity.txt    one file per report
│   ├── numbers.json                   the same numbers, read by the figures and the tests
│   └── baseline/                      the outputs and plots of the retired notebook
│
├── thesis/                            THE PAPER
│   ├── short_version.md               the submission, about 6,000 words
│   ├── draft3.md                      the full draft
│   ├── contribution_statement.md
│   ├── refactoring_prose_changes.md   the prose changes the refactoring required
│   ├── refactoring_report.md          speed and numerical agreement after the refactoring
│   ├── reply_goodman_stuhlmuller_2013.md    an argument that is not part of the paper
│   ├── figures                        a link to figures/out/
│   └── latex/
│       ├── build_tex.py               builds the .tex and .pdf files from the Markdown sources
│       ├── draft3.tex, draft3.pdf     the full draft
│       ├── short_version.tex, short_version.pdf    the submission, on A4
│       ├── short_version_lttrsize.tex, short_version_lttrsize.pdf    the same, on US letter
│       ├── technical_supplement.tex, technical_supplement.pdf    the supplement, from docs/
│       └── short_version_abridgements.md, short_version_abridgements.pdf    what the short version leaves out of the full draft
├── figures/                           THE PAPER'S FIGURES
│   ├── fig01_architecture.py … fig11_network.py    one module per figure
│   ├── common.py                      the shared style and helpers
│   ├── make_figures.py                draws them all
│   ├── README.md, figure_plan.md
│   ├── out/                           the rendered figures, .pdf and .png
│   └── diagnostics/                   the reports' diagnostic plots
│
├── data/xiang_2022/                   THE ADJECTIVE DATA of Xiang et al. (2022)
│   ├── xiang_items.csv                the item-level aggregate of Experiments 1–3
│   ├── Expt2.adjTVJ.csv               the Experiment 2 responses
│   ├── check_data.py                  verifies the files against their hashes
│   ├── README.md
│   └── rebuild/                       re-derives the aggregate from the authors' files
├── tests/                             THE TESTS
│   ├── test_against_baseline.py       the results against the notebook's outputs
│   ├── test_core_equivalence.py       the C core against reference.py
│   ├── test_unimodal.py               the C unimodal fit against reference.py
│   ├── test_hessian.py                TSB's solver and the Hessian it uses
│   ├── test_appf_fits.py              TSC's batched fits against the item-by-item ones
│   ├── test_paper_numbers.py          the numbers the paper quotes, against the results
│   ├── test_citations.py              the paper's citations of the supplement, against docs/
│   └── test_figures.py                the figures' values against the results
└── tools/
    ├── prose_numbers.py               lists the decimals in docs/ that no result contains
    └── extract_notebook.py, move_cells.py    the one-off moves out of the notebook
```

The units TS1 to TSD are described under *The model* above. `extract_notebook.py` and `move_cells.py`
moved the notebook's contents into `docs/`, `results/baseline/` and `src/pcsr/`; they are kept as a
record and are not to be run again.

## Licence

The code and text of this repository are released under the [MIT License](LICENSE). The data in
`data/xiang_2022/` are Xiang et al.'s, under their CC-BY licence (see *Data* above), and the files
that block F.16 reads remain in Degen et al.'s repository.

## Reference

Bogacz, R. (2017). A tutorial on the free-energy framework for modelling perception and learning.
*Journal of Mathematical Psychology, 76*, 198–211. https://doi.org/10.1016/j.jmp.2015.11.003
