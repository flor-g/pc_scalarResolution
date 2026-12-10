## <a id="tc2" name="tc2"></a>Text cell 2: High-level predictive-coding pseudocode (reference implementation plan)

This cell is **pseudocode**. It sketches the classical predictive-coding pattern:

1. Maintain **state units** (latent causes) and **error units** (prediction errors).

2. Run **inner-loop inference dynamics** until errors settle.

3. Run **outer-loop learning** (Hebbian-style) on synapses generating predictions.

**Connection to Bogacz (2017).**
- In the hierarchical predictive-coding network, state and error dynamics take the form (Bogacz Eqs. (53)–(54), **p. 206**):

$$
\dot\phi_i = -\varepsilon_i + h'(\phi_i)\,\Theta_{i-1}^\top\varepsilon_{i-1}
$$

$$
\dot\varepsilon_i = \phi_i - \Theta_i h(\phi_{i+1}) - \Sigma_i\varepsilon_i.
$$

- Learning the generative weights is Hebbian in the sense that updates are proportional to a product of an error term and an activity term (e.g., Bogacz Eq. (50), **p. 206**):

$$
\Delta\Theta \propto \varepsilon\,h(\phi)^\top.
$$

- For learning **noise/uncertainty** parameters with local plasticity, Bogacz introduces an auxiliary inhibitory interneuron $e_i$ and dynamics (Eqs. (59)–(60), **p. 207**) so that error nodes converge to precision-weighted errors (Bogacz Eq. (61), **p. 207**):

$$
\dot\varepsilon_i = \phi_i - g_i(\phi_{i+1}) - e_i,\qquad
\dot e_i = \Sigma_i\varepsilon_i - e_i.
$$

---

### <a id="tc2-bogacz" name="tc2-bogacz"></a>Bogacz's construction in one dimension, step by step

The accompanying paper (§2.2) keeps what its later sections use of Bogacz (2017). This section sets the construction out step by step, in his scalar notation, with his section and equation numbers.

1. **Two constraints** (his §1). Bogacz states two constraints that a model would need to satisfy to be considered biologically plausible: local computation, in which a neuron computes only from the activity of its inputs and the weights of those inputs, and local plasticity, in which a synapse changes only on the basis of its pre-synaptic and post-synaptic activity.
2. **The problem** (§2, Eqs. 1–3). An organism infers the size $v$ of a food item from a light intensity $u$. The likelihood is $p(u\mid v)=f(u;g(v),\Sigma_u)$ and the prior $p(v)=f(v;v_p,\Sigma_p)$.
3. **Exact inference** (§2.1, Eqs. 4–5). The exact posterior requires the normalizing integral $p(u)$, which is what makes exact inference hard. For a discrete distribution, circuits in the basal ganglia have been proposed to compute the normalization (Bogacz & Gurney, 2007, as reported by Bogacz, 2017, §2.1).
4. **The most likely value** (§2.2, Eqs. 6–9). The estimate $\phi$ is found by gradient ascent on $F=\ln p(\phi)+\ln p(u\mid\phi)$, which moves it towards a maximum of $F$; with a nonlinear $g$, the ascent can stop at a local maximum. The gradient (Eq. 8) is a sum of two terms, weighted by the reliabilities of the prior over $v$ and of the input.
5. **Prediction errors** (§2.3, Eqs. 10–14). The two terms are named prediction errors, $\varepsilon_p$ and $\varepsilon_u$ (Eqs. 10–11), and a network of nodes computes them with local operations. In that network the prior mean $v_p$ is the weight of a connection from a tonically active neuron (§2.3).
6. **Learning the parameters** (§2.4, Eqs. 15–21). $v_p$, $\Sigma_p$ and $\Sigma_u$ are learned by ascending $F$, with rules of Hebbian form. They are updated after each observation and, the observations differing, never converge; they stay near the values at which the expected change is zero (§2.4). The variances are where precision learning enters (§2.4).
7. **Learning a relationship between levels** (§2.5, Eqs. 22–29), of the form $g(v)=\theta h(v)$. In the linear case, $g(v)=\theta v$, the rule for $\theta$ is the product of an error and a state activity, $\partial F/\partial\theta=\varepsilon_u\phi$ (Eq. 25).
8. **Free energy** (§3, Eqs. 30–35). The posterior is approximated by a distribution $q(v)$ chosen to minimize the Kullback–Leibler divergence from the true posterior. Since the divergence is non-negative, the negative free energy of a suitable $q$ is a lower bound on $\ln p(u)$, so maximizing it both fits $q$ and learns the parameters: one objective serves inference and learning. Bogacz then takes $q$ to be a delta at $\phi$ and drops the term $-\int q\ln q$, which does not depend on $\phi$ (his Eq. 34). For a delta the dropped term is not finite, so what remains, the $F$ of step 4, is not itself the bound: the reduction yields the objective of maximum a posteriori inference, whose gradient in $\phi$ is the limit of the bound's gradient in the centre of a Gaussian $q$ whose width tends to zero.
9. **A hierarchy** (§4.2, Eqs. 51–56), each level predicting the one below; it is stated here with one scalar per level. In the vector form the weights between two levels are a matrix, each entry learned by its own product of an error and a state activity (Eq. 56), and the same matrix carries the prediction down and, transposed, the error up (Eqs. 53–54).
10. **Local plasticity for the variances** (§5, Eqs. 57–66). In the vector form the rules that learn the variances contain a matrix inverse, so the change of one weight would depend on the weights of other synapses. Bogacz removes the inverse by adding to each prediction-error node an interneuron whose activity holds the quantity the rule needs (§5.1, Eqs. 59–63). The error nodes are assumed to settle much faster than the rest of the network, and under that separation they converge to stable fixed points (§§5.1, 6).

