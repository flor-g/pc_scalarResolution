## <a id="appc" name="appc"></a>TSA: how many utility directions an inventory needs

*Code: `src/pcsr/reports/appc_utility_basis.py` · Output: `results/appc_utility_basis.txt` · Run: `python -m pcsr run appc`*

TS6 Part A shows that $m=1$ is
degenerate and takes $m=2$ as the bare minimum. That leaves open what fixes the number in general:
whether $2$ is a fact about this inventory of three, or about the architecture. This appendix
answers that, and the answer is neither: it is a fact about the **thresholds**, and $m=2$ is the
least that retains every direction of the entries' span, because the scale has two ends. That is a
rationale for $m=2$ rather than a proof that no other architecture could serve: separation alone
can be had with one column of no definite parity (§9).

Throughout, $\Lambda$ is factored out of the projections, since $\varphi_L=\Lambda\chi_y$ makes it a
common scalar. The two indicators $\chi_{\textit{no}}=\mathbb 1[\zeta>-\theta_L]$ and
$\chi_{\textit{all}}=\mathbb 1[\zeta<\theta_L]$ are reflections of each other on a grid symmetric
about $\zeta=0$.

---

### <a id="appc-1" name="appc-1"></a>1. Two readings of the criterion, which come apart

Eq. (29) says the $u$ level reaches the lexicon only through
$\kappa_y=B^{\mathsf T}W\varphi_{L,y}=\Lambda\,B^{\mathsf T}W\chi_y$, since
$\varphi_{L,y}=\Lambda\chi_y$ by Eq. (6). Every $\kappa$ tabulated in this appendix is written
**per unit $\Lambda$**, that is as $B^{\mathsf T}W\chi_y$, so that the entries carry the geometry
of the exclusion sets and not the strength of the lexicon; TS6's report prints the same quantities at
the default $\Lambda=8$ and its numbers are eight times these ($\pm9.11909$ against the
$\pm1.13989$ below). Nothing in the argument depends on the scale, since every requirement below is a
statement about distinctness or collinearity, both invariant under a positive factor.
Two requirements can be asked of $B$, and they are not the same requirement:

- **Separation.** The $\kappa_y$ are pairwise distinct, so no two utterances are confused at the $u$
  level. This is Part A's criterion.

- **Spanning.** The projection $B^{\mathsf T}W$ is injective on the space the $\chi_y$ span modulo
  the constant, so nothing the lexicon can express is invisible to the $u$ level. The word is used
  in this sense throughout the appendix. The columns of $B$ are smooth profiles and do not
  themselves span the step-shaped $\chi_y$: projecting a $\chi_y$ onto them leaves a residual, and
  what spanning requires is only that no direction of $\operatorname{span}\{\chi_y\}/\langle\mathbf 1\rangle$
  be lost in the projection.

Spanning implies separation and not conversely. Section 7 below exhibits the gap; until then the
two agree.

### <a id="appc-2" name="appc-2"></a>2. Complementation costs nothing

$E_{\textit{some}}$ is the complement of $E_{\textit{no}}$, so $\chi_{\textit{some}}=\mathbf 1-\chi_{\textit{no}}$.
Part A drops the constant from $B$ deliberately, since a constant direction shifts $\varphi_S$
uniformly and is invisible to the read-out (Eq. 12), so $\langle\mathbf 1,b_j\rangle=0$ for every
column, and

