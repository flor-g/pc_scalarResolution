## <a id="ts4" name="ts4"></a>TS4: evaluation

*Code: `src/pcsr/reports/ts4_evaluation.py` · Output: `results/ts4_evaluation.txt` · Run: `python -m pcsr run ts4`*

The evaluation has four parts.

### <a id="ts4-parta" name="ts4-parta"></a>Part A
**A** tests every testable claim of the preceding specification: the closed
forms of Eqs. (15)-(16), the fixed-point identities of Eq. (17), monotonicity of $F$
(Sec. 8.2), negative definiteness of the Hessian (Eq. 21) across $\theta_u$, the independence
of the relaxation rate from $\varphi_L$ (Sec. 8.1(iii)), agreement of the analytic messages
with finite differences (Sec. 7), stability of the belief under grid refinement (Sec. 1), and
compatibility with a smooth lexical field (Sec. 9.2). Three of the fourteen concern the learned
parameter: that $\theta_u^\ast$ of Eq. (9.2) agrees with an independent bisection on the reduced
gradient (relative gap below $10^{-12}$), that $\tilde{F}$ has an interior maximum there
rather than an asymptote (margin $+0.2398$), and that Eq. (20) ascends toward it from
$\theta_u(0)=0$, which is the flow as Sec. 8.5 describes it and not a check that it arrives.

The relaxation rate is compared **per unit time**, as a least-squares slope of
$\log\lVert\varphi_S-\varphi_S^\ast\rVert$ over a window selected by value rather than by step
index ($1.0002312$, $1.0002304$, $1.0002312$ for the three utterances, relative spread
$7.8\times10^{-7}$). A per-step contraction factor would not test Sec. 8.1(iii) at all under the
timescale commitment: $\mathrm dt$ is re-derived from $\theta_u$ at every configuration, so per-step
factors differ between runs that relax at identical rates, and at the $\mathrm dt$ the commitment
forces they sit within roundoff of $1$.

Two of them are tested in ways that need comment. **Grid refinement** is a claim about *convergence* in $K$,
so it is tested on the tail of the sequence, $\lvert\mathbb E[s]_{801}-\mathbb E[s]_{401}\rvert$,
rather than on the gap between two coarse grids. The distinction matters here because the rate is
set by something Sec. 1 does not mention: $\chi_y$ is a step, and trapezoidal quadrature on a
discontinuous integrand converges at $O(h)$ with the step's position jittering against the nodes as
$K$ changes, which is §9.2 caveat 1 arriving as a measurement. The tail is
$1.7\times10^{-3}$ under the hard $\chi_y$ and $3.3\times10^{-6}$ under the smooth one, against a
coarse $51$–$401$ spread of $1.1\times10^{-2}$; the report prints all three, and the smooth mask is
the control that identifies which of them is the model and which is the quadrature.

**Everything in this unit is reported at the learned $\theta_u^\ast$**, which under the default
Gaussian base world prior is $-28.4375$: negative, and nowhere near the $1$ a constructor default would supply. Every
network an evaluation respawns re-learns its own (commitment 6), so the value differs from row to row
and each table says which it carries. Where a $\theta_u$ is held fixed instead, the table says so and
the reason is stated with it; `theta_u_dependence` is the case in point, recomputing every headline
quantity at the $\theta_u=0$ control, at $\pm1$ and at $\theta_u^\ast$ so that the dependence on
$\theta_u$, and on its sign, is visible rather than assumed. Two things it shows are worth carrying:
the *all*$-$*some* $\varphi_S$ contrast *grows* with $\lvert\theta_u\rvert$
($9.6995\to10.9524\to13.9124$), so unlike $\mu_u$ and $\ell_0$ the utility level does move contrasts;
and the difference between $\theta_u$ and $-\theta_u$ is largest near $\lvert\theta_u\rvert=1$
($0.0483$ in $\mathbb E[s]$, $0.0902$ in $P(\text{all-region})$) and decays to $0.0041$ and $0.0083$
at $\lvert\theta_u^\ast\rvert$, because only the $\mu_u$-carried linear term changes sign while the
$\theta_u^2$ term does not. The sign of $\theta_u$ therefore matters least where the model actually
sits.

### <a id="ts4-partb" name="ts4-partb"></a>Part B
**B** runs the network and sweeps $\Lambda$, confirming that a hard lexical constraint is
recovered as the $\Lambda\to\infty$ limit. Each $\Lambda$ is a configuration of its own and carries
its own $\theta_u^\ast$, which runs $-18.730$, $-19.192$, $-20.897$, $-28.437$, $-76.638$,
$+1535.417$, $+342.254$ over $\Lambda=1\dots64$: the sweep is not a curve at fixed $\theta_u$, and
the sign turns over between $\Lambda=16$ and $\Lambda=32$. The leak falls monotonically to
$5.03\times10^{-20}$ at $\Lambda=64$ regardless, which is the limit the part is testing. From
$\Lambda=32$ upward $\lambda_{\max}(H)$ is far past what the timescale commitment lets the
evaluation integrate, so the sweep is read from the closed form of Eqs. (15)–(16), exact by §8.6.

### <a id="ts4-partc" name="ts4-partc"></a>Part C
**C** asks whether the network produces a scalar implicature. The question needs an operational
form, and Part C states two criteria for it rather than deriving one. Three quantities have to be
named first, because the criteria are relations between them.

**The pragmatic listener and the literal baseline.** Write $q_y$ for the settled read-out under
utterance $y$, the pragmatic listener, written $q_H$ where the contrast needs a name. The baseline
it is measured against, and the dashed line in every panel of Part D and TS5, is
$q_{\mathrm{lit}}$, the
**untempered literal listener**: the belief $\varphi_S=\ell_0-\varphi_L$ that the base world prior
and the lexical entry fix between them, whose read-out is $p_0e^{-\Lambda\chi_y}$ normalized, the
base world prior restricted by the entry and nothing else. It is a fixed point of this network and not a
construction from outside it, being what Eq. (15) returns as $\sigma_S\to\infty$, where the
situation level keeps no prior of its own and the lexical channel alone fixes the belief. Reading
implicature strength off the gap between a literal and a pragmatic listener follows the practice of
the probabilistic accounts (Goodman & Frank, 2016, pp. 819–820).

