"""The C core against its specification (refactoring.md §6, phase 3).

csrc/settle.c is required to reproduce src/pcsr/reference.py bit for bit: the same
`converged`, the same step count, the same states and error units, and the same history.
§6 asks for |Δ| <= 1e-12 on every state; this file asks for equality, which the two meet
because they perform the same IEEE operations in the same order. The history's F is held to
1e-12 relative only, because reference.py takes it from np.sum, whose pairwise order the C
code copies from NumPy's source rather than from a stated rule.

Also checked: the fixed point `infer` reaches against the closed form (§6's second row), the
history across the C code's chunks, the cap, a blow-up, and PCSR_PURE=1.

Run: python -m pytest tests/test_core_equivalence.py, or python tests/test_core_equivalence.py.
"""

import os
import sys

import numpy as np

from pcsr import core, reference
from pcsr.network import DERIVATIVE_TOLERANCE_PER_RATE, LexicalPredictiveCodingNetwork
from pcsr.priors import BASE_WORLD_PRIORS

STATES = ("phi_S", "phi_u", "eps_lexical", "eps_state", "eps_utility")
# a run past this many steps is capped here: what is compared is the loop, not the horizon
CAP = 20_000


def problem(net, utterance, theta=None, max_steps=CAP, record_history=False, **overrides):
    """`infer`'s arguments to the core, with its defaults."""
    theta = net.theta_u if theta is None else theta
    tau_error = net.fast_time_constant(theta)
    arguments = dict(
        basis=net.basis, weights=net.weights, base_log_prior=net.base_log_prior,
        phi_lexical=net.lexical_field(utterance), mu_utility=net.mu_u, theta_u=theta,
        sigma_lexical=net.sigma_lexical, sigma_state=net.sigma_state,
        sigma_utility=net.sigma_utility, dt=0.5 * tau_error, tau_error=tau_error,
        tau_state=1.0,
        tolerance=DERIVATIVE_TOLERANCE_PER_RATE * net.stiffest_state_rate(theta),
        patience=10, max_steps=max_steps, normalizer=net.free_energy_normalizer(),
        record_history=record_history,
    )
    arguments.update(overrides)
    return arguments


def assert_same(c, r, label):
    assert c["converged"] == r["converged"], f"{label}: converged {c['converged']} != {r['converged']}"
    assert c["steps"] == r["steps"], f"{label}: steps {c['steps']} != {r['steps']}"
    for key in STATES:
        gap = float(np.abs(c[key] - r[key]).max())
        assert np.array_equal(c[key], r[key]), f"{label}: {key} differs by {gap:.2e}"
    assert (c["history"] is None) == (r["history"] is None), label
    if c["history"] is not None:
        for key in ("max_derivative", "phi_u"):
            assert np.array_equal(c["history"][key], r["history"][key]), f"{label}: history {key}"
        F_c, F_r = c["history"]["free_energy"], r["history"]["free_energy"]
        assert F_c.shape == F_r.shape, label
        assert np.all(np.abs(F_c - F_r) <= 1e-12 * np.maximum(1.0, np.abs(F_r))), f"{label}: history F"


# The configurations: every base world prior at Part D's Lambda and at the strong Lambda of
# Text cell 4b (512), at theta_u* and at two fixed controls; the three utterances; m = 1, 2, 3;
# K = 21, 101 and 401 (above NumPy's pairwise block of 128).
def configurations():
    for name, prior in BASE_WORLD_PRIORS.items():
        for strength in (8.0, 512.0):
            net = LexicalPredictiveCodingNetwork(base_prior=prior, lexical_strength=strength)
            for theta in (None, 0.0, 3.0):
                for utterance in ("no", "some", "all"):
                    yield f"{name}, Lambda {strength:g}, theta {theta}, {utterance}", net, utterance, theta
    for K, m in ((21, 1), (101, 1), (101, 3), (401, 2)):
        net = LexicalPredictiveCodingNetwork(num_nodes=K, basis_degree=m, theta_u=2.0)
        yield f"K {K}, m {m}", net, "some", None


