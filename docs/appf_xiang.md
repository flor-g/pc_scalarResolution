## <a id="appf" name="appf"></a>TSC: the scale-class comparison with Xiang et al. (2022)

*Code: `src/pcsr/reports/appf_xiang.py` · Output: `results/appf_xiang.txt` · Run: `python -m pcsr run appf`*

TS8 fixes $\theta_L$ by the predicate's own resolution, $\theta_L=\log(2n-1)$ (Eq. 8.5), and
leaves open what fixes $n$ for a predicate with no atoms to count. This appendix runs the model over
a ladder of such resolutions on the 96 items of Xiang, Kennedy, Xu & Leffel (2022), with those
authors' own elicited priors, and reports where its predictions match their measurements and where
they do not. It states the class-to-entry map it runs, reports the comparison, and stops there.
**Nothing below says what any mismatch is due to.** The two conjectures behind the set-up are stated
in the accompanying paper (§§5.3.1–5.3.2) and not here, and this appendix neither adopts nor rejects
them.

**Why, and not merely that.** $n$ is swept below and not set, because the architecture clamps
$\varphi_L$ and cannot yet vary $n$ within the model: each run fixes one $n$, and the sweep varies it
only across runs. Each class carries one entry of Eq. (8.1), and one $\theta_L$ fixes both of that
entry's endpoints. How stably a predicate fixes its resolution, which is what Conjecture I concerns
(the accompanying paper, §5.3.1), is therefore not a quantity of any single run. A result obtained under commitments this project expects
to revisit is evidence about **this** phase of the model, and the tables below are reported in that
spirit.

---

### <a id="appf-1" name="appf-1"></a>1. The class-to-entry map

**The map is stipulated.** Each scale class is given an entry of Eq. (8.1), read in that adjective's
own orientation:

$$\textit{maximum-standard}\mapsto\chi_{\textit{all}},\qquad
\textit{minimum-standard}\mapsto\chi_{\textit{some}},\qquad
\textit{relative}\mapsto\mathbb 1[\zeta<t] .
\tag{C.1}$$

The ground of the stipulation is given in the accompanying paper (§4.2.1). The relative class's
entry is written for completeness and is not modelled (§2).

**The endpoint orientation is the architecture's scale structure.** Xiang et al. relate the
endpoint-oriented thresholds of the absolute classes to a semantic convention for closed-scale
adjectives (pp. 42, 47).
In this architecture that orientation is not added to the model: it is its scale structure, whose
entries are anchored at the ends of the closed proportion scale as the Voronoi cells of the counts $0$
and $n$. $\theta_L$ itself is not a convention; it is a function of the atomicity $n$ (Eq. 8.5).

**$n$ and $\Lambda$ are fitted here, and here only.** Nothing else in this supplement is fitted.
Conjecture I (the accompanying paper, §5.3.1) is a claim about atomicity and lexical strength
together. In the model's quantities atomicity is $n$, the count Eq. (8.5) turns into a threshold, and
lexical strength is $\Lambda$, the scalar of $g_y(\varphi_L)$ that TS3 §2 carries under that
name, so a comparison that did not vary both could not bear on it. The report therefore sweeps both, locates the fit per class, and labels the result as
fitted wherever it prints it. The fit is one $(n,\Lambda)$ per class and not one per (class, image
type): a constrained model should carry as few fitted quantities as it can, and the second fit is
declined rather than argued against.

---

### <a id="appf-2" name="appf-2"></a>2. What is instantiated, and what is not

**The relative class is not modelled.** Its entry in Eq. (C.1) needs a cut $t$ that is neither
endpoint, and this phase fixes both endpoints with the one $\theta_L$; a context threshold is a
quantity of the entry that TS3 §2's inventory does not have. Its 40 items stay in the data
file, carry no prediction, and appear in no table below. What follows covers the two absolute
classes, 56 items.

