## <a id="ts7" name="ts7"></a>TS7: the $\Lambda\times\alpha$ sweep

*Code: `src/pcsr/reports/ts7_lambda_alpha_sweep.py` · Output: `results/ts7_lambda_alpha_sweep.txt` · Run: `python -m pcsr run ts7`*

TS6 Part B showed that $\mu_u$ and $\ell_0$ move no $\varphi_S$ contrast **at fixed
$\theta_u$**. Neither does so by sitting in $g_S$, which carries neither of them
since $\ell_0$ is in $g_L$ (Eq. 9), but by entering the closed forms only through
utterance-independent terms: $\mu_u$ as the terminating prior in Eq. (16), $\ell_0$ only inside the
combination $\ell_0-\varphi_L$ of Eqs. (15)–(16), and $\varphi_S^\ast$ is affine in each with a
coefficient that does not depend on the utterance. (Through a learned $\theta_u$ they *do* reach
contrasts, since $\theta_u^\ast$ depends on both, and that is the route every cell below takes:
each of the $121$ cells is its own configuration and carries its own $\theta_u^\ast$, which runs
from $-557.67$ to $+12228.42$ across the plane and is negative at three cells only, $(1,2)$, $(1,4)$
and $(2,2)$.) That property is theirs alone:
$\Lambda$, $\theta_L$, $B$, the variances, and the slow parameter $\theta_u$ all touch
utterance-dependent quantities and can move contrasts. This unit takes $\Lambda$, the one that mediates directly between the lexicon and
the world belief, and maps it against the concentration of $\ell_0$, the quantity it competes with in
Eq. (15).

The motivating case is a base world prior certain of the top state, $P_0(s{=}1)=1$. It is
not representable here: $s$ lies in the **open** interval $(0,1)$, $\zeta=\operatorname{logit}(1)$
is off the grid, and $\ell_0=\log p_0$ would be $-\infty$ almost everywhere, which makes the
Gaussian residual $r_S$ infinite. The limit family $\mathrm{Beta}(\alpha,1)$ concentrates at
$s=1$ as $\alpha$ grows and is swept in its place.

---

### <a id="ts7-quantities-swept" name="ts7-quantities-swept"></a>Quantities swept

**Concentration $\alpha$ of the base world prior.** This is the sweep's row coordinate. For $\alpha>0$ the base world prior is
$p_0=\mathrm{Beta}(\alpha,1)$ over the proportion, pushed forward to $\zeta$ by the change of
variables of TS4 Part D. Writing $\beta$ for the second shape parameter of the Beta and
$B(\cdot,\cdot)$ for its normalizing constant, the push-forward of $\mathrm{Beta}(\alpha,\beta)$ to
$\zeta$ is $\alpha\log s+\beta\log(1-s)-\log B(\alpha,\beta)$, which at $\beta=1$, where
$B(\alpha,1)=1/\alpha$, collapses to

$$\ell_0(\zeta)=\alpha\log\varsigma(\zeta)+\log\!\big(1-\varsigma(\zeta)\big)+\log\alpha .
\tag{36}$$

$\alpha=1$ is $\mathrm{Uniform}(0,1)$, the flat base world prior of Part D. As $\alpha$ grows the family
concentrates at $s=1$: its mean is $\alpha/(\alpha+1)$, and its mode *in $\zeta$* sits at the same
place, since $\partial_\zeta\ell_0=0$ gives $\alpha(1-s)=s$. That mode is not the mode in $s$, which
$\mathrm{Beta}(\alpha,1)$ places at the boundary; the Jacobian moves it. $\alpha\to\infty$ is the
limit standing in for the unrepresentable $P_0(s{=}1)=1$.

*Grid caveat.* The concentration a truncated grid can represent is bounded, and the bound bites
gradually rather than at a threshold. On the default grid ($|\zeta|\le6$) the base world prior mass carried by
the top node runs $0.0095$ at $\alpha=64$, $0.0445$ at $\alpha=300$, $0.1512$ at $\alpha=1024$ and
$0.5477$ at $\alpha=4096$; what fails first is not the representation of the base world prior but the model's
ability to tell the utterances apart, since the spread $D$ of Eq. (38) collapses $0.0057\to0.0012\to
0.0003$ over $\alpha=64,256,1024$ at $\Lambda=8$, each at its own $\theta_u^\ast$. $\mathbb E[s]$ tends to about $0.980$ for every utterance rather than to
$\varsigma(6)=0.9975$, since the belief spreads over the top several nodes rather than concentrating
on the last one. The top rows of each map therefore measure the grid as much as the model; widening
the grid moves the ceiling without changing the picture.

