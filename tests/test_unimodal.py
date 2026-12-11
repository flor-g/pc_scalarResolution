"""The C unimodal fit against its specification (refactoring.md §6, phase 4).

csrc/unimodal.c is required to reproduce `reference.nearest_unimodal` bit for bit: the same
distance and the same distribution. §6 asks for |Δ| <= 1e-14; this file asks for equality,
which the two meet because they perform the same IEEE operations in the same order. The
p-values of Appendix F §11 depend on the distance only through `>= d - 1e-12`, so equal
distances give equal p-values; that is checked as well, on the bootstrap itself.

Run: python -m pytest tests/test_unimodal.py, or python tests/test_unimodal.py.
"""

import itertools
import os
import random
import sys

import pytest

from pcsr import core, reference

needs_c = pytest.mark.skipif(core.lib is None, reason="the C core is not built")


def same(p):
    c, r = core.nearest_unimodal_c(p), reference.nearest_unimodal(p)
    assert c == r, f"{p}: C {c} != reference {r}"
    assert all(type(x) is float for x in c[1]), p


@needs_c
def test_edge_cases():
    cases = [
        [1.0], [0.0, 1.0], [1.0, 0.0], [0.5, 0.5],
        [1 / 6] * 6, [0.0] * 5 + [1.0], [1.0] + [0.0] * 5, [0.0, 0.0, 1.0, 0.0, 0.0, 0.0],
        [0.5, 0.0, 0.0, 0.0, 0.0, 0.5], [0.3, 0.0, 0.4, 0.0, 0.3, 0.0],
        [0.1, 0.2, 0.3, 0.2, 0.1, 0.1], [0.4, 0.3, 0.2, 0.1, 0.0, 0.0],
        [0.0, 0.1, 0.1, 0.1, 0.1, 0.6], [0.2, 0.1, 0.2, 0.1, 0.2, 0.2],
        [0.25, 0.25, 0.0, 0.25, 0.25, 0.0], [1e-300, 1.0, 1e-300, 1.0, 1e-300, 1.0],
        [0.1, 0.3, 0.2, 0.25, 0.05, 0.1, 0.0, 0.3],
    ]
    for p in cases:
        same(p)
    # every pattern of counts out of 4 on six cuts: ties of every kind
    for counts in itertools.product(range(5), repeat=6):
        n = sum(counts)
        if n:
            same([c / n for c in counts])


@needs_c
def test_random():
    rng = random.Random(1)
    for _ in range(20_000):
        size = rng.choice((2, 3, 5, 6, 6, 6, 9))
        if rng.random() < 0.5:   # the bootstrap's inputs: counts of a sample over its size
            n = rng.randint(1, 120)
            sample = rng.choices(range(size), weights=[rng.random() for _ in range(size)], k=n)
            same([sample.count(k) / n for k in range(size)])
        else:                    # arbitrary weights, normalized or not
            p = [rng.random() ** rng.choice((1, 3, 8)) for _ in range(size)]
            if rng.random() < 0.5:
                total = sum(p)
                p = [x / total for x in p]
            same(p)


@needs_c
def test_zero_and_empty():
    with pytest.raises(ZeroDivisionError):
        reference.nearest_unimodal([0.0] * 6)
    with pytest.raises(ZeroDivisionError):
        core.nearest_unimodal_c([0.0] * 6)
    assert reference.nearest_unimodal([]) is None and core.nearest_unimodal_c([]) is None


@needs_c
def test_bootstrap_p_values(monkeypatch):
    """`unimodality_test` (block F.15) with either version: the same distance and p, seed 500,
    on count vectors of the sizes and shapes F.15 tests."""
    from pcsr.reports import appf_xiang

    counts_list = [[0, 1, 2, 9, 14, 2], [3, 0, 0, 1, 20, 4], [5, 5, 5, 5, 5, 5],
                   [12, 0, 1, 0, 0, 11], [0, 0, 0, 0, 28, 0]]
    results = {}
    for name, fit in (("c", core.nearest_unimodal_c), ("reference", reference.nearest_unimodal)):
        monkeypatch.setattr(appf_xiang, "nearest_unimodal", fit)
        rng = random.Random(500)
        results[name] = [appf_xiang.unimodality_test(c, rng, draws=300) for c in counts_list]
    assert results["c"] == results["reference"]


def test_pure_runs_reference(monkeypatch):
    monkeypatch.setenv("PCSR_PURE", "1")
    assert core.backend() == "reference"
    p = [0.1, 0.3, 0.2, 0.25, 0.05, 0.1]
    assert core.nearest_unimodal(p) == reference.nearest_unimodal(p)


if __name__ == "__main__":
    sys.exit(pytest.main([os.path.abspath(__file__), "-q"]))
