"""Code cell 3: the probes reported in Text cell 5 (docs/tc5_after_evaluation.md).

Run: python -m pcsr run tc5
"""

# === Code Cell 3: the probes reported in Text cell 5. EVALUATION ===
#
# Text cell 5 states two results in prose and tables. This cell computes them, so that
# the numbers there are reproducible rather than quoted.
#
#   Part A, the utility basis dimension: any single basis function of definite
#             parity collapses a pair of utterances, so m = 1 cannot separate all three.
#   Part B, the terminating prior mu_u: at fixed theta_u it moves no contrast, and
#             the drift in the reported E[s] contrasts is read-out curvature. That
#             is a CONTROL, reported at theta_u = 1 as before: the invariance holds at
#             any fixed theta_u, and fixing it isolates mu_u's direct path. Beside
#             it, each setting at its own learned theta_u*, where mu_u reaches the
#             contrasts through theta_u*.
#
# Everything is evaluated in closed form (Eqs. 15-16, exact by Sec. 8.6).

import math
import torch
from pcsr.grid import UTTERANCES, exclusion_indicator, logistic
from pcsr.reports.tc4_evaluation import theta_u_stationary_point


# ============================================================================
# PART A. THE BASIS DIMENSION
# ============================================================================

def basis_parity_probe(net, verbose=True):
    """Text cell 5 Part A: which utterance pairs a single basis function collapses.

    The u level sees the lexical field only through the lexical projections
    kappa_y = B^T W phi_L (Eq. 29, not Appendix B's c_y = B^T W (ell_0 - phi_L)), so
    two utterances with equal projections are indistinguishable to it.
    The three exclusion sets are built from one pair of thresholds +-theta_L, so their
    pairwise differences are an interval symmetric about the origin and a mirror-image
    pair; an ODD basis function annihilates the first and an EVEN one the second.
    """
    zeta, weights = net.zeta, net.weights
    chi = {y: exclusion_indicator(y, zeta, net.theta_L) for y in UTTERANCES}
    candidates = [
        ("zeta", zeta, "odd"), ("zeta^3", zeta ** 3, "odd"), ("sin(zeta)", torch.sin(zeta), "odd"),
        ("zeta^2", zeta ** 2, "even"), ("|zeta|", zeta.abs(), "even"), ("cos(zeta)", torch.cos(zeta), "even"),
        ("exp(0.3 zeta)", torch.exp(0.3 * zeta), "none"), ("sigmoid(zeta)", torch.sigmoid(zeta), "none"),
    ]
    rows = []
    for name, profile, parity in candidates:
        projections = {y: float((weights * chi[y] * profile).sum()) for y in UTTERANCES}
        collapsed = [
            (a, b) for a in UTTERANCES for b in UTTERANCES
            if a < b and abs(projections[a] - projections[b]) < 1e-9
        ]
        rows.append((name, parity, projections, collapsed))

    if verbose:
        print("PART A. BASIS PARITY AND UTTERANCE SEPARATION")
        print(f"  theta_L = {net.theta_L:.4f} (n = {net.num_atoms})")
        print()
        print(f"  {'basis function':<16}{'parity':<8}"
              + "".join(f"{y:>13}" for y in UTTERANCES) + "   collapsed pair")
        for name, parity, projections, collapsed in rows:
            pair = f"{collapsed[0][0]} = {collapsed[0][1]}" if collapsed else "none"
            print(f"  {name:<16}{parity:<8}"
                  + "".join(f"{projections[y]:>13.5f}" for y in UTTERANCES)
                  + f"   {pair}")
        print()
        print("  Every ODD profile collapses {some, all}; every EVEN profile collapses")
        print("  {no, all}. m = 1 with a parity-definite basis therefore cannot separate")
        print("  all three, whatever the profile. The implementation takes m = 2, one of")
        print("  each parity, verified below.")
        print()
        for j in range(net.num_basis):
            column = net.basis[:, j]
            reversed_column = torch.flip(column, [0])
            parity = ("odd" if float((column + reversed_column).abs().max()) < 1e-9
                      else "even" if float((column - reversed_column).abs().max()) < 1e-9
                      else "none")
            print(f"    B column {j + 1}: parity {parity:<5} "
                  f"<1,b> = {float((net.weights * column).sum()):+.2e}  "
                  f"b(-Z) = {float(column[0]):+.4f}  b(0) = {float(column[len(column) // 2]):+.4f}  "
                  f"b(+Z) = {float(column[-1]):+.4f}")
        separations = {
            y: tuple(round(v, 9) for v in net.project(net.lexical_field(y)).tolist())
            for y in UTTERANCES
        }
        distinct = len(set(separations.values())) == len(UTTERANCES)
        print(f"    projections distinct across all three utterances: {distinct}")
        for y, value in separations.items():
            print(f"      {y:<6} kappa = {value}")
        offset = net.project(net.base_log_prior)
        print("    B^T W ell_0 = [" + ", ".join(f"{round(float(v), 4) + 0.0:+.4f}" for v in offset)
              + "], so c_y = B^T W ell_0 - kappa_y (Eq. 30)")
        print()
    return rows


