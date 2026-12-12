"""Each results/<name>.txt against its file in results/baseline/, BASELINE_FILE (refactoring.md §6 and §10.3).

The comparison rule was fixed in phase 0, before any new result existed:

1. Lines are compared one to one. The two files must have the same number of lines.
2. Wall-clock values are masked. In a line whose first non-blank text is `cost:`, every number
   followed by a unit of time (s, h, ms, min, us/step, microseconds) becomes <time>. Step counts
   and every other number in such a line are still compared. Lines with a mask are listed.
3. On each line, the text between the numbers must be identical, with one exception: the spaces
   directly before a number may lengthen or shorten by exactly the change in that number's width,
   so that the number keeps its right edge (a right-aligned column, such as 0.00e+00 against
   -2.22e-16). Such lines are listed as realigned and pass (decision I19).
4. A number printed differently is
   - for review, if the two values agree to 10 significant digits, that is, if
     |a - b| <= 0.5 x 10^(e - 9) with e = floor(log10(max(|a|, |b|))). This includes the same
     value printed differently, such as -0.0 against 0.0. Review numbers are listed and pass.
   - a roundoff residual, if the number sits at a site listed in RESIDUALS and both values are
     below RESIDUAL_BOUND (1e-10) in magnitude. Residual changes are listed and pass
     (decision I18).
   - an unstable value, if the number sits at a site listed in UNSTABLE and changes by no more
     than that site's bound. These are values the arithmetic decides rather than the model, each
     traced to its cause when it was listed (decision I19): a step count whose stopping test is
     crossed within one quantum of the largest derivative, and what is computed from it; the
     location of a maximum over a range where the function is flat to roundoff; a count that
     includes a tie broken by roundoff; a value that depends on the random draws; the largest
     value of a roundoff floor over a band, which moves by a quantum of the derivative. Unstable
     changes are listed and pass.
   - a failure otherwise. A failure in which both values are below 1e-10 in magnitude is labelled
     "roundoff", so that a tiny number outside the list can be told apart. The label does not
     change the verdict: it still fails.

A roundoff residual is a printed number that measures a quantity which is exactly zero in exact
arithmetic: the gap between two computations of one quantity, the defect of an identity, or a
derivative at a stationary point. Its digits are the floating-point arithmetic's, not the model's,
and its one claim is that it is small. Tiny numbers that are the model's own (the leak masses of
ts5, for example) are not residuals and are compared under the 10-digit rule.

A site in RESIDUALS or UNSTABLE applies only at its listed lines, and only where the line still
has its text; every other number on the line is compared as above.

5. A line whose wording the author changed after the baseline was printed passes if, and only if,
   it is listed in REWORDED with both texts exactly: the baseline's and the new. Such lines are
   listed as reworded.

6. The supplement's units and equations were renamed after the baseline (TS1 to TSD). In a line
   listed in RENAMED the baseline's names are first replaced by the new ones, by RENAMINGS, and the
   line is then compared as any other: its remaining text and every number under the rules above.

7. A line added after the baseline passes if, and only if, it is listed in ADDED with its line in
   the new file and its exact text. It is set aside, and the rest is compared line by line.

Option, off by default: PCSR_MASK_F16=1 masks block F.16 of tsc_xiang (Degen et al. 2015), which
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

# The reports were renamed after their units on 11 December 2026; the baseline is never regenerated and
# keeps the names it was written with. Report -> its file in results/baseline/, in the report order.
BASELINE_FILE = {
    "ts4_evaluation": "tc4_evaluation",
    "ts5_strong_lambda": "tc4b_strong_lambda",
    "ts6_probes": "tc5_probes",
    "ts7_lambda_alpha_sweep": "tc6_lambda_alpha_sweep",
    "ts8_threshold": "appa_threshold",
    "ts9_gain": "appb_gain",
    "tsa_utility_basis": "appc_utility_basis",
    "tsb_exclusion": "appd_exclusion",
    "tsc_xiang": "appf_xiang",
    "tsd_complexity": "appg_complexity",
}

# Lines reworded after the baseline, by the author's decision (rule 5): (report, line) -> the baseline's
# text, the new text, and the decision. The baseline itself is never regenerated.
REWORDED = {
    ("ts7_lambda_alpha_sweep", 49): (
        "      to theta_u* in 33 of them. What costs hours is theta_u*, not the mass conjunction.",
        "      to theta_u* in 33 of them. What exceeds the integration bound is theta_u*, not the mass "
        "conjunction.",
        "the author, 11 December 2026: at the C core's speed 'hours' holds only at the top of the range"),
}

# The supplement's new names in the printed lines (rule 6; the author, 11 December 2026: "change
# printed lines to match"). RENAMINGS is the whole vocabulary, applied in this order, and RENAMED
# lists the baseline's lines it applies to. In two table rows the name takes its padding with it, so
# that the columns stay where they were.
RENAMINGS = [
    ("TEXT CELL 3", "TS3"),
    ("APPENDIX A", "TS8"),
    ("APPENDIX B", "TS9"),
    ("APPENDIX C", "TSA"),
    ("APPENDIX D", "TSB"),
    ("APPENDIX G", "TSD"),
    ("Appendix A", "TS8"),
    ("Appendix B", "TS9"),
    ("Appendix C", "TSA"),
    ("the appendix quotes", "TS9 quotes"),
    ("Text cell 4", "TS4"),
    ("Text cell 5", "TS6"),
    ("Text cell 6", "TS7"),
    ("(build_grid, Code Cell 1)", "(build_grid, grid.py)"),
    ("code cell 1 renormalizes", "the network renormalizes"),
    ("one Code Cell 2 prints", "one TS4's report prints"),
    ("Code Cell 2's", "TS4's"),
    ("(Code Cell 2b)", "(TS5)"),
    ("(Code Cell 3 prints", "(TS6's report prints"),
    ("Code Cell 4's plane (121 cells) at each Z", "TS7's plane (121 cells) at each Z        "),
    ("CODE CELL 4", "TS7"),
    ("Code Cell 4", "TS7"),
    ("this notebook takes", "this supplement takes"),
    ("the rest of this cell", "the rest of this unit"),
    ("this cell reports", "this report prints"),
    ("this cell's", "this report's"),
    ("in every other cell (", "in every other report ("),
    ("Eq. A1", "Eq. 8.1"),
    ("Eq. (A2)", "Eq. (8.2)"),
    ("Eq. A5", "Eq. 8.5"),
    ("theta_u* of Eq. (B2) matches", "theta_u*, Eq. (9.2), matches"),
    ("Eq. (B2)", "Eq. (9.2)"),
    ("Eq. B2", "Eq. 9.2"),
    ("(C3)", "(A.3)"),
    ("Eq. (D3)", "Eq. (B.3)"),
    ("Eq. (D4)", "Eq. (B.4)"),
    ("(G1)_k| / lambda_max ", "(D.1)_k| / lambda_max"),
    ("(G1)", "(D.1)"),
    ("(G2)", "(D.2)"),
]
RENAMED = {
    "ts8_threshold": (
        1, 5, 11, 12, 137, 145, 146, 189, 200, 206, 217, 232, 233, 235, 241, 267, 303, 323, 348, 349
    ),
    "ts9_gain": (1, 32, 33, 41, 43, 68),
    "tsa_utility_basis": (1, 6, 31, 32, 38, 64),
    "tsb_exclusion": (1, 5, 16, 21, 51),
    "tsc_xiang": (15, 16, 17, 18, 177, 178, 196, 198, 203, 229, 230, 231),
    "tsd_complexity": (1, 2, 5, 6, 17, 22, 24, 51),
    "ts4_evaluation": (14, 59, 60, 62, 67, 69, 77, 84, 132, 220, 248),
    "ts5_strong_lambda": (40, 111, 124, 163, 261),
    "ts6_probes": (48, 56, 128, 133),
    "ts7_lambda_alpha_sweep": (132, 161, 187, 188),
}

# Lines the reports print that the baseline does not have (rule 7): (report, line of the new file)
# -> its text and the decision.
ADDED = {
    ("ts4_evaluation", 77): (
        "  the same flow run on past its halt, to 60 updates: theta_u = -7.567, dF~/d"
        "theta_u = -0.627 at the last update, shift +0.0009",
        "the author, 11 December 2026: the learning probe TS4 Part C quotes, printed nowhere before"),
}

# The roundoff residuals (decision I18). Each site: the report; the line with every number replaced
# by <n>, as an exact string or, for a table, a regular expression (prefix "re:"); the positions of
# the residuals among the line's numbers, from 0; and the lines it applies to. A site applies only
# at those lines and only where the line still has its text, so a line with the same words and a
# real value (tsa line 32 against line 31) is never covered.
RESIDUALS = [
    # TS8
    ("ts8_threshold", "  A = (X^T W X)^<n> X^T / theta_L gives theta_L A W X = I to <n>", (1,), (3,)),
    # TS9
    ("ts9_gain", "  theta_u* = <n>; dF~/dtheta_u there = <n>", (1,), (6,)),
    ("ts9_gain", "    (reduced gradient checked against the fixed point to <n>; tau_theta = <n>)", (0,), (72,)),
    # TSA
    ("tsa_utility_basis", "    no - all              <n>           <n>      <n>      <n>", (3,), (19,)),
    ("tsa_utility_basis", "    some - all            <n>           <n>      <n>      <n>", (2,), (20,)),
    ("tsa_utility_basis", "    (C<n>) m = <n>, theta_u in {<n>, <n>, <n>, <n>} and theta_u* = <n>: largest change of "
     "phi_S*(all) - phi_S*(some) <n>; its quadrature norm ranges <n> without theta_u* and <n> with it", (7,), (31,)),
    ("tsa_utility_basis", r"re:    (gaussian|flat|skewed low|skewed high)\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>", (3,),
     (45, 46, 47, 48)),
    ("tsa_utility_basis", "    largest span-B residual of the utility field: <n>", (0,), (65,)),
    ("tsa_utility_basis", "    B^T W B = I to <n>; k against the exact form to <n> (relative)", (0, 1), (102,)),
    # TSB
    ("tsb_exclusion", "  (Newton's method reproduces the exclusion convention's closed form to <n>)", (0,), (2,)),
    ("tsb_exclusion", "  at theta_u*: phi_u* agrees to <n>; c_y, as B^T W (ell_<n> + phi_L) under T, to <n>", (0, 2), (4,)),
    ("tsb_exclusion", "  phi_S*(T) - phi_S*(E) = <n> everywhere to <n>, against Eq. (D<n>)'s sigma_S Lambda / "
     "(sigma_L + sigma_S) = <n>", (1,), (5,)),
    ("tsb_exclusion", "  the read-out agrees to <n>", (0,), (6,)),
    ("tsb_exclusion", "            its closed form matches Newton on Eq. (<n>) to <n>;", (1,), (22,)),
    ("tsb_exclusion", "        c(g_L) - c(g_S) = <n> B^T W ell_<n> to <n>, the same for every entry", (2,), (30,)),
    ("tsb_exclusion", "        c(g_L) + c(g_S) = <n> B^T W phi_L to <n>, so the entry enters both alike", (1,), (31,)),
    ("tsb_exclusion", "        B^T W <n> = [<n>, <n>], so c_y cannot see the constant component of the", (1, 2), (35,)),
    ("tsb_exclusion", r"re:        (no|some|all)\s+<n>\s+unchanged to <n>", (1,), (38, 39, 40)),
    ("tsb_exclusion", "        sigma_L = sigma_S = <n>    at the same phi_u <n> (predicted (sigma_L - sigma_S)|ell_<n>|/S <n>);",
     (1,), (55,)),
    # TSC: the partition defect of the five cells (exactly 0 in the baseline; I19)
    ("tsc_xiang", "  the five cells partition the grid at every n, to <n>", (0,), (20,)),
    # TSC: the tilt difference and the width sum, zero by the reflection of the two entries
    ("tsc_xiang", r"re:\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>", (5, 6), (182, 183, 184, 185, 186, 187)),
    ("tsc_xiang", "  a cut at the midpoint of the log-odds scale carries no even component at all: width <n>", (0,), (189,)),
    ("tsc_xiang", "      max |sum_y c_y - <n> B^T W ell_<n>| over <n> n x <n> Lambda x <n> items: <n>", (5,), (200,)),
    # TSD: H's spectrum against Eq. (D.1) and against `stiffest_state_rate`
    ("tsd_complexity", r"re:\s+<n>\s+<n>\s+<n>\s+<n>", (2, 3), (8, 9, 10, 11, 12, 13, 14, 15, 16)),
    ("tsd_complexity", "    largest over all <n> configurations: <n> against Eq. (G<n>), <n> for `stiffest_state_rate`",
     (1, 3), (17,)),
    ("tsd_complexity", "    an orthonormal, a random and a rank-deficient basis: largest over <n> configurations <n>", (1,), (19,)),
    # TS4
    ("ts4_evaluation", "  PASS  Sec. <n>  F non-decreasing                                       min step = <n> (roundoff at "
     "the fixed point), at tau_error = <n> = tau_state / (<n> lambda_max(H))", (1,), (7,)),
    # the read-out's mass defect, zero because q is divided by its own sum (exactly 0 in the baseline; P3)
    ("ts4_evaluation", "  PASS  Eq. (<n>) read-out normalized                                     max |<n> - q-mass| = <n>",
     (2,), (8,)),
    ("ts4_evaluation", "  PASS  Sec. <n>  theta_u* of Eq. (B<n>) matches an independent bisection  closed form <n>, "
     "bisection <n>, relative gap <n>", (4,), (14,)),
    ("ts4_evaluation", "  PASS  Sec. <n>  F~ has an interior maximum in theta_u                  theta_u* = <n>, "
     "|dF~/dtheta_u| = <n>, margin over the asymptote = <n>", (2,), (15,)),
    ("ts4_evaluation", "    at a shared theta_u = <n> (a control): <n>", (1,), (168,)),
    # TS5; "room to rise" of "all" is 1 - P(all), exactly 0
    ("ts5_strong_lambda", "    at a shared theta_u = <n> (a control): <n>", (1,), (43,)),
    ("ts5_strong_lambda", r"re:\s+all\s+<n>\s+<n>\s+<n>\s+<n>\s+<n>", (4,), (76, 79, 82, 85, 88, 100)),
    ("ts5_strong_lambda", "  is that \"all\" keeps its all-region mass (it moves by <n>)", (0,), (106,)),
    ("ts5_strong_lambda", "    Eq. (<n>) holds to <n> at the Gaussian theta_u* and to <n> at this row's", (1, 2), (114,)),
    # TS6
    ("ts6_probes", "    B column <n>: parity odd   <<n>,b> = <n>  b(-Z) = <n>  b(<n>) = <n>  b(+Z) = <n>", (2,), (19,)),
    ("ts6_probes", "    B column <n>: parity even  <<n>,b> = <n>  b(-Z) = <n>  b(<n>) = <n>  b(+Z) = <n>", (2,), (20,)),
    ("ts6_probes", "    max discrepancy = <n>", (0,), (30,)),
    ("ts6_probes", "  phi_S contrasts across all settings: max deviation = <n>", (0,), (40,)),
    ("ts6_probes", "  (against <n> at fixed theta_u: re-learning theta_u* per", (0,), (64,)),
    ("ts6_probes", r"re:  mu_u_<n>(\s+<n>){8}", (8,), (97, 98, 99, 100, 101, 102, 103, 104)),
    ("ts6_probes", "  phi_S*(+v) + phi_S*(-v) = <n> phi_S*(<n>) to <n> in every case.", (2,), (106,)),
    ("ts6_probes", "    max deviation over <n>x<n> settings, <n> |theta_u|, <n> utterances = <n>", (4,), (140,)),
    ("ts6_probes", "    max deviation of the all-some phi_S contrast over the plane = <n>", (0,), (145,)),
    ("ts6_probes", "    against <n> at fixed theta_u. mu_u reaches the", (0,), (165,)),
]

# Unstable values (decision I19). Each site: the report, the masked line, the positions of the
# unstable numbers, the lines, the largest change allowed (absolute), and the cause, as traced when
# the site was listed (refactoring.md, P2 process and P3 process). A site applies only at its lines and only where
# the line still has its text.
UNSTABLE = [
    # Step counts: near the fixed point the largest derivative moves in quanta of about 1e-3 of its
    # value, and a one-ulp difference moves the step on which it first falls below the tolerance.
    # The two traces agree to that quantum (ts4: 2.6e-3 relative; tsd: 1.3e-3).
    ("ts4_evaluation", "  some         <n>    <n>    <n>    <n>   <n>   [<n>, <n>]", (4,), (26,), 2,
     "steps: the stopping test crossed one quantum earlier or later"),
    ("tsd_complexity", "      <n>   <n>       <n>       <n>     <n>      <n>           <n>      <n>           <n>",
     (4,), (42,), 2, "steps: the stopping test crossed one quantum earlier or later"),
    ("tsd_complexity", "      <n>   <n>       <n>       <n>     <n>      <n>           <n>      <n>           <n>",
     (5, 8), (42,), 0.05, "computed from that step count: N / kappa and N dt / tau_phi"),
    ("tsd_complexity", "      <n>   <n>       <n>       <n>     <n>      <n>           <n>      <n>           <n>",
     (6,), (42,), 0.001, "computed from that trace: the decay over its second half"),
    ("ts4_evaluation", "  PASS  Sec. <n>(iii) relaxation rate independent of phi_L               rate per unit time "
     "no=<n>, some=<n>, all=<n> (relative spread <n>)", (4,), (10,), 5e-7,
     "computed from the same traces: the rates' spread, fitted on their quantized tails"),
    # The random draws: NumPy's generator in place of PyTorch's (phase 2). Fed PyTorch's draws, the
    # NumPy code prints line 9's baseline value exactly. Line 11 is also a roundoff measurement: a
    # central difference of the quadratic F, exact in exact arithmetic, at step 1e-6.
    ("ts4_evaluation", "  PASS  Eq. (<n>) Hessian negative definite                               max over unit "
     "directions = <n>", (1,), (9,), 0.1, "draws: the 2400 unit directions"),
    ("ts4_evaluation", "  PASS  Sec. <n> messages are gradients of Eq. (<n>)                        max relative "
     "error = <n>", (2,), (11,), 1e-4, "draws and roundoff: the off-equilibrium point"),
    # A maximum located over a range where R^2 is flat to roundoff (the line below it says
    # "Lambda: flat over the searched range"): e^-Lambda < 1e-13 on all of it. Bound: the band.
    ("tsc_xiang", "  absolute_min  q_lit        <n>     <n>   <n>       <n> to <n>      <n> to <n>     <n>-<n>, <n>-<n>",
     (1,), (80,), 96.0, "flat: the golden-section search's tie-breaks over 32 to 128"),
    # A count with one tie: in cell (alpha, Lambda) = (10, 3) the shift is zero, so |tempering| and
    # |utility| are equal (2.35e-12) and roundoff decides which is larger.
    ("ts7_lambda_alpha_sweep", "    tempering larger in magnitude in <n> of the <n> cells where either is above "
     "roundoff; shift and utility part of opposite sign in <n>", (0,), (36,), 1, "tie: one cell"),
    # The roundoff floor: the largest derivative over the last 2000 steps past convergence. The
    # derivative moves in quanta of about 2.8e-14 there, and the band's largest value moved by one
    # quantum (phase 3: 5.4834004e-10 -> 5.4831162e-10), across the rounding boundary of the ratio.
    ("ts5_strong_lambda", "    the floor per unit of lambda_max(H) = <n> / <n> = <n>, against "
     "DERIVATIVE_TOLERANCE_PER_RATE = <n>", (2,), (228,), 2e-16,
     "floor: its largest value over the band moves by a derivative quantum"),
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


def unstable_bounds(report, k, line):
    """{position: (bound, cause)} for the unstable numbers of line k, by UNSTABLE."""
    if report is None:
        return {}
    m = masked(line)
    out = {}
    for rep, pattern, columns, lines, bound, cause in UNSTABLE:
        if rep == report and k in lines and site_matches(pattern, m):
            out.update({j: (bound, cause) for j in columns})
    return out


def realigned(bt, bn, nt, nn):
    """True if the texts differ only in the spaces before numbers, each by the change in that
    number's width, so that every number keeps its right edge (rule 3)."""
    if len(bt) != len(nt) or len(bn) != len(nn) or bt[-1] != nt[-1]:
        return False
    for i in range(len(bn)):
        a, b = bt[i], nt[i]
        if a.rstrip(" ") != b.rstrip(" ") or len(a) + len(bn[i]) != len(b) + len(nn[i]):
            return False
    return True


