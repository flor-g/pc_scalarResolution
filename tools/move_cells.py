"""One-off move of main.ipynb's code cells into the package src/pcsr/ (10 December 2026).

Kept as the record of how the modules were made. It is not to be run: it would overwrite grid.py,
priors.py and network.py with the notebook's PyTorch code, and its --check fails, since the code
has been ported to NumPy and C since.

The move changes no statement. It reads main.ipynb at a git revision (default efbd587) and writes:

- src/pcsr/grid.py, priors.py, network.py: code cell 1, split at its own numbered sections
  (1-2 the grid and the lexicon, 3 the base world priors, 4 the network, with the stopping
  tolerance that the network uses);
- src/pcsr/reports/<name>.py: each other code cell, whole. The statements that ran the cell's
  reports ("drivers") move, in their order, into a function `run(network, ...)` at the end of the
  module, together with the comment lines directly above them. Everything else stays where it was.

Three mechanical additions make the links between cells explicit:

1. imports, generated from the names each cell used but did not define (found with `symtable`);
2. in `run`, a `global` statement for every name a driver binds, so the moved statements bind the
   same module-level names they bound in the notebook;
3. the objects that crossed cells as globals become arguments: `network` (the notebook's
   `evaluation_network`, built once by code cell 2's first driver, which `run`'s argument replaces),
   `prior_rows` (code cell 2 -> 2b) and `sweep_grids` (code cell 4 -> C). `run` returns the ones a
   later report needs.

With --check, nothing is written. The move is redone in memory and compared with the files on
disk, and then the code on disk is compared with the cells, statement by statement, by AST: each
module's own statements and each `run`'s moved statements must equal the cell's, in order, once the
additions above are set aside. Every comment line of a cell must also appear in its module.

Run from anywhere: python tools/move_cells.py [--rev REV] [--check]
"""

import argparse
import ast
import builtins
import json
import subprocess
import symtable
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "src" / "pcsr"
DEFAULT_REV = "efbd587"

# Report modules: name, cell index, the string the cell starts with, docs file, short command name.
REPORTS = [
    ("tc4_evaluation", 7, "# === Code Cell 2:", "tc4"),
    ("tc4b_strong_lambda", 9, "# === Code Cell 2b:", "tc4b"),
    ("tc5_probes", 11, "# === Code Cell 3:", "tc5"),
    ("tc6_lambda_alpha_sweep", 13, "# === Code Cell 4:", "tc6"),
    ("appa_threshold", 15, "# === Code Cell A:", "appa"),
    ("appb_gain", 17, "# === Code Cell B:", "appb"),
    ("appc_utility_basis", 19, "# === Code Cell C:", "appc"),
    ("appd_exclusion", 21, "# === Code Cell D:", "appd"),
    ("appf_xiang", 23, "# === Code Cell F:", "appf"),
    ("appg_complexity", 25, "# === Code Cell G:", "appg"),
]
DOCS_OF = {"tc4_evaluation": "tc4_evaluation", "tc4b_strong_lambda": "tc4b_strong_lambda",
           "tc5_probes": "tc5_after_evaluation", "tc6_lambda_alpha_sweep": "tc6_lambda_alpha_sweep",
           "appa_threshold": "appa_threshold", "appb_gain": "appb_gain",
           "appc_utility_basis": "appc_utility_basis", "appd_exclusion": "appd_exclusion",
           "appf_xiang": "appf_xiang", "appg_complexity": "appg_complexity"}
TITLE_OF = {"tc4_evaluation": "Code cell 2: the evaluation of Text cell 4",
            "tc4b_strong_lambda": "Code cell 2b: Part D at a strong Lambda (Text cell 4b)",
            "tc5_probes": "Code cell 3: the probes reported in Text cell 5",
            "tc6_lambda_alpha_sweep": "Code cell 4: the Lambda x alpha sweep (Text cell 6)",
            "appa_threshold": "Code cell A: the numbers Appendix A quotes",
            "appb_gain": "Code cell B: the numbers Appendix B quotes",
            "appc_utility_basis": "Code cell C: the numbers Appendix C quotes",
            "appd_exclusion": "Code cell D: the numbers Appendix D quotes",
            "appf_xiang": "Code cell F: the scale classes against Xiang et al. (2022), Appendix F",
            "appg_complexity": "Code cell G: the numbers Appendix G quotes"}

