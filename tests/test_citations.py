"""Every citation of the technical supplement in the paper resolves to docs/ (refactoring.md §8 phase 7).

The paper cites the former notebook's text cells as *nbtc N §k* and its appendices as *nbax X §k*; the
plan's rewrite (§5.1, awaiting the author) would make them *TS N §k* and *TS App. X §k*. Both forms
are read. Each citation names a unit (a text cell or an appendix), and may go on with sections
("§7", "§8.5", "§§4–5", "§§8.1–8.4, 8.6"), a part ("Part C"), a named subsection ("*Locality*"), an
equation ("Eq. 13", "Eqs. 40–41", "Eq. (A4") or an item ("preamble item 4", "item 2"). Every unit,
section, part and named subsection must be an anchor in docs/ (`<a id="...">`), and every equation
a `\\tag{...}` in the unit's own file. Items are not anchored and are not checked beyond their unit.

The test reads the paper as it stands, so it also holds after the citations are rewritten.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAPER = [ROOT / "thesis" / "draft2.md", ROOT / "thesis" / "short_version.md"]

# unit as cited -> the docs/ file that holds it
TEXT_CELLS = {"1": "tc1_scalar_inference", "2": "tc2_bogacz_construction", "3": "tc3_network",
              "4": "tc4_evaluation", "4b": "tc4b_strong_lambda", "5": "tc5_after_evaluation",
              "6": "tc6_lambda_alpha_sweep"}
APPENDICES = {"A": "appa_threshold", "B": "appb_gain", "C": "appc_utility_basis", "D": "appd_exclusion",
              "F": "appf_xiang", "G": "appg_complexity"}
# a named subsection, as cited in italics, -> its anchor
NAMED = {"Reporting statistics": "tc4-reporting-statistics",
         "Integration cost and conditioning": "tc4-integration-cost",
         "Locality": "appb-locality"}

DASH = "[–-]"
NUM = r"\d+(?:\.\d+)*"
SECTIONS = rf"§§?\s*{NUM}(?:\s*{DASH}\s*{NUM})?(?:\s*(?:,|and)\s*{NUM}(?:\s*{DASH}\s*{NUM})?)*"
EQ = r"[A-G]?\d+"
QUALIFIER = (rf"(?:{SECTIONS}|Part [A-D]|\*[A-Z][a-z ]+\*|Eqs?\.\s*\(?{EQ}\)?(?:\s*(?:{DASH}|and)\s*\(?{EQ}\)?)?"
             rf"|(?:preamble )?item \d+)")
CITATION = re.compile(
    rf"(?P<series>nbtc|nbax|TS App\.|TS)\s+(?P<unit>\d+b?|[A-G])\b"
    rf"(?P<more>(?:\s*(?:,|and)\s*(?:\d+b?(?![\d.])|{QUALIFIER})|\s+{QUALIFIER})*)")


def anchors(name):
    return set(re.findall(r'<a id="([^"]+)"', (DOCS / f"{name}.md").read_text(encoding="utf-8")))


def tags(name):
    return set(re.findall(r"\\tag\{([^}]+)\}", (DOCS / f"{name}.md").read_text(encoding="utf-8")))


def expand(numbers):
    """'8.1–8.4, 8.6' -> ['8.1', '8.4', '8.6'] and '7–8.2' -> ['7', '8.2']: each end of a range, and
    the whole numbers strictly between two whole-number ends."""
    out = []
    for part in re.split(r"\s*(?:,|and)\s*", numbers.strip()):
        ends = re.split(rf"\s*{DASH}\s*", part)
        out.extend(ends)
        if len(ends) == 2 and all(e.isdigit() for e in ends):
            out.extend(str(k) for k in range(int(ends[0]) + 1, int(ends[1])))
    return out


def resolve(series, unit, more):
    """The anchors and tags a citation needs, as (file, kind, key) triples."""
    table = TEXT_CELLS if series in ("nbtc", "TS") else APPENDICES
    # further units ("nbtc 4 and 4b") come straight after the first, before any qualifier
    lead = re.match(r"(?:\s*(?:,|and)\s*\d+b?(?![\d.]))*", more).group(0)
    units = [unit] + re.findall(r"\d+b?", lead)
    needs = []
    for u in units:
        if u not in table:
            needs.append((None, "unit", u))
            continue
        name = table[u]
        prefix = f"tc{u}" if table is TEXT_CELLS else f"app{u.lower()}"
        needs.append((name, "anchor", prefix))
    name = table.get(unit)
    prefix = f"tc{unit}" if table is TEXT_CELLS else f"app{unit.lower()}"
    for m in re.finditer(rf"§§?\s*({NUM}(?:\s*{DASH}\s*{NUM})?(?:\s*(?:,|and)\s*{NUM}(?:\s*{DASH}\s*{NUM})?)*)", more):
        for number in expand(m.group(1)):
            needs.append((name, "anchor", f"{prefix}-{number.replace('.', '-')}"))
    for m in re.finditer(r"Part ([A-D])", more):
        needs.append((name, "anchor", f"{prefix}-part{m.group(1).lower()}"))
    for m in re.finditer(r"\*([A-Z][a-z ]+)\*", more):
        needs.append((name, "anchor", NAMED.get(m.group(1), m.group(1))))
    for m in re.finditer(rf"Eqs?\.\s*\(?({EQ})\)?(?:\s*({DASH}|and)\s*\(?({EQ})\)?)?", more):
        for eq in filter(None, (m.group(1), m.group(3))):
            needs.append((name, "tag", eq))
    return needs


def citations():
    found = []
    for path in PAPER:
        for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
            for m in CITATION.finditer(line):
                found.append((path.name, number, m.group(0).strip(), m.group("series"), m.group("unit"),
                              m.group("more") or ""))
    return found


def test_every_citation_is_read():
    """Every occurrence of a citation label is parsed as a citation (none is skipped silently)."""
    for path in PAPER:
        text = path.read_text(encoding="utf-8")
        labels = len(re.findall(r"\bnbtc\b|\bnbax\b|\bTS\b", text))
        parsed = sum(1 for c in citations() if c[0] == path.name)
        assert parsed == labels, f"{path.name}: {labels} labels, {parsed} parsed"


@pytest.mark.parametrize("paper", [p.name for p in PAPER])
def test_every_citation_resolves(paper):
    missing = []
    for name, number, text, series, unit, more in citations():
        if name != paper:
            continue
        for file, kind, key in resolve(series, unit, more):
            if file is None:
                missing.append(f"{name}:{number}: {text!r}: no unit {key}")
            elif kind == "anchor" and key not in anchors(file):
                missing.append(f"{name}:{number}: {text!r}: no anchor {key} in docs/{file}.md")
            elif kind == "tag" and key not in tags(file):
                missing.append(f"{name}:{number}: {text!r}: no equation ({key}) in docs/{file}.md")
    assert not missing, "\n".join(missing)


def test_the_check_fails_on_a_wrong_citation():
    """The resolver itself: a section, part, equation and unit that do not exist are reported."""
    assert ("tc3_network", "anchor", "tc3-12") in resolve("nbtc", "3", " §12")
    assert ("tc4_evaluation", "anchor", "tc4-partc") in resolve("nbtc", "4", ", Part C")
    assert "tc3-12" not in anchors("tc3_network")
    assert "99" not in tags("tc3_network")
    assert resolve("nbtc", "7", "")[0][0] is None
    assert expand("8.1–8.4, 8.6") == ["8.1", "8.4", "8.6"]
    assert expand("5, 7–8") == ["5", "7", "8"]
    assert expand("4–7") == ["4", "7", "5", "6"]