def agree_to_10_digits(a, b):
    if a == b:
        return True
    big = max(abs(a), abs(b))
    return abs(a - b) <= 0.5 * 10.0 ** (math.floor(math.log10(big)) - 9)


def rename(line):
    """`line` with the supplement's former names replaced by the new ones (rule 6)."""
    for old, name in RENAMINGS:
        line = line.replace(old, name)
    return line


def set_aside(new, report):
    """`new` without the lines ADDED lists for `report`, and those lines (rule 7)."""
    listed = {k for (rep, k), (text, _) in ADDED.items()
              if rep == report and k <= len(new) and new[k - 1] == text}
    return [line for k, line in enumerate(new, start=1) if k not in listed], sorted(listed)


def compare(base_text, new_text, mask_degen=False, report=None):
    """Return (failures, reviews, masked, residuals, unstable), each a list of strings naming the
    line. Realigned lines (rule 3) are listed under reviews."""
    base, new = base_text.splitlines(), new_text.splitlines()
    masked = []
    if mask_degen:
        base, nb = mask_f16(base)
        new, nn = mask_f16(new)
        if nb or nn:
            masked.append(f"block F.16: {nb} baseline line(s), {nn} new line(s)")
    failures, reviews, residuals, unstable = [], [], [], []
    new, added = set_aside(new, report)
    reviews.extend(f"line {k} of the new file: added" for k in added)
    if len(base) != len(new):
        failures.append(f"line count: baseline {len(base)}, new {len(new)}")
    for k, (b, n) in enumerate(zip(base, new), start=1):
        b, mb = mask_wall_clock(b)
        n, mn = mask_wall_clock(n)
        if mb or mn:
            masked.append(f"line {k}: {b.strip()[:100]}")
        if b == n:
            continue
        if (report, k) in REWORDED:
            old, wording, _ = REWORDED[(report, k)]
            if b == old and n == wording:
                reviews.append(f"line {k}: reworded")
                continue
        original = b                      # the residual and unstable sites are the baseline's own text
        if k in RENAMED.get(report, ()):
            b = rename(b)
            reviews.append(f"line {k}: renamed")
        bt, bn = split_numbers(b)
        nt, nn = split_numbers(n)
        if bt != nt:
            if not realigned(bt, bn, nt, nn):
                failures.append(f"line {k}: text differs\n    baseline: {b}\n    new:      {n}")
                continue
            reviews.append(f"line {k}: realigned")
        columns = residual_columns(report, k, original)
        bounds = unstable_bounds(report, k, original)
        for j, (x, y) in enumerate(zip(bn, nn)):
            if x == y:
                continue
            fx, fy = float(x), float(y)
            if agree_to_10_digits(fx, fy):
                reviews.append(f"line {k}: {x} -> {y}")
            elif j in columns and max(abs(fx), abs(fy)) < RESIDUAL_BOUND:
                residuals.append(f"line {k}: {x} -> {y}")
            elif j in bounds and abs(fx - fy) <= bounds[j][0]:
                unstable.append(f"line {k}: {x} -> {y} ({bounds[j][1]})")
            else:
                label = " [roundoff]" if max(abs(fx), abs(fy)) < ROUNDOFF else ""
                failures.append(f"line {k}: {x} -> {y}{label}\n    baseline: {b}\n    new:      {n}")
    return failures, reviews, masked, residuals, unstable


