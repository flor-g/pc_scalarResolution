"""The numbers the paper quotes, against the numbers the reports record (refactoring.md §4, §8 phase 5).

Each entry names a line of the paper by an anchor (text that occurs on that line and no other; an
anchor opening with '|' is the label a table row starts with), and where on the line the number sits: a template whose {} is the number, or a column of a table row.
The number is read from the paper as it stands, formatted from results/numbers.json as the paper
formats it, and the two must agree. So the test reads the prose afresh each time: when a sentence is
rewritten so that its anchor or template no longer matches, the entry fails as "not found", and the
table below is brought up to date with the prose.

Formats: a format spec such as ".4f" or "+.2f" (the paper's minus sign, U+2212, is read as "-");
"pct.1f" (a share as per cent); "word" (zero to ten in words, larger numbers in digits); "sci"
(m\\times10^e, with the paper's digits of m); ">" (the paper states a lower bound, which the value
must exceed).

The fast tests read results/numbers.json. The slow test (marked `slow`) recomputes the numbers of
every report the file holds, without writing anything, and requires the same file exactly; run
`python -m pytest -m "not slow"` to skip it.

Coverage, 11 December 2026: every number in short_version.md that a report computes, and the
quotations in draft2.md of the same blocks. Not yet covered in draft2.md: refactoring.md R22.
"""

import contextlib
import importlib
import io
import re
from pathlib import Path

import pytest

from pcsr import numbers

ROOT = Path(__file__).resolve().parent.parent
SHORT = "thesis/short_version.md"
DRAFT = "thesis/draft2.md"

WORDS = "zero one two three four five six seven eight nine ten".split()
NUMBER = r"[−+\-]?\d[\d,]*(?:\.\d+)?"
FORMAT_PATTERN = {"word": r"[a-z]+|\d+", "sci": r"\d(?:\.\d+)?\\times ?10\^\{?\d+\}?"}


def at(path):
    """The value at 'report/key/...' in results/numbers.json."""
    return lambda data: numbers.lookup(data, path)


def times(factor, path):
    return lambda data: factor * numbers.lookup(data, path)


def sum_of(*paths):
    return lambda data: sum(numbers.lookup(data, p) for p in paths)


def peak(path):
    """1-based position of a profile's largest mass."""
    def value(data):
        profile = numbers.lookup(data, path)
        return 1 + max(range(len(profile)), key=lambda i: profile[i])
    return value


def entry(file, anchor, where, value, fmt):
    """One quotation: `where` is a template with {} or an int (a table column, 1 = first after
    the row label)."""
    return pytest.param(file, anchor, where, value, fmt,
                        id=f"{Path(file).stem}: {anchor[:40]} | {where}")


def row(file, label, columns):
    """Entries for a table row: `columns` maps a column to (value, fmt)."""
    return [entry(file, label, col, value, fmt) for col, (value, fmt) in columns.items()]


# ------------------------------------------------------------------------------------- tables
PRIORS = {"gaussian": r"| $\mathcal N(0,1)$ in $\zeta$ |", "flat": r"| $\mathrm{Beta}(1,1)$ |",
          "skewed low": r"| $\mathrm{Beta}(1,3)$ |", "skewed high": r"| $\mathrm{Beta}(3,1)$ |",
          "delta (all)": r"| $\mathrm{Beta}(64,1)$ |"}
SWEEP = "tc4b_strong_lambda/prior sweep"


def table_1(file, first):
    """Table 1: mass on the cell of *all* under *some* at Lambda = 512. draft2.md has P_0(all) first."""
    out = []
    for name, label in PRIORS.items():
        some = f"{SWEEP}/{name}/some"
        cols = {} if first == 1 else {1: (at(f"{SWEEP}/{name}/prior_upper_mass"), ".4f")}
        for offset, (key, fmt) in enumerate((("baseline_upper", ".4f"), ("full_upper", ".4f"),
                                             ("shift", "+.4f"), ("tempering", "+.4f"),
                                             ("utility", "+.4f"))):
            cols[first + offset] = (at(f"{some}/{key}"), fmt)
        out += row(file, label, cols)
    return out