**$n$ is swept, not set.** $n$ is the predicate's atomicity. The five-point measurement does not fix
it, and for gradable adjectives it is unstable, in the sense of Chierchia (2010) that the accompanying
paper follows (§5.3.1). Whether the options a task offers can affect an
unstable atomicity is a fair question, but the translation does not assume that they fix it. $n$ and
$\Lambda$ are swept together on powers of two: $n\in\{2^2,\dots,2^7\}$ and $\Lambda\in\{2^2,\dots,2^{10}\}$,
at the grid half-width $Z=6$ of every other unit. $n=2^8$, $2^9$ and $2^{10}$ are outside the ladder,
because Eq. (8.5) then gives $\theta_L=6.2364$, $6.9305$ and $7.6241$, none below $Z$ (block F.1). The
default $n=10$ of every other unit in this supplement is untouched.

**The five positions: partition R1.** The authors elicit priors and posterior degrees over five
unlabelled images per scale. On the absolute scales one extreme image is exactly degree zero (a
straight nail, a plain circle): position 5 in the maximum adjective's orientation, position 1 in the
minimum adjective's. That image takes the Voronoi cell of its endpoint count at the given $n$,
$[1-\tfrac1{2n},1]$ in the maximum class's orientation and $[0,\tfrac1{2n}]$ in the minimum class's,
which is exactly the region $\chi_{\textit{all}}$ keeps and $\chi_{\textit{some}}$ excludes. The other
four positions take four cells of equal width over the rest of the scale. At $n=4$ the maximum class's
edges are $0.2188$, $0.4375$, $0.6562$ and $0.8750$. The other extreme image carries no endpoint
status: nothing in the stimuli shows it to be the end of a closed scale. Each minimum item's image set
is its maximum antonym's, with the positions in reverse order, so the two classes' partitions are one
physical partition, mirrored. The partition does two jobs: it is the support of the elicited prior,
and it gives the read-out's five bins. $n$ moves the cells with $\theta_L$, and block F.1 checks at every
$n$ that the five cells partition the grid and that the endpoint cell is the entry's own region, node
for node.

**The ensemble is $\{\chi,\ker\chi\}$.** Eq. (9.3) averages over an exposure ensemble, and for each
entry this appendix takes it to hold the entry and its kernel, which is what TSB stipulates
for any entry. For $\chi_{\textit{some}}$ the kernel *is* $\chi_{\textit{no}}$, exactly
($\chi_{\textit{no}}+\chi_{\textit{some}}=1$ at every node); for $\chi_{\textit{all}}$ it is a field
no utterance of `UTTERANCES` names. The ensemble is therefore architectural and not lexical: it is
the entry's kernel whether or not English supplies a word for it. For these two classes, in this
phase, the antonym the authors paired each item with **coincides** with that kernel, a consequence
of one $\theta_L$ fixing both endpoints, not a claim about antonymy, which is a lexical accident of
two words sharing a scale.

**The ensemble is the inventory's, not the experiment's.** Membership follows from having met an
entry somewhere, not from having met it in this experiment; the authors' latin square in fact shows
no participant both adjectives of an image set. What a participant was shown constrains nothing
about what their inventory holds.

**The elicited prior becomes $\ell_0$.** A five-cell probability vector is pushed onto the grid as a
density in $s$ that is constant on each cell of R1, times the Jacobian $s(1-s)$ of Eq. (1).

**No published statistic is printed by any report, and none is compared.** The report prints this
model's predictions and our own statistics of them against the authors' measurements. The models of
that paper set their thresholds by other means than this architecture, whose $\theta_L$ is fixed by an
atomicity that is swept here, so their statistics and these are not statistics of the same model
quantity and are not set side by side.

---

### <a id="appf-3" name="appf-3"></a>3. What is measured

For each item, a read-out's profile is its mass in the five cells of R1. The report reports two
read-outs side by side.