**The $\theta_u$ control is a third quantity, not the baseline.** Eq. (15) at $\theta_u=0$ leaves
$\varphi_S^\ast=(\ell_0-\varphi_L)/2$, which is $q_{\mathrm{lit}}$ tempered by one half, the
halving surviving into the belief because the read-out of Eq. (12) is exponential. The two differ
by that temperature and by nothing else. $q_{\mathrm{lit}}$ is the baseline because it is the
literal listener the mass shift criterion names; the control is kept in view because it holds the temperature
fixed, so what separates it from $q_y$ is the utility level alone. The shift against
$q_{\mathrm{lit}}$ therefore carries both the tempering and the utility level, and Part D reports
the two masses side by side, and the shift split into the two parts, so that they can be read off.

The control is also **where learning starts**: Eq. (20) is integrated from $\theta_u(0)=0$, so the
model begins at the tempered control and moves away from it as $\theta_u$ rises (TS3, under
Eq. 20). That makes the tempering the shift's starting value rather than a fixed offset carried
throughout: under the default Gaussian base world prior the shift for *some* is $+0.0175$ at $\theta_u=0$ and $+0.0008$
at $\theta_u^\ast$. It does not make the control the baseline, and it does not make it
$q_{\mathrm{lit}}$: the literal listener needs $\sigma_S\to\infty$ as well, and no run of this model
is ever at it.

**The all-region is the continuous form of the top state.** $\theta_L$ is fixed by
$\varsigma(-\theta_L)=1/2n$ at $n=10$ (Eq. 8.5), so the region $\zeta\ge\theta_L$ is $s\ge0.95$, which on
a ten-atom scale contains the atom $s=1$ and no other. $P(\text{all-region})$ of Eq. (27) is
accordingly what $q(s{=}10)$ names on a discrete scale. The region has two ends and only the near
one is semantic: $\theta_L$ fixes it, while the far one is the grid's truncation, so the cell's
extent is $Z-\theta_L$ and $n$ and the half-width bear on it between them. The truncation reaches
further than the cell's extent, because $B$ is orthonormalized on the grid, so $\varphi_S^\ast$
itself is shaped by it (TS3 §1). The threshold of Eq.
(8.5) also makes the
all-region TS8's Voronoi **cell of *all***, the proportions closer to $s=1$ than to any
other count, so the two names carry one region: *all-region* is written where a $q$-mass is taken
over it, *cell of all* where a mode is placed against it.

**The criteria.** Two criteria are stated on the all-region mass under *some*. The **shift
criterion**, $q_H(\text{all}\mid\textit{some})<q_{\mathrm{lit}}(\text{all}\mid\textit{some})$, is
met when the hierarchy lowers the mass the entry and the base world prior already assign. The **position
criterion**, $q_H(\text{all}\mid\textit{some})<\tfrac12$, is met when the states other than *all*
together hold the majority. The position criterion can be met on literal conditioning by itself,
since the non-all states stand together against the single all state; the shift criterion can be
met while *all* remains the most probable single outcome. The reader, in accordance with their own judgement, may take satisfaction of the disjunction, the conjunction, either one of the two alone, or even neither criteria as scalar implicature. This supplement takes no position on how the criteria should be interpreted. Writing
$\Delta_{\textit{some}}=P(\text{all-region};q_{\textit{some}})-P(\text{all-region};q_{\mathrm{lit},\textit{some}})$
for the **shift**, the shift criterion is $\Delta_{\textit{some}}<0$. Both criteria are stipulations
about how such an effect could show up *in this model*, not a definition of scalar implicature, and
everything reported below is relative to them. Both are stated on the read-out $q$ of Eq. (12),
which is kept for comparison with the probabilistic accounts, and are called the **mass shift
criterion** and the **mass position criterion** where the read-out needs naming; the posterior of the
construction itself, the delta at the settled state, is reported beside them in Part D and
TS5, with a mode shift and a mode position criterion of its own. The two pairs are not assumed to agree, and they do not always: over the
plane of TS7 the two position criteria agree in all $121$ cells and the two shift criteria
disagree in $35$. Eq. (37) is this shift, written out where TS7 maps it.

**Under the default Gaussian base world prior the mass shift criterion is not met.** There
$\Delta_{\textit{some}}=+0.0008$ at the learned $\theta_u^\ast=-28.4375$: the settled belief holds
more all-region mass than the literal listener, so the mass shift criterion fails while the mass position
criterion holds comfortably ($q_H=0.0025$). The utility level's own contribution there is negative, $-0.0167$; what
carries the shift positive is the tempering, $+0.0175$, which is the shift's value at the
$\theta_u=0$ start. Ascending $F$ in $\theta_u$ therefore moves the shift *toward* the
mass shift criterion without meeting it: $+0.0175$ at the start, $+0.0009$ with the learning probe run on
past its halt to $60$ updates ($\theta_u=-7.567$, gradient $-0.627$ and still ascending), $+0.0008$ at
$\theta_u^\ast$, which the closed form supplies rather than the flow. **Across Part D's four base world priors,
all at $\Lambda=8$, the conjunction holds under none**: the mass position criterion holds under each and
the mass shift criterion under none. **With every base world prior at $\Lambda=512$ (TS5), it holds under three**:
the flat base world prior ($\Delta_{\textit{some}}=-0.0146$, $q_H=0.0357$), $\mathrm{Beta}(3,1)$ ($-0.0955$,
$0.0413$), and the delta-like base world prior concentrated on the all-region, a $\mathrm{Beta}(64,1)$
approaching a point mass at $s=1$, which needs that $\Lambda$
($-0.5217$, $0.4351$). The conjunction does not need those base world priors' whole $\theta_u^\ast$: it turns
on at $\lvert\theta_u\rvert=3.078$, $1.021$ and $2.126$ respectively and holds from there to
$\theta_u^\ast$, which is why the conjunction can be shown in the dynamics and not only in the closed
form (*Integration cost and conditioning* below). Under the delta-like base world prior the mode position
criterion and the mode conjunction of Part D turn on a little earlier, both at
$\lvert\theta_u\rvert=2.024$, and also hold from there to $\theta_u^\ast$; under Part D's four base world priors
at $\Lambda=8$ the mode position criterion already holds at $\theta_u=0$ and the mode conjunction
at no $\theta_u$ (the reports of TS4 and TS5 print both). TS7 sweeps the $\mathrm{Beta}(\alpha,1)$
family, which contains the flat and delta-like base world priors, against $\Lambda$ and finds a band of $33$
cells where both hold at once (at $K=101$; TS8 prints the plane at other node counts); the flat and delta-like rows of TS5 are two of them.

