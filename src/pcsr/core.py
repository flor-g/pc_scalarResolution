"""The Python face of the C core.

`settle` runs csrc/settle.c and `nearest_unimodal` runs csrc/unimodal.c, through the
extension module pcsr._core. With PCSR_PURE=1 in the environment, or when the extension is
not built, they run src/pcsr/reference.py instead, which is the C code's specification: the
results are the same, bit for bit (tests/test_core_equivalence.py, tests/test_unimodal.py),
and only the speed differs.
"""

import os

import numpy as np

from pcsr import reference
from pcsr.reference import CHECK_STRIDE, NONFINITE_MESSAGE

try:
    from pcsr._core import ffi, lib
except ImportError:            # not built: reference.py runs instead
    ffi = lib = None

# With the history recorded, the C code runs in chunks of this many steps, so that the
# history's arrays grow with the steps taken rather than with max_steps.
HISTORY_CHUNK = 100_000


def backend():
    """"c" or "reference": which implementation `settle` runs."""
    if lib is None or os.environ.get("PCSR_PURE") == "1":
        return "reference"
    return "c"


def settle(**problem):
    """The Euler loop of Eqs. (18)-(19); see `reference.settle` for the arguments."""
    if backend() == "reference":
        return reference.settle(**problem)
    return settle_c(**problem)


def settle_c(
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
    """`reference.settle`, run by csrc/settle.c."""
    if lib is None:
        raise ImportError(
            "pcsr's C core is not built: reinstall the package (pip install -e .) "
            "or set PCSR_PURE=1 to run src/pcsr/reference.py"
        )
    if max_steps < 1:
        raise ValueError("max_steps must be at least 1")
    basis, weights, base_log_prior, phi_lexical, mu_utility = (
        np.ascontiguousarray(a, dtype=np.float64)
        for a in (basis, weights, base_log_prior, phi_lexical, mu_utility)
    )
    K, m = basis.shape

    def pointer(array):
        return ffi.cast("double *", ffi.from_buffer(array))

    p = ffi.new("pcsr_settle_problem *")
    p.num_nodes, p.num_basis = K, m
    p.basis, p.weights = pointer(basis), pointer(weights)
    p.base_log_prior, p.phi_lexical = pointer(base_log_prior), pointer(phi_lexical)
    p.mu_utility = pointer(mu_utility)
    p.theta_u = theta_u
    p.sigma_lexical, p.sigma_state, p.sigma_utility = sigma_lexical, sigma_state, sigma_utility
    p.dt, p.tau_error, p.tau_state = dt, tau_error, tau_state
    p.tolerance, p.patience, p.check_stride = tolerance, patience, check_stride
    p.normalizer = normalizer

    # the start: phi_S at ell_0, phi_u at mu_u, every error unit silent
    phi_S, phi_u = base_log_prior.copy(), mu_utility.copy()
    eps_lexical, eps_state, eps_utility = np.zeros(K), np.zeros(K), np.zeros(m)
    s = ffi.new("pcsr_settle_state *")
    s.phi_state, s.phi_utility = pointer(phi_S), pointer(phi_u)
    s.eps_lexical, s.eps_state = pointer(eps_lexical), pointer(eps_state)
    s.eps_utility = pointer(eps_utility)
    s.steps = s.settled = 0
    work = np.empty(lib.pcsr_settle_work_size(K, m))

    history = None
    if not record_history:
        status = lib.pcsr_settle(p, s, max_steps, pointer(work),
                                 ffi.NULL, ffi.NULL, ffi.NULL)
    else:
        parts = []
        while True:
            chunk = min(HISTORY_CHUNK, max_steps - s.steps)
            free_energy, max_derivative = np.empty(chunk), np.empty(chunk)
            phi_u_trace = np.empty((chunk, m))
            before = s.steps
            status = lib.pcsr_settle(p, s, chunk, pointer(work), pointer(free_energy),
                                     pointer(max_derivative), pointer(phi_u_trace))
            taken = s.steps - before
            parts.append((free_energy[:taken], max_derivative[:taken], phi_u_trace[:taken]))
            if status != lib.PCSR_RUNNING or s.steps >= max_steps:
                break
        history = {
            "free_energy": np.concatenate([part[0] for part in parts]),
            "max_derivative": np.concatenate([part[1] for part in parts]),
            "phi_u": np.concatenate([part[2] for part in parts]),
        }
    if status == lib.PCSR_NONFINITE:
        raise FloatingPointError(NONFINITE_MESSAGE)
    return {
        "converged": status == lib.PCSR_CONVERGED,
        "steps": int(s.steps),
        "phi_S": phi_S,
        "phi_u": phi_u,
        "eps_lexical": eps_lexical,
        "eps_state": eps_state,
        "eps_utility": eps_utility,
        "history": history,
    }


def nearest_unimodal(p):
    """`reference.nearest_unimodal`: the total-variation distance from p to the nearest
    unimodal distribution, and that distribution, as (d, q) with q a list."""
    if backend() == "reference":
        return reference.nearest_unimodal(p)
    return nearest_unimodal_c(p)


_unimodal_work = {}


def nearest_unimodal_c(p):
    """`reference.nearest_unimodal`, run by csrc/unimodal.c."""
    if lib is None:
        raise ImportError(
            "pcsr's C core is not built: reinstall the package (pip install -e .) "
            "or set PCSR_PURE=1 to run src/pcsr/reference.py"
        )
    n = len(p)
    if n == 0:
        return None                     # what reference.nearest_unimodal returns
    if n not in _unimodal_work:
        _unimodal_work[n] = ffi.new("double[]", lib.pcsr_unimodal_work_size(n))
    values = ffi.new("double[]", [float(x) for x in p])
    q = ffi.new("double[]", n)
    distance = ffi.new("double *")
    if lib.pcsr_nearest_unimodal(values, n, _unimodal_work[n], q, distance) \
            == lib.PCSR_UNIMODAL_ZERO_TOTAL:
        raise ZeroDivisionError("float division by zero")
    return distance[0], ffi.unpack(q, n)