**The literal listener beside the full network.** Experiment 3 asks for a posterior degree ("how ADJ
was the X that the speaker saw?"; Xiang et al. §2.3). Whether that task elicits a literal judgement or
a pragmatic one is not settled here: a question about degree does not by itself call for a utility
level. Every block therefore reports the literal listener $q_{\mathrm{lit}}$, whose field is
$\ell_0-\varphi_L$, beside the full network at $\varphi_S^\ast(\theta_u^\ast)$. A third reference, the
tempered control, is printed where the decomposition needs it (blocks F.4, F.5 and F.10): $\theta_u=0$
at the model's $\sigma$, whose field is $\tfrac12(\ell_0-\varphi_L)$ (TS3 §7). It differs from
$q_{\mathrm{lit}}$ by the finite $\sigma_S$ alone, so the step from $q_{\mathrm{lit}}$ to the tempered
control is the tempering's, and the step from the tempered control to the full network is the utility
level's.

$R^2$ is the squared Pearson correlation over item $\times$ position rows,

$$R^2=\frac{\big(\sum_i (\hat p_i-\bar{\hat p})(p_i-\bar p)\big)^2}
{\sum_i (\hat p_i-\bar{\hat p})^2\ \sum_i (p_i-\bar p)^2},
\tag{C.2}$$

computed as the authors compute theirs.

**The plane, and the fit located apart from it.** Block F.2 prints $R^2$ at every $(n,\Lambda)$ of the
two ladders, per class and read-out. Block F.3 then locates the fit between the plane's points: from
the plane's best cell, every integer $n$ from half to twice its $n$, and for each a golden-section
search in $\log\Lambda$ from half to twice its $\Lambda$, both kept within the ladders. The located value
is stated apart from the plane, with a band: the points evaluated within $0.005$ of the located
maximum, the width the search resolves. Block F.3 reads each located coordinate as *interior*, *at
the ladder's end*, *flat over the searched range*, or with its *band reaching the searched range's
edge*. Only an interior coordinate is bounded on both sides by the data. Blocks F.4 to F.8 and F.10
are read at each class's located fit for the full network, the literal listener included.

All 56 modelled items are scored: 160 rows in the maximum class and 120 in the minimum class, and
the report prints both counts.

**The half-width.** Block F.11 recomputes the full network's $R^2$ at the located fit for $Z=5$, $6$,
$7$, $8$, $9$ and $10$, holding the node spacing as TS8 does. The maximum class reads $0.992$ to
$0.993$ throughout; the minimum class reads $0.403$ at $Z=5$, $0.442$ and $0.443$ at $Z=6$ and $7$, and
$0.447$, $0.452$ and $0.449$ at $Z=8$, $9$ and $10$.

---

### <a id="appf-4" name="appf-4"></a>4. What matches

**The class-to-entry map of Eq. (C.1) is what the data also suggest.** Each absolute class's measured
profile is the profile of the entry the map assigns it: the maximum class's mass sits in the
top cell ($0.962$ under shapes, $0.929$ under artifacts), and the minimum class's is spread over every
cell but the bottom one ($0.017$ and $0.015$ there), which is what $\{\zeta\le-\theta_L\}$ excludes.

**The maximum class is fitted almost exactly by either read-out, and fixes neither $n$ nor $\Lambda$.**
The full network's located fit is $R^2=0.993$ at $n=16$, $\Lambda=7.19$, and the literal listener's
is $0.993$ at $n=126$, $\Lambda=7.75$. Neither is located in the sense above: for both, $n$ is flat over
the searched range and the $\Lambda$ band reaches the searched range's upper edge. In the plane, every
cell with $\Lambda\ge16$ reads $0.992$ for both read-outs at every $n$. Below that the full network falls
away at the largest $n$: at $n=128$ it reads $0.832$ at $\Lambda=8$ and $0.263$ at $\Lambda=4$. These data are consistent with the hard entry of the
$\Lambda\to\infty$ limit.

**The minimum class's full network requires a finite $\Lambda$, and its fit sits at the smallest
$n$.** Its located fit is $R^2=0.442$ at $n=4$, the ladder's end, and $\Lambda=21.55$, an interior value
with the band $19.03$ to $23.57$. In the plane the row $n=4$ reaches $0.429$ at $\Lambda=16$, while the
row $n=128$ is still rising at the top of the ladder, $0.329$ at $\Lambda=1024$.

**On the minimum class the full network's fit is earned in two steps, and the utility level's is the
larger.** At that located fit the literal listener reaches $R^2=0.112$, the tempered control $0.255$
and the full network $0.442$: the tempering earns $0.143$ and the utility level $0.187$. On the maximum
class all three reach $0.990$ to $0.993$, which is to say that class is fitted by the entry alone.
Block F.5 also prints the two classes pooled: $0.860$, $0.834$ and $0.771$.

**Every read-out moves up the scale from the elicited prior, as the data do.** In mean scale position
(block F.8), the literal listener moves $+0.64$ and $+1.45$ in the maximum class (shapes, artifacts)
and $+2.24$ and $+1.05$ in the minimum class; the full network $+0.64$, $+1.43$, $+3.03$ and $+2.09$;
the data $+0.57$, $+1.32$, $+2.39$ and $+2.11$. The literal listener's movement barely depends on $n$:
at every $n$ of the ladder, each class at its located $\Lambda$, it stays at $+0.64$ in the maximum class
under shapes, and within $+1.41$ to $+1.45$, $+2.24$ to $+2.26$ and $+1.04$ to $+1.07$ in the other three
conditions.

**The direction of the image-type difference, for the full network.** In the minimum class the
measured mean scale position is lower under shapes than under artifacts, $-0.84$, and the full
network's difference has the same sign, $-0.18$. In the maximum class the data, the literal listener
and the full network are all near zero, $+0.09$, $+0.03$ and $+0.05$.

---

### <a id="appf-5" name="appf-5"></a>5. What does not match

**The minimum class.** The full network reaches $R^2=0.442$ at its located fit and the literal
listener $0.124$ at its own, against $0.993$ for the maximum class. The literal listener's own fit is
located at $n=9$, with $\Lambda$ flat over the searched range, $32$ to $128$; in the plane it reads
$0.109$ to $0.117$ at every $n$ for every $\Lambda\ge8$. Split by image type, the full network's $R^2$ is
$0.101$ under shapes and $0.870$ under artifacts (block F.10 (c)). The measured profile has its global
maximum at position 3 under shapes and at position 5 under artifacts; the literal listener's is at
position 3 in both conditions, and the full network's at position 5 in both.

**The image-type difference in the minimum class.** Measured, $-0.84$; the full network gives $-0.18$,
the right sign and about a fifth of the magnitude; the literal listener gives $+0.07$, the opposite
sign. The elicited priors differ by $-1.12$.

**The gap between the classes.** Measured, the maximum class sits $+1.35$ above the minimum under
shapes and $+0.41$ under artifacts. The literal listener gives $+1.56$ and $+1.61$, nearly the same in
both conditions, and the full network $+0.78$ and $+0.55$. The elicited priors are $+3.16$ and $+1.21$
apart. All four orderings agree, and the spans do not.

**Displacement from the elicited prior, in the minimum class.** Under shapes the data move $+2.39$ from the
elicited prior, the literal listener $+2.24$ and the full network $+3.03$; under artifacts the data move
$+2.11$, the literal listener $+1.05$ and the full network $+2.09$. The literal listener stays short of
the data in both conditions; the full network overshoots them under shapes and meets them under
artifacts.

These are reported. This appendix offers no account of them.

---

### <a id="appf-6" name="appf-6"></a>6. How far the utility level reaches

Four facts about $\theta_u^\ast$ in this configuration, all printed in block F.10.

**Its sign is a property of $\ell_0$ alone.** The ensemble is $\{\chi,\ker\chi\}$ and
$\chi+\ker\chi=\mathbf 1$, so $\sum_y\varphi_{L,y}=\Lambda\mathbf 1$ and the $\Lambda$ term
cancels against $B^{\mathsf T}W\mathbf 1=0$ (App. C §2):

$$\sum_y c_y=B^{\mathsf T}W(2\ell_0-\Lambda\mathbf 1)=2B^{\mathsf T}W\ell_0 .
\tag{C.3}$$

Eq. (9.2) gives $\theta_u^\ast$ the sign of $\langle\mu_u,\sum_y c_y\rangle$, so **that sign is
independent of $n$, of $\Lambda$ and of which entry was uttered**: it is fixed by $\ell_0$. Verified to
$1.9\times10^{-12}$ over six $n$, four $\Lambda$ and all 56 scored items.

**The sign follows $\ell_0$, and a mean over items does not report it.** At the located fit, every
minimum item's $\theta_u^\ast$ is negative (medians $-129.6$ under shapes and $-147.3$ under artifacts),
every maximum item's under shapes is positive (median $+20.8$), and the maximum items under artifacts
split, 7 negative and 9 positive (median $+23.7$). $|\theta_u^\ast|$ diverges near TS9's
degenerate ray and reaches $845.9$ here, so one near-ray item can dominate an average; block F.10
reports medians and sign counts instead.

**Where the field has reached Eq. (24)'s limit, the sign cannot reach the read-out**, since that
limit is the same from either sign and the gap to it falls as $1/|\theta_u|$. In the minimum class the
settled field is within $1.8\times10^{-2}$ (shapes) and $1.2\times10^{-2}$ (artifacts) of the limit, in
the maximum class within $3.3\times10^{-2}$ and $9.3\times10^{-2}$, and scoring the limit instead of the
settled field changes no condition's $R^2$ by more than $0.001$.

**What the amplification does.** Eq. (24)'s limit, $\tfrac12(I+BB^{\mathsf T}W)(\ell_0-\varphi_L)$,
doubles the $\operatorname{span}B$ component of the tempered control $\tfrac12(\ell_0-\varphi_L)$,
which displaces the read-out up the scale. The utility level's displacement is therefore measured
from the tempered control, in mean scale position. In the minimum class it is $+0.53$ under shapes and
$+0.78$ under artifacts, while the data sit $-0.11$ and $+0.80$ from the tempered control; the
tempering's own step, from the literal listener to the tempered control, is $+0.26$ and $+0.25$. In the
maximum class the two steps nearly cancel: the tempering's is $-0.06$ and $-0.22$, the utility level's
$+0.06$ and $+0.20$.
These are reported here; what the accompanying paper makes of them is said there
(§6.1), and not in this appendix.

### <a id="appf-7" name="appf-7"></a>7. The parity of the two entries, at every resolution

TSA §5 argues from parity that the extreme-favouring axis is the even coordinate. At every $n$
of the ladder the two absolute entries' loadings $\kappa_y=B^{\mathsf T}W\chi_y$ make that concrete
(block F.9): their tilt (odd) coordinates are identical, differing by at most $1.1\times10^{-16}$, and
their width (even) coordinates sum to zero within $2.8\times10^{-17}$. **The maximum and minimum
entries differ in the even coordinate alone.**

A cut at the midpoint of the log-odds scale carries no even component at all: $\chi=\mathbb
1[\zeta<0]$ is a constant plus a purely odd function, and the basis is orthogonal to the constant by
construction, so its width loading is $1.2\times10^{-17}$ with the node on the cut half-weighted.
Left unweighted the grid reads $0.0194$, which is the node's own mass and not a property of the cut.
Moving the cut off-centre is what gives it a width loading, and both absolute entries have one.

### <a id="appf-8" name="appf-8"></a>8. The antonym relation

**What the entries predict.** At every $n$ of the ladder, $\chi_{\textit{some}}$ is the reflection
$s\mapsto1-s$ of $\ker\chi_{\textit{all}}$, node for node (block F.12 (a): largest difference
$0.0\times10^{0}$). Each minimum item's image set is its maximum antonym's with the positions reversed
(§2), so on one physical scale the minimum adjective's truth region is exactly the maximum adjective's
excluded region: the two regions are complementary, and every degree falls in exactly one. Read at the
five positions of R1, as the share of each cell the entry keeps, the truth values of a maximum
adjective and its minimum antonym sum to $1.000$ at every position and every $n$. Full and empty are
both maximum-standard, so for that pair the entries are contraries: the sum is $1.000$ at the two ends
and $0.000$ between (block F.12 (b)).

**Experiment 2.** Blocks F.12 and F.13 are the only places this codebase reads the truth-value judgements. Reading a
mean judgement as the truth value of the image's cell is this block's linking stipulation. Over the
image sets with both adjectives judged, 12 under shapes and 12 under artifacts, and in the maximum adjective's orientation, the sums at
positions 1 to 5 are $0.92$, $0.88$, $0.84$, $0.81$ and $1.00$ under shapes, and $0.96$, $0.76$, $0.63$, $0.56$ and $1.01$ under artifacts.
The sum is 1 at the shared endpoint and below 1 beneath it, where images are judged to be neither. The
shortfall is the minimum adjective's: at position 4 under artifacts the maximum adjective is judged true
at $0.10$ and the minimum at $0.46$. In full's orientation, the full–empty sums are $1.00$, $0.00$,
$0.00$, $0.18$ and $1.00$ under shapes, and $1.01$, $0.00$, $0.05$, $0.34$ and $0.99$ under artifacts.

**The maximum–minimum pairs do not match the prediction; the full–empty pairs are within $0.05$ of it
except at position 4.** This is reported. This appendix offers no account of it.

### <a id="appf-9" name="appf-9"></a>9. The antonym flip

**The flip.** Each minimum item's image set is its maximum antonym's with the positions reversed
(§2), so the minimum adjective's degree zero is the image at which its antonym is maximal. The
elicited priors are mirrored with it: over the 24 image sets that carry both adjectives, the minimum item's elicited prior is the maximum item's reversed (block F.13 (a): largest difference $0.000$). Full and
empty, both maximum-standard, reverse orientation without a change of class.

**Each class against its own judgements.** Block F.13 builds a literal listener for each item from
the data alone, $L_0^{\mathrm{emp}}$: the elicited prior times the item's mean Experiment 2
judgements, normalized over the five positions. Reading a mean judgement as a truth value is §8's
linking stipulation. No model enters the block. Against Experiment 3, $R^2$ is $0.995$ (shapes) and
$0.960$ (artifacts) in the maximum class, and $0.211$ and $0.261$ in the minimum class (block F.13
(b)). By adjective it is $0.934$ to $0.997$ for every maximum adjective, full ($0.987$) and empty
($0.997$) included, and $0.002$ to $0.571$ for every minimum adjective. In mean scale position, the
measured posterior lies above $L_0^{\mathrm{emp}}$ for every minimum adjective, by $+0.30$ (spotted)
to $+0.70$ (bent), and below it for every maximum adjective, by $0.03$ to $0.13$. By class, the
minimum class's posterior lies $+0.28$ above it under shapes and $+0.78$ under artifacts.

**Through the flip.** Built instead from the antonym's judgements, $1-\mathrm{TVJ}(6-k)$ at position
$k$, the minimum class's $L_0^{\mathrm{emp}}$ reaches $R^2=0.256$ under shapes and $0.062$ under
artifacts, against $0.211$ and $0.261$ from its own judgements. The maximum class's, built from its
minimum antonym's, reaches $0.997$ and $0.655$, against $0.996$ and $0.949$ (block F.13 (c), over
the 12 and 12 antonym pairs, which do not include full and empty).

