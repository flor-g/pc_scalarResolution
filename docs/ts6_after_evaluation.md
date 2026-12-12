## <a id="ts6" name="ts6"></a>TS6: notes after the evaluation

*Code: `src/pcsr/reports/ts6_probes.py` · Output: `results/ts6_probes.txt` · Run: `python -m pcsr run ts6`*

Two matters that belong after the evaluation rather than inside the specification: why the model's
expressiveness depends on the utility basis dimension in a way its convergence proofs do not,
and a report on the settings of $\mu_u$ probed.

---

### <a id="ts6-parta" name="ts6-parta"></a>Part A. the utility basis dimension $m$

TS3 refers to this part. Every result in Sec. 8 is stated for arbitrary fixed $B$ and arbitrary
$m$, and no proof there constrains the choice; what follows is about what the model can *express*.

*The model's expressive power is sensitive to the column size of $B$.* The $u$ level's only access
to the lexical field is through the $m$ **lexical projections**

$$\kappa_y=B^{\mathsf T}W\varphi_{L,y}\in\mathbb R^m,
\tag{29}$$

so two utterances whose projections coincide are indistinguishable to that level, however different
their exclusion sets. $m$ is therefore a substantive commitment.

**The letter is $\kappa$ and not $c$.** TS9 writes
$c_y=B^{\mathsf T}W(\ell_0-\varphi_{L,y})$ for the vector that enters the closed forms of
Eqs. (15)–(16) and the stationarity equation Eq. (9.2). Both are vectors in $\mathbb R^m$ and both
would naturally be called "the projections", so they are given different letters here. They differ by
an utterance-independent offset,

$$c_y=B^{\mathsf T}W\ell_0-\kappa_y,\qquad B^{\mathsf T}W\ell_0=[\,0,\;-18.5996\,]
\tag{30}$$

at the settings used throughout. The parity argument below turns on $\kappa_y$, because $\ell_0$
contributes the same amount to every entry and therefore cannot separate them; everything in
TS9 turns on $c_y$.

#### <a id="ts6-m1-degenerate" name="ts6-m1-degenerate"></a>$m=1$ is degenerate

The three exclusion sets of Eq. (5) are built from a single pair of thresholds
$\pm\theta_L$. (The endpoints $s=0,1$ lie outside the open interval and carry no quadrature mass, so they
are represented as the neighbourhoods $|\zeta|\ge\theta_L$; $\theta_L$ is semantic, and
TS8 gives its denotation.) Their pairwise differences are consequently very symmetric:

$$\chi_{\textit{all}}-\chi_{\textit{some}}=\mathbb 1_{(-\theta_L,\,\theta_L)},
\qquad
\chi_{\textit{no}}-\chi_{\textit{all}}=\mathbb 1_{(\theta_L,\,\infty)}-\mathbb 1_{(-\infty,\,-\theta_L)}.
\tag{31}$$

The first is an interval symmetric about the origin; the second is a mirror-image pair carrying
opposite signs. On a grid symmetric about $\zeta=0$, therefore, **any single basis function of definite
parity annihilates one of them**. An odd $b$ gives $\langle\chi_{\textit{all}}-\chi_{\textit{some}},
b\rangle=0$ and cannot separate *some* from *all*; an even $b$ gives
$\langle\chi_{\textit{no}}-\chi_{\textit{all}},b\rangle=0$ and cannot separate *no* from *all*. The
identities are exact, and the argument is one about parity rather than about any particular profile:
$\zeta$, $\zeta^3$ and $\sin\zeta$ all collapse $\{\textit{some},\textit{all}\}$, while $\zeta^2$,
$|\zeta|$ and $\cos\zeta$ all collapse $\{\textit{no},\textit{all}\}$.

The consequence reaches past the $u$ level. That level is the only site in the chain at which an
implicative reading could be computed, since $\varphi_L$ carries the lexical entry and no other quantity does.
With $m=1$ and a basis of definite parity, two of the three utterances receive *identical* utility
states, at every $\theta_u$, $\Lambda$ and $\mu_u$. Their beliefs still differ, since Eq. (15) carries
$\ell_0-\varphi_L$ into $\varphi_S^\ast$ without passing through the $u$ level; what is lost is the
utility level's purchase on the pair, so the contrast between them no longer depends on $\theta_u$.
TSA §6 measures that independence and records it as Eq. (A.3).

