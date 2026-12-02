# F1 prose review: what the rebuilt item file changes in the text

Task (e) of item 8, `agent/2026-12-01-draft2-and-figures.md`. Written 2026-12-02 against the executed
outputs of commit `3ca9fdf` (Code Cell F of `main.ipynb`). **Applied 2026-12-02 as proposed** (the user: "Accept all, do A5"): `57bfc66` (Appendix F, A5), `b3c55b8` (draft 2). Part A
needs the user's ruling; Part B is number-for-number substitution, applied only on the user's word.

Sites: `thesis_outline/draft2.md` by line; Appendix F by line of `main.ipynb` cell 22's source
("nbax F, l. N").

---

## A. Rulings needed

**A1. The sign flip (agent.md §5.4).** Minimum class, artefacts, full network's mean scale position
minus the data's: **+0.03 → −0.02** (4.45 vs 4.42 → 4.40 vs 4.42).

- draft2 l. 953 (§6.1): "places the mean scale position only 0.03 above the data."
  Proposed: "places the mean scale position within 0.02 of the data" (direction-neutral), or
  "only 0.02 below the data".
- nbax F l. 219–221 (§5): "the full network overshoots them under shapes and meets them under
  artifacts" (+3.03 vs +2.39; +2.09 vs +2.11). Proposed: keep "meets them under artifacts".
- draft2 l. 637–639 (§4.2.3): "the minimum class's movement under artefacts is closely reproduced by
  the full network, +2.14 against +2.11" → "+2.09 against +2.11". Proposed: keep "closely reproduced".

**A2. A claim that is now false.** Scoring Eq. (24)'s limit instead of the settled field changed no
R² at three decimals; it now changes one: minimum class, artefacts, **0.870 settled, 0.871 at the
limit** (block F.10 (c)).

- draft2 l. 669 (§4.2.5): "Substituting the limit changes no condition's $R^2$ at three decimal places"
- draft2 l. 744 (§5.1.3): "replacing the settled fields by this limit preserves the reported scores to
  three decimal places (§4.2.5)"
- nbax F l. 253 (§6): "changes no condition's $R^2$ in the third decimal"

Proposed: "changes no condition's $R^2$ by more than 0.001" at all three, and in §5.1.3 "preserves the
reported scores to within 0.001". The argument these sentences support (the limit removes dependence
on $\mu_u$) is unaffected.

**A3. "About one quarter."** Full network's shape-minus-artefact difference against the data's:
−0.20 of −0.83 → **−0.18 of −0.84**, a ratio of 0.21.

- draft2 l. 645 (§4.2.4): "is about one quarter of the observed −0.83" → "is about one fifth of the
  observed −0.84".
- nbax F l. 208–209 (§5): "the right sign and about a quarter of the magnitude" → "about a fifth".

**A4. The sentences about the missing image set.** All 56 modelled items are now scored.

- draft2 l. 582 (§4.2.1): "One image set, `curved_greenline`, received no Experiment 3 response for
  either adjective. Excluding these two items from scoring leaves 155 item-by-position rows in the
  maximum class and 115 in the minimum class (nbax F §3)."
  Proposed: "All 56 items are scored, giving 160 item-by-position rows in the maximum class and 120 in
  the minimum class (nbax F §3)." No mention of the old join, since the text is reader-facing (agent.md §5.5).
- nbax F l. 145–148 (§3): the bold paragraph "**One image set drew no Experiment 3 response at all** …
  This leaves 155 rows … and 115 …". Proposed: replace with "All 56 modelled items are scored: 160 rows
  in the maximum class and 120 in the minimum class, and Code Cell F prints both counts."
- nbax F l. 294: "11 under shapes and 12 under artifacts (`curved_greenline` has none)" → "12 under
  shapes and 12 under artifacts".

**A5. Code Cell F's printed line when no item is missing.** It now prints "0 modelled item(s) drew no
Experiment 3 response at all and are scored nowhere below: image set(s) " with an empty list. Proposed:
print that line only when the count is non-zero. This is a code-cell edit (high-risk, agent.md §4.1):
checkpoint, re-execute, and confirm no other output changes. Or leave it as it is.

**A6. Where the minimum class's $n=4$ row peaks on the grid.** nbax F l. 174: "In the plane the row $n=4$
reaches $0.446$ at $\Lambda=32$" → the row's grid maximum is now **0.429 at $\Lambda=16$** (0.427 at
32). Proposed: "reaches $0.429$ at $\Lambda=16$". (The located fit, 0.442 at $\Lambda=21.55$, lies between.)

