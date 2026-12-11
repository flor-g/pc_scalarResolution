## <a id="appa" name="appa"></a>TS8: the utterance level and the threshold $\theta_L$

*Code: `src/pcsr/reports/appa_threshold.py` · Output: `results/appa_threshold.txt` · Run: `python -m pcsr run appa`*

**Realizing $E_y$ on the grid: the threshold $\theta_L$.** The scale on which Eq. (5) defines the
entries is the closed interval $[0,1]$. The network carries the state in logit coordinates (Eq. 1),
and $\operatorname{logit}$ is asymptotic at $s=0$ and $s=1$, so it is a bijection only on the **open**
interval $(0,1)$: the two endpoints at which Eq. (5) anchors *no* and *all* have no $\zeta$ coordinate.
Realizing $E_y$ on the grid consequently requires a threshold $\theta_L>0$, under which

$$E_{\textit{no}}\mapsto\{\zeta>-\theta_L\},\qquad
E_{\textit{some}}\mapsto\{\zeta\le-\theta_L\},\qquad
E_{\textit{all}}\mapsto\{\zeta<\theta_L\}.
\tag{8.1}$$

**$g_y$, and $\theta_L$ as its generative weight.** $g_y$ maps lexical content to word form. Write
$A\in\mathbb R^{|\mathcal Y|\times K}$ for a fixed profile matrix, one projection per word-form unit,
as $b$ is one projection at the $S$ level (§3), and let $W$ be the quadrature measure of Eq. (3). Then

$$\hat\varphi_y=g_y(\varphi_L)=\theta_L\,A W\varphi_L.
\tag{8.2}$$

This is $\Theta h(\varphi)$ with $\Theta=\theta_L A$ and $h=\mathrm{id}$: the form of $g_S$ (Eq. 10)
with the direction reversed, $g_S$ expanding $\mathbb R^m$ into a field where $g_y$ contracts a field
onto the $|\mathcal Y|$ word-form units. $A$ is fixed and $\theta_L$ is the whole of the parameter,
exactly as $B$ is fixed and $\theta_u$ is the whole of the parameter in $g_S$.

The three fields $\Lambda\chi_y(\theta_L)$ of Eq. (8.1) are linearly independent under $W$ (their Gram
matrix has rank $3$), so an $A$ exists for which $g_y$ returns the observed word form exactly at each
clamp. Under it Eq. (8) is a *consequence*, as §4 states, rather than a stipulation.

**The free energy this appendix differentiates.** Eq. (13) drops the $y$ level on the grounds that
$r_y\equiv0$ contributes nothing. That is true of the term's *value* and not of its *gradient*: a term
pinned at zero by a clamp still has a derivative in the parameter that would move it off the clamp.
Read literally, Eq. (13) gives $\partial F/\partial\theta_L=0$ identically, which is the right number at this phase, for the wrong reason, and with no direction attached to it. What is differentiated
below is Eq. (13) with the $y$ level restored:

$$F=-\frac{\lVert r_y\rVert^{2}}{2\sigma_y}
-\frac{\lVert r_L\rVert^{2}}{2\sigma_L}
-\frac{\lVert r_S\rVert^{2}}{2\sigma_S}
-\frac{\lVert r_u\rVert^{2}}{2\sigma_u}
-\tfrac12\big(\lvert\mathcal Y\rvert\log\sigma_y+K\log\sigma_L+K\log\sigma_S+m\log\sigma_u\big)+C,
\qquad r_y=\varphi_y-\theta_L\,AW\varphi_L .
\tag{8.3}$$

Here $\lVert r_y\rVert^{2}$ is the ordinary squared norm on $\mathbb R^{\lvert\mathcal Y\rvert}$
(Eq. 4), as $\lVert r_u\rVert^{2}$ is on $\mathbb R^m$; the two field norms remain those of Eq. (2).
The $y$ level contributes one $\log\sigma$ per component on the same rule as the other three, hence
$\lvert\mathcal Y\rvert$ and not $K$.