# The first line of each driver statement, in the cell's own line numbering. Checked below: each
# must start a top-level statement that is neither a definition nor an import.
DRIVERS = {
    7: [1708, 1710, 1711, 1712, 1713, 1714, 1715, 1716, 1717, 1718, 1723, 1798],
    9: [238, 243, 349, 350],
    11: [267, 268, 425, 426, 580],
    13: [759, 760, 761, 762, 763, 764],
    15: [752, 753, 754, 755, 756, 757, 758],
    17: [226, 227, 228],
    19: [323, 324],
    21: [328, 329],
    23: [1189],
    25: [192],
}
# Code cell 2's first driver builds the network every later cell reads; `run`'s argument replaces it.
NETWORK_BUILDER = (7, 1708, "evaluation_network = LexicalPredictiveCodingNetwork()")

# Objects that crossed cells as globals: name -> (producing module, run's keyword in the consumer).
PASSED = {"prior_rows": ("tc4_evaluation", "base_prior_rows"),
          "sweep_grids": ("tc6_lambda_alpha_sweep", "lambda_alpha_grids")}
CONSUMES = {"tc4b_strong_lambda": ["prior_rows"], "appc_utility_basis": ["sweep_grids"]}
PRODUCES = {"tc4_evaluation": ["prior_rows"], "tc6_lambda_alpha_sweep": ["sweep_grids"]}

# Code cell 1 (index 5), split by line ranges of the cell, inclusive.
CELL1 = 5
CELL1_SPLIT = {
    "grid": [(10, 15), (47, 115)],
    "priors": [(117, 189)],
    "network": [(1, 9), (17, 44), (191, None)],
}
CELL1_DOC = {
    "grid": "The grid over zeta and the lexicon: code cell 1, Secs. 1-2 (docs/tc3_network.md).",
    "priors": "The base world priors ell_0: code cell 1, Sec. 3 (docs/tc3_network.md).",
    "network": ("The three-level network and its stopping tolerance: code cell 1, Sec. 4 "
                "(docs/tc3_network.md)."),
}
MODULES_IMPORTED = {"math", "torch", "time", "np", "csv", "os", "itertools"}
IMPORT_LINE = {"np": "import numpy as np"}


def load(rev):
    raw = subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:main.ipynb"],
                         check=True, capture_output=True).stdout
    return json.loads(raw)


def source(cell):
    s = cell["source"]
    return "".join(s) if isinstance(s, list) else s


def defined_names(tree):
    """Names a module binds at top level."""
    out = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)):
            out.add(node.name)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            out |= {(a.asname or a.name).split(".")[0] for a in node.names}
        else:
            out |= bound_here(node)
    return out


