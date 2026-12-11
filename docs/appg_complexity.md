## <a id="appg" name="appg"></a>TSD: the computational complexity of the simulation

*Code: `src/pcsr/reports/appg_complexity.py` · Output: `results/appg_complexity.txt` · Run: `python -m pcsr run appg`*

This appendix counts what it costs to run **this simulation**: the arithmetic the implementation (`src/pcsr/network.py`
and its C core, `csrc/settle.c`) performs on a serial machine, as a function of the node count $K$, the number of utility directions
$m$, the number of utterances $\lvert Y\rvert$ an exposure ensemble holds, and $\theta_u$. The
simulation is one instantiation of the architecture, and the architecture is one representation of
the process it models, so these counts represent the process's cost, through this instantiation.
They are not the complexity of the architecture: another instantiation of the same equations, with
another integrator or on parallel hardware, would count differently. Each quantity below is
therefore attributed to its source, either the equations every instantiation of the architecture
shares or a choice this instantiation makes.

**Notation.** For costs $f$ and $g$ that depend on the sizes above, $f=O(g)$ means that $f$ is at
most a constant multiple of $g$ once the sizes are large, and $f=\Theta(g)$ that it is also at least
one, so that $g$ is its rate of growth exactly. $\Theta$ is written wherever both bounds are shown,
and $O$ only where the upper one alone is. Throughout $m<K$, since the basis orthonormalizes $m+1$
functions on $K$ nodes, so a term such as $m^3$ is absorbed into $Km^2$. The atom count $n$ appears in no count below, and enters two quantities they depend on: through
$\theta_L$ it sets $\theta_u^\ast$ and, with it, the condition number of Eq. (D.1); and through the
lexical field it sets how much of the start lies in the slowest mode, which moves the step count of
Eq. (D.2) at a fixed $\theta_u$ (§3).

---

### <a id="appg-1" name="appg-1"></a>1. The spectrum of $H$ in closed form

At the model's $\sigma=1$, and with $B^{\mathsf T}WB=I$, which the basis satisfies by construction,
$H$ in the quadrature metric of TS3 §8 reads, in the symmetrized coordinates
$\operatorname{diag}(W^{1/2},I)\,H\,\operatorname{diag}(W^{-1/2},I)$, which have $H$'s eigenvalues,

$$H=\begin{pmatrix}2I_K&-\theta_u\hat B\\-\theta_u\hat B^{\mathsf T}&(1+\theta_u^2)I_m\end{pmatrix},
\qquad \hat B=W^{1/2}B,$$

and $\hat B$ has orthonormal columns. On the $K-m$ directions of $\mathbb R^K$ orthogonal to those
columns $H$ acts as $2$. Each column $\hat b_j$ pairs with the $j$th utility coordinate into the
block $\begin{pmatrix}2&-\theta_u\\-\theta_u&1+\theta_u^2\end{pmatrix}$, of trace $3+\theta_u^2$ and
determinant $2+\theta_u^2$, whose eigenvalues are therefore $1$ and $\theta_u^2+2$. Hence

$$\operatorname{spec}H=\{\,1\ (m\text{ times}),\ \ 2\ (K-m\text{ times}),\ \
\theta_u^2+2\ (m\text{ times})\,\},\qquad
\kappa(H)=\frac{\lambda_{\max}(H)}{\lambda_{\min}(H)}=\theta_u^2+2 .
\tag{D.1}$$

**The condition number $\kappa(H)$ depends on $\theta_u$ alone**, and on neither $K$ nor $m$. The report checks Eq. (D.1) at three node counts, three basis sizes and five values of $\theta_u$, and
finds it exact to $2.1\times10^{-15}$ of $\lambda_{\max}$. $\kappa(H)$ is not the **stiffness
ratio** of *Integration cost and conditioning* (TS4), which divides Eq. (28)'s $\varphi_u$
rate by the $\varphi_S$ rate and is a ratio of two diagonal entries of $H$. At the evaluation
network's $\theta_u^\ast$ the report prints both: $\kappa(H)=810.69$ against a stiffness ratio of
$404.85$. The step count below is set by $\kappa(H)$.