def baseline_names():
    manifest = json.loads((BASELINE / "manifest.json").read_text(encoding="utf-8"))
    assert list(manifest["outputs"]) == list(BASELINE_FILE.values())
    return list(BASELINE_FILE)


def baseline_text(name):
    return (BASELINE / f"{BASELINE_FILE[name]}.txt").read_text(encoding="utf-8")


def check_report(name, verbose=False):
    new_path = RESULTS / f"{name}.txt"
    if not new_path.exists():
        skip(f"{new_path.relative_to(ROOT)} does not exist yet")
    mask_degen = name == "tsc_xiang" and os.environ.get("PCSR_MASK_F16") == "1"
    failures, reviews, masked, residuals, unstable = compare(
        baseline_text(name),
        new_path.read_text(encoding="utf-8"), mask_degen, report=name)
    if verbose or failures:
        for title, items in (("masked", masked), ("for review", reviews),
                             ("roundoff residuals changed", residuals),
                             ("unstable values changed (I19)", unstable), ("FAILED", failures)):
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
    return baseline_text(name)


def test_rule_every_baseline_file_matches_itself():
    for name in baseline_names():
        failures, reviews, _, residuals, unstable = compare(_text(name), _text(name), report=name)
        assert not failures and not reviews and not residuals and not unstable, name