**Eq. (8.3) is not a different model, which is why TS3 may state Eq. (13) as it does.** $r_y$
depends on $\varphi_y$, $\theta_L$ and $\varphi_L$, and on nothing below $\varphi_L$. So the restored
term is constant in $x=(\varphi_S,\varphi_u)$, leaving §8's concavity,
uniqueness and convergence results untouched together with every closed form of §6, and at the
clamp its value is $0$, so
$F$ takes the same numbers everywhere the implementation evaluates it. The truncation loses
exactly one thing, and it is the thing this appendix needs: the direction $\theta_L$ would move in.

**Its gradient, and its flow.** Differentiating Eq. (8.3) in the gain of Eq. (8.2), with
$\partial r_y/\partial\theta_L=-AW\varphi_L$ and $\varepsilon_y=r_y/\sigma_y$ on the rule of
Eq. (14),

$$\tau_{\theta_L}\dot\theta_L=\frac{\partial F}{\partial\theta_L}
=\frac{1}{\sigma_y}\,r_y\cdot AW\varphi_L
=\varepsilon_y\cdot AW\varphi_L\,,
\tag{8.4}$$

The right-hand side is the error below times the activity above, and each of its terms is a product of pre- and
post-synaptic activity of the form of Bogacz's Eq. (25). $\theta_L$ takes a time
constant of its own at the slow end of the model's one ordering,
$\tau_\varepsilon\le\tau_\varphi/(4\lambda_{\max}(H))\ll\tau_\varphi\ll\tau_\theta$ (TS3
commitment 7), beside $\theta_u$. Eq. (8.4) involves no normalization across the word-form units, which would be a further
non-locality, but it does sum over them, which the paragraph closing *$\theta_L$ enters twice* below takes up. Note that Eq. (8.4) is the partial through the gain alone; $\theta_L$'s second appearance, in
the threshold that builds $\chi_y$, is taken up under *$\theta_L$ enters twice* below.

Eq. (8.4) vanishes identically while $\varepsilon_y\equiv0$ (Eq. 8). **$\theta_L$ is therefore fixed because $\varphi_L$ is clamped and $A$ is calibrated to the clamps, not by stipulation**, and unclamping $\varphi_L$ sets it running (§4). Until then it is carried as a fixed
quantity with a variational quantity's status.

**$\theta_L$ enters twice.** It is the gain of Eq. (8.2) and, through Eq. (8.1), the threshold building
$\chi_y$ and so the clamp itself, which makes it the only parameter of the model appearing in both the
generative map and the observation model. That is what identifies it: $\theta_L\,AWX(\theta_L)=I$, with $X$ the matrix of clamped fields $\Lambda\chi_y$ of Eq. (4), is a
fixed-point equation in $\theta_L$, and any departure from it leaves an $\varepsilon_y$ for Eq. (8.4)
to act on.

Each term of Eq. (8.4) is local, as shown under Eq. (8.4). **Eq. (8.4) as a whole nevertheless does not satisfy the
locality constraint for the three-member inventory stated here**: $\theta_L$ gains all $\lvert\mathcal Y\rvert$ rows
of $A$, so the sum runs over products formed at $\lvert\mathcal Y\rvert$ different word-form units; this is the same
violation Eq. (9.4) states for $\theta_u$ at $m>1$, and a relay would not resolve it, for the reason TS9 gives for $\theta_u$. On the other hand, under the alternatives level which the accompanying paper proposes
(§5.2.2), each level would carry two lexical entries, and if each pair is carried by a single
log-odds unit, as that proposal has it, Eq. (8.4) has a single term and the question does not arise.

**$n$: the denotation of $\theta_L$.** A threshold at $\varsigma(-\theta_L)$ commits the predicate to
a finest distinguishable quantity. Let the predicate resolve $n$ atoms, so that the scale carries
$n+1$ quantities, the counts $k=0,\dots,n$ at proportions $s_k=k/n$, with resolution $1/n$. The
**Voronoi cell** of a count is the band of width $1/n$ about it, the proportions closer to that count
than to any other. **This phase stipulates** that the region each entry leaves open is the Voronoi cell
of the count it anchors, $s_0$ for *no* and $s_n$ for *all*, symmetrically at both ends. Since
$\varsigma$ is strictly increasing, that fixes the threshold uniquely: the cell's boundary lies half a
cell from the endpoint, so

