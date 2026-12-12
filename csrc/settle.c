/* Euler integration of Eqs. (18)-(19): the loop of LexicalPredictiveCodingNetwork.infer.
 *
 * Specification: src/pcsr/reference.py, `settle`. Each line below is the C form of one
 * NumPy expression there, with the same operands in the same order, so the two agree bit
 * for bit (tests/test_core_equivalence.py). Compile with -ffp-contract=off and without
 * -ffast-math: a fused multiply-add or a reassociated sum would change the last bits.
 *
 * Two orders are stated, not inherited from a BLAS:
 *   B phi_u          for each node k, sum over j = 0..m-1, left to right;
 *   B^T (w * eps_S)  for each direction j, sum over k = 0..K-1, left to right.
 * The free energy in the history sums over the grid with NumPy's pairwise summation
 * (`pairwise_sum` below), because reference.py calls np.sum there.
 */
#include <math.h>
#include <stddef.h>
#include "pcsr_core.h"

int64_t pcsr_settle_work_size(int64_t num_nodes, int64_t num_basis)
{
    return 7 * num_nodes + 4 * num_basis;
}

/* NumPy's pairwise summation of a contiguous float64 array (numpy/_core/src/umath/
 * loops_utils.h.src, PW_BLOCKSIZE 128): 8 partial sums below the block size, halves
 * above it. Checked bit for bit against np.sum in tests/test_core_equivalence.py. */
static double pairwise_sum(const double *a, int64_t n)
{
    if (n < 8) {
        double res = 0.0;
        for (int64_t i = 0; i < n; i++) {
            res += a[i];
        }
        return res;
    }
    else if (n <= 128) {
        double r[8];
        int64_t i;
        for (int j = 0; j < 8; j++) {
            r[j] = a[j];
        }
        for (i = 8; i < n - (n % 8); i += 8) {
            for (int j = 0; j < 8; j++) {
                r[j] += a[i + j];
            }
        }
        double res = ((r[0] + r[1]) + (r[2] + r[3])) + ((r[4] + r[5]) + (r[6] + r[7]));
        for (; i < n; i++) {
            res += a[i];
        }
        return res;
    }
    else {
        int64_t n2 = n / 2;
        n2 -= n2 % 8;
        return pairwise_sum(a, n2) + pairwise_sum(a + n2, n - n2);
    }
}

static int all_finite(const double *a, int64_t n)
{
    for (int64_t i = 0; i < n; i++) {
        if (!isfinite(a[i])) {
            return 0;
        }
    }
    return 1;
}

/* The largest |a_i| folded into `current`. A NaN is kept once seen, so a NaN derivative
 * never passes the stopping test. */
static double fold_max_abs(double current, const double *a, int64_t n)
{
    for (int64_t i = 0; i < n; i++) {
        double v = fabs(a[i]);
        if (v > current || isnan(v)) {
            current = isnan(current) ? current : v;
        }
    }
    return current;
}