**Lexical strength $\Lambda$.** This is the sweep's column coordinate, entering
$\varphi_L=\Lambda\chi_y$ exactly as in Eq. (6). No other quantity is varied: $\mu_u=[1,1]$,
$n=10$ so $\theta_L=\log19=2.9444$ (Eq. 8.5), $m=2$, every $\sigma=1$, and $\theta_u$ learned per
cell. $\mu_u\neq0$ is required by TS3 §3, and at fixed $\theta_u$ it is common-mode across
utterances.

**Under learning $\mu_u$ is nearly inert, and at a fixed $\theta_u$ it is not.** The contrast is
worth stating, because the two readings point in opposite directions. Hold $\theta_u$ at $1$ and a
hundredfold range of $\lvert\mu_u\rvert$, both signs included, moves $\mathbb E[s]$ at
$(\alpha,\Lambda)=(1,8)$ from $0.5774$ to $0.7191$ and $\Delta_{\textit{some}}$ from $+0.0422$ to
$+0.2457$, and at $(16,128)$ it carries $\Delta_{\textit{some}}$ across zero, from $-0.1473$ to
$+0.0029$: that is the failure mode of TS6 Part B §4, a common-mode field moving no
$\varphi_S$ contrast but moving a statistic taken after the softmax. Re-learn $\theta_u^\ast$ for
each setting and the same range leaves $\mathbb E[s]$ within $0.0026$ at $(1,8)$ and $0.0002$ at
$(16,128)$, with $\Delta_{\textit{some}}$ running $+0.0278$ to $+0.0305$ and $-0.2033$ to
$-0.2003$, no sign change anywhere. What absorbs $\mu_u$ is $\theta_u^\ast$ itself, which swings
over four orders of magnitude across the same settings. So the sensitivity the fixed-$\theta_u$
control exhibits is the control's, not the model's, and the maps below, drawn at $\mu_u=[1,1]$, do
not depend on that choice.

### <a id="ts7-statistics" name="ts7-statistics"></a>Statistics

Recalled from TS4: the **leak** is the $q$-mass over the region the observed entry excludes;
$\mathbb E[s]$ is Eq. (25); and $P(R)$, the $q$-mass over a region, is Eq. (27), written $P(R;q)$ below where the read-out it is taken under must be named. The *all-region* is $R=\{\zeta>\theta_L\}$.

Four further statistics appear here. The first is Part C's shift, restated for the maps; the other
three are used only in this unit. Write $q_y$ for the settled read-out under utterance $y$ and
$q_{\mathrm{lit},y}$ for the literal listener of Part C, untempered,
$\varphi_S=\ell_0-\varphi_L$.

We call

$$\Delta_y=P(\text{all-region};q_y)-P(\text{all-region};q_{\mathrm{lit},y})
\tag{37}$$

the **shift** for $y$: how much $q$-mass separates the settled belief from the literal listener
over the region where *all* is true. Two things in the hierarchy produce it, and they come apart
at $\theta_u=0$, where the field is $(\ell_0-\varphi_L)/2$ and $\Delta_y$ is already non-zero by
the tempering alone; the remainder is the utility level. The tempering is the larger of the two in
$60$ of the $121$ cells of this plane, and they carry opposite signs often enough that
$\Delta_{\textit{some}}$ and the utility level's own contribution disagree in sign in $53$ of the
$121$ cells. So $\Delta_y$ is the pragmatic-literal gap and not a measure of the utility level;
Eq. (39) below is the statistic that isolates the latter. Part C's mass shift criterion is
$\Delta_{\textit{some}}<0$. The baseline is the one Part D tabulates, so a cell of this plane and
a row of that table are the same measurement; the delta-like row of TS5, $\alpha=64$ and
$\Lambda=512$, is such a cell and reads $-0.5217$ in both places. Part C's mass position criterion,
$P(\text{all-region};q_y)<\tfrac12$, is not a difference and so is not mapped; it is reported at
the end of this unit.

We call

$$D=\max_y\mathbb E[s\mid y]-\min_y\mathbb E[s\mid y]
\tag{38}$$