$$E_{y'}=[0,1]\setminus E_y\quad\Longrightarrow\quad
\kappa_{y'}=B^{\mathsf T}W(\mathbf 1-\chi_y)=-\kappa_y .
\tag{A.1}$$

Complementation is **negation** in projection space, not a new direction. Two consequences run
through everything below: a complementary pair costs no dimension at all, and it is the *easiest*
kind of pair to separate, since $\kappa$ and $-\kappa$ are antipodal and every functional that sees
one sees the difference doubled.

**The same holds on any domain of the scale.** Eq. (A.1) uses one fact about the basis,
$\langle\mathbf 1,b_j\rangle=0$. Suppose a pair of entries partitions a domain $D$ of the scale rather
than the whole of it, so that $\chi_{y'}=\chi_D-\chi_y$, and the columns of a basis are taken
orthogonal to $\chi_D$ in place of $\mathbf 1$, $\langle\chi_D,b_j\rangle=0$. Substituting $\chi_D$
for $\mathbf 1$ in Eq. (A.1) then gives $\kappa_{y'}=B^{\mathsf T}W(\chi_D-\chi_y)=-\kappa_y$, and
nothing else in the derivation changes. Such a pair also costs no dimension, and a single column
with $\langle\chi_y,b\rangle\neq0$ separates it. The result therefore holds at every level of a
cascade whose levels are complementary pairs, each on the domain the level above it leaves. No such
cascade is built in this codebase.

### <a id="appc-3" name="appc-3"></a>3. The count is thresholds, not utterances

With $t$ distinct cut points the scale is divided into $t+1$ intervals; every $\chi_y$ is a union of
them, so the $\chi_y$ span at most $t+1$ dimensions including the constant, hence

$$\dim\operatorname{span}\{\chi_y\}\big/\langle\mathbf 1\rangle\;\le\;t .
\tag{A.2}$$

Here $t=2$, at $-\theta_L$ and $+\theta_L$, and the reason is Eq. (8.1): the scale's two
endpoints have no $\zeta$ coordinate, and *no* is anchored at $s=0$ while *all* is anchored at $s=1$.
There is one threshold per end, and **two ends give two thresholds and $m=2$**, which is the whole
of the coincidence.

$m=2$ is moreover exactly right rather than merely sufficient. Solving for what $B$ cannot see, in
coordinates on the intervals:

| cuts | intervals | dim of the unseen subspace | an unseen direction |
|---|---|---|---|
| $\{-\theta_L,+\theta_L\}$ | 3 | 1 | $[1,\,1,\,1]$ |
| $\{-\theta_L,0,+\theta_L\}$ | 4 | 2 | $[-0.325,\,1.000,\,-0.974,\,0.298]$, orthogonal to the constant |

At two thresholds the only thing $m=2$ misses is the constant, which the read-out misses
too, so nothing is lost. Part A's parity argument is the symmetric instance of this count: with the cuts at
$\pm\theta_L$ the two-dimensional space splits into one even and one odd direction, so a single $b$ of
definite parity spans exactly half of it.

### <a id="appc-4" name="appc-4"></a>4. A fourth utterance: the complement of *all*

Consider adding a word with $E=\{1\}$, true everywhere except $s=1$, that is *not all*. By the
pattern of Eq. (8.1) it maps to $\chi=\mathbb 1[\zeta\ge\theta_L]=\mathbf 1-\chi_{\textit{all}}$, verified exactly. By
Eq. (A.1) its projection is $-\kappa_{\textit{all}}$, and the four utterances land on the corners of a
rectangle about the origin:

| | $\kappa_{y,1}$ (tilt) | $\kappa_{y,2}$ (width) |
|---|---|---|
| *no* | $+1.13989$ | $-0.72098$ |
| *some* | $-1.13989$ | $+0.72098$ |
| *all* | $-1.13989$ | $-0.72098$ |
| *not all* | $+1.13989$ | $+0.72098$ |

All four are distinct, so **$m=2$ still suffices at $\lvert\mathcal Y\rvert=4$**, and the two pairs of contradictories, *no* against *some* and *all* against *not all*, sit at opposite
corners. The rank confirms that nothing was added:
$\operatorname{span}\{\chi_{\textit{no}},\chi_{\textit{some}},\chi_{\textit{all}}\}$ has rank $3$,
adjoining $\chi_{\textit{not all}}$ leaves it at $3$, and adjoining $\mathbf 1$ leaves it at $3$ again, since $\mathbf 1=\chi_{\textit{no}}+\chi_{\textit{some}}$ was already inside.
Modulo the constant the rank is $2$. The fourth word introduces no threshold, so by Eq. (A.2) it cannot introduce a
dimension.

*An aside worth recording.* $E=\{1\}$ is the **O corner of the Aristotelian square**, the vertex
that is not lexicalized as one word (Horn, 1972, as reported by Katzir & Singh, 2013). Under this model, the gap
is not representational: the O corner is exactly as expressible as the other three and costs the
architecture nothing. Whatever explains the gap, nothing here supplies a reason for it.

### <a id="appc-5" name="appc-5"></a>5. Inventories of two, and the parity each demands

Dropping one utterance leaves three inventories. Each needs only **one** dimension to separate, since two points always admit a
separating functional, but *which* direction is forced, and the answer differs:

| inventory | thresholds | span mod $\mathbf 1$ | odd $b_1$ | even $b_2$ |
|---|---|---|---|---|
| *no*, *some* | 1 | 1 | $2.27977$ | $1.44196$ |
| *no*, *all* | 2 | 2 | $2.27977$ | **collapses** ($6.9\times10^{-18}$) |
| *some*, *all* | 2 | 2 | **collapses** ($6.9\times10^{-18}$) | $1.44196$ |

Read in Part B §2's vocabulary, where $b_1$ is **tilt** and $b_2$ is **width**:

- *no* and *all* differ by *which end of the scale*, an odd difference, and want tilt.

- *some* and *all* differ by *middle versus both ends*, an even difference, and want width.

- *no* and *some* are complementary, so by Eq. (A.1) either direction serves; this is the only
  inventory with no parity constraint, and also the only one whose span drops to $1$, since dropping
  *all* removes the $+\theta_L$ threshold outright.

Hence the general statement, of which Part A is the instance:

> Within bases whose columns have definite parity, $m\ge2$ is forced exactly when the inventory
> contains two pairs whose differences have **opposite parity**, and with symmetric thresholds that
> requires three utterances.

$\chi_{\textit{no}}-\chi_{\textit{all}}$ is odd and $\chi_{\textit{all}}-\chi_{\textit{some}}$ is
even, so no single $b$ of definite parity serves both. Section 4 now follows without recomputation:
*not all* adds neither a threshold nor a third parity class.

### <a id="appc-6" name="appc-6"></a>6. What an odd $m=1$ basis costs

$b=\zeta$, a monotone ramp meaning "more versus less", is the natural first choice for a single direction,
and it is odd. Under it $\kappa_{\textit{some}}=\kappa_{\textit{all}}=-1.13989$ and the two utterances
are one point at the $u$ level. Running the network at $m=1$:

| | $\lvert\Delta\varphi_u^\ast\rvert$ | $\lvert\Delta\varphi_S^\ast\rvert$ | $\lvert\Delta\mathbb E[s]\rvert$ |
|---|---|---|---|
| *some* vs *all* | $0.0000$ | $4.0000$ | $0.2534$ |
| *no* vs *all* | $0.6793$ | $8.5464$ | $0.7818$ |

at the $\theta_u^\ast=+26.774$ this configuration learns, which is positive where the $m=2$ default's
is negative: $m$ is one of the inputs $\theta_u^\ast$ is a function of (TS9), so changing it
changes the parameter as well as the basis.

$\varphi_S^\ast$ still separates *some* from *all* by $4.0000$, because Eq. (15) carries
$\ell_0-\varphi_L$ directly and not only through the projection. The model is not blind; the utility
level is.

That distinction is exactly what makes the failure serious rather than cosmetic. With
$\varphi_u^\ast(\textit{some})=\varphi_u^\ast(\textit{all})$, the term $\theta_u B\varphi_u^\ast$ is
the *same field* for both, so the utility level acts on the pair purely common-mode and

$$\varphi_S^\ast(\textit{all})-\varphi_S^\ast(\textit{some})\ \text{ is independent of }\theta_u ,
\tag{A.3}$$

measured to $8.9\times10^{-16}$ over $\theta_u\in\{0,1,-1,5,\theta_u^\ast\}$, the learned value
included, against a spread of $3.87$ in the same contrast at $m=2$ over $\{0,1,-1,5\}$ and $4.21$
with its $\theta_u^\ast$ included (quadrature norm, the $9.6995\to13.9124$ TS4's report prints). Under an odd one-dimensional basis $\theta_u$ becomes to $\{\textit{some},\textit{all}\}$
precisely what $\mu_u$ is to all three utterances at $m=2$ (Part B §1): a pure common-mode shift that
can move no contrast between them. The mechanism TS4 Part C measures, amplification of
the $\operatorname{span}B$ component carried by $\theta_u$, is therefore unavailable for the one pair a
scalar implicature is about, at every $\theta_u$, $\Lambda$ and $\mu_u$.

$\Delta_y$ nevertheless differs between them, $+0.0604$ against $-0.0473$, and differs against the
$\theta_u=0$ control as well, $+0.0429$ against $+0.2715$. That is not a residual
effect surviving Eq. (A.3) but the failure mode of Part B §4 again: $\Delta_y$ is a $q$-mass (Eq. 27)
taken after the softmax, so a field added identically to two differently-placed beliefs moves their
masses by different amounts. Nothing the model represents *about the relation between* the two
utterances has moved.

### <a id="appc-7" name="appc-7"></a>7. Separation is not spanning

Section 3 gives $m=t$ as the design rule, but that rule is about spanning, and separation of a
particular inventory can survive $m<t$. Adding *most*, true where $s>\tfrac12$ and so a third cut at
$\zeta=0$, raises the span from $3$ to $4$, so $m=2$ no longer spans and there is a genuinely unseen
direction beyond the constant. Yet **$m=2$ collapses no contrast between exclusion sets**: no non-constant $\{-1,0,1\}$ combination of the four intervals
lies in the unseen subspace, and all $14$ nonempty proper unions
of the four intervals still separate under $m=2$, with a minimum $\kappa$ distance of $0.72097$ and
no collisions.

The contrast with Part A's degeneracy is the point. At two thresholds the direction $m=1$ misses is the middle interval
$\chi_{\textit{all}}-\chi_{\textit{some}}=\mathbb 1_{(-\theta_L,\theta_L)}$, a difference of two exclusion sets, so
$m=1$ *does* collapse a contrast, the one between *some* and *all*, and that is why $m=1$ actually fails. Whether $m<t$ bites is a question about the integer
lattice of exclusion sets, not about dimension alone. The margin does erode: at asymmetric cuts
$\{-4,-1,2.5\}$ the minimum separation falls to $0.13100$.

### <a id="appc-8" name="appc-8"></a>8. Which part of the utility field moves the mode

By Eq. (23) the field the utility level adds under *some*, $\varphi_S^\ast-\varphi_S^\ast(\theta_u{=}0)$,
lies in $\operatorname{span}B$, so at $m=2$ it is $k_1b_1+k_2b_2$: a tilt part on the odd column and
a width part on the even column, in §5's vocabulary. Unlike the projections of §§1–7, $k_1$ and
$k_2$ are not per unit $\Lambda$: each is taken at its configuration's own $\Lambda$ and
$\theta_u^\ast$, and $\theta_u^\ast$ moves with $\Lambda$. The report adds each part alone to the
tempered control ($\theta_u=0$, field $\tfrac12(\ell_0-\varphi_L)$, whose mode node is that of
$\ell_0$ in every configuration below) and reads off the mode and the all-region $q$-mass of
Eq. (27). Adding one part alone is a **counterfactual manipulation** of the settled field and not a
manipulation of the model: no setting of $\theta_u$, $\Lambda$ or $\mu_u$ makes the network settle
on either field, and *control* is kept for a configuration the model is run in, such as the
$\theta_u$ control itself.

**Part D's base world priors at $\Lambda=8$.** The width coefficient is negative under all four base world priors, and
the tilt coefficient is positive under three and $-1.50$ under $\mathrm{Beta}(1,3)$. Width alone
lowers the all-region mass under all four, from $0.2356$ to $0.0230$ under $\mathrm{Beta}(3,1)$.
Under the Gaussian and flat base world priors the tempered control's mode sits at $s=0.5000$, where the width
part's slope is $0$: width alone leaves the mode there, tilt alone moves it up $6$ and $17$ grid
steps, and the model moves it up $3$ and $6$. Under $\mathrm{Beta}(3,1)$ tilt alone moves the mode up
$41$ steps and width alone down $4$, and the model moves it up $5$. Under $\mathrm{Beta}(1,3)$ the
directions are exchanged, tilt alone down $3$ and width alone up $4$, and the model moves it up $3$.

**The plane.** Over the $121$ cells of TS7's report, the tilt coefficient is positive and the width
coefficient negative in every cell. The model's mode moves up in $50$ cells, down in $67$, and not
at all in $4$. In every up cell tilt alone moves it up and width alone does not; in every down cell
width alone moves it down and tilt alone does not. In all $117$ cells where the mode moves, the
direction is the sign of the two parts' summed slope at the tempered control's mode, which is the
first-order displacement of a smooth maximum: adding $g$ to a field with a maximum of curvature $f''<0$ moves the maximum by about $g'/(-f'')$. The up cells are those whose tempered mode sits at
$s\le0.9405$, the down cells those at $s\ge0.9405$. Width alone lowers the all-region mass in all
$121$ cells and tilt alone in none. The report tabulates the $21$ cells where the $q$ shift
criterion is met and the mode shift criterion is not.

**Where the signs come from.** At $\sigma=1$ and $B^{\mathsf T}WB=I$, Eqs. (15)–(16) give
$k=\tfrac{\theta_u}{2}\big(\mu_u+\tfrac{\theta_u}{2}c\big)\big/\big(1+\tfrac{\theta_u^2}{2}\big)$
with $c=B^{\mathsf T}W(\ell_0-\varphi_L)$, so $k\to c/2$ as $\lvert\theta_u\rvert$ grows, which is
Eq. (24). The fitted $k$ matches that form to $1.2\times10^{-15}$. The relative distance from $c/2$
has median $8.6\times10^{-7}$ in the tilt column and $4.8\times10^{-6}$ in the width column, both
columns are within $10^{-3}$ of it in $111$ cells, and the largest distance is $17\%$, in the tilt
column at $(\alpha,\Lambda)=(1,2)$, where $\theta_u^\ast=-6.51$. $k$ and $c$ agree in sign in both
columns in all $121$ cells. The limit field of Eq. (24) has the model's mode node, and gives the
same reading on each of the four criteria, in all $121$ cells and under Part D's four base world priors. The
signs of the tilt and width parts are therefore the signs of the literal field's own projection.

Modes here are grid nodes, and the direction argument is first order, checked only by its sign.

### <a id="appc-9" name="appc-9"></a>9. What this appendix does not settle

Sections 1–7 concern separation and spanning. They do not address whether $m=2$ is *sufficient*
in the wider sense Part A leaves open. Part A's own preference for $m=2$ over a single $b$ of no
definite parity is a different argument, that one coordinate confounds tilt and width, and that
argument still favours $m=2$ in the two-utterance cases of §5 where one dimension separates. Nor does
Eq. (A.2) say anything about a scale with more than one dimension, which §9.3 takes up separately.

<a id="codec" name="codec"></a>

**Code.** [`src/pcsr/reports/appc_utility_basis.py`](../src/pcsr/reports/appc_utility_basis.py) prints what this unit quotes, to [`results/appc_utility_basis.txt`](../results/appc_utility_basis.txt).
