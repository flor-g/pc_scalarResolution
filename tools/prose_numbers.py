"""Numbers in docs/ that no file in results/ contains (refactoring.md §5, rule 6).

Most decimals in the technical supplement are copied from the reports' output. This lists each one
that no results/*.txt prints, so that a number left stale by a changed result shows up. It helps a
review and does not fail anything: some numbers in the prose are derived by hand, and some are
printed in another form (a percentage, a rounded value).

A decimal is a number with a decimal point, such as 0.0167, −0.0559 or 3.6 in 3.6\\times10^{-15}.
The second form is compared as 3.6e-15, the form the reports print. A decimal counts as found when a
results file holds the same token: the same digits, not only a longer number that contains them
("0.05" is not found in "0.0504"). The sign is ignored, since the prose writes it as U+2212 and
often states a change in words. Section numbers ("§8.3", a heading's "8.3"), the equation numbers of TS8
and TS9 ("(8.4)", "Eq. 9.2", refactoring.md §9 item 1) and the numbers in links and DOIs are not counted.

    python tools/prose_numbers.py            # the decimals not found, by file, then the counts
    python tools/prose_numbers.py --counts   # the counts only
"""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCI = re.compile(r"(\d+(?:\.\d+)?)\s*\\times\s*10\^\{?([−-]?\d+)\}?")
DECIMAL = re.compile(r"(?<![\w.])\d+\.\d+(?![\w.])")
URL = re.compile(r"https?://\S+|\(\S+\.md(?:#\S*)?\)")
SECTION = re.compile(r"(?:§§?\s*|\[|&emsp;\[|^#+\s*(?:<a [^>]*></a>)?)\d+(?:\.\d+)+(?:\s*[–-]\s*\d+(?:\.\d+)*)?")
EQUATION = re.compile(r"\\tag\{[89]\.\d+\}|\([89]\.\d+\)"
                      r"|Eqs?\.\s*\(?[89]\.\d+\)?(?:\s*(?:[–-]|and)\s*\(?[89]\.\d+\)?)?")
TOKEN = re.compile(r"\d+\.\d+(?:e[+-]?\d+)?")


def results_tokens():
    tokens = set()
    for path in sorted((ROOT / "results").glob("*.txt")):
        # the reports print equation numbers too, "(9.2)", and those are not results
        for token in TOKEN.findall(EQUATION.sub(" ", path.read_text(encoding="utf-8"))):
            tokens.add(token)
            if "e" in token:                       # 3.6e-15 also as mantissa and exponent, e-015 as e-15
                mantissa, exponent = token.split("e")
                tokens.add(f"{mantissa}e{int(exponent)}")
    return tokens


def prose_decimals(text):
    """(line, number as written, number as compared) for each decimal outside code blocks."""
    out, fence = [], False
    for number, line in enumerate(text.split("\n"), 1):
        if line.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        line = URL.sub(" ", line)                   # a DOI or a link holds no result
        line = SECTION.sub(" ", line)               # nor does a section number, "§8.3" or "[8.3 Title]"
        line = EQUATION.sub(" ", line)              # nor an equation number of TS8 or TS9, "(8.4)"
        sci_spans = []
        for m in SCI.finditer(line):
            if "." in m.group(1):
                exponent = int(m.group(2).replace("−", "-"))
                out.append((number, m.group(0), f"{m.group(1)}e{exponent}"))
            sci_spans.append(m.span())
        for m in DECIMAL.finditer(line):
            if not any(a <= m.start() < b for a, b in sci_spans):
                out.append((number, m.group(0), m.group(0)))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--counts", action="store_true", help="print the counts only")
    args = parser.parse_args()
    tokens = results_tokens()
    total = missing = 0
    rows = []
    for path in sorted((ROOT / "docs").glob("*.md")):
        found = prose_decimals(path.read_text(encoding="utf-8"))
        absent = [(line, written) for line, written, compared in found if compared not in tokens]
        total += len(found)
        missing += len(absent)
        rows.append((path.name, len(found), len(absent)))
        if not args.counts:
            for line, written in absent:
                print(f"docs/{path.name}:{line}: {written}")
    print()
    print(f"{'file':32s} {'decimals':>8s} {'not in results/':>16s}")
    for name, n, m in rows:
        print(f"{name:32s} {n:8d} {m:16d}")
    print(f"{'total':32s} {total:8d} {missing:16d}")


if __name__ == "__main__":
    main()
