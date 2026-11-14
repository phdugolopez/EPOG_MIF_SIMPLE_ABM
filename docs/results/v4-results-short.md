---
title: "ABM version 4: results and sensitivity analysis"
subtitle: "Short report, sized for sections 5 and 6 of the final report, 10 November 2026"
lang: en
---

**What this is.** A draft of sections 5 (Results, 3 pages) and 6 (Sensitivity analysis, 0.75
page) of the 10-page report, as its outline in `final-model-proposal.md` sizes them. The
evidence behind every sentence is in `v4-results-full.md`.

- **Size.** In the layout of the PDF beside this file (A4, 11 pt, margins of 2.5 cm) section
  5 takes three pages and section 6 0.75 page, with their five figures and one table.
- **Exhibits.** Figures 2, 4, 5 and 6 are the group's, from `outputs/figures/`. Figure 3 is
  redrawn for this report (`docs/results/scripts/figures.py`): it carries the two results
  that changed. Table 3 is cut down to the checks that matter.
- **Complementary runs.** Numbers on 2,000, 1,000 or 500 seeds, at 400 periods, on nine
  levels of β, one parameter at a time, and those read at the orders come from runs made
  for this analysis, outside the registered plan. The report should say so, or the group
  should register them.
- **What changed against the plan's reads.** The advantage is an inverted U in the bias
  (H2); at λ = 1 selection is slower, not absent, and the hurdle falls at the orders (H5);
  the profit-rate label misses the rate it expected but not the rate of its rival (H6).

\newpage

## 5. Results

### 5.1 The null and the headline

Without technical change the industry behaves as real competition (concurrence réelle)
requires under the default price rule (experiment E0). In 50 and 49 seeds of 50 the price
gravitates around the price of production, which it crosses 24 times a run, new plants earn
the general rate (0.159 against 0.16) and 0.3 % of demand is lost. With technical change
the same industry is turbulent (figure 2): capacity swings between 0.3 and 1.5 times demand
and 7 % of demand is lost.

![Figure 2. A run at the defaults, and the same industry without technical change.](img/fig2_typical_run.png){width=56%}

In the mixed population the unit-cost label wins 0.92 of seeds (95 % interval 0.91–0.94,
2,000 seeds), against 0.50 and 0.50 in the two controls, in which both labels follow one
rule. It gains 0.22 of the market through the price and ends with 0.85 of capacity. The
result depends on who may cut prices: 0.92 when only a cost leader cuts, 0.76 when any firm
with idle capacity cuts, and 0.23 when every firm undercuts, since prices are then equal and
move no market share. H1 and H4 are met. H1′, that the profit-rate rule cannot lose
systematically, is rejected under price-cutting.

### 5.2 The bias of technical change

The advantage requires techniques on which the two rules disagree. When designs save
operating cost at no capital cost (β = 0) both rules keep every design and the contest is at
drift (0.51). The share won rises to 0.92 for β between 1 and 2, then falls to 0.77 at
β = 6 (figure 3, left): H2 holds up to a moderate bias only. Two channels give this shape.
The gain through the price grows with the bias throughout, from 0.11 to 0.24 of the market.
The gain through accumulation peaks at β = 1 and then falls, because the unit-cost label
keeps designs that cost ever more capital: at β = 6 its realised rate is 1.7 points below
its rival's. A neutral innovation set, on which the rules disagree for a third of the
orders, still gives 0.66 (0.63–0.68).

![Figure 3. Share of seeds won by the unit-cost label against the bias β (left) and against the weight λ of the price of production (centre); hurdle of the profit-rate label (right). Default price rule; the grey band is the range of the controls.](img/fig3_short_en.png){width=100%}

### 5.3 The mechanism: the evaluation price

When the profit-rate rule judges techniques at the price of production instead of the
firm's own price (λ = 1), the advantage of the unit-cost label shrinks to 0.55 (0.52–0.58,
within drift) after 200 periods and to 0.72 after 400: selection slows without stopping
(figure 3, centre). The mean hurdle of the profit-rate label does not explain it, since it
rises from 0.170 to 0.183. The hurdle at which the label orders its plants does (figure 3,
right): 0.25 at λ = 0, 0.18 at λ = 1. Judging at its own price, the label places 47 % of its
orders when the price is above the price of production, at a hurdle of 0.39. The plants it
then buys cost 15 % more per unit than the cheapest technique; they were expected to earn
0.34 and realise 0.13. Judging at the price of production, it buys in every phase plants
that are 2 % dearer in unit cost and 13 % cheaper in capital. H5 is met in its outcome and,
at the orders, in its mechanism.