**A7. "Close to the control under shapes."** draft2 l. 953 (§6.1): "the data move upwards only under
artefacts and lie close to the control under shapes (§4.2.5)". Data minus tempered control, shapes:
−0.08 → **−0.11**. Proposed: keep the wording.

---

## B. Number-only substitutions

### draft2.md

| line (§) | now | becomes |
|---|---|---|
| 584 (4.2.1) | uniform-prior control: "0.429 compared with 0.456" | 0.417 compared with 0.442 |
| 603 (4.2.2) | "$n=16$, $\Lambda=7.22$" | $\Lambda=7.19$ |
| 603 | "0.456 for the minimum class at $n=4$, $\Lambda=23.11$" | 0.442 … $\Lambda=21.55$ |
| 603 | literal listener "0.993 at $n=128$, $\Lambda=7.75$, and 0.119 at $n=9$" | 0.993 at $n=126$, $\Lambda=7.75$, and 0.124 at $n=9$ |
| 606 | "$\Lambda$ band from 21.72 to 26.91" | 19.03 to 23.57 |
| 617 (table) | Minimum: 0.108, 0.253, 0.456 | 0.112, 0.255, 0.442 |
| 618 (table) | Both classes pooled: 0.769, 0.831, 0.859 | 0.771, 0.834, 0.860 |
| 620 | "tempering increases $R^2$ by 0.146 and utility adds 0.203" | 0.143 and 0.187 |
| 620 | "Pooling the classes yields 0.859" | 0.860 |
| 620 | half-width: "0.418, 0.456, 0.456, 0.459 and 0.460" | 0.403, 0.442, 0.443, 0.447 and 0.449 |
| 624 (4.2.3) | "0.960 of responses for shapes" | 0.962 |
| 624 | "only 0.019 and 0.015 at the bottom image" | 0.017 and 0.015 |
| 630 | "+0.67 for maximum-standard shapes" | +0.64 |
| 634 (table) | Maximum, shapes: +0.67, +0.67, +0.60 | +0.64, +0.64, +0.57 |
| 636 (table) | Minimum, shapes: +2.24, +3.05, +2.40 | +2.24, +3.03, +2.39 |
| 637 (table) | Minimum, artefacts: +1.05, +2.14, +2.11 | +1.05, +2.09, +2.11 (see A1) |
| 639 | "+2.14 against +2.11" | +2.09 against +2.11 (A1) |
| 639 | "−0.20, is smaller than the observed −0.83" | −0.18 … −0.84 |
| 643 (4.2.4) | "0.456 for the full network and 0.119 for the literal listener" | 0.442 and 0.124 |
| 643 | "0.094 for shapes and 0.879 for artefacts" | 0.101 and 0.870 |
| 645 | "−0.20 … −0.83"; "literal listener instead predicts +0.08" | −0.18 … −0.84 (A3); +0.07 |
| 649 (table) | Elicited prior: +3.13, +1.21 | +3.16, +1.21 |
| 650 (table) | Data: +1.33, +0.41 | +1.35, +0.41 |
| 652 (table) | Full network: +0.75, +0.50 | +0.78, +0.55 |
| 654 | "+2.24 against +2.40 for shapes"; "to +3.05" | +2.24 against +2.39; to +3.03 |
| 667 (4.2.5) | "all 54 scored items" | all 56 scored items |
| 671 | utility "+0.58 for shapes and +0.83 for artefacts" | +0.53 and +0.78 |
| 671 | data from the control "−0.08 and +0.80" | −0.11 and +0.80 |
| 671 | tempering "+0.23 and +0.25" | +0.26 and +0.25 |
| 677 (4.2.6) | "sums are 1.01 at the shared endpoint" | 1.00 for shapes and 1.01 for artefacts |
| 677 | shapes, positions 1–4: "0.93, 0.87, 0.84 and 0.80" | 0.92, 0.88, 0.84 and 0.81 |
| 679 | without the 23, shapes: "0.98, 0.97, 0.95 and 0.93" | 0.98, 0.97, 0.96 and 0.94 |
| 681 | TVD with all participants "0.15 and 0.48" | 0.14 and 0.48 |
| 681 | "none of 11 shape sets" | none of 12 shape sets |
| 697 | minimum $L_0^{\mathrm{emp}}$ "0.196 and 0.261" | 0.211 and 0.261 |
| 697 | "maximum-class fits range from 0.92 to 1.00" | 0.93 to 1.00 (*straight* 0.923 → 0.934) |
| 699 | pooled departures "+0.30 for shapes and +0.78" | +0.28 and +0.78 |
| 699 | through the antonym "0.244 for shapes and 0.062 … compared with 0.196 and 0.261" | 0.256 and 0.062 … 0.211 and 0.261 |
| 699 | without the 23: "+0.28 … for shapes and +0.88" | +0.26 and +0.88 |
| 849 (5.2.5) | "covers 11 shape and 12 artefact image sets" | 12 shape and 12 artefact |
| 887 (5.3.1) | "$\Lambda=23.11$ and $R^2=0.456$" | $\Lambda=21.55$ and $R^2=0.442$ |
| 953 (6.1) | "$R^2=0.879$"; "0.03 above" | 0.870; see A1 |
| 953 | "the score is 0.094 and the mean is 0.65 too high" | 0.101; 0.64 |
| 955 | "+0.30 against +0.78" | +0.28 against +0.78 |
| 955 | "falls from 0.094 to 0.069"; "from 4.25 to 4.58, further above the observed 3.59" | 0.101 to 0.072; 4.22 to 4.55; 3.58 |
| 1047 | "The minimum class's full-network fit reaches 0.456" | 0.442 |

