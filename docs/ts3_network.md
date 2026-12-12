## <a id="ts3" name="ts3"></a>TS3: three-level predictive-coding network over a continuous world state

*Code: `src/pcsr/network.py`, with `grid.py`, `priors.py` and the C core in `csrc/` · Output: none of its own; the reports of TS4 to TSD run it · Run: `make build`*

The model makes several commitments that the reader should note while reading:

1. The chain of prediction runs utterance ($y$) $\leftarrow$ lexical ($L$) $\leftarrow$ situation ($S$) $\leftarrow$ utility ($u$).

2. The world scale is the closed interval $[0,1]$ (§3, item 2), continuous by stipulation (§1). The state is tracked in logit coordinates, which cover the open interval $(0,1)$, on a fixed quadrature grid. The grid's node count is a numerical substrate and not a state space; its **half-width** is a different matter, and §1 says why.

3. At this phase, the model does not implement any precision inference. Hence, every variance ($\sigma$) is fixed at $1$. The value is the multiplicative identity because $\sigma$ weights a synaptic connection, so fixing every $\sigma$ at $1$ assigns equal weight to every connection. The **exposure ensemble** is stipulated in the same way and for the same reason: this phase does not model how often an utterance is heard, so $p(y)$ is uniform over the three, which weights every utterance alike and makes the ensemble vanish from Eq. (9.2) (TS9).

4. **Sign and language convention.** $F$ below is the $F$ defined by Bogacz (2017), henceforth "Bogacz". $F$ is *negative* free energy, with dynamics given by gradient *ascent*. Every gradient sign in this document follows Bogacz. The word "construction" refers to the general constraints that the free-energy principle imposes on a
predictive-coding network, as explicated in Bogacz.

5. **Subscript convention.** Four letters index four levels, capitalized exactly when the level is field-valued: $L$ and $S$ carry $\mathbb R^K$ fields, $y$ and $u$ do not. Each letter names one thing only. $y$ denotes the observed utterance ($E_y$, $\chi_y$, and the read-out $q_y$ of TS4). $L$ denotes the lexical level ($\varphi_L$, $\varepsilon_L$, $\sigma_L$, $g_L$). $S$ denotes the situation level ($\varphi_S$, $\varepsilon_S$, $\sigma_S$, $g_S$); $S$ is capitalized because the level is field-valued, and the lowercase $s$ is reserved for the world state itself, the proportion of Eq. (1). $u$ denotes the utility level ($\theta_u$, $\varphi_u$, $\varepsilon_u$, $\sigma_u$, $\mu_u$) and does not denote utterance at any point.

6. **$\theta_u$ is learned, and belongs to the configuration.** The network's one modifiable parameter carries $\theta_u^\ast$, the maximizer of $\tilde{F}$ given in closed form by Eq. (9.2). It is a function of everything a configuration fixes: $\ell_0$, $\Lambda$, $\mu_u$, $\theta_L$ (through $n$), $K$ and the grid half-width, the mask sharpness, $B$ (through $m$), every $\sigma$, and the exposure ensemble of TS9, uniform at this phase. Two configurations therefore carry two different $\theta_u^\ast$, and every evaluation below re-learns it wherever it respawns the network. A pinned $\theta_u$ appears only as a control, and is labelled as one where it appears. The flow of Eq. (20) starts at $\theta_u(0)=0$, one start shared by every configuration.

7. **A timescale commitment, not merely a timescale ordering.** The error units are held to $\tau_\varepsilon\le\tau_\varphi/\!\left(4\lambda_{\max}(H)\right)$, where $H$ is the Hessian of §8.1, taken in the metric §8 states, at the current $\theta_u$. §8.3 derives it. Since $\lambda_{\max}(H)$ grows as $\theta_u^2$, the separation the model demands tightens as the square of the learned parameter. What the commitment secures is a precondition of the *monotone* rise of $F$ (§8.2(iii)), which also uses the silent start of the error units, and not convergence, which holds at every separation (§8.2(ii)). The accompanying paper calls this bound the critical-damping bound (§3.4).

---

### <a id="ts3-1" name="ts3-1"></a>1. State space and numerical substrate

The world state is a proportion $s\in(0,1)$, carried in logit coordinates

$$\zeta=\operatorname{logit}(s)=\log\frac{s}{1-s}\in\mathbb R,
\qquad
s=\operatorname{logit}^{-1}(\zeta)=\varsigma(\zeta)=\frac{1}{1+e^{-\zeta}},
\tag{1}$$

where $\varsigma$ is the standard logistic function. It is written $\varsigma$ rather than the usual
$\sigma$ throughout, because $\sigma$ is reserved here for the variances
$\sigma_y,\sigma_L,\sigma_S,\sigma_u$ of §3. Since $\operatorname{logit}$ is a bijection
$(0,1)\to\mathbb R$, Eq. (1) loses nothing of the state. The construction's Gaussian densities are over the network's
state variables, $\varphi_S$ and $\varphi_u$ (§§4–5), which are therefore real-valued; they do not
constrain the domain that labels a field's components. That the world scale is continuous is
therefore a stipulation of this implementation, motivated by quantifiers and gradable adjectives
both organizing meaning over scales, so that one continuous representation serves both. That its
coordinate is logit is a further stipulation: the construction does not require an unbounded
coordinate, and the grid truncates this one in any case (below). Results depend on the choice: the grid is uniform in
$\zeta$, the mode is read over $\zeta$ (TS4, Part D), and $\theta_L$ is a log-gain in it
(TS8). It is chosen because translating by $\theta_L$ in $\zeta$ multiplies the odds, so the
threshold is a log-gain, and because over $\zeta$ every $\mathrm{Beta}(\alpha,\beta)$ base world prior has its mode inside the scale, which the mode criteria need (TS4, Part D). The quadrature, the grid
and the default base world prior live in $\zeta$.

Integrals over $\zeta$ are evaluated on a **fixed** grid ($\zeta_1,\dots,\zeta_K$) with fixed
positive quadrature weights ($w_1,\dots,w_K$), where $w_k,\zeta_k\in\mathbb R$. For $f,h\in\mathbb R^K$ we write

$$\langle f,h\rangle=\sum_{k=1}^K w_k\,f_k h_k,
\qquad
\|f\|^2=\langle f,f\rangle,
\qquad
w_k,\,f_k,\,h_k\in\mathbb R,\quad w_k>0 .
\tag{2}$$

We call such $\langle\cdot,\cdot\rangle$ the **quadrature inner product**: the inner product induced on
$\mathbb R^K$ by the quadrature rule. Equivalently, $\langle\cdot,\cdot\rangle$ is the inner product
of the weighted space $\ell^2(w)$. With $w_k>0$, Eq. (2) is a genuine inner product and $\|\cdot\|$ a norm. §8.1's proof will use this fact.

Where matrix notation is more convenient we write $W=\operatorname{diag}(w_1,\dots,w_K)$ for the
same measure, so that

$$\langle f,h\rangle=f^{\mathsf T}Wh,\qquad
B^{\mathsf T}Wf=\big(\langle b_1,f\rangle,\dots,\langle b_m,f\rangle\big)^{\mathsf T},\qquad
B^{\mathsf T}WB=\big(\langle b_i,b_j\rangle\big)_{ij}.
\tag{3}$$