def test_rule_wall_clock_is_masked_and_step_counts_are_not():
    line = "    cost: 574120 Euler steps, 26.75 s (47 us/step) on the machine that ran this, the 3 update(s) of Eq. (20) a further 81.51 s"
    assert line in _text("ts5_strong_lambda").splitlines()
    timed = line.replace("26.75 s", "1.02 s").replace("47 us/step", "2 us/step").replace("81.51 s", "3.1 s")
    failures, _, masked, _, _ = compare(line, timed)
    assert not failures and len(masked) == 1
    failures = compare(line, line.replace("574120", "574121"))[0]
    assert len(failures) == 1
    line = "cost: K =   101: lambda_max(H) 0.00003 s, 70865 steps at 45.5 microseconds each"
    assert line in _text("tsd_complexity").splitlines()
    assert not compare(line, line.replace("0.00003 s", "0.00001 s").replace("45.5 mic", "3.2 mic"))[0]
    assert compare(line, line.replace("70865", "70866"))[0]
    line2 = "    cost: the same inference at theta_u* = 1521.5 would be 4.48e+08 steps, about 5.8 h, at a separation of 9.3e+06"
    assert not compare(line2, line2.replace("5.8 h", "0.3 h"))[0]
    assert compare(line2, line2.replace("4.48e+08", "4.49e+08"))[0]