def bound_here(node):
    """Names a top-level statement binds in its own (module) scope, not in nested scopes."""
    out = set()
    stack = [node]
    while stack:
        n = stack.pop()
        if isinstance(n, ast.Name) and isinstance(n.ctx, (ast.Store, ast.Del)):
            out.add(n.id)
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.add(n.name)
            stack.extend(n.decorator_list)
            continue
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            out |= {(a.asname or a.name).split(".")[0] for a in n.names}
        elif isinstance(n, ast.ExceptHandler) and n.name:
            out.add(n.name)
        if isinstance(n, (ast.Lambda, ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            continue
        stack.extend(ast.iter_child_nodes(n))
    return out


def free_names(src):
    """Names the code reads from the module's globals but never binds there (symtable)."""
    top = symtable.symtable(src, "<cell>", "exec")
    bound, read = set(), set()
    for s in top.get_symbols():
        if s.is_assigned() or s.is_imported() or s.is_namespace():
            bound.add(s.get_name())
        if s.is_referenced():
            read.add(s.get_name())
    stack = list(top.get_children())
    while stack:
        t = stack.pop()
        for s in t.get_symbols():
            if s.is_global() and s.is_referenced():
                read.add(s.get_name())
            if s.is_declared_global() and s.is_assigned():
                bound.add(s.get_name())
        stack.extend(t.get_children())
    return read - bound - set(dir(builtins))


def lines_in(src, ranges):
    lines = src.split("\n")
    parts = ["\n".join(lines[a - 1:(b if b is not None else len(lines))]).strip("\n")
             for a, b in ranges]
    return "\n\n\n".join(parts) + "\n"


def import_block(names, provider):
    """`import x` for modules, then `from pcsr.<m> import ...` grouped by providing module."""
    plain = sorted(IMPORT_LINE.get(n, f"import {n}") for n in names if n in MODULES_IMPORTED)
    by_mod = {}
    for n in sorted(names - MODULES_IMPORTED):
        assert n in provider, f"no earlier cell defines {n}"
        by_mod.setdefault(provider[n], []).append(n)
    froms = []
    for mod in sorted(by_mod, key=lambda m: ORDER.index(m)):
        joined = ", ".join(by_mod[mod])
        line = f"from pcsr.{mod} import {joined}"
        if len(line) > 99:
            body = "".join(f"    {n},\n" for n in by_mod[mod])
            line = f"from pcsr.{mod} import (\n{body})"
        froms.append(line)
    return plain, froms


ORDER = ["grid", "priors", "network"] + [f"reports.{r[0]}" for r in REPORTS]


def insert_after_imports(src, plain, froms):
    """Put generated imports after the cell's own top-level imports at its head, or after its
    leading comment block when it has none there."""
    tree = ast.parse(src)
    lines = src.split("\n")
    last = None
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            last = node.end_lineno
        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue
        else:
            break
    have = {(a.asname or a.name).split(".")[0] for n in tree.body[:]
            if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names}
    plain = [p for p in plain if p.split()[-1] not in have]
    block = plain + froms
    if not block:
        return src
    if last is None:
        k = 0
        while k < len(lines) and lines[k].startswith("#"):
            k += 1
        new = lines[:k] + [""] + block + lines[k:]
    else:
        new = lines[:last] + block + lines[last:]
    return "\n".join(new)


def split_drivers(src, starts):
    """Return (module text without drivers, list of driver chunks with their comments)."""
    tree = ast.parse(src)
    lines = src.split("\n")
    by_start = {n.lineno: n for n in tree.body}
    prev_end = {}
    for a, b in zip(tree.body, tree.body[1:]):
        prev_end[b.lineno] = a.end_lineno
    take = set()
    for s in starts:
        node = by_start.get(s)
        assert node is not None, f"line {s} starts no top-level statement"
        assert not isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom)), s
        first = s
        lo = prev_end.get(s, 0) + 1
        while first - 1 >= lo and (lines[first - 2].strip() == "" or lines[first - 2].lstrip().startswith("#")):
            first -= 1
        take.update(range(first, node.end_lineno + 1))
    kept, moved = [], []
    for i, line in enumerate(lines, start=1):
        (moved if i in take else kept).append(line)
    # The drivers that follow one another are one block; blocks are kept in order.
    return "\n".join(kept), [lines[i - 1] for i in sorted(take)]


def tidy(text):
    """Collapse runs of more than two blank lines left by the removed drivers; end with one newline."""
    out, blank = [], 0
    for line in text.split("\n"):
        blank = blank + 1 if line.strip() == "" else 0
        if blank <= 2:
            out.append(line)
    return "\n".join(out).strip("\n") + "\n"