the **spread**: how far apart the three utterances' expected proportions lie. $D\to0$ says the model
has stopped distinguishing them, whatever it believes.

We call

$$\Delta_{\textit{some}}-\Delta_{\textit{no}}
\tag{39}$$

the **differential**. The tempering enters $\Delta_y$ at nearly the same size for every utterance,
so subtracting the *no* shift removes most of it and leaves the utterance-specific part: between
*some* and *no* the tempering differs by a median $0.0007$ and at most $0.0988$, against a median
$0.0405$ and a maximum $1.1884$ for the utility level. The differential's sign accordingly agrees
with the utility level's own in $104$ of the $121$ cells, where $\Delta_{\textit{some}}$ agrees in
$84$, and it is the differential that reports what $\theta_u$ does. It remains a **control** on
$\Delta_{\textit{some}}$ and not a second criterion, since the mass shift criterion is stated on the raw
shift. On this plane it discriminates in one region and not elsewhere: over most of the
plane $\Delta_{\textit{no}}$ is small and the differential simply *is* the raw shift, but on the
override diagonal $\Delta_{\textit{no}}$ reaches $1.0000$, the entry for *no* having been beaten outright by $\ell_0$, and there the two statistics say different things. Both are mapped, and both readings are
reported below.

We call

$$\Lambda_{\mathrm{crit}}(\alpha,\theta_L)=\inf\{\Lambda>0:\ \text{leak}(\textit{no};\Lambda,\alpha,\theta_L)<\tfrac12\}
\tag{40}$$

the **override threshold**, the least lexical strength at which the entry for *no* still holds against $\ell_0$. It is located by geometric bisection, and it is the diagonal the maps show. On the
truth region the settled log-density is $\ell_0/2$ and on the excluded region $(\ell_0-\Lambda)/2$
(Eq. 15), so the entry survives only while $\Lambda$ exceeds the gap in $\ell_0$ between the two. For
Eq. (36) that gap is dominated by $-\alpha\log s$ at the truth region's best point
$s=\varsigma(-\theta_L)$, predicting

$$\Lambda_{\mathrm{crit}}\;\approx\;\lvert\log\varsigma(-\theta_L)\rvert\,\alpha ,
\tag{41}$$

This is linear in $\alpha$, with a slope fixed by the endpoint threshold alone. Since $\theta_L=\log(2n-1)$ is
itself derived from the predicate's granularity (Eq. 8.5), $\lvert\log\varsigma(-\theta_L)\rvert=\log 2n$
and the law reads $\Lambda_{\mathrm{crit}}\approx\alpha\log 2n$: the lexicon must be stronger, by a
logarithm of the set size, to hold against a confident base world prior over a finer predicate.

Eq. (41) is derived with the utility level severed, and there it holds: at $\alpha=1024$ the measured
slope is $1.3675$, $2.1572$, $3.0435$ against predictions of $1.3133$, $2.1269$, $3.0486$ for $\theta_L=1,2,3$, giving ratios $1.041$, $1.014$ and $0.998$. So the diagonal is the gap in $\ell_0$ and nothing else.

**Restoring the utility level raises the threshold.** The measured slopes at the $\theta_u=1$
control are $1.6122$, $2.4839$, $3.5480$, so the lexicon needs $15$–$18\%$ *more* strength to hold.
The model's own column re-learns $\theta_u^\ast$ at every $\Lambda$ the bisection visits, since each
is a configuration of its own, and there the slopes are $1.9890$, $2.9334$, $4.3102$: $36$–$45\%$
more. The $\theta_u^\ast$ found at the threshold itself is large, $13378$ to $14937$ across the
three boundaries, which is why the learned column sits at the saturation value the control only
approaches. The utility level reinforces $\ell_0$ against the entry, and learning it reinforces it
further.

Which mechanism does that matters, because the same one runs through TS4 Part C. It is not
$\varphi_u$ regressing toward $\mu_u$: holding $\theta_u=1$ and moving
$\mu_u$ over a hundredfold range in magnitude and both signs changes the slope by under $0.1\%$,
and with $\theta_u^\ast$ re-learned for each of those $\mu_u$ the slope is $1.9890$ in every case,
identical to four decimals. The effect is identical at $\theta_u$ and $-\theta_u$ ($1.6122$ against
$1.6114$) and saturates at $+45.4\%$ as $\lvert\theta_u\rvert$ grows, which is where the learned
column already sits. Those are the signatures of the $\theta_u^{2}$ term.
What is happening is the amplification Part C measures: raising
$\lvert\theta_u\rvert$ doubles the $\operatorname{span}B$ component of $\ell_0-\varphi_L$, and under
$\mathrm{Beta}(\alpha,1)$ that component is dominated by the tilt of $\ell_0$, so amplifying it pushes $\ell_0$ harder against the entry. Both claims are checked in the report rather than asserted.