**The departure goes with the minimum standard, not with the reversal: full and empty reverse
orientation and lie at $L_0^{\mathrm{emp}}$.** Every minimum adjective here has a maximum antonym on
the same images, so these data hold no minimum item without a flip. Each adjective has three to eight
items, Experiments 2 and 3 were run on separate samples of participants, and a mean judgement is itself pooled over
the participants' thresholds. This is reported. This appendix offers no account of it.

### <a id="appf-10" name="appf-10"></a>10. The base world prior varied

**The control.** Every block above runs on the prior elicited in Experiment 1. Block F.14 varies that
input once. It gives every item the same base world prior, mass $0.2$ at each of the five positions, pushed onto
the grid as the elicited prior is (§2), and repeats the comparison. Entries, partition, ladders and
read-outs are unchanged. Under this base world prior the items of a class differ only in their data, so each
class has one predicted profile, the same for both image types. The ground for this control is given
in the accompanying paper (§4.2.1).

**At the located fit.** With $n$ and $\Lambda$ as located on the elicited prior (block F.3), block
F.14 (a) gives $R^2$ under the uniform base world prior beside the elicited one. In the maximum class the full
network reaches $0.992$ against $0.993$, and the literal listener the same. In the minimum class the
full network reaches $0.417$ against $0.442$, the tempered control $0.359$ against $0.255$, and the
literal listener $0.180$ against $0.112$. By image type, the minimum class's full network reaches
$0.072$ under shapes and $0.823$ under artifacts, against $0.101$ and $0.870$.

