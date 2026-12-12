"""One-off move of main.ipynb out of the notebook format (10 December 2026).

Kept as the record of how docs/ and results/baseline/ were made. Run it only with --check: docs/ has
been edited and its files renamed since, so without --check it would overwrite docs/README.md and
docs/references.md with the notebook's text. --check therefore reports docs/ as different, and it
still verifies results/baseline/ against the notebook.

Reads main.ipynb as stored at a git revision (default efbd587, the profiled notebook) and writes:

- docs/<name>.md: each text cell's source, verbatim, except one rewrite: a link to an anchor
  that now sits in another file, `](#id)`, becomes `](<file>.md#id)`. Text
  cell 2 and the pseudocode cell are joined by one blank line into one file. Each file ends with a
  single newline.
- results/baseline/<name>.txt: each code cell's stored stdout, verbatim, the streams concatenated
  in order.
- results/baseline/<name>_plot<k>.png: each stored inline plot, decoded from the notebook.
- results/baseline/manifest.json: the source revision and blob, and for each output file its
  cell, sha256 and line count, and where each plot sat in the text.

With --check, nothing is written: the extraction is redone in memory and compared with the files
on disk, byte for byte and word for word, and each docs file with its links undone is compared
with its cells, byte for byte. The exit status is 1 on any difference.

Run from anywhere: python tools/extract_notebook.py [--rev REV] [--check]
"""

import argparse
import base64
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BASELINE = ROOT / "results" / "baseline"
DEFAULT_REV = "efbd587"
CELL_COUNT = 27

# Text cells: docs file -> notebook cell indices, each with a string its source must start with.
TEXT_CELLS = [
    ("README.md", [(0, '# <a id="toc" name="toc"></a>Table of contents')]),
    ("tc1_scalar_inference.md", [(1, '# <a id="tc1" name="tc1"></a>Text cell 1')]),
    ("tc2_bogacz_construction.md", [(2, '## <a id="tc2" name="tc2"></a>Text cell 2'),
                                    (3, '<a id="pseudocode" name="pseudocode"></a>')]),
    ("tc3_network.md", [(4, '## <a id="tc3" name="tc3"></a>Text Cell 3')]),
    ("tc4_evaluation.md", [(6, '## <a id="tc4" name="tc4"></a>Text cell 4')]),
    ("tc4b_strong_lambda.md", [(8, '## <a id="tc4b" name="tc4b"></a>Text cell 4b')]),
    ("tc5_after_evaluation.md", [(10, '## <a id="tc5" name="tc5"></a>Text cell 5')]),
    ("tc6_lambda_alpha_sweep.md", [(12, '## <a id="tc6" name="tc6"></a>Text cell 6')]),
    ("appa_threshold.md", [(14, '## <a id="appa" name="appa"></a>Appendix A')]),
    ("appb_gain.md", [(16, '## <a id="appb" name="appb"></a>Appendix B')]),
    ("appc_utility_basis.md", [(18, '## <a id="appc" name="appc"></a>Appendix C')]),
    ("appd_exclusion.md", [(20, '## <a id="appd" name="appd"></a>Appendix D')]),
    ("appf_xiang.md", [(22, '## <a id="appf" name="appf"></a>Appendix F')]),
    ("appg_complexity.md", [(24, '## <a id="appg" name="appg"></a>Appendix G')]),
    ("references.md", [(26, '# <a id="references" name="references"></a>References')]),
]

# Code cells with stored outputs: base name -> cell index, and the string its source starts with.
# Code cell 1 (index 5) defines the model and prints nothing. The names are the reports' present ones
# (11 December 2026); those of TEXT_CELLS are the first ones, since docs/ has been edited since.
CODE_CELLS = [
    ("ts4_evaluation", 7, "# === Code Cell 2:"),
    ("ts5_strong_lambda", 9, "# === Code Cell 2b:"),
    ("ts6_probes", 11, "# === Code Cell 3:"),
    ("ts7_lambda_alpha_sweep", 13, "# === Code Cell 4:"),
    ("ts8_threshold", 15, "# === Code Cell A:"),
    ("ts9_gain", 17, "# === Code Cell B:"),
    ("tsa_utility_basis", 19, "# === Code Cell C:"),
    ("tsb_exclusion", 21, "# === Code Cell D:"),
    ("tsc_xiang", 23, "# === Code Cell F:"),
    ("tsd_complexity", 25, "# === Code Cell G:"),
]
SILENT_CODE_CELLS = [(5, "# === code cell 1:")]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load(rev):
    blob = subprocess.run(["git", "-C", str(ROOT), "rev-parse", f"{rev}:main.ipynb"],
                          check=True, capture_output=True, text=True).stdout.strip()
    raw = subprocess.run(["git", "-C", str(ROOT), "cat-file", "blob", blob],
                         check=True, capture_output=True).stdout
    commit = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", f"{rev}^{{commit}}"],
                            check=True, capture_output=True, text=True).stdout.strip()
    return json.loads(raw), commit, blob


def source(cell):
    s = cell["source"]
    return "".join(s) if isinstance(s, list) else s


ANCHOR = re.compile(r'id="([^"]+)"')
LOCAL_LINK = re.compile(r"\]\(#([^)\s]+)\)")