$$\varsigma(-\theta_L)=\frac{1}{2n}
\qquad\Longleftrightarrow\qquad
\theta_L=\log(2n-1),
\qquad n=\frac{e^{\theta_L}+1}{2},
\tag{8.5}$$

and Eq. (8.1) then excludes precisely the states lying outside the cell of the count each entry
anchors. Eq. (8.5) gives $\theta_L$ its denotation: **$n$ is the number of atoms the predicate
resolves**. It also settles how a threshold can serve as the gain of Eq. (8.2): $e^{\theta_L}=2n-1$, so
$\theta_L$ is a *log*-gain, and since $\zeta=\operatorname{logit}s$ is a log-odds coordinate,
translating by $\theta_L$ in $\zeta$ is multiplying by $e^{\theta_L}$ in odds. $\theta_L$ is
multiplicative on the odds scale and appears as a location in $\zeta$ only because $\zeta$ is
logarithmic. At the canonical $n=10$, $\theta_L=\log19=2.9444$ and $\varsigma(-\theta_L)=0.05$.

*$\theta_L$ is semantic.* Three consequences follow.

First, this design predicts that **exact zero is not distinguished** from proportions below half an atom; if the
language user's resolution is the architecture's, natural language shares that limit. There is no resolution limit
without a finite set to resolve, and a predicate over $n$ atoms cannot distinguish "none" from "fewer
than half an atom". *No* means *below the resolution limit*, which is what a finite perceptual system
can mean by it. Eq. (5) states the semantics; Eq. (8.1) states what a system of finite granularity does
with it. I invite the reader to have their own judgment on whether this prediction is a desideratum, as one might
intuitively think zero is representable. However, it is useful to distinguish representation from imagination per induction.

Second, $\theta_L$ grows like $\log 2n$, so the grid must leave $E_{\textit{no}}$ some unexcluded
node: the implementation requires $\theta_L<Z$ for grid half-width $Z$ (§1, where $Z$ is
distinguished from $K$ as the grid parameter that is not an accuracy parameter), i.e.
$n<(e^{Z}+1)/2=202.21$, capping $n$ at $202$ when $Z=6$ ($\theta_L=5.99894$; $n=203$ gives
$6.00389$ and is rejected). Sharpness is bounded by the semantics rather than free. **The same inequality has a second
consequence, and it is not a cap.** $\theta_L<Z$ leaves the cell of *all* an extent of
$Z-\theta_L$, so $n$ and $Z$ set its two ends between them: raising $n$ lifts the near end,
widening the grid pushes the far one out. §1 states what follows for a statistic read over it.

*The gradable case: the same formula, a different source for $n$.* A gradable predicate supplies
no count, so $\theta_L$ needs a different source. It does not need a different *formula*, and it
does not need a different name. Read Eq. (8.5) back to what it asserts: the threshold sits at half
the scale's resolution, and for a counted predicate the resolution happens to be $1/n$ because $n$
equally spaced atoms is what generates it. Where nothing counts, $n$ is **the number of
distinguishable steps the scale affords** (the reciprocal of a just-noticeable difference, expressed
as a fraction of the scale), and Eq. (8.5) is read with a real $n$ rather than an integer
one. The two cases differ in where $n$ comes from, not in the formula: a count where one exists, a
resolution reciprocal where it does not. Nothing in §§4–8 changes, since $\theta_L$ enters only
through $\chi_y$ and Eq. (8.2), and neither asks where it came from. The grid cap above covers both
readings unchanged: $n<202.21$ bounds distinguishable steps whether or not they are countable
things, so a resolution finer than about half a percent of the scale is unrepresentable on the
default grid.

