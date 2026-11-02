"""The paper draft: thesis_outline/draft1.md as a LaTeX file and a PDF.

Usage, from the repository root:
    python3 agent/audits/2026-11-01-draft-latex/draft_to_tex.py TECTONIC CACHE
        writes thesis_outline/latex/draft1.tex and compiles the file with the tectonic binary at
        TECTONIC (offline, from the cache at CACHE)

The draft is read and never written. Nothing is deleted from the draft. The conversion and the
format are those of the progress report (agent/audits/2026-10-09-progress-report/outline_to_tex.py);
this script adds the title block, the one Markdown link, one Greek letter and the sign \neq.
"""
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "thesis_outline/draft1.md"
OUT_DIR = "thesis_outline/latex"
NAME = "draft1"
WIDTHS = os.path.join(HERE, "table_measurements.json")
TITLE, AUTHOR, DATE = "ThisIsTitle", "Flora Gu", "Nov 1st 2026"

spec = importlib.util.spec_from_file_location(
    "outline_to_tex", os.path.join(HERE, "..", "2026-10-09-progress-report", "outline_to_tex.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

# \iota occurs in the draft and not in the outline's list of Arial letters.
old = r"\do\kappa{"
assert base.PREAMBLE.count(old) == 1
base.PREAMBLE = base.PREAMBLE.replace(old, r'\do\iota{"03B9}' + old)
PREAMBLE = base.PREAMBLE + (
    # \neq from Arial's own glyph; the slash of \not does not centre on Arial's equals sign
    "\\AtBeginDocument{\\Umathchardef\\neq=\"3 \\symoperators \"2260\\relax}\n"
    "\\hypersetup{pdftitle={%s},pdfauthor={%s}}\n" % (TITLE, AUTHOR)
    + "\\title{%s}\n\\author{%s}\n\\date{%s}\n" % (TITLE, AUTHOR, DATE)
)

# base.convert treats the first heading as the title and follows it with a table of contents.
SENTINEL = "SENTINELTITLE"
GENERATED = ("\\begin{center}{\\LARGE\\bfseries " + SENTINEL + "\\par}\\end{center}\n"
             "{\\setlength{\\parskip}{0pt}\\linespread{1.15}\\selectfont\\tableofcontents}\n"
             "\\clearpage")


def finish(body):
    assert body.count(GENERATED) == 1
    body = body.replace(GENERATED, "\\maketitle")
    # the one Markdown link in the draft
    body, links = re.subn(r"\[(\\emph\{[^{}]*\})\]\(\\url\{([^{}]*)\}\)", r"\\href{\2}{\1}", body)
    assert links == 1, links
    # a continuation after a display ("where ...") stays in the paragraph of the display
    return re.sub(r"\\\]\n\n(?=[a-z])", "\\\\]\n", body)


def main():
    tectonic, cache = sys.argv[1], sys.argv[2]
    text = "# " + SENTINEL + "\n\n" + open(SOURCE, encoding="utf8").read()
    scratch = os.environ.get("REPORT_SCRATCH", os.path.join(OUT_DIR, "build"))
    _, tables = base.convert(text)
    measurements = base.measure_tables(tables, tectonic, cache, scratch)
    json.dump(measurements, open(WIDTHS, "w"), indent=1, sort_keys=True)
    body, _ = base.convert(text, measurements)
    document = PREAMBLE + "\\begin{document}\n" + finish(body) + "\n\\end{document}\n"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, NAME + ".tex"), "w", encoding="utf8") as handle:
        handle.write(document)
    code, log = base.run_tectonic(tectonic, cache, OUT_DIR, NAME)
    print("\n".join(line for line in log.split("\n")
                    if not line.startswith("warning: accessing absolute path")))
    print("leftover asterisks:", len(base.LEFTOVER_STARS))
    for item in base.LEFTOVER_STARS:
        print("   ", item)
    print("unbalanced quotation marks:", len(base.QUOTE_WARNINGS))
    for item in base.QUOTE_WARNINGS:
        print("   ", item)
    assert code == 0


if __name__ == "__main__":
    main()