def raw_docs(cells):
    """{docs file name: its cells' sources joined, before any link is rewritten}."""
    out = {}
    for name, parts in TEXT_CELLS:
        texts = [source(cells[i]) for i, _ in parts]
        for t in texts:
            assert not t.endswith("\n"), "a cell ending in a newline would change the joining rule"
        out[name] = "\n\n".join(texts) + "\n"
    return out


def rewrite_links(docs):
    """Point each `](#id)` whose anchor sits in another file at that file."""
    home = {}
    for name, text in docs.items():
        for a in ANCHOR.findall(text):
            assert a not in home, f"anchor {a} in {home[a]} and {name}"
            home[a] = name

    def target(name):
        def sub(m):
            a = m.group(1)
            assert a in home, f"{name}: link to #{a}, which no file defines"
            return m.group(0) if home[a] == name else f"]({home[a]}#{a})"
        return sub

    return {name: LOCAL_LINK.sub(target(name), text) for name, text in docs.items()}


def undo_links(text):
    return re.sub(r"\]\([A-Za-z0-9_]+\.md#", "](#", text)


def check_cell_map(cells):
    """Fail loudly if the cell map no longer holds: count, types, and opening strings."""
    assert len(cells) == CELL_COUNT, f"{len(cells)} cells, expected {CELL_COUNT}"
    seen = set()
    for _, parts in TEXT_CELLS:
        for i, head in parts:
            assert cells[i]["cell_type"] == "markdown", (i, cells[i]["cell_type"])
            assert source(cells[i]).startswith(head), (i, head, source(cells[i])[:80])
            assert "attachments" not in cells[i], f"cell {i} has attachments"
            seen.add(i)
    for _, i, head in CODE_CELLS + [(None, *c) for c in SILENT_CODE_CELLS]:
        assert cells[i]["cell_type"] == "code", (i, cells[i]["cell_type"])
        assert source(cells[i]).startswith(head), (i, head, source(cells[i])[:80])
        seen.add(i)
    assert seen == set(range(CELL_COUNT)), sorted(set(range(CELL_COUNT)) - seen)
    for i, _ in SILENT_CODE_CELLS:
        assert not cells[i].get("outputs"), f"cell {i} was expected to have no outputs"


def extract(nb, commit, blob):
    """Return {relative path: bytes} for every file to write, and the manifest."""
    cells = nb["cells"]
    check_cell_map(cells)
    files = {}

    for name, text in rewrite_links(raw_docs(cells)).items():
        files[f"docs/{name}"] = text.encode("utf-8")

    manifest = {
        "source": {"notebook": "main.ipynb", "commit": commit, "blob": blob},
        "rule": "text = the cell's stdout streams concatenated; plots in order of appearance",
        "outputs": {},
    }
    for name, i, _ in CODE_CELLS:
        text, plots = "", []
        for out in cells[i].get("outputs", []):
            kind = out["output_type"]
            if kind == "stream":
                assert out["name"] == "stdout", (i, out["name"])
                t = out["text"]
                text += "".join(t) if isinstance(t, list) else t
            elif kind == "display_data" and "image/png" in out["data"]:
                d = out["data"]["image/png"]
                png = base64.b64decode("".join(d) if isinstance(d, list) else d)
                k = len(plots) + 1
                path = f"results/baseline/{name}_plot{k}.png"
                files[path] = png
                plots.append({"file": Path(path).name, "sha256": sha256(png),
                              "after_line": text.count("\n")})
            else:
                raise ValueError(f"cell {i}: unexpected output {kind}")
        data = text.encode("utf-8")
        files[f"results/baseline/{name}.txt"] = data
        manifest["outputs"][name] = {"cell": i, "file": f"{name}.txt", "sha256": sha256(data),
                                     "lines": text.count("\n"), "plots": plots}
    files["results/baseline/manifest.json"] = (json.dumps(manifest, indent=2, ensure_ascii=False)
                                               + "\n").encode("utf-8")
    return files


def check(files, cells):
    bad = []
    for rel, data in files.items():
        p = ROOT / rel
        if not p.exists():
            bad.append(f"missing: {rel}")
        elif p.read_bytes() != data:
            bad.append(f"differs: {rel}")
    # Checked separately from the bytes: with the links undone, each docs file is its cells, byte
    # for byte; and its words are the words of its cells, in order, links rewritten.
    raw = raw_docs(cells)
    linked = rewrite_links(raw)
    for name in raw:
        p = DOCS / name
        if p.exists():
            text = p.read_text(encoding="utf-8")
            if undo_links(text) != raw[name]:
                bad.append(f"differs once links are undone: docs/{name}")
            if text.split() != linked[name].split():
                bad.append(f"words differ: docs/{name}")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rev", default=DEFAULT_REV)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    nb, commit, blob = load(args.rev)
    files = extract(nb, commit, blob)
    if args.check:
        bad = check(files, nb["cells"])
        for b in bad:
            print(b)
        n_docs = sum(r.startswith("docs/") for r in files)
        print(f"{len(files)} files checked ({n_docs} docs, {len(files) - n_docs} baseline) "
              f"against main.ipynb at {commit}: {'FAIL' if bad else 'identical'}")
        sys.exit(1 if bad else 0)
    for rel, data in files.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    print(f"wrote {len(files)} files from main.ipynb at {commit} (blob {blob[:12]})")


if __name__ == "__main__":
    main()