def test_rule_wall_clock_mask_only_in_cost_lines():
    line = "  theta_u: 0.0000 -> -5.285227, halted after 15 update(s) at tau_theta = 20;  theta_u* = -28.4375 (Eq. B2)"
    assert compare(line, line.replace("15 update", "16 update"))[0]


def test_rule_tenth_digit():
    assert compare("x = 1.234567890123", "x = 1.234567890124") == ([], ["line 1: 1.234567890123 -> 1.234567890124"], [], [], [])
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


def test_rule_reworded_passes_only_as_listed():
    (report, k), (old, wording, _) = next(iter(REWORDED.items()))
    base = _text(report).splitlines()
    assert base[k - 1] == old
    new = base.copy()
    new[k - 1] = wording
    failures, reviews, *_ = compare("\n".join(base), "\n".join(new), report=report)
    assert not failures and f"line {k}: reworded" in reviews
    new[k - 1] = wording + "."                               # any other wording still fails
    assert compare("\n".join(base), "\n".join(new), report=report)[0]
    new[k - 1] = wording                                     # and the listing is for its own line only
    moved = base[:k - 1] + [base[k - 1], wording] + base[k:]
    assert compare("\n".join(base + [""]), "\n".join(moved), report=report)[0]


def test_rule_renamed_lines_keep_their_numbers_checked():
    for report, lines in RENAMED.items():
        base = _text(report).splitlines()
        for k in lines:
            old = base[k - 1]
            assert rename(old) != old, (report, k)
            # a name may not add or remove a number where a site counts them
            if residual_columns(report, k, old) or unstable_bounds(report, k, old):
                assert len(split_numbers(rename(old))[1]) == len(split_numbers(old)[1]), (report, k)
    base = _text("tsb_exclusion").splitlines()
    assert 5 in RENAMED["tsb_exclusion"] and "Eq. (D3)" in base[5 - 1]

    def run(line, k=5):
        new = base.copy()
        new[k - 1] = line
        return compare("\n".join(base), "\n".join(new), report="tsb_exclusion")

    renamed = rename(base[5 - 1])
    failures, reviews, *_ = run(renamed)
    assert not failures and reviews == ["line 5: renamed"]
    failures, _, _, residuals, _ = run(re.sub(r"to \S+,", "to 9.0e-14,", renamed))      # still a residual
    assert not failures and residuals
    assert run(renamed.replace("= +4.000000", "= +4.000001"))[0]                   # a number
    assert run(renamed.replace("everywhere", "nearly everywhere"))[0]              # another word
    assert run(renamed.replace("(B.3)", "(B.4)"))[0]                               # the wrong name
    assert 1 in RENAMED["tsb_exclusion"] and 2 not in RENAMED["tsb_exclusion"]
    assert run(base[2 - 1] + " Appendix A", 2)[0]                                  # a line not listed


