"""Language pass of round EP (revision 2, section 22.21 onward).

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-06-language-pass/lp_tool.py check  s0 s1
    .venv/bin/python agent/audits/2026-10-06-language-pass/lp_tool.py render s0 s1
    .venv/bin/python agent/audits/2026-10-06-language-pass/lp_tool.py apply  s0 s1

Each specification file lp_<name>.py defines EDITS, a list of tuples
    (identifier, place, kind, was, now)
`check` verifies that every `was` occurs exactly once in the outline and that no
`was` overlaps another. `render` writes lp_<name>.md, a table of the pairs.
`apply` performs the replacements in one write, after `check` passes.

Kinds: P reference word (Entry 4a); E elliptical construction or sentence
fragment (Entry 6); N negation frame (Entry 4b); R register; S spelling or
naming variant; C a section reference (Entry 9).
"""
import importlib.util
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
OUTLINE = pathlib.Path("thesis_outline/integrated_outline.md")
KINDS = {"P": "reference word", "E": "elliptical construction", "N": "negation frame",
         "R": "register", "S": "spelling or naming variant", "C": "section reference"}


def load(name):
    path = HERE / f"lp_{name}.py"
    spec = importlib.util.spec_from_file_location(f"lp_{name}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.EDITS


def check(names, text):
    ok = True
    spans = []
    for name in names:
        for ident, place, kind, was, now in load(name):
            count = text.count(was)
            if kind not in KINDS:
                print(f"{ident}: unknown kind {kind}")
                ok = False
            if was == now:
                print(f"{ident}: was equals now")
                ok = False
            if count != 1:
                print(f"{ident}: `was` occurs {count} times ({place})")
                ok = False
                continue
            start = text.index(was)
            spans.append((start, start + len(was), ident))
    spans.sort()
    for (a0, a1, ia), (b0, b1, ib) in zip(spans, spans[1:]):
        if b0 < a1:
            print(f"{ia} overlaps {ib}")
            ok = False
    return ok, spans


def words(s):
    return len(re.findall(r"\S+", s))


def render(name):
    edits = load(name)
    lines = [f"# Language pass: specification `{name}`", "",
             f"{len(edits)} edits. Words: "
             f"{sum(words(e[3]) for e in edits)} in the passages as they stand, "
             f"{sum(words(e[4]) for e in edits)} as proposed.", "",
             "| No. | Place | Kind | Was | Now |", "|---|---|---|---|---|"]
    for ident, place, kind, was, now in edits:
        cell = lambda s: s.replace("|", "\\|").replace("\n", " ⏎ ")
        lines.append(f"| {ident} | {place} | {KINDS[kind]} | {cell(was)} | {cell(now)} |")
    out = HERE / f"lp_{name}.md"
    out.write_text("\n".join(lines) + "\n")
    print(f"wrote {out} ({len(edits)} edits)")


def main():
    mode, names = sys.argv[1], sys.argv[2:]
    text = OUTLINE.read_text()
    ok, spans = check(names, text)
    print("check:", "passed" if ok else "FAILED", f"({len(spans)} patterns located)")
    if mode == "check" or not ok:
        sys.exit(0 if ok else 1)
    if mode == "render":
        for name in names:
            render(name)
    elif mode == "apply":
        new = text
        for name in names:
            for ident, place, kind, was, now in load(name):
                new = new.replace(was, now)
        OUTLINE.write_text(new)
        print(f"applied {len(spans)} edits; words {words(text)} -> {words(new)}")


if __name__ == "__main__":
    main()
