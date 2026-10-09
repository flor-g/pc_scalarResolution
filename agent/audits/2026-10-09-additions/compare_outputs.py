"""Compare the stored outputs of two copies of main.ipynb, cell by cell.

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-09-additions/compare_outputs.py OLD NEW

Prints, per code cell, the number of stream lines in each copy and the lines that differ.
Lines that begin with `cost:` are run-dependent (agent.md, coupling 3) and are counted apart.
"""
import difflib
import json
import sys


def streams(cell):
    text = "".join("".join(o.get("text", [])) for o in cell.get("outputs", [])
                   if o.get("output_type") == "stream")
    return text.split("\n")


def images(cell):
    return sum(1 for o in cell.get("outputs", [])
               if o.get("output_type") in ("display_data", "execute_result")
               and "image/png" in o.get("data", {}))


old, new = (json.load(open(p)) for p in sys.argv[1:3])
assert len(old["cells"]) == len(new["cells"]), (len(old["cells"]), len(new["cells"]))
for i, (a, b) in enumerate(zip(old["cells"], new["cells"])):
    sa, sb = "".join(a["source"]), "".join(b["source"])
    if a["cell_type"] != "code":
        if sa != sb:
            print(f"cell {i:2d} markdown: source differs ({len(sa.split())} -> {len(sb.split())} words)")
        continue
    la, lb = streams(a), streams(b)
    diff = [d for d in difflib.unified_diff(la, lb, lineterm="", n=0)
            if d[:1] in "+-" and d[:3] not in ("+++", "---")]
    cost = [d for d in diff if d[1:].lstrip().startswith("cost:")]
    rest = [d for d in diff if d not in cost]
    removed = [d for d in rest if d[0] == "-"]
    added = [d for d in rest if d[0] == "+"]
    print(f"cell {i:2d} code: source {'same' if sa == sb else 'DIFFERS'}; lines {len(la)} -> {len(lb)}; "
          f"removed {len(removed)}, added {len(added)}, cost lines changed {len(cost)}; "
          f"figures {images(a)} -> {images(b)}; errors "
          f"{sum(o.get('output_type') == 'error' for o in b.get('outputs', []))}")
    for d in removed[:12]:
        print("      ", d[:150])
    if added and i != 15:
        for d in added[:12]:
            print("      ", d[:150])