def test_rule_added_line_passes_only_as_listed():
    (report, k), (text, _) = next(iter(ADDED.items()))
    base = _text(report).splitlines()

    def run(line, at=k):
        return compare("\n".join(base), "\n".join(base[:at - 1] + [line] + base[at - 1:]), report=report)

    failures, reviews, *_ = run(text)
    assert not failures and reviews == [f"line {k} of the new file: added"]
    assert run(text.replace("60", "61"))[0]
    assert run(text, at=k + 1)[0]


def test_results_print_the_added_lines_and_no_former_name():
    for (report, k), (text, _) in ADDED.items():
        assert (RESULTS / f"{report}.txt").read_text(encoding="utf-8").splitlines()[k - 1] == text
    former = re.compile(r"(?i:text cell|code cell|this notebook|every other cell)|APPENDIX|Appendi(?:x|ces)\b|Eqs?\. \(?[A-G]\d")
    for name in baseline_names():
        for k, line in enumerate((RESULTS / f"{name}.txt").read_text(encoding="utf-8").splitlines(), 1):
            assert not former.search(line), f"{name} line {k}: {line}"


def test_rule_f16_mask_is_opt_in():
    base = _text("tsc_xiang")
    offline = base[:base.index("F.16 ")] + (
        "F.16 TWO ELICITATIONS OF ONE PRIOR\n"
        "  NOT RUN: the files could not be read (URLError). The block needs a connection;\n")
    assert compare(base, offline)[0]
    failures, _, masked, _, _ = compare(base, offline, mask_degen=True)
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
    # same columns: 6 in TSC's table (12 cells, 4 nonzero) and 5 of ts5's "room to rise";
    # plus TSC's partition defect, an exact zero added under I19; plus ts4's
    # read-out mass defect, an exact zero added in phase 3.
    cells = sum(len(columns) * len(lines) for _, _, columns, lines in RESIDUALS)
    assert cells == 80 + 8 + 5 + 1 + 1, cells