# ============================================================================
# PART B. THE TERMINATING PRIOR mu_u
# ============================================================================

def mu_u_probe(net, settings=None, theta_u=1.0, verbose=True):
    """Text cell 5 Part B: what each component of mu_u does, and what it cannot do.

    The first table holds theta_u fixed, as a control. That qualifier is essential:
    theta_u* depends on mu_u (Sec. 8.5), so through a learned theta_u the invariance
    below does not hold. The second table re-learns theta_u* for every setting, as the
    model does, and reports how far the contrasts then move.
    """
    settings = settings or [(0., 0.), (0., 1.), (1., 0.), (1., 1.), (1., 2.), (2., 1.)]
    proportion = logistic(net.zeta)
    upper = (net.zeta >= net.theta_L).to(net.dtype)

    def spawn(pair):
        # theta_u held fixed: mu_u = 0 has no theta_u* (Appendix B) but is a valid control
        return net.respawn(mu_u=torch.tensor(pair, dtype=net.dtype), theta_u=theta_u)

    # === sensitivity: d phi_S* / d mu_u, against the analytic prediction ===
    gram = net.basis.T @ (net.weights[:, None] * net.basis)
    total_sigma = net.sigma_lexical + net.sigma_state
    predicted = (net.sigma_lexical * theta_u / total_sigma) * (
        net.basis @ torch.linalg.inv(
            torch.eye(net.num_basis, dtype=net.dtype)
            + net.sigma_utility * theta_u ** 2 * gram / total_sigma
        )
    )
    zero = spawn((0., 0.))
    worst_sensitivity = 0.0
    for j in range(net.num_basis):
        bump = [0.0, 0.0]; bump[j] = 1.0
        moved = spawn(tuple(bump)).closed_form_fixed_point("some", theta_u=theta_u)[0]
        base = zero.closed_form_fixed_point("some", theta_u=theta_u)[0]
        worst_sensitivity = max(
            worst_sensitivity, float((moved - base - predicted[:, j]).abs().max())
        )

    # === the six settings ===
    rows = []
    for pair in settings:
        probe = spawn(pair)
        means, spreads = {}, {}
        for y in UTTERANCES:
            phi_S, _ = probe.closed_form_fixed_point(y, theta_u=theta_u)
            q = probe.read_out(phi_S)
            mean = float((probe.weights * q * proportion).sum())
            means[y] = mean
            spreads[y] = float(((probe.weights * q * (proportion - mean) ** 2).sum()) ** 0.5)
        rows.append((pair, means, spreads))

    # === the invariance: phi_S contrasts must not move with mu_u ===
    def contrast(pair):
        probe = spawn(pair)
        return (probe.closed_form_fixed_point("all", theta_u=theta_u)[0]
                - probe.closed_form_fixed_point("some", theta_u=theta_u)[0])
    reference = contrast(settings[0])
    worst_invariance = max(
        float((contrast(pair) - reference).abs().max()) for pair in settings[1:]
    )

    # === the same settings at each one's own learned theta_u* ===
    learned_rows = []
    for pair in settings:
        try:
            probe = net.respawn(mu_u=torch.tensor(pair, dtype=net.dtype))
        except ValueError:
            learned_rows.append((pair, None, None, None, None))     # no theta_u* exists
            continue
        means, shifts = {}, {}
        fields = {}
        for y in UTTERANCES:
            fields[y] = probe.closed_form_fixed_point(y)[0]
            q = probe.read_out(fields[y])
            means[y] = float((probe.weights * q * proportion).sum())
            literal = probe.read_out(probe.literal_fixed_point(y))
            shifts[y] = float((probe.weights * (q - literal) * upper).sum())
        learned_rows.append((pair, probe.theta_u, means, shifts, fields["all"] - fields["some"]))
    learned_contrasts = [row[4] for row in learned_rows if row[4] is not None]
    learned_deviation = max(
        float((field - learned_contrasts[0]).abs().max()) for field in learned_contrasts[1:]
    )
    star = net.learned_theta_u()
    learned_coefficient = (net.sigma_lexical * star / total_sigma) / (
        1.0 + net.sigma_utility * star ** 2 / total_sigma)

    if verbose:
        print("PART B. THE TERMINATING PRIOR mu_u   (theta_u fixed at %g)" % theta_u)
        print()
        print(f"  sensitivity d(phi_S*)/d(mu_u) matches the analytic "
              f"(sigma_L theta_u / S) B (I + sigma_u theta_u^2 G / S)^-1")
        print(f"    max discrepancy = {worst_sensitivity:.2e}")
        print()
        print(f"  {'mu_u':<12}" + "".join(f"{y + ' E[s]':>13}" for y in UTTERANCES)
              + f"{'sd|some':>10}{'all-some':>11}{'some-no':>10}")
        for pair, means, spreads in rows:
            print(f"  {str(list(pair)):<12}"
                  + "".join(f"{means[y]:>13.4f}" for y in UTTERANCES)
                  + f"{spreads['some']:>10.4f}"
                  + f"{means['all'] - means['some']:>+11.4f}"
                  + f"{means['some'] - means['no']:>+10.4f}")
        print()
        print(f"  phi_S contrasts across all settings: max deviation = {worst_invariance:.2e}")
        print("  (machine epsilon: mu_u translates the common baseline and moves no")
        print("  contrast, AT FIXED theta_u.)")
        print()
        contrasts = [m['all'] - m['some'] for _, m, _ in rows]
        mean_contrast = sum(contrasts) / len(contrasts)
        spread = max(contrasts) - min(contrasts)
        print(f"  reported E[s] contrast all-some ranges {min(contrasts):.4f} to "
              f"{max(contrasts):.4f}, a spread of {spread:.4f} on a mean of "
              f"{mean_contrast:.4f}, {100.0 * spread / mean_contrast:.1f}% of its own size.")
        print("  Since the phi_S contrasts are invariant to machine epsilon, that spread")
        print("  is produced entirely by the nonlinearity of E[s] (Eq. 25: a softmax,")
        print("  then varsigma) acting on a common additive shift, which is the argument")
        print("  of Text cell 5 Part B Sec. 4, not an effect of mu_u on the utterances.")
        print()
        control_shifts = {y: [] for y in UTTERANCES}
        for pair in settings:
            probe = spawn(pair)
            for y in UTTERANCES:
                q = probe.read_out(probe.closed_form_fixed_point(y, theta_u=theta_u)[0])
                literal = probe.read_out(probe.literal_fixed_point(y))
                control_shifts[y].append(float((probe.weights * (q - literal) * upper).sum()))
        print(f"  the shift of Eq. (37) across the same settings at theta_u = {theta_u:g}: "
              + "; ".join(f"{y} {min(values):+.4f} to {max(values):+.4f}"
                          for y, values in control_shifts.items()))
        by_setting = {pair: means for pair, means, _ in rows}
        tilt = [(0., 1.), (1., 1.), (2., 1.)]
        if all(pair in by_setting for pair in tilt):
            moves = [by_setting[tilt[i + 1]]["some"] - by_setting[tilt[i]]["some"] for i in range(2)]
            print("  tilt, read along [0, 1] -> [1, 1] -> [2, 1]: E[s] | some moves by "
                  + " and ".join(f"{move:+.4f}" for move in moves) + " per unit of mu_u_1")
        print()
        print("  THE SAME SETTINGS, EACH AT ITS OWN LEARNED theta_u*")
        print()
        print(f"  {'mu_u':<12}{'theta_u*':>11}" + "".join(f"{y + ' E[s]':>13}" for y in UTTERANCES)
              + f"{'all-some':>11}{'shift some':>12}{'shift all':>11}")
        for pair, theta, means, shifts, _ in learned_rows:
            if theta is None:
                print(f"  {str(list(pair)):<12}   degenerate: no theta_u* (Appendix B)")
                continue
            print(f"  {str(list(pair)):<12}{theta:>11.3f}"
                  + "".join(f"{means[y]:>13.4f}" for y in UTTERANCES)
                  + f"{means['all'] - means['some']:>+11.4f}"
                  + f"{shifts['some']:>+12.4f}{shifts['all']:>+11.4f}")
        print()
        print(f"  phi_S contrasts across the learned settings: max deviation = "
              f"{learned_deviation:.2e}")
        print(f"  (against {worst_invariance:.1e} at fixed theta_u: re-learning theta_u* per")
        print("  setting is the path by which mu_u moves the contrasts.)")
        ray = []
        for scale in (0.2, 3.0):
            probe = net.respawn(mu_u=torch.full((net.num_basis,), scale, dtype=net.dtype))
            gap = float((probe.closed_form_fixed_point("all")[0]
                         - probe.closed_form_fixed_point("some")[0]).abs().max())
            ray.append((scale, probe.theta_u, gap))
        print("  along the ray mu_u = v [1, 1], each at its own theta_u*: "
              + "; ".join(f"v = {scale:g}, theta_u* = {theta:.4f}, "
                          f"max |phi_S*(all) - phi_S*(some)| = {gap:.4f}"
                          for scale, theta, gap in ray))
        print(f"  At the default's theta_u* = {star:.4f}, the coefficient of Eq. (33) is")
        print(f"  (sigma_L theta_u*/S) / (1 + sigma_u theta_u*^2 / S) = {learned_coefficient:+.4f},")
        print(f"  so one unit of mu_u_j adds {learned_coefficient:+.4f} b_j at theta_u*, against")
        print(f"  +{1.0 / 3.0:.4f} b_j at theta_u = 1, and with the opposite sign.")
        print()
    return rows, worst_sensitivity, worst_invariance

