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
   - a roundoff residual, if the number sits at a site listed in RESIDUALS and both values are
     below RESIDUAL_BOUND (1e-10) in magnitude. Residual changes are listed and pass
     (decision I18).
   - a failure otherwise. A failure in which both values are below 1e-10 in magnitude is labelled
     "roundoff", so that a tiny number outside the list can be told apart. The label does not
     change the verdict: it still fails.

A roundoff residual is a printed number that measures a quantity which is exactly zero in exact
arithmetic: the gap between two computations of one quantity, the defect of an identity, or a
derivative at a stationary point. Its digits are the floating-point arithmetic's, not the model's,
and its one claim is that it is small. Tiny numbers that are the model's own (the leak masses of
tc4b, for example) are not residuals and are compared under the 10-digit rule.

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
RESIDUAL_BOUND = 1e-10

# The roundoff residuals (decision I18). Each site: the report; the line with every number replaced
# by <n>, as an exact string or, for a table, a regular expression (prefix "re:"); the positions of
# the residuals among the line's numbers, from 0; and the lines it applies to. A site applies only
# at those lines and only where the line still has its text, so a line with the same words and a
# real value (appc line 32 against line 31) is never covered.
RESIDUALS = [
    # Appendix A
    ("appa_threshold", "  A = (X^T W X)^<n> X^T / theta_L gives theta_L A W X = I to <n>", (1,), (3,)),
    # Appendix B
    ("appb_gain", "  theta_u* = <n>; dF~/dtheta_u there = <n>", (1,), (6,)),
    ("appb_gain", "    (reduced gradient checked against the fixed point to <n>; tau_theta = <n>)", (0,), (72,)),
    # Appendix C
    ("appc_utility_basis", "    no - all              <n>           <n>      <n>      <n>", (3,), (19,)),
    ("appc_utility_basis", "    some - all            <n>           <n>      <n>      <n>", (2,), (20,)),
    ("appc_utility_basis", "    (C<n>) m = <n>, theta_u in {<n>, <n>, <n>, <n>} and theta_u* = <n>: largest change of "
     "phi_S*(all) - phi_S*(some) <n>; its quadrature norm ranges <n> without theta_u* and <n> with it", (7,), (31,)),
    ("appc_utility_basis", r"re:    (gaussian|flat|skewed low|skewed high)\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>", (3,),
     (45, 46, 47, 48)),
    ("appc_utility_basis", "    largest span-B residual of the utility field: <n>", (0,), (65,)),
    ("appc_utility_basis", "    B^T W B = I to <n>; k against the exact form to <n> (relative)", (0, 1), (102,)),
    # Appendix D
    ("appd_exclusion", "  (Newton's method reproduces the exclusion convention's closed form to <n>)", (0,), (2,)),
    ("appd_exclusion", "  at theta_u*: phi_u* agrees to <n>; c_y, as B^T W (ell_<n> + phi_L) under T, to <n>", (0, 2), (4,)),
    ("appd_exclusion", "  phi_S*(T) - phi_S*(E) = <n> everywhere to <n>, against Eq. (D<n>)'s sigma_S Lambda / "
     "(sigma_L + sigma_S) = <n>", (1,), (5,)),
    ("appd_exclusion", "  the read-out agrees to <n>", (0,), (6,)),
    ("appd_exclusion", "            its closed form matches Newton on Eq. (<n>) to <n>;", (1,), (22,)),
    ("appd_exclusion", "        c(g_L) - c(g_S) = <n> B^T W ell_<n> to <n>, the same for every entry", (2,), (30,)),
    ("appd_exclusion", "        c(g_L) + c(g_S) = <n> B^T W phi_L to <n>, so the entry enters both alike", (1,), (31,)),
    ("appd_exclusion", "        B^T W <n> = [<n>, <n>], so c_y cannot see the constant component of the", (1, 2), (35,)),
    ("appd_exclusion", r"re:        (no|some|all)\s+<n>\s+unchanged to <n>", (1,), (38, 39, 40)),
    ("appd_exclusion", "        sigma_L = sigma_S = <n>    at the same phi_u <n> (predicted (sigma_L - sigma_S)|ell_<n>|/S <n>);",
     (1,), (55,)),
    # Appendix F: the tilt difference and the width sum, zero by the reflection of the two entries
    ("appf_xiang", r"re:\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>", (5, 6), (182, 183, 184, 185, 186, 187)),
    ("appf_xiang", "  a cut at the midpoint of the log-odds scale carries no even component at all: width <n>", (0,), (189,)),
    ("appf_xiang", "      max |sum_y c_y - <n> B^T W ell_<n>| over <n> n x <n> Lambda x <n> items: <n>", (5,), (200,)),
    # Appendix G: H's spectrum against Eq. (G1) and against `stiffest_state_rate`
    ("appg_complexity", r"re:\s+<n>\s+<n>\s+<n>\s+<n>", (2, 3), (8, 9, 10, 11, 12, 13, 14, 15, 16)),
    ("appg_complexity", "    largest over all <n> configurations: <n> against Eq. (G<n>), <n> for `stiffest_state_rate`",
     (1, 3), (17,)),
    ("appg_complexity", "    an orthonormal, a random and a rank-deficient basis: largest over <n> configurations <n>", (1,), (19,)),
    # Text cell 4
    ("tc4_evaluation", "  PASS  Sec. <n>  F non-decreasing                                       min step = <n> (roundoff at "
     "the fixed point), at tau_error = <n> = tau_state / (<n> lambda_max(H))", (1,), (7,)),
    ("tc4_evaluation", "  PASS  Sec. <n>  theta_u* of Eq. (B<n>) matches an independent bisection  closed form <n>, "
     "bisection <n>, relative gap <n>", (4,), (14,)),
    ("tc4_evaluation", "  PASS  Sec. <n>  F~ has an interior maximum in theta_u                  theta_u* = <n>, "
     "|dF~/dtheta_u| = <n>, margin over the asymptote = <n>", (2,), (15,)),
    ("tc4_evaluation", "    at a shared theta_u = <n> (a control): <n>", (1,), (168,)),
    # Text cell 4b; "room to rise" of "all" is 1 - P(all), exactly 0
    ("tc4b_strong_lambda", "    at a shared theta_u = <n> (a control): <n>", (1,), (43,)),
    ("tc4b_strong_lambda", r"re:\s+all\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>", (4,), (76, 79, 82, 85, 88, 100)),
    ("tc4b_strong_lambda", "  is that \"all\" keeps its all-region mass (it moves by <n>)", (0,), (106,)),
    ("tc4b_strong_lambda", "    Eq. (<n>) holds to <n> at the Gaussian theta_u* and to <n> at this row's", (1, 2), (114,)),
    # Text cell 5
    ("tc5_probes", "    B column <n>: parity odd   <<n>,b> = <n>  b(-Z) = <n>  b(<n>) = <n>  b(+Z) = <n>", (2,), (19,)),
    ("tc5_probes", "    B column <n>: parity even  <<n>,b> = <n>  b(-Z) = <n>  b(<n>) = <n>  b(+Z) = <n>", (2,), (20,)),
    ("tc5_probes", "    max discrepancy = <n>", (0,), (30,)),
    ("tc5_probes", "  phi_S contrasts across all settings: max deviation = <n>", (0,), (40,)),
    ("tc5_probes", "  (against <n> at fixed theta_u: re-learning theta_u* per", (0,), (64,)),
    ("tc5_probes", r"re:  mu_u_<n>(\s+<n>){8}", (8,), (97, 98, 99, 100, 101, 102, 103, 104)),
    ("tc5_probes", "  phi_S*(+v) + phi_S*(-v) = <n> phi_S*(<n>) to <n> in every case.", (2,), (106,)),
    ("tc5_probes", "    max deviation over <n>x<n> settings, <n> |theta_u|, <n> utterances = <n>", (4,), (140,)),
    ("tc5_probes", "    max deviation of the all-some phi_S contrast over the plane = <n>", (0,), (145,)),
    ("tc5_probes", "    against <n> at fixed theta_u. mu_u reaches the", (0,), (165,)),
]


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