### Appendix F (`main.ipynb` cell 22)

| line (§) | now | becomes |
|---|---|---|
| 152–153 (§3) | "$0.418$ at $Z=5$, $0.456$ at $Z=6$ and $7$, and $0.459$ and $0.460$ at $Z=8$ and $10$" | "$0.403$ at $Z=5$, $0.442$ and $0.443$ at $Z=6$ and $7$, and $0.447$ and $0.449$ at $Z=8$ and $10$" |
| 161–162 (§4) | $0.960$; $0.019$ | $0.962$; $0.017$ |
| 165 | $\Lambda=7.22$; literal listener at $n=128$ | $\Lambda=7.19$; $n=126$ |
| 169 | "at $n=128$ it reads $0.829$ at $\Lambda=8$ and $0.276$ at $\Lambda=4$" | $0.832$; $0.263$ |
| 173–174 | $R^2=0.456$, $\Lambda=23.11$, band $21.72$ to $26.91$ | $0.442$, $21.55$, $19.03$ to $23.57$ |
| 174 | row $n=4$ "reaches $0.446$ at $\Lambda=32$" | see A6 |
| 175 | row $n=128$ "$0.342$ at $\Lambda=1024$" (still rising) | $0.329$ (still rising) |
| 178–179 | $0.108$, $0.253$, $0.456$; tempering $0.146$, utility $0.203$ | $0.112$, $0.255$, $0.442$; $0.143$, $0.187$ |
| 181 | pooled $0.859$, $0.831$, $0.769$ | $0.860$, $0.834$, $0.771$ |
| 184–186 | literal $+0.67$, $+1.45$, $+2.24$, $+1.05$; full $+0.67$, $+1.43$, $+3.05$, $+2.14$; data $+0.60$, $+1.32$, $+2.40$, $+2.11$ | literal $+0.64$, $+1.45$, $+2.24$, $+1.05$; full $+0.64$, $+1.43$, $+3.03$, $+2.09$; data $+0.57$, $+1.32$, $+2.39$, $+2.11$ |
| 187 | "stays at $+0.67$" (ranges $+1.41$–$+1.45$, $+2.24$–$+2.26$, $+1.04$–$+1.07$ unchanged) | $+0.64$ |
| 192–193 | $-0.83$; $-0.20$ (maximum class $+0.09$, $+0.03$, $+0.05$ unchanged) | $-0.84$; $-0.18$ |
| 200–201 (§5) | $0.456$; $0.119$ | $0.442$; $0.124$ |
| 203 | "$0.104$ to $0.112$ at every $n$ for every $\Lambda\ge8$" | $0.109$ to $0.117$ |
| 204 | $0.094$; $0.879$ | $0.101$; $0.870$ |
| 208–209 | $-0.83$; $-0.20$; $+0.08$ | $-0.84$; $-0.18$ (A3); $+0.07$ |
| 212–214 | data $+1.33$; full $+0.75$, $+0.50$; priors $+3.13$ | $+1.35$; $+0.78$, $+0.55$; $+3.16$ |
| 217–219 | $+2.40$; $+3.05$; $+2.14$ | $+2.39$; $+3.03$; $+2.09$ (A1) |
| 240 (§6) | "all 54 scored items" | all 56 scored items |
| 243–246 | medians $-144.8$, $-168.7$, $+20.9$, $+23.8$; largest $967.7$ | $-129.6$, $-147.3$, $+20.8$, $+23.7$; $845.9$ |
| 251 | within $1.7\times10^{-2}$ (shapes) and $1.0\times10^{-2}$ (artifacts) | $1.8\times10^{-2}$ and $1.2\times10^{-2}$ |
| 253 | "in the third decimal" | see A2 |
| 258–260 | utility $+0.58$, $+0.83$; data $-0.08$, $+0.80$; tempering $+0.23$, $+0.25$ | $+0.53$, $+0.78$; $-0.11$, $+0.80$; $+0.26$, $+0.25$ |
| 294–296 (§8) | 11 shape sets; shapes $0.93$, $0.87$, $0.84$, $0.80$, $1.01$ | 12 (A4); $0.92$, $0.88$, $0.84$, $0.81$, $1.00$ |
| 316 (§9) | $0.196$ | $0.211$ |
| 317 | "$0.923$ to $0.997$ for every maximum adjective" | $0.934$ to $0.997$ |
| 321 | "$+0.30$ above it under shapes" | $+0.28$ |
| 324–325 | through the flip $0.244$; own $0.196$ | $0.256$; $0.211$ |
| 326–327 | maximum class "reaches $0.996$ and $0.655$, against $0.996$ and $0.949$"; "the 11 and 12 antonym pairs" | $0.997$ and $0.655$, against $0.996$ and $0.949$; the 12 and 12 pairs |
| 347–349 (§10) | uniform: $0.429$ vs $0.456$; $0.362$ vs $0.253$; $0.173$ vs $0.108$; $0.069$, $0.824$ vs $0.094$, $0.879$ | $0.417$ vs $0.442$; $0.359$ vs $0.255$; $0.180$ vs $0.112$; $0.072$, $0.823$ vs $0.101$, $0.870$ |
| 353–354 | "$0.478$ at $n=8$ and $\Lambda=11.80$" ($\Lambda$ interior, $n$ flat 4 to 8); literal $0.192$ | $0.467$ at $n=8$ and $\Lambda=11.05$ (still interior, flat 4 to 8); $0.200$ |
| 358 | full network $+1.98$ and $+1.58$ | $+1.98$ and $+1.55$ |
| 359–360 | data $+1.92$ (shapes); minimum $+0.59$ and $+1.42$ | $+1.93$; $+0.58$ and $+1.42$ |
| 401–402 (§11) | without, shapes $0.98$, $0.97$, $0.95$, $0.93$; with them $0.93$, $0.87$, $0.84$, $0.80$ | $0.98$, $0.97$, $0.96$, $0.94$; $0.92$, $0.88$, $0.84$, $0.81$ |
| 406–409 | without: $+0.28$ (shapes); with: $+0.30$; $R^2$ $0.204$ vs $0.196$; maximum $-0.08$ both, against $-0.08$ and $-0.10$ | $+0.26$; $+0.28$; $0.218$ vs $0.211$; $-0.07$ and $-0.08$, against $-0.07$ and $-0.10$ |
| 416 | with them "$0.15$ and $0.48$" | $0.14$ and $0.48$ |
| 419 | "none of the 11 sets under shapes" | none of the 12 sets |

