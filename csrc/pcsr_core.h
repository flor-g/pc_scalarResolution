/* The C core of pcsr: C99, libm only, no allocation.
 *
 * pcsr_settle integrates Eqs. (18)-(19) of docs/tc3_network.md, the Euler loop of
 * LexicalPredictiveCodingNetwork.infer. pcsr_nearest_unimodal is the fit of Appendix F's
 * unimodality test (block F.15). Their specification is src/pcsr/reference.py, which they
 * reproduce bit for bit: every operation is the one reference.py performs, in the same
 * order, and the files are compiled with -ffp-contract=off so that no product and sum are
 * fused. Every choice of constant (dt, the time constants, the tolerance) and every guard
 * stays in Python (network.py); so do the bootstrap's draws (appf_xiang.py).
 */
#ifndef PCSR_CORE_H
#define PCSR_CORE_H

#include <stdint.h>

/* What does not change during a run. Arrays are float64; basis is K x m, row-major. */
typedef struct {
    int64_t num_nodes;            /* K */
    int64_t num_basis;            /* m */
    const double *basis;          /* B, K x m */
    const double *weights;        /* w, the quadrature weights (Eq. 2), K */
    const double *base_log_prior; /* ell_0, K */
    const double *phi_lexical;    /* phi_L, clamped, K */
    const double *mu_utility;     /* mu_u, m */
    double theta_u;
    double sigma_lexical, sigma_state, sigma_utility;
    double dt, tau_error, tau_state;
    double tolerance;             /* the stopping test: max |derivative| < tolerance ... */
    int64_t patience;             /* ... for this many consecutive steps */
    int64_t check_stride;         /* the states are tested for finiteness every this many steps */
    double normalizer;            /* F's log-sigma terms, added to the history's F */
} pcsr_settle_problem;

/* What a run carries from one call to the next. The arrays are read as the start and
 * overwritten with the end. */
typedef struct {
    double *phi_state;            /* phi_S, K */
    double *phi_utility;          /* phi_u, m */
    double *eps_lexical;          /* K */
    double *eps_state;            /* K */
    double *eps_utility;          /* m */
    int64_t steps;                /* steps taken so far, over every call */
    int64_t settled;              /* consecutive steps below the tolerance so far */
} pcsr_settle_state;

enum {
    PCSR_RUNNING = 0,             /* this call's step cap was reached */
    PCSR_CONVERGED = 1,
    PCSR_NONFINITE = 2            /* a state was not finite at a check */
};

/* The scratch space pcsr_settle needs, in doubles. */
int64_t pcsr_settle_work_size(int64_t num_nodes, int64_t num_basis);

/* Take at most max_steps Euler steps. The history arrays, if not NULL, receive one entry
 * per step taken in this call: F at the step's start, the largest derivative, and phi_u
 * at the step's start (m entries per step). Returns one of the codes above. */
int pcsr_settle(const pcsr_settle_problem *problem, pcsr_settle_state *state,
                int64_t max_steps, double *work, double *history_free_energy,
                double *history_max_derivative, double *history_phi_utility);

enum {
    PCSR_UNIMODAL_OK = 0,
    PCSR_UNIMODAL_ZERO_TOTAL = 1  /* a fitted distribution summed to zero: p was all zeros */
};

/* The scratch space pcsr_nearest_unimodal needs, in doubles. */
int64_t pcsr_unimodal_work_size(int64_t n);

/* The least total-variation distance from p (n values) to a distribution that rises to a
 * single mode and falls after it, written to *distance, and that distribution, written to
 * q (n values). Returns one of the codes above. */
int pcsr_nearest_unimodal(const double *p, int64_t n, double *work, double *q,
                          double *distance);

#endif