int pcsr_settle(const pcsr_settle_problem *p, pcsr_settle_state *s, int64_t max_steps,
                double *work, double *history_free_energy, double *history_max_derivative,
                double *history_phi_utility)
{
    const int64_t K = p->num_nodes, m = p->num_basis;
    const double *B = p->basis, *w = p->weights;
    const double theta = p->theta_u, dt = p->dt;
    const double tau_e = p->tau_error, tau_s = p->tau_state;
    double *phi_S = s->phi_state, *phi_u = s->phi_utility;
    double *eps_L = s->eps_lexical, *eps_S = s->eps_state, *eps_u = s->eps_utility;

    double *r_L = work;                 /* K */
    double *r_S = r_L + K;              /* K */
    double *eps_L_dot = r_S + K;        /* K */
    double *eps_S_dot = eps_L_dot + K;  /* K */
    double *phi_S_dot = eps_S_dot + K;  /* K */
    double *weighted = phi_S_dot + K;   /* K: w * eps_S, then the history's products */
    double *squares = weighted + K;     /* K */
    double *r_u = squares + K;          /* m */
    double *eps_u_dot = r_u + m;        /* m */
    double *phi_u_dot = eps_u_dot + m;  /* m */
    double *u_squares = phi_u_dot + m;  /* m */

    for (int64_t taken = 0; taken < max_steps; taken++) {
        /* residuals, Eq. (11): r_L = phi_L - (ell_0 - phi_S), r_S = phi_S - theta B phi_u */
        for (int64_t k = 0; k < K; k++) {
            double b_phi = B[k * m] * phi_u[0];
            for (int64_t j = 1; j < m; j++) {
                b_phi = b_phi + B[k * m + j] * phi_u[j];
            }
            r_L[k] = p->phi_lexical[k] - (p->base_log_prior[k] - phi_S[k]);
            r_S[k] = phi_S[k] - theta * b_phi;
        }
        for (int64_t j = 0; j < m; j++) {
            r_u[j] = phi_u[j] - p->mu_utility[j];
        }

        if (history_free_energy != NULL) {
            /* F, Eq. (13), at the step's start: network.free_energy's expression */
            for (int64_t k = 0; k < K; k++) {
                weighted[k] = (w[k] * r_L[k]) * r_L[k];
                squares[k] = (w[k] * r_S[k]) * r_S[k];
            }
            for (int64_t j = 0; j < m; j++) {
                u_squares[j] = r_u[j] * r_u[j];
            }
            double quadratic = -0.5 * pairwise_sum(weighted, K) / p->sigma_lexical
                               - 0.5 * pairwise_sum(squares, K) / p->sigma_state
                               - 0.5 * pairwise_sum(u_squares, m) / p->sigma_utility;
            history_free_energy[taken] = quadratic + p->normalizer;
        }
        if (history_phi_utility != NULL) {
            for (int64_t j = 0; j < m; j++) {
                history_phi_utility[taken * m + j] = phi_u[j];
            }
        }

        /* Eq. (18): tau_e eps_dot = r / sigma - eps; the error units move first */
        for (int64_t k = 0; k < K; k++) {
            eps_L_dot[k] = (r_L[k] / p->sigma_lexical - eps_L[k]) / tau_e;
            eps_S_dot[k] = (r_S[k] / p->sigma_state - eps_S[k]) / tau_e;
        }
        for (int64_t j = 0; j < m; j++) {
            eps_u_dot[j] = (r_u[j] / p->sigma_utility - eps_u[j]) / tau_e;
        }
        for (int64_t k = 0; k < K; k++) {
            eps_L[k] = eps_L[k] + dt * eps_L_dot[k];
            eps_S[k] = eps_S[k] + dt * eps_S_dot[k];
        }
        for (int64_t j = 0; j < m; j++) {
            eps_u[j] = eps_u[j] + dt * eps_u_dot[j];
        }

        /* Eq. (19): the states ascend F from the updated errors */
        for (int64_t k = 0; k < K; k++) {
            phi_S_dot[k] = (-eps_S[k] - eps_L[k]) / tau_s;
            weighted[k] = w[k] * eps_S[k];
        }
        for (int64_t j = 0; j < m; j++) {
            double projection = B[j] * weighted[0];
            for (int64_t k = 1; k < K; k++) {
                projection = projection + B[k * m + j] * weighted[k];
            }
            phi_u_dot[j] = (-eps_u[j] + theta * projection) / tau_s;
        }

        double max_derivative = 0.0;
        max_derivative = fold_max_abs(max_derivative, eps_L_dot, K);
        max_derivative = fold_max_abs(max_derivative, eps_S_dot, K);
        max_derivative = fold_max_abs(max_derivative, eps_u_dot, m);
        max_derivative = fold_max_abs(max_derivative, phi_S_dot, K);
        max_derivative = fold_max_abs(max_derivative, phi_u_dot, m);
        if (history_max_derivative != NULL) {
            history_max_derivative[taken] = max_derivative;
        }

        s->steps += 1;
        s->settled = (max_derivative < p->tolerance) ? s->settled + 1 : 0;
        if (s->settled >= p->patience) {
            if (!(all_finite(phi_S, K) && all_finite(phi_u, m))) {
                return PCSR_NONFINITE;
            }
            return PCSR_CONVERGED;
        }

        for (int64_t k = 0; k < K; k++) {
            phi_S[k] = phi_S[k] + dt * phi_S_dot[k];
        }
        for (int64_t j = 0; j < m; j++) {
            phi_u[j] = phi_u[j] + dt * phi_u_dot[j];
        }

        if (s->steps % p->check_stride == 0
            && !(all_finite(phi_S, K) && all_finite(phi_u, m))) {
            return PCSR_NONFINITE;
        }
    }
    if (!(all_finite(phi_S, K) && all_finite(phi_u, m))) {
        return PCSR_NONFINITE;
    }
    return PCSR_RUNNING;
}