# ============================================================================
# PART B2. THE SCALES OF mu_u, AND THE SIGN OF EACH ENTRY
# ============================================================================

def mu_u_scale_probe(net, theta_u=1.0, verbose=True):
    """What units the two entries of mu_u sit on, and where the middle of each is.

    Both are coefficients on ORTHONORMAL columns of B, so theta_u * mu_u_j * b_j is a
    log-density field of quadrature-norm theta_u * |mu_u_j|: the two entries are
    commensurable and differ in shape, not in size. The shapes are reported as the
    characteristic swing each unit buys.
    """
    columns = [net.basis[:, j] for j in range(net.num_basis)]
    middle = len(net.zeta) // 2
    rows = []
    for j, column in enumerate(columns):
        rows.append({
            "norm": float(net.squared_norm(column)) ** 0.5,
            "at_low": float(column[0]),
            "at_mid": float(column[middle]),
            "at_high": float(column[-1]),
            "end_to_end": float(column[-1] - column[0]),
            "tail_minus_centre": float(column[0] - column[middle]),
        })
    references = {
        "||ell_0||": float(net.squared_norm(net.base_log_prior)) ** 0.5,
        "||mu_u||": float(net.mu_u.norm()),
    }
    for y in UTTERANCES:
        references[f"||phi_L|| ({y})"] = float(net.squared_norm(net.lexical_field(y))) ** 0.5

    if verbose:
        print("PART B2. SCALES OF THE TWO ENTRIES OF mu_u")
        print()
        print("  mu_u_j is a coefficient on an orthonormal column of B, so")
        print("  theta_u * mu_u_j * b_j is a log-density field of norm theta_u * |mu_u_j|.")
        print()
        print(f"  {'column':<10}{'||b_j||':>10}{'b(-Z)':>10}{'b(0)':>10}{'b(+Z)':>10}"
              f"{'end-to-end':>13}{'tail-centre':>14}")
        for j, r in enumerate(rows):
            print(f"  b_{j + 1}{'':<8}{r['norm']:>10.6f}{r['at_low']:>10.4f}{r['at_mid']:>10.4f}"
                  f"{r['at_high']:>10.4f}{r['end_to_end']:>13.4f}{r['tail_minus_centre']:>14.4f}")
        print()
        print("  one unit of mu_u_1 buys %.2f nats of end-to-end tilt;" % rows[0]["end_to_end"])
        print("  one unit of mu_u_2 buys %.2f nats of tail-minus-centre." % rows[1]["tail_minus_centre"])
        print()
        print("  reference magnitudes in the same norm:")
        for name, value in references.items():
            print(f"    {name:<20} {value:9.4f}")
        print(f"    -> at theta_u = {theta_u:g} the terminating prior is "
              f"{references['||ell_0||'] / references['||mu_u||']:.0f}x below ell_0 in norm.")
        star = net.learned_theta_u()
        terminating = abs(star) * references["||mu_u||"]
        print(f"    -> at the learned theta_u* = {star:.4f} its field theta_u* B mu_u has norm "
              f"{terminating:.4f},")
        print(f"       {terminating / references['||ell_0||']:.2f}x the norm of ell_0.")
        print()
    return rows, references


