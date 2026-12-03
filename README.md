# A Predictive Coding Model of Scalar Resolution

Sicong Flora Gu · Undergraduate thesis · Supervisor: Yasutada Sudo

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
| [`thesis/latex/short_version_abridgements.md`](thesis/latex/short_version_abridgements.md) | What the short version keeps from Draft 2, and what it leaves out, section by section |

The PDFs are built from Markdown sources, [`thesis/short_version.md`](thesis/short_version.md) and
[`thesis/draft2.md`](thesis/draft2.md); see *Building the PDFs* below.

## The model: `main.ipynb`

The notebook specifies the architecture, implements it in PyTorch, and prints every number the paper
reports. The paper cites it as *nbtc* (notebook text cell) and *nbax* (notebook appendix).

| Part | Contents |
|---|---|
| Text cells 1–3, Code cell 1 | Scalar inference as predictive coding; Bogacz's construction; the three-level network over a continuous world scale, with its derivations, convergence and locality |
| Text cells 4–6, Code cells 2–4 | The evaluation of scalar implicature: specification checks, the five base world priors, the strong-Λ comparison, and the Λ × α sweep |
| Appendices A–D | The threshold and the number of atoms; the learned gain and its locality; the utility basis; exclusion coding and the relation to RSA |
| Appendix F | The comparison with Xiang et al. (2022) |
| Appendix G | The computational complexity of the simulation |

Appendix E, a descending relay, was retired and is kept in [`archive/`](archive/README.md).

## Reproducing the results

Python 3.11 with PyTorch, NumPy and Matplotlib; the results were produced with torch 2.13, numpy 2.4
and matplotlib 3.11. From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install torch numpy matplotlib nbclient nbformat ipykernel
python runnb.py main.ipynb
```

`runnb.py` executes the notebook in place and ends with a line such as
`RUNNER OK  main.ipynb: error outputs 0, figures 8, runtime 965 s`. A run takes about 16 minutes on a
laptop CPU. Run it from the repository root, because Appendix F reads `data/xiang_2022/` by a relative
path. One block, F.16, reads the elicited priors of Degen, Tessler and Goodman (2015) from the authors'
GitHub repository at a pinned commit; without a connection it prints a notice and is skipped.

The paper's figures are drawn by [`figures/`](figures/README.md), which reads the notebook's own
definitions:

```bash
python figures/make_figures.py
```

## Building the PDFs

The build needs [pandoc](https://pandoc.org) and either XeLaTeX (TeX Live) or
[Tectonic](https://tectonic-typesetting.github.io), and the STIX fonts (macOS ships them).

```bash
cd thesis/latex
python3 build_tex.py              # draft2.tex and draft2.pdf
python3 build_tex.py --doc short  # short_version.tex and short_version.pdf
```

## Data

[`data/xiang_2022/`](data/xiang_2022/README.md) holds an item-level aggregate derived from Xiang et
al.'s (2022) Experiments 1–3, and their Experiment 2 responses unchanged. Both come from the authors'
OSF repository, [osf.io/nr6a4](https://osf.io/nr6a4/), licensed CC-BY. `check_data.py` verifies the
files against their recorded hashes, and
[`agent/audits/2026-12-01-xiang-rebuild/`](agent/audits/2026-12-01-xiang-rebuild/README.md) rebuilds
the aggregate from the source files. Please cite the article:

> Xiang, M., Kennedy, C., Xu, W., & Leffel, T. (2022). Pragmatic reasoning and semantic convention: A
> case study on gradable adjectives. *Semantics and Pragmatics, 15*, Article 9.
> https://doi.org/10.3765/sp.15.9

## Repository layout

| Path | Contents |
|---|---|
| `main.ipynb`, `runnb.py` | The model and its evaluation, and the script that executes it |
| `thesis/` | The paper: the Markdown sources, the contribution statement, and `latex/` with the build script, the `.tex` files and the PDFs |
| `figures/` | One plotting module per figure, the runner, and the rendered figures in `out/` |
| `data/` | The Xiang et al. (2022) data, with a README and a hash check |
| `agent/` | The project's working records: `decisions.md` (every modelling decision, who made it and why), `history.md` (the closed records of each change), the operating standard `agent.md`, the composition guide for the prose, and `audits/` (the scripts and outputs behind particular findings) |
| `archive/` | Retired material: Appendix E and the earlier versions of the paper (the outlines and Draft 1) |
| `backups/` | Snapshots from before and during the repository's life, kept unchanged |

## Licence

The code and text of this repository are released under the [MIT License](LICENSE). The data in
`data/xiang_2022/` are Xiang et al.'s, under their CC-BY licence (see *Data* above), and the files
that block F.16 reads remain in Degen et al.'s repository.

## Reference

Bogacz, R. (2017). A tutorial on the free-energy framework for modelling perception and learning.
*Journal of Mathematical Psychology, 76*, 198–211. https://doi.org/10.1016/j.jmp.2015.11.003