def test_rule_residual_passes_below_the_bound_and_fails_above():
    base = _text("ts5_strong_lambda")
    line = "    Eq. (23) holds to 1.8e-15 at the Gaussian theta_u* and to 5.7e-14 at this row's"
    assert base.split("\n")[114 - 1] == line

    def changed(new_line):
        return base.replace(line, new_line)

    failures, _, _, residuals, _ = compare(base, changed(line.replace("1.8e-15", "2.7e-15")),
                                        report="ts5_strong_lambda")
    assert not failures and residuals == ["line 114: 1.8e-15 -> 2.7e-15"]
    assert len(compare(base, changed(line.replace("1.8e-15", "2.7e-09")), report="ts5_strong_lambda")[0]) == 1
    assert len(compare(base, changed(line.replace("(23)", "(24)")), report="ts5_strong_lambda")[0]) == 1
    # the same change, read without the list or at another line, still fails
    assert compare(base, changed(line.replace("1.8e-15", "2.7e-15")))[0]
    assert compare(line, line.replace("1.8e-15", "2.7e-15"), report="ts5_strong_lambda")[0]


def test_rule_tiny_model_quantities_are_not_residuals():
    base = _text("ts5_strong_lambda").split("\n")
    leak = base[17 - 1]                       # the gaussian row's leak, 1.7e-177
    assert "1.7e-177" in leak
    failures = compare(leak, leak.replace("1.7e-177", "2.9e-177"), report="ts5_strong_lambda")[0]
    assert len(failures) == 1 and "[roundoff]" in failures[0]
    room = base[74 - 1]                       # "no": room to fall is a leak, not a residual
    assert "4.38e-223" in room
    assert compare(room, room.replace("4.38e-223", "4.39e-223"), report="ts5_strong_lambda")[0]