**The two standard decompositions of the free energy.** The second is Bogacz's Eq. (33) rearranged:

$$
\mathcal F(q)=D_{KL}[q(v)\|p(v)]-\mathbb E_q[\log p(u\mid v)],
$$
$$
\mathcal F(q)=D_{KL}[q(v)\|p(v\mid u)]-\log p(u).
$$

Free energy therefore upper-bounds surprisal. The quantity above is minimized; Bogacz's $F$ is its negative and is maximized (his Eqs. 32–35), and this notebook follows his sign (Text cell 3, preamble item 4).

**What the construction assumes to be Gaussian, and why it breaks without it.**

- What is assumed Gaussian is the generative model's densities: the prior over the hidden variable and the likelihood of the input (Eqs. 1–3). The posterior need not be Gaussian. Bogacz's own $g(v)=v^2$ makes it non-Gaussian, which is why he approximates it; the posterior "may have a complicated shape" (§3, recalling §2.1).
- A Gaussian log-density is quadratic in the difference between an activity and its prediction, so the gradient (Eq. 8) is a sum of such differences, each divided by a variance, the likelihood's term multiplied by $g'(\phi)$. Each difference is what an error node computes by subtraction (Eqs. 10–11), and it is why each update reads only its own afferents (Eqs. 7–11). Under another family the score, and with it the rules that learn the variances, generally changes, so Bogacz's displayed equations would have to be re-derived.
- For the Gaussian, the normalizers collect into terms in $\ln\Sigma$ and a constant, so they drop out of the gradient in $\phi$ (Eq. 7).
- The rules that learn the variances are derived from the Gaussian's dependence on $\Sigma$ (§2.4, Eqs. 15–21; §5.1, Eqs. 57–66).
- The delta approximation keeps only a mode of the posterior (§3, Eqs. 30–34).

<a id="pseudocode" name="pseudocode"></a>

```python
# PSEUDOCODE
# shapes: batch B, latent dim D2, sensory dim D1
#batch size is the number of independent scenarios/participants we are simlutating at time t
#dimension is the number of features in a given layer

phi2 = torch.zeros(B, D2)          # state units (layer 2)
eps1 = torch.zeros(B, D1)          # error at sensory level
eps2 = torch.zeros(B, D2)          # error at latent level (optional, if adding a prior)
e1   = torch.zeros(B, D1)          # interneuron for local Sigma(variance) learning (optional, sets how much we care about errors form different sources)

for t in range(T): #time iteration
    pred1 = (h(phi2) @ Theta1.T)   # generate(phi2) = Theta1 h(phi2)

    if local_sigma:               # cf. Bogacz Eq. 59–60
        eps1 = eps1 + dt * (u - pred1 - e1) # error = (input - prediction) - sigma_eps
        e1   = e1   + dt * (eps1 * Sigma1 - e1)
    else:                         # cf. Bogacz Eq. 54
        eps1 = eps1 + dt * (u - pred1 - eps1 * Sigma1)

    # phi2 update (Eq. 53): bottom-up drive from eps1
    bu = (eps1 @ Theta1)          # take the sensory error eps1 and multiply by the weight matrix to feed the higher layer
    phi2 = phi2 + dt * (hprime(phi2) * bu - eps2)  # take derivative (dh/dphi) and multiply it by bottom-up error, subtract with top-down pressure (eps2)

# After inference settles: Hebbian weight update (Bogacz Eq. 56 / 50)
Theta1 += lr_theta * (eps1.T @ h(phi2)) / B

# If learning Sigma locally: Bogacz Eq. 71 (diagonal case -> elementwise)
if local_sigma:
    Sigma1 += lr_sigma * ((eps1 * e1).mean(dim=0) - 1.0)
    Sigma1 = Sigma1.clamp_min(1e-3)   # keep positive
```