CONDITIONS = {("absolute_max", "shape"): "| Maximum, shapes |",
              ("absolute_max", "artifact"): "| Maximum, artefacts |",
              ("absolute_min", "shape"): "| Minimum, shapes |",
              ("absolute_min", "artifact"): "| Minimum, artefacts |"}


def table_2(file):
    """Table 2: movement in mean scale position relative to the elicited prior (F.8)."""
    out = []
    for (cls, img), label in CONDITIONS.items():
        out += row(file, label, {i + 1: (at(f"appf_xiang/F.8/{cls}/{img}/{key}"), "+.2f")
                                 for i, key in enumerate(("q_lit - p_0", "model - p_0", "data - p_0"))})
    return out


F3 = "appf_xiang/F.3"
F14 = "appf_xiang/F.14"
REAL = "tc4b_strong_lambda/realizability/delta (all)"
LEAST = "appa_threshold/least n"
MOVES = "appc_utility_basis/plane/mode moves"
max_least_n = lambda data: max(v["n"] for k, v in numbers.lookup(
    data, f"{LEAST}/Lambda 512, Z 6").items())

ENTRIES = [
    # ------------------------------------------------------------------ short_version.md
    entry(SHORT, "and the concentrated $\\mathrm{Beta}(64,1)$, which places", "{} per cent",
          at(f"{SWEEP}/delta (all)/prior_upper_mass"), "pct.1f"),
    *table_1(SHORT, 1),
    entry(SHORT, "Settlement reduces the mass on the cell of *all* from", "from {} to",
          at(f"{SWEEP}/delta (all)/some/baseline_upper"), ".2f"),
    entry(SHORT, "Settlement reduces the mass on the cell of *all* from", "to {}, although",
          at(f"{SWEEP}/delta (all)/some/full_upper"), ".2f"),
    entry(SHORT, "mode position begins to hold at a least $n$", "examined up to {}.",
          at(f"{LEAST}/top"), "word"),
    entry(SHORT, "mode position begins to hold at a least $n$", "{} atoms are required",
          max_least_n, "word"),
    entry(SHORT, "Strengthening is not consistent. At $Z=6$", "below approximately $s={}$",
          lambda d: max(numbers.lookup(d, f"{MOVES}/up/tempered mode s")), ".2f"),
    entry(SHORT, "Strengthening is not consistent. At $Z=6$", "below approximately $s={}$",
          lambda d: min(numbers.lookup(d, f"{MOVES}/down/tempered mode s")), ".2f"),
    *table_2(SHORT),
    entry(SHORT, "For maximum adjectives, the entry is sufficient.", "$R^2$ above {}",
          at(f"{F3}/absolute_max/model/r2"), ">"),
    entry(SHORT, "For maximum adjectives, the entry is sufficient.", "$R^2$ above {}",
          at(f"{F3}/absolute_max/q_lit/r2"), ">"),
    entry(SHORT, "For minimum adjectives, the entry is insufficient.", "($R^2={}$)",
          at(f"{F14}/a/absolute_min/artifact/elicited/model"), ".3f"),
    entry(SHORT, "For minimum adjectives, the entry is insufficient.", "poor for shapes ({})",
          at(f"{F14}/a/absolute_min/shape/elicited/model"), ".3f"),
    entry(SHORT, "The truth judgements also call into question", "comes from {} participants",
          at("appf_xiang/F.15/c/shape/participants"), "word"),
    entry(SHORT, "The truth judgements also call into question", "without the {} participants",
          at("appf_xiang/F.15/c/artifact/participants"), "word"),

    # ------------------------------------------------------------------ draft2.md
    entry(DRAFT, "tests a more concentrated expectation of the upper endpoint", "with {} per cent",
          at(f"{SWEEP}/delta (all)/prior_upper_mass"), "pct.1f"),
    *table_1(DRAFT, 2),
    # §4.1.5, realizability under Beta(64, 1) at Lambda = 512
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "first hold at $|\\theta_u|={}$", at(f"{REAL}/mode position/theta_u"), ".3f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "first hold at $|\\theta_u|={}$", at(f"{REAL}/mode conjunction/theta_u"), ".3f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "where $\\lambda_{{\\max}}(H)={}$. The mass", at(f"{REAL}/mode position/rate"), ".1f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "The mass conjunction first holds at $|\\theta_u|={}$",
          at(f"{REAL}/mass conjunction/theta_u"), ".3f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "where $\\lambda_{{\\max}}(H)={}$, requiring", at(f"{REAL}/mass conjunction/rate"), ".1f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "separation of approximately {} under", times(4, f"{REAL}/mass conjunction/rate"), ".0f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "halts at $\\theta_u={}$", at(f"{REAL}/halt/theta_u"), ".3f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "after {} updates", at(f"{REAL}/halt/updates"), "word"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "required timescale separation of {}.", times(4, f"{REAL}/halt/rate"), ",.0f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "$\\theta_u^\\ast={}$", at(f"{REAL}/theta_star"), ".2f"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "estimated to require ${}$ steps", at(f"{REAL}/run/steps at theta_star"), "sci"),
    entry(DRAFT, "how far learning must proceed before the conjunctions",
          "and a separation of ${}$", times(4, f"{REAL}/star_rate"), "sci"),
    # §4.1.7, the least number of atoms
    entry(DRAFT, "an open marker indicates that at least one lexical entry fails",
          "{} atoms are required", max_least_n, "word"),
    *[entry(DRAFT, "an open marker indicates that at least one lexical entry fails", template,
            at(f"{LEAST}/gaussian by n/{n}/P(all | some)"), ".2f")
      for n, template in ((2, "rounds to {} for"), (3, "rounds to {} for"), (4, "rounds to {} for"),
                          (5, "falls to {} at five"), (6, "{} at six"), (7, "{} at seven"),
                          (8, "{} at eight"), (10, "{} at ten"))],
    entry(DRAFT, "the direction of mode displacement relative to the literal baseline",
          "below approximately $s={}$", lambda d: max(numbers.lookup(d, f"{MOVES}/up/tempered mode s")),
          ".4f"),
    entry(DRAFT, "the direction of mode displacement relative to the literal baseline",
          "At a literal mode of $s={}$", lambda d: min(numbers.lookup(d, f"{MOVES}/down/tempered mode s")),
          ".4f"),
    entry(DRAFT, "the direction of mode displacement relative to the literal baseline",
          "in all {} plane cells", sum_of(f"{MOVES}/up/cells", f"{MOVES}/down/cells"), "word"),
    entry(DRAFT, "the direction of mode displacement relative to the literal baseline",
          "in all {} plane cells", sum_of(f"{MOVES}/up/summed slope agrees",
                                          f"{MOVES}/down/summed slope agrees"), "word"),
    entry(DRAFT, "Scalar implicature does not require explicit within-trial competition",
          "above approximately $s={}$", lambda d: min(numbers.lookup(d, f"{MOVES}/down/tempered mode s")),
          ".4f"),
    entry(DRAFT, "Scalar implicature does not require explicit within-trial competition",
          "lies between {} and 10", lambda d: min(v["n"] for v in numbers.lookup(
              d, f"{LEAST}/Lambda 512, Z 6").values()), "d"),
    entry(DRAFT, "Scalar implicature does not require explicit within-trial competition",
          "between 7 and {} according", max_least_n, "d"),
    entry(DRAFT, "The least number is not a constant of the architecture",
          "lies between {} and 10", lambda d: min(v["n"] for v in numbers.lookup(
              d, f"{LEAST}/Lambda 512, Z 6").values()), "d"),
    entry(DRAFT, "The least number is not a constant of the architecture",
          "between 7 and {} according", max_least_n, "d"),
    # §4.2, Xiang et al. (2022)
    entry(DRAFT, "Using R1 to translate elicited priors", "$R^2={}$ under the uniform",
          at(f"{F14}/a/absolute_max/both/uniform/model"), ".3f"),
    entry(DRAFT, "Using R1 to translate elicited priors", "compared with {} under the elicited",
          at(f"{F14}/a/absolute_max/both/elicited/model"), ".3f"),
    entry(DRAFT, "Using R1 to translate elicited priors", "The minimum class gives {} compared",
          at(f"{F14}/a/absolute_min/both/uniform/model"), ".3f"),
    entry(DRAFT, "Using R1 to translate elicited priors", "compared with {}. The notebook",
          at(f"{F14}/a/absolute_min/both/elicited/model"), ".3f"),
    *[entry(DRAFT, "The bars denote means over the scored rows.", template, at(f"{F3}/{path}"), fmt)
      for template, path, fmt in (
          ("reaches $R^2={}$ for the maximum", "absolute_max/model/r2", ".3f"),
          ("for the maximum class at $n={}$", "absolute_max/model/n", "d"),
          ("for the maximum class at $n=16$, $\\Lambda={}$", "absolute_max/model/lam", ".2f"),
          ("and {} for the minimum class", "absolute_min/model/r2", ".3f"),
          ("for the minimum class at $n={}$", "absolute_min/model/n", "d"),
          ("for the minimum class at $n=4$, $\\Lambda={}$", "absolute_min/model/lam", ".2f"),
          ("the literal listener reaches {} at", "absolute_max/q_lit/r2", ".3f"),
          ("{} at $n=126$", "absolute_max/q_lit/r2", ".3f"),
          ("at $n={}$, $\\Lambda=7.75$", "absolute_max/q_lit/n", "d"),
          ("$\\Lambda={}$, and 0.124", "absolute_max/q_lit/lam", ".2f"),
          ("and {} at $n=9$", "absolute_min/q_lit/r2", ".3f"),
          ("0.124 at $n={}$", "absolute_min/q_lit/n", "d"))],
    entry(DRAFT, "The bars denote means over the scored rows.", "flat over {}–128",
          lambda d: numbers.lookup(d, f"{F3}/absolute_min/q_lit/lam_band")[0], ".0f"),
    entry(DRAFT, "The bars denote means over the scored rows.", "flat over 32–{} (Fig. 9)",
          lambda d: numbers.lookup(d, f"{F3}/absolute_min/q_lit/lam_band")[1], ".0f"),
    *[entry(DRAFT, "The maximum-class fits occupy a broad plateau.", template, value, fmt)
      for template, value, fmt in (
          ("{}–64 for the full network", lambda d: numbers.lookup(d, f"{F3}/absolute_max/model/n_band")[0], "d"),
          ("16–{} for the full network", lambda d: numbers.lookup(d, f"{F3}/absolute_max/model/n_band")[1], "d"),
          ("{}–128 for the literal listener", lambda d: numbers.lookup(d, f"{F3}/absolute_max/q_lit/n_band")[0], "d"),
          ("64–{} for the literal listener", lambda d: numbers.lookup(d, f"{F3}/absolute_max/q_lit/n_band")[1], "d"),
          ("band from {} to", lambda d: numbers.lookup(d, f"{F3}/absolute_min/model/lam_band")[0], ".2f"),
          ("to {}. The separately", lambda d: numbers.lookup(d, f"{F3}/absolute_min/model/lam_band")[1], ".2f"),
          ("its maximum at $n={}$", at(f"{F3}/absolute_min/q_lit/n"), "d"))],
    *row(DRAFT, "| Maximum | ", {i + 1: (at(f"appf_xiang/F.5/absolute_max/{level}"), ".3f")
                                 for i, level in enumerate(("q_lit", "tempered", "model"))}),
    *row(DRAFT, "| Minimum | ", {i + 1: (at(f"appf_xiang/F.5/absolute_min/{level}"), ".3f")
                                 for i, level in enumerate(("q_lit", "tempered", "model"))}),
    *row(DRAFT, "| Both classes pooled |", {i + 1: (at(f"appf_xiang/F.5/both classes/{level}"), ".3f")
                                            for i, level in enumerate(("q_lit", "tempered", "model"))}),
    entry(DRAFT, "In the minimum class, tempering increases $R^2$ by", "increases $R^2$ by {}",
          lambda d: (numbers.lookup(d, "appf_xiang/F.5/absolute_min/tempered")
                     - numbers.lookup(d, "appf_xiang/F.5/absolute_min/q_lit")), ".3f"),
    entry(DRAFT, "In the minimum class, tempering increases $R^2$ by", "utility adds {}",
          lambda d: (numbers.lookup(d, "appf_xiang/F.5/absolute_min/model")
                     - numbers.lookup(d, "appf_xiang/F.5/absolute_min/tempered")), ".3f"),
    entry(DRAFT, "In the minimum class, tempering increases $R^2$ by", "yields {} for the full",
          at("appf_xiang/F.5/both classes/model"), ".3f"),
    *[entry(DRAFT, "In the minimum class, tempering increases $R^2$ by", template,
            at(f"appf_xiang/F.11/absolute_min/{z}"), ".3f")
      for z, template in (("5", "scores are {}, 0.442"), ("6", "0.403, {}, 0.443"),
                          ("7", "0.442, {}, 0.447"), ("8", "0.443, {} and"), ("10", "and {}, respectively"))],
    entry(DRAFT, "The observed degree profiles are broadly consistent", "receives {} of responses",
          lambda d: numbers.lookup(d, "appf_xiang/F.4/absolute_max/shape/data/profile")[4], ".3f"),
    entry(DRAFT, "The observed degree profiles are broadly consistent", "shapes and {} for artefacts",
          lambda d: numbers.lookup(d, "appf_xiang/F.4/absolute_max/artifact/data/profile")[4], ".3f"),
    entry(DRAFT, "The observed degree profiles are broadly consistent", "with only {} and",
          lambda d: numbers.lookup(d, "appf_xiang/F.4/absolute_min/shape/data/profile")[0], ".3f"),
    entry(DRAFT, "The observed degree profiles are broadly consistent", "0.017 and {} at the bottom",
          lambda d: numbers.lookup(d, "appf_xiang/F.4/absolute_min/artifact/data/profile")[0], ".3f"),
    *[entry(DRAFT, "H2 holds in all four conditions at every $n$ on the ladder.", template,
            lambda d, c=cls, i=img, f=pick: f(numbers.lookup(d, f"appf_xiang/F.8/q_lit - p_0 by n/{c}/{i}").values()),
            "+.2f")
      for template, cls, img, pick in (
          ("displacement is {} for maximum-standard shapes", "absolute_max", "shape", min),
          ("displacement is {} for maximum-standard shapes", "absolute_max", "shape", max),
          ("and {} to +1.45 for", "absolute_max", "artifact", min),
          ("+1.41 to {} for maximum-standard artefacts", "absolute_max", "artifact", max),
          ("ranges are {} to +2.26", "absolute_min", "shape", min),
          ("+2.24 to {} and", "absolute_min", "shape", max),
          ("and {} to +1.07", "absolute_min", "artifact", min),
          ("+1.04 to {}. The direction", "absolute_min", "artifact", max))],
    *table_2(DRAFT),
    entry(DRAFT, "Both the data and the full network also move upwards", "+2.09 against {}",
          at("appf_xiang/F.8/absolute_min/artifact/data - p_0"), "+.2f"),
    entry(DRAFT, "Both the data and the full network also move upwards", "closely reproduced by the full network, {} against",
          at("appf_xiang/F.8/absolute_min/artifact/model - p_0"), "+.2f"),
    *[entry(DRAFT, anchor, template,
            lambda d, c=cls, s=source: (numbers.lookup(d, f"appf_xiang/F.6/{c}/{s}/shape")
                                        - numbers.lookup(d, f"appf_xiang/F.6/{c}/{s}/artifact")), "+.2f")
      for anchor, template, cls, source in (
          ("Both the data and the full network also move upwards", "the predicted difference, {}, is", "absolute_min", "model"),
          ("Both the data and the full network also move upwards", "than the observed {}.", "absolute_min", "data"),
          ("Both the data and the full network also move upwards", "at {} in the data", "absolute_max", "data"),
          ("Both the data and the full network also move upwards", "{} for the literal listener", "absolute_max", "q_lit"),
          ("Both the data and the full network also move upwards", "and {} for the full network", "absolute_max", "model"),
          ("The image-type comparison reveals a related difference", "difference of {} is", "absolute_min", "model"),
          ("The image-type comparison reveals a related difference", "the observed {}. The", "absolute_min", "data"),
          ("The image-type comparison reveals a related difference", "instead predicts {},", "absolute_min", "q_lit"),
          ("The image-type comparison reveals a related difference", "priors differ by {}.", "absolute_min", "p_0"))],
    entry(DRAFT, "Although the direction of movement agrees with H2", "scores, {} for the full",
          at(f"{F3}/absolute_min/model/r2"), ".3f"),
    entry(DRAFT, "Although the direction of movement agrees with H2", "network and {} for the literal",
          at(f"{F3}/absolute_min/q_lit/r2"), ".3f"),
    entry(DRAFT, "Although the direction of movement agrees with H2", "maximum class's {}.",
          at(f"{F3}/absolute_max/model/r2"), ".3f"),
    entry(DRAFT, "Although the direction of movement agrees with H2", "separates into {} for shapes",
          at(f"{F14}/a/absolute_min/shape/elicited/model"), ".3f"),
    entry(DRAFT, "Although the direction of movement agrees with H2", "and {} for artefacts",
          at(f"{F14}/a/absolute_min/artifact/elicited/model"), ".3f"),
    *[entry(DRAFT, "Although the direction of movement agrees with H2", template,
            peak(f"appf_xiang/F.4/absolute_min/{img}/{level}/profile"), "d")
      for template, img, level in (("peaks at position {} for shapes", "shape", "data"),
                                   ("and position {} for artefacts, whereas", "artifact", "data"),
                                   ("listener peaks at position {} in both", "shape", "q_lit"),
                                   ("listener peaks at position {} in both", "artifact", "q_lit"),
                                   ("full network at position {} in both", "shape", "model"),
                                   ("full network at position {} in both", "artifact", "model"))],
    *[entry(DRAFT, label, col, at(f"appf_xiang/F.7/{source}/{img}/max - min"), "+.2f")
      for label, source in (("| Elicited prior |", "p_0"), ("| Data |", "data"),
                            ("| Literal listener |", "q_lit"), ("| Full network |", "model"))
      for col, img in ((1, "shape"), (2, "artifact"))],
    *[entry(DRAFT, "Every comparison places the maximum class above the minimum class", template,
            at(f"appf_xiang/F.8/absolute_min/{img}/{key}"), "+.2f")
      for template, img, key in (("at {} against +2.39", "shape", "q_lit - p_0"),
                                 ("+2.24 against {} for shapes", "shape", "data - p_0"),
                                 ("{} against +2.11 for artefacts", "artifact", "q_lit - p_0"),
                                 ("+1.05 against {} for artefacts", "artifact", "data - p_0"),
                                 ("beyond the observed value, to {}.", "shape", "model - p_0"))],
    entry(DRAFT, "At the located fits, every minimum item's gain is negative", "divide into {} negative",
          at("appf_xiang/F.10/b/absolute_max/artifact/neg"), "word"),
    entry(DRAFT, "At the located fits, every minimum item's gain is negative", "and {} positive gains",
          at("appf_xiang/F.10/b/absolute_max/artifact/pos"), "word"),
    *[entry(DRAFT, "The contribution of utility is more directly assessed", template,
            at(f"appf_xiang/F.10/d/{cls}/{img}/{key}"), "+.2f")
      for template, cls, img, key in (
          ("upwards by {} for shapes", "absolute_min", "shape", "model - tempered"),
          ("and {} for artefacts, whereas", "absolute_min", "artifact", "model - tempered"),
          ("the data lie {} and", "absolute_min", "shape", "data - tempered"),
          ("and {} from this control", "absolute_min", "artifact", "data - tempered"),
          ("upwards by {} and +0.25", "absolute_min", "shape", "tempered - q_lit"),
          ("+0.26 and {}. The utility", "absolute_min", "artifact", "tempered - q_lit"),
          ("tempering contributing {} and", "absolute_max", "shape", "tempered - q_lit"),
          ("and {} and utility", "absolute_max", "artifact", "tempered - q_lit"),
          ("utility {} and +0.20", "absolute_max", "shape", "model - tempered"),
          ("+0.06 and {} (nbax", "absolute_max", "artifact", "model - tempered"))],
    entry(DRAFT, "Much of the top-cut concentration comes from", "comes from {} participants",
          sum_of("appf_xiang/F.15/c/shape/participants", "appf_xiang/F.15/c/artifact/participants"), "word"),
    entry(DRAFT, "Much of the top-cut concentration comes from", "participants, {} of 56",
          at("appf_xiang/F.15/c/shape/participants"), "word"),
    entry(DRAFT, "Much of the top-cut concentration comes from", "nine of {} in the shape",
          at("appf_xiang/F.15/c/shape/of"), "word"),
    entry(DRAFT, "Much of the top-cut concentration comes from", "and {} of 57",
          at("appf_xiang/F.15/c/artifact/participants"), "word"),
    entry(DRAFT, "Much of the top-cut concentration comes from", "14 of {} in the artefact",
          at("appf_xiang/F.15/c/artifact/of"), "word"),
    entry(DRAFT, "The fitted parameters nevertheless show where the two classes differ",
          "with $\\Lambda={}$", at(f"{F3}/absolute_min/model/lam"), ".2f"),
    entry(DRAFT, "The fitted parameters nevertheless show where the two classes differ",
          "and $R^2={}$", at(f"{F3}/absolute_min/model/r2"), ".3f"),
    entry(DRAFT, "The fitted parameters nevertheless show where the two classes differ",
          "namely {}, with", at(f"{F3}/absolute_min/model/n"), "word"),
    entry(DRAFT, "The maximum-class results show how much the stipulated endpoint", "reach $R^2={}$",
          at(f"{F3}/absolute_max/model/r2"), ".3f"),
    entry(DRAFT, "The maximum-class results show how much the stipulated endpoint", "reach $R^2={}$",
          at(f"{F3}/absolute_max/q_lit/r2"), ".3f"),
    entry(DRAFT, "The minimum-class comparison shows a discrepancy", "reaches $R^2={}$",
          at(f"{F14}/a/absolute_min/artifact/elicited/model"), ".3f"),
    entry(DRAFT, "The minimum-class comparison shows a discrepancy", "the score is {} and",
          at(f"{F14}/a/absolute_min/shape/elicited/model"), ".3f"),
    entry(DRAFT, "The minimum-class comparison shows a discrepancy", "the mean is {} too high",
          lambda d: (numbers.lookup(d, "appf_xiang/F.4/absolute_min/shape/model/mean")
                     - numbers.lookup(d, "appf_xiang/F.4/absolute_min/shape/data/mean")), ".2f"),
    entry(DRAFT, "The minimum-class comparison shows a discrepancy", "within {} of the data",
          lambda d: abs(numbers.lookup(d, "appf_xiang/F.4/absolute_min/artifact/model/mean")
                        - numbers.lookup(d, "appf_xiang/F.4/absolute_min/artifact/data/mean")), ".2f"),
    entry(DRAFT, "The elicited prior is a candidate source of the discrepancy", "places {} of its mass",
          lambda d: numbers.lookup(d, "appf_xiang/F.4/absolute_min/shape/p_0/profile")[0], ".3f"),
    entry(DRAFT, "The elicited prior is a candidate source of the discrepancy", "compared with {} under",
          lambda d: numbers.lookup(d, "appf_xiang/F.4/absolute_min/artifact/p_0/profile")[0], ".3f"),
    entry(DRAFT, "The elicited prior is a candidate source of the discrepancy", "falls from {} to",
          at(f"{F14}/a/absolute_min/shape/elicited/model"), ".3f"),
    entry(DRAFT, "The elicited prior is a candidate source of the discrepancy", "from 0.101 to {}, and",
          at(f"{F14}/a/absolute_min/shape/uniform/model"), ".3f"),
    entry(DRAFT, "The elicited prior is a candidate source of the discrepancy", "rises from {} to",
          at("appf_xiang/F.8/absolute_min/shape/model"), ".2f"),
    entry(DRAFT, "The elicited prior is a candidate source of the discrepancy", "from 4.22 to {}, further",
          at(f"{F14}/c/absolute_min/shape/model"), ".2f"),
    entry(DRAFT, "The elicited prior is a candidate source of the discrepancy", "the observed {} (nbax",
          at("appf_xiang/F.8/absolute_min/shape/data"), ".2f"),
    entry(DRAFT, "The architecture predicts the extreme-favouring posterior", "reach $R^2={}$",
          at(f"{F3}/absolute_max/model/r2"), ".3f"),
    entry(DRAFT, "The architecture predicts the extreme-favouring posterior", "fit reaches {}, at",
          at(f"{F3}/absolute_min/model/r2"), ".3f"),
]