**What fixes $n$ is not settled here, and does not need to be.** This phase *stipulates* $n$, at the
canonical $10$ above, and models no predicate whose atoms are unstable, so nothing it reports turns
on an answer. Two readings of what a resolution could mean are available and they are not
equivalent. A resolution constant in $s$, a fixed absolute discrimination width, is what the
counting case supplies, since atoms are equally spaced in the proportion. A resolution constant in
$\zeta$ is the Weber-type alternative, a fixed ratio in odds, and it is the one the coordinate of
Eq. (1) is natural for: $\zeta$ is a log-odds scale and $\theta_L$ is already a log-gain, so a
constant-in-$\zeta$ resolution would make $\theta_L$ a step count rather than a function of one.
The two disagree most near the endpoints, which is exactly where Eq. (8.1) places the boundaries.
This appendix states both and reserves its position between them.

**A later phase does not fix $n$ either; it reads it off.** Where $\varphi_L$ is unclamped, $n$ is
not a parameter to be stipulated but a **read-out of a learned $\theta_L$**, through Eq. (8.5) run
backwards. Eq. (8.4) says why this phase cannot do that: $\theta_L$'s gradient vanishes identically
while $\varepsilon_y\equiv0$, so nothing here learns it. That reframes the question rather than
answering it: not *which* resolution rule is right, but what exposure would have to teach
$\theta_L$, which is where §9.2's dense-scale extension reconnects.

**What $n$ does to what the evaluation reports.** The report runs all four criteria of TS4
at every combination of $n$ on the ladder, both lexical strengths and all four base world priors, and
prints the status of each beside the quantity it tests. Three things do not move. The three
$\chi_y$ keep rank $3$ at every $n$, so TSA's count of thresholds, and with it $m=2$, is
unaffected. The mode shift criterion is met in a single row of the whole table, under *skewed low*
at $\Lambda=8$ and $n=201$: on this sweep the mode of $\varphi_S^\ast$ almost always sits *above* the mode of $\ell_0$, whatever the mass criteria report. And $n=1$ remains the only degenerate case (there
$\theta_L=0$ and the entries for *some* and *all* coincide, which the constructor refuses), while
$n=2$ is admitted with two distinct thresholds. The separation between the $\kappa_y$ is best
near $n=15$, and the implementation's $n=10$ sits near that maximum.

**What does move, and how far.** The mass shift criterion changes status somewhere on the ladder in
every one of the eight $(\Lambda,\ell_0)$ blocks. The mass position criterion does not: under $N(0,1)$
and under *skewed low* at $\Lambda=8$ it is met at every rung. Where it does change, the mode
position criterion changes at the same $n$, and the two return the same status in every row of the
table but one: *flat* at $\Lambda=8$ and $n=2$, where the mode of $\varphi_S^\ast$ lies outside the cell of *all* while more than half the mass lies inside it.

Two qualifications belong with any of this, and neither is visible in a status column. The first is
magnitude. Under the default $N(0,1)$ base world prior at $\Lambda=8$ the mass shift reaches its threshold only
after falling from $+1.017\times10^{-1}$ at $n=2$ to $-7.593\times10^{-7}$, so what changes status
there is the sign of a quantity that has decayed to nothing; under *skewed high* at $\Lambda=512$
the same criterion changes status while the quantity is $-9.546\times10^{-2}$. Those are not findings
of the same weight, and the table is meant to be read with its printed quantities and not by its
statuses alone. The second is that a ladder **brackets** rather than locates: two rungs with
different statuses place the change somewhere between them, and no rung is a measurement of where it
happens.

**Granularity and lexical strength are not separable.** Where a criterion changes status depends on
$\Lambda$. The mass shift criterion changes at $n=50$ under three of the base world priors at $\Lambda=8$ and by
$n=15$ or $n=10$ under all four at $\Lambda=512$; the mass position criterion, met throughout the
$\Lambda=8$ ladder under $N(0,1)$, instead fails at $n\le5$ when $\Lambda=512$. $\theta_u^\ast$ is
not monotone in $n$ either, and under the flat base world prior at $\Lambda=8$ it is not even bounded: the
coupling $\langle\mu_u,\sum_y c_y\rangle$ the report prints beside it changes sign twice along the
ladder, and since the two roots of Eq. (9.2) have the constant product $-S/\sigma_u$,
$\theta_u^\ast$ diverges exactly where that coupling vanishes. That is TS9's degenerate ray,
and it is reached here by varying $n$ alone. So the granularity a predicate resolves is not a unit
convention that the rest of the evaluation is invariant to. The report prints it; this appendix states
it and draws nothing from it.