The two notations are the same object throughout and are used interchangeably: $\langle\cdot,\cdot\rangle$
where a single pairing is meant, $W$ where several projections are taken at once. $W$ is diagonal and
positive, and never a free parameter: it is the grid's own measure, fixed with the grid.

The scalar $\langle f,h\rangle$ is a discretization of the $L^2$ inner product over the grid's own
interval, $\int_{-Z}^{Z} f(\zeta)h(\zeta)\,d\zeta$, which it approaches as $K\to\infty$ at a fixed
half-width $Z$.

**The grid carries two parameters and they are not of the same kind.** $K$ is an accuracy
parameter: refining it converges the settled fields and the expectations read from them, and no
quantity below is defined in terms of a state indexed by $k$. A criterion of TS4 is a
threshold on those fields, so its status can still change at a boundary cell as $K$ moves;
TS8 prints the four criteria along a ladder in $K$. The half-width $Z$ is not. Eq. (1) carries the state onto the whole of $\mathbb R$, so cutting
it at $\pm Z$ **bounds the state space**, and there is no $Z\to\infty$ limit for a quantity to
converge to: a different $Z$ is a different truncation, not a better approximation to the same one.
Eq. (1) is a stipulated choice of coordinates; **the truncation that follows it
is a further stipulation**, one of this implementation rather than a consequence of the semantics, and
TS8 fixes only a lower bound on it, $\theta_L<Z$, so that $E_{\textit{no}}$ keeps an
unexcluded node. Nothing fixes $Z$ beyond that.

One consequence is carried here rather than left implicit, and it is **not** that the truncation
clips a tail. The basis $B$ of §3 is built on the grid: its columns are orthonormalized under
$\langle\cdot,\cdot\rangle$, which $Z$ fixes. So **$B$ is rebuilt by $Z$**, and the settled fields
of §6 depend on the half-width through it, in shape and not merely in scale. What that costs the
statistics TS4 defines is said there, where those statistics are.

**Why the situation level carries a field over $\zeta$.** In Bogacz's examples a state node
estimates a world quantity, and its settled activity is that quantity's most likely value. The
situation level here is built differently: its $K$ units carry the log-weight of the world state at
each grid node, so the hidden variables are a field over $\zeta$, and $s$ appears only as the label
of a unit. A single node for $\zeta$ is the alternative, and Bogacz's framework admits it. The
entry would enter through a nonlinear generative map, as the size of a food item enters his first
example through $g(v)=v^2$ (Bogacz §2); the update would be local; and the settled activity would be
the most likely $\zeta$, with nothing left to read off. It is not taken, for three reasons.

1. *The entry is a set.* $E_y$ is a region of the scale (Eq. 5), and a region enters a single node
   only through a step-shaped log-likelihood. Added to the log-density of the base world prior, it leaves $F$
   non-concave in that node, with two maxima wherever the excluded region holds the mode of the base world prior (one at that mode, one at the edge of the region left open), so the uniqueness of §8.1, the closed forms of §6, and with them the exact
   test of the implementation would be lost. Carried as a field, the entry is a vector that the
   level above predicts affinely (Eq. 9), and $F$ stays a sum of squares in it.
2. *A single value carries no mass.* The mass criteria of TS4 are statements about mass, as
   are the accounts they are compared with.
3. *The utility level acts on the belief's shape.* It tilts and widens it (TS6 Part B); a
   point has no width.

The price is stated with the choice. The network carries a value at every node, which is an
unnormalized distribution over $s$, and a statement about $s$ has to be read off that field;
TS4 gives the two ways it is read.

---

### <a id="ts3-2" name="ts3-2"></a>2. Inventory of quantities

| Symbol | Description | Space | Status |
|---|---|---|---|
| $\varphi_L$ | lexical exclusion field | $\mathbb R^K$ | **fixed**  |
| $\varphi_S$ | situation log-density field | $\mathbb R^K$ | **variational** (fast) |
| $\varphi_u$ | utility state | $\mathbb R^m$ | **variational** (fast) |
| $\varepsilon_L;\varepsilon_S;\varepsilon_u$ | error units | $\mathbb R^K,\mathbb R^K,\mathbb R^m$ | **variational** (fast) |
| $\theta_u$ | the scalar of the generative function $g_S(\varphi_u)$ | $\mathbb R$ | **variational** (slow); learned, $\theta_u^\ast$ of Eq. (9.2), per configuration |
| $\varepsilon_y; \theta_L$ | utterance error; a scalar of $g_y(\varphi_L)$ | $\mathbb R^{\lvert\mathcal Y\rvert}$, $\mathbb R_{>0}$ | fixed ($\varepsilon_y\equiv0$ by Eq. 8) |
| $\mathcal Y$ | utterance inventory, one word-form unit per member | $\{\textit{no},\textit{some},\textit{all}\}$, $\lvert\mathcal Y\rvert=3$ | fixed |
| $E_y$ | emission of observed utterance | $\subseteq[0,1]$ | fixed |
| $K$ | grid nodes | $\mathbb N$ | fixed |
| $\langle\zeta_k,w_k\rangle$; $W$ | quadrature, where k indexes (1, ..., K); $W=\operatorname{diag}(w_k)$ is its matrix form (Eq. 3) | $\langle \mathbb R, \mathbb R \rangle$; $\mathbb R^{K\times K}$ | fixed |
| $\chi_y$ | quadratured indicator of emission  | $\{0,1\}^K$ | fixed |
| $\Lambda$ | lexical strength, a scalar of $g_y(\varphi_L)$ | $\mathbb R_{>0}$ | fixed |
| $m$ | utility dimension | $\mathbb N$ | fixed |
| $B$ | utility basis | $\mathbb R^{K\times m}$ | fixed |
| $\ell_0$ | log of the base world prior | $\mathbb R^K$ | fixed (supplied; default $\mathcal N(0,1)$ in $\zeta$) |
| $\mu_u$ | mean of the terminating prior on $\varphi_u$ | $\mathbb R^m\setminus\{0\}$ | fixed|
| $\sigma_y;\sigma_L;\sigma_S;\sigma_u$ | variances | $\mathbb R_{>0}$ | fixed |
| $\tau_\varepsilon;\tau_\varphi;\tau_\theta$ | time constants | $\mathbb R_{>0}$ | fixed; $\tau_\varepsilon\le\tau_\varphi/\!\left(4\lambda_{\max}(H)\right)\ll\tau_\varphi\ll\tau_\theta$ (§8.3) |

**Where $\varepsilon_y$ lives.** The $y$ level is lowercase under commitment 5 for the same reason $u$
is: it carries one unit per word form, not a field over the grid. $g_y$ *contracts* the $K$-node
lexical field onto those $\lvert\mathcal Y\rvert$ units, by $\hat\varphi_y=\theta_L AW\varphi_L$ with
$A\in\mathbb R^{\lvert\mathcal Y\rvert\times K}$ (TS8, Eq. 8.2), whereas $g_S$ expands $\mathbb R^m$ into a
field. Hence

