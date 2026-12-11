"""The grid over zeta and the lexicon: code cell 1, Secs. 1-2 (docs/tc3_network.md)."""

import functools
import math
from fractions import Fraction

import numpy as np

DTYPE = np.float64

UTTERANCES = ["no", "some", "all"]


# 1. NUMERICAL SUBSTRATE (spec Sec. 1)

@functools.lru_cache(maxsize=None)
def _nodes(num_nodes, half_width):
    """The nodes zeta_k, each rounded once from the nearer end: -Z + k h below the middle and
    Z - (K - 1 - k) h from it on, with h = 2Z / (K - 1). These are PyTorch's `linspace` nodes, bit
    for bit. Nodes k and K - 1 - k are exact negatives of each other, except the middle node of an
    odd K, which carries the rounding of h (K - 1) / 2 and sits within a few 1e-16 of zero."""
    step = (half_width - (-half_width)) / (num_nodes - 1)
    halfway = num_nodes // 2
    exact = [Fraction(step) * k + Fraction(-half_width) if k < halfway
             else Fraction(-step) * (num_nodes - 1 - k) + Fraction(half_width)
             for k in range(num_nodes)]
    return tuple(float(x) for x in exact)


def build_grid(num_nodes=101, half_width=6.0, dtype=DTYPE):
    """Fixed quadrature grid over zeta, with trapezoidal weights (Eqs. 1-2).

    The grid discretizes the integral, not the state: `num_nodes` is an accuracy
    parameter, and no quantity in the model is defined in terms of a state indexed
    by a node.
    """
    if num_nodes < 3:
        raise ValueError("num_nodes must be at least 3")
    if half_width <= 0:
        raise ValueError("half_width must be positive")

    zeta = np.array(_nodes(int(num_nodes), float(half_width)), dtype=dtype)
    spacing = (zeta[1] - zeta[0]).item()

    weights = np.full_like(zeta, spacing)
    weights[0] *= 0.5
    weights[-1] *= 0.5
    return zeta, weights


def logistic(x):
    """s = sigma(zeta), recovering the proportion from its logit (Eq. 1)."""
    with np.errstate(over="ignore"):                  # exp(-x) = inf gives sigma = 0
        return 1.0 / (1.0 + np.exp(-x))


# 2. LEXICON (spec Sec. 3, Eqs. 5-6)

def exclusion_indicator(utterance, zeta, theta_L, sharpness=None):
    """chi_y on the grid: 1 where the entry for `utterance` excludes the state (Eq. A1).

        E_no    ->  excluded where zeta >  -theta_L   (outside the cell of s=0)
        E_some  ->  excluded where zeta <= -theta_L   (inside  the cell of s=0)
        E_all   ->  excluded where zeta <   theta_L   (outside the cell of s=1)

    `theta_L` is semantic, not a parameter of the discretization: Appendix A gives its
    denotation (Eq. A5), the Voronoi reading of Eq. (A1), and the grid cap. The
    step is also the demanding case of Sec. 9.2 caveat 1.

    `sharpness=None` gives the step of the current phase (chi in {0, 1}); a positive
    float gives a logistic profile (chi in [0, 1]) for dense-scale predicates. Spec
    Sec. 8.1(iii) guarantees every convergence result is independent of this choice.
    """
    if utterance not in UTTERANCES:
        raise ValueError(f"utterance must be one of {UTTERANCES}")
    if theta_L <= 0:
        raise ValueError("theta_L must be positive")
    if sharpness is not None and sharpness <= 0:
        raise ValueError("sharpness must be positive when given")

    # Signed distance into the excluded region, positive where excluded. "some" has
    # no margin of its own: E_some is the complement of E_no (Eq. 5), so chi_some is
    # built as 1 - chi_no. That holds chi_no + chi_some = 1 at every node, the
    # boundary zeta = -theta_L included, as Eq. (A1) states it and Eq. (C1) requires;
    # a margin of its own would need a non-strict test the shared step cannot express.
    complement = utterance == "some"
    if utterance == "all":
        margin = theta_L - zeta
    else:  # "no", and "some" through its complement
        margin = zeta + theta_L

    if sharpness is None:
        chi = (margin > 0).astype(zeta.dtype)
    else:
        chi = logistic(margin / sharpness)
    return 1.0 - chi if complement else chi