def build(nb):
    cells = nb["cells"]
    files = {}
    provider = {}

    # ---- code cell 1 ----
    c1 = source(cells[CELL1])
    assert c1.startswith("# === code cell 1:")
    units = {}
    for mod, ranges in CELL1_SPLIT.items():
        units[mod] = lines_in(c1, ranges)
    for mod in ["grid", "priors", "network"]:
        tree = ast.parse(units[mod])
        need = free_names(units[mod])
        plain, froms = import_block(need, provider)
        body = insert_after_imports(units[mod], plain, froms)
        files[f"src/pcsr/{mod}.py"] = f'"""{CELL1_DOC[mod]}"""\n\n' + tidy(body)
        for n in defined_names(tree):
            if n not in MODULES_IMPORTED:
                provider.setdefault(n, mod)
    files["src/pcsr/network.py"] += (
        "\n\ndef default_network():\n"
        '    """The network every report evaluates: code cell 2\'s `evaluation_network`."""\n'
        "    return LexicalPredictiveCodingNetwork()\n")

    # ---- the report cells ----
    for name, i, head, short in REPORTS:
        src = source(cells[i])
        assert src.startswith(head), (i, head)
        tree = ast.parse(src)
        need = free_names(src) - {"evaluation_network"} - set(PASSED)
        plain, froms = import_block(need, provider)
        kept, moved = split_drivers(src, DRIVERS[i])
        kept = insert_after_imports(kept, plain, froms)

        driver_nodes = [n for n in tree.body if n.lineno in DRIVERS[i]]
        bound = set()
        for n in driver_nodes:
            bound |= bound_here(n)
        consumes = CONSUMES.get(name, [])
        produces = PRODUCES.get(name, [])
        glob = sorted(bound | {"evaluation_network"} | set(consumes))
        assert "network" not in glob and not any(PASSED[c][1] in glob for c in consumes)

        moved_text = "\n".join(moved).strip("\n")
        if i == NETWORK_BUILDER[0]:
            assert moved_text.count(NETWORK_BUILDER[2]) == 1
            moved_text = moved_text.replace(NETWORK_BUILDER[2], "evaluation_network = network")
        params = "network" + "".join(f", *, {PASSED[c][1]}" if k == 0 else f", {PASSED[c][1]}"
                                     for k, c in enumerate(consumes))
        g = ", ".join(glob)
        gl = f"    global {g}"
        if len(gl) > 99:
            import textwrap
            gl = "\n".join(textwrap.wrap(g, 95, initial_indent="    global ",
                                         subsequent_indent="    global ")).replace(",\n", "\n")
            gl = "\n".join(l.rstrip(",") for l in gl.split("\n"))
        head_lines = [
            "",
            "",
            f"def run({params}):",
            f'    """Run the cell\'s reports on `network`, printing what the notebook printed."""',
            gl,
        ]
        if i != NETWORK_BUILDER[0]:
            head_lines.append("    evaluation_network = network")
        for c in consumes:
            head_lines.append(f"    {c} = {PASSED[c][1]}")
        body = [("    " + l) if l.strip() else "" for l in moved_text.split("\n")]
        tail = []
        if produces:
            tail.append("    return {" + ", ".join(f'"{p}": {p}' for p in produces) + "}")
        doc = (f'"""{TITLE_OF[name]} (docs/{DOCS_OF[name]}.md).\n\n'
               f'Run: python -m pcsr run {short}\n"""\n\n')
        text = doc + tidy(kept).rstrip("\n") + "\n" + "\n".join(head_lines + body + tail) + "\n"
        files[f"src/pcsr/reports/{name}.py"] = text
        for n in defined_names(tree) - bound:
            if n not in MODULES_IMPORTED:
                provider.setdefault(n, f"reports.{name}")

    files["src/pcsr/reports/__init__.py"] = '"""One module per code cell of the notebook, each with `run`."""\n'
    return files


# ---- the check ----------------------------------------------------------------------------

def dumps(nodes):
    return [ast.dump(n) for n in nodes]


def without_imports(nodes):
    return [n for n in nodes if not isinstance(n, (ast.Import, ast.ImportFrom))]


def imports_kept(want, got):
    """Every import of the cell's is still in the module (the move only adds imports)."""
    have = {ast.dump(n) for n in got if isinstance(n, (ast.Import, ast.ImportFrom))}
    return all(ast.dump(n) in have for n in want if isinstance(n, (ast.Import, ast.ImportFrom)))


