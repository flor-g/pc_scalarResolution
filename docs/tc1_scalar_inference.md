# <a id="tc1" name="tc1"></a>Text cell 1: Scalar inference as predictive coding

**Goal.** Build a predictive-coding / free-energy model of scalar inference with:

- a latent **world state** $s$: the proportion of a set that satisfies the predicate, as in the fraction of a jar of marbles that sank

- an observed **utterance** $y \in \{\textit{no},\textit{some},\textit{all}\}$

- a base world prior over $s$ whose sharpness is under the modeller's control, and is swept in Text cell 6

Text cell 3 fixes each of these and states the notation the rest of the notebook keeps to: $s$ lies
in the open interval $(0,1)$ and is carried in logit coordinates on a quadrature grid; $y$ clamps a
lexical field through the exclusion set of its entry; the base world prior is sampled on the same grid. The
letters here already follow that convention, so the observation is written $y$, since Text cell 3's
commitment 5 reserves $u$ for the utility level.

**Predictive-coding motivation.** Bogacz (2017) defines a log-joint quantity $F$ and performs gradient ascent on it to infer latent states (his Eq. (6), **p. 200**):

$$
F(\phi;y) = \ln p(\phi) + \ln p(y\mid \phi),
\qquad
\dot\phi \propto \frac{\partial F}{\partial \phi}.
$$
