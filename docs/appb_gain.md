## <a id="appb" name="appb"></a>TS9: the stationary point of $\theta_u$, its locality, and alternative spaces

*Code: `src/pcsr/reports/appb_gain.py` · Output: `results/appb_gain.txt` · Run: `python -m pcsr run appb`*

**The premise §8.5 rests on is $\mu_u\neq0$.** The terminating
contribution to $g_S$ is $\theta_u B\mu_u$. At $\mu_u=0$, the contribution vanishes for every $\theta_u$. Thus, varying
$\theta_u$ cannot move the terminating prediction at all, the chain stops rather than terminates, whereby
the only remaining use for $\theta_u$ is to shift magnitude out of the priced factor $\varphi_u$ into
the unpriced $\theta_u$ along the exact degeneracy
$(\theta_u,\varphi_u)\mapsto(c\,\theta_u,\varphi_u/c)$, which leaves $g_S$ invariant.
$\tilde{F}$ then has **no maximizer**. Its one stationary point is $\theta_u=0$, where it is
smallest, and from there it climbs monotonically in $\lvert\theta_u\rvert$ to a finite asymptote. The
flow of Eq. (20), started at $\theta_u(0)=0$, meets a zero gradient and does not move; started
anywhere else, it sends $\lvert\theta_u\rvert\to\infty$.

**The reduced objective.** Eliminating $x$ analytically (legitimate by §8.6) collapses
$\tilde{F}$ to a ratio of quadratics in the single scalar $\theta_u$:

$$\tilde{F}(\theta_u)=\mathrm{const}-\frac{\lVert\theta_u\mu_u-c\rVert^{2}}
{2\big(\sigma_u\theta_u^{2}+S\big)},\qquad S=\sigma_L+\sigma_S,\qquad
c=B^{\mathsf T}W\big(\ell_0-\varphi_L\big),
\tag{9.1}$$

$\mathrm{const}$ collecting what $\theta_u$ cannot reach. Stationarity is therefore the quadratic

$$\sigma_u\langle\mu_u,c\rangle\,\theta_u^{2}
+\big(S\lVert\mu_u\rVert^{2}-\sigma_u\lVert c\rVert^{2}\big)\,\theta_u
-S\langle\mu_u,c\rangle=0,
\tag{9.2}$$

That is the stationarity equation for a single utterance. Here $c_y=B^{\mathsf T}W(\ell_0-\varphi_{L,y})$ is that utterance's target
projected onto the utility basis, one vector in $\mathbb R^m$ per entry, and
$\sum_y$ denotes a
**sum over the three utterances**, not the variance $\sigma_y$ of §3:

| | $c_y$ | $\langle\mu_u,c_y\rangle$ |
|---|---|---|
| *no* | $[-9.11909,\;-12.83178]$ | $-21.9509$ |
| *some* | $[+9.11909,\;-24.36744]$ | $-15.2484$ |
| *all* | $[+9.11909,\;-12.83178]$ | $-3.7127$ |
| **sum** | $[+9.11909,\;-50.03100]$ | $-40.9119$ |

For the flow of Eq. (20), which visits all three, the same quadratic governs with
$\lVert\mu_u\rVert^{2}\mapsto3\lVert\mu_u\rVert^{2}$, $c\mapsto\sum_y c_y$ and
$\lVert c\rVert^{2}\mapsto\sum_y\lVert c_y\rVert^{2}$. The three utterances share the denominator
$\sigma_u\theta_u^{2}+S$, so only their numerators combine:

$$\sum_y\lVert\theta_u\mu_u-c_y\rVert^{2}
=3\theta_u^{2}\lVert\mu_u\rVert^{2}
-2\theta_u\Big\langle\mu_u,\sum_y c_y\Big\rangle
+\sum_y\lVert c_y\rVert^{2}.
\tag{9.3}$$

The individual $c_y$ reach $\theta_u$ only through the term linear in it, that is, only through their sum.

