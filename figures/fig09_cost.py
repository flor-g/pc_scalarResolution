"""Fig. 9 (Sec. 4.1.6; Secs. 6.2-6.3): where the criteria first hold, and what learning costs.

Under Beta(64, 1) at Lambda = 512, along the gain ray from 0 to theta_u*:
  * the state-to-error timescale separation that Eq. (3.9) requires, tau_phi / tau_eps
    >= 4 lambda_max(H), with lambda_max from the network's `stiffest_state_rate`;
  * the condition number kappa(H) = theta_u^2 + 2 of Eq. (6.2), for reference;
  * markers where mode position and the mode conjunction first hold, where the mass
    conjunction first holds (Code Cell 2's `criterion_threshold`), where Eq. (20)'s slow
    flow halts under the implemented tolerance (`halt_by_tolerance`), and theta_u*.
The shaded band is where the criteria hold (they hold from onset to theta_u*, Sec. 4.1.6).
"""

import matplotlib.pyplot as plt
import numpy as np

from pcsr.reports.tc4_evaluation import criterion_threshold, demonstration_tolerance, halt_by_tolerance
from pcsr.reports.tc4b_strong_lambda import strong_lambda_priors

import common as C


def sci(x):
    """3 significant figures; powers of ten as LaTeX for large values."""
    if x < 100:
        return f"{x:.3g}"
    if x < 1e4:
        return f"{x:,.0f}".replace(",", "{,}")
    exp = int(np.floor(np.log10(x)))
    return f"{x / 10 ** exp:.2g}\\times10^{{{exp}}}"


def make(args=None):
    C.style()
    prior, overrides = strong_lambda_priors()["delta (all)"]
    net = C.network().respawn(base_prior=prior, **overrides)
    star = abs(net.theta_u)
    sign = np.sign(net.theta_u)
    thetas = np.geomspace(1e-2, star, 400)
    lam_max = np.array([net.stiffest_state_rate(sign * t) for t in thetas])
    separation = 4.0 * lam_max
    kappa = thetas ** 2 + 2.0

    onset_mode = criterion_threshold(net, which="mode conjunction")
    onset_mass = criterion_threshold(net, which="mass conjunction")
    halt = halt_by_tolerance(net, tolerance=demonstration_tolerance(net))

    fig, ax = plt.subplots(figsize=(C.SINGLE * 1.1, 2.5))
    ax.plot(thetas, separation, color="k", lw=1.4,
            label=r"required separation $\tau_\varphi/\tau_\varepsilon \geq 4\lambda_{\max}(H)$")
    ax.plot(thetas, kappa, color="0.55", lw=0.9, ls="--", label=r"$\kappa(H)=\theta_u^2+2$, Eq. (6.2)")
    start = abs(onset_mode["theta_u"]) if onset_mode else None
    if start:
        ax.axvspan(start, star, color="#c9d9ec", alpha=0.5, lw=0, label="criteria hold")
    marks = [
        (abs(onset_mode["theta_u"]) if onset_mode else None, "mode position and\nmode conjunction", "#1f4e8c"),
        (abs(onset_mass["theta_u"]) if onset_mass else None, "mass conjunction", "#6fa0d0"),
        (abs(halt["theta_u"]), f"slow flow halts\n({halt['updates']} updates)", "#2a8a3e"),
        (star, r"$\theta_u^\ast$ (reported)", "#e07b00"),
    ]
    for k, (t, label, col) in enumerate(marks):
        if t is None:
            continue
        y = 4.0 * net.stiffest_state_rate(sign * t)
        ax.plot(t, y, "o", color=col, ms=4.5, zorder=5, ls="",
                label=f"{label.replace(chr(10), ' ')}: $|\\theta_u|={sci(t)}$, sep. $\\approx {sci(y)}$")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel(r"gain $|\theta_u|$ along the ray from 0 to $\theta_u^\ast$")
    ax.set_ylabel("timescale separation (log)")
    ax.legend(frameon=False, fontsize=6, loc="upper left", bbox_to_anchor=(1.02, 1.0),
              title=r"Beta(64, 1), $\Lambda=512$, $n=10$, $Z=6$", title_fontsize=6, alignment="left")
    paths = C.save(fig, "fig09_cost")
    if args is not None and getattr(args, "verbose", False):
        print(f"  fig09 onset mode={onset_mode and onset_mode['theta_u']:.4g} "
              f"(lambda_max {onset_mode and onset_mode['rate']:.3g}), "
              f"onset mass={onset_mass and onset_mass['theta_u']:.4g} "
              f"(lambda_max {onset_mass and onset_mass['rate']:.3g}), "
              f"halt={halt['theta_u']:.5g} after {halt['updates']}, star={net.theta_u:.2f}, "
              f"separation at halt={4 * net.stiffest_state_rate(halt['theta_u']):.4g}, "
              f"at star={4 * net.stiffest_state_rate():.3g}")
    return paths


if __name__ == "__main__":
    import types
    print(make(types.SimpleNamespace(verbose=True)))
