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
| [`thesis/latex/draft2.pdf`](thesis/latex/draft2.pdf) | The full draft (Draft 2), about 36,000 words, with eleven figures |
| [`thesis/latex/technical_supplement.pdf`](thesis/latex/technical_supplement.pdf) | The technical supplement: the specification of the model, its evaluation and its appendices, in thirteen units cited as TS1 to TSD (numbered in hexadecimal), built from [`docs/`](docs/README.md) |
| [`thesis/latex/short_version_abridgements.md`](thesis/latex/short_version_abridgements.md) | What the short version keeps from Draft 2, and what it leaves out, section by section |

The PDFs are built from Markdown sources, [`thesis/short_version.md`](thesis/short_version.md),
[`thesis/draft2.md`](thesis/draft2.md) and `docs/`; see *Building the PDFs* below.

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
python3 build_tex.py                   # draft2.tex and draft2.pdf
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

| Path | Contents |
|---|---|
| `src/pcsr/` | The package: the grid, the priors and the network, the reports (`reports/`), the notebook's diagnostic plots (`plots.py`), and the command line (`python -m pcsr`) |
| `csrc/` | The C core: the Euler integration of the network's dynamics and the nearest unimodal fit of TSC |
| `docs/` | The technical supplement, one file per part, in Markdown |
| `results/` | The reports' output, `numbers.json`, and `baseline/`, the notebook's stored outputs |
| `tests/` | The tests: the C core against the NumPy reference, the results against the baseline, the paper's numbers and citations against the results and `docs/`, and the figures' values |
| `figures/` | One plotting module per figure, the runner, the rendered figures in `out/`, and the notebook's diagnostic plots in `diagnostics/` |
| `thesis/` | The paper: the Markdown sources, the contribution statement, and `latex/` with the build script, the `.tex` files and the PDFs |
| `data/` | The Xiang et al. (2022) data, with a README, a hash check, and `rebuild/` (the script that re-derives the aggregate from the authors' files) |
| `tools/` | `extract_notebook.py` and `move_cells.py`, the one-off moves from the notebook to `docs/`, `results/baseline/` and `src/pcsr/`, kept as a record and not to be run again; `prose_numbers.py`, which lists the decimals in `docs/` that no result contains |
| `Makefile`, `pyproject.toml`, `setup.py` | The build and the commands above |

## Licence

The code and text of this repository are released under the [MIT License](LICENSE). The data in
`data/xiang_2022/` are Xiang et al.'s, under their CC-BY licence (see *Data* above), and the files
that block F.16 reads remain in Degen et al.'s repository.

## Reference

Bogacz, R. (2017). A tutorial on the free-energy framework for modelling perception and learning.
*Journal of Mathematical Psychology, 76*, 198–211. https://doi.org/10.1016/j.jmp.2015.11.003