def test_c_equals_reference():
    count = converged = 0
    for label, net, utterance, theta in configurations():
        arguments = problem(net, utterance, theta, record_history=(count % 4 == 0))
        c = core.settle_c(**arguments)
        r = reference.settle(**arguments)
        assert_same(c, r, label)
        count += 1
        converged += c["converged"]
    # both outcomes are covered: runs that converge and runs that reach the cap
    assert 0 < converged < count, (converged, count)


def test_fixed_point_matches_closed_form():
    """§6's second row: the fixed point is within the stopping tolerance of Eqs. (15)-(16),
    to the margin Text cell 4's check allows (TOLERANCE_MARGIN = 2)."""
    net = LexicalPredictiveCodingNetwork()
    for utterance in ("no", "some", "all"):
        result = net.infer(utterance)
        assert result["converged"], utterance
        phi_S_star, phi_u_star = net.closed_form_fixed_point(utterance)
        gap = max(float(np.abs(result["phi_S"] - phi_S_star).max()),
                  float(np.abs(result["phi_u"] - phi_u_star).max()))
        assert gap < 2.0 * result["derivative_tolerance"], (utterance, gap)


def test_history_across_chunks():
    """The C code records the history in chunks; the joins must not show."""
    net = LexicalPredictiveCodingNetwork(theta_u=2.0)
    arguments = problem(net, "some", max_steps=10_000, record_history=True)
    saved = core.HISTORY_CHUNK
    try:
        core.HISTORY_CHUNK = 777
        c = core.settle_c(**arguments)
    finally:
        core.HISTORY_CHUNK = saved
    r = reference.settle(**arguments)
    assert_same(c, r, "chunked")
    assert len(c["history"]["max_derivative"]) == c["steps"]


def test_cap_and_one_step():
    net = LexicalPredictiveCodingNetwork()
    for steps in (1, 2, 999, 1000, 1001):
        arguments = problem(net, "some", max_steps=steps, record_history=True)
        c, r = core.settle_c(**arguments), reference.settle(**arguments)
        assert_same(c, r, f"max_steps {steps}")
        assert c["steps"] == steps and not c["converged"]


def test_blow_up_is_reported():
    """dt far above the stability bound: both raise, with the message `infer` always gave."""
    net = LexicalPredictiveCodingNetwork(theta_u=3.0)
    arguments = problem(net, "some", max_steps=5000, dt=1.0, tau_error=1.0)
    for settle in (core.settle_c, reference.settle):
        try:
            with np.errstate(over="ignore", invalid="ignore"):
                settle(**arguments)
        except FloatingPointError as error:
            assert str(error) == reference.NONFINITE_MESSAGE
        else:
            raise AssertionError(f"{settle.__module__}: no error")


def test_pure_mode_runs_the_reference():
    net = LexicalPredictiveCodingNetwork(theta_u=2.0)
    saved = os.environ.get("PCSR_PURE")
    try:
        os.environ["PCSR_PURE"] = "1"
        assert core.backend() == "reference"
        pure = net.infer("some", max_steps=3000, record_history=True)
        os.environ.pop("PCSR_PURE")
        assert core.backend() == "c"
        fast = net.infer("some", max_steps=3000, record_history=True)
    finally:
        if saved is None:
            os.environ.pop("PCSR_PURE", None)
        else:
            os.environ["PCSR_PURE"] = saved
    assert pure["steps"] == fast["steps"]
    assert np.array_equal(pure["phi_S"], fast["phi_S"])
    assert np.array_equal(pure["history"]["max_derivative"], fast["history"]["max_derivative"])


if __name__ == "__main__":
    failed = 0
    for name, test in list(globals().items()):
        if name.startswith("test_") and callable(test):
            try:
                test()
                print(f"PASS {name}")
            except AssertionError as error:
                failed += 1
                print(f"FAIL {name}: {error}")
    sys.exit(1 if failed else 0)
