"""The paper's figures show what the reports print (refactoring.md, phase 6).

The figures compute their values through their own code (figures/common.py and each
figures/figNN_*.py), from the package's definitions; the reports record theirs in
results/numbers.json. Each test below holds a figure's values to the recorded ones, exactly.
The last test draws every figure into a temporary folder.
"""

import contextlib
import io
import sys
from pathlib import Path

import pytest

from pcsr import numbers

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "figures"))

import common as C  # noqa: E402
import fig08_atoms  # noqa: E402
import fig09_cost  # noqa: E402
from pcsr.reports.tc4_evaluation import (  # noqa: E402
    criterion_threshold,
    demonstration_tolerance,
    halt_by_tolerance,
)
from pcsr.reports.tc4b_strong_lambda import strong_lambda_priors  # noqa: E402

PRIORS = ["gaussian", "flat", "skewed low", "skewed high", "delta (all)"]


@pytest.fixture(scope="module")
def recorded():
    data = numbers.load()
    if not data:
        pytest.skip("results/numbers.json is missing")
    return data


def network_for(name):
    prior, overrides = strong_lambda_priors()[name]
    return C.network().respawn(base_prior=prior, **overrides)


@pytest.mark.parametrize("name", PRIORS)
def test_fig02_theta_star(recorded, name):
    """Fig. 2 draws each prior at the theta_u* that Code Cell 2b's sweep reports."""
    assert network_for(name).theta_u == numbers.lookup(
        recorded, f"tc4b_strong_lambda/prior sweep/{name}/theta_u")


@pytest.mark.parametrize("lam", [8.0, 32.0, 128.0, 512.0])
def test_fig08_least_n(recorded, lam):
    """Fig. 8 (b): the least n and its asterisk, as Appendix A's table gives them."""
    priors = {name: p for name, (p, _) in strong_lambda_priors().items()}
    for name in PRIORS:
        first = fig08_atoms.least(fig08_atoms.scan(priors[name], lam))
        row = numbers.lookup(recorded, f"appa_threshold/least n/Lambda {lam:g}, Z 6/{name}")
        assert first == row["n"], name
        holds = fig08_atoms.entries_hold(fig08_atoms.probe(priors[name], first, lam, 6.0))
        assert holds == row["entries hold"], name


def test_fig09_markers(recorded):
    """Fig. 9: the onsets, the halt and theta_u*, as Code Cell 2b's realizability rows give them."""
    net = network_for("delta (all)")
    row = numbers.lookup(recorded, "tc4b_strong_lambda/realizability/delta (all)")
    for which in ("mode conjunction", "mass conjunction"):
        onset = criterion_threshold(net, which=which)
        assert (onset["theta_u"], onset["rate"]) == (row[which]["theta_u"], row[which]["rate"])
    halt = halt_by_tolerance(net, tolerance=demonstration_tolerance(net))
    assert (halt["theta_u"], halt["updates"]) == (row["halt"]["theta_u"], row["halt"]["updates"])
    assert abs(net.theta_u) == row["theta_star"]


def test_fig04_r_squared(recorded):
    """Fig. 4's panel R² values: Appendix F's F.14 (a) at the located fits."""
    F = C.appf()
    if F is None:
        pytest.skip("Appendix F's data are absent")
    for cls, (n, lam) in C.located_fits().items():
        for img in ("shape", "artifact"):
            r2 = F.class_r_squared(cls, n, lam, "model", img_type=img)[0]
            assert r2 == numbers.lookup(recorded, f"appf_xiang/F.14/a/{cls}/{img}/elicited/model")


@pytest.mark.slow
def test_every_figure_draws(tmp_path, monkeypatch):
    """make_figures.py draws all twelve outputs (about 5 s), here into a temporary folder."""
    import make_figures

    monkeypatch.setattr(C, "OUT", str(tmp_path))
    with contextlib.redirect_stdout(io.StringIO()) as out:
        make_figures.main(["--verbose"])
    drawn = sorted(p.name for p in tmp_path.iterdir())
    assert len(drawn) == 24, drawn                      # 12 figures, as PDF and PNG
    printed = out.getvalue()
    assert printed.count("  fig02 ") == 5
    assert "  fig08 least n" in printed and "  fig09 onset" in printed