def masked(line):
    texts, _ = split_numbers(line)
    return "<n>".join(texts)


def site_matches(pattern, masked_line):
    if pattern.startswith("re:"):
        return re.fullmatch(pattern[3:], masked_line) is not None
    return pattern == masked_line


def residual_columns(report, k, line):
    """The positions of the roundoff residuals among the numbers of line k, by RESIDUALS."""
    if report is None:
        return set()
    m = masked(line)
    out = set()
    for rep, pattern, columns, lines in RESIDUALS:
        if rep == report and k in lines and site_matches(pattern, m):
            out.update(columns)
    return out


def agree_to_10_digits(a, b):
    if a == b:
        return True
    big = max(abs(a), abs(b))
    return abs(a - b) <= 0.5 * 10.0 ** (math.floor(math.log10(big)) - 9)


def compare(base_text, new_text, mask_degen=False, report=None):
    """Return (failures, reviews, masked, residuals), each a list of strings naming the line."""
    base, new = base_text.splitlines(), new_text.splitlines()
    masked = []
    if mask_degen:
        base, nb = mask_f16(base)
        new, nn = mask_f16(new)
        if nb or nn:
            masked.append(f"block F.16: {nb} baseline line(s), {nn} new line(s)")
    failures, reviews, residuals = [], [], []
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
        columns = residual_columns(report, k, b)
        for j, (x, y) in enumerate(zip(bn, nn)):
            if x == y:
                continue
            fx, fy = float(x), float(y)
            if agree_to_10_digits(fx, fy):
                reviews.append(f"line {k}: {x} -> {y}")
            elif j in columns and max(abs(fx), abs(fy)) < RESIDUAL_BOUND:
                residuals.append(f"line {k}: {x} -> {y}")
            else:
                label = " [roundoff]" if max(abs(fx), abs(fy)) < ROUNDOFF else ""
                failures.append(f"line {k}: {x} -> {y}{label}\n    baseline: {b}\n    new:      {n}")
    return failures, reviews, masked, residuals


