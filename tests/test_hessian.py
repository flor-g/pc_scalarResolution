"""Appendix D's Newton solver without autograd (phase 2): its Hessian and its fixed point.

`settle_by_newton` takes the Hessian of F from Appendix G's `state_hessian`, as -D H D with
D = diag(sqrt(w), 1), and the gradient from central differences of F. This file checks both
against F itself, for the three classes the solver is used on (the model; Eq. (D1)'s truth-set
entries; Sec. 5's placement of ell_0 in g_S), at unit and at general variances:

  1. the Hessian equals F's second differences at unit step, exact for a quadratic up to roundoff;
  2. the Newton maximizer equals the closed forms the report checks it against.

Run: python -m pytest tests/test_hessian.py, or python tests/test_hessian.py.
"""

import sys

import numpy as np

from pcsr.network import LexicalPredictiveCodingNetwork
from pcsr.reports.appd_exclusion import (TruthSetNetwork, UtilityPlacementNetwork,
                                         settle_by_newton, utility_placement_fixed_point)
from pcsr.reports.appg_complexity import state_hessian

CLASSES = (LexicalPredictiveCodingNetwork, TruthSetNetwork, UtilityPlacementNetwork)
SIGMAS = ((1.0, 1.0, 1.0), (2.0, 3.0, 1.5))
THETA = 1.7


def small(cls, sigmas):
    sigma_lexical, sigma_state, sigma_utility = sigmas
    return cls(num_nodes=21, theta_u=THETA, sigma_lexical=sigma_lexical,
               sigma_state=sigma_state, sigma_utility=sigma_utility)


def second_differences(net, phi_L):
    """F(x + e_i + e_j) - F(x + e_i) - F(x + e_j) + F(x) at x = 0: exact for a quadratic."""
    size, n = net.num_nodes, net.num_nodes + net.num_basis

    def energy(x):
        return float(net.free_energy(x[:size], x[size:], phi_L, theta_u=THETA))

    unit = np.eye(n)
    zero = np.zeros(n)
    f0 = energy(zero)
    f1 = [energy(unit[i]) for i in range(n)]
    return np.array([[energy(unit[i] + unit[j]) - f1[i] - f1[j] + f0 for j in range(n)]
                     for i in range(n)])


def analytic(net):
    root = np.concatenate([np.sqrt(net.weights), np.ones(net.num_basis)])
    return -root[:, None] * state_hessian(net, THETA) * root[None, :]


def test_hessian_equals_second_differences_of_F():
    for cls in CLASSES:
        for sigmas in SIGMAS:
            net = small(cls, sigmas)
            for y in ("no", "some", "all"):
                exact = analytic(net)
                measured = second_differences(net, net.lexical_field(y))
                gap = float(np.abs(measured - exact).max())
                assert gap < 1e-9 * float(np.abs(exact).max()), (cls.__name__, sigmas, y, gap)


def test_newton_reaches_the_closed_forms():
    for sigmas in SIGMAS:
        for y in ("no", "some", "all"):
            net = small(LexicalPredictiveCodingNetwork, sigmas)
            phi_S, phi_u = settle_by_newton(net, net.lexical_field(y), THETA)
            closed_S, closed_u = net.closed_form_fixed_point(y, theta_u=THETA)[:2]
            assert float(np.abs(phi_S - closed_S).max()) < 1e-9, (sigmas, y)
            assert float(np.abs(phi_u - closed_u).max()) < 1e-9, (sigmas, y)

            placement = small(UtilityPlacementNetwork, sigmas)
            phi_S, phi_u = settle_by_newton(placement, placement.lexical_field(y), THETA)
            closed_S, closed_u = utility_placement_fixed_point(placement, y, THETA)[:2]
            assert float(np.abs(phi_S - closed_S).max()) < 1e-9, (sigmas, y)
            assert float(np.abs(phi_u - closed_u).max()) < 1e-9, (sigmas, y)


def main():
    tests = {k: v for k, v in globals().items() if k.startswith("test_") and callable(v)}
    failed = 0
    for name, test in tests.items():
        try:
            test()
            print(f"PASS  {name}")
        except AssertionError as error:
            failed += 1
            print(f"FAIL  {name}: {error}")
    print(f"{len(tests) - failed} passed, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