A profile of no definite parity escapes the argument and does separate all three, but it confounds
into one coordinate the two things a basis can do to a log-density, which Part B §2 separates as
tilt and width. The implementation therefore takes $m=2$, the least the parity argument permits.
Its two columns are a linear and a quadratic profile in $\zeta$: the linear one separates *no* from
$\{\textit{some},\textit{all}\}$ and the quadratic separates *some* from
$\{\textit{no},\textit{all}\}$, so all three utterances receive distinct projections. Dropping the
constant column is deliberate, since a constant direction shifts $\varphi_S$ uniformly and is invisible to
the read-out (Eq. 12), so it would consume a degree of freedom without affecting the belief.

Since $m=2$, the terminating prior is an ordered pair $\mu_u=(\mu_{u,1},\mu_{u,2})\in\mathbb R^2$, one
weight per basis direction. Part B below reads what each component does.

---

### <a id="ts6-partb" name="ts6-partb"></a>Part B. probe report on the terminating prior $\mu_u$

Six settings of $\mu_u$ run against the network of `network.py`. The configuration is held fixed
throughout: Gaussian base world prior, $\Lambda=8$, $\theta_L=2.9444$ ($n=10$), $m=2$,
every $\sigma=1$, $K=101$, and $\theta_u$ **held at $1$ as a control**. Holding it is the point of
the report: $\theta_u^\ast$ is itself a function of $\mu_u$ (TS9), so a table at each
setting's own $\theta_u^\ast$ mixes $\mu_u$'s direct path into $\varphi_S$ with its path through
the learned parameter, and only a fixed $\theta_u$ isolates the first. The invariance of §1 holds at
*any* fixed value, and $1$ is chosen for legibility, not because the model sits there; it does not,
and it does not start there either, since the flow starts at $\theta_u(0)=0$. Every table below is
therefore reported twice, once at the control and once with $\theta_u^\ast$ re-learned for each
setting, and the two readings are different in kind. Every quantity below is evaluated in closed form (Eqs. 15-16, exact by
§8.6), so no integration step enters. Reported statistics are as defined at Eqs. (25)-(27). The base world prior is grid-renormalized, as `network.py` renormalizes it.

#### <a id="ts6-1" name="ts6-1"></a>1. The structural result

$\mu_u$ is a **pure common-mode shift**. It translates all three beliefs together and can
move no contrast between them.

From Eq. (16), and writing $S=\sigma_L+\sigma_S$, $G=B^{\mathsf T}WB$:

$$\frac{\partial\varphi_u^\ast}{\partial\mu_u}
=\Big(I+\tfrac{\sigma_u\theta_u^2}{S}G\Big)^{-1},
\qquad
\frac{\partial\varphi_S^\ast}{\partial\mu_u}
=\frac{\sigma_L\theta_u}{S}\,B\Big(I+\tfrac{\sigma_u\theta_u^2}{S}G\Big)^{-1}.
\tag{32}$$

Neither expression contains $\varphi_L$, and $\varphi_L$ is the only utterance-dependent
quantity in the model. At the settings above ($\sigma=1$, $\theta_u=1$, $G=I$, $S=2$) this
collapses to

$$\frac{\partial\varphi_S^\ast}{\partial\mu_u}=\tfrac13 B,
\tag{33}$$

so raising $\mu_{u,j}$ by one unit adds exactly $\tfrac13 b_j$ to the settled log-density, *the same field for every utterance*. Eq. (33) is the control's coefficient. At the default's own
$\theta_u^\ast=-28.4375$ the same expression gives $-0.0351$, so a unit of $\mu_{u,j}$ then adds
$-0.0351\,b_j$: about a tenth of the size and of the opposite sign, because the $\theta_u^2$ in the
denominator of Eq. (32) grows faster than the $\theta_u$ in its numerator. Whatever $\mu_u$ does
directly, learning makes it an order of magnitude weaker and turns it around. Verified numerically to within $10^{-14}$ (the report).

