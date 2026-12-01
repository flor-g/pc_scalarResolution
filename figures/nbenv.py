"""Load the definitions of main.ipynb without running its reports.

Every code cell of the notebook defines functions and constants and then runs long
reports (sweeps, printed tables, the notebook's own plots). The figures need only the
definitions: the network class, the criteria, the priors and the data readers of
Appendix F. This loader executes each code cell statement by statement and skips

* bare expression statements (the report calls),
* top-level ``try`` blocks (the notebook's own plotting),
* assignments whose right-hand side calls a report-like function
  (``demonstrate``, ``*_report``, ``*_probe``, ``*_sweep``, ``*_summary`` ...).

Everything else, including ``evaluation_network = LexicalPredictiveCodingNetwork()``
and Appendix F's reading of the Xiang et al. (2022) items, runs as in the notebook.

Appendix F reads ``data/xiang_2022/xiang_items.csv`` and ``Expt2.adjTVJ.csv``
relative to the notebook. Pass ``data_root`` (the folder that contains ``data/``) if
the notebook is run from elsewhere. If the files are absent, the quantifier figures
still work and ``ns["DATA_AVAILABLE"]`` is False.
"""

import ast
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_NOTEBOOK = os.path.join(HERE, os.pardir, "main.ipynb")

_DROP_CALL = re.compile(
    r"(report|probe|sweep|summary|dependence|demonstrate|^check_|sensitivity"
    r"|^override_threshold$|^plot_)"
)
_DATA_NAMES = ("XIANG_CSV", "EXPT2_CSV")


def _called_name(node):
    func = node.func
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return ""


def _keep(node):
    if isinstance(node, (ast.Expr, ast.Try)):
        return False
    if isinstance(node, (ast.Assign, ast.AnnAssign)) and isinstance(node.value, ast.Call):
        return not _DROP_CALL.search(_called_name(node.value))
    return True


def load(notebook=DEFAULT_NOTEBOOK, data_root=None, verbose=False):
    """Return a namespace dict holding the notebook's definitions."""
    notebook = os.path.abspath(notebook)
    data_root = os.path.abspath(data_root or os.path.dirname(notebook))
    with open(notebook, encoding="utf-8") as handle:
        cells = [c for c in json.load(handle)["cells"] if c["cell_type"] == "code"]

    ns = {"__name__": "main_ipynb"}
    missing = []
    for index, cell in enumerate(cells):
        tree = ast.parse("".join(cell["source"]))
        for node in tree.body:
            if not _keep(node):
                continue
            code = compile(ast.Module(body=[node], type_ignores=[]),
                           f"<main.ipynb code cell {index}>", "exec")
            try:
                exec(code, ns)
            except FileNotFoundError as error:      # Appendix F's data files
                missing.append(str(error))
                continue
            for name in _DATA_NAMES:                # make the data paths absolute
                path = ns.get(name)
                if isinstance(path, str) and not os.path.isabs(path):
                    ns[name] = os.path.join(data_root, path)
    ns["DATA_AVAILABLE"] = bool(ns.get("xiang_items")) and os.path.exists(ns.get("EXPT2_CSV", ""))
    ns["MISSING_DATA"] = missing
    if verbose:
        print(f"loaded {len(cells)} code cells from {notebook}")
        print("Appendix F data:", "found" if ns["DATA_AVAILABLE"] else f"missing ({missing})")
    return ns