---

**What the sweep is for.** $\Lambda$ and $\ell_0$ are both additive in the same log-density
(Eq. 15), so they compete directly, and a sufficiently confident base world prior overrides the lexical
entry outright, so that the model, told *no*, comes to believe $s\approx1$ with certainty. This is the
cost of the soft mask: a hard mask makes semantics inviolable by construction, and
finite $\Lambda$ buys differentiability and the $\Lambda\to\infty$ limit in exchange for making
the lexicon **defeasible**.

**Method.** With $\varphi_L$ clamped the model is linear-Gaussian and Eqs. (15)–(16) are exact
(Sec. 8.6), so the plane is evaluated in closed form, one small linear solve per cell rather
than thousands of Euler steps. The shortcut is verified rather than assumed, but the verification is
narrow, and the reason is the timescale commitment: at each cell's own $\theta_u^\ast$ only $2$ of
the $121$ cells keep $\lambda_{\max}(H)$ within what the evaluation can integrate, and both of them
are re-run through the full `infer` dynamics, agreeing with the closed form to $1.48\times10^{-9}$, which is the tolerance those runs stop at
rather than a limit of the closed form: a tolerance keyed to $\lambda_{\max}(H)$, so it is a
property of the cells being integrated and not a constant (I3). The cells where both mass criteria are met are not among them at $\theta_u^\ast$;
they are all integrable at the much smaller $\theta_u$ the conjunction itself needs, which the last
section of this unit reports.

**Reading the maps.** Rows are $\alpha$ (upward), columns are $\Lambda$ (rightward), both on
powers of two. Leak and $\mathbb E[s]$ are magnitudes on a fixed $0$–$1$ scale and take single-hue
sequential ramps; the shift is signed with a meaningful zero and takes a diverging pair with
limits symmetric about it, so that the neutral midpoint reads as "no difference from the literal
listener".

The third figure's last panel maps the differential (39). Under Part C's mass shift criterion
an implicature appears as $q$-mass moved *away* from the *all* region **for *some* specifically**, and
the differential is the control on that "specifically". It is a control and not a proof: the common
component need not be identical across utterances, and the criterion it serves is a stipulation of
Part C rather than a result.

**Across the plane the differential is negative almost everywhere.** $94$ of the $121$ cells are
negative; $72$ fall below $-10^{-3}$ and
$62$ below $-10^{-2}$; the most negative is $-1.2470$ (at $\alpha=64$, $\Lambda=256$) against a
maximum of $+0.0656$ (at $\alpha=1$, $\Lambda=64$). The raw *some* shift is negative in $74$ cells
and reaches $-0.9466$. A further $10$ cells, the whole $\alpha=1024$ row, are zero to roundoff and
are counted separately: there $\ell_0$ has overridden every entry, so the shifts are differences of
equal numbers of order $10^{-16}$, and reading their signs would be reading roundoff. The
differential is not flat against zero, and Part C's mass shift criterion is met over most of the plane.

The geography is orderly, and it is what makes the numbers readable.

- **The $17$ positive cells all sit at $\alpha\le4$**, under diffuse base world priors at or near uniform.
  This is the region Part D samples with its *flat* and $\mathrm{Beta}(3,1)$ rows.
  $\Delta_{\textit{some}}$ is positive over a wider region still, $37$ cells reaching $\alpha=64$,
  and there it is the tempering that carries it: little base world prior mass sits on the *all* region for
  the utility level to move either way, so the flattening dominates the difference.

- **The $32$ cells with $\lvert\text{differential}\rvert<10^{-3}$ are mostly override cells**: $30$
  of them have $\Lambda\le\alpha$, where Eq. (41) says $\ell_0$ has already beaten the entry and
  every utterance settles on the same belief. Flatness there is saturation, not the absence of an
  effect, which is the same point TS5 makes for its rows: the headroom has to be read
  before the number.

