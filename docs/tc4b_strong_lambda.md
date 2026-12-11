## <a id="tc4b" name="tc4b"></a>TS5: Part D at a strong $\Lambda$

*Code: `src/pcsr/reports/tc4b_strong_lambda.py` · Output: `results/tc4b_strong_lambda.txt` · Run: `python -m pcsr run tc4b`*

The report repeats the evaluations of Part D with $\Lambda=512$ for every base world prior and
every utterance, each configuration at its own learned $\theta_u^\ast$: Part D's four base world priors and a
delta-like $\mathrm{Beta}(64,1)$ concentrated on the all-region. The beliefs compared, the
$\theta_u$ control, the all-region and the two criteria are as Part C defines them, and the delta
read-out is as Part D defines it.

**Why a strong $\Lambda$.** At Part D's $\Lambda=8$ the diffuse base world priors override the entries for
*no* and *all*: the largest leak in a row is $0.63$ under the Gaussian base world prior and $0.91$ under both
skewed base world priors. Part of the settled belief given one of those utterances then lies in the region its
entry excludes, and those columns of Part D measure $\ell_0$ overriding the entry as well as the
criteria. The delta-like base world prior needs a stronger lexicon still. A literal $P_0(s{=}1)=1$ is not
representable, since $s$ lies in the *open* interval, $\zeta=\operatorname{logit}(1)$ is off the
grid, and $\ell_0$ would be $-\infty$ almost everywhere, making $r_S$ infinite. We therefore use the
limit family $\mathrm{Beta}(\alpha,1)$ that TS7 sweeps. $\alpha=64$ puts the mode in $\zeta$
at $\log\alpha=4.16$, inside the all-region and clear of the grid ceiling TS7 describes; it
carries $95.7\%$ of its mass in the all-region and only $0.95\%$ on the top node, and the three
utterances are still $0.0057$ apart in $\mathbb E[s]$ there, whereas by $\alpha=1024$ they are
$0.0003$ apart and the probe would be measuring the truncation. $\Lambda$ must rise with $\alpha$, or $\ell_0$ simply overrides the entry: Eq. (41) puts the threshold at
$\Lambda_{\mathrm{crit}}\approx\alpha\log2n=192$, and $\Lambda=8\alpha=512$ is about $2.7\times$
that. This cell holds all five base world priors at that $\Lambda$, so that its rows share one lexical
strength, and under it every entry holds under every base world prior, the largest leak in any row being
$1.1\times10^{-74}$.

**Read the headroom first.** Under *no* and *all* the literal listener holds $0.0000$ and $1.0000$
of the all-region under all five base world priors, so the shifts of those two utterances are zero by
saturation, and only *some* has room to move either way. The report prints the headroom of every
row before its shifts.

**Where each of Part C's two criteria is met, at $\Lambda=512$.**

| base world prior | $\theta_u^\ast$ | $P_0(\text{all-region})$ | $q_{\mathrm{lit}}$ | $q_H$ | $\Delta_{\textit{some}}$ | mass shift | mass position |
|---|---|---|---|---|---|---|---|
| Gaussian | $+1580.81$ | $0.0016$ | $0.0016$ | $0.0088$ | $+0.0071$ | not met | met |
| flat | $+1521.48$ | $0.0479$ | $0.0504$ | $0.0357$ | $-0.0146$ | **met** | **met** |
| $\mathrm{Beta}(1,3)$ | $+1589.49$ | $0.0001$ | $0.0001$ | $0.0091$ | $+0.0089$ | not met | met |
| $\mathrm{Beta}(3,1)$ | $+1499.37$ | $0.1367$ | $0.1368$ | $0.0413$ | $-0.0955$ | **met** | **met** |
| delta-like | $+1407.77$ | $0.9568$ | $0.9568$ | $0.4351$ | $-0.5217$ | **met** | **met** |

**The conjunction holds under three of the five**, the flat, $\mathrm{Beta}(3,1)$ and delta-like
base world priors. The mass position criterion holds under all five and the mass shift criterion under those three,
so no base world prior meets the mass shift criterion alone. The three are the base world priors with the most mass on the all-region, and
across them the shift deepens with that mass. Set against Part D, raising $\Lambda$ from $8$ to
$512$ carries the flat and $\mathrm{Beta}(3,1)$ base world priors across zero, from $+0.0295$ and $+0.0421$,
and moves the Gaussian and $\mathrm{Beta}(1,3)$ base world priors further from meeting the mass shift criterion, from $+0.0008$ and
$+0.0004$ to $+0.0071$ and $+0.0089$.

