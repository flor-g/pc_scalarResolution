"""Each results/<name>.txt against results/baseline/<name>.txt (refactoring.md §6 and §10.3).

The comparison rule was fixed in phase 0, before any new result existed:

1. Lines are compared one to one. The two files must have the same number of lines.
2. Wall-clock values are masked. In a line whose first non-blank text is `cost:`, every number
   followed by a unit of time (s, h, ms, min, us/step, microseconds) becomes <time>. Step counts
   and every other number in such a line are still compared. Lines with a mask are listed.
3. On each line, the text between the numbers must be identical.
4. A number printed differently is
   - for review, if the two values agree to 10 significant digits, that is, if
     |a - b| <= 0.5 x 10^(e - 9) with e = floor(log10(max(|a|, |b|))). This includes the same
     value printed differently, such as -0.0 against 0.0. Review numbers are listed and pass.
   - a failure otherwise. A failure in which both values are below 1e-10 in magnitude is labelled
     "roundoff", so that phase 2 can find the printed roundoff residuals (refactoring.md §9
     item 2, finding R5). The label does not change the verdict: it still fails.

Option, off by default: PCSR_MASK_F16=1 masks block F.16 of appf_xiang (Degen et al. 2015), which
needs a network connection (refactoring.md §9 item 7). The masked lines are listed.

Runs under pytest, or as a script: python tests/test_against_baseline.py [-v]
"""

import json
import math
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / "results" / "baseline"
RESULTS = ROOT / "results"