---

## C. Checked and unchanged

Every peak position (data 3 / 5, literal listener 3 / 3, full network 5 / 5); the H2 ranges +1.41 to
+1.45, +2.24 to +2.26 and +1.04 to +1.07; the maximum class's R² (0.993 / 0.990 / 0.993, and 0.992 for
Λ ≥ 16 everywhere), its score bands, and "no upper bound"; the literal listener's minimum-class fit at
n = 9 with Λ flat over 32–128; the gain sign counts (7 / 9, all minimum negative, all maximum-shape
positive); the 1.9×10⁻¹² cancellation; the antonym sums under artefacts, the full–empty sums, and the
0.10 / 0.46 position-4 judgements; every F.15 count (91–100 per cent interval form, 4 + 6 unimodality
rejections, the 23 participants, 9 of 56 and 14 of 57, and the shares 0.85, 0.65, 0.94, 0.79, 0.86); the
per-adjective ranges 0.002–0.571, +0.30 (spotted) to +0.70 (bent), and 0.03–0.13; the uniform-prior
literal listener ranges and the uniform prior's 3.00; the elicited-prior masses 0.923 and 0.461. The
maximum class's uniform-prior score stays 0.992 against 0.993.

## D. Outside this review

`thesis_outline/integrated_outline.md` still quotes some of the old values (the maintained outline, not
the draft); `agent/decisions.md` and `agent/history.md` quote them as dated evidence and stay as they are.