The consequence is exact and worth stating as a test rather than a remark: the differences
$\varphi_S^\ast(u_1)-\varphi_S^\ast(u_2)$ are **bit-identical** across all six settings,
agreeing to within $10^{-14}$, which is roundoff and not a tolerance.

**At fixed $\theta_u$, $\mu_u$ therefore moves no contrast between utterances**, and this is a
measurement, not a reading. The qualifier is necessary: $\theta_u^\ast$ depends on $\mu_u$
(TS9), so once $\theta_u$ is learned, $\mu_u$ reaches contrasts through it. Sweeping
$\mu_u=v\,[1,1]$ from $v=0.2$ to $v=3.0$ carries $\theta_u^\ast$ from $-143.2577$ to $-8.8983$, and
with it $\max\lvert\varphi_S^\ast(\textit{all})-\varphi_S^\ast(\textit{some})\rvert$ from $5.8608$
to $5.8152$, a movement of $0.8\%$ that is nevertheless more than twelve orders of magnitude
above the roundoff, below $10^{-14}$, measured at fixed $\theta_u$. The report measures the same thing across the six
settings rather than along a ray: re-learning $\theta_u^\ast$ for each of them moves the $\varphi_S$
contrasts by $3.19\times10^{-2}$, against less than $10^{-14}$ at fixed $\theta_u$. The
tables in this report are the control, and the learned tables beside them are the model.

**What the structural result does not settle.** The mass shift criterion reported in TS4 Part C is not a contrast between
utterances: $\Delta_y$ compares one utterance's belief against its own literal listener
$q_{\mathrm{lit},y}$ (Eq. 37), and it is a $q$-mass (Eq. 27), nonlinear in $\varphi_S$. The
invariance above therefore does not transfer to it, and measurement confirms that it does not:
across the same six settings at $\theta_u=1$, $\Delta_{\textit{some}}$ runs $+0.0080$ to $+0.0109$
and $\Delta_{\textit{all}}$ runs $-0.3598$ to $-0.2914$, each varying by more than a fifth of its
own size, while the $\varphi_S$ contrasts stay bit-identical throughout. With $\theta_u^\ast$
re-learned per setting the same two quantities run $+0.0008$ to $+0.0009$ and $-0.4514$ to
$-0.4641$: the spread in $\Delta_{\textit{some}}$ collapses by an order of magnitude, and what the
learned network shows is not a $\mu_u$ effect but its absence. So §1 does
not settle in closed form whether $\mu_u$ is worth sweeping for an implicature under that criterion.
What it does settle is narrower and still worth having: $\mu_u$ moves nothing the model represents *about the relation between* utterances.
§4 makes that argument in full.

#### <a id="ts6-2" name="ts6-2"></a>2. What each position of the ordered pair does

The two basis columns have **definite and opposite parity**, which is what makes $m=2$ able
to separate all three utterances at all (Part A):

| | parity | $\langle\mathbf 1,b_j\rangle$ | $b_j(-6)$ | $b_j(0)$ | $b_j(+6)$ | shape |
|---|---|---|---|---|---|---|
| $b_1$ | **odd** | $\lvert\cdot\rvert<10^{-16}$ | $-0.500$ | $0.000$ | $+0.500$ | monotone ramp |
| $b_2$ | **even** | $\lvert\cdot\rvert<10^{-15}$ | $+0.645$ | $-0.323$ | $+0.645$ | symmetric "U" |

**Position 1: $\mu_{u,1}$ sets TILT.** Adding $\tfrac13b_1$ is adding a monotone ramp in
$\zeta$, which slides log-density from one end of the scale to the other. It moves every
utterance in the *same* direction and leaves spread essentially untouched.

**Position 2: $\mu_{u,2}$ sets WIDTH.** Adding $\tfrac13b_2$ raises both tails and lowers
the centre, pushing $q$-mass outward. It moves each utterance *away from the centre*, so its
effect on $\mathbb E[s]$ has opposite sign for beliefs sitting below and above $s=0.5$.