*Nor is the mass shift criterion, where it is met, specific to* some. Under the Gaussian base world prior at
$\Lambda=8$ it is met by *all* ($-0.4557$) and by neither *no* ($+0.0003$) nor *some*. The entry
for *all* does not hold there: $0.6260$ of the settled belief given *all* lies in the region that
entry excludes. At $\Lambda=512$, where every entry holds, *no* and *all* are saturated under all
five base world priors, holding $0.0000$ and $1.0000$ of the all-region at baseline, so their zero shifts are
saturation and not restraint; only *some* had room to move, and it moved under three of the five.
Whether the result for *all* at $\Lambda=8$ should be read together with that leak is a fact we
note, and our position on it is reserved.

Two things have to be stated about the rows where the mass shift criterion is met, because they are
commitments anyone reading that outcome as scalar implicature thereby takes on.

*Firstly, the shift is relative to $\ell_0$ and to the strength of the entry together.* At
Part D's $\Lambda=8$ the shift keeps one sign across the four base world priors and varies a hundredfold in
size, from $+0.0004$ to $+0.0421$. At $\Lambda=512$ its sign follows $\ell_0$: it is negative under
the three base world priors that put the most mass on the all-region, $0.0479$, $0.1367$ and $0.9568$ of it,
deepening with that mass from $-0.0146$ through $-0.0955$ to $-0.5217$, and positive under the two
that put the least, $+0.0071$ at $0.0016$ and $+0.0089$ at $0.0001$. Raising $\Lambda$, each
configuration at its own $\theta_u^\ast$, is what carries the flat and $\mathrm{Beta}(3,1)$ base world priors
across zero, from $+0.0295$ and $+0.0421$; it carries the Gaussian base world prior further from meeting the mass shift criterion,
from $+0.0008$ to $+0.0071$ at a learned $\theta_u^\ast=+1580.81$. So the effect is a property of
the entry for *some* at a given strength against a particular world belief, and among the five
base world priors, at a strength where every entry holds, it appears exactly where $\ell_0$ most favours
*all*. A reader who wants the shift to follow from the lexical scale alone cannot have
it here.

*Secondly, the mechanism is non-discriminative towards all utterances in the inventory.* Differencing the closed form
of Eq. (16) against its own $\theta_u=0$ case, which is the control defined above and not the
baseline, gives

$$\varphi_S^\ast(\theta_u)-\varphi_S^\ast(0)=\tfrac{\theta_u}{2}\,B\varphi_u^\ast(\theta_u),
\tag{23}$$

The identity is exact to within $10^{-14}$ at the default base world prior's $\theta_u^\ast$, and growing $\lvert\theta_u\rvert$ drives

$$\varphi_S^\ast\;\longrightarrow\;\tfrac12\big(I+BB^{\mathsf T}W\big)(\ell_0-\varphi_L),
\tag{24}$$

