"""python -m pcsr run [all | REPORT ...] [--plots]

Runs the reports in the notebook's order, on one network built once (`default_network`). Each
report's printed text goes to the terminal and to results/<name>.txt, and the numbers it records
(`pcsr.numbers.record`) to its entry in results/numbers.json; the entries of reports not run are
kept. Three reports return the figures they draw (`pcsr.plots`, the notebook's eight inline
plots): with --plots they are saved to figures/diagnostics/<name>_plot<k>.png, and without it they
are closed unsaved.

Two reports read an object another report computes: tc4b reads code cell 2's `prior_rows`, and
appc reads code cell 4's `sweep_grids`. When the producing report is not part of the run, the
object is computed by the same call, with its printing discarded.

REPORT is one of: tc4 tc4b tc5 tc6 appa appb appc appd appf appg.
"""

import argparse
import contextlib
import importlib
import io
import sys
import time
from pathlib import Path

from pcsr import numbers

ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "results"
DIAGNOSTICS = ROOT / "figures" / "diagnostics"

REPORTS = [
    ("tc4", "tc4_evaluation"),
    ("tc4b", "tc4b_strong_lambda"),
    ("tc5", "tc5_probes"),
    ("tc6", "tc6_lambda_alpha_sweep"),
    ("appa", "appa_threshold"),
    ("appb", "appb_gain"),
    ("appc", "appc_utility_basis"),
    ("appd", "appd_exclusion"),
    ("appf", "appf_xiang"),
    ("appg", "appg_complexity"),
]
# report -> {object it reads: run's keyword}
CONSUMES = {"tc4b_strong_lambda": {"prior_rows": "base_prior_rows"},
            "appc_utility_basis": {"sweep_grids": "lambda_alpha_grids"}}


def produce(name, network):
    """Compute an object a report reads, as its producing report computes it, without printing."""
    with contextlib.redirect_stdout(io.StringIO()):
        if name == "prior_rows":
            from pcsr.reports.tc4_evaluation import base_prior_sweep
            return base_prior_sweep(network)
        if name == "sweep_grids":
            from pcsr.reports.tc6_lambda_alpha_sweep import lambda_alpha_sweep
            return lambda_alpha_sweep(network)
    raise KeyError(name)


class Tee(io.TextIOBase):
    def __init__(self, *streams):
        self.streams = streams

    def write(self, text):
        for s in self.streams:
            s.write(text)
        return len(text)

    def flush(self):
        for s in self.streams:
            s.flush()


def use_agg():
    """Draw off screen; without matplotlib the reports print that they skip their figures."""
    try:
        import matplotlib
    except ImportError:
        return
    matplotlib.use("Agg")


def save_figures(figures, name, save):
    """Save a report's figures to figures/diagnostics/<name>_plot<k>.png if asked; close them."""
    if not figures:
        return
    import matplotlib.pyplot as plt

    for k, figure in enumerate(figures, 1):
        if save:
            DIAGNOSTICS.mkdir(parents=True, exist_ok=True)
            figure.savefig(DIAGNOSTICS / f"{name}_plot{k}.png", bbox_inches="tight")
        plt.close(figure)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m pcsr", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run", help="run reports and write results/<name>.txt")
    run.add_argument("reports", nargs="*", default=["all"],
                     help="all, or any of: " + " ".join(s for s, _ in REPORTS))
    run.add_argument("--plots", action="store_true",
                     help="save the reports' figures to figures/diagnostics/")
    args = ap.parse_args(argv)

    known = dict(REPORTS)
    wanted = [s for s, _ in REPORTS] if "all" in args.reports else args.reports
    unknown = [w for w in wanted if w not in known]
    if unknown:
        ap.error(f"unknown report(s): {' '.join(unknown)}")
    selected = [(s, n) for s, n in REPORTS if s in wanted]

    use_agg()
    from pcsr.network import default_network

    network = default_network()
    passed = {}
    recorded = {}
    RESULTS.mkdir(exist_ok=True)
    for short, name in selected:
        module = importlib.import_module(f"pcsr.reports.{name}")
        kwargs = {}
        for obj, keyword in CONSUMES.get(name, {}).items():
            if obj not in passed:
                print(f"pcsr: computing {obj} for {short}, its printing discarded", file=sys.stderr)
                passed[obj] = produce(obj, network)
            kwargs[keyword] = passed[obj]
        buffer = io.StringIO()
        start = time.time()
        with contextlib.redirect_stdout(Tee(sys.stdout, buffer)), numbers.collect() as store:
            out = module.run(network, **kwargs)
        recorded[name] = store
        out = dict(out or {})
        save_figures(out.pop("figures", []), name, args.plots)
        passed.update(out)
        text = buffer.getvalue()
        path = RESULTS / f"{name}.txt"
        path.write_text(text, encoding="utf-8")
        shown = path.relative_to(ROOT) if path.is_relative_to(ROOT) else path
        print(f"pcsr: {short} -> {shown} ({text.count(chr(10))} lines, "
              f"{time.time() - start:.0f} s)", file=sys.stderr)
    numbers.write(recorded, [name for _, name in REPORTS])
    count = sum(1 for store in recorded.values() if store)
    print(f"pcsr: numbers of {count} report(s) -> {numbers.NUMBERS.relative_to(ROOT)}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