Both readings are the control's. At a learned $\theta_u^\ast$ the coefficient is $-0.0351$ rather
than $+\tfrac13$, so each effect runs backwards and at about a tenth of the size: tilt still tilts
and width still widens, but a positive $\mu_{u,1}$ now lowers the scale rather than raising it. The
sign of $\mu_u$ is invisible altogether under learning, for a reason §6 makes exact: the network
re-learns $\theta_u^\ast(-\mu_u)=-\theta_u^\ast(\mu_u)$, and the product $\theta_uB\mu_u$ that
reaches $\varphi_S$ is unchanged, so $\mathbb E[s]$ at $-v$ equals $\mathbb E[s]$ at $+v$ exactly
(relative gap $0.0$ in every row the report prints).

**The two entries share one scale.** Each is a coefficient on an orthonormal column, so
$\theta_u\mu_{u,j}b_j$ is a log-density field of quadrature norm $\theta_u\lvert\mu_{u,j}\rvert$:
a unit of either adds the same amount of log-density, distributed differently. One unit of
$\mu_{u,1}$ buys $1.00$ nat of end-to-end tilt; one unit of $\mu_{u,2}$ buys $0.97$ nats of
tail-minus-centre. The entries are therefore commensurable, which is what licenses the isotropic
default $[1,1]$ despite the two meaning different things.

Against the fields it competes with, $\mu_u$ is small:

| $\lVert\ell_0\rVert$ | $\lVert\varphi_L\rVert$ (*no*, *all*) | $\lVert\varphi_L\rVert$ (*some*) | $\lVert\mu_u\rVert$ |
|---|---|---|---|
| $30.34$ | $23.92$ | $13.99$ | $1.41$ |

At the control's $\theta_u=1$ the terminating prior sits some $21\times$ below $\ell_0$ in norm,
and $\varphi_u$ is accordingly set by $\varepsilon_S$ from below rather than by $\mu_u$ from above.
That reading belongs to the control and does not survive learning: the field that terminates the
chain is $\theta_uB\mu_u$, not $\mu_u$, and at $\theta_u^\ast=-28.4375$ its norm is $40.2167$,
$1.33\times$ the norm of $\ell_0$ rather than a twenty-first of it. What stays true at either value
is why the degeneracy at $\mu_u=0$ (§5, TS9) needed a closed-form analysis to detect: at
$\theta_u=1$ the quantity whose vanishing destroys identifiability is an order of magnitude below
everything around it, and no reading of the tables would have shown it.

**The midpoint of both scales is $0$, which TS3 §3 forbids.** Each effect inverts under
$\mu_{u,j}\to-\mu_{u,j}$, and since $\varphi_S^\ast$ is affine in $\mu_u$ (§1) a signed pair
straddles the zero value exactly:

$$\varphi_S^\ast(+v\,e_j)+\varphi_S^\ast(-v\,e_j)=2\,\varphi_S^\ast(0),
\tag{34}$$

verified to within $10^{-14}$ for $j=1,2$ and $v\in\{0.25,0.5,1,2\}$ (the report), again at the
$\theta_u=1$ control. Under learning the identity cannot even be posed: its right-hand side needs
$\varphi_S^\ast(0)$, and at $\mu_u=0$ there is no $\theta_u^\ast$ to evaluate it at (TS9).
What the learned sweep shows instead is the symmetry, $\theta_u^\ast(-v)=-\theta_u^\ast(+v)$ and
identical beliefs at $\pm v$. Reading $\mathbb E[s]$ across the sweep at the control separates the
two shapes cleanly:

| entry | $v$ | *no* $(-v)$ | *no* $(+v)$ | *some* $(-v)$ | *some* $(+v)$ | *all* $(-v)$ | *all* $(+v)$ |
|---|---|---|---|---|---|---|---|
| $\mu_{u,1}$ | $0.5$ | 0.2573 | 0.2713 | 0.5328 | 0.5401 | 0.7287 | 0.7427 |
| $\mu_{u,1}$ | $2.0$ | 0.2371 | 0.2932 | 0.5217 | 0.5511 | 0.7068 | 0.7629 |
| $\mu_{u,2}$ | $0.5$ | 0.2693 | 0.2592 | 0.5360 | 0.5369 | 0.7307 | 0.7408 |
| $\mu_{u,2}$ | $2.0$ | 0.2843 | 0.2438 | 0.5348 | 0.5383 | 0.7157 | 0.7562 |

$\mu_{u,1}$ moves all three utterances the same way, up for $+v$ and down for $-v$. $\mu_{u,2}$
moves *no* and *all* in opposite directions, outward from the centre for $+v$ and inward for $-v$.

Zero being both the natural centre and the forbidden value is a property of the architecture rather
than an inconvenience: a tonic node carrying weight zero terminates nothing, so the chain has to end
in a commitment. Bogacz's $v_p$ carries the same requirement, never tested at zero. A sweep of
$\mu_u$ should therefore be symmetric about zero with zero excluded, and §6 does it on that shape, which turns out to remove rather more than a point.

#### <a id="ts6-3" name="ts6-3"></a>3. The six settings

| $\mu_u$ | $\mathbb E[s]$ *no* | *some* | *all* | $\mathrm{sd}(s)$ \| *some* | *all*−*some* | *some*−*no* |
|---|---|---|---|---|---|---|
| $[0,0]$ *(degenerate; see §5)* | 0.2643 | 0.5364 | 0.7357 | 0.2309 | $+0.1993$ | $+0.2722$ |
| $[0,1]$ | 0.2541 | 0.5373 | 0.7459 | 0.2327 | $+0.2086$ | $+0.2833$ |
| $[1,0]$ | 0.2785 | 0.5438 | 0.7496 | 0.2306 | $+0.2058$ | $+0.2653$ |
| $[1,1]$ **(default)** | 0.2683 | 0.5448 | 0.7597 | 0.2324 | $+0.2149$ | $+0.2765$ |
| $[1,2]$ | 0.2580 | 0.5459 | 0.7699 | 0.2342 | $+0.2239$ | $+0.2879$ |
| $[2,1]$ | 0.2830 | 0.5523 | 0.7729 | 0.2320 | $+0.2206$ | $+0.2693$ |

Computed by the report at $n=10$ ($\theta_L=2.9444$) and $\theta_u=1$, the control; the row
$[0,0]$ is retained only as the degenerate reference $\mu_u$ may not take.

The report prints the same six settings at their own $\theta_u^\ast$ beside this table, and the two
read differently. The learned $\theta_u^\ast$ swings from $-35.993$ to $+127.940$ across the five
admissible settings, and yet $\mathbb E[s]$ under *some* moves only between $0.5671$ and $0.5692$,
against the $0.5373$ to $0.5523$ the control spreads over. The $[0,0]$ row has no learned
counterpart at all: the report prints it as degenerate rather than as a number, since no
$\theta_u^\ast$ exists there. So the axes read below are the control's; under learning $\mu_u$ is
nearly inert, and the tilt and width it buys are spent on $\theta_u^\ast$ instead.

Reading the two axes out of the table, holding the other position fixed:

**Tilt**, read along $[0,1]\to[1,1]\to[2,1]$, gives *no* $0.2541\to0.2683\to0.2830$, *some*
$0.5373\to0.5448\to0.5523$, *all* $0.7459\to0.7597\to0.7729$. Every utterance rises, by
$\approx\!+0.0075$ per unit for *some*. Spread is nearly static ($0.2327\to0.2324\to0.2320$).
This is a location effect.

**Width**, along $[1,0]\to[1,1]\to[1,2]$: *no* $0.2785\to0.2683\to0.2580$ (falls), *all*
$0.7496\to0.7597\to0.7699$ (rises), and spread grows monotonically
($0.2306\to0.2324\to0.2342$). The two extreme utterances move in *opposite* directions,
outward from the centre, which is the signature of a width change rather than a shift and the
behaviour the even parity of $b_2$ predicts.