# ------------------------------------------------------------------------------------- reading
def paper_line(file, anchor):
    """The one line holding `anchor`; an anchor that opens with '|' is a table row's label."""
    lines = [line for line in (ROOT / file).read_text(encoding="utf-8").splitlines()
             if (line.startswith(anchor) if anchor.startswith("|") else anchor in line)]
    if len(lines) != 1:
        pytest.fail(f"anchor {anchor!r} is on {len(lines)} lines of {file}, not 1: update the entry")
    return lines[0]


def quoted(file, anchor, where, fmt):
    """The number the paper prints at this entry, as text."""
    line = paper_line(file, anchor)
    if isinstance(where, int):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if where >= len(cells):
            pytest.fail(f"{file}: the row {anchor!r} has no column {where}")
        return cells[where]
    pattern = FORMAT_PATTERN.get(fmt, NUMBER)
    head, tail = where.split("{}")
    head, tail = head.replace("{{", "{").replace("}}", "}"), tail.replace("{{", "{").replace("}}", "}")
    found = re.findall(re.escape(head) + f"({pattern})" + re.escape(tail), line)
    if not found:
        pytest.fail(f"{file}: {where!r} not found on the line of {anchor!r}: update the entry")
    return found[0]


def formatted(value, fmt):
    if fmt == "pct.1f":
        return f"{100 * value:.1f}"
    if fmt == "word":
        return WORDS[value] if isinstance(value, int) and 0 <= value <= 10 else f"{value}"
    if fmt == "sci":
        raise AssertionError("sci is compared by its digits, see test_paper_quotes_the_result")
    return format(value, fmt)


