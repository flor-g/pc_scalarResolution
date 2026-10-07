### <a id="tc2-bogacz" name="tc2-bogacz"></a>Bogacz's construction in one dimension, step by step

The accompanying paper (§2.2) keeps what its later sections use of Bogacz (2017). This section sets the construction out step by step, in his scalar notation, with his section and equation numbers.

1. **Two constraints** (his §1). Bogacz states two constraints that a model would need to satisfy to be considered biologically plausible: local computation, in which a neuron computes only from the activity of its inputs and the weights of those inputs, and local plasticity, in which a synapse changes only on the basis of its pre-synaptic and post-synaptic activity.
2. **The problem** (§2, Eqs. 1–3). An organism infers the size $v$ of a food item from a light intensity $u$. The likelihood is $p(u\mid v)=f(u;g(v),\Sigma_u)$ and the prior $p(v)=f(v;v_p,\Sigma_p)$.
3. **Exact inference** (§2.1, Eqs. 4–5). The exact posterior requires the normalizing integral $p(u)$, which is what makes exact inference hard. For a discrete distribution, circuits in the basal ganglia have been proposed to compute the normalization (Bogacz & Gurney, 2007, as reported by Bogacz, 2017, §2.1).
4. **The most likely value** (§2.2, Eqs. 6–9). The estimate $\phi$ is found by gradient ascent on $F=\ln p(\phi)+\ln p(u\mid\phi)$, which moves it towards a maximum of $F$; with a nonlinear $g$, the ascent can stop at a local maximum. The gradient (Eq. 8) is a sum of two terms, weighted by the reliabilities of the prior and of the input.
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
