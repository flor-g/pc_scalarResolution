"""Words and inbound pointers per subsection of the outline (revision 2, section 22.26).

Run from the repository root: .venv/bin/python agent/audits/2026-10-07-candidate-cuts.py
"""
import re
L = open("thesis_outline/integrated_outline.md").read().split("\n")
end = next(i for i, l in enumerate(L) if l.startswith("# Reference list"))
heads = [(i, l) for i, l in enumerate(L[:end]) if re.match(r"^#{1,3} \d", l)]
def num(l):
    m = re.match(r"^#+ (\d(?:\.\d+)*)", l)
    return m.group(1).rstrip(".")
# footnotes: assign words of a footnote to the subsection that uses it
fn_def = {m.group(1): i for i, l in enumerate(L[:end]) for m in [re.match(r"^\[\^(\w+)\]:", l)] if m}
body = "\n".join(L[:end])
def ptrs(text):
    out = []
    for m in re.finditer(r"§§?\s*((?:\d(?:\.\d+)*)(?:(?:[–,]| and | to )\s*\d(?:\.\d+)*)*)", text):
        s = m.group(1)
        out += re.findall(r"\d(?:\.\d+)*", s)
    return out
rows = []
for k, (i, l) in enumerate(heads):
    j = heads[k + 1][0] if k + 1 < len(heads) else end
    n = num(l)
    lines = [x for x in L[i:j] if not re.match(r"^\[\^\w+\]:", x)]
    text = "\n".join(lines)
    w = len(re.findall(r"\S+", text))
    fw = 0
    for name in re.findall(r"\[\^(\w+)\]", text):
        if name in fn_def:
            fw += len(re.findall(r"\S+", L[fn_def[name]]))
    rows.append([n, l.lstrip("# ")[:58], w, fw, text])
# inbound pointers: from text outside the subsection (and outside its own subsections)
for r in rows:
    n = r[0]
    inbound_other = 0; inbound_same = 0
    for q in rows:
        if q[0] == n or q[0].startswith(n + "."):
            continue
        # only leaf-level text of q (avoid double counting parents): count in q if q has no children
        if any(x[0].startswith(q[0] + ".") for x in rows):
            # parent: count only its own preamble (text before first child heading)
            t = q[4].split("\n### ")[0].split("\n## ")[0]
        else:
            t = q[4]
        c = sum(1 for p in ptrs(t) if p == n or p.startswith(n + "."))
        if q[0].split(".")[0] == n.split(".")[0]:
            inbound_same += c
        else:
            inbound_other += c
    r += [inbound_other, inbound_same]
print(f"{'§':8s} {'heading':58s} {'words':>6s} {'fn':>5s} {'in:other':>8s} {'in:same':>8s}")
for n, h, w, fw, _, io, isame in rows:
    print(f"{n:8s} {h:58s} {w:6d} {fw:5d} {io:8d} {isame:8d}")