# ---- realigned columns and unstable values (decision I19) ---------------------------------------

def test_rule_realigned_column_passes_and_other_spacing_fails():
    base = _text("ts5_strong_lambda")
    line = base.split("\n")[76 - 1]
    assert line.endswith("      1.00e+00      0.00e+00")
    wider = line[:-len("      0.00e+00")] + "     -2.22e-16"     # right edge kept

    def run(new_line, report="ts5_strong_lambda"):
        lines = base.split("\n")
        lines[76 - 1] = new_line                     # line 88 has the same text; only 76 changes
        return compare(base, "\n".join(lines), report=report)

    failures, reviews, _, residuals, _ = run(wider)
    assert not failures and "line 76: realigned" in reviews and residuals == ["line 76: 0.00e+00 -> -2.22e-16"]
    # padding that moves a right edge, the numbers unchanged: a failure
    failures = run(line.replace("      0.00e+00", "       0.00e+00"))[0]
    assert len(failures) == 1 and "text differs" in failures[0]
    # a changed word, the padding realigned: a failure
    failures = run(wider.replace("all", "any"))[0]
    assert len(failures) == 1 and "text differs" in failures[0]
    # realignment passes the spacing only; the number itself is compared as before
    failures = compare("x  1.5", "x 11.5")[0]
    assert len(failures) == 1 and "1.5 -> 11.5" in failures[0]


def test_unstable_sites_match_their_lines():
    for report, pattern, columns, lines, bound, cause in UNSTABLE:
        text = _text(report).split("\n")
        for k in lines:
            assert site_matches(pattern, masked(text[k - 1])), (report, k, pattern[:50])
            assert max(columns) < len(split_numbers(text[k - 1])[1]), (report, k)
        assert bound > 0 and cause


def test_rule_unstable_passes_within_its_bound_only():
    base = _text("ts4_evaluation")
    line = base.split("\n")[26 - 1]
    assert "138390" in line

    def changed(old, new):
        return base.replace(line, line.replace(old, new))

    failures, _, _, _, unstable = compare(base, changed("138390", "138389"), report="ts4_evaluation")
    assert not failures and len(unstable) == 1 and unstable[0].startswith("line 26: 138390 -> 138389")
    assert compare(base, changed("138390", "138393"), report="ts4_evaluation")[0]        # beyond 2
    assert compare(base, changed("0.5684", "0.5685"), report="ts4_evaluation")[0]        # not listed
    assert compare(base, changed("138390", "138389"))[0]                                 # no report
    assert compare(line, line.replace("138390", "138389"), report="ts4_evaluation")[0]   # other line


def test_rule_unstable_floor_ratio():
    base = _text("ts5_strong_lambda")
    line = base.split("\n")[228 - 1]
    assert "= 4.548e-13, against" in line

    def changed(old, new):
        return base.replace(line, line.replace(old, new))

    failures, _, _, _, unstable = compare(base, changed("4.548e-13", "4.547e-13"), report="ts5_strong_lambda")
    assert not failures and len(unstable) == 1 and unstable[0].startswith("line 228: 4.548e-13 -> 4.547e-13")
    assert compare(base, changed("4.548e-13", "4.545e-13"), report="ts5_strong_lambda")[0]   # beyond 2e-16
    assert compare(base, changed("5.483e-10", "5.482e-10"), report="ts5_strong_lambda")[0]   # the floor itself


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