**What $\theta_u^\ast$ is a function of.** Everything in Eq. (9.2) is fixed by the configuration, so
$\theta_u^\ast$ is too: $\ell_0$ and $\Lambda$ through each $c_y$, $\mu_u$ through both the linear
term and $\lVert\mu_u\rVert^2$, $\theta_L$ (hence $n$) through $\chi_y$, the grid $K$ and its
half-width through the quadrature, the mask sharpness through $\chi_y$ again, $B$ and $m$ through
the projection, every $\sigma$ through $S$ and $\sigma_u$, and the exposure ensemble through which
$c_y$ enter the sum and with what weights. A configuration is therefore not a network with a
parameter set for it but a network with a parameter *implied* by it, and two configurations that
differ in any of these carry two different $\theta_u^\ast$. This is why every evaluation re-learns
it wherever it respawns, and why the value ranges from $-557.67$ to $+12228.42$ across the plane of
TS7 and reaches $+5950.63$ under a flat base world prior at $\Lambda=8$. Those extremes are not
samples from a continuum: they are neighbourhoods of the ray named below, where $\theta_u^\ast$
diverges and changes sign.

**The standing requirement, stated exactly.** §3 requires $\mu_u\neq0$. What Eq. (9.2) actually needs is
$\langle\mu_u,\sum_y c_y\rangle\neq0$, which is strictly stronger: $\mu_u=0$ violates it
automatically, but so would any nonzero $\mu_u$ orthogonal to $\sum_y c_y$. There the leading and
constant coefficients of Eq. (9.2) vanish together, so one root reaches $\theta_u=0$ and the other
diverges, which is the ray taken up below. What $\theta_u=0$ then is depends on the linear
coefficient: a maximizer of $\tilde{F}$ when $3S\lVert\mu_u\rVert^2>\sigma_u\sum_y\lVert c_y\rVert^2$,
a minimizer when the inequality is reversed, and one point of a constant $\tilde{F}$ at
equality. In each case the gradient vanishes at the shared start, so the flow does not leave it. At $\mu_u=\mathbf 1$ the quantity is $-40.9119$ under the default base world prior, and how near the ray the other configurations come is taken up below. The weights in that sum are moreover a **prior over utterances**: the flow averages
the three gradients equally, so the operative quantity is $3\,\mathbb E_{p(y)}[c_y]$ at uniform
$p(y)$, and a non-uniform exposure moves $\theta_u^\ast$ accordingly.

**That uniformity is a stipulation of this phase, and is labelled as one.** It is the same move as
fixing every $\sigma$ at $1$ (TS3, preamble item 3), and for the same reason: a quantity
this phase does not model is set to the value that treats every channel alike (there every connection,
here every utterance), and that value is the one which makes the quantity vanish from
the formula, leaving the bare $\sum_y c_y$ that Eq. (9.3) already writes. Nothing here measures how
far a non-uniform $p(y)$ would move $\theta_u^\ast$; the claim is only that it would.

**What the ensemble contains is stipulated too**, and the two stipulations belong together. This
phase takes the inventory to hold at least one entry $\chi$ together with $\ker\chi$ (TSB §1).
The evaluation's ensemble meets it with *some* and *no*, each the other's kernel; *all* is a further
member, whose kernel, the O corner of TSA §4, is not in the ensemble (TSB §1). Membership does not follow from what a participant was shown: presence in the inventory
follows from exposure somewhere, not from exposure in a particular experiment, and the converse
does not hold. Under the alternatives level the accompanying paper proposes (§5.2.2), each level holds a pair and only a pair of
entries, each the kernel of the other, so the pair would be a **consequence** rather than a stipulation; at this phase it is a stipulation and is written as
one.

The roots of Eq. (9.2) have product $-S/\sigma_u<0$, so whenever $\langle\mu_u,c\rangle\neq0$
there is **exactly one root of each sign**: the maximizer is the one with
$\operatorname{sign}\theta_u^\ast=\operatorname{sign}\langle\mu_u,c\rangle$ and the other is a
minimum, which ascent cannot cross. At $\mu_u=[1,1]$ this is a genuine interior maximum at
$\theta_u^\ast=-28.4375$, with $\lvert\partial\tilde{F}/\partial\theta_u\rvert<10^{-14}$ there
and a margin of $+0.2398$ over the asymptote.

