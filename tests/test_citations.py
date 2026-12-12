"""Every citation of the technical supplement in the paper resolves to docs/ (refactoring.md §8 phase 7).

The paper cites the supplement's thirteen units as *TS1* to *TSD*, numbered in hexadecimal
(refactoring.md §9 item 1): the former text cells 1, 2, 3, 4, 4b, 5, 6 are TS1–TS7 and the former
Appendices A, B, C, D, F, G are TS8, TS9, TSA, TSB, TSC, TSD. Each citation names a unit, and may go on
with further units ("TS4, TS5"), sections ("§7", "§8.5", "§§4–5", "§§8.1–8.4, 8.6"), a part ("Part C"),
a named subsection ("*Locality*"), an equation ("Eq. 13", "Eqs. 40–41", "Eq. (8.4)": the units TS8–TSD
number theirs unit.number) or an item ("preamble item 4", "item 2"). Every unit, section, part and
named subsection must be an anchor in docs/ (`<a id="...">`), and every equation a `\\tag{...}` in
the unit's own file. Items are not anchored and are not checked beyond their unit.

The former forms (*nbtc N*, *nbax X*, and appendix equations such as "Eq. A2") are refused, since
TSA–TSD are not the former Appendices A–D.
"""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PAPER = [ROOT / "thesis" / "draft2.md", ROOT / "thesis" / "short_version.md"]

# unit as cited -> the docs/ file that holds it
UNITS = {"1": "ts1_scalar_inference", "2": "ts2_bogacz_construction", "3": "ts3_network",
         "4": "ts4_evaluation", "5": "ts5_strong_lambda", "6": "ts6_after_evaluation",
         "7": "ts7_lambda_alpha_sweep", "8": "ts8_threshold", "9": "ts9_gain", "A": "tsa_utility_basis",
         "B": "tsb_exclusion", "C": "tsc_xiang", "D": "tsd_complexity"}
UNIT = "[1-9A-F]"         # a hexadecimal digit; E and F are refused as units that do not exist
# a unit's file -> the prefix of its anchors, the notebook's
PREFIX = {"ts1": "tc1", "ts2": "tc2", "ts3": "tc3", "ts4": "tc4", "ts5": "tc4b", "ts6": "tc5", "ts7": "tc6",
          "ts8": "appa", "ts9": "appb", "tsa": "appc", "tsb": "appd", "tsc": "appf", "tsd": "appg"}
# a named subsection, as cited in italics, -> its anchor
NAMED = {"Reporting statistics": "tc4-reporting-statistics",
         "Integration cost and conditioning": "tc4-integration-cost",
         "Locality": "appb-locality"}

DASH = "[–-]"
NUM = r"\d+(?:\.\d+)*"
SECTIONS = rf"§§?\s*{NUM}(?:\s*{DASH}\s*{NUM})?(?:\s*(?:,|and)\s*{NUM}(?:\s*{DASH}\s*{NUM})?)*"
EQ = r"(?:[1-9A-F]\.)?\d+"
QUALIFIER = (rf"(?:{SECTIONS}|Part [A-D]|\*[A-Z][a-z ]+\*|Eqs?\.\s*\(?{EQ}\)?(?:\s*(?:{DASH}|and)\s*\(?{EQ}\)?)?"
             rf"|(?:preamble )?item \d+)")
CITATION = re.compile(
    rf"\bTS(?P<unit>{UNIT})\b"
    rf"(?P<more>(?:\s*(?:,|and)\s*(?:TS{UNIT}\b|{QUALIFIER})|\s+{QUALIFIER})*)")
OLD = re.compile(r"\bnbtc\b|\bnbax\b|\bTS App\.|\bTS \d|Eqs?\.\s*\(?[A-G]\d")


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


def prefix_of(name):
    """The anchor prefix of a unit's file: ts5_strong_lambda -> tc4b, tsc_xiang -> appf. The anchors
    keep the notebook's ids (refactoring.md §5 rule 2); every file opens with its own."""
    return PREFIX[name.split("_")[0]]


def resolve(unit, more):
    """The anchors and tags a citation needs, as (file, kind, key) triples."""
    # further units ("TS4 and TS5") come straight after the first, before any qualifier
    lead = re.match(rf"(?:\s*(?:,|and)\s*TS{UNIT}\b)*", more).group(0)
    units = [unit] + re.findall(rf"TS({UNIT})", lead)
    needs = []
    for u in units:
        if u not in UNITS:
            needs.append((None, "unit", u))
            continue
        needs.append((UNITS[u], "anchor", prefix_of(UNITS[u])))
    name = UNITS.get(unit)
    prefix = prefix_of(name) if name else None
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
                found.append((path.name, number, m.group(0).strip(), m.group("unit"), m.group("more") or ""))
    return found