H6 has two answers. The profit-rate label does not realise the rate it maximises: 0.152 on
plants expected to earn 0.215. Yet it realises slightly more than the unit-cost label, 0.151
against 0.149, against Shaikh's claim that the lowest cost has the highest sustainable rate
(2016, Table 7.3). The sign turns where price wars are harsher.

### 5.4 Conditions and channels

Figure 4 maps the 48 cells of E4. The price rule comes first and the investment rule
second. Averaged over its cells, the share won less the controls' mean is +0.22 under
cost-edge cutting, −0.11 under systematic cutting and −0.18 under universal undercutting;
it is +0.06 with retained earnings and −0.11 with the accelerator. The unit-cost rule wins
where a cost leader cuts and firms grow out of profits (0.77 to 0.96 in seven cells of
eight). Under the accelerator its share falls to 0.60 (0.57–0.64, 1,000 seeds). At
r̄ = 0.10, 17 cells of 24 are within drift, but technical change is then slower, so the two
rates are not compared on equal terms. The decomposition (figure 5) shows the two channels:
the unit-cost label gains through the price in every cell under cost-edge cutting, and
loses through accumulation wherever it loses.

![Figure 4. Share of seeds won by the unit-cost label in the 48 cells of E4.](img/fig4_heatmaps.png){width=88%}

![Figure 5. Change in the share of the unit-cost label, by channel (Marx-biased cells, r̄ = 0.16).](img/fig5_decomposition.png){width=88%}

### 5.5 Where the profit-rate rule wins

H3 is met. The profit-rate label wins beyond drift under universal undercutting (the
unit-cost label takes 0.21 to 0.23 of seeds with retained earnings at r̄ = 0.16) and under
systematic cutting with the accelerator (0.11 and 0.12), where the unit-cost label loses
0.17 to 0.30 of capacity through accumulation. Over E4 the profit-rate label wins 21 cells
at the 1 % level and the unit-cost label 11. Invasion (E6) confirms both sides. Under
cost-edge cutting one unit-cost firm among nine profit-rate firms triples its share (0.33
against 0.10 in the control) and one profit-rate firm among nine unit-cost firms is driven
out in 96 % of seeds. Under universal undercutting it is the profit-rate firm that grows,
from 0.10 to 0.17.

## 6. Sensitivity analysis

A Morris screening of twelve parameters ranks what the headline depends on (figure 6). The
selection intensity χ, the payout ratio and the price cut come first (μ* of 0.42, 0.37 and
0.35 on the share won less the controls' mean); the bias of technical change comes sixth.
Each of these effects has a σ as large as its μ*: the parameters interact. Over the grid the
unit-cost label wins beyond drift in 62 points and the profit-rate label in 15, all with a
payout above the default and most with long-lived plants and a strong bias.

![Figure 6. Morris screening (130 points, 100 seeds): μ* with its 95 % interval, and σ.](img/fig6_morris.png){width=90%}

Moving one parameter at a time around the default (300 seeds), the headline holds for every
price cut (0.85 to 0.92), every entry speed (0.92 to 0.93) and a selection intensity of 1 or
less. It falls to drift at χ = 4, where half of demand is lost, and at a payout of 0.75
(0.53), where firms cannot finance their plants. Of the discrete checks (table 3), two set
the size of the result, the diffusion of designs and the depreciation reserve; six others
leave it between 0.90 and 0.98.

| Table 3. Check, at the default rule | Share won (base 0.92) | E0, seeds of 50 |
| --- | --- | --- |
| No overtime | 0.77 | 26 and 27 |
| Entrant at the lowest price | 0.93 | 0 and 0 |
| Private designs (1,000 seeds) | 0.63 | – |
| Reserve always or never released | 0.80; (0.39) | 0 and 0; 50 and 33 |
| General rate of 0.10; 400 periods | 0.80; 0.97 | 50 and 50; – |