**How near that ray this supplement's own rows come.** The $-40.9119$ above is the *default* base world prior's margin, not a bound on the others. $c_y=B^{\mathsf T}W(\ell_0-\varphi_{L,y})$ depends on $\ell_0$
and, through $\varphi_{L,y}$, on $\theta_L$, so the coupling moves with the base world prior and with $n$
while $\mu_u$ stays at its stipulated value. Under the **flat** base world prior at $\Lambda=8$ and $n=10$ (a row
TS4's report prints) it is $+0.0594$, three orders of magnitude smaller and of the opposite
sign, and varying $n$ alone carries it through zero between $n=10$ and $n=11$, taking
$\theta_u^\ast$ from $+5950.63$ to $-3322.90$. **The ray is reachable without touching $\mu_u$**,
which the requirement as stated above, being about $\mu_u$'s orientation, does not suggest. The
$-557.67$ to $+12228.42$ quoted earlier are neighbourhoods of it rather than points of a continuum.

**And it is harmless, for a reason worth stating precisely.** *Exactly* on the ray there is no
maximizer away from $\theta_u=0$ and `theta_u_stationary_points` refuses it. *Near* it $\theta_u^\ast$ is merely
large: by the constant product just given, a maximizer in the thousands means the other root lies
within $10^{-3}$ of zero and the maximizer is about to change sign through infinity. But
$\varphi_S^\ast$ **converges to a single limit as $\lvert\theta_u\rvert\to\infty$, approached from
both signs** (the branches agree to $2.290\times10^{-6}$ at $\lvert\theta_u\rvert=10^{6}$, a gap
falling like $1/\lvert\theta_u\rvert$), so the readings cross the ray continuously. Across the sign
change both q readings for *some* move monotonically and neither criterion changes status.
**The ray is a pole of $\theta_u^\ast$ and not of anything the evaluation reads off**, and that,
rather than a margin measured at one configuration, is what makes it harmless here. The report
prints all three parts.

**Where the flow is started, and why at zero.** Eq. (20) is integrated from $\theta_u(0)=0$ in every
configuration. Zero is not a neutral default but the one point the root structure makes safe: since
the two roots have opposite signs, zero always lies *between* the minimum and the maximizer, on the
maximizer's rising side, so ascent from it moves toward $\theta_u^\ast$ whatever that sign turns
out to be, and no configuration needs a start chosen for it. The gradient there is exactly
$\langle\mu_u,\sum_y c_y\rangle\big/\big(2\lvert\mathcal Y\rvert\big)$ at
$\sigma_L=\sigma_S$, since $\varphi_u^\ast(0)=\mu_u$ and
$\varepsilon_S(0)=(\ell_0-\varphi_L)/2$ contracts against $b$ to $c_y/2$; at $\mu_u=[1,1]$ that is
$-40.9119/6=-6.8187$, which is the value the learning probe prints at its first update. It is
nonzero by exactly the standing requirement above, so the flow leaves zero at once. A fixed start of $+1$, the value a
constructor default would supply, has no such guarantee: it sits on the far side of the minimum
wherever $\theta_u^\ast<0$, which is the default configuration among many others, and ascent from
it then runs away to $-\infty$ rather than to the maximizer.

At $\theta_u=0$ the network is the **tempered control** of TS4 Part C,
$\varphi_S^\ast=(\ell_0-\varphi_L)/2$, and not the literal listener $q_{\mathrm{lit}}$, which
requires $\sigma_S\to\infty$ as well. The flow therefore begins at a tempered version of the
control and moves away from it; it does not begin at the baseline the mass shift criterion is measured against.

**What the flow shows, and what the closed form supplies.** The flow does not run for a fixed
number of updates and stop; it **halts when its own update falls below a tolerance** (§8.5), and
$\tilde{F}$ is shallow near its maximum, so it halts far short of $\theta_u^\ast$: from
zero at $\tau_\theta=20$, a tolerance of $0.1$ halts after $15$ updates at $\theta_u=-5.285227$,
with the gradient still at $-1.997$ and $\tilde{F}$ rising monotonically throughout. What
the integration establishes is therefore the direction of the flow, the monotone rise, and a
shrinking gradient.

The value of $\theta_u^\ast$ is supplied by Eq. (9.2), which is exact, and cross-checked against an
independent bisection on the reduced gradient (relative gap below $10^{-12}$). The division of
labour is not one of convenience: $\theta_u^\ast$ is the **asymptote** of this flow and carries no
tolerance, which is why it is what the supplement reports, whereas a $\theta_u$ taken *from* the flow
is **realizable** and carries on its face the tolerance it halted at, a quantity this study does
not fix. No result here depends on the flow arriving: TS4 shows that the mass criteria it
reports are met at a $\lvert\theta_u\rvert$ of a few units, which the flow passes within its first
updates and well below where it halts.

**The sign is not free to assume.** $\theta_u$ is an unconstrained real parameter: Bogacz's Eqs. (25)
and (56) supply a gradient and no domain, and his own $\theta^\ast=u/v_p$ takes whichever sign the
data give. Because $\ell_0$ sits in $g_L$ (Eq. 9), $c_y=B^{\mathsf T}W(\ell_0-\varphi_{L,y})$ carries $\ell_0$
with a positive sign against $\varphi_L$ with a negative one, which puts
$\sum_y\langle\mu_u,c_y\rangle$ at $-40.912$ and the maximizer at $-28.437$. The sign is a
consequence of that placement, not a choice: were both signs reversed the maximizer would be
$+28.437$. A search bracketed on $\theta_u>0$ reports, in consequence, a
divergence that is an artefact of the bracket and not a property of the model.

This is **not** a departure from Bogacz. His Eq. (25) model diverges identically at $v_p=0$: with his
own Exercise 1 numbers ($u=2$, $\Sigma=1$) the optimum is $\theta^\ast=u/v_p$, so $v_p=3$ gives
$0.667$, $v_p=1$ gives $2.0$, and $v_p=0$ gives none. **$v_p\neq0$ is an unstated premise of his worked example's finite
optimum**, which takes $v_p=3$; his rule, Eq. (25), remains defined at $v_p=0$. §3's $\mu_u\neq0$ is
the same premise stated, and it is a stipulation of this implementation, not a requirement of the
construction.

**What pins $\theta_u$ here is not what pins $\theta$ there, and the difference runs in our favour.**
In Bogacz's scalar model $\theta v_p=u$ is solvable for any $u$ once $v_p\neq0$, so at $\theta^\ast$
*both residuals vanish* and $F=0$: it is **exact solvability** that identifies $\theta$. Our $\theta_u$ is
one scalar facing $c\in\mathbb R^m$, so $\theta_u\mu_u=c$ would need $c\parallel\mu_u$, a coincidence
of measure zero, and here $\cos(\mu_u,c)=-0.986,\,-0.414,\,-0.167$ for the three utterances. The
residuals stay far from zero at the optimum ($\lVert r_S\rVert=22.5,\,15.8,\,22.5$, and
$\tilde{F}=-420.209$ rather than $0$). Promoting $\theta_u$ to the matrix of §8.4 would not
repair this: one $\theta_u$ is shared across utterances, so zeroing all three at once would require
$c_{\textit{no}}=c_{\textit{some}}=c_{\textit{all}}$, and those differ by up to $21.58$.

$\theta_u$ is identified regardless, because Eq. (9.1) is a ratio of quadratics and not a residual to
be zeroed: it trades fit against the cost of the terminating prior, $\lVert\varphi_u-\mu_u\rVert^{2}$, and that trade has
an interior optimum whenever $\langle\mu_u,c\rangle\neq0$. The argument therefore has a **weaker premise and a wider reach** than Bogacz's, since it never asks the generative model to be able to fit the
situation level at all. What $\mu_u\neq0$ buys is not exact solvability but a nonzero
$\langle\mu_u,c\rangle$: a cost of the terminating prior that $\theta_u$ has something to trade against.

We therefore claim **global** convergence for $(\varphi_S,\varphi_u)$ and, for $\theta_u$, convergence
of $\tilde{F}$ together with convergence to a stationary point that is only guaranteed
**local**, since $\tilde{F}$ is not concave. The division matches Bogacz's in form only. He
argues that $\varphi$ converges to values maximizing $F$ once the error nodes are faster (his §6),
but makes no concavity claim, and his running example, $g(v)=v^2$, would not support one; for
parameters he gives the values at which the expected change vanishes, since his are updated after
every observation and never converge (his §2.4).

---

### <a id="appb-locality" name="appb-locality"></a>Locality

Bogacz states two constraints in his Introduction:

> **Local computation.** A neuron performs computations only on the basis of the activity of its input
> neurons and synaptic weights associated with these inputs (rather than information encoded in other
> parts of the circuit).
>
> **Local plasticity.** Synaptic plasticity is only based on the activity of pre-synaptic and
> post-synaptic neurons.

**The sum over $y$ is not a locality matter.** No equation the network integrates contains
$\sum_y c_y$. Eq. (20) is evaluated at one presented utterance, after the fast subsystem has
equilibrated, from the two local factors $\varphi_u$ and $\langle\varepsilon_S,b\rangle$; the sum is
an accumulation across successive presentations, and appears only in the closed-form analysis of
where the accumulated flow settles. The implementation batches the three for numerical convenience,
but the batching is not load-bearing: updating once per presentation instead, one local update of a third the size
three times per cycle, reaches the same fixed point to within $3\times10^{-4}$: the two trajectories
differ by $2.7\times10^{-3}$ after $1{,}000$ cycles ($\theta_u=-14.48$) and by $1.8\times10^{-4}$ after
$10{,}000$ ($\theta_u=-22.46$), and after $400{,}000$ the per-presentation flow sits $2.8\times10^{-4}$ from
$\theta_u^\ast$. What the sum carries is an assumption about **exposure**, not about circuitry: the
ensemble must be visited within one $\tau_\theta$, at the frequencies $p(y)$ that weight it.

This is where the parallel with $\sigma$ stops being exact, and the difference is worth stating
because it marks where a later phase would be felt. $\sigma$ is a variable of the implementation
with a default of $1$, so a precision-bearing phase changes defaults. $p(y)$ is **not a variable at
all** (it is implicit in the batched sum), so a frequency-bearing phase would have to add a weight
vector, and this per-presentation check, the one place the ensemble is visited an utterance at a
time, is where that addition would show.

**Eq. (20) itself is the real question, and it has nothing to do with alternatives.** The forward
weights from the $u$ level to the $S$ level are $M=\theta_u B\in\mathbb R^{K\times m}$. Were $M$ free, as
Bogacz's $\Theta$ of Eq. (56) is, each entry would update as
$\dot M_{kj}\propto\varepsilon_{S,k}\varphi_{u,j}$: one error neuron times one state neuron, Hebbian,
and local without further comment. We have instead tied all $K\times m$ entries to a single scalar
times a fixed $B$, so moving $\theta_u$ requires pooling the local products across every one of them.
That is **weight sharing**: the update of a single parameter reads products formed at synapses on
several different neurons, which is what the constraint of local plasticity quoted above forbids.
The ranking therefore inverts against expectation: **Bogacz's full matrix is local, and it
is our scalar restriction that needs defending.**

**The commitment: $b$ is a single projection.** We take $b$ to be the fixed spatial profile of one connection, one projection whose terminal field on the $S$ population
has shape $b$ and which pools error back through that same fixed profile, and *not* $K$ independently modifiable synapses sharing a gain. $\theta_u$ is the gain of that
projection as a whole, applied at the $\varphi_u$ unit: the unit's output $\theta_u\varphi_u$ is
distributed through $b$, and its ascending input is pooled through the same $b$ into
$\langle\varepsilon_S,b\rangle$ before the gain is applied, which is the order Eq. (19) writes. The
plastic quantity is therefore a gain of the projection rather than a synaptic weight. That extends
Bogacz's statement of local plasticity, made for synapses, and is a commitment of this phase.
Unit-wide multiplicative factors are established, as in synaptic scaling (Turrigiano et al., 1998) and
gain modulation (Salinas & Thier, 2000), but those are driven by activity level or modulatory input,
not by the product Eq. (20) requires. Under that reading $\langle\varepsilon_S,b\rangle$ is a single signal physically present at a
single synapse, $\varphi_u$ is that synapse's presynaptic activity, and Eq. (20),
$\tau_\theta\dot\theta_u=\varphi_u\langle\varepsilon_S,b\rangle$, is a product of pre- and
post-synaptic activity: Hebbian, and local in Bogacz's sense.

Nothing extra is assumed for plasticity that inference did not already require. Eq. (19) reads
$\tau_\varphi\dot\varphi_u=-\varepsilon_u+\theta_u\langle\varepsilon_S,b\rangle$, so the $\varphi_u$
neuron already receives the pooled $\langle\varepsilon_S,b\rangle$ as dendritic input: **local
computation** already obliges that signal to exist as a physical quantity, and local plasticity then
gets it for free. Bogacz reasons the same way about his own $\theta$, which likewise sits on two
connections at once:

> "the rule also satisfies the constraint of local plasticity … as $\phi$ fully determines $h(\phi)$,
> so the change in weight is fully determined by the activity of pre-synaptic and post-synaptic
> neurons."

Our $b$ extends that argument from two connections to $K$, on the same grounds.

**The price.** This is what forecloses the matrix case of §8.4 as a *physical* generalization: the
scalar is what makes the projection single, and the single projection is what makes Eq. (20) local.

**A free matrix is local, but has no maximizer.** Were the $u\to S$ weights a free
$M\in\mathbb R^{K\times m}$, $\varphi_u$ would enter $F$ only through the prediction
$M\varphi_u$ and the cost of the terminating prior, $\lVert\varphi_u-\mu_u\rVert^{2}$. For any invertible
$C\in\mathbb R^{m\times m}$ with $C\mu_u=\mu_u$, the substitution
$(M,\varphi_u)\mapsto(MC^{-1},C\varphi_u)$, applied for every utterance at once, leaves every
prediction unchanged and turns the cost of the terminating prior into $\lVert C(\varphi_u-\mu_u)\rVert^{2}$. At $m>1$,
$\mu_u$ fixes one direction of $\mathbb R^m$ and no more. Take $C$ to be the identity on $\mu_u$ and
$c\,I$ on its orthogonal complement: as $c\to0$ the cost of the terminating prior falls wherever a settled $\varphi_u$
departs from $\mu_u$ off its ray, so $\tilde{F}$ rises strictly, while the columns of
$MC^{-1}$ off that ray grow as $1/c$. $\tilde{F}$ therefore has no maximizer in $M$ unless
every settled $\varphi_u$ lies on $\mu_u$'s ray, and learning drives $M$ off to infinity. The scalar
$\theta_u$ admits only $C=cI$, which fixes $\mu_u$ only at $c=1$, so the degeneracy does not arise:
$\mu_u$ anchors the one direction the scalar has. This is the second reason for the scalar, beside the
single projection: it gives $\theta_u^\ast$ a value the configuration fixes (Eq. 9.2).

**What fails at $m>1$.** At $m=1$, Eq. (20) reads $\varphi_u\langle\varepsilon_S,b\rangle$: one
presynaptic activity, one pooled error signal, one synapse. At $m>1$ the same gradient is

$$\frac{\partial F}{\partial\theta_u}
=\sum_{j=1}^{m}\varphi_{u,j}\big\langle\varepsilon_S,b_j\big\rangle.
\tag{9.4}$$

Every summand is itself a legitimate Hebbian product, formed where column $j$ meets the error field.
**The violation is the sum.** $\theta_u$ is one scalar gaining all $m$ columns, so moving it requires
the whole of Eq. (9.4), and the $j$-th synapse holds $\varphi_{u,j}$ and
$\langle\varepsilon_S,b_j\rangle$ and nothing else: the remaining $m-1$ terms are formed at synapses
on other neurons. A synapse cannot read them, which is what the constraint of local plasticity
forbids.

The single-projection commitment does not reach this case. It licenses pooling across the $K$
terminals of *one* projection, and it does so because Eq. (19) already obliges
$\langle\varepsilon_S,b\rangle$ to exist as one signal at one site. Nothing obliges the sum over $j$
to exist anywhere, so at $m>1$ the pooling is across $m$ sites and the argument gives out. At $m=1$
the sum has one term and the question does not arise, which is why Eq. (20) is stated there.

**A relay does not repair it.** The natural repair is Bogacz's move in his §5: put the quantity a
rule needs into one neuron's activity. Here that means a descending relay of $K$ units,
$r=B\varphi_u$, each forming $\sum_jB_{kj}\varphi_{u,j}$ in its own dendrite, with $\theta_u$ moved
onto the relay's projection to $\varepsilon_S$. The update then reads $\langle\varepsilon_S,r\rangle$.
But $\langle\varepsilon_S,r\rangle=\sum_j\varphi_{u,j}\langle\varepsilon_S,b_j\rangle$, which is
Eq. (9.4) again, and no unit receives it: the ascending path delivers $\langle\varepsilon_S,b_j\rangle$
to each $\varphi_{u,j}$ separately. The relay's projection runs from $K$ units to $K$ units, so a gain
shared across it is shared across synapses on different neurons, which is the weight sharing defined
above. And the sum the relay relocates, the forward prediction, was already local computation, since
each error unit sums its own afferents. A relay therefore makes nothing local that was not local
already. The relay was implemented and is retired; it moves no number.

**The departure, stated.** At the $m=2$ this implementation runs, the update of $\theta_u$ is not
local, and this phase does not repair it. What would remove it is one opposition per level, with one
utility dimension, $m=1$, which the accompanying paper proposes as its alternatives level (§5.2.2);
TSA shows why $m=1$
cannot serve the present three-member inventory at one level.

---

### <a id="appb-alternative-spaces" name="appb-alternative-spaces"></a>Alternative spaces

§3 fixes $E_y$ by the utterance entry alone, with no reference to an alternatives space. Since
$\theta_u^\ast$ depends on $\sum_y c_y$, the two appear to be in conflict. They are not, but the reason commits the model to a position, so it is stated rather than assumed.

**At inference there is no conflict whatever.** With $\theta_u$ held fixed, Eqs. (15)–(16) at
utterance $y$ involve $c_y$ and nothing else: reconstructing $\varphi_u^\ast$ from $c_y$ alone
reproduces the full fixed point exactly, to $0$ at double precision. One utterance in, one belief out; no
other entry is consulted, and §3's claim holds exactly.

**At learning, $\theta_u$ does see the utterance set**, through exposure and substantially:

| exposure | $\theta_u^\ast$ |
|---|---|
| *no* | $-11.2844$ |
| *some* | $-44.1766$ |
| *all* | $-65.7004$ |
| *no*, *some* | $-24.7250$ |
| *no*, *all* | $-19.1053$ |
| *some*, *all* | $-48.3901$ |
| all three | $-28.4375$ |

A factor of nearly six separates the single-utterance optima.

**But this is not an alternatives set in the sense the neo-Gricean literature uses.** Grice (1975, pp. 45–46)
states maxims and requires of an implicature only that it be capable of being worked out, though it
may in fact be intuitively grasped (p. 50); he does not say by what process. It is the neo-Gricean
formalizations that make alternatives a *within-trial* comparison: a lexical scale supplies the competitors
(Horn, 1972), and what the speaker declined to say is used, on that occasion, to strengthen what was
said (Gazdar, 1979; Levinson, 2000; Sauerland, 2004). The strengthening step is not uniform across
those accounts, and nothing here needs it to be: Gazdar (1979) derives directly the
strong inference that the speaker is certain the stronger alternative is false (as reported by
Sauerland, 2004, p. 369). Sauerland (2004, pp. 383, 388) derives in the first instance the weak
inference that the speaker is not certain of the stronger alternative, and reaches its negation only
by a further step. Levinson (2000, p. 36) takes the negation itself as the default. What they share is the
*occasion*: on all of them a listener hearing *some* consults what *all* would have conveyed
**on this trial**. What
$\theta_u$ holds is a *cross-trial average*, one shared weight, shaped by the frequencies at which
the entries have been met and consulted identically whatever is heard. No two entries are compared at any moment: $\theta_u$ is one scalar, updated from signals averaged across
presentations. At $m=1$ there is moreover no anatomy in which such a comparison could take place: one
projection, one scalar, one pooled error signal. At $m=2$ the update is not local (*Locality*), but it
is still one scalar averaged across trials.

The position this commits us to is that any implicature reaching the belief through $\theta_u^\ast$
is **conventionalized rather than computed**, lexicalized into a weight by exposure and not derived
online from a reasoning step. That is a substantive claim. What the neo-Gricean (Horn, 1972;
Sauerland, 2004; Geurts, 2010), grammatical (Chierchia, 2004; Chierchia et al., 2012)
and probabilistic (Frank & Goodman, 2012; Goodman & Frank, 2016) accounts share, whatever else
divides them, is that the strengthening is *computed on the occasion of use* from a set of
alternatives. What does the computing differs sharply, being pragmatic reasoning about the speaker for the
first, compositional rules or a covert exhaustification operator applying in the parse of that very
utterance for the second, and
recursive Bayesian inference over a literal listener for the third, but all three put the
alternatives inside the trial. Ours is not computed at the occasion at all, but read off a weight.
Levinson's (2000) default generalized implicatures are the nearest neighbour, a default doing less online work than a full derivation, but a default is still keyed to an alternatives set at the
utterance, and Levinson holds a GCI to be a defeasible inference and not a part of conventional
meaning, where $\theta_u^\ast$ is a single scalar keyed to nothing but exposure frequency and, once
learned, not defeasible within the trial at all. The position should be argued rather than
inherited. It also bounds what the present
architecture can deliver: within-trial alternatives would require a mechanism that compares entries
inside a single inference pass, and Eq. (20) is not one.

<a id="codeb" name="codeb"></a>

**Code.** [`src/pcsr/reports/appb_gain.py`](../src/pcsr/reports/appb_gain.py) prints what this unit quotes, to [`results/appb_gain.txt`](../results/appb_gain.txt).