**The cell of *all* has two ends, and $n$ fixes only one of them.** The cell runs from $\theta_L$ to
the grid's cut at $+Z$, so its width in log-odds is $Z-\theta_L$. Everything above moves the lower
end by varying $n$. The half-width moves the upper end, and it is stipulated in the same way:
TS3 Sec. 1 separates it from the node count $K$, which is an accuracy parameter that the
specification check reports converging, whereas Eq. (1) carries the state onto the whole of
$\mathbb{R}$ and cutting it at $\pm Z$ bounds the state space instead. The report runs a second
ladder over $Z$ at fixed node spacing, so that truncation is varied and resolution is not, and
reports the same four criteria and the same plane over it.

**What the second ladder shows, stated and not interpreted.** The four criteria change status along
it as they do along the ladder in $n$, and the mechanism is visible in the column beside them: the mode of $\varphi_S^\ast$ moves up the scale as $Z$ grows, because the basis $B$ is orthonormalized
under the grid's own measure and so is rebuilt whenever the grid is. That mode is the mode position criterion's own left-hand side. Under the flat base world prior at $\Lambda=512$ it crosses the start of the
cell of *all* between $Z=6$ and $Z=7$, which is where the two mass criteria stop being met. The plane
block counts the same thing cell by cell, including the two counts that condition on $\ell_0$ not
already meeting a position criterion. Because the dependence enters through $B$, it sits below the
criteria rather than in them. Eq. (24)'s limit doubles the field's component in the span of $B$, a
projection taken under the grid's own measure on $[-Z,Z]$, so no restatement of a criterion over
$\varphi_S^\ast$ removes it. A projection under a measure fixed independently of $Z$ would remove
it, and would give up the orthonormality $B^{\mathsf T}WB=I$ on which the scalar form of
Eqs. (9.1)–(9.2) rests.

**The two cautions of the $n$ ladder carry over unchanged**, and one is added. A ladder brackets a
change rather than locating it, and a change of status may be the sign flip of a quantity that has
already decayed to nothing. The addition is that a count conditioned on the baseline failing is
bounded above by the shift count, since a belief that falls below half of what the baseline held
above half has fallen, so the conditioned counts cannot outlast the shift criterion along this
ladder. As with $n$, the report prints all of it and this appendix draws nothing from it.

**The least $n$ at which the mode position criterion is met.** A ladder brackets a change of status, and the report's last block locates one: the least $n$ at which, under *some*, the mode of $\varphi_S^\ast$ lies outside the cell of *all*. The block runs every $n$ from $2$ to $40$, at four lexical strengths with $Z=6$ and at three further half-widths with $\Lambda=512$, under Part D's four base world priors and TS5's delta-like base world prior, and it marks a least $n$ at which an entry of the lexicon does not hold. At $\Lambda=512$ and $Z=6$ the least $n$ reads $7$, $8$, $7$, $8$ and $10$, and every entry holds at each of them. Under Part D's four base world priors the least $n$ is no larger at a smaller $\Lambda$ ($5$, $7$, $5$, $7$ at $\Lambda=128$) and is larger at a larger $Z$ ($10$, $12$, $10$, $12$ at $Z=7$); under the delta-like base world prior the least $n$ at a smaller $\Lambda$ is larger, and an entry does not hold there. In no setting is the criterion, once met, unmet at a larger $n$ that was run. Below the least $n$ at $\Lambda=512$ and $Z=6$, from $n=3$ to $n=6$, the literal listener's mode meets the criterion under each of Part D's four base world priors and the mode of $\varphi_S^\ast$ does not; under the default base world prior $P(\text{all}\mid\textit{some})$ reads $0.9999$ at $n=4$, $0.4259$ at $n=7$ and $0.0088$ at $n=10$. The report prints it, and this appendix draws nothing from it.