def mu_u_sign_probe(net, magnitudes=(0.25, 0.5, 1.0, 2.0), theta_u=1.0, verbose=True):
    """Signed sweep of each entry about zero, testing that zero is the midpoint.

    phi_S* is affine in mu_u (Sec. 1), so a signed pair must straddle the mu_u_j = 0
    value exactly:  phi_S*(+v e_j) + phi_S*(-v e_j) = 2 phi_S*(0).  Verifying that
    identity is what establishes 0 as the midpoint of each scale, the value Sec. 3
    forbids, since the terminating contribution theta_u B mu_u vanishes there.

    The other entry is held at 0 while one is swept, which is legitimate here because
    only the whole vector is required to be nonzero.

    theta_u is held fixed in the sweep, as a control: the identity needs phi_S* at
    mu_u = 0, where no theta_u* exists. A second table reports each signed setting at
    its own learned theta_u*, where the midpoint identity cannot be posed.
    """
    proportion = logistic(net.zeta)
    zero_field = net.respawn(
        mu_u=torch.zeros(net.num_basis, dtype=net.dtype), theta_u=theta_u
    ).closed_form_fixed_point("some", theta_u=theta_u)[0]

    rows, worst_midpoint = [], 0.0
    for j in range(net.num_basis):
        for magnitude in magnitudes:
            entry = {"component": j + 1, "magnitude": magnitude, "means": {}}
            fields = {}
            entry["learned"] = {}
            for sign in (+1, -1):
                vector = torch.zeros(net.num_basis, dtype=net.dtype)
                vector[j] = sign * magnitude
                probe = net.respawn(mu_u=vector, theta_u=theta_u)
                fields[sign] = probe.closed_form_fixed_point("some", theta_u=theta_u)[0]
                entry["means"][sign] = {
                    y: float((probe.weights
                              * probe.read_out(probe.closed_form_fixed_point(y, theta_u=theta_u)[0])
                              * proportion).sum())
                    for y in UTTERANCES
                }
                learned = net.respawn(mu_u=vector)
                entry["learned"][sign] = {
                    "theta_u": learned.theta_u,
                    **{y: float((learned.weights
                                 * learned.read_out(learned.closed_form_fixed_point(y)[0])
                                 * proportion).sum())
                       for y in UTTERANCES},
                }
            entry["midpoint_error"] = float(
                (fields[+1] + fields[-1] - 2.0 * zero_field).abs().max()
            )
            worst_midpoint = max(worst_midpoint, entry["midpoint_error"])
            rows.append(entry)

    if verbose:
        print("  SIGNED SWEEP ABOUT ZERO")
        print()
        print(f"  {'entry':<7}{'|v|':>6}" + "".join(f"{y + ' -v':>12}{y + ' +v':>12}" for y in UTTERANCES)
              + f"{'midpoint err':>15}")
        for entry in rows:
            cells = "".join(
                f"{entry['means'][-1][y]:>12.4f}{entry['means'][+1][y]:>12.4f}" for y in UTTERANCES
            )
            print(f"  mu_u_{entry['component']:<2}{entry['magnitude']:>6.2f}{cells}"
                  f"{entry['midpoint_error']:>15.1e}")
        print()
        print(f"  phi_S*(+v) + phi_S*(-v) = 2 phi_S*(0) to {worst_midpoint:.1e} in every case.")
        print("  Zero is therefore the exact midpoint of both scales. Sec. 3 forbids it:")
        print("  the terminating contribution theta_u B mu_u vanishes there and theta_u")
        print("  loses identifiability (Sec. 8.5). A terminating prior sits off-centre.")
        print(f"  (theta_u held at {theta_u:g} above, as a control.)")
        print()
        print("  THE SAME SIGNED SETTINGS, EACH AT ITS OWN LEARNED theta_u*")
        print()
        print(f"  {'entry':<7}{'|v|':>6}{'theta* -v':>11}{'theta* +v':>11}"
              + "".join(f"{y + ' -v':>12}{y + ' +v':>12}" for y in UTTERANCES))
        for entry in rows:
            learned = entry["learned"]
            cells = "".join(
                f"{learned[-1][y]:>12.4f}{learned[+1][y]:>12.4f}" for y in UTTERANCES
            )
            print(f"  mu_u_{entry['component']:<2}{entry['magnitude']:>6.2f}"
                  f"{learned[-1]['theta_u']:>11.3f}{learned[+1]['theta_u']:>11.3f}{cells}")
        print()
        flip = max(abs(e["learned"][-1]["theta_u"] + e["learned"][+1]["theta_u"])
                   / abs(e["learned"][+1]["theta_u"]) for e in rows)
        mirror = max(abs(e["learned"][-1][y] - e["learned"][+1][y])
                     for e in rows for y in UTTERANCES)
        print(f"  theta_u*(-v) = -theta_u*(+v) in every row (relative gap {flip:.1e}), and")
        print(f"  E[s] at -v equals E[s] at +v to {mirror:.1e}: under learning the sign of mu_u")
        print("  is invisible, since the network re-learns the opposite theta_u* and the")
        print("  symmetry (theta, mu) -> (-theta, -mu) of Part B3 does the rest. The midpoint")
        print("  identity is not testable here: at mu_u = 0 no theta_u* exists (Appendix B),")
        print("  so there is no phi_S*(0) to straddle.")
        print()
    return rows, worst_midpoint