which is the $\theta_u=0$ field with its component in $\operatorname{span}B$ **doubled** and its
orthogonal complement left alone. The limit is not a loose bound: it predicts
$\Delta_{\textit{some}}=-0.5217$ under the delta-like base world prior and that base world prior's own
$\theta_u^\ast=+1407.77$ delivers $-0.5217$,
and $\Delta_{\textit{some}}<0$ holds there at every $\theta_u\neq0$ of either sign that TS5's report sweeps,
from $10^{-8}$ to $10^{7}$ in magnitude: it tends to the tempering, $-0.0586$, as $\theta_u\to0$, and to the
limit as $\lvert\theta_u\rvert$ grows, overshooting it slightly on the negative side ($-0.5219$ at $\theta_u=-100$). So the whole of the effect is an amplification of the utterance's own projection onto a
two-dimensional utility basis. Under the delta-like base world prior those projections, $c_y=B^{\mathsf T}W(\ell_0-\varphi_L)$ in the notation
TS9 carries, are $c_{\textit{some}}=[+961.66,-529.77]$ and $c_{\textit{all}}=[+961.66,+208.51]$.
The two columns of $B$ at $m=2$ (TS3 §3, item 3) are an odd and an even profile in $\zeta$, so the two entries
are identical in the odd (tilt) coordinate and differ only in the even (width) one, which is the only
coordinate in which they differ at all and the entire source of the *some*/*all* asymmetry above. Doubling a negative width
coordinate lowers both tails, the all-region among them.

*What the mechanism is not.* Three properties about the architecture hold regardless of the sign of $\theta_u$.
$\varphi_L$ is a function of the observed utterance alone (Eqs. 5–6); $g_S$ reaches the world belief
only through $\varphi_u$, which is driven by $\varepsilon_S$, which is driven by $\varphi_L$
(Eqs. 10–11, 19); and no term in Eq. (13) involves any utterance other than the observed one. Nothing
in the chain of prediction represents that *all* was available and not chosen, and no quantity is compared against
an alternative at any point in an inference pass. Where the mass shift criterion is met it is therefore met *without* a
within-trial alternatives computation, by amplification of a single entry's own projection. (These three facts settle the *absence* of an alternatives computation and nothing
more: they are indifferent to the sign of the shift, and they do not say what the shift is made of.
That it is amplification of a low-rank component, and not shrinkage toward $g_S$, is the separate
measurement above.)

*Note that the above does not suggest the model predicts that alternative competition does not contribute to scalar implicature.* A phenomenon that holds under
one name (i.e. scalar implicature) is not thereby the consequence of one mechanism. The result here does not show that explicit within-trial competition among
alternatives is absent from human scalar implicature, and nothing in this implementation
could show that: the model has no such competition to begin with. What the implementation does establish
is narrower, and is about the mass shift criterion alone: **the movement of $q$-mass out of the
all-region need not be the consequence of within-trial alternative inference**, since an
architecture containing none produces it. At $\Lambda=512$ it produces it under the delta-like
base world prior, which gives the *all* reading the most support and is where standard RSA has the most to
overcome, and under the flat and $\mathrm{Beta}(3,1)$ base world priors; at Part D's $\Lambda=8$ it produces it
under none of the four. The mass position criterion is met alongside it in all three, $q_H$ holding
$0.0357$, $0.0413$ and $0.4351$ of the all-region against the half the criterion allows, and in all
three both criteria are also met off an integrated fixed point. Over the $121$ cells TS7
sweeps, the conjunction holds at $33$, a band that contains the flat and delta-like rows. So the
conjunction is reached in this architecture without explicit competition among alternatives, under three of five
base world priors at a lexical strength where every entry holds and over a band of the plane, and not under
Part D's four base world priors at $\Lambda=8$. Regarding whether direct alternative competition also contributes, and in what proportion, the implementation at this phase makes no prediction about either way.

TS9's *Alternative Spaces* section takes up the further question of what would be the nature of an implicature reaching
the belief through the learned $\theta_u^\ast$, namely conventionalized by exposure rather than
computed. This nature is a separate commitment from the one this part discussed.

### <a id="ts4-partd" name="ts4-partd"></a>Part D
**D** repeats the demonstration and the implicature probe under four base world priors, all at
$\Lambda=8$: a Gaussian in $\zeta$ (equivalently, $s$ logit-normal), a literal
$\mathrm{Uniform}(0,1)$ over the proportion, and two skewed $\mathrm{Beta}$ base world priors. TS5
runs the same four, and a delta-like $\mathrm{Beta}(64,1)$ concentrated on the all-region, at
$\Lambda=512$. The two beliefs being compared, the $\theta_u$ control kept beside them, the
all-region and the two criteria are all as Part C defines them.

A base world prior specified over $s$ must be pushed forward to $\zeta$, multiplying by
$\mathrm ds/\mathrm d\zeta=s(1-s)$. For a $\mathrm{Beta}$ base world prior the Jacobian absorbs one factor
from each side and the log-density collapses to
$\alpha\log s+\beta\log(1-s)-\log B(\alpha,\beta)$, writing $\beta$ for the second shape parameter. The
exponents are $\alpha,\beta$ rather than the usual $\alpha-1,\beta-1$, and that shift *is* the Jacobian. Each base world prior is then renormalized
against the quadrature measure, since an analytically normalized density is not grid-normalized
once the grid is truncated. Because a base world prior flat in $s$ is not flat in $\zeta$, the flat base world prior
is $\mathrm{Beta}(1,1)$ and not a low-precision Gaussian: sending the Gaussian's precision to zero
inflates the variance in $\zeta$, which the sigmoid squashes into bimodal mass at the endpoints, which is the opposite of flat.

This push-forward runs in the **opposite direction** to the transform the figures apply. The base world prior
enters multiplied by $\mathrm ds/\mathrm d\zeta$; a belief is plotted as a density in $s$ by
dividing by it, per the remark at Eq. (25). Both figures draw the base world prior as a grey line, and
that the flat panel plots as a horizontal line at $1.0$ exercises the whole chain of push-forward,
renormalization and plotting transform in a single check.

$\ell_0$ is fixed, and it sits in $g_L$ (Eq. 9) rather than in $g_S$: it
reaches the situation and utility levels only through the utterance-independent combination
$\ell_0-\varphi_L$ of Eqs. (15)–(16). $\varphi_S^\ast$ is affine in it with a coefficient that does
not depend on the utterance, so **at a shared $\theta_u$** the $\varphi_S$ contrasts are exactly
$\ell_0$-invariant: across the four base world priors at a common $\Lambda$ they agree to
within $10^{-14}$. Under learning that invariance no longer transfers across the rows of the
sweep, because $\ell_0$ also moves $\theta_u^\ast$ through $c_y$, and the coefficient does depend on
$\theta_u$; at each base world prior's own $\theta_u^\ast$ the same contrasts differ by up to $0.058$. What is
invariant is the map at fixed $\theta_u$, not the row of the table. The sweep is accordingly a
semantic test rather than a numerical one: Eq. (21) does not involve $\ell_0$ any more than it
involves $\varphi_L$, so every result in Sec. 8 holds unchanged and the closed forms stay exact
under each base world prior.

Two of the four rows are integrated, the Gaussian and $\mathrm{Beta}(1,3)$, and there the settled
state agrees with Eqs. (15)–(16) to $4.5\times10^{-9}$ and $1.2\times10^{-9}$. Those are the
tolerances those runs stop at, not limits of the closed form, and they differ between the rows
because the stopping tolerance is keyed to $\lambda_{\max}(H)$ rather than fixed (I3). The other two
carry $\theta_u^\ast$ of $5950.63$ and $55.01$, which puts $\lambda_{\max}(H)$ past what
the timescale commitment allows the evaluation to integrate, and are read from the closed form; the
table says which is which, and *Integration cost and conditioning* below says what that costs and
how much of it the criteria actually need.

**How far the baseline and the control separate.** They differ by temperature alone, and the sweep
shows how wide that is where the base world prior is diffuse: under *some* the all-region mass of
$q_{\mathrm{lit}}$ runs $0.0016$, $0.0504$, $0.0001$ and $0.1368$ down the four rows below, against
$0.0191$, $0.1357$, $0.0066$ and $0.2356$ for the tempered belief, a factor of twelve at the
Gaussian row. Tempering flattens, and a flatter belief holds more mass at the ends of the scale,
which is where the all-region sits.

What the sweep establishes is that $\Delta_{\textit{some}}$ depends on $\ell_0$ even where its sign does not: $+0.0008$ (Gaussian), $+0.0295$ (flat), $+0.0004$ ($\mathrm{Beta}(1,3)$) and $+0.0421$
($\mathrm{Beta}(3,1)$), each at that base world prior's own $\theta_u^\ast$, a hundredfold range of one sign.
TS5 has the case in which the sign follows $\ell_0$ as well, and Part C records both as
the first of its two commitments. One might expect the shift to be the same under every base world prior, on
the ground that a quantity acting identically on every utterance can move no contrast between them. The premise is right and the inference does not
follow twice over: $\ell_0$-invariance is a property of the $\varphi_S$ contrasts at a fixed
$\theta_u$, which $\ell_0$ itself moves under learning, and $\Delta_y$ is not one of those contrasts
in the first place. It is a difference of $q$-masses (Eq. 27) taken after the softmax of
Eq. (12), and the *Reporting statistics* note below is the general form of the point: a statistic nonlinear in $\varphi_S$ need not inherit an invariance the $\varphi_S$ contrasts have. This is the
same failure mode TS6 Part B §4 argues about under $\mu_u$, running in the opposite
direction: there an invariant contrast produces a drifting statistic, here a hundredfold spread,
and in TS5 a change of sign.

**Where each of Part C's two criteria is met.**

| base world prior | $\theta_u^\ast$ | $q_{\mathrm{lit}}$ | $q_H$ | $\Delta_{\textit{some}}$ | mass shift | mass position |
|---|---|---|---|---|---|---|
| Gaussian | $-28.44$ | $0.0016$ | $0.0025$ | $+0.0008$ | not met | met |
| flat | $+5950.63$ | $0.0504$ | $0.0799$ | $+0.0295$ | not met | met |
| $\mathrm{Beta}(1,3)$ | $-14.51$ | $0.0001$ | $0.0005$ | $+0.0004$ | not met | met |
| $\mathrm{Beta}(3,1)$ | $+55.01$ | $0.1368$ | $0.1788$ | $+0.0421$ | not met | met |

**The conjunction holds under none of the four.** The mass position criterion holds under each, $q_H$ at
most $0.1788$, and the mass shift criterion under none, the settled belief holding more all-region mass than the
literal listener in every row. TS5 gives the same table at $\Lambda=512$, where three
base world priors meet both criteria and two meet the mass position criterion alone.

The four rows share a reading. $q_{\mathrm{lit}}$ under *some* is
close to the base world prior itself, since $\chi_{\textit{some}}$ excludes only $s=0$ and a literal listener
hearing *some* revises almost nothing about the all-region; the all-region masses $0.0016$,
$0.0504$, $0.0001$ and $0.1368$ sit against base world prior masses $0.0016$, $0.0479$, $0.0001$ and
$0.1367$. What separates the two beliefs against a diffuse base world prior is the tempering, which
flattens and so adds mass at the ends of the scale, the all-region among them: $+0.0175$, $+0.0854$,
$+0.0065$ and $+0.0988$ down the four rows, against which the utility level's own contribution is
smaller and, at $\theta_u^\ast$, **negative in every one of them**, $-0.0167$, $-0.0559$, $-0.0061$
and $-0.0568$. The positive shifts are therefore tempering that the utility level fails to undo,
and not a utility level pushing mass toward the all-region. How much the utility level undoes
depends on $\ell_0$ and on $\Lambda$ together, which TS5 measures.

**The spike near $s=1$ under the flat and $\mathrm{Beta}(3,1)$ base world priors.** Both $q_{\mathrm{lit}}$
and the full network rise steeply at the right edge of those panels, and the rise is neither a
violation of the mass position criterion nor a mode of either belief. It is not a violation because the
criterion is on mass: the full network holds $0.0799$ and $0.1788$ of the all-region under the two
base world priors, against the half the criterion allows. It is not a mode because the figures plot a density
in $s$, dividing by $\mathrm ds/\mathrm d\zeta=s(1-s)$, and that divisor is $1/405$ at the top
grid node. In $\zeta$, where the grid is uniform, the full network under *some* has its mode at $s=0.67$
under the flat base world prior and at $s=0.84$ under $\mathrm{Beta}(3,1)$, carrying $\zeta$-densities of
$0.2767$ and $0.3285$ at those modes against $0.0013$ and $0.0023$ at the top node;
$q_{\mathrm{lit}}$ has its mode lower on the scale, at $s=0.50$ and $s=0.75$, with $0.2639$ and
$0.3188$ at its modes against $0.0026$ and $0.0074$ at the top node. The movement of the mode up the scale between $q_{\mathrm{lit}}$ and the full network is the
utility level's, since the $\theta_u$ control, $\tfrac12(\ell_0-\varphi_L)$, keeps its maximum where
$q_{\mathrm{lit}}$ has it; TSA §8 splits the utility field into the part that moves the mode
and the part that lowers the all-region mass. What $\Delta_{\textit{some}}$ records is not that
movement: the shift under these two base world priors, $+0.0295$ and $+0.0421$, is all-region mass that the
tempering adds to $q_{\mathrm{lit}}$ and that the utility level then fails to take away, as the
paragraph above reports.

Which belief the rise belongs to is worth being exact about, because the panels show it only in one
of them. Multiplying those $\zeta$-densities by the $405$ the divisor contributes at the top node:
$q_{\mathrm{lit}}$ reaches $1.05$ and $3.00$ in $s$ at the edge, against $1.06$ and $1.70$ at its
own modes, so it rises into the edge and in the $\mathrm{Beta}(3,1)$ panel has its global maximum there. The full
network reaches $0.53$ and $0.93$ at the edge against $1.25$ and $2.44$ at its modes, so it turns
*down* into the edge under both base world priors. The spike is the literal listener's, and the transform is
what makes it visible; the all-region is $0.05$ wide in $s$, and a tall density across it integrates
to little, which is why a rise this visible still leaves the mass position criterion met.

**The delta read-out.** The figures plot $q$. After them, the report prints the posterior the
construction itself returns, the delta at the settled state (TS3 §4, item 5): one row for
each base world prior and utterance at that base world prior's $\theta_u^\ast$. The name is the delta *distribution* of
TS3 §4 item 5, the point mass at $(\varphi_S^\ast,\varphi_u^\ast)$, and the same word in the
*delta-like* base world prior names a $\mathrm{Beta}(\alpha,1)$ approaching a point mass at $s=1$. Neither use
carries any relation to $\Delta_y$, the shift of Eq. (37). TS5's report prints the same rows at
$\Lambda=512$, and again, integrated, at the realizable $\theta_u$ of each base world prior that meets the
conjunction there (*Integration cost and conditioning* below). $\varphi_u^\ast$ is the utility coordinate of the delta. The next three
columns describe $\varphi_S^\ast\in\mathbb R^K$, which is not a density and carries no normalization:
its **mode**, the $s$ of the grid node where $\varphi_S^\ast$ is largest (its global maximum), and its largest and
smallest values. The last column is the all-region $q$-mass of Eq. (27), carried only so that the
rows can be set against the table of Part C; the delta read-out does not use it.

Two columns need care. The mode is the one column the two read-outs share: the exponential and
the normalizer of Eq. (12) do not move a maximum, so the node where $\varphi_S^\ast$ is largest is also the mode of $q$ over $\zeta$, the coordinate the criteria below are read in. It is reported below in $s$, while $\theta_L$ is a threshold in $\zeta$; and since the mode belongs to $\varphi_S^\ast$ rather than to either read-out, whatever moves it moves both of them. And $\varphi_u^\ast$ can be compared only at a shared $\theta_u$. $\varphi_S^\ast$ depends on
$\theta_u$ and $\varphi_u$ only through their product (Eq. 10), so under *some* on TS5's
delta-like row $\varphi_u^\ast$ moves from $[+0.6831,-0.3763]$ at $\theta_u^\ast$ to
$[+27.6730,-15.2423]$ at the realizable $\theta_u$, while $\varphi_S^\ast$ keeps its mode at $s=0.9468$ and its largest and smallest values move only from $140.74$ and $-857.19$ to $140.50$
and $-856.51$.

**Where the mode sits against the cell of *all*.** The cell of *all* is Part C's all-region,
$\zeta\ge\theta_L$, under the Voronoi reading TS8 gives it. Under *some* the mode of $\varphi_S^\ast$ lies outside the cell under all four base world priors, at $s=0.5890$, $0.6726$, $0.3274$ and
$0.8429$ under the Gaussian, flat, $\mathrm{Beta}(1,3)$ and $\mathrm{Beta}(3,1)$ base world priors. The report
prints each beside the **mode of $\ell_0$**, the $s$ at which the base world prior itself is largest;
under *some* it is also where $\ell_0-\varphi_L$ has its mode, since $\varphi_L$ vanishes there under every
base world prior. The mode of $\ell_0$ is outside the cell already, at $0.5000$, $0.5000$, $0.2535$ and $0.7465$,
and the mode of $\varphi_S^\ast$ lies above it on the scale, nearer the cell than the mode of $\ell_0$.

**The delta read-out's two criteria.** Under *some*, the report also prints two criteria on the mode of $\varphi_S^\ast$, the node where it is largest. Writing $k^\ast$ for the grid node where
$\varphi_S^\ast$ is largest and $k_0$ for the node where $\ell_0$ is, the **mode shift criterion** is

$$k^\ast<k_0,$$

met when the mode lies below the mode of $\ell_0$ on the scale, and the **mode position criterion** is

$$\zeta_{k^\ast}<\theta_L,$$

met when the mode lies outside the cell of *all*. Both are statistics of the delta read-out, as the
mass criteria are of $q$, and neither is a model quantity.

**Why the mode is read over $\zeta$ and not over $s$.** A mode depends on the coordinate it is read
in, since a change of variable multiplies a density by its Jacobian (MacKay, 1998, pp. 77, 79). $\varphi_S^\ast$
is a log-density against the quadrature measure of Eq. (2), which is uniform in $\zeta$, so the node
where it is largest is the mode of $q$ over $\zeta$. Read as a density over $s$, the same
distribution is $q(\zeta)/s(1-s)$, and the factor $1/s(1-s)$ grows without bound at both ends of the
scale. For the base world priors of this supplement that is decisive. A $\mathrm{Beta}(\alpha,\beta)$
density over $s$ has its mode inside the scale only when $\alpha>1$ and $\beta>1$: the flat base world prior has no mode over $s$, and $\mathrm{Beta}(1,3)$, $\mathrm{Beta}(3,1)$ and every $\mathrm{Beta}(\alpha,1)$ of TS5 and TS7 have their mode at an endpoint, which the logit coordinates exclude (Eq. 8.1). On the grid such a mode falls on the outermost node, whose place is set by the half-width of §1, so a mode of $\ell_0$ read over $s$ would locate the edge of the grid rather than anything about the base world prior, and the mode
shift criterion would compare against it. Over $\zeta$ every $\mathrm{Beta}(\alpha,\beta)$ with $\alpha,\beta>0$ has its mode inside the scale, at $\zeta=\log(\alpha/\beta)$, where $s$ equals the mean
$\alpha/(\alpha+\beta)$: this is the two-outcome case of MacKay's (1998, p. 80) result that in the softmax
basis the most probable point of a Dirichlet is its mean. TS8 reports, under
*some*, whether the node the criteria read can be found by comparing neighbours alone. **The mode position criterion is where the
grid's half-width enters most directly**: §1's truncation moves the mode of $\varphi_S^\ast$, which
is $\zeta_{k^\ast}$, which is the criterion's own left-hand side. Being comparisons of grid nodes, they resolve
a movement of the mode to one node; a tie would go to the first node, and the report prints the gap
between the two largest values of $\varphi_S^\ast$, which is never zero in these rows. The cell
prints the mode shift in $s$ and in grid steps, $k^\ast-k_0$. The grid is uniform in $\zeta$ while
$s$ compresses toward the ends of the scale, so the steps, multiplied by the grid spacing of $0.12$,
give the shift in $\zeta$. The mode criteria are the counterparts on the delta read-out of the mass
shift and mass position criteria and are not assumed to agree with them, so the report prints the four
side by side, with how often each pair agrees. As with the mass criteria, this supplement takes no
position on how they should be interpreted. At $\Lambda=8$ the mode lies $3$, $6$, $3$ and $5$ grid steps above the mode of $\ell_0$ under the Gaussian, flat, $\mathrm{Beta}(1,3)$ and
$\mathrm{Beta}(3,1)$ base world priors, so the mode shift criterion is met under none and the mode position
criterion under all four, and each agrees with its q counterpart in all four rows.

The mode also leaves the cell of the uttered entry itself in two rows: under *all* with the
$\mathrm{Beta}(1,3)$ base world prior it sits at $s=0.2535$, and under *no* with the $\mathrm{Beta}(3,1)$ base world prior
at $s=0.7465$. They are the two rows whose largest leak is $0.91$, and TS5 reports the same modes at a $\Lambda$ where every entry holds. We note both and reserve our position on them.

---

### <a id="ts4-reporting-statistics" name="ts4-reporting-statistics"></a>Reporting statistics

Every number quoted above, apart from the delta read-out of Part D, is a functional of Eq. (12).
None is a model quantity. The posterior of the construction is the delta at the settled state
(TS3 §4, item 5), and $q$ is the read-out kept for comparison; each statistic below is a
summary of $q$, defined here so that what is being reported is unambiguous.

We call

$$\mathbb E[s]
=\int_0^1 s\,q_s(s)\,\mathrm ds
=\int_{\mathbb R}\varsigma(\zeta)\,q(\zeta)\,\mathrm d\zeta
\;\approx\;\sum_k w_k\,\varsigma(\zeta_k)\,q(\zeta_k)
\tag{25}$$

the **expected proportion** under $q$. The two integrals agree because
$q_s(s)\,\mathrm ds=q(\zeta)\,\mathrm d\zeta$. Note where the change of variables lands: for an
*expectation* it acts on the integrand, so Eq. (25) is computed directly on the $\zeta$-grid with
**no Jacobian factor**. This is not true of the *density* $q_s(s)=q(\zeta)/\big(s(1-s)\big)$, which
the figures plot and which does carry one. The two are easily confused, and applying the density's
correction to the expectation, or omitting it from the density, is the natural error.

We call

$$\mathrm{sd}(s)=\Big(\sum_k w_k\,q(\zeta_k)\big(\varsigma(\zeta_k)-\mathbb E[s]\big)^2\Big)^{1/2}
\tag{26}$$

the **dispersion** of $q$, reported on the scale of $s$.

For a measurable region $R$ on the scale, we call

$$P(R)=\sum_k w_k\,q(\zeta_k)\,\mathbb 1[\zeta_k\in R]
\tag{27}$$

the **$q$-mass over $R$**. It is a number in $[0,1]$, since Eq. (12) integrates to $1$ over the whole
grid. It is not the field $\varphi_S$, which is unnormalized log-weights and carries no such
interpretation; the exponential and the normalizer of Eq. (12) separate the two.

The qualifier $q$ is not decorative, because two other masses appear in this supplement, and neither of
them is the $q$-mass. The *quadrature mass* of a region is the measure the grid itself carries there, the weights
$w_k$ of Eq. (2), defined with no density in play, and it is what the endpoints $s=0,1$ lack. The *base world prior
mass* of a region integrates the base world prior $p_0$ over it, and is what the grid renormalization of
$\ell_0$ divides out. Only $q$-mass is a statement about the read-out $q$.

Three regions are used. $P(\text{all-region})$ takes $R=\{\zeta\ge\theta_L\}$, where *all* is true, and
$P(\text{no-region})$ takes $R=\{\zeta\le-\theta_L\}$. We call the $q$-mass over the region the observed
entry excludes, $\langle q,\chi_y\rangle$, the **leak**; it coincides with $P(E_y)$ for a step
$\chi_y$, is its soft-weighted analogue for a smooth one, and vanishes as $\Lambda\to\infty$ by
Eq. (15).

**These statistics are nonlinear in $\varphi_S$, so differences between them are not differences
in $\varphi_S$.** Eq. (25) composes a softmax with $\varsigma$; adding one and the same field to
two different beliefs therefore does not move their $\mathbb E[s]$ equally. Any claim about a
*contrast* between utterances must be checked against $\varphi_S$ directly. Where a reported
contrast in $\mathbb E[s]$ drifts while the underlying $\varphi_S$ contrast is provably invariant,
the nonlinearity is sufficient to account for the drift on its own. That is the situation under $\mu_u$, and the reason TS6 Part B §4 argues against reading its contrast columns as an
effect of that parameter.

---

### <a id="ts4-integration-cost" name="ts4-integration-cost"></a>Integration cost and conditioning

§8.3 fixes the error units' time constant at
$\tau_\varepsilon\le\tau_\varphi/(4\lambda_{\max}(H))$ and the Euler step at
$\mathrm dt=\tau_\varepsilon/2$. Both scale with the learned parameter, so what the evaluation can
afford to run is itself a function of $\theta_u^\ast$, and that is worth recording here.

Explicit Euler on a linear system is stable only while $\mathrm{d}t\,\lambda<2$ for every eigenvalue.
The $\varphi_S$ mode relaxes at $1/\sigma_L+1/\sigma_S$, a constant. The $\varphi_u$ mode relaxes at

$$\frac{1}{\sigma_u}+\frac{\theta_u^{2}\,\lambda_{\max}(B^{\mathsf T}WB)}{\sigma_S},
\tag{28}$$

which is **quadratic in $\theta_u$**: $r_S$ sees $\varphi_u$ only through $\theta_u B$, so curvature
in that direction scales as $\theta_u^2$, and the table below is accordingly written on
$\lvert\theta_u\rvert$; $B$ is orthonormal, giving
$\lambda_{\max}(B^{\mathsf T}WB)=1$ exactly. Learning $\theta_u$ therefore stiffens the fast
subsystem as it proceeds:

| $\lvert\theta_u\rvert$ | 1 | 10 | 28.44 | 50 |
|---|---|---|---|---|
| $\varphi_u$ rate | 2.0 | 101 | **809.7** | 2501 |
| stiffness ratio | 1.0 | 50.5 | **404.8** | 1250.5 |
| max $\mathrm{d}t$ at $\tau_\varphi=1$ | 1.0 | 0.0198 | **0.0025** | 0.0008 |

At the stationary point $\theta_u^\ast=-28.4375$ the system is $\sim\!405\times$ stiff, and under
the commitment an inference there takes some $170\lambda_{\max}(H)$ Euler steps: $138{,}389$ to
$138{,}398$ of them at $\mathrm dt=1.54\times10^{-4}$, which took seconds on the notebook's PyTorch
implementation and takes about a tenth of a second on the C core. Step counts are
quoted below rather than seconds wherever the comparison has to survive a change of machine or, as here, of implementation.

Where the integration is stopped is a choice, and it is worth two paragraphs because it was got
wrong twice, in the same way. Integration stops when the largest derivative stays below a tolerance
for ten consecutive steps. The derivative does not decay indefinitely: it reaches a floating-point
floor, where the residuals are differences of nearly equal numbers. A tolerance *inside* that floor
is crossed by roundoff rather than by the dynamics, and then the step count is not a property of the
trajectory at all: a change in $\theta_u$ of one part in $10^{15}$ moves it by several hundred, and
two arrangements of the same arithmetic disagree about it. The first mistake was a tolerance of
$10^{-10}$, which sat inside the floor. It was replaced by $10^{-9}$, which sat above it.

**The second mistake was to think the floor was a number.** It is not: it is proportional to
$\lambda_{\max}(H)$, because a derivative is a rate times a state error, the state error sits at
machine precision relative to the state, and the stiffest rate is $\lambda_{\max}(H)$. TS5's report
measures it at each $\theta_u$ it integrates and divides out the rate: the floor per unit of
$\lambda_{\max}(H)$ comes out the same at all three, to the figures printed. A *fixed* tolerance
therefore keeps its margin only near the $\theta_u$ where it was chosen, and the report prints the
counterfactual beside the measurement: what the superseded $10^{-9}$ would have bought at each of
those $\theta_u$, and the $\lambda_{\max}(H)$ at which it would have equalled the floor exactly.
At the largest of the three it is **below** the floor, where the test can never fire however long
the run and the integration ends at its step cap.

The tolerance is therefore keyed to the quantity the floor tracks,
$\texttt{DERIVATIVE\_TOLERANCE\_PER\_RATE}\times\lambda_{\max}(H)$, which holds the margin at
$12.1$ floors at every $\theta_u$ (the report prints that ratio three times and gets $12.1$ each time), and
which makes the old $10^{-9}$ a consequence rather than a stipulation, being what the rule
returns at the $\lambda_{\max}(H)$ it was calibrated at. Nothing is smuggled in from outside the
system: $\lambda_{\max}(H)$ is what §8.3's own commitment
$\tau_\varepsilon\le\tau_\varphi/(4\lambda_{\max}(H))$ is written in terms of, and `learn_theta_u`
already re-derives $\mathrm dt$ and $\tau_\varepsilon$ from the current $\theta_u$ at every update,
which is also why the cost of the slow flow rises as it proceeds.

The settled state is correspondingly accurate to about the tolerance, and so to a quantity that
scales with $\theta_u$ rather than a constant: four orders below anything this evaluation reports
at either end of the range it runs over. Part A therefore cannot check that agreement against a
constant of its own; a fixed threshold would hold only near the $\theta_u$ it was set at, which is
the mistake above a second time. It checks the gap in **multiples of the tolerance actually used**
and reports the multiple: $1.00$, $1.00$, $0.04$ and $1.00$ on the four such claims, against a limit
of $2$.

**What is integrated, and what is not.** The evaluation integrates wherever
$\lambda_{\max}(H)\le3\times10^{3}$ and reads Eqs. (15)–(16) elsewhere, which are exact by §8.6, and
every table says which it did. That bound is a **wall-clock budget, set on the notebook's PyTorch implementation**,
and carries no commitment: it marked which runs were worth their seconds there, not which are possible. The C core takes about a fiftieth of that time per Euler step (TSD §4), and the bound is kept as it was set.
On Part D's four base world priors it admits the Gaussian and $\mathrm{Beta}(1,3)$ rows at $\theta_u^\ast$ and
not the flat and $\mathrm{Beta}(3,1)$; on TS7's plane, $2$ of $121$ cells. At TS5's
$\Lambda=512$ no row is integrated *at $\theta_u^\ast$*, where $\lambda_{\max}(H)$ runs from
$1.98\times10^{6}$ to $2.53\times10^{6}$, but every row is integrated **at the $\theta_u$ its flow
halts at**, which is the $\theta_u$ a realization reaches, and three of the five are carried end to
end there. Wherever both are available they agree to the stopping tolerance, so correctness is not
what is at stake. What is at stake is whether the dynamics are shown to reach those fixed points,
and at $\theta_u^\ast$ under the delta-like base world prior they are not: that inference would be
$3.98\times10^{8}$ steps, about six minutes on the C core and about five hours on the notebook's implementation.

**How much of $\theta_u^\ast$ the criteria need.** Much less, and TS5's report measures it rather
than assuming it. At $\Lambda=512$ the conjunction of Part C turns on at
$\lvert\theta_u\rvert=3.078$, $1.021$ and $2.126$ under the flat, $\mathrm{Beta}(3,1)$ and
delta-like base world priors, where $\lambda_{\max}(H)$ is $11.5$, $3.0$ and $6.5$, and under each it holds
from there all the way to $\theta_u^\ast$;
across the $33$ cells of TS7 where both mass criteria are met the threshold runs from $0.100$ to $4.250$, with
$\lambda_{\max}(H)$ between $2.0$ and $20.1$, so **every one of those cells is integrable at the
$\theta_u$ the conjunction needs**, against $3.5\times10^{4}$ to $3.6\times10^{7}$ at their
$\theta_u^\ast$. Eq. (20) started from $\theta_u(0)=0$ passes the threshold within one or two
updates.

That the conjunction arrives so early is a fact about **the shape of the update**, not about where
the flow stops, and the two are reported separately because they are different claims. Where the
flow stops is its halt: at $\Lambda=512$ and a tolerance of $1$, $\theta_u=54.429$, $52.065$ and
$34.695$ after $3$, $3$ and $7$ updates, an order of magnitude beyond the thresholds just quoted and
still two orders short of $\theta_u^\ast$. TS5's report runs each of those three rows end to end
with nothing in closed form: the updates of Eq. (20) integrated, then Eqs. (18)–(19) integrated at
the $\theta_u$ they halt at, in $574{,}120$, $527{,}295$ and $242{,}163$ steps. Off those integrated
fixed points $\Delta_{\textit{some}}$ is $-0.0145$, $-0.0953$ and $-0.5208$ and $q_H$ is $0.0359$,
$0.0415$ and $0.4361$, both criteria met in each. So what Part C reports is demonstrated in the
dynamics, at the $\theta_u$ a realization would actually reach rather than at one located by the
evaluator's own criterion. What the closed form carries is the result *at $\theta_u^\ast$*, and the
expensive object in this model is the maximizer of $\tilde{F}$, not the implicature.

**What the cost means, and where the question belongs.** The seconds the report prints are wall clock
and stand in for two quantities that are not: the number of Euler steps an inference takes, and the separation
$4\lambda_{\max}(H)$ that §8.3 demands between the error and the state units, which is $12$ to $46$ at the
three thresholds, $4.8\times10^{3}$ to $1.2\times10^{4}$ where the flow halts, and
$7.9\times10^{6}$ to $9.3\times10^{6}$ at those base world priors' $\theta_u^\ast$. No end of that range
is a cost the process being modelled could plausibly pay. That is a question about how much
machinery a scalar implicature should need, and it is the argument for a further representation
level rather than a larger $\theta_u$; since no such level is implemented here, it is left where it
is posed, in the accompanying paper (§6.2), and not pursued in this supplement.

The point generalizes past the numerics. §8.1 establishes that $\nabla^2F$ is negative
definite for **every** $\theta_u$. Definiteness says nothing about *conditioning*: it secures
convergence, while the condition number, of order
$(1+\theta_u^2)/2$ here and $404.8$ at $\theta_u^\ast$, governs whether convergence is reachable in
practice, and now sets $\tau_\varepsilon$ as well as $\mathrm dt$. (At $\sigma_L=\sigma_S=\sigma_u=1$ the $\varphi_S$ rate is $1/\sigma_L+1/\sigma_S=2$, so
that expression and the stiffness ratio above coincide; they are different quantities and would
separate at unequal $\sigma$.) Slow-parameter learning and fast-subsystem conditioning are coupled,
and §8 does not say so.

<a id="ts4-code" name="ts4-code"></a>

**Code.** [`src/pcsr/reports/ts4_evaluation.py`](../src/pcsr/reports/ts4_evaluation.py) prints what this unit quotes, to [`results/ts4_evaluation.txt`](../results/ts4_evaluation.txt). With `--plots` (`make results`), it also draws the two figures below, to `figures/diagnostics/`.

<img src="../figures/diagnostics/ts4_evaluation_plot1.png" alt="ts4_evaluation, figure 1" width="100%">

<img src="../figures/diagnostics/ts4_evaluation_plot2.png" alt="ts4_evaluation, figure 2" width="100%">
