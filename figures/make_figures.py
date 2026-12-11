"""Draw the paper's figures from the package pcsr (src/pcsr/).

Usage, from any folder (`make figures` runs the first line):

    python figures/make_figures.py                  # every figure the data allow
    python figures/make_figures.py --only 2 3 7     # selected figures
    python figures/make_figures.py --data-root DIR  # DIR contains data/xiang_2022/
    python figures/make_figures.py --refit          # recompute the located fits (Figs. 4, 10)
    python figures/make_figures.py --verbose        # print the values the figures show

Output: figures/out/figNN_*.pdf and .png. The located fits of Figs. 4 and 10 are read from
results/numbers.json (`python -m pcsr run appf` writes them) unless --refit is given.
"""

import argparse
import importlib
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import pcsr  # noqa: E402

import common as C  # noqa: E402

FIGURES = {
    1: "fig01_architecture",
    2: "fig02_five_priors",
    3: "fig03_plane",
    4: "fig04_profiles",
    5: "fig05_antonyms",
    6: "fig06_scale",
    7: "fig07_mode_direction",
    8: "fig08_atoms",
    9: "fig09_cost",
    10: "fig10_fit_landscape",
    11: "fig11_network",
}


def refit(F):
    """Each class's located full-network fit, as Appendix F's F.2-F.3 compute it."""
    fits = {}
    for cls in F.CLASSES_F:
        best = max((F.class_r_squared(cls, n, lam, "model")[0], n, lam)
                   for n in F.N_LADDER_F for lam in F.LAMBDA_LADDER_F)
        f = F.locate_fit(cls, "model", best[1], best[2])
        fits[cls] = (f["n"], f["lam"])
    return fits


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", nargs="*", type=int, help="figure numbers to draw")
    parser.add_argument("--data-root", default=None, help="folder that contains data/xiang_2022/")
    parser.add_argument("--refit", action="store_true", help="recompute the located (n, Lambda) fits")
    parser.add_argument("--no-z", dest="with_z", action="store_false",
                        help="skip the supplementary plane at five half-widths (fig03s)")
    parser.add_argument("--verbose", action="store_true", help="print the values each figure shows")
    args = parser.parse_args(argv)

    if args.data_root:
        os.environ["PCSR_DATA_ROOT"] = os.path.abspath(args.data_root)
    F = C.appf()
    print("pcsr from", os.path.dirname(pcsr.__file__))
    print("Appendix F data:", "found" if F else "missing")
    args.fits = None
    if args.refit and F:
        args.fits = refit(F)
        print("located fits:", args.fits)

    for number in args.only or sorted(FIGURES):
        module = importlib.import_module(FIGURES[number])
        start = time.time()
        paths = module.make(args)
        status = ", ".join(os.path.relpath(p, HERE) for p in paths) or "skipped"
        print(f"Fig. {number:>2}  {time.time() - start:5.1f} s  {status}")


if __name__ == "__main__":
    main()
