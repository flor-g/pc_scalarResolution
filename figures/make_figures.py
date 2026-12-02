"""Draw the paper's figures from main.ipynb's definitions.

Usage, from thesis/ or thesis/figures/:

    python figures/make_figures.py                  # every figure the data allow
    python figures/make_figures.py --only 2 3 7     # selected figures
    python figures/make_figures.py --data-root DIR  # DIR contains data/xiang_2022/
    python figures/make_figures.py --refit          # recompute the located fits (Figs. 4, 10)
    python figures/make_figures.py --refresh        # recompute the cached Lambda x alpha planes

Output: figures/out/figNN_*.pdf and .png. The Lambda x alpha planes are cached in
figures/out/cache/ (a few seconds each; delete the folder or pass --refresh after changing
the notebook).
"""

import argparse
import importlib
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import common as C  # noqa: E402
import nbenv  # noqa: E402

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


def refit(ns):
    """Each class's located full-network fit, as Appendix F's F.2-F.3 compute it."""
    fits = {}
    for cls in ns["CLASSES_F"]:
        best = max((ns["class_r_squared"](cls, n, lam, "model")[0], n, lam)
                   for n in ns["N_LADDER_F"] for lam in ns["LAMBDA_LADDER_F"])
        f = ns["locate_fit"](cls, "model", best[1], best[2])
        fits[cls] = (f["n"], f["lam"])
    return fits


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--only", nargs="*", type=int, help="figure numbers to draw")
    parser.add_argument("--notebook", default=nbenv.DEFAULT_NOTEBOOK)
    parser.add_argument("--data-root", default=None, help="folder that contains data/xiang_2022/")
    parser.add_argument("--refit", action="store_true", help="recompute the located (n, Lambda) fits")
    parser.add_argument("--refresh", action="store_true", help="recompute cached planes")
    parser.add_argument("--no-z", dest="with_z", action="store_false",
                        help="skip the supplementary plane at five half-widths (fig03s)")
    parser.add_argument("--verbose", action="store_true", help="print the values each figure shows")
    args = parser.parse_args(argv)

    ns = nbenv.load(args.notebook, data_root=args.data_root, verbose=True)
    if args.refresh:
        for Z in (5.0, 6.0, 7.0, 8.0, 10.0):
            C.plane(ns, Z=Z, refresh=True)
    args.fits = None
    if args.refit and ns["DATA_AVAILABLE"]:
        args.fits = refit(ns)
        print("located fits:", args.fits)

    for number in args.only or sorted(FIGURES):
        module = importlib.import_module(FIGURES[number])
        start = time.time()
        paths = module.make(ns, args)
        status = ", ".join(os.path.relpath(p, HERE) for p in paths) or "skipped"
        print(f"Fig. {number:>2}  {time.time() - start:5.1f} s  {status}")


if __name__ == "__main__":
    main()
