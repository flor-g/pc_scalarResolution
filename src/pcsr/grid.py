"""The grid over zeta and the lexicon: code cell 1, Secs. 1-2 (docs/tc3_network.md)."""

import math
import torch

DTYPE = torch.float64

UTTERANCES = ["no", "some", "all"]


# 1. NUMERICAL SUBSTRATE (spec Sec. 1)

def build_grid(num_nodes=101, half_width=6.0, dtype=DTYPE, device=None):
    """Fixed quadrature grid over zeta, with trapezoidal weights (Eqs. 1-2).

    The grid discretizes the integral, not the state: `num_nodes` is an accuracy
    parameter, and no quantity in the model is defined in terms of a state indexed
    by a node.
    """
    if num_nodes < 3:
        raise ValueError("num_nodes must be at least 3")
    if half_width <= 0:
        raise ValueError("half_width must be positive")

    zeta = torch.linspace(-half_width, half_width, num_nodes, dtype=dtype, device=device)
    spacing = (zeta[1] - zeta[0]).item()

    weights = torch.full_like(zeta, spacing)
    weights[0] *= 0.5
    weights[-1] *= 0.5
    return zeta, weights


def logistic(x):
    """s = sigma(zeta), recovering the proportion from its logit (Eq. 1)."""
    return torch.sigmoid(x)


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
        chi = (margin > 0).to(zeta.dtype)
    else:
        chi = torch.sigmoid(margin / sharpness)
    return 1.0 - chi if complement else chi