**Located again.** Block F.14 (b) repeats the plane and the search of §3 under the uniform base world prior. The
maximum class reaches $0.992$ for both read-outs, with $n$ and $\Lambda$ flat over the searched range.
The minimum class's full network reaches $0.467$ at $n=8$ and $\Lambda=11.05$, with $\Lambda$ interior
and $n$ flat over the searched range, $4$ to $8$; its literal listener reaches $0.200$.

**Movement from the base world prior.** The uniform base world prior's mean scale position is $3.00$. At the located fit of
block F.3 the literal listener lies $+1.99$ above it in the maximum class and $+0.48$ in the minimum
class, and the full network $+1.98$ and $+1.55$ (block F.14 (c)). At every $n$ of the ladder the
literal listener lies $+1.98$ to $+1.99$ and $+0.47$ to $+0.51$ above it. The data lie $+1.93$
(shapes) and $+1.83$ (artifacts) above it in the maximum class, and $+0.58$ and $+1.42$ in the minimum
class.

This is reported. This appendix offers no account of it.

### <a id="appf-11" name="appf-11"></a>11. Individual responses

**What is read.** Every block above reads the item aggregate. Block F.15 reads Experiment 2 from the
authors' own file, one row per participant and image (data README). Each participant judged all five
images of an item, so each participant gives one response per item. In the adjective's own orientation
a response is an *interval* if it is true from some position $k$ up to position 5; $k$ is then its cut,
and $k=6$ if it is true of no image. The 48 participant–item cells whose participant id recurs are set
aside wherever a participant's five responses are read together, and kept in the mean judgements, which
reproduce the aggregate's to $4.5\times10^{-7}$. No model enters the block. The ground for reading
individual responses is given in the accompanying paper (§5.3.2).