- **The effect is largest in the band $16\le\alpha\le128$ with $\Lambda$ several times $\alpha$**:
  the base world prior sharp enough to concentrate on the *all* region, the lexicon strong enough to hold
  against it. TS5's delta-like configuration, $\alpha=64$ and $\Lambda=512$, is a cell of this
  plane and sits in that band, reading $\Delta_{\textit{some}}=-0.5217$ with
  $\Delta_{\textit{no}}=0.0000$, so there the differential and the raw shift coincide to four
  decimals and the two statistics agree. That $-0.5217$ is also the number TS5's table carries,
  which is the check that the two cells measure one quantity.

So Part C's mass shift criterion is met over most of this plane on either statistic, and the choice
between the two is not load-bearing.

One region does separate them, and it is the one the leak map already marks. On the diagonal where
$\Lambda$ is about four times $\alpha$ $\ell_0$ overrides the entry for *no* outright, and the
shift for *no* runs to $+1.0000$ there: the belief given *no* has been carried into the all-region
entire. Along that diagonal it reads $+0.8348$ at $(32,128)$, $+0.9996$ at $(64,256)$ and exactly
$+1.0000$ at $(128,512)$, $(256,1024)$ and $(512,2048)$, and the third figure shows it as the bright
diagonal in the *no* panel. Subtracting a shift of $+1$ from
the *some* shift makes the differential large and negative for a reason that has nothing to do with
*some*, so the raw shift is the statistic to read there. The leak map gives the same boundary from
the other side: the least $\Lambda$ at which the entry for *no* still holds is $4$, $8$, $16$, $32$,
$64$, $256$, $512$, $1024$ and $2048$ as $\alpha$ runs $1$ to $256$, and past $\alpha=512$ no
$\Lambda$ on this grid holds it.

---

### <a id="ts7-conjunction" name="ts7-conjunction"></a>Where both of Part C's mass criteria hold

The mass position criterion, $q_H(\text{all}\mid\textit{some})<\tfrac12$, is a statement about the
settled belief rather than about a difference, so it does not appear in the maps. Measured across
the same plane it holds in $59$ of the $121$ cells, and **both mass criteria hold together in $33$** (at $K=101$; TS8 prints the plane at other
node counts).

The two run against each other in $\alpha$, which is what makes the region a band. Each criterion
holds above a floor in $\Lambda$ and keeps holding above it. The mass shift criterion's floor **falls**
as the base world prior sharpens, from $\Lambda\ge512$ at $\alpha=1$ to $\Lambda\ge64$ at $\alpha=8$,
$\Lambda\ge16$ at $\alpha=64$ and $\Lambda\ge2$ from $\alpha=128$ to $\alpha=512$: the more base world prior
mass sits on the *all* region, the less lexical strength the utility level needs in order to take
some of it away. (At $\alpha=1024$ the floor reads $2048$, which is the saturated row again: only
the last column resolves above roundoff there.) The mass position criterion's floor **rises**, from
$\Lambda\ge2$ up to $\alpha=8$ to $\Lambda\ge64$ at $\alpha=16$, $\Lambda\ge256$ at
$\alpha=32$, $\Lambda\ge512$ at $\alpha=64$ and $\Lambda\ge1024$ at $\alpha=128$, and past
$\alpha=256$ it is not reachable on this grid at all: the sharper the base world prior, the more strength the
entry needs before what is left below the *all* boundary is a majority. Both hold where the higher
floor is still on the plane, a band running from $(\alpha,\Lambda)=(1,512)$ to $(128,2048)$.

**Part D's four rows sit outside that band, and at $\Lambda=512$ TS5's flat and
delta-like rows sit inside it.** Part D holds $\Lambda=8$, which clears the mass position criterion's
floor of $2$ at $\alpha\le8$ but the mass shift criterion's floor only at $\alpha\ge128$; the flat base world prior,
$\mathrm{Beta}(1,1)$, is the cell $(1,8)$ and meets the mass position criterion alone. At $\Lambda=512$
the flat base world prior meets the mass shift criterion's floor of $512$ and clears the mass position criterion's, which puts it at
the band's corner, and the delta-like base world prior clears the mass shift criterion's floor of $16$ and meets
the mass position criterion's of $512$. $\mathrm{Beta}(3,1)$ belongs to the family but falls between the plane's
$\alpha=2$ and $\alpha=4$, and the Gaussian and $\mathrm{Beta}(1,3)$ base world priors are not members of it.
Holding the delta-like base world prior and raising $\Lambda$ further deepens both: $q_H$ falls from $0.4351$ at $\Lambda=512$ to $0.1352$
at $1024$ and $0.0102$ at $2048$, with the shift deepening from $-0.5217$ to $-0.8217$ and
$-0.9466$, and $\theta_u^\ast$ rising from $1407.77$ to $5531.15$ along the way. The delta-like
row is at the band's lower edge in $\Lambda$, not outside it.