**What the shift is made of.** The tempering barely moves with $\Lambda$: $+0.0175$, $+0.0857$,
$+0.0065$, $+0.0989$ and $-0.0586$ down the five rows, against Part D's $+0.0175$, $+0.0854$,
$+0.0065$ and $+0.0988$. $\chi_{\textit{some}}$ is zero on the all-region, so $\Lambda$ reaches the
all-region mass of $q_{\mathrm{lit}}$ and of the $\theta_u$ control only through the normalizer,
over the bottom of the scale the entry excludes. The utility level's own contribution does move with
$\Lambda$: $-0.0104$, $-0.1003$, $+0.0024$, $-0.1943$ and $-0.4631$. Where the conjunction holds,
that contribution outweighs the tempering. Under the Gaussian base world prior it is smaller in magnitude than
at $\Lambda=8$ ($-0.0167$), and under $\mathrm{Beta}(1,3)$ it has turned positive.

**$\ell_0$ matters less at this $\Lambda$.** Under *some* $\mathbb E[s]$ runs from $0.898$ to
$0.946$ across the five base world priors, and $\theta_u^\ast$ from $+1407.77$ to $+1589.49$. The $\varphi_S$
contrasts between utterances agree across the five base world priors to $1.1\times10^{-13}$ at a shared
$\theta_u=1$, a control, and to $0.0001$ at each base world prior's own $\theta_u^\ast$, against $0.058$ across
Part D's four. Every $\theta_u^\ast$ here lies deep in the saturation of Eq. (24), whose limit does
not depend on $\theta_u$, so the $\ell_0$-invariance that holds at a shared $\theta_u$ very nearly
carries across the rows.

**The figures.** The report draws the three utterances under the Gaussian base world prior, *some* under all
five base world priors, and the three utterances under the delta-like base world prior, all on a logarithmic vertical
axis: at this $\Lambda$ the settled densities pile against the ends of the scale and span several
orders of magnitude between panels. The comparison to read is the full network against the literal
listener within each panel.

**The delta read-out at this $\Lambda$.** Under *some* the mode of $\varphi_S^\ast$ lies outside the cell of *all* under all five base world priors. Under the Gaussian, flat, $\mathrm{Beta}(1,3)$ and
$\mathrm{Beta}(3,1)$ base world priors it sits at $s=0.9072$, $0.9168$, $0.8966$ and $0.9168$, between five and
seven grid nodes below the cell and far above the modes of $\ell_0$, at $0.5000$, $0.5000$, $0.2535$ and
$0.7465$. Only under the delta-like base world prior is the mode of $\ell_0$ inside the cell, at $0.9852$, while the mode of $\varphi_S^\ast$ is outside it, at $s=0.9468$, both at $\theta_u^\ast$ and at the
realizable $\theta_u$ of TS4's *Integration cost and conditioning*. That mode is one grid node below $\theta_L$: the largest $\varphi_S^\ast$ inside the cell falls short of the largest
outside it by $0.081$ at $\theta_u^\ast$ and by $0.076$ at the realizable $\theta_u$. On grids of
$201$, $401$ and $801$ nodes the mode stays outside, by $0.114$, $0.053$ and $0.031$, and on the
finest it moves up to $s=0.9476$.

Under the flat and $\mathrm{Beta}(3,1)$ base world priors, then, both mass criteria are met while the mode shift
criterion is not, the mode of the delta read-out lying above the mode of $\ell_0$; under the delta-like base world prior that mode lies below it, and all four criteria are met. We note the difference and reserve our position on it.

Over the eight rows the report prints, the five at $\theta_u^\ast$ and the three realizable, the
mode position criterion is met in all eight and the mode shift criterion in two, the delta-like
base world prior's; the mode and mass shift criteria agree in four of the eight. In grid steps the mode lies $19$,
$20$, $27$ and $11$ nodes above the mode of $\ell_0$ under the four diffuse base world priors and $11$ below it
under the delta-like base world prior. The flat row is the plane's cell $(1,512)$, one of the $21$ cells
TSA §8 tabulates where the mass shift criterion is met and the mode shift criterion is not.

Under *no*
and *all* the mode sits at $s=0.0025$ and $0.9975$ under every base world prior, inside the cells of those two
entries, so neither of the two departures from an entry's own cell that Part D notes recurs at this
$\Lambda$.

<a id="code2b" name="code2b"></a>

**Code.** [`src/pcsr/reports/tc4b_strong_lambda.py`](../src/pcsr/reports/tc4b_strong_lambda.py) prints what this unit quotes, to [`results/tc4b_strong_lambda.txt`](../results/tc4b_strong_lambda.txt). With `--plots` (`make results`), it also draws the three figures below, to `figures/diagnostics/`.

<img src="../figures/diagnostics/tc4b_strong_lambda_plot1.png" alt="tc4b_strong_lambda, figure 1" width="100%">

<img src="../figures/diagnostics/tc4b_strong_lambda_plot2.png" alt="tc4b_strong_lambda, figure 2" width="100%">

<img src="../figures/diagnostics/tc4b_strong_lambda_plot3.png" alt="tc4b_strong_lambda, figure 3" width="100%">