**Finding the mode by comparing neighbours.** The mode criteria of TS4 read the node where
$\varphi_S^\ast$ is largest, and the block after the half-width ladder reports whether, under *some*, that node can be
found without a comparison across the grid. A node larger than both its neighbours is a local
maximum; a run of equal values counts once, at its first node, as the argmax breaks ties. The block
runs Part D's nine rows (the four base world priors at $\Lambda=8$ and at $\Lambda=512$, and TS5's delta-like base world prior) along both ladders of this appendix and at three node counts, and TS7's plane at every half-width. In every one of those configurations $\varphi_S^\ast$ has a
single local maximum, so the mode is the one node that exceeds its neighbours; $\ell_0$ has a single
local maximum too, so the mode shift criterion, $k^\ast<k_0$, is the sign of $\ell_0$'s slope at
that node; and both neighbour rules return the argmax's answer throughout. The single local maximum is measured and not shown. A control makes the limit concrete: $\mathrm{Beta}(1,\beta)$ base world priors, which the evaluation does not use, put their mode inside the region *some* excludes, $s<1/2n$, once
$\beta$ is large, and at $\Lambda=8$ the $\mathrm{Beta}(1,64)$ and $\mathrm{Beta}(1,256)$ base world priors give two local maxima, while at $\Lambda=512$ each gives one. Whether reading the mode is an operation
the network itself must perform is not taken up here.

**A third axis: the node count.** TS3 §1 calls $K$ an accuracy parameter, and the
specification check reports $\mathbb E[s]$ converging as $K$ is refined. The report's last block asks
the same of the four criteria, with $Z$ held at $6$ so that only the spacing moves. On the grid the
all-region is the nodes at $\zeta\ge\theta_L$; under the grid's trapezoidal weights (`build_grid` in `grid.py`) the first
of them carries the interval down to the midpoint with the node below it, and the block prints that
midpoint, the region's lower edge on the grid, against $\theta_L$ at every $K$. Toward finer grids,
Part D's nine rows keep all four statuses at every $K$ from $101$ to $1601$, while
$P(\text{all}\mid\textit{some})$ moves (the delta-like row reads $0.4351$ at $K=101$ and between
$0.3625$ and $0.4248$ on the finer grids). TS7's plane moves by a few cells: the mass
conjunction holds in $33$, $36$, $36$ and $34$ and the mode conjunction in $13$, $15$, $15$ and $15$
at $K=101$, $201$, $401$ and $801$, seven cells change status in some column, and the mode
conjunction stays inside the mass conjunction at every $K$. The fine grids' own agreement, $K=401$
against $801$, is the floor the coarser grids are read against. Toward coarser grids, agreement with
$K=801$ stays near that floor ($119$ to $121$ of $121$ per column) down to $K=81$ ($117$ to $120$), and at $K=61$ only $33$ of Part D's $36$
statuses agree. Below that the counts do not fall steadily with $K$; they sort by the sign of the
lower-edge column. Where the edge lies below $\theta_L$ the mass conjunction shrinks as the gap grows,
and holds nowhere from $K=21$; where it lies $0.056$ above, the mass conjunction holds in $32$ to $39$
cells at every such rung, and agreement there still falls as the spacing grows. The smooth mask, run
as a control, softens the pattern without removing it. This suggests a lower bound on $K$ without
establishing one, since the ladder does not separate where the nodes fall against $\theta_L$ from
how finely they resolve the field. The report prints it, and this appendix draws nothing further from
it.

<a id="codea" name="codea"></a>

**Code.** [`src/pcsr/reports/appa_threshold.py`](../src/pcsr/reports/appa_threshold.py) prints what this unit quotes, to [`results/appa_threshold.txt`](../results/appa_threshold.txt).
