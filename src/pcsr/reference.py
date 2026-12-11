"""The specification of the C core: `settle`, the Euler loop of Eqs. (18)-(19), in NumPy,
and `nearest_unimodal`, the fit of Appendix F's unimodality test, in plain Python.

`csrc/settle.c` and `csrc/unimodal.c` reproduce these functions bit for bit, and
tests/test_core_equivalence.py and tests/test_unimodal.py check that they do. `pcsr.core`
runs these versions when PCSR_PURE=1 or when the C extension is not built: the results are
the same and the run is slower.

`nearest_unimodal` is the notebook's function, moved here unchanged in phase 4.

The loop is the one `LexicalPredictiveCodingNetwork.infer` ran in phase 2 (docs/tc3_network.md
Sec. 7), with three changes, none of which changes a model quantity:

- two sums have a stated order instead of the one a BLAS chooses. B phi_u is summed over the
  m directions left to right, and B^T (w * eps_S) over the K nodes left to right (np.cumsum,
  which is sequential by definition). A BLAS may block, vectorize or fuse these, and the
  order it picks depends on the library and on the array's shape, so it could not be
  reproduced in C;
- the states are tested for finiteness every `check_stride` steps, at convergence and at the
  end, instead of at every step. A blow-up is reported up to `check_stride` steps later, with
  the same message. A converged run never goes non-finite, so no reported number moves;
- the history is three arrays, not a list of dictionaries.
"""

import math

import numpy as np

CHECK_STRIDE = 1000
NONFINITE_MESSAGE = "non-finite activity: reduce dt or lower the lexical strength"


def settle(
    *,
    basis,
    weights,
    base_log_prior,
    phi_lexical,
    mu_utility,
    theta_u,
    sigma_lexical,
    sigma_state,
    sigma_utility,
    dt,
    tau_error,
    tau_state,
    tolerance,
    patience,
    max_steps,
    normalizer,
    record_history,
    check_stride=CHECK_STRIDE,
):
    """Integrate from the start state for at most `max_steps` Euler steps.

    The start: phi_S at the base world prior ell_0, phi_u at mu_u, every error unit silent.
    Each step updates the error units first (Eq. 18) and then the states from the updated
    errors (Eq. 19), the order Appendix G Sec. 3's stability analysis assumes. The run stops
    once the largest derivative has been below `tolerance` for `patience` consecutive
    steps; the states are then left as they were at that step's start.

    Returns converged, steps, the states and the error units, and `history`: None, or the
    arrays free_energy (F at each step's start, Eq. 13, with `normalizer` its log-sigma
    terms), max_derivative and phi_u (each step's start, steps x m).
    """
    if max_steps < 1:
        raise ValueError("max_steps must be at least 1")
    m = basis.shape[1]
    phi_S = base_log_prior.copy()
    phi_u = mu_utility.copy()
    eps_lexical = np.zeros_like(phi_S)
    eps_state = np.zeros_like(phi_S)
    eps_utility = np.zeros_like(phi_u)

    free_energy, max_derivatives, phi_u_trace = [], [], []
    steps = 0
    settled = 0
    converged = False
    for _ in range(max_steps):
        # residuals, Eq. (11)
        b_phi = basis[:, 0] * phi_u[0]
        for j in range(1, m):
            b_phi = b_phi + basis[:, j] * phi_u[j]
        r_lexical = phi_lexical - (base_log_prior - phi_S)
        r_state = phi_S - theta_u * b_phi
        r_utility = phi_u - mu_utility

        if record_history:
            # network.free_energy's expression, Eq. (13)
            quadratic = (
                -0.5 * np.sum(weights * r_lexical * r_lexical) / sigma_lexical
                - 0.5 * np.sum(weights * r_state * r_state) / sigma_state
                - 0.5 * np.sum(r_utility * r_utility) / sigma_utility
            )
            free_energy.append(float(quadratic + normalizer))
            phi_u_trace.append(phi_u.copy())

        # Eq. (18): tau_e * eps_dot = r / sigma - eps
        eps_lexical_dot = (r_lexical / sigma_lexical - eps_lexical) / tau_error
        eps_state_dot = (r_state / sigma_state - eps_state) / tau_error
        eps_utility_dot = (r_utility / sigma_utility - eps_utility) / tau_error
        eps_lexical = eps_lexical + dt * eps_lexical_dot
        eps_state = eps_state + dt * eps_state_dot
        eps_utility = eps_utility + dt * eps_utility_dot

        # Eq. (19): the states ascend F; the lexical error arrives inhibitorily (g_L' = -I)
        phi_S_dot = (-eps_state - eps_lexical) / tau_state
        projection = np.cumsum(basis * (weights * eps_state)[:, None], axis=0)[-1]
        phi_u_dot = (-eps_utility + theta_u * projection) / tau_state

        largest = [
            float(np.abs(a).max())
            for a in (eps_lexical_dot, eps_state_dot, eps_utility_dot, phi_S_dot, phi_u_dot)
        ]
        max_derivative = math.nan if any(math.isnan(v) for v in largest) else max(largest)
        if record_history:
            max_derivatives.append(max_derivative)

        steps += 1
        settled = settled + 1 if max_derivative < tolerance else 0
        if settled >= patience:
            _check_finite(phi_S, phi_u)
            converged = True
            break

        phi_S = phi_S + dt * phi_S_dot
        phi_u = phi_u + dt * phi_u_dot
        if steps % check_stride == 0:
            _check_finite(phi_S, phi_u)
    else:
        _check_finite(phi_S, phi_u)

    history = None
    if record_history:
        history = {
            "free_energy": np.array(free_energy),
            "max_derivative": np.array(max_derivatives),
            "phi_u": np.array(phi_u_trace).reshape(steps, m),
        }
    return {
        "converged": converged,
        "steps": steps,
        "phi_S": phi_S,
        "phi_u": phi_u,
        "eps_lexical": eps_lexical,
        "eps_state": eps_state,
        "eps_utility": eps_utility,
        "history": history,
    }


def _check_finite(phi_S, phi_u):
    if not (np.isfinite(phi_S).all() and np.isfinite(phi_u).all()):
        raise FloatingPointError(NONFINITE_MESSAGE)


def nearest_unimodal(p):
    """The least total-variation distance from a distribution on the six cuts to one that
    rises to a single mode and falls after it, and that unimodal distribution: monotone fits
    by pooling adjacent violators on each side of every candidate mode."""
    def monotone(xs, rising):
        blocks = [[x, 1] for x in (xs if rising else xs[::-1])]
        i = 0
        while i < len(blocks) - 1:
            if blocks[i][0] / blocks[i][1] > blocks[i + 1][0] / blocks[i + 1][1]:
                blocks[i] = [blocks[i][0] + blocks[i + 1][0], blocks[i][1] + blocks[i + 1][1]]
                del blocks[i + 1]
                i = max(i - 1, 0)
            else:
                i += 1
        out = [b[0] / b[1] for b in blocks for _ in range(b[1])]
        return out if rising else out[::-1]
    best = None
    for m in range(len(p)):
        q = monotone(p[:m + 1], True) + monotone(p[m:], False)[1:]
        q[m] = max(q[m], p[m])
        total = sum(q)
        q = [x / total for x in q]
        d = 0.5 * sum(abs(a - b) for a, b in zip(p, q))
        if best is None or d < best[0]:
            best = (d, q)
    return best