def baseline_names():
    manifest = json.loads((BASELINE / "manifest.json").read_text(encoding="utf-8"))
    return list(manifest["outputs"])


def check_report(name, verbose=False):
    new_path = RESULTS / f"{name}.txt"
    if not new_path.exists():
        skip(f"{new_path.relative_to(ROOT)} does not exist yet")
    mask_degen = name == "appf_xiang" and os.environ.get("PCSR_MASK_F16") == "1"
    failures, reviews, masked, residuals = compare(
        (BASELINE / f"{name}.txt").read_text(encoding="utf-8"),
        new_path.read_text(encoding="utf-8"), mask_degen, report=name)
    if verbose or failures:
        for title, items in (("masked", masked), ("for review", reviews),
                             ("roundoff residuals changed", residuals), ("FAILED", failures)):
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
        failures, reviews, _, residuals = compare(_text(name), _text(name), report=name)
        assert not failures and not reviews and not residuals, name


def test_rule_wall_clock_is_masked_and_step_counts_are_not():
    line = "    cost: 574120 Euler steps, 26.75 s (47 us/step) on the machine that ran this, the 3 update(s) of Eq. (20) a further 81.51 s"
    assert line in _text("tc4b_strong_lambda").splitlines()
    timed = line.replace("26.75 s", "1.02 s").replace("47 us/step", "2 us/step").replace("81.51 s", "3.1 s")
    failures, _, masked, _ = compare(line, timed)
    assert not failures and len(masked) == 1
    failures = compare(line, line.replace("574120", "574121"))[0]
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
    assert compare("x = 1.234567890123", "x = 1.234567890124") == ([], ["line 1: 1.234567890123 -> 1.234567890124"], [], [])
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
    failures, _, masked, _ = compare(base, offline, mask_degen=True)
    assert not failures and masked


# ---- the roundoff residuals (decision I18) -------------------------------------------------

def test_residual_sites_match_their_lines():
    for report, pattern, columns, lines in RESIDUALS:
        text = _text(report).split("\n")
        for k in lines:
            assert site_matches(pattern, masked(text[k - 1])), (report, k, pattern[:50])
            numbers = split_numbers(text[k - 1])[1]
            for j in columns:
                assert abs(float(numbers[j])) < RESIDUAL_BOUND, (report, k, j, numbers[j])


def test_residual_sites_cover_the_classified_count():
    # 80 printed residuals in e-notation (refactoring.md R5), plus the exact zeros printed in the
    # same columns: 6 in Appendix F's table (12 cells, 4 nonzero) and 5 of tc4b's "room to rise".
    cells = sum(len(columns) * len(lines) for _, _, columns, lines in RESIDUALS)
    assert cells == 80 + 8 + 5, cells


def test_rule_residual_passes_below_the_bound_and_fails_above():
    base = _text("tc4b_strong_lambda")
    line = "    Eq. (23) holds to 1.8e-15 at the Gaussian theta_u* and to 5.7e-14 at this row's"
    assert base.split("\n")[114 - 1] == line

    def changed(new_line):
        return base.replace(line, new_line)

    failures, _, _, residuals = compare(base, changed(line.replace("1.8e-15", "2.7e-15")),
                                        report="tc4b_strong_lambda")
    assert not failures and residuals == ["line 114: 1.8e-15 -> 2.7e-15"]
    assert len(compare(base, changed(line.replace("1.8e-15", "2.7e-09")), report="tc4b_strong_lambda")[0]) == 1
    assert len(compare(base, changed(line.replace("(23)", "(24)")), report="tc4b_strong_lambda")[0]) == 1
    # the same change, read without the list or at another line, still fails
    assert compare(base, changed(line.replace("1.8e-15", "2.7e-15")))[0]
    assert compare(line, line.replace("1.8e-15", "2.7e-15"), report="tc4b_strong_lambda")[0]


def test_rule_tiny_model_quantities_are_not_residuals():
    base = _text("tc4b_strong_lambda").split("\n")
    leak = base[17 - 1]                       # the gaussian row's leak, 1.7e-177
    assert "1.7e-177" in leak
    failures = compare(leak, leak.replace("1.7e-177", "2.9e-177"), report="tc4b_strong_lambda")[0]
    assert len(failures) == 1 and "[roundoff]" in failures[0]
    room = base[74 - 1]                       # "no": room to fall is a leak, not a residual
    assert "4.38e-223" in room
    assert compare(room, room.replace("4.38e-223", "4.39e-223"), report="tc4b_strong_lambda")[0]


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