NUMBER = re.compile(r"\d+(?:\.\d*)?(?:[eE][-+]?\d+)?|\.\d+(?:[eE][-+]?\d+)?")
SIGNED = re.compile(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?")
WALL_CLOCK = re.compile(
    r"\d+(?:\.\d*)?(?:[eE][-+]?\d+)?\s*(?:us/step|microseconds|ms|min|s|h)(?![A-Za-z])")
COST_LINE = re.compile(r"^\s*cost:")
BLOCK_START = re.compile(r"^F\.\d+ ")
ROUNDOFF = 1e-10


class SkipTest(Exception):
    pass


def skip(reason):
    try:
        import pytest
    except ImportError:
        raise SkipTest(reason)
    pytest.skip(reason)


def mask_wall_clock(line):
    if COST_LINE.match(line):
        masked = WALL_CLOCK.sub("<time>", line)
        return masked, masked != line
    return line, False


def mask_f16(lines):
    """Replace block F.16, from its header line to the next block's header or the end, by one line."""
    start = next((i for i, l in enumerate(lines) if l.startswith("F.16 ")), None)
    if start is None:
        return lines, 0
    end = next((i for i in range(start + 1, len(lines)) if BLOCK_START.match(lines[i])), len(lines))
    return lines[:start] + ["<block F.16 masked>"] + lines[end:], end - start


def split_numbers(line):
    """The text between the numbers, and the numbers themselves, each with its sign if it has one."""
    texts, numbers, pos = [], [], 0
    for m in SIGNED.finditer(line):
        # A sign belongs to the number only where it cannot be a hyphen or an operator between terms.
        s, e = m.start(), m.end()
        if line[s] in "+-" and s > 0 and (line[s - 1].isalnum() or line[s - 1] in ")]}"):
            s += 1
            if not NUMBER.match(line, s):
                continue
        texts.append(line[pos:s])
        numbers.append(line[s:e])
        pos = e
    texts.append(line[pos:])
    return texts, numbers


def agree_to_10_digits(a, b):
    if a == b:
        return True
    big = max(abs(a), abs(b))
    return abs(a - b) <= 0.5 * 10.0 ** (math.floor(math.log10(big)) - 9)


def compare(base_text, new_text, mask_degen=False):
    """Return (failures, reviews, masked), each a list of strings naming the line."""
    base, new = base_text.splitlines(), new_text.splitlines()
    masked = []
    if mask_degen:
        base, nb = mask_f16(base)
        new, nn = mask_f16(new)
        if nb or nn:
            masked.append(f"block F.16: {nb} baseline line(s), {nn} new line(s)")
    failures, reviews = [], []
    if len(base) != len(new):
        failures.append(f"line count: baseline {len(base)}, new {len(new)}")
    for k, (b, n) in enumerate(zip(base, new), start=1):
        b, mb = mask_wall_clock(b)
        n, mn = mask_wall_clock(n)
        if mb or mn:
            masked.append(f"line {k}: {b.strip()[:100]}")
        if b == n:
            continue
        bt, bn = split_numbers(b)
        nt, nn = split_numbers(n)
        if bt != nt or len(bn) != len(nn):
            failures.append(f"line {k}: text differs\n    baseline: {b}\n    new:      {n}")
            continue
        for x, y in zip(bn, nn):
            if x == y:
                continue
            fx, fy = float(x), float(y)
            if agree_to_10_digits(fx, fy):
                reviews.append(f"line {k}: {x} -> {y}")
            else:
                label = " [roundoff]" if max(abs(fx), abs(fy)) < ROUNDOFF else ""
                failures.append(f"line {k}: {x} -> {y}{label}\n    baseline: {b}\n    new:      {n}")
    return failures, reviews, masked


def baseline_names():
    manifest = json.loads((BASELINE / "manifest.json").read_text(encoding="utf-8"))
    return list(manifest["outputs"])


def check_report(name, verbose=False):
    new_path = RESULTS / f"{name}.txt"
    if not new_path.exists():
        skip(f"{new_path.relative_to(ROOT)} does not exist yet")
    mask_degen = name == "appf_xiang" and os.environ.get("PCSR_MASK_F16") == "1"
    failures, reviews, masked = compare((BASELINE / f"{name}.txt").read_text(encoding="utf-8"),
                                        new_path.read_text(encoding="utf-8"), mask_degen)
    if verbose or failures:
        for title, items in (("masked", masked), ("for review", reviews), ("FAILED", failures)):
            if items:
                print(f"{name}: {len(items)} {title}")
                for item in items:
                    print(f"  {item}")
    assert not failures, f"{name}: {len(failures)} difference(s) from the baseline"


# ---- the reports against the baseline ------------------------------------------------------

def _make_report_test(name):
    def test():
        check_report(name)
    test.__name__ = f"test_report_{name}"
    return test


for _name in baseline_names():
    globals()[f"test_report_{_name}"] = _make_report_test(_name)


# ---- the rule itself, on the baseline's own lines ------------------------------------------

def _text(name):
    return (BASELINE / f"{name}.txt").read_text(encoding="utf-8")


def test_rule_every_baseline_file_matches_itself():
    for name in baseline_names():
        failures, reviews, _ = compare(_text(name), _text(name))
        assert not failures and not reviews, name


def test_rule_wall_clock_is_masked_and_step_counts_are_not():
    line = "    cost: 574120 Euler steps, 26.75 s (47 us/step) on the machine that ran this, the 3 update(s) of Eq. (20) a further 81.51 s"
    assert line in _text("tc4b_strong_lambda").splitlines()
    timed = line.replace("26.75 s", "1.02 s").replace("47 us/step", "2 us/step").replace("81.51 s", "3.1 s")
    failures, _, masked = compare(line, timed)
    assert not failures and len(masked) == 1
    failures, _, _ = compare(line, line.replace("574120", "574121"))
    assert len(failures) == 1
    line = "cost: K =   101: lambda_max(H) 0.00003 s, 70865 steps at 45.5 microseconds each"
    assert line in _text("appg_complexity").splitlines()
    assert not compare(line, line.replace("0.00003 s", "0.00001 s").replace("45.5 mic", "3.2 mic"))[0]
    assert compare(line, line.replace("70865", "70866"))[0]
    line2 = "    cost: the same inference at theta_u* = 1521.5 would be 4.48e+08 steps, about 5.8 h, at a separation of 9.3e+06"
    assert not compare(line2, line2.replace("5.8 h", "0.3 h"))[0]
    assert compare(line2, line2.replace("4.48e+08", "4.49e+08"))[0]


def test_rule_wall_clock_mask_only_in_cost_lines():
    line = "  theta_u: 0.0000 -> -5.285227, halted after 15 update(s) at tau_theta = 20;  theta_u* = -28.4375 (Eq. B2)"
    assert compare(line, line.replace("15 update", "16 update"))[0]


def test_rule_tenth_digit():
    assert compare("x = 1.234567890123", "x = 1.234567890124") == ([], ["line 1: 1.234567890123 -> 1.234567890124"], [])
    assert compare("x = 1.234567890123", "x = 1.234567891123")[0]
    assert compare("x = 0.645", "x = 0.646")[0]
    assert compare("x = -0.0000", "x = 0.0000")[1] == ["line 1: -0.0000 -> 0.0000"]
    failures = compare("residual 1.8e-15", "residual 2.1e-15")[0]
    assert len(failures) == 1 and "[roundoff]" in failures[0]


def test_rule_signs_and_hyphens():
    assert split_numbers("Eqs. (18)-(19)") == (["Eqs. (", ")-(", ")"], ["18", "19"])
    assert split_numbers("shift -0.5217 and +0.0071") == (["shift ", " and ", ""], ["-0.5217", "+0.0071"])
    assert split_numbers("no-all 2") == (["no-all ", ""], ["2"])
    assert compare("shift -0.5217", "shift +0.5217")[0]


def test_rule_text_and_line_count():
    assert compare("PASS  Sec. 1", "FAIL  Sec. 1")[0]
    assert compare("a\nb", "a")[0]


def test_rule_f16_mask_is_opt_in():
    base = _text("appf_xiang")
    offline = base[:base.index("F.16 ")] + (
        "F.16 TWO ELICITATIONS OF ONE PRIOR\n"
        "  NOT RUN: the files could not be read (URLError). The block needs a connection;\n")
    assert compare(base, offline)[0]
    failures, _, masked = compare(base, offline, mask_degen=True)
    assert not failures and masked


def main():
    verbose = "-v" in sys.argv
    tests = {k: v for k, v in globals().items() if k.startswith("test_") and callable(v)}
    counts = {"passed": 0, "skipped": 0, "failed": 0}
    for name, test in tests.items():
        try:
            if verbose and name.startswith("test_report_"):
                check_report(name[len("test_report_"):], verbose=True)
            else:
                test()
            counts["passed"] += 1
            print(f"PASS  {name}")
        except SkipTest as reason:
            counts["skipped"] += 1
            print(f"SKIP  {name}: {reason}")
        except AssertionError as error:
            counts["failed"] += 1
            print(f"FAIL  {name}: {error}")
    print(", ".join(f"{v} {k}" for k, v in counts.items()))
    sys.exit(1 if counts["failed"] else 0)


if __name__ == "__main__":
    main()
