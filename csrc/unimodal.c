/* The nearest unimodal distribution: the fit of Appendix F's unimodality test (block F.15).
 *
 * Specification: src/pcsr/reference.py, `nearest_unimodal`. Each step below is the C form of
 * one Python operation there, with the same operands in the same order, so the two agree bit
 * for bit (tests/test_unimodal.py). In particular:
 *   - the pool-adjacent-violators loop merges the same blocks in the same sequence, stepping
 *     back one block after each merge, so every block's sum is formed as Python forms it;
 *   - a block's count is held as a double, which is exact for any count here and is what
 *     Python's float / int division converts it to;
 *   - the sums of q and of |p - q| run left to right from zero, as Python's sum() does;
 *   - a later candidate mode replaces the best only if its distance is strictly smaller.
 * Compile with -ffp-contract=off and without -ffast-math.
 */
#include <math.h>
#include <string.h>
#include "pcsr_core.h"

int64_t pcsr_unimodal_work_size(int64_t n)
{
    return 4 * n;
}

/* `monotone`: the non-decreasing (rising) or non-increasing fit of xs[0..n-1] by pooling
 * adjacent violators, written to out. A falling fit is the rising fit of the reversed
 * sequence, reversed. sums and counts are scratch, n each. */
static void monotone(const double *xs, int64_t n, int rising, double *sums, double *counts,
                     double *out)
{
    int64_t len = n;
    for (int64_t i = 0; i < n; i++) {
        sums[i] = rising ? xs[i] : xs[n - 1 - i];
        counts[i] = 1.0;
    }
    int64_t i = 0;
    while (i < len - 1) {
        if (sums[i] / counts[i] > sums[i + 1] / counts[i + 1]) {
            sums[i] = sums[i] + sums[i + 1];
            counts[i] = counts[i] + counts[i + 1];
            memmove(sums + i + 1, sums + i + 2, (size_t)(len - i - 2) * sizeof(double));
            memmove(counts + i + 1, counts + i + 2, (size_t)(len - i - 2) * sizeof(double));
            len--;
            i = i > 0 ? i - 1 : 0;
        } else {
            i++;
        }
    }
    int64_t k = 0;
    for (int64_t b = 0; b < len; b++) {
        double value = sums[b] / counts[b];
        for (int64_t c = 0; c < (int64_t)counts[b]; c++) {
            out[k++] = value;
        }
    }
    if (!rising) {
        for (int64_t a = 0, z = n - 1; a < z; a++, z--) {
            double t = out[a];
            out[a] = out[z];
            out[z] = t;
        }
    }
}

int pcsr_nearest_unimodal(const double *p, int64_t n, double *work, double *q,
                          double *distance)
{
    double *sums = work;
    double *counts = work + n;
    double *candidate = work + 2 * n;
    double *falling = work + 3 * n;
    int found = 0;
    double best = 0.0;

    for (int64_t m = 0; m < n; m++) {
        /* q = monotone(p[:m + 1], True) + monotone(p[m:], False)[1:] */
        monotone(p, m + 1, 1, sums, counts, candidate);
        monotone(p + m, n - m, 0, sums, counts, falling);
        for (int64_t i = 1; i < n - m; i++) {
            candidate[m + i] = falling[i];
        }
        /* q[m] = max(q[m], p[m]): Python's max keeps its first argument unless the second
         * is greater */
        if (p[m] > candidate[m]) {
            candidate[m] = p[m];
        }
        double total = 0.0;
        for (int64_t i = 0; i < n; i++) {
            total += candidate[i];
        }
        if (total == 0.0) {
            return PCSR_UNIMODAL_ZERO_TOTAL;
        }
        for (int64_t i = 0; i < n; i++) {
            candidate[i] = candidate[i] / total;
        }
        double d = 0.0;
        for (int64_t i = 0; i < n; i++) {
            d += fabs(p[i] - candidate[i]);
        }
        d = 0.5 * d;
        if (!found || d < best) {
            found = 1;
            best = d;
            memcpy(q, candidate, (size_t)n * sizeof(double));
        }
    }
    *distance = best;
    return PCSR_UNIMODAL_OK;
}