def check_against_cells(nb, files):
    cells = nb["cells"]
    bad = []
    # Code cell 1: each unit's statements equal the cell's statements in its line ranges.
    c1 = source(cells[CELL1])
    c1_tree = ast.parse(c1)
    covered = []
    for mod, ranges in CELL1_SPLIT.items():
        want = [n for n in c1_tree.body
                if any(a <= n.lineno <= (b or 10 ** 9) for a, b in ranges)]
        covered += want
        got = ast.parse(files[f"src/pcsr/{mod}.py"]).body[1:]     # the module docstring
        if mod == "network":
            assert isinstance(got[-1], ast.FunctionDef) and got[-1].name == "default_network"
            got = got[:-1]
        if dumps(without_imports(got)) != dumps(without_imports(want)) or not imports_kept(want, got):
            bad.append(f"src/pcsr/{mod}.py: statements differ from code cell 1's")
    if sorted(dumps(covered)) != sorted(dumps(c1_tree.body)):
        bad.append("code cell 1: the split does not cover every statement exactly once")

    for name, i, _, _ in REPORTS:
        src = source(cells[i])
        tree = ast.parse(src)
        want_kept = [n for n in tree.body if n.lineno not in DRIVERS[i]]
        want_moved = [n for n in tree.body if n.lineno in DRIVERS[i]]
        text = files[f"src/pcsr/reports/{name}.py"]
        body = ast.parse(text).body[1:]                           # the module docstring
        run = body[-1]
        assert isinstance(run, ast.FunctionDef) and run.name == "run", name
        own = body[:-1]
        if dumps(without_imports(own)) != dumps(without_imports(want_kept)) or not imports_kept(want_kept, own):
            bad.append(f"{name}: module statements differ from cell {i}'s")
        stmts = run.body[1:]                                      # run's docstring
        assert isinstance(stmts[0], ast.Global), name
        while isinstance(stmts[0], ast.Global):                   # wrapped over several lines
            stmts = stmts[1:]
        if isinstance(stmts[-1], ast.Return):
            stmts = stmts[:-1]
        if i == NETWORK_BUILDER[0]:
            want_moved = [ast.parse("evaluation_network = network").body[0]
                          if n.lineno == NETWORK_BUILDER[1] else n for n in want_moved]
        else:
            stmts = stmts[1:]                                     # evaluation_network = network
        stmts = stmts[len(CONSUMES.get(name, [])):]               # the passed objects
        if dumps(stmts) != dumps(want_moved):
            bad.append(f"{name}: run's statements differ from cell {i}'s drivers")
        comments = [l.strip() for l in src.split("\n") if l.strip().startswith("#")]
        have = {l.strip() for l in text.split("\n")}
        missing = [c for c in comments if c not in have]
        if missing:
            bad.append(f"{name}: {len(missing)} comment line(s) lost, e.g. {missing[0][:60]}")
    c1_comments = [l.strip() for l in c1.split("\n") if l.strip().startswith("#")]
    have = {l.strip() for m in ("grid", "priors", "network") for l in files[f"src/pcsr/{m}.py"].split("\n")}
    if any(c not in have for c in c1_comments):
        bad.append("code cell 1: comment lines lost")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rev", default=DEFAULT_REV)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    nb = load(args.rev)
    files = build(nb)
    if args.check:
        bad = []
        for rel, text in files.items():
            p = ROOT / rel
            if not p.exists():
                bad.append(f"missing: {rel}")
            elif p.read_text(encoding="utf-8") != text:
                bad.append(f"differs from the move: {rel}")
        on_disk = {rel: (ROOT / rel).read_text(encoding="utf-8") for rel in files if (ROOT / rel).exists()}
        if len(on_disk) == len(files):
            bad += check_against_cells(nb, on_disk)
        for b in bad:
            print(b)
        print(f"{len(files)} modules checked against main.ipynb at {args.rev}: "
              f"{'FAIL' if bad else 'the move changes no statement'}")
        sys.exit(1 if bad else 0)
    for rel, text in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    print(f"wrote {len(files)} modules from main.ipynb at {args.rev}")


if __name__ == "__main__":
    main()