#### <a id="ts6-4" name="ts6-4"></a>4. Why we do not read the contrast drift as a pragmatic effect

The last two columns drift: the *all*$-$*some* figure ranges $0.1993$–$0.2239$, a spread of
$0.0246$ on a mean of $0.2122$, or about 12% of its own size. That is large enough that it cannot be
waved past, which is why the argument below is made in full. Whether a movement of that kind
counts as a pragmatic effect is not something this project has settled, so what follows is an
argument rather than a classification.

The premises are three, and the first two are measurements rather than judgements.

1. Across the six rows, the only quantity that varies is $\mu_u$, with $\theta_u$ held at $1$ as
   the control of Part B's preamble. The argument below is about that table; at each setting's own
   $\theta_u^\ast$ the drift it explains is an order of magnitude smaller, and premise 2 fails, so
   §6 takes the learned case up separately.

2. The differences $\varphi_S^\ast(u_1)-\varphi_S^\ast(u_2)$ are invariant to $\mu_u$ to
   within $10^{-14}$ (§1), which is roundoff. Whatever the model represents about the relation
   *between* utterances is therefore bit-for-bit unchanged across the table.

3. $\mathbb E[s]$ (Eq. 25) is a nonlinear functional of $\varphi_S$: a softmax, then $\varsigma$.
   Adding one and the same field to three different read-outs consequently moves their means by
   three different amounts.

Premises 1 and 2 leave the nonlinearity of premise 3 as the only available source of the drift, and
since premise 2 is exact to machine epsilon it is not merely the *likeliest* source but the only
one available at any size, this one included. We therefore do not think the drift should be read as
a pragmatic effect: it is a property of the statistic we chose to report, and the model computed no
corresponding change in how it relates the three utterances.

**What the argument does not establish.** This claim presupposes that a pragmatic effect ought to show up as a
contrast in $\varphi_S$, and not in a summary of $\varphi_S$ alone. Someone who located pragmatic content directly in $\mathbb E[s]$, or in
some other functional of the read-out, could read the same six rows differently, and nothing measured
here would contradict them. The argument also does not make a claim about whether the model produces a
pragmatic effect anywhere *else*.

The practical consequence is the same either way, and is the reason the section exists: the table
should not be read without §1 beside it, because the columns move for a reason that has nothing to do
with $\mu_u$ acting on the utterances differently.

#### <a id="ts6-5" name="ts6-5"></a>5. Disposition

$\mu_u$ is fixed at $[1,1]$. It **cannot** be $0$: the terminating contribution $\theta_u B\mu_u$
would vanish for every $\theta_u$, leaving $\theta_u$ unidentifiable (TS3 §3, TS9).
At $\mu_u=0$ the terminating level stops regularizing $\theta_u$ altogether.

Nothing is stipulated about $\varepsilon_u$ by this choice: Eq. (11) gives $r_u=\varphi_u-\mu_u$, so
the terminating error unit reports the offset of the utility state from $\mu_u$, which Eq. (19) then
opposes. This is Bogacz's $v_p$ prior, and $\mu_u\neq0$ is his premise as much as ours.

Two things this probe does **not** settle. It says what the two components of $\varphi_u$ do
to the belief, but not whether $m=2$ is *sufficient* as well as necessary, since Part A establishes necessity by a parity argument, within bases of definite parity, and leaves sufficiency open. (The *shape* of the sweep is settled in
§6, which replaces the six lattice points with the plane.) And it generalizes no
further than $\mu_u$. What $\mu_u$ shares with $\ell_0$ is a position in the closed forms rather than a term in $g_S$, which
carries neither of them, since $\ell_0$ sits in $g_L$ (Eq. 9): $\mu_u$ enters Eq. (16) as the terminating prior and $\ell_0$ enters
Eqs. (15)–(16) only inside the combination $\ell_0-\varphi_L$, and $\varphi_S^\ast$ is affine in
each with an utterance-independent coefficient. That is why neither can move a $\varphi_S$ contrast. The
property is theirs alone: every other quantity touching an utterance-dependent one can move a
contrast, and measurably does: $\Lambda$ and $\theta_L$ through $\chi_y$, the variances through the weighting of $\varphi_L$
against $\ell_0$ in Eq. (15), $B$ through the lexical projections $\kappa_y$ of Eq. (29), and the slow parameter
$\theta_u$ through $B\varphi_u$. Note that $\theta_u$ is *not* a fixed quantity: it is
variational on the slow timescale (Eq. 20), and belongs in this list for its effect, not its
status.