**The same split holds at any $\sigma$ and any basis**, and it is how `stiffest_state_rate` finds
$\lambda_{\max}(H)$ without decomposing $H$. $H$ couples $\varphi_S$ to $\varphi_u$ only through
$\hat B=W^{1/2}B$, whose singular values are the square roots of the eigenvalues $\gamma_j$ of
$B^{\mathsf T}WB$. So $H$ acts as $a=1/\sigma_L+1/\sigma_S$ on the directions of $\varphi_S$ that
$B$ does not reach, and splits into one block per $\gamma_j$,

$$\begin{pmatrix}a&-\theta_u\sqrt{\gamma_j}/\sigma_S\\-\theta_u\sqrt{\gamma_j}/\sigma_S&
1/\sigma_u+\theta_u^2\gamma_j/\sigma_S\end{pmatrix},$$

each with a larger root of at least $a$. $\lambda_{\max}(H)$ is the largest of those $m$ roots,
found from the $m\times m$ matrix $B^{\mathsf T}WB$ alone, and Eq. (D.1) is the case $\sigma=1$,
$B^{\mathsf T}WB=I$. The report compares it with the largest eigenvalue of the dense $H$: they agree
to $9.8\times10^{-16}$ of $\lambda_{\max}$ over the $45$ configurations above, and to
$9.6\times10^{-16}$ over $90$ more at three settings of $\sigma\ne1$ with an orthonormal, a random
and a rank-deficient basis.

### <a id="appg-2" name="appg-2"></a>2. The cost, operation by operation

| Operation | Where | Cost |
|---|---|---|
| Grid, base world prior and its normalization | `build_grid`, the constructor | $\Theta(K)$ |
| Basis: Gram–Schmidt on $m+1$ functions | the constructor | $\Theta(Km^2)$ |
| $\theta_u^\ast$ by Eq. (9.2): the Gram check, $\lvert Y\rvert$ lexical fields and projections, one quadratic | `theta_u_stationary_points` | $\Theta(Km^2+\lvert Y\rvert Km)$ |
| **Construction, on every `respawn`** | | $\boldsymbol{\Theta(Km(m+\lvert Y\rvert))}$ |
| Settled state in closed form, Eqs. (15)–(16): the Gram matrix, one projection, an $m\times m$ solve | `closed_form_fixed_point` | $\Theta(Km^2)$ |
| Literal listener; read-out, Eq. (12) | `literal_fixed_point`, `read_out` | $\Theta(K)$ |
| $\lambda_{\max}(H)$ blockwise from $B^{\mathsf T}WB$ (§1), twice per inference (the tolerance and $\tau_\varepsilon$) | `stiffest_state_rate` | $\Theta(Km^2)$ |
| One Euler step of Eqs. (18)–(19): the prediction $\theta_uB\varphi_u$ and the projection $B^{\mathsf T}W\varepsilon_S$, and with the history recorded, $F$ as well | `infer` | $\Theta(Km)$ |
| The number of Euler steps, $N$ | `infer` | Eq. (D.2) |
| One update of Eq. (20): $\lvert Y\rvert$ inferences, each from the same start | `learn_theta_u` | $\lvert Y\rvert$ inferences |

Every $\Theta$ in the table holds because the operation performs a fixed amount of arithmetic for
given sizes, whatever the input. One row is a choice of **this instantiation** and not a
requirement of the equations it integrates: the matrix the closed form's solve inverts is a
multiple of the identity, since $B^{\mathsf T}WB=I$.

### <a id="appg-3" name="appg-3"></a>3. How many Euler steps