**The form.** By block F.15 (a), $99.8\%$ of responses are intervals in the maximum class under both
image types, $91.2\%$ (shapes) and $95.9\%$ (artifacts) in the minimum class, and $98.1\%$ and $95.1\%$
in the relative class.

**One place or several.** For each item, block F.15 (b) takes the distribution of its cuts over
$k=1,\dots,6$ and its total-variation distance to the nearest unimodal distribution, one that rises to a
single mode and falls after it. The distance is calibrated by 2,000 draws of the item's size from that
unimodal distribution. At $p<0.05$ unimodality is rejected for 4 of the 12 minimum items under shapes
and 6 of the 12 under artifacts, and for none of the 32 maximum and 40 relative items. Pooled, the
minimum class's cuts lie at $k=2$ with share $0.85$ and at $k=5$ with share $0.12$ under shapes; under
artifacts $0.51$ lie at $k=2$, $0.14$ and $0.12$ at $k=3$ and $4$, and $0.22$ at $k=5$.

**The participants who mark only the top image.** Block F.15 (c) takes the participants who cut at
$k=5$ on at least half the minimum items they answered with an interval: 9 of 56 under shapes, 7 of
them on every such item, and 14 of 57 under artifacts, 8 of them on every such item. They give 30 of
the minimum class's 36 cuts at $k=5$ under shapes and 65 of 71 under artifacts. On relative items they
cut at $k=5$ in 82 of 82 responses (shapes) and 125 of 131 (artifacts); the other participants do so in
227 of 477 and 155 of 411.

