# Speed and numerical agreement after the refactoring

11 December 2026

The refactoring turned the project's single Jupyter notebook into an ordinary code base. The code is now a Python package, the explanatory text is a technical supplement, and the printed results are saved as files that automated tests check against the notebook's. The model, its equations and its parameters did not change. Two things changed in how it is computed: NumPy replaced PyTorch, and two loops that together took about 95% of the run time were rewritten in C. By far the larger of the two is the loop that settles the network.

C is faster here because it is translated into machine instructions before it runs, whereas the notebook went through Python and PyTorch for every small operation, and on arrays of only 101 numbers that overhead took far longer than the arithmetic itself.

One settlement of the network now takes 0.12 s in place of 6.3 s (about 50 times faster), and the full evaluation takes 31 s in place of 15 minutes (about 29 times faster). The results are the same: 99% of the printed numbers are identical, and the rest differ only through rounding or random draws. Both versions ran on the CPU of the same computer, a Mac Studio with an Apple M2 Max chip; neither uses the GPU.

## One settlement

With the default model, one settlement took 6.3 s in the notebook and takes 0.12 s now, about 50 times faster. A settlement is one run of the fast dynamics (Eqs. 18–19) from the starting state to the fixed point, for one utterance.

| Condition, under "some" | Steps | Before (s) | Now (s) | Times faster |
|---|---|---|---|---|
| Prior skewed low, $\Lambda = 8$ | 38,527 | 1.72 | 0.034 | 50 |
| Gaussian prior, $\Lambda = 8$ (default) | 138,389 | 6.26 | 0.124 | 50 |
| Beta(64, 1) prior, $\Lambda = 512$ | 242,163 | 10.8 | 0.216 | 50 |
| Prior skewed high, $\Lambda = 8$ | 485,033 | 21.7 | 0.430 | 50 |
| Prior skewed high, $\Lambda = 512$ | 527,295 | 23.6 | 0.469 | 50 |
| Flat prior, $\Lambda = 512$ | 574,120 | 25.6 | 0.512 | 50 |

- **Where the gain comes from:** the algorithm and the number of steps are the same. Each step now takes about 0.9 µs in place of 45 µs.
- **Other utterances:** "no" and "all" take the same time as "some" in the default model.
- **Recording every step:** the notebook did this by default, and a settlement then took 9.2 s. It now takes 0.13 s.
- **Same fixed point:** in all these conditions the settled states differ by less than $10^{-12}$, and the resulting probability densities by less than $10^{-13}$. The step counts are equal, except for one step in the default model (138,390 before).

The $\Lambda = 512$ rows use the utility gain $\theta_u$ that the learning rule reaches when it stops. At the fully learned gain $\theta_u^\ast$, one settlement with the flat prior would need about 450 million steps. That is an estimated 7 minutes now, against 5.8 hours before; neither version runs it, and the model uses the closed-form solution there.

## The full evaluation

Running every report and drawing the eight diagnostic plots took 901 s in the notebook and takes 31 s now.

| Part | Before (s) | Now (s) |
|---|---|---|
| Main evaluation (TS4) | 143 | 4 |
| Evaluation at $\Lambda = 512$ (TS5) | 679 | 14 |
| Comparison with Xiang et al. (2022) (TSC) | 32 | 4 |
| Computational complexity (TSD) | 37 | 4 |
| The other six reports together | 8 | 5 |
| **Total, including start-up** | **901** | **31** |

The overall gain is smaller than the gain for one settlement because some of the work was already fast, such as the closed-form solutions and the plots.

## Residual changes

No conclusion, criterion or p-value changed. The ten evaluation reports print 8,004 numbers, apart from timings, and 7,930 of them are printed identically to the notebook's. The other 74 are:

| Kind of change | Count | Size |
|---|---|---|
| Rounding errors: quantities that are exactly zero in theory, such as the gap between two computations of the same value | 62 | below $10^{-11}$ before and after |
| A zero printed with the other sign (+0.0000 and −0.0000) | 5 | none |
| Values decided by rounding or by random draws, listed below | 7 | see below |

Each of the seven was traced to its cause:

| Value | Notebook | Now | Cause |
|---|---|---|---|
| Steps to settle, "some", default model | 138,390 | 138,389 | The stopping test is met one step earlier, because of rounding |
| Largest curvature found over 2,400 random directions (the check needs a negative value) | −0.2262 | −0.2324 | NumPy draws different random directions from PyTorch |
| Largest relative error of the gradient check | $5.47 \times 10^{-8}$ | $5.41 \times 10^{-6}$ | Different random test point, and rounding in a finite difference |
| Relative spread of the relaxation rates | $7.7 \times 10^{-7}$ | $7.8 \times 10^{-7}$ | Rounding near the fixed point |
| Cells of the $\Lambda \times \alpha$ sweep where tempering exceeds utility, of 121 | 59 | 60 | One cell is an exact tie, and rounding decides it |
| Best-fitting $\Lambda$ for minimum-standard adjectives, before the utility term is added | 38.61 | 39.61 | The fit is equally good from $\Lambda = 32$ to 128; $R^2$ stays at 0.124 |
| Rounding floor per unit of stiffness | $4.548 \times 10^{-13}$ | $4.547 \times 10^{-13}$ | The floor is itself a rounding error |

The wording of the reports is also unchanged, except that they use the supplement's new unit names (TS1 to TSD). One sentence about run time was corrected and one line was added.

Six of the eight diagnostic plots are pixel-identical to the notebook's. In the seventh, one title reads −0.0000 in place of +0.0000. In the eighth, the title uses a new unit name, and some cells whose value is zero up to rounding are one colour level different.

## How this was measured

- **Machine:** a Mac Studio (2023) with an Apple M2 Max chip (12 CPU cores: 8 performance and 4 efficiency) and 32 GB of memory, running macOS 26.6.2. Both versions ran on it on 11 December 2026, one after the other.
- **CPU or GPU:** CPU only, in both versions. PyTorch can use a GPU, but the notebook kept all its arrays on the CPU, and the package's NumPy and C code has no GPU part. One settlement keeps one CPU core busy in either version, so the gain does not come from using more cores.
- **Software:** Python 3.11.15 and NumPy 2.4.6; the notebook also used PyTorch 2.13.0.
- **Versions:** "before" is the notebook at commit `efbd587`; "now" is the package at commit `8352c1b`.
- **Settlement times:** medians of 3 to 5 runs in the notebook's version and 20 in the package, without recording every step unless stated.
- **Full evaluation:** one run of the notebook, and the median of three runs of the package (31.3 to 31.8 s).
- **Numerical comparison:** each printed number was compared with the notebook's stored output. When rerun for this report, both versions printed their stored outputs again exactly, apart from the timings.