def normal(text):
    return text.replace("−", "-").replace("\\times ", "\\times")


@pytest.fixture(scope="module")
def data():
    recorded = numbers.load()
    if not recorded:
        pytest.skip("results/numbers.json is missing: run `python -m pcsr run all`")
    return recorded


@pytest.mark.parametrize("file, anchor, where, value, fmt", ENTRIES)
def test_paper_quotes_the_result(data, file, anchor, where, value, fmt):
    text = normal(quoted(file, anchor, where, fmt))
    result = value(data)
    if fmt == ">":
        assert result > float(text), f"{file}: {anchor!r} states more than {text}; the result is {result}"
    elif fmt == "sci":
        mantissa, exponent = re.match(r"(\d(?:\.(\d+))?)\\times10\^\{?(\d+)\}?", text).group(1, 3)
        digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
        ours = f"{result:.{digits}e}"
        assert normal(f"{ours.split('e')[0]}\\times10^{int(ours.split('e')[1])}") == text, (
            f"{file}: the paper prints {text}, the result is {ours}")
    else:
        assert formatted(result, fmt) == text, (
            f"{file}: the paper prints {text}, the result formats as {formatted(result, fmt)} ({result!r})")


# ------------------------------------------------------------------------------------- slow
@pytest.mark.slow
def test_numbers_file_is_current():
    """Recompute the numbers of every report in results/numbers.json; nothing is written."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from pcsr.__main__ import CONSUMES, REPORTS, produce
    from pcsr.network import default_network

    on_file = numbers.load()
    if not on_file:
        pytest.skip("results/numbers.json is missing")
    show, plt.show = plt.show, lambda *a, **k: plt.close("all")
    try:
        network = default_network()
        passed, fresh = {}, {}
        for _, name in REPORTS:
            if name not in on_file:
                continue
            module = importlib.import_module(f"pcsr.reports.{name}")
            kwargs = {}
            for obj, keyword in CONSUMES.get(name, {}).items():
                if obj not in passed:
                    passed[obj] = produce(obj, network)
                kwargs[keyword] = passed[obj]
            with contextlib.redirect_stdout(io.StringIO()), numbers.collect() as store:
                out = module.run(network, **kwargs)
            passed.update(out or {})
            fresh[name] = store
    finally:
        plt.show = show
    assert fresh == on_file