**Without them.** By block F.15 (d), unimodality is rejected for no item of any class; one relative
item under artifacts keeps no response. The minimum class's cuts lie at $k=2$ with share $0.94$ under
shapes; under artifacts $0.65$ lie at $k=2$, $0.17$ at $k=3$, $0.13$ at $k=4$ and $0.02$ at $k=5$. The
block lists each minimum item's cuts beside its elicited prior's mean position.

**The antonym sums.** Block F.15 (e) recomputes §8's sums over the same image sets (block F.12 (c)).
Without the participants of (c), positions 1 to 4 sum to $0.98$, $0.97$, $0.96$ and $0.94$ under
shapes, against $0.92$, $0.88$, $0.84$ and $0.81$ with them, and to $0.99$, $0.97$, $0.87$ and $0.77$
under artifacts, against $0.96$, $0.76$, $0.63$ and $0.56$.

**The empirical literal listener.** Block F.15 (f) recomputes §9's $L_0^{\mathrm{emp}}$ (block F.13
(b)). Without the participants of (c), the minimum class's posterior lies $+0.26$ (shapes) and $+0.88$
(artifacts) above it, against $+0.28$ and $+0.78$ with them, and $R^2$ is $0.218$ and $0.145$, against
$0.211$ and $0.261$. In the maximum class the posterior lies $-0.07$ (shapes) and $-0.08$ (artifacts)
from it, against $-0.07$ and $-0.10$.