$$\varepsilon_y=\sigma_y^{-1}\big(\varphi_y-\theta_L AW\varphi_L\big)\in\mathbb R^{\lvert\mathcal Y\rvert},
\tag{4}$$

the mirror of $\varepsilon_u\in\mathbb R^m$ at the other end of the chain, and the space that makes
Eq. (8.4) a scalar as $\theta_L$ requires. Eq. (8) pins $\varepsilon_y$ at $0$ because $\varphi_L$ is
clamped, not because the space is trivial: at $\lvert\mathcal Y\rvert=3$ the three clamped fields
$\Lambda\chi_y$ have Gram $X^{\mathsf T}WX$ of rank $3$ (condition number $21.0$), so the $A$ of Eq. (8.2) exists, with $\theta_L AWX=I_3$ to
within $10^{-14}$ (TS8's report), and unclamping reopens a genuinely three-dimensional error channel.

§§4–7 are written with $m=1$, writing $b$ for the single column of $B$, purely for legibility;
§8.4 gives the general form, and the implementation uses it.

---

### <a id="ts3-3" name="ts3-3"></a>3. Fixed quantities and their algebraic dependencies

1. **Variances $\sigma$** \
   $\sigma_y=\sigma_L=\sigma_S=\sigma_u=1$. This is the minimum that Friston (2005)
   imposes on the estimated variance, as Bogacz reports it (p. 202; Friston writes
   $\Sigma^{1/2}=1+\lambda$, p. 822), to keep the error-unit dynamics from diverging; it is also the whole of our
   commitment on precision, since this model performs no precision inference. Where $\sigma$ appears below
   it is retained symbolically so that the equations remain readable if a later phase unfixes it.

   Note that fixing $\sigma$ removes precision-learning (Bogacz Eqs. 20–21, 48–49, 55), but the absence of
   precision learning does not remove Hebbian learning from this implementation. In particular, the outer Hebbian
   loop performs $\Theta$-learning (see §8, $\theta_u$ remains plastic on the slow timescale (Eq. 20)). Precision learning is what
   requires the interneuron construction (Bogacz §5), which this model therefore does not carry. For further notes see TS9.

2. **Emission $E_y$** \
   Each utterance $y$ carries an exclusion set $E_y\subseteq[0,1]$, the set of states
   its lexical entry rules out. On the scale $\{\textit{no},\textit{some},\textit{all}\}$,

   $$E_{\textit{no}}=(0,1],\qquad E_{\textit{some}}=\{0\},\qquad E_{\textit{all}}=[0,1).
\tag{5}$$

   $E$ stands for emission and its denotation is not related to the error quantity $\varepsilon$. Note the latter would not be
   true if $E_y$ defines the inclusion of a word. Note that, at this phase, $E_y$ is fixed by the utterance entry
   alone and makes no reference to which other utterances might exist in some alternatives space.

   $E_y$'s indicator on the grid is $\chi_y\in\{0,1\}^K$, with $\chi_{y,k}=1$ exactly where $\zeta_k$
   lies in the region that Eq. (8.1) of TS8 assigns to $E_y$ through the threshold $\theta_L$,
   since the endpoints at which Eq. (5) anchors *no* and *all* have no $\zeta$ coordinate. The
   lexical field is $\chi_{y}$ scaled by $\Lambda\in\mathbb R_{>0}$, which denotes lexical strength
   (see entry "Lexical strength"):

   $$\varphi_L=\Lambda\,\chi_y.
\tag{6}$$

   For further notes, see TS8 on boundary resolution, and TSB on why the entry is fixed by exclusion
   rather than by the truth set.

3. **Utility basis $B$** \
   The $u$ level carries $\varphi_u\in\mathbb R^m$ and the $S$ level carries a
   field, so the $u$ level can address the $S$ level only through a fixed profile matrix
   $B\in\mathbb R^{K\times m}$, as in Eq. (10). Every result in §8 is stated for arbitrary fixed $B$ and
   arbitrary $m$, and no proof below in this unit constrains the choice. Mind that, even though this unit is
   indifferent to the column size of $B$, the model's expressive power is not (see TS6, Part A).
   The implementation takes $m=2$. Note that $B$ is the spatial profile of a single projection, which is what makes Eq. (20) an instance of
   the local plasticity rule. For further notes see TS9.

4. **Base world prior $\ell_0$**\
   $\ell_{0,k}=\log p_0(\zeta_k)$ samples a base world prior $p_0$ over the world state at the grid nodes.
   $p_0$ may be supplied by a distribution elicited for the predicate, and need not be. Where none is
   supplied, the default is the normal distribution in $\zeta$ with mean $0$ and variance $1$,
   $p_0=\mathcal N(0,1)$, one of the base world priors TS4 Part D and TS5 run. The default is a stipulation, motivated by three properties: it is
   symmetric about the scale's midpoint, $s=1/2$, so it favours neither end; it is unimodal; and it is
   positive at every node, so $\ell_0$ is finite on the grid, which every $p_0$ must be. $\ell_0$ is not a
   state unit, and the construction's Gaussian assumption, which concerns the latent fields, neither
   requires nor motivates a Gaussian $p_0$.
   It enters through $g_L$ (Eq. 9) as the reference point of the lexical complement, and is then renormalized
   so that $\sum_k w_k e^{\ell_{0,k}}=1$, since an analytically normalized density is not grid-normalized once the grid is truncated.

5. **Utility prior mean $\mu_u$**\
   $\mu_u\in\mathbb R^m$ is the vector of weights on the terminating tonically
   active node, whose activity is $1$ by construction (Bogacz, Fig. 3). $\mu_u\neq0$ is a standing requirement of this implementation, a
   stipulation and not a requirement of the construction.
   The terminating contribution to $g_S$ is $\theta_u B\mu_u$ (see §4 and §8.5), which at $\mu_u=0$ vanishes for every $\theta_u$; the
   chain then stops rather than terminates, and the learning objective has no maximizer, cf. Bogacz's linear example, whose optimum
   $\theta^\ast=u/v_p$ does not exist at $v_p=0$ while his rule, Eq. 25, remains defined. However, different from Bogacz Eq. 25, $\mu_u\neq0$ is necessary but not by itself sufficient; the exact requirement
   is stated in TS9. The implementation takes $\mu_u=\mathbf 1\in\mathbb R^m$.

6. **Lexical strength $\Lambda$**\
   $\Lambda>0$ mediates between the lexicon and the world belief. $\Lambda\to\infty$ recovers a hard truth-conditional constraint;
   finite $\Lambda$ makes it soft and differentiable. The implementation takes $\Lambda=8$ if not said otherwise. See also TS7 for a
   sweep on $\Lambda$.

---

### <a id="ts3-4" name="ts3-4"></a>4. Generative model

The chain runs $E_y \leftarrow \varphi_L \leftarrow \varphi_S \leftarrow \varphi_u \leftarrow 1$, each
level predicting the one below:

$$\hat\varphi_y=g_y(\varphi_L),\qquad
\hat\varphi_L=g_L(\varphi_S),\qquad
\hat\varphi_S=g_S(\varphi_u),\qquad
\hat\varphi_u=\mu_u\cdot 1 .
\tag{7}$$

1. **$g_y$: lexical content to word form.** \
   $g_y$ maps the lexical field onto the word-form units of the $y$ level. A word-recognition model,
   mapping an auditory input to word forms, is out of scope: it would be stacked beneath the $y$ level,
   and stacking it would unclamp $y$, not $\varphi_L$. In the present phase $\varphi_L$ is clamped by
   $y$ through the entry (Eqs. 5–6), so that

   $$\varepsilon_y\equiv 0
\tag{8}$$

   identically. Eq. (8) is therefore a *consequence* of the clamp on $\varphi_L$. Because $\varphi_L$ is clamped, the $y$ level takes no part in the variational dynamics at this
   phase. It is retained rather than deleted so that unclamping $\varphi_L$ later reopens the channel
   with no change to anything below $\varphi_L$; the definition of $g_y$, and what follows from it,
   are left to TS8.

2. **$g_L$: situation belief to lexical exclusion.** \
   $\varphi_S$ is an unnormalized log-density; a state is
   excluded to the degree its log-weight is low. Hence

   $$g_L(\varphi_S)=\ell_0-\varphi_S.
\tag{9}$$

   This function is a transported set-complement map. On indicator vectors, the complement is $x\mapsto 1-x$,
   which is the order-reversing involution of $[0,1]$; on log-weights, the corresponding order-reversing involution of
   $\mathbb R$ is $x\mapsto \ell_0-x$, reflection through the base world prior. To paraphrase: by placing the base world prior in $g_L$,
   we take $\ell_0$ as the reference instead of zero; that is, the complement of lexical exclusion remains when the base world prior is subtracted. As both are involutions and are affine, Eq. (9) therefore preserves the complement structure.

   Note $g_L'=-I$, that is, the lexical error ($\varepsilon_L$) reaches the situation belief ($\varphi_S$) *inhibitorily*.
   TSB derives this sign, and $\ell_0$'s place here, from the exclusion convention of §3.

3. **$g_S$: utility to situation belief.**

   $$g_S(\varphi_u)=\theta_u\varphi_u\,b.
\tag{10}$$

   This function is an instance of $\Theta h(\varphi)$ (cf. Bogacz Eq. 42) with $\Theta=\theta_u b$ and
   $h(\varphi)=\mathrm{id}(\varphi)$. Eq. (10) is written at $m=1$, as are §§8.1–8.3; the general form is
   $g_S(\varphi_u)=\theta_u B\varphi_u$, with $b$ the single column of $B$ at $m=1$, and §8.4 gives the
   lift. The scalar $\theta_u$ is the whole of the parameter here: $B$ is fixed (§3).

   Note that $g_S$ is **homogeneous**, that is, it depends on $\theta_u$ and $\varphi_u$ only through their product.
   Since $\varphi_u$ is anchored only by $\mu_u$ (Eq. 11), the map $(\theta_u,\mu_u)\mapsto(-\theta_u,-\mu_u)$ leaves
   every belief unchanged: the sign of $\theta_u$ carries no content on its own, and is fixed only relative to $\mu_u$.
   What $\mu_u$ does and does not move between utterances is covered in TS6 Part B.

4. **Residuals.** \
   With every $\sigma=1$ the error units and the raw residuals coincide at equilibrium,
   so write

   $$\begin{aligned}
   \varepsilon_L&=\sigma_L^{-1}(\varphi_L-g_L(\varphi_S))=1(\varphi_L-\ell_0+\varphi_S)=r_L,\\
   \varepsilon_S&=\sigma_S^{-1}(\varphi_S-g_S(\varphi_u))=1(\varphi_S-\theta_u\varphi_u b)=r_S,\\
   \varepsilon_u&=\sigma_u^{-1}(\varphi_u-\mu_u)=r_u.
   \end{aligned}
\tag{11}$$

5. **Read-out.** \
   The construction fixes a posterior, and not a read-out of it. Under Bogacz's delta approximation
   (his §3, Eq. 34), the posterior is a point mass at the settled state
   $(\varphi_S^\ast,\varphi_u^\ast)$, and Part D reports $\varphi_S^\ast\in\mathbb R^K$ as it stands.
   For comparison with the Rational Speech Act literature (Frank & Goodman, 2012; Goodman & Frank,
   2016), whose foundational assumptions differ from those of this framework, we also read
   $\varphi_S$ as unnormalized log-weights over the scale, giving the normalized density

   $$q(\zeta_k)=\frac{e^{\varphi_{S,k}}}{\sum_j w_j e^{\varphi_{S,j}}},\qquad
   \sum_k w_k\,q(\zeta_k)=1.
\tag{12}$$

   The statistics reported from Eq. (12) in the evaluation, namely $\mathbb E[s]$, $\mathrm{sd}(s)$, the region
   $q$-masses and the leak, are summaries of the read-out $q$. They are not model quantities, and are defined in
   TS4 at Eqs. (25)–(27). Nothing in the architecture dictates Eq. (12): it is kept for the
   comparison, and it takes no part in the dynamics or in Eq. (20).

---

### <a id="ts3-5" name="ts3-5"></a>5. Free energy

Following Bogacz Eq. (7) generalized to a hierarchy (his Eqs. 51–54), with the quadrature inner
product of Eq. (2) supplying the measure on the two field levels:

$$\boxed{\;
F=-\frac{\|r_L\|^2}{2\sigma_L}-\frac{\|r_S\|^2}{2\sigma_S}-\frac{\|r_u\|^2}{2\sigma_u}
\;-\;\tfrac12\big(K\log\sigma_L+K\log\sigma_S+m\log\sigma_u\big)+C\;}
\tag{13}$$

Each level contributes one $\log\sigma$ per component, hence $K$ at the two field levels and $m$ at
the utility level; $\|r_u\|^2$ is the ordinary squared norm on $\mathbb R^m$, the two field norms
being those of Eq. (2).

The $\log\sigma$ terms vanish at $\sigma=1$ and are constant in every variational quantity; they are
carried only to mark where a later precision-bearing version would reintroduce them. $r_y\equiv0$
contributes nothing. $F$ is to be **maximized**.

---

### <a id="ts3-6" name="ts3-6"></a>6. Targets of the variational quantities

The target of each quantity is its value at the unique stationary point of $F$ (uniqueness is
established in §8).

**Error units.** Each error unit's target is its residual,

$$\varepsilon_L^\ast=\frac{r_L}{\sigma_L},\qquad
\varepsilon_S^\ast=\frac{r_S}{\sigma_S},\qquad
\varepsilon_u^\ast=\frac{r_u}{\sigma_u},
\tag{14}$$

which is Bogacz Eq. (57).

**World belief.** Setting $\partial F/\partial\varphi_S=0$ gives
$\varepsilon_S=-\varepsilon_L$, i.e. $r_S/\sigma_S=-r_L/\sigma_L$, and the residual form
$r_S=-r_L$ holds only at $\sigma_L=\sigma_S$; hence

$$\varphi_S^\ast=\frac{\sigma_L\,\theta_u\varphi_u b+\sigma_S\big(\ell_0-\varphi_L\big)}
{\sigma_L+\sigma_S}.
\tag{15}$$

Two remarks follow, both stated at $\sigma=1$ for concreteness. First, the excluded region receives
$-\Lambda/2$, so its $q$-mass
vanishes as $\Lambda\to\infty$. Second, the factor $\tfrac12$ is a genuine temperature, which is defined
as the precision-weighted combination of two unit-variance channels, and, because the read-out (12) is exponential,
it flattens the reported belief $q$. That the factor equals $\tfrac12$ is a consequence of $\sigma_L=\sigma_S=1$
and is the natural place for a later phase to intervene.

**Utility state.** Setting $\partial F/\partial\varphi_u=0$ gives
$\varepsilon_u=\theta_u\langle\varepsilon_S,b\rangle$; substituting Eq. (15),

$$\varphi_u^\ast=\frac{\mu_u+\dfrac{\sigma_u\theta_u}{S}\,\langle\ell_0-\varphi_L,\;b\rangle}
{1+\dfrac{\sigma_u\theta_u^{2}}{S}\,\|b\|^2},
\qquad S=\sigma_L+\sigma_S.
\tag{16}$$

**Two fixed-point identities**:

$$\varepsilon_S=-\varepsilon_L,\qquad\qquad \varepsilon_u=\theta_u\langle\varepsilon_S,b\rangle.
\tag{17}$$

Eqs. (15)–(17) are closed-form and are the correctness test for the implementation: the network's
numerical fixed point must reproduce them.

---

### <a id="ts3-7" name="ts3-7"></a>7. Dynamics

Error units converge toward their residuals (Bogacz Eqs. 53–54 at $\Sigma=1$):

$$\tau_\varepsilon\dot\varepsilon_L=\frac{r_L}{\sigma_L}-\varepsilon_L,\qquad
\tau_\varepsilon\dot\varepsilon_S=\frac{r_S}{\sigma_S}-\varepsilon_S,\qquad
\tau_\varepsilon\dot\varepsilon_u=\frac{r_u}{\sigma_u}-\varepsilon_u.
\tag{18}$$

State units ascend $F$ and converge at its maximum. Differentiating Eq. (13) in the metric
§8 states, and using $g_L'=-I$ and $\partial g_S/\partial\varphi_u=\theta_u b$:

$$\tau_\varphi\dot\varphi_S=\nabla_{\varphi_S}F=-\varepsilon_S-\varepsilon_L,
\qquad
\tau_\varphi\dot\varphi_u=\nabla_{\varphi_u}F
=-\varepsilon_u+\theta_u\langle\varepsilon_S,b\rangle.
\tag{19}$$

The middle expressions equal the right-hand ones when each error unit sits at its residual,
$\varepsilon=r/\sigma$, the target of Eq. (14). During a transient the error units lag their
residuals and the state units follow the right-hand sides, which then differ from the gradient
(§8.2).

Both lines are instances of Bogacz Eq. (53), $\dot\varphi_i=-\varepsilon_i+h'(\varphi_i).\!*\,
\Theta_{i-1}^{\mathsf T}\varepsilon_{i-1}$: the first has $\Theta_{L}=-I$, the second $\Theta_S=b$
contracted under Eq. (2).

The slow parameter follows Bogacz's own gradient. His Eq. (25) gives
$\partial F/\partial\theta=\varepsilon_u\phi$, the error *below* times the state *above*, and his
Eq. (29) gives the same for a nonlinear $h$. Both are stated for his single-node example (§2.5), and both are
exactly our quantity:

$$\tau_\theta\,\dot\theta_u=\frac{\partial F}{\partial\theta_u}
=\varphi_u\langle\varepsilon_S,b\rangle,
\qquad
\tau_\varepsilon\le\frac{\tau_\varphi}{4\lambda_{\max}(H)}\ll\tau_\varphi\ll\tau_\theta.
\tag{20}$$

*The learning rate is a ratio of time constants.* Bogacz supplies the gradient and says that
parameters move proportionally to it; here the constant of proportionality is a **time constant**, of
exactly the kind Eqs. (18) and (19) already carry for the error and state units, so the factor that
plays a learning rate's part is $\tau_\varphi/\tau_\theta$, the one §8.5's stopping rule reads. What
the model does not carry is a step size set apart from its ordering of timescales. So $\theta_u$ takes a
third, $\tau_\theta$, and the model carries one ordering of timescales. Its slow end, $\tau_\varphi\ll\tau_\theta$, is what §8.5 needs, exactly as its
fast end, the bound of commitment 7, is what §8.3 needs. $\tau_\theta$ sets the **rate only**:
the fixed point of Eq. (20) is the stationary point of $\tilde{F}$ and does not depend on it.

**Where the flow starts, and what the network is there.** Eq. (20) is integrated from $\theta_u(0)=0$, the one start every configuration shares. At $\theta_u=0$ the utility level is disconnected from the situation level, and the network sits at the *tempered* version of the control that TS4 reports against: $\varphi_S=\frac{\sigma_S}{\sigma_L+\sigma_S}(\ell_0-\varphi_L)$, which is $\tfrac12(\ell_0-\varphi_L)$ at the variances of commitment 3. It is not the literal listener $q_{\mathrm{lit}}$, which requires $\theta_u=0$ **and** $\sigma_S\to\infty$; the two are distinct objects and are never equated below. What *literal* denotes here is distinct from what it denotes in the Rational Speech Act literature (Goodman & Frank, 2016, p. 820) and in the Gricean literature (Grice, 1975, p. 44). The flow leaves zero immediately, because the gradient there is $\langle\mu_u,\sum_y c_y\rangle/\lvert\mathcal Y\rvert\neq0$, which is where §3's requirement $\mu_u\neq0$ is felt, and it rises monotonically toward $\theta_u^\ast$: the two roots of Eq. (9.2) have opposite signs, so zero lies between the minimum and the maximizer, on the maximizer's rising side. TS9 gives the argument, and says why a start at $\theta_u(0)=1$ would not do.

Note: Eqs. (19) and (20) are written at $m=1$, and §8.4 lifts the convergence proof to $m>1$. **However, at $m>1$, the
locality of Eq. (20) no longer holds.** At $m>1$ this update requires a quantity that no single
synapse holds, so the rule is Hebbian as written here and not in the case the implementation runs.
The implementation runs at $m=2$, so the rule as implemented departs from the
locality of plasticity that the construction imposes. This departure is stated, not repaired:
TS9 states it in exact terms, says why a relay does not repair it, and names what would.

---

### <a id="ts3-8" name="ts3-8"></a>8. Convergence

Throughout §§8.1–8.3, $\theta_u$ is held fixed; the two-timescale separation that licenses this is
§8.5. Write $x=(\varphi_S,\varphi_u)\in\mathbb R^{K}\times\mathbb R$.

**The metric.** The field level carries the quadrature inner product of Eq. (2) and the utility
level the ordinary one, so $x$ lives in $\mathbb R^K\times\mathbb R^m$ with the metric
$G=\operatorname{diag}(W,I_m)$. Gradients and Hessians of $F$ in this section are taken
in that metric: $\nabla_xF=G^{-1}\partial F/\partial x$, whose $\varphi_S$ block is
$-\varepsilon_S-\varepsilon_L$ where the ordinary partial derivative is
$-W(\varepsilon_S+\varepsilon_L)$, and $H=-G^{-1}\partial^2F/\partial x^2$, whose
eigenvalues are real because $G^{1/2}HG^{-1/2}$ is symmetric. Eq. (19) is ascent in this metric,
and in the coordinates $\sqrt{w_k}\,\varphi_{S,k}$, where the metric is the ordinary one, it is
Bogacz's Eq. (53) as written. Eqs. (21) and (22) below are the quadratic form of the coordinate
Hessian $\partial^2F/\partial x^2$, with the field norms of Eq. (2). That form equals the
$G$-pairing $\langle y,\nabla^2F\,y\rangle_G$ of the metric Hessian, and not its ordinary
pairing $y^{\mathsf T}\nabla^2F\,y$, since $\nabla^2F=G^{-1}\partial^2\mathcal
F/\partial x^2$ is self-adjoint in $G$ and not symmetric. So $H$ is positive definite **in $G$**:
its eigenvalues are positive, while the ordinary symmetric part of $H$ need not be.
$\lambda_{\max}(H)$ is likewise a quantity in $G$, and every value this supplement quotes is the one
in $G$.

#### <a id="ts3-8-1" name="ts3-8-1"></a>8.1 $F$ is strictly concave in $x$

Each of $r_L,r_S,r_u$ is **affine** in $x$. This is where the linearity of $g_L$ (Eq. 9) and of $g_S$
in $\varphi_u$ (Eq. 10) is used, and it is the only place either is needed. Hence $F$ is a
negative sum of squares of affine functions, so concave. For strictness, take a direction
$(v,t)\in\mathbb R^K\times\mathbb R$, $(v,t)\neq 0$, and evaluate the quadratic form of the Hessian by
reading off the directional derivative of each residual: $\partial_{(v,t)}r_L=v$, $\partial_{(v,t)}r_S
=v-t\theta_u b$, $\partial_{(v,t)}r_u=t$. Therefore

$$(v,t)^{\mathsf T}\frac{\partial^2F}{\partial x^2}(v,t)
=-\frac{\|v\|^2}{\sigma_L}-\frac{\|v-t\theta_u b\|^2}{\sigma_S}-\frac{t^2}{\sigma_u}.
\tag{21}$$

Every term is $\le 0$; the first vanishes only if $v=0$ and the third only if $t=0$. So the form is
strictly negative for $(v,t)\neq0$: $\partial^2F/\partial x^2$ is negative definite, and
so, in $G$, is $\nabla^2F=-H$.

Three consequences are worth recording. **(i)** $F$ has a unique stationary point, which is its
global maximum; Eqs. (15)–(16) are therefore *the* solution, not *a* solution. **(ii)** Eq. (21) holds
for every $\theta_u\in\mathbb R$ and every $\Lambda>0$, so neither the lexical strength nor the
generative weight can destabilize the fast subsystem. **(iii)** $\varphi_L$ does not appear in Eq. (21)
at all: it enters $r_L$ additively and so shifts the maximizer without touching the Hessian. **The
result is independent of the shape of the lexical field.** §9.2 and §9.3 rest on this.

#### <a id="ts3-8-2" name="ts3-8-2"></a>8.2 The fast subsystem converges

§8.1 gives a unique optimum. Three further results concern the dynamics, and they rest on
different assumptions, so they are stated apart.

**(i) Ascent with instantaneous errors.** If every error unit sits at its residual at every moment,
the limit $\tau_\varepsilon\to0$ of Eq. (18), then Eq. (19) is gradient ascent in the metric $G$,
and along it $\dot{F}=\langle\nabla_xF,\dot x\rangle_G=
\tau_\varphi^{-1}\|\nabla_xF\|_G^2\ge0$, with equality only at the stationary point.
$F$ is bounded above (it is a negative sum of squares) and strictly concave, so this flow
converges globally to the unique maximizer of §8.1, from any initialization, with $F$
rising throughout.

*Standard result invoked without proof, following the omission convention of Bogacz's paper:*
convergence of gradient flow on a strictly concave, bounded-above, coercive objective. Coercivity is
immediate: $F\to-\infty$ as $\|x\|\to\infty$, since $\|r_L\|^2+\|r_u\|^2$ already dominates
$\|x\|^2$.

The identity for $\dot{F}$ holds in that limit only. In the dynamics as implemented the
error units have states of their own, they differ from their residuals during the transient, and
$\dot x$ is then not the gradient.

**(ii) Convergence of the coupled network.** Eqs. (18)–(19) together are linear, and §8.3 reduces
their stability to one quadratic per eigenvalue of $H$, all of whose coefficients are positive.
Every mode therefore decays at every positive $\tau_\varepsilon$ and $\tau_\varphi$: the network
with its error units converges to the maximizer of §8.1 from any initialization, and convergence
needs no separation of timescales.

**(iii) Monotone $F$ under the implemented start.** A monotone rise needs more than
convergence. Commitment 7 (§8.3) makes every mode non-oscillatory, which is necessary and not
sufficient: an overdamped mode started at the maximizer with an error unit away from its residual
first moves off the maximizer, and $F$ falls meanwhile. The implementation starts every
error unit silent, the belief at the base world prior $\ell_0$ and the utility state at $\mu_u$ (`infer`,
`network.py`). Under that start, with
commitment 7 and $\mathrm dt=\tau_\varepsilon/2$, $F$ does not decrease at any step of the
three inferences Part A integrates (TS4). That is a measured property of this start, not a
theorem for every initial state.

#### <a id="ts3-8-3" name="ts3-8-3"></a>8.3 The error units do not disturb this

Eqs. (18)–(19) are jointly linear, so their combined fixed point is the one computed above and its
stability is a matter of the eigenvalues of a constant matrix. Bogacz gives an analysis of
the same kind for a different subsystem, an error node and its interneuron with $\varphi$ held
constant (his §5.1, Eq. 66), and states that $\varepsilon$ converges to the residual when
$\varphi$ evolves on a slower timescale. We adopt his method, not his result, and derive the
requirement for the coupled system here, in the exact form the implementation enforces.

Eliminating the error units from Eqs. (18)–(19) leaves, for each eigenvalue $\lambda$ of
$H$ (§8.1, in the metric of §8), the scalar characteristic equation

$$\tau_\varepsilon\tau_\varphi\,s^{2}+\tau_\varphi\,s+\lambda=0 ,$$

whose roots are real, so that the mode relaxes without oscillating, exactly when
$\tau_\varepsilon\le\tau_\varphi/(4\lambda)$. Imposing it on every mode gives commitment 7,

$$\tau_\varepsilon\le\frac{\tau_\varphi}{4\,\lambda_{\max}(H)} ,
\qquad\text{with the Euler step then taken at }\mathrm{d}t=\tau_\varepsilon/2 .$$

(The eliminated system's remaining root is $s=-1/\tau_\varepsilon$, of multiplicity $K$, real and
fast for any positive $\tau_\varepsilon$.) This is stronger than the loose
$\tau_\varepsilon\ll\tau_\varphi$ it replaces, and it is not a fixed ratio: $\lambda_{\max}(H)$
grows as $\theta_u^{2}$, so a separation that suffices at one $\theta_u$ fails at a larger one.
Eq. (28) of TS4 is the $\varphi_u$ diagonal entry of the same $H$ and sits one below
$\lambda_{\max}(H)$ at the Gaussian $\theta_u^\ast$, $809.69$ against $810.69$ (TS4's report).

**What the commitment secures, and what it asserts.** The quadratic's three coefficients are
positive, since $\lambda>0$ by §8.1, so both roots have negative real part at every positive
$\tau_\varepsilon$; that is §8.2(ii). What the commitment adds is real roots, the precondition of
§8.2(iii)'s *monotone* rise of $F$, and not convergence: at $\tau_\varepsilon=0.1$ the
system still reaches the same fixed point, with $F$ dipping during the transient. What it asserts is a separation of
$4\lambda_{\max}(H)$ between the error and the state units, which at a learned $\theta_u^\ast$ is
of order $10^{3}$ under the Gaussian base world prior and $10^{8}$ under the flat one. No circuit has
separations of that order, so the honest statement is a conditional: either the model asserts them
at large $\theta_u^\ast$, or §8.2(iii) weakens there to convergence with a non-monotone
transient. TS4 reports what the commitment costs in integration, and how little of
$\theta_u^\ast$ the evaluation's criteria turn out to need.

#### <a id="ts3-8-4" name="ts3-8-4"></a>8.4 The proof does not depend on dimension or basis

§§8.1–8.3 are written at $m=1$; the implementation takes $m=2$, so the lift is stated here. Let
$\varphi_u\in\mathbb R^m$ and $B\in\mathbb R^{K\times m}$, with $\theta_u$ the scalar of Eq. (10), so
$g_S=\theta_u B\varphi_u$. For a direction $(v,t)\in\mathbb R^K\times\mathbb R^m$ the residual
derivatives are $\partial_{(v,t)}r_L=v$, $\partial_{(v,t)}r_S=v-\theta_u Bt$ and
$\partial_{(v,t)}r_u=t$, which is Eq. (21) with $t\theta_u b$ replaced by $\theta_u Bt$, so

$$(v,t)^{\mathsf T}\frac{\partial^2F}{\partial x^2}(v,t)
=-\frac{\|v\|^2}{\sigma_L}-\frac{\|v-\theta_u Bt\|^2}{\sigma_S}-\frac{\|t\|^2}{\sigma_u},
\tag{22}$$

the field norms being those of Eq. (2) and $\|t\|^2$ the ordinary norm on $\mathbb R^m$.

**Why $B$ cannot matter.** $B$ appears only in the middle term, and that term does no work: it is
$\le0$ throughout, while strictness is carried by the outer two: the third excludes $t\neq0$, and
the first and second together exclude $t=0,\,v\neq0$. Eq. (22) is therefore negative definite for
**every** $B\in\mathbb R^{K\times m}$ (rank-deficient, non-orthonormal, $m>K$, any profile shape in
$\zeta$, and $B=0$ included) and for **every** $\theta_u\in\mathbb R$, zero and negative alike. Nothing
in §§8.1–8.2 used $m=1$, the shape of $b$ as a function of $\zeta$, or the dimensionality of $\zeta$.
(The linearity that *is* used is linearity of $g_S$ in $\varphi_u$, which makes $r_S$ affine in $x$;
that is a different property, named in §8.1.)

**The matrix case.** Eq. (22) is negative definite with any $M\in\mathbb R^{K\times m}$ in place of $\theta_u B$, so
concavity would also survive promoting $\theta_u$ to a matrix. Mind that is a statement about the reach of the
proof, not a licence to adopt it: with $\theta_u$ a matrix the $u\to S$ weights become $K\times m$
independently modifiable synapses, which is a different circuit from the one specified. For further notes
see TS9. This implementation still takes $\theta_u\in\mathbb R$.

#### <a id="ts3-8-5" name="ts3-8-5"></a>8.5 The slow parameter

$F$ is concave in $\theta_u$ for fixed $x$, but **not jointly concave** in
$(\theta_u,\varphi_u)$: the term $\theta_u\varphi_u b$ is bilinear. Under
$\tau_\varphi\ll\tau_\theta$ the fast subsystem equilibrates between $\theta_u$ updates, so Eq. (20)
is ascent on $\tilde{F}(\theta_u)=\max_xF(x,\theta_u)$, whose gradient coincides
with $\partial F/\partial\theta_u$ at the equilibrium $x^\ast(\theta_u)$ (Danskin, 1967, p. 24;
the theorem is invoked without proof. It requires a unique maximizer, which §8.1 gives, and a compact
set for $x$, which the coercivity of §8.2 supplies, its bound being free of $\theta_u$). $\tilde{F}$
is bounded above by $0$, being a maximum of negative sums of squares, so the ascent converges.

Nevertheless, that $\tilde{F}$ converges does not by itself supply a maximizer to converge to.
TS9 treats the premise this rests on, the sign and location of $\theta_u^\ast$, the locality of
Eq. (20), and what a learned $\theta_u$ implies about the alternative space of an observed utterance.

**How the flow stops.** It starts at $\theta_u(0)=0$, the tempered control described under
Eq. (20), and rises monotonically from there. It stops when its own update falls below a
**tolerance**,
$|\Delta\theta_u|=(\tau_\varphi/\tau_\theta)\,|\partial\tilde{F}/\partial\theta_u|<\mathrm{tol}$.
That is the only stopping rule, and it reads the size of the step the unit has just taken and
nothing else: no closed form, and nothing about the shape of the trajectory, to which the unit has
no access. The fast subsystem already stops the same way at its own timescale, where the tolerance
is set above the roundoff floor of the arithmetic that forms the derivative and therefore scales
with $\lambda_{\max}(H)$.

**The value is ad hoc, and what is reported does not use it.** Nothing here fixes what tolerance a
system has, and this unit takes no position on whether a living one needs a tolerance for the
reason a floating-point computation does. So what the supplement reports is $\theta_u^\ast$, the
stationary point of $\tilde{F}$, from the closed form of Eq. (9.2) and cross-checked
against an independent bisection on the gradient: it is the **asymptote** of this flow and carries
no tolerance at all. A $\theta_u$ taken *from* the flow is labelled **realizable**, and carries on
its face the tolerance at which it halted.

**Two consequences follow from the rule and are stated as such.** $\tilde{F}$ is shallow
near its maximum, so any tolerance coarse enough to be plausible halts well short of
$\theta_u^\ast$ while the gradient is still positive: the integration shows the direction of the
flow, the monotone rise of $\tilde{F}$ and a shrinking gradient, not arrival. And where
the flow *starts* slowly, the same rule halts it at once and the belief stays at the tempered
control. No claim below rests on the flow arriving; TS4 shows that the mass criteria it
reports are met long before $\theta_u^\ast$ would be, which is a fact about the shape of the
update rather than about where the flow stops.

#### <a id="ts3-8-6" name="ts3-8-6"></a>8.6 A note on what the convergence in this section does and does not show

With $\varphi_L$ clamped and both $g_L,g_S$ linear, the model is linear-Gaussian at this phase and
Eqs. (15)–(16) solve it in closed form. The recurrent dynamics are therefore a claim about *neural
implementation*, the same status they have in Bogacz's own linear examples, and the closed forms make
§6 an exact test of that implementation.

That exactness is what lets the evaluation read a configuration it cannot afford to integrate. Under
commitment 7 an inference costs about $180\lambda_{\max}(H)$ Euler steps, and $\lambda_{\max}(H)$
grows as $\theta_u^2$, so at a large learned $\theta_u^\ast$ the closed form is the only route and
TS4 says at every table which route it took. What the closed form does not show is that the
dynamics *reach* those fixed points at such $\theta_u$, and that is a real gap rather than a formal
one; it is narrowed by the fact that the mass criteria TS4 reports are met at a
$\lvert\theta_u\rvert$ small enough to integrate, where the two agree to about $10^{-9}$, the
accuracy the stopping rule of §8.3 settles for.
Nonlinearity would be present if $h$ is made nonlinear in $\varphi_u$ (Eq. 10, currently the identity).
However, the shape of $b$ as a function of $\zeta$ is not such a route: $b$ is a fixed vector on the grid,
so $g_S$ stays linear in $\varphi_u$ whatever profile it carries (§8.4).

To conclude, the proofs in this section depend on three assumptions: that $g_L$ and $g_S$ are affine
in $x$ (§8.1); that $\varphi_L$ is clamped, so that $\varphi_L$ is not a variable (§8.6); and that
$\sigma_u$ is finite with at least one of $\sigma_L,\sigma_S$ finite as well. Finite $\sigma_u$ carries
strictness in $t$, and the finite member of $\sigma_L,\sigma_S$ carries it in $v$. Should a later phase
unfix $\sigma$ (§3), that last assumption is the one Eq. (22) needs.

---

### <a id="ts3-9" name="ts3-9"></a>9. Foreseen extensions

#### <a id="ts3-9-1" name="ts3-9-1"></a>9.1 The flat direction: resolved, with a standing requirement

**Claim: compatible; the concern does not arise.** An unnormalized log-density is ordinarily defined
only up to an additive constant, so one expects $F$ to be flat along $\mathbf 1$ and
$\varphi_S$ to drift without converging. Here it does not: §8.1 shows $\nabla^2F$ is negative
definite, so there is no flat direction in any direction, $\mathbf 1$ included. The reason is structural: $\varphi_S$ is a *state* with its own Gaussian errors at both the $L$ and $S$ levels, and
those pin it in absolute terms. It is not merely a parameterization of the distribution (12).

**Caveat.** Because the absolute scale of $\varphi_S$ is pinned,
that scale does work: it is the temperature noted under Eq. (15), and the read-out (12) is sensitive to
it. The consequence is that the factor $\tfrac12$ in Eq. (15) is a real flattening of the reported
belief, so any future change to $\sigma_L$ or $\sigma_S$ changes the reported distribution's sharpness
even when it leaves the support untouched.

#### <a id="ts3-9-2" name="ts3-9-2"></a>9.2 One-dimensional dense-scale predicates

**Claim: compatible.** By §8.1(iii) the
convergence result is independent of the shape of $\varphi_L$: the lexical field enters only additively,
and the Hessian does not see it. Moving from a sharp quantifier to a dense-scale predicate replaces
$\chi_y\in\{0,1\}^K$ with a smooth profile $\chi_y\in[0,1]^K$ and changes nothing else: not the level structure, not the messages, not $\theta_u$,
and not any proof in §8. Eqs. (15)–(17) hold verbatim.

The state space is already continuous (Eq. 1), so no discretization is being relaxed; $K$ is a
quadrature parameter throughout.

**Caveats.**
1. *Quadrature accuracy runs opposite to intuition.* A smooth $\chi_y$ is **easier** to integrate on a
   fixed grid than a step. The sharp quantifier boundaries of the present phase are the numerically
   demanding case, incurring $O(1/K)$ error near the discontinuity; dense-scale predicates relax this.
   The grid is thus the representation that serves both phases.

2. *$\Lambda$ is bounded in practice.* Large $\Lambda$ makes $\varphi_S$ badly scaled, and
   $\Lambda\to\infty$ is a limit, not a setting. The read-out (12) should be computed in log-space.

3. *A parametric read-out is closed off.* If a later phase wants $q$ to be a two-parameter family
   (logit-normal, say) rather than a grid-borne field, sharp exclusions
   become unrepresentable: an exponential family with fixed support cannot move its support. This is a restriction on *parametric* $q$, not on the
   present formulation, and it is the reason the grid is retained.

4. *Unclamping $\varphi_L$ is a separate step.* A predicate whose lexical content is itself inferred
   requires $\varphi_L$ to become variational, which reopens $\varepsilon_y$ and therefore requires
   $g_y$ (TS8). The architecture accommodates this without modification; the
   *content* of $g_y$ is not supplied here.

#### <a id="ts3-9-3" name="ts3-9-3"></a>9.3 Multidimensional predicates

**Claim: theoretically compatible.** §8.4 establishes negative definiteness for arbitrary $M$ and
arbitrary $m$, and nothing in §§4–7 assumed $\zeta$ to be scalar. A predicate over $d$ jointly inferred
degree scales requires only that $\zeta\in\mathbb R^d$, that $b$ become a matrix, and that $\varphi_u$
become a vector. Every equation and every proof above carries over unchanged.

**Caveats, and this is where a real ceiling sits.**
1. *The grid is exponential in $d$.* A tensor-product quadrature costs $K^d$ nodes. At $d=1$, $K\approx101$
   against two variational states is negligible; at $d=3$ it is already $10^6$ nodes per iteration. The
   limit is **dimensional, not dense**: refining a one-dimensional scale is cheap, adding a scale is not.

2. *The escape routes conflict with §9.2's caveat 3.* Factored, parametric, or sampled representations
   are the standard remedies for grid blow-up, but a parametric $q$ cannot represent sharp exclusions.
   **Multidimensional semantics with sharp lexical boundaries is therefore the one corner this
   formulation does not reach**, and it is declared as a non-compatibility rather than a caveat. A
   factored grid over dimensions that are semantically independent is the most promising route, but it
   assumes an independence that scalar predicates may not license, and no claim is made here.

3. *Identifiability is untested.* With $m>1$ utility parameters addressing a $d$-dimensional field,
   $\theta_u$ acquires rotational degeneracies that §8.5's local convergence claim does not address.
   Nothing above rules this out; nothing above establishes it either.

<a id="ts3-code" name="ts3-code"></a>

**Code.** [`src/pcsr/network.py`](../src/pcsr/network.py) implements the network this unit specifies, with the grid in [`grid.py`](../src/pcsr/grid.py), the base world priors in [`priors.py`](../src/pcsr/priors.py) and the Euler integration in the C core, [`csrc/settle.c`](../csrc/settle.c) (`reference.py` when the core is not built).