def test_every_citation_is_read():
    """Every occurrence of a citation label is parsed as a citation (none is skipped silently)."""
    for path in PAPER:
        text = path.read_text(encoding="utf-8")
        labels = len(re.findall(rf"\bTS{UNIT}\b", text))
        parsed = sum(1 + len(re.findall(rf"\bTS{UNIT}\b", c[4])) for c in citations() if c[0] == path.name)
        assert parsed == labels, f"{path.name}: {labels} labels, {parsed} parsed"


@pytest.mark.parametrize("path", PAPER + sorted(DOCS.glob("*.md")), ids=lambda p: p.name)
def test_no_former_form(path):
    """No citation in the former form, and no appendix equation numbered by letter (refactoring.md §9
    item 1): the paper's and docs/' own references use the TS units."""
    text = path.read_text(encoding="utf-8")
    old = [f"{path.name}:{i}: {m.group(0)!r}" for i, line in enumerate(text.split("\n"), 1)
           for m in OLD.finditer(line)]
    old += [f"{path.name}: \\tag{{{t}}}" for t in re.findall(r"\\tag\{([A-G]\d+)\}", text)]
    # across line breaks too (docs/ is wrapped); in docs/ also the units' former names ("Appendix A" in
    # the paper is Millidge et al.'s)
    spread = OLD.pattern.replace(" ", r"\s+") + (r"|Text\s+[cC]ells?\s+\d|Appendix\s+[A-G]\b"
                                                   if path.parent == DOCS else "")
    old += [f"{path.name}: {m.group(0)!r}" for m in re.finditer(spread, text) if "\n" in m.group(0)
            or path.parent == DOCS and re.match(r"Text|Appendix", m.group(0))]
    assert not old, "\n".join(old)


def test_no_former_form_in_the_code():
    """The names, comments, docstrings and messages of the package, its C core and the figure scripts name the
    units as the supplement does."""
    former = re.compile(r"\bnbtc\b|\bnbax\b|Eqs?\.\s*\(?[A-G]\d|(?i:(?:text|code)\s+(?:#\s*)?cell)\s+\w{1,2}\b"
                        r"|(?i:appendix)\s+(?:#\s*)?[A-G]\b|\bappendix_[a-g]_\w+"
                        r"|(?<![A-Za-z0-9_])(?:tc[1-6]b?|app[a-g])(?![a-z0-9])|\b\w+_F\b")
    root = DOCS.parent
    files = [*sorted((root / "src" / "pcsr").rglob("*.py")), *sorted((root / "csrc").glob("*.[ch]")),
             *sorted((root / "figures").glob("*.py"))]
    assert files
    old = [f"{path.name}: {m.group(0)!r}" for path in files
           for m in former.finditer(path.read_text(encoding="utf-8"))]
    assert not old, "\n".join(old)


@pytest.mark.parametrize("paper", [p.name for p in PAPER])
def test_every_citation_resolves(paper):
    missing = []
    for name, number, text, unit, more in citations():
        if name != paper:
            continue
        for file, kind, key in resolve(unit, more):
            if file is None:
                missing.append(f"{name}:{number}: {text!r}: no unit {key}")
            elif kind == "anchor" and key not in anchors(file):
                missing.append(f"{name}:{number}: {text!r}: no anchor {key} in docs/{file}.md")
            elif kind == "tag" and key not in tags(file):
                missing.append(f"{name}:{number}: {text!r}: no equation ({key}) in docs/{file}.md")
    assert not missing, "\n".join(missing)


def test_the_check_fails_on_a_wrong_citation():
    """The resolver itself: a section, part, equation and unit that do not exist are reported."""
    assert ("ts3_network", "anchor", "tc3-12") in resolve("3", " §12")
    assert ("ts4_evaluation", "anchor", "tc4-partc") in resolve("4", ", Part C")
    assert ("ts5_strong_lambda", "anchor", "tc4b") in resolve("4", " and TS5")
    assert ("ts9_gain", "tag", "9.2") in resolve("9", ", Eq. 9.2")
    assert ("tsc_xiang", "anchor", "appf-3") in resolve("C", " §3")
    assert "tc3-12" not in anchors("ts3_network")
    assert "99" not in tags("ts3_network")
    assert resolve("E", "")[0][0] is None
    assert OLD.search("nbax F §3") and OLD.search("Eq. A2") and OLD.search("Eqs. (B1)")
    assert not OLD.search("TSC §3; Eq. (8.2)")
    assert expand("8.1–8.4, 8.6") == ["8.1", "8.4", "8.6"]
    assert expand("5, 7–8") == ["5", "7", "8"]
    assert expand("4–7") == ["4", "7", "5", "6"]