# ============================================================================
# PART B3. THE mu_u PLANE, SWEPT PROPERLY
# ============================================================================

def mu_u_plane_probe(net, *, radii=(0.25, 0.5, 1.0, 2.0, 4.0), sectors=12, verbose=True):
    """A 2-D sweep of mu_u, on the shape Sec. 3 and Appendix B actually license.

    Three things make the six hand-picked settings of Text cell 5 Part B Sec. 3 the
    wrong shape, and all three are structural rather than matters of taste.

    1. mu_u lives in R^2, so a sweep of it is a sweep of a PLANE. The six settings
       are lattice points in one quadrant.
    2. The origin is excluded, not merely awkward: Sec. 3 requires mu_u != 0, and
       Appendix B sharpens that to <mu_u, sum_y c_y> != 0, which is a requirement on
       DIRECTION and removes two whole rays rather than one point. Polar coordinates
       are the ones the constraint is stated in, so the sweep uses them.
    3. The pair (theta_u, mu_u) carries an exact symmetry. phi_u* solves
       (I + sigma_u theta^2 G / S) phi_u* = mu_u + sigma_u theta c / S; the matrix
       sees only theta^2, so (theta, mu) -> (-theta, -mu) sends phi_u* -> -phi_u* and
       leaves g_S = theta B phi_u* and hence phi_S* alone. Half the plane is therefore
       redundant given both signs of theta_u, and the sweep is taken modulo it: the
       circle is swept at one sign of theta_u, and the identity is verified rather
       than assumed.
    """
    proportion = logistic(net.zeta)
    coupling = sum(
        (net.project(net.base_log_prior - net.lexical_field(y)) for y in UTTERANCES),
        torch.zeros(net.num_basis, dtype=net.dtype),
    )
    degenerate = math.degrees(math.atan2(-float(coupling[0]), float(coupling[1]))) % 180.0

    def spawn(radius, degrees):
        # theta_u is passed explicitly everywhere below, so the probes are built as
        # fixed-theta_u controls, which also keeps a setting on a degenerate ray
        # constructible; theta_u* is read from each probe where it is wanted.
        angle = math.radians(degrees)
        return net.respawn(mu_u=radius * torch.tensor(
            [math.cos(angle), math.sin(angle)], dtype=net.dtype), theta_u=1.0)

    angles = [360.0 * k / sectors for k in range(sectors)]

    # === (3) the exact symmetry, verified over the plane ===
    worst_symmetry = 0.0
    for radius in radii:
        for degrees in angles:
            plus, minus = spawn(radius, degrees), spawn(radius, degrees + 180.0)
            for theta in (0.7, 1.0, 4.0):
                for y in UTTERANCES:
                    worst_symmetry = max(worst_symmetry, float((
                        plus.closed_form_fixed_point(y, theta_u=theta)[0]
                        - minus.closed_form_fixed_point(y, theta_u=-theta)[0]
                    ).abs().max()))

    # === (1) at fixed theta_u the whole plane is common-mode ===
    reference = None
    worst_invariance = 0.0
    for radius in radii:
        for degrees in angles:
            probe = spawn(radius, degrees)
            contrast = (probe.closed_form_fixed_point("all", theta_u=1.0)[0]
                        - probe.closed_form_fixed_point("some", theta_u=1.0)[0])
            if reference is None:
                reference = contrast
            worst_invariance = max(
                worst_invariance, float((contrast - reference).abs().max()))

    # === (2) what does vary: theta_u*, and the contrast it carries ===
    rows = []
    for radius in radii:
        for degrees in angles:
            probe = spawn(radius, degrees)
            inner = float(probe.mu_u @ coupling)
            entry = {"radius": radius, "degrees": degrees, "inner": inner}
            if abs(inner) < 1e-9:
                entry["theta_star"] = float("nan")
                entry["contrast"] = float("nan")
            else:
                star = theta_u_stationary_point(probe)
                entry["theta_star"] = star
                fields = {y: probe.closed_form_fixed_point(y, theta_u=star)[0]
                          for y in UTTERANCES}
                entry["contrast"] = float(
                    probe.squared_norm(fields["all"] - fields["some"])) ** 0.5
                entry["expected_s"] = {
                    y: float((probe.weights * probe.read_out(fields[y]) * proportion).sum())
                    for y in UTTERANCES
                }
            rows.append(entry)

    if verbose:
        print("PART B3. THE mu_u PLANE")
        print()
        print(f"  sum_y c_y = [{coupling[0]:+.4f}, {coupling[1]:+.4f}], so Appendix B's")
        print(f"  requirement <mu_u, sum_y c_y> != 0 fails on the two rays at")
        print(f"  {degenerate:.2f} deg and {degenerate + 180:.2f} deg. Those are excluded, and so is")
        print("  the origin. What is removed is a DIRECTION, not a point.")
        print()
        print(f"  exact symmetry  phi_S*(theta, mu) = phi_S*(-theta, -mu), an identity in theta,")
        print(f"  checked at theta_u in (0.7, 1, 4):")
        print(f"    max deviation over {len(radii)}x{sectors} settings, 3 |theta_u|, 3 utterances "
              f"= {worst_symmetry:.1e}")
        print("    (bit-identical, so the sweep below covers the plane at one sign of")
        print("     theta_u and the other sign is obtained by reflection, not re-run.)")
        print()
        print(f"  common-mode at fixed theta_u = 1 (a control; it holds at any fixed theta_u):")
        print(f"    max deviation of the all-some phi_S contrast over the plane "
              f"= {worst_invariance:.1e}")
        print("    (the six settings of Sec. 3 were a sample of this; the plane confirms it.)")
        print()
        print("  theta_u* over the plane (the quantity that DOES move), by direction:")
        print(f"    {'angle':>8}" + "".join(f"{f'r={r:g}':>12}" for r in radii))
        for degrees in angles:
            cells = []
            for radius in radii:
                entry = next(e for e in rows
                             if e["radius"] == radius and e["degrees"] == degrees)
                value = entry["theta_star"]
                cells.append("  degenerate" if value != value else f"{value:>12.3f}")
            near = "  <-- near a degenerate ray" if min(
                abs(degrees - degenerate), abs(degrees - degenerate - 180)) < 20 else ""
            print(f"    {degrees:>8.0f}" + "".join(cells) + near)
        print()
        finite = [e for e in rows if e["theta_star"] == e["theta_star"]]
        widest = max(finite, key=lambda e: abs(e["theta_star"]))
        narrowest = min(finite, key=lambda e: abs(e["theta_star"]))
        print(f"    |theta_u*| ranges {abs(narrowest['theta_star']):.3f} "
              f"(r={narrowest['radius']:g}, {narrowest['degrees']:.0f} deg) to "
              f"{abs(widest['theta_star']):.3f} "
              f"(r={widest['radius']:g}, {widest['degrees']:.0f} deg), a factor of "
              f"{abs(widest['theta_star']) / abs(narrowest['theta_star']):.0f}.")
        contrasts = [e["contrast"] for e in finite]
        print(f"    the all-some contrast it carries ranges {min(contrasts):.4f} to "
              f"{max(contrasts):.4f}, a spread of {max(contrasts) - min(contrasts):.4f}")
        print(f"    against {worst_invariance:.1e} at fixed theta_u. mu_u reaches the")
        print("    utterances only through the slow parameter, and that is the whole of it.")
        print()
        default = math.degrees(math.atan2(1.0, 1.0))
        gap = min(abs(default - degenerate), abs(default - degenerate - 180.0),
                  abs(default - degenerate + 180.0))
        print(f"  Note theta_u*(angle + 180) = -theta_u*(angle) exactly down the table:")
        print("  that is the symmetry above, read off the sweep rather than assumed.")
        print()
        print(f"  The default mu_u = [1, 1] sits at r = {math.sqrt(2):.3f}, {default:.0f} deg,")
        print(f"  {gap:.2f} deg from the nearer degenerate ray at {degenerate:.2f} deg, comfortably")
        print("  clear of it, but the margin is a property of this ell_0 and this Lambda,")
        print("  since sum_y c_y moves with both.")
        print()

    return rows, worst_symmetry, worst_invariance


def run(network):
    """Run the cell's reports on `network`, printing what the notebook printed."""
    global basis_rows, evaluation_network, mu_invariance, mu_rows, mu_sensitivity
    global plane_invariance, plane_rows, plane_symmetry, scale_references, scale_rows
    global sign_midpoint_error, sign_rows
    evaluation_network = network
    # ============================================================================
    # RUN
    # ============================================================================

    basis_rows = basis_parity_probe(evaluation_network)
    mu_rows, mu_sensitivity, mu_invariance = mu_u_probe(evaluation_network)


    scale_rows, scale_references = mu_u_scale_probe(evaluation_network)
    sign_rows, sign_midpoint_error = mu_u_sign_probe(evaluation_network)


    plane_rows, plane_symmetry, plane_invariance = mu_u_plane_probe(evaluation_network)