With the error units eliminated, each eigenvalue $\lambda$ of $H$ gives rates $s$ solving
$\tau_\varepsilon\tau_\varphi s^2+\tau_\varphi s+\lambda=0$ (`fast_time_constant`). By default
$\tau_\varepsilon=\tau_\varphi/(4\lambda_{\max}(H))$ and $\mathrm dt=\tau_\varepsilon/2$, so
$\mathrm dt=\tau_\varphi/(8\lambda_{\max}(H))$.

`infer` does not step Eqs. (18)–(19) by forward Euler on the combined system: each step updates the
error units first, and then the states from the **updated** errors. Per eigenvalue $\lambda$ of $H$,
with $\alpha=\mathrm dt/\tau_\varepsilon$ and $\beta=\mathrm dt/\tau_\varphi$, a step is therefore
the map, on the mode's error and state coordinates,

$$\begin{pmatrix}1-\alpha&\alpha\\-\beta\lambda(1-\alpha)&1-\alpha\beta\lambda\end{pmatrix},
\qquad\det=1-\alpha,\qquad\operatorname{tr}=2-\alpha-\alpha\beta\lambda .$$

Under `infer`'s guards, $\mathrm dt\le\tau_\varepsilon\le\tau_\varphi/(4\lambda_{\max}(H))$, so
$\alpha\le1$ and $\alpha\beta\lambda\le\alpha^2/4$ for every $\lambda\le\lambda_{\max}(H)$. The
discriminant $\operatorname{tr}^2-4\det$ is then at least $\alpha^3/2>0$, and
$1\mp\operatorname{tr}+\det>0$, so **both factors are real and lie in $[0,1)$**: the integration
is stable and does not oscillate, with no separate check. At the defaults $\alpha=\tfrac12$, and
the slow factor of the slowest mode, $\lambda_{\min}(H)=1$ of Eq. (D.1), is

$$\mu_1=1-\frac1{8\kappa(H)}-\frac1{64\,\kappa(H)^2}+O\big(\kappa(H)^{-3}\big),
\qquad -8\kappa(H)\log\mu_1=1+\frac3{16\,\kappa(H)}+O\big(\kappa(H)^{-2}\big),$$

so each step shrinks that mode by $1-1/(8\kappa(H))$ to leading order. Integration stops once the largest derivative
has stayed below the tolerance for ten steps. Every other mode shrinks faster, so the count is set
by the slowest one. Let $a$ be the largest derivative at the start and $a_1$ the slowest mode's
share of it:

$$8\,\kappa(H)\,\log\frac{a_1}{\mathrm{tol}}\;\lesssim\;N\;\lesssim\;
8\,\kappa(H)\,\log\frac{C\,a}{\mathrm{tol}}+10,
\tag{D.2}$$

to leading order in $1/\kappa(H)$, where $C$ depends only on how far the eigenvectors of the
linear system are from orthogonal. So $N=O\big(\kappa(H)\log(a/\mathrm{tol})\big)$ always, and
$N=\Theta\big(\kappa(H)\log(a/\mathrm{tol})\big)$ whenever $a_1$ is a fixed fraction of $a$. A start
with no component in the slowest mode would settle sooner.

The report integrates fourteen configurations with $\theta_u$ fixed, **a control**: the step
count is read here as a function of $\theta_u$, which each configuration's own $\theta_u^\ast$
does not vary. In each, the largest derivative's decay per step over the second half of the run,
times $8\kappa(H)$, is $1.0334$ at $\kappa(H)=6$ and falls to $1.0005$ at $\kappa(H)=402$, and the
report prints $-8\kappa(H)\log\mu_1$ beside it: the two agree to within $0.0002$ in every row, which
the leading-order factor alone does not explain. The runs therefore decay at the slowest mode's
rate, which shows that $a_1>0$, so the lower bound applies to every run printed. $N/\kappa(H)$ runs from $176.2$ to $204.0$. At a fixed $\theta_u$ it agrees across
the three node counts to within $0.1$, and it moves little with $m$: $182.3$, $187.0$ and
$187.5$ at $m=1,2,3$ and $\kappa(H)=102$.

