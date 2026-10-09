"""Word counts per section of the outline, by the method of the word-allocation table
(revision 2, sections 17.54-17.55): each section's own words, with headings and footnotes,
without the reference list and without the metadata before Section 0.

Usage, from the repository root:
    .venv/bin/python agent/audits/2026-10-09-additions/word_table.py
"""
import re
import pathlib

text = pathlib.Path("thesis_outline/integrated_outline.md").read_text()
lines = text.split("\n")
starts = [(i, l) for i, l in enumerate(lines) if re.match(r"^# ", l)]
counts = []
for (i, head), nxt in zip(starts, starts[1:] + [(len(lines), "")]):
    body = "\n".join(lines[i:nxt[0]])
    counts.append((head, len(re.findall(r"\S+", body))))
for head, n in counts:
    print(f"{n:7,d}  {head[:80]}")
sec = [n for head, n in counts if re.match(r"^# (Section )?\d|^# §\d", head)]
print("sections:", sec, "total", f"{sum(sec):,}")