#### <a id="ts6-6" name="ts6-6"></a>6. The sweep on the shape the constraints license

The six settings above are lattice points in one quadrant, which is the wrong shape for this
parameter on three counts. $\mu_u$ lives in $\mathbb R^2$, so a sweep of it is a sweep of a *plane*.
The excluded set is not a point: TS3 §3 requires $\mu_u\neq0$, and TS9 sharpens that to
$\langle\mu_u,\sum_y c_y\rangle\neq0$, which is a requirement on **direction** and removes two whole
rays. And the pair $(\theta_u,\mu_u)$ carries an exact symmetry, so half the plane is redundant.
The report sweeps it in polar coordinates, at five radii and twelve directions.

**The symmetry, first, because it halves the work.** $\varphi_u^\ast$ solves
$(I+\sigma_u\theta_u^2G/S)\,\varphi_u^\ast=\mu_u+\sigma_u\theta_u c/S$. The matrix sees only
$\theta_u^2$, so $(\theta_u,\mu_u)\mapsto(-\theta_u,-\mu_u)$ negates the right-hand side, sends
$\varphi_u^\ast\mapsto-\varphi_u^\ast$, and leaves $g_S=\theta_u B\varphi_u^\ast$, and therefore $\varphi_S^\ast$, untouched:

$$\varphi_S^\ast(\theta_u,\mu_u)=\varphi_S^\ast(-\theta_u,-\mu_u),
\tag{35}$$

verified to within $10^{-14}$ over the whole sweep. So the plane need only be covered at one sign
of $\theta_u$; the other sign is a reflection, not a second experiment. It shows up directly in the
sweep as $\theta_u^\ast(\text{angle}+180^\circ)=-\theta_u^\ast(\text{angle})$, exact down the table.

**The excluded rays.** At the settings here $\sum_y c_y=[+9.1191,\,-50.0310]$, so
$\langle\mu_u,\sum_y c_y\rangle=0$ on the two rays at $10.33^\circ$ and $190.33^\circ$. Approaching
them, $\theta_u^\ast$ diverges: at $r=1$ the sweep reads $127.94$ at $0^\circ$ against $23.40$ at
$90^\circ$, and at $r=0.25$ it reads $514.17$ at $0^\circ$. That is TS9's requirement made visible: what
$\mu_u\neq0$ excludes is a point, what identifiability actually excludes is a direction, and the
default $\mu_u=[1,1]$ sits $34.67^\circ$ from the nearer ray. That margin is a property of this
$\ell_0$ and this $\Lambda$, since $\sum_y c_y$ moves with both.

**What the plane confirms and what it adds.** At the fixed $\theta_u=1$ of the control the $\varphi_S$ contrast is
invariant over all sixty settings to within $10^{-14}$, so the
six-row result of §1 was a sample of a plane-wide fact. What varies is $\theta_u^\ast$, and it varies by a factor of $90$ across the
plane, from $5.729$ at $r=4,\,90^\circ$ to $514.17$ at $r=0.25,\,0^\circ$; the *all*$-$*some*
contrast it carries ranges $13.6510$ to $13.9242$. Set against less than $10^{-14}$
at fixed $\theta_u$, that is the whole of $\mu_u$'s reach: it touches the utterances through the slow
parameter and by no other route.

<a id="ts6-code" name="ts6-code"></a>

**Code.** [`src/pcsr/reports/ts6_probes.py`](../src/pcsr/reports/ts6_probes.py) prints what this unit quotes, to [`results/ts6_probes.txt`](../results/ts6_probes.txt).