**The atom count moves the step count without moving the spectrum.** At $\theta_u=5$, a control,
and $K=101$, the atom counts $n=2$, $10$ and $100$ give $5{,}300$, $5{,}310$ and $5{,}100$ steps at the
same $\lambda_{\max}(H)=27$ and the same largest derivative $a$ at the start. What moves is $a_1$,
the slowest mode's share of the start, which the lexical field sets: it reads $7.47$, $8.12$ and
$3.04$, and $\log(a_1/\mathrm{tol})/(-\log\mu_1)$ plus the ten steps of patience reproduces each
count to within one step (block 2b).

**What in the step count the equations supply, and what this instantiation does.** $N\,\mathrm dt$
is the settling time in the time of Eqs. (18)–(19). In units of $\tau_\varphi$ it is $25.5$ at
$\kappa(H)=6$ and $22.0$ at $\kappa(H)=402$. It falls slightly because the tolerance is keyed to
$\lambda_{\max}(H)$, so $\log(a/\mathrm{tol})$ shrinks as $\theta_u$ grows. $N$ counts the same
time in steps, $N=(N\,\mathrm dt/\tau_\varphi)\cdot\tau_\varphi/\mathrm dt$ with
$\tau_\varphi/\mathrm dt=8\lambda_{\max}(H)$. Of that factor, the equations every instantiation
shares supply the separation: commitment 7 of TS3 requires
$\tau_\varphi/\tau_\varepsilon\ge4\lambda_{\max}(H)$, which *Integration cost and conditioning*
reports. This instantiation supplies the rest: it sets $\tau_\varepsilon$ at that bound, integrates
by Euler at $\mathrm dt=\tau_\varepsilon/2$, and stops at a tolerance keyed to
$\lambda_{\max}(H)$. So the $\theta_u^2$ in $N$ enters through the separation the equations
require, and that it appears as a count of steps, with the constant $8$, is this instantiation's.

### <a id="appg-4" name="appg-4"></a>4. The total

One inference by integration, the two evaluations of $\lambda_{\max}(H)$ followed by $N$ steps:

$$T_{\text{infer}}=\Theta(Km^2)+\Theta(Km)\,N
=O\!\left(Km\left(m+(\theta_u^2+2)\log\frac{a}{\mathrm{tol}}\right)\right).
\tag{D.3}$$

The total is an $O$ and not a $\Theta$ because $N$ is. One inference in closed form costs
$\Theta(Km^2)$, and building a network costs $\Theta(Km(m+\lvert Y\rvert))$.

Learning by Eq. (20) runs until its own update falls below its tolerance, and raises at
`num_updates`. No bound on the number of updates $U$ is derived here beyond that cap, so

$$T_{\text{learn}}=O\!\left(U_{\max}\,\lvert Y\rvert\,Km\left(m+\max_t(\theta_t^2+2)\,
\log\frac{a}{\mathrm{tol}}\right)\right),$$

with $U_{\max}$ the cap, and the maximum taken over the $\theta_u$ the flow passes through.

The memory is $\Theta(Km)$ for $B$, and $\Theta(mN)$ for the history of an inference when it is
recorded.

**The counts describe arithmetic and not seconds.** The time per Euler step, printed on the report's `cost:`
lines, grows in proportion to $K$ from $K=101$ to $K=3201$ on the machine that ran it,
from $0.9$ to about $33$ µs, as the $\Theta(Km)$ cost of a step in §2's
table predicts at fixed $m$. On the notebook's
PyTorch implementation it grew far more slowly, from $45.5$ to $70.5$ µs, because a fixed overhead per operation outweighed the arithmetic at these sizes. Seconds therefore depend on the implementation as well as on the machine, and this supplement quotes step counts wherever a comparison has to survive a change of either (TS4).

<a id="codeg" name="codeg"></a>

**Code.** [`src/pcsr/reports/appg_complexity.py`](../src/pcsr/reports/appg_complexity.py) prints what this unit quotes, to [`results/appg_complexity.txt`](../results/appg_complexity.txt).