**What the conjunction costs, where it holds.** The band is reported in closed form, since at their
own $\theta_u^\ast$ these cells carry $\lambda_{\max}(H)$ between $3.5\times10^{4}$ and
$3.6\times10^{7}$. That is the cost of $\theta_u^\ast$ and not of the conjunction, and the two are
measured apart here: the least $\lvert\theta_u\rvert$ at which both mass criteria hold runs from
$0.100$ to $4.250$ over the $33$ cells, with $\lambda_{\max}(H)$ between $2.0$ and $20.1$ there, so
**every cell of the band is integrable at the $\theta_u$ its conjunction needs**, and the conjunction,
once met, holds from that $\theta_u$ all the way to $\theta_u^\ast$ in all $33$. Eq. (20) started
from $\theta_u(0)=0$ passes the threshold within one or two updates. TS5's report runs three rows of
this kind end to end, two of them cells of the band, without the closed form at any step (
TS4, *Integration cost and conditioning*).

**The same plane under the delta read-out.** The report also reads the mode shift and mode position
criteria of TS4 Part D off every cell. The mode position criterion holds in the same $59$
cells as the mass position criterion. The mode shift criterion holds in $67$ cells against the mass shift
criterion's $74$, and the two disagree in $35$: the mass shift criterion alone is met in $21$, all at
$\alpha\le16$, and the mode shift criterion alone in $14$, which are ten cells of the saturated
$\alpha=1024$ row and $(32,16)$, $(64,2)$, $(64,4)$ and $(64,8)$. Both mode criteria hold together in
$13$ cells at $K=101$, every one of them inside the band of $33$, so the two conjunctions part in $20$ cells,
all of them met under q alone.

Under the delta read-out the band keeps its right arm and loses its left. The mode position
criterion's floor is the mass position criterion's at every $\alpha$. The mode shift criterion is never
met at $\alpha\le8$; from $\alpha=16$ its floor is $256$, then $16$ at $\alpha=32$, then $2$ from
$\alpha=64$ on. The floor of both mode criteria is therefore absent at $\alpha\le8$ and reads $256$,
$256$, $512$ and $1024$ at $\alpha=16$, $32$, $64$ and $128$, against the mass conjunction's $64$,
$256$, $512$ and $1024$. The right arm, set by the position criteria, is shared from $\alpha=32$; the
left arm, where the mass shift criterion's floor falls as the base world prior sharpens, exists only under q.
TSA §8 measures what the mode does there. Every cell where the mode moves up has the tempered
control's mode at $s\le0.9405$, and every cell where it moves down has it at $s\ge0.9405$; at
$\alpha=1$, $2$, $4$ and $8$ the mode of $\ell_0$, which is also the tempered control's, sits at
$s=0.5000$, $0.6726$, $0.8085$ and $0.8849$.

<a id="ts7-code" name="ts7-code"></a>

**Code.** [`src/pcsr/reports/ts7_lambda_alpha_sweep.py`](../src/pcsr/reports/ts7_lambda_alpha_sweep.py) prints what this unit quotes, to [`results/ts7_lambda_alpha_sweep.txt`](../results/ts7_lambda_alpha_sweep.txt). With `--plots` (`make results`), it also draws the three figures below, to `figures/diagnostics/`.

<img src="../figures/diagnostics/ts7_lambda_alpha_sweep_plot1.png" alt="ts7_lambda_alpha_sweep, figure 1" width="100%">

<img src="../figures/diagnostics/ts7_lambda_alpha_sweep_plot2.png" alt="ts7_lambda_alpha_sweep, figure 2" width="100%">

<img src="../figures/diagnostics/ts7_lambda_alpha_sweep_plot3.png" alt="ts7_lambda_alpha_sweep, figure 3" width="100%">