**Cut by cut.** Block F.15 (g) takes the pairs of (e) cut by cut. If a minimum adjective's truth region
were the complement of its maximum antonym's on the same images, as §8's relation has it, a maximum cut
at $k$ would be a minimum cut at $7-k$. Per image set the block takes the total-variation distance
between the minimum adjective's cuts and the maximum adjective's cuts so mapped, the share of each
adjective's cuts at its modal cut, and whether the two modal cuts differ. Without the participants of
(c) the mean distance is $0.06$ under shapes and $0.35$ under artifacts, against $0.14$ and $0.48$ with
them. The mean share at the modal cut is $0.94$ for the minimum adjectives against $1.00$ for the
maximum adjectives under shapes, and $0.79$ against $0.86$ under artifacts. The two modal cuts differ in
none of the 12 sets under shapes and in 3 of the 12 under artifacts. The block lists the five sets at a
distance of at least $0.40$, all under artifacts. What the comparison bears on is stated in the
accompanying paper (§5.1.3).

This is reported. This appendix offers no account of it.

### <a id="appf-12" name="appf-12"></a>12. Two elicitations of one prior: Degen et al. (2015)

**What is read.** Block F.16 reads the two smoothed elicited priors of Degen, Tessler and Goodman (2015) from the
authors' repository (Degen, 2019), at commit `827ba46`, when the report runs: the elicited prior of the give-a-number task, which their paper reports and fits, and the elicited prior of the four-step task, which only
the repository holds. The repository carries no licence, so the two files are not kept in this
codebase, and without a connection the block prints a notice and nothing else. Each elicited prior is a distribution over the sixteen counts, 0 to 15, for each of 90 items. No model enters the block. The
ground for the comparison is given in the accompanying paper (§4.1.1).

**The two elicited priors.** The expected count is $10.21$ on average under the give-a-number task and $10.07$ under the
four-step task; item by item the two expected counts differ by a median of $0.91$ and by at most
$3.94$, of 15. The probability of the all-state, 15 of 15, has a median of $0.352$ under the
give-a-number task and $0.189$ under the four-step task, with largest values $0.828$ and $0.943$, and
exceeds one half in 35 items under the first task and in 16 under the second.

This is reported. This appendix offers no account of it.

<a id="codef" name="codef"></a>

**Code.** [`src/pcsr/reports/appf_xiang.py`](../src/pcsr/reports/appf_xiang.py) prints what this unit quotes, to [`results/appf_xiang.txt`](../results/appf_xiang.txt).
