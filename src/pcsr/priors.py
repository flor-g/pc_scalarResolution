"""The base world priors ell_0: code cell 1, Sec. 3 (docs/tc3_network.md)."""

# 3. BASE WORLD PRIORS (spec Sec. 3, the fixed quantity ell_0)

import math
import numpy as np

# ell_0 is a log-density in zeta. Because the state is carried in logit coordinates,
# a base world prior specified over the proportion s must be PUSHED FORWARD through the change of
# variables, picking up the Jacobian ds/dzeta = s(1-s). The distinction is not cosmetic:
# a distribution that is flat in s is NOT flat in zeta.

def gaussian_world_prior(mean=0.0, precision=1.0):
    """Gaussian in zeta: the default base world prior ell_0 of Sec. 3, used when no elicited
    distribution is supplied. Sec. 3 gives the reason for a Gaussian default."""
    if precision <= 0:
        raise ValueError("precision must be positive")

    def log_density(zeta):
        return (
            0.5 * math.log(precision / (2.0 * math.pi))
            - 0.5 * precision * np.square(zeta - mean)
        )

    log_density.description = f"Gaussian in zeta (mean {mean}, precision {precision})"
    return log_density


def softplus(x):
    """log(1 + e^x), returned as x itself above x = 20, where the two agree to roundoff (the
    convention of PyTorch's softplus, kept so that ell_0 is unchanged)."""
    with np.errstate(over="ignore"):
        return np.where(x > 20.0, x, np.log1p(np.exp(x)))


def beta_world_prior(alpha, beta):
    """Beta(alpha, beta) in s, pushed forward to zeta.

    With s = sigma(zeta) and ds/dzeta = s(1 - s), the Jacobian absorbs one factor from
    each side of the Beta density and the log-density collapses to

        log p(zeta) = alpha * log s + beta * log (1 - s) - log B(alpha, beta),

    evaluated through softplus for numerical stability. Note the exponents are alpha
    and beta rather than the usual alpha - 1 and beta - 1: that shift IS the Jacobian.

    Beta(1, 1) is the uniform base world prior over the proportion; alpha != beta is skewed.
    """
    if alpha <= 0 or beta <= 0:
        raise ValueError("alpha and beta must be positive")

    log_normalizer = (
        math.lgamma(alpha) + math.lgamma(beta) - math.lgamma(alpha + beta)
    )

    def log_density(zeta):
        log_s = -softplus(-zeta)          # log sigma(zeta)
        log_one_minus_s = -softplus(zeta)  # log (1 - sigma(zeta))
        return alpha * log_s + beta * log_one_minus_s - log_normalizer

    log_density.description = f"Beta({alpha}, {beta}) in s"
    return log_density


def uniform_world_prior():
    """Literal Uniform(0, 1) over the proportion.

    Implemented as its own case, NOT as the low-precision limit of the Gaussian:
    sending precision -> 0 inflates the variance in
    zeta and the sigmoid squashes the result into bimodal mass of the base world prior at the endpoints, which
    is the opposite of uniform. Uniform in s is Beta(1, 1), whose push-forward to zeta
    is the logistic density, unimodal about zeta = 0 and not flat there.
    """
    density = beta_world_prior(1.0, 1.0)
    density.description = "Uniform(0, 1) in s"
    return density


BASE_WORLD_PRIORS = {
    "gaussian": gaussian_world_prior(0.0, 1.0),
    "flat": uniform_world_prior(),
    "skewed low": beta_world_prior(1.0, 3.0),
    "skewed high": beta_world_prior(3.0, 1.0),
}
