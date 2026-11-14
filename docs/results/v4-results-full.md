---
title: "ABM version 4: analysis of the experiments"
subtitle: "Full report, 10 November 2026"
lang: en
---

Analysis of the runs of branch `v4-experiments`, made on 10 November 2026 for the group
(Jake, Pierre-Loup, Vincent, Ugo). It reads every experiment of the plan (E0 to E6, the
reserve, the robustness checks, the Morris screening) against the hypotheses H1 to H6 of
`docs/design/v4-final-model.md`, and adds complementary runs where a verdict was not settled.
The short version, sized for sections 5 and 6 of the final report, is `v4-results-short.md`.

Nothing in the model, the specification or the register was changed. The complementary runs
are outside the registered plan: the group decides which ones it keeps.

## At a glance

- **The numbers of the plan stand.** Every table of sections 15 to 18 of `v4-plan.md` was
  recomputed from the 150,900 runs. One count is off: at r̄ = 0.10, 17 cells of E4 are
  within drift, not 15.
- **The headline is firm.** At the defaults the unit-cost label wins 0.92 of seeds
  (0.91–0.94 on 2,000 seeds), against 0.50 and 0.50 in the two controls.
- **H1 and H4 are met, H1′ is infirmed under the cutting rules.** The unit-cost rule wins
  where a cost leader cuts alone (0.92), less where every firm with idle capacity cuts
  (0.76), and loses where every firm undercuts (0.23).
- **H2 is met in part: the advantage has an inverted-U shape in the bias.** It rises from
  drift at β = 0 to about 0.92 for β between 1 and 2, then falls to 0.77 at β = 6. The price
  channel keeps growing; accumulation turns against the unit-cost label.
- **H3 is met, and wider than the plan read it.** The profit-rate rule wins under universal
  undercutting, under systematic cutting with the accelerator, and in 15 of the 130 points
  of the Morris screening. High payout, long plant lives and no overtime are its ground.
- **H5: the outcome is weaker than read, and the mechanism is found.** At λ = 1 the
  unit-cost label wins 0.55 on 1,000 seeds (within drift) and 0.72 at 400 periods (beyond
  drift): selection slows, it does not stop. The hurdle does fall, once it is weighted by
  the plants ordered: 0.25 at λ = 0, 0.18 at λ = 1.
- **H6 depends on what it is compared with.** The profit-rate label realises 0.152 on plants
  it expected to earn 0.215: it does not realise the rate it maximises. But it realises
  0.3 point more than the unit-cost label, not less.
- **The drift criterion is conservative.** Of the 45 cells of the plan read as within
  drift, 17 differ from their controls at the 1 % level. On 1,000 seeds three verdicts
  change: the neutral set, private designs and λ = 0.75 are beyond drift.
- **Sensitivity.** Around the default the headline holds for every price cut, entry speed
  and plant life up to 10 tried. It falls to drift at χ = 4, where half of demand is lost,
  and at a payout of 0.75.
- **Not settled.** Why the advantage has the size it has at λ = 1; what private designs
  change; whether E0 can be met by a calmer industry.

## What was analysed, and how

| Source | Runs | What it is |
| --- | --- | --- |
| The plan: E0, E0r, reruns, homogeneous start, E1 to E4, E6, reserve, robustness, fixed menu, Morris | 150,900 | `outputs/<name>/runs.csv`, made by the group on commits `d58d9c0` to `9ae5c26` |
| Complementary blocks, through the harness | 47,900 | `outputs/complementary/<block>/`, made for this analysis |
| Traced runs: every order and every entry | 2,600 | `outputs/complementary/trace/`, 13 cells of 200 seeds |

- **Recomputation.** Every share, interval and mean below comes from the run tables, by
  `docs/results/scripts/tables.py`, not from `cells.csv` or from the plan. No run of the
  plan failed; 5 seeds are undecided (4 in the reruns, 1 in the screening).
- **The measures are those of the proposal.** A seed is won by the unit-cost label when it
  holds more than half of capacity at the last period. The share won has a 95 % Wilson
  interval. It is *beyond drift* when that interval is disjoint from those of the two
  controls, in which both labels follow one rule.
- **One statistic is added.** `z` compares the share won with the pooled share of the two
  controls (two proportions, unpooled variances). It is reported beside the verdict, and
  |z| > 2.58 is read as a difference at the 1 % level.
- **Ties are left out of every share.** Under universal undercutting 6 to 10 % of seeds end
  in an exact tie, and 166 of 500 when the reserve is always released under that rule.
- **The complementary runs use the model as it is.** They change parameters and options of
  `parameters.py` only, through `experiments.harness`. The model code of the working tree
  gave the stored runs again, to 12 decimals, on 24 runs of E1.
- **The traces read, they do not decide.** `trace_orders.py` steps the model as the run
  viewer does and reads the firms between two steps.

| Block | Cells | Seeds | Why |
| --- | --- | --- | --- |
| `defaults` | The default cell | 2,000 | The headline, and whether the controls are centred |
| `lambda` | λ = 0.75 and 1, default rule | 1,000 | E3 read them within drift on 200 seeds |
| `drift` | Neutral set; private designs; accelerator | 1,000 | Three cells at the edge of drift |
| `bias` | β = 0, 0.25, 0.5, 1, 2, 3, 4, 6 | 500 | The shape of H2 |
| `horizon` | 400 periods, at λ = 0 and 1 | 500 | Is 200 periods long enough? |
| `oat` | χ, payout, price cut, entry speed, plant life, one at a time | 300 | Sensitivity around the default |
| `gate` | E0 at an entry speed of 1 and 2 | 50 | Can a calmer industry meet E0? |

**The controls are centred.** On 2,000 seeds at the defaults the two controls give 0.497 and
0.504. The first 500 seeds, those of E1, gave 0.462 and 0.457: seed luck, which every cell
of the plan shares because all cells reuse the same seeds. Over the 542 control groups of the
plan (93,045 decided runs) the pooled share is 0.494 and 6.3 % of groups lie outside the
95 % band, where 5 % are expected. The groups are not independent, so this is a calibration,
not a test.

## E0 and E0r: the gate

E0 runs single-rule populations without technical change, 50 seeds, and reads periods 20 to
199. Each cell gives the all-unit-cost and the all-profit-rate population.

| Price rule | Seeds of 50 that pass | Capacity over demand, mean (range within a run) | Price over the price of production | Crossings | Rate of new plants | Demand lost |
| --- | --- | --- | --- | --- | --- | --- |
| Cost-edge (default) | 50 / 49 | 1.08 (0.70–1.39) / 1.09 (0.70–1.43) | 0.99 / 0.99 | 24.5 / 23.5 | 0.159 / 0.158 | 0.003 / 0.003 |
| Normal-price | 50 / 50 | 1.07 (0.71–1.34) / 1.07 (0.70–1.35) | 0.98 / 0.99 | 25.8 / 26.6 | 0.158 / 0.158 | 0.003 / 0.003 |
| Systematic | 0 / 0 | 0.91 (0.10–2.13) / 0.90 (0.15–2.00) | 1.11 / 1.05 | 21.4 / 24.2 | 0.245 / 0.213 | 0.160 / 0.130 |
| Universal undercutting | 46 / 43 | 0.93 (0.33–1.30) / 0.92 (0.29–1.31) | 0.95 / 0.96 | 21.7 / 23.1 | 0.151 / 0.152 | 0.067 / 0.077 |

- **The gate is open.** At the default rule E0 holds: the price gravitates around the price
  of production (prix de production), crossing it 24 times a run, new plants earn the
  general rate (0.159 against 0.16) and 0.3 % of demand is lost.
- **Two rules do not give a working industry.** Systematic cutting fails in every seed (13
  to 16 % of demand lost). Universal undercutting is short of the threshold (46 and 43
  seeds, where 45 are needed in both).
- **E0 tests gravitation, not the industry of the experiments.** With draws, no seed of
  500 passes at the default, in either control or in the mixed population.

| With draws, default rule, 500 seeds, periods 20 to 199 | Mixed | All unit-cost | All profit-rate |
| --- | --- | --- | --- |
| Periods in which a firm posting the lowest price has the lowest unit cost | 0.65 | 0.68 | 0.73 |
| Price over the price of production | 0.98 | 0.99 | 0.99 |
| Capacity over demand, mean (range within a run) | 0.93 (0.29–1.49) | 0.93 (0.32–1.40) | 0.95 (0.33–1.54) |
| Demand lost | 0.076 | 0.077 | 0.066 |
| Highest price over the price of production | 1.89 | 1.85 | 1.77 |

- **The line that fails is the price leader**: with draws the firm that posts the lowest
  price is the cost leader in two periods of three. The plan found that it is otherwise an
  entrant in three cases of five (30 runs of the viewer; not recomputed here).
- **The industry of the experiments is turbulent.** In an average run capacity falls to
  0.29 of demand and the price reaches 1.9 times the price of production (figure 1).

![Figure 1. A run at the defaults (seed 0), and the same industry without technical change. Figure of the group, `figures/fig2_typical_run.py`.](img/fig2_typical_run.png){width=78%}

**E0r: another general rate, on the scaled menu.**

| r̄ | Seeds of 50 that pass E0 | Share won, with draws | Controls | Demand lost, mixed | Designs kept, unit-cost / profit-rate label |
| --- | --- | --- | --- | --- | --- |
| 0.16 | 50 / 49 | 0.92 (0.90–0.94) | 0.46 and 0.46 | 0.069 | 0.41 / 0.31 |
| 0.10 | 50 / 50 | 0.80 (0.76–0.83) | 0.49 and 0.53 | 0.084 | 0.29 / 0.20 |
| 0.05 | 48 / 50 | 0.59 (0.55–0.63), within drift | 0.53 and 0.49 | 0.285 | 0.06 / 0.04 |

- **0.10 keeps the headline; 0.05 does not give a working industry with draws.** At 0.05 the
  mixed population loses 28 % of demand. Its share won is within drift by the criterion and
  8 points above the controls (z = 2.9).
- **The rates are not compared on the same technical change.** With β kept at 1.5 the
  unit-cost label keeps 41 % of its designs at 0.16, 29 % at 0.10 and 6 % at 0.05. The fall
  of the headline with r̄ cannot be told from the slowing of technical change.
- **The fixed menu gives the same at 0.10**: 0.83 (0.80–0.86), and E0 in 50 and 49 seeds.

## E1: which rule wins, by price rule (H1, H1′, H4)

Mixed population at the defaults, 500 seeds (2,000 for the second row).

| Price rule | Share won | Controls | Final capacity share | Change in sales share: price; entry and exit | Realised rates, unit-cost / profit-rate | Demand lost |
| --- | --- | --- | --- | --- | --- | --- |
| Cost-edge (default) | 0.92 (0.90–0.94) | 0.46 and 0.46 | 0.86 | +0.21; +0.16 | 0.148 / 0.151 | 0.069 |
| The same, 2,000 seeds | 0.92 (0.91–0.94) | 0.50 and 0.50 | 0.85 | +0.22; +0.15 | 0.149 / 0.151 | 0.070 |
| Normal-price | 0.92 (0.89–0.94) | 0.47 and 0.48 | 0.86 | +0.21; +0.16 | 0.149 / 0.152 | 0.073 |
| Systematic | 0.76 (0.72–0.80) | 0.47 and 0.51 | 0.75 | +0.05; +0.20 | 0.164 / 0.156 | 0.111 |
| Universal undercutting | 0.23 (0.19–0.27) | 0.50 and 0.51 | 0.45 | 0.00; −0.03 | 0.133 / 0.135 | 0.032 |

- **H1 is met.** Where only a cost leader may cut, the unit-cost label wins 0.92 of seeds.
  It gains 0.21 of the market through the price and 0.16 through entry and exit, and ends
  with 0.86 of capacity.
- **H1′ is infirmed under the three cutting rules and holds under universal undercutting.**
  There the price moves no share (0.00) and the profit-rate label wins 0.77 of seeds.
- **H4 is met**: 0.92, 0.76 and 0.23 as more firms are allowed to cut. Cost-edge and
  normal-price cutting give the same industry.
- **A win is not the same thing under each rule.** At the default one label takes over
  (more than 0.9 of capacity for good) in 59 % of seeds: the unit-cost label in 58.8 %, the
  profit-rate label in 0.4 %. Under universal undercutting no seed of 500 ends in a
  takeover: the profit-rate label wins most seeds with 0.55 of capacity on average.
- **"The lowest-cost firm sets the price" holds in two periods of three.** The report
  should say that the price is set at the lowest costs, as the plan proposes.

## E2: the bias of technical change (H2)

**The four price rules, 200 seeds** (a share in brackets is within drift).

| Cell | Cost-edge | Normal-price | Systematic | Universal undercutting |
| --- | --- | --- | --- | --- |
| β = 0 | (0.52) | (0.55) | 0.39 | (0.50) |
| β = 0.5 | 0.89 | 0.91 | 0.77 | (0.36) |
| β = 1.5 | 0.93 | 0.94 | 0.78 | 0.21 |
| β = 3 | 0.82 | 0.88 | (0.59) | 0.17 |
| Neutral set | (0.66) | (0.66) | (0.59) | (0.52) |
| No draws | 0.98 | 0.97 | 0.72 | (0.39) |

**The default rule on nine levels, 500 seeds** (2,000 at β = 1.5; figure 2).

| β | Share won | Change in sales share through the price | Change in capacity share through accumulation | Realised rate, unit-cost less profit-rate label | Designs kept, unit-cost / profit-rate |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.51 (0.47–0.56), within drift | 0.00 | 0.00 | 0.000 | 1.00 / 1.00 |
| 0.25 | 0.74 (0.70–0.77) | +0.11 | +0.16 | +0.001 | 0.91 / 0.74 |
| 0.5 | 0.88 (0.85–0.91) | +0.17 | +0.28 | 0.000 | 0.75 / 0.59 |
| 1 | 0.92 (0.90–0.94) | +0.21 | +0.34 | +0.002 | 0.53 / 0.43 |
| 1.5 | 0.92 (0.91–0.94) | +0.22 | +0.32 | −0.003 | 0.41 / 0.31 |
| 2 | 0.91 (0.89–0.94) | +0.22 | +0.31 | −0.004 | 0.33 / 0.24 |
| 3 | 0.81 (0.77–0.84) | +0.21 | +0.20 | −0.010 | 0.23 / 0.15 |
| 4 | 0.81 (0.77–0.84) | +0.22 | +0.16 | −0.014 | 0.17 / 0.10 |
| 6 | 0.77 (0.73–0.81) | +0.24 | +0.11 | −0.017 | 0.10 / 0.05 |

![Figure 2. The bias of technical change at the default rule. Complementary block `bias`, 500 seeds a level.](img/figA_bias_en.png){width=92%}

- **H2 is met in part: the advantage needs techniques on which the rules disagree, and it
  is largest for a moderate bias.** At β = 0 every design saves operating cost at no
  capital cost, both rules keep all of them, and the contest is at drift. The share won
  rises to 0.91–0.92 between β = 1 and 2 and falls to 0.77 at β = 6.
- **Why it turns.** The gain through the price grows with the bias throughout (+0.11 to
  +0.24). The gain through accumulation peaks at β = 1 (+0.34) and falls to +0.11: the
  unit-cost label keeps designs that cost ever more capital, and its realised rate falls
  1.7 points behind.
- **What the traces add.** As β goes from 0.5 to 6, the plants of the profit-rate label
  save 7 %, then 29 % of capital against the unit-cost rule's choice, while their unit-cost
  premium stays between 4 and 8 %. They realise 0.147, then 0.163; the unit-cost label's
  realise 0.147 throughout.
- **The bias is not needed: a disagreement is.** With the neutral set the unit-cost label
  wins 0.66 (0.63–0.68) on 1,000 seeds, beyond drift, where 200 seeds read it within
  drift. The rules then disagree on 35 % of the profit-rate label's orders.
- **Without draws the initial menu decides**: 0.98, since every order of the profit-rate
  label is dearer. The homogeneous start does not remove that menu (0.99), as the plan says.
- **Under universal undercutting the bias works for the profit-rate label**: 0.50, 0.36,
  0.21 and 0.17 as β rises. One cell is odd: under systematic cutting at β = 0 the
  profit-rate label wins (0.39, z = −3.4), where the rules should not differ.

## E3: the evaluation price (H5)

**The three price rules, 200 seeds**: the share won, then the hurdle of the profit-rate
label averaged over periods and firms.

| λ | Cost-edge | Systematic | Universal undercutting |
| --- | --- | --- | --- |
| 0 | 0.93; 0.170 | 0.78; 0.171 | 0.21; 0.142 |
| 0.25 | 0.86; 0.174 | (0.63); 0.174 | 0.17; 0.152 |
| 0.5 | 0.83; 0.178 | (0.40); 0.176 | 0.18; 0.162 |
| 0.75 | (0.62); 0.181 | 0.17; 0.176 | 0.15; 0.172 |
| 1 | (0.61); 0.183 | 0.12; 0.174 | 0.13; 0.183 |

**The default rule on more seeds and a longer run.**

| Cell | Seeds | Share won | Controls | Verdict | Takeover by the unit-cost / profit-rate label |
| --- | --- | --- | --- | --- | --- |
| λ = 0, 200 periods | 2,000 | 0.92 (0.91–0.94) | 0.50 and 0.50 | Beyond drift | 0.59 / 0.00 |
| λ = 0.75, 200 periods | 1,000 | 0.62 (0.58–0.65) | 0.47 and 0.50 | Beyond drift | 0.22 / 0.08 |
| λ = 1, 200 periods | 1,000 | 0.55 (0.52–0.58) | 0.47 and 0.51 | Within drift; z = 3.0 | 0.18 / 0.12 |
| λ = 0, 400 periods | 500 | 0.97 (0.95–0.98) | 0.48 and 0.46 | Beyond drift | 0.82 / 0.00 |
| λ = 1, 400 periods | 500 | 0.72 (0.68–0.76) | 0.48 and 0.52 | Beyond drift | 0.42 / 0.13 |

- **The outcome of H5 is met, with two corrections.** Judged at the price of production
  the advantage shrinks: 0.92 at λ = 0, 0.55 at λ = 1. But it is still beyond drift at
  λ = 0.75 on 1,000 seeds, and at λ = 1 it is a matter of time: 0.55 after 200 periods,
  0.72 after 400. At λ = 1, 69 % of seeds have no takeover at 200 periods.
- **Under systematic cutting the result turns over**: 0.78 at λ = 0, 0.12 at λ = 1. Under
  universal undercutting λ moves little (0.21 to 0.13).

**The mechanism.** The plan read the mechanism as not met, because the mean hurdle rises
with λ (0.170 to 0.183). That mean is taken over every firm and period. Weighted by the
plants ordered, the hurdle falls (figure 3; 200 traced seeds a cell, orders and entries).

| Cell | Hurdle: mean over periods and firms | Hurdle at its orders (spread) | Its plants: unit cost dearer by | Capital cheaper by | Realised rates of the plants ordered, unit-cost / profit-rate |
| --- | --- | --- | --- | --- | --- |
| Cost-edge, λ = 0 | 0.170 | 0.249 (0.185) | 8.2 % | 18.9 % | 0.149 / 0.152 |
| Cost-edge, λ = 0.5 | 0.178 | 0.216 (0.092) | 5.2 % | 17.0 % | 0.147 / 0.155 |
| Cost-edge, λ = 1 | 0.183 | 0.181 (0.027) | 2.3 % | 13.1 % | 0.153 / 0.159 |
| Systematic, λ = 0 | 0.171 | 0.309 (0.269) | 11.2 % | 20.4 % | 0.166 / 0.159 |
| Systematic, λ = 1 | 0.174 | 0.173 (0.021) | 1.5 % | 8.8 % | 0.162 / 0.181 |
| Universal, λ = 0 | 0.142 | 0.148 (0.019) | 2.0 % | 11.1 % | 0.134 / 0.136 |
| Universal, λ = 1 | 0.183 | 0.184 (0.025) | 2.3 % | 14.4 % | 0.133 / 0.135 |

![Figure 3. The evaluation price at the default rule: the share won, the hurdle of the profit-rate label, and what its plants cost against the unit-cost rule's choice.](img/figB_lambda_en.png){width=92%}

- **At its own price the profit-rate rule buys at the top of the cycle.** At λ = 0 the
  label places 47 % of its orders when the price is above the price of production. Its
  hurdle is then 0.39, more than twice the general rate, and the plants it buys are 15 %
  dearer in unit cost than the cheapest technique. Its other orders, placed in a price war,
  are made at 0.14 and are 3 % dearer.
- **At the price of production it buys the same thing in every phase**: a hurdle of 0.18,
  plants 2 % dearer in unit cost and 13 % cheaper in capital.
- **So the hurdle does fall to r̄ or just above it, where it counts**: from 0.25 to 0.18 at
  the orders. The mechanism of H5 is met on that measure, and it was hidden by the average.
- **What changes is accumulation, not the price.** The unit-cost label gains as much
  through the price at λ = 1 as at λ = 0 (+0.18 against +0.22). Its gain through
  accumulation turns from +0.32 to −0.12, and through entry and exit from +0.15 to −0.11.
- **The three price rules fit one reading.** Under a cutting rule a hurdle near r̄ is the
  profit-rate rule's best case: cheap capital, at a cost premium small enough to follow a
  price war. Where λ lowers the hurdle at the orders (cost-edge, systematic) the profit-rate
  label gains. Under universal undercutting λ raises it (0.148 to 0.184), every firm posts
  one price, and a higher hurdle saves more capital at no cost in sales.
- **What is not shown.** λ changes the evaluation price and nothing else, so the hurdle is
  the only path. No cell separates its level at the orders from its spread across firms,
  the plan's candidate: both collapse together at λ = 1.

## E4: where each rule wins (H3)

200 seeds a cell; a share in brackets is within drift (figure 4).

| Price rule, investment rule | r̄ = 0.16, g = 0 | r̄ = 0.16, g = 1 % | r̄ = 0.10, g = 0 | r̄ = 0.10, g = 1 % |
| --- | --- | --- | --- | --- |
| *Marx-biased set* | | | | |
| Cost-edge, retained earnings | 0.93 | 0.96 | 0.78 | 0.93 |
| Cost-edge, accelerator | (0.59) | 0.78 | (0.54) | (0.52) |
| Systematic, retained earnings | 0.78 | (0.55) | (0.58) | (0.56) |
| Systematic, accelerator | 0.11 | 0.12 | 0.29 | 0.33 |
| Universal, retained earnings | 0.21 | 0.23 | 0.34 | (0.37) |
| Universal, accelerator | 0.12 | 0.30 | (0.32) | (0.43) |
| *Categories rule* | | | | |
| Cost-edge, retained earnings | 0.79 | 0.77 | (0.68) | 0.77 |
| Cost-edge, accelerator | (0.63) | 0.77 | (0.48) | (0.55) |
| Systematic, retained earnings | (0.57) | 0.30 | (0.43) | (0.43) |
| Systematic, accelerator | 0.16 | 0.27 | 0.34 | (0.42) |
| Universal, retained earnings | (0.30) | 0.34 | (0.41) | (0.37) |
| Universal, accelerator | 0.18 | 0.35 | (0.35) | (0.48) |

![Figure 4. The 48 cells of E4. Figure of the group, `figures/fig4_heatmaps.py`.](img/fig4_heatmaps.png){width=92%}

| Factor | Level | Mean of the share won less the controls' mean, over its cells |
| --- | --- | --- |
| Price rule | Cost-edge; systematic; universal | +0.22; −0.11; −0.18 |
| Investment rule | Retained earnings; accelerator | +0.06; −0.11 |
| Demand growth | 0; 1 % | −0.04; 0.00 |
| General rate | 0.16; 0.10 | −0.03; −0.02 |
| Technical change | Marx-biased set; categories rule | −0.01; −0.03 |

- **The price rule comes first, the investment rule second.** The unit-cost label wins
  beyond drift in 9 of the 16 cells under cost-edge cutting and in none of the 16 under
  universal undercutting.
- **H3 is met.** The profit-rate label wins beyond drift where selection runs through
  accumulation: under universal undercutting at 0.16, and under systematic cutting with the
  accelerator (0.11 and 0.12). In those cells the unit-cost label loses 0.17 to 0.30 of
  capacity through accumulation, where it gains 0.32 at the default (figure 5).
- **The unit-cost rule's ground is narrow**: cost-edge cutting with retained earnings (0.77
  to 0.96 in seven cells of eight). Under the accelerator at the default it wins 0.60
  (0.57–0.64) on 1,000 seeds: beyond drift, with a quarter of the advantage left.
- **Over the 48 cells the profit-rate label wins more often.** At the 1 % level the
  unit-cost label wins 11 cells, the profit-rate label 21, and 16 show no difference.
- **At 0.10 the map fades**: 17 cells of 24 are within drift, against 5 at 0.16.

![Figure 5. Through which channel the unit-cost label gains or loses, in the twelve Marx-biased cells of E4 at r̄ = 0.16. Figure of the group, `figures/fig5_decomposition.py`.](img/fig5_decomposition.png){width=92%}

## E5 and the traces: channels and realised rates (H6)

- **The decompositions.** Under cost-edge cutting the unit-cost label gains through the
  price in every cell (+0.17 to +0.24). Under universal undercutting the price moves
  nothing and the label loses through accumulation. Rationing moves no share anywhere.
- **The regression of the plan stands.** In the 9,600 mixed runs of E4, with an effect for
  each cell, the gap in realised rates (unit-cost less profit-rate label) falls by 0.024
  (standard error 0.003) per unit of the share of the profit-rate label's orders that are
  not the cheapest. It is −0.069 under the Marx-biased set and 0.001 under the categories
  rule.

**H6 has two readings, and they give opposite verdicts.** The hypothesis says that the
profit-rate adopter does not realise the rate it maximises. The plan tested it between
labels. The traces allow the other reading: each plant against what its buyer expected.

| Default rule, plants ordered during the run (200 seeds) | Expected when ordered | Realised over its life |
| --- | --- | --- |
| Profit-rate label, λ = 0, all plants | 0.215 | 0.152 |
| — ordered with the price above the price of production (47 %) | 0.343 | 0.132 |
| — ordered in a price war (53 %) | 0.143 | 0.163 |
| Unit-cost label, λ = 0, all plants (rate at its own price) | 0.187 | 0.149 |
| Profit-rate label, λ = 1, all plants | 0.180 | 0.159 |
| Unit-cost label, λ = 1, all plants | 0.159 | 0.153 |

![Figure 6. What the plants were expected to earn when ordered, and what they realised, by label and by phase of the price cycle (orders of step 5).](img/figC_rates_en.png){width=88%}

- **Against its own expectation, H6 is met.** At λ = 0 the profit-rate label's plants
  realise 0.152 where the rule counted on 0.215. The plants bought at the top of the cycle
  were chosen for a rate of 0.34 and realise 0.13, the lowest of the industry.
- **Against the other label, H6 is not met at the default.** The profit-rate label
  realises 0.151 and the unit-cost label 0.149: a gap of −0.0026 (−0.0034 to −0.0018) on
  2,000 seeds. Shaikh's claim that the lowest cost has the highest sustainable rate under
  price-cutting (2016, Table 7.3, line 5) does not hold in these runs.
- **The sign of the gap between labels depends on the setting.** The unit-cost label
  realises more where price wars are harsher: under systematic cutting (+0.008), with a
  shortage step of 0.5 (+0.011), with a price cut of 0.035 or 0.05 (+0.015 and +0.038), and
  at r̄ = 0.10 (+0.012). It realises less at the default, and ever less as the bias grows
  (−0.017 at β = 6).
- **The best plants of the industry are the profit-rate label's war-time orders**: bought
  at a hurdle of 0.14, 3 % dearer in unit cost and 15 % cheaper in capital, they realise
  0.163.

## E6: invasion

Ten firms on D1, one of them of the mutant label, 500 seeds. The control puts the mutant on
the residents' rule.

| Price rule | Mutant | Final capacity share: mixed; control | Ends above 0.10: mixed; control | Extinct |
| --- | --- | --- | --- | --- |
| Cost-edge | Unit-cost firm among profit-rate firms | 0.33; 0.10 | 0.86; 0.39 | 0.04 |
| Cost-edge | Profit-rate firm among unit-cost firms | 0.003; 0.10 | 0.01; 0.38 | 0.96 |
| Universal undercutting | Unit-cost firm among profit-rate firms | 0.10; 0.10 | 0.37; 0.41 | 0.00 |
| Universal undercutting | Profit-rate firm among unit-cost firms | 0.17; 0.10 | 0.87; 0.38 | 0.00 |

- **Under cost-edge cutting the unit-cost rule invades and resists invasion.** One
  unit-cost firm triples its share; one profit-rate firm is driven out in 96 % of seeds.
- **Under universal undercutting the profit-rate rule invades, slowly**: from 0.10 to 0.17
  in 200 periods, and no firm is driven out. This confirms H1 and H1′ from the other side.

## Sensitivity analysis

### The depreciation reserve

| Reserve | Seeds of 50 that pass E0 | Share won, default rule | Share won, universal undercutting | Realised rates at the default |
| --- | --- | --- | --- | --- |
| Released if r_new ≥ r̄ (default) | 50 / 49 | 0.92 | 0.23 | 0.148 / 0.151 |
| Always released | 0 / 0 | 0.80 (0.76–0.83) | (0.56) | 0.009 / 0.009 |
| Never released | 50 / 33 | (0.39), z = −3.5 | 0.15 (0.12–0.19) | 0.241 / 0.228 |

- **The reserve sets the profit rate**: 1 % when always released, 23 to 24 % when never
  released. Always released, the price never crosses the price of production.
- **The headline needs a reserve that comes back.** Never released, the profit-rate label
  wins 0.61 of seeds at the default rule: within drift by the criterion, 9 points from the
  controls. Funds are then scarce and the cheaper plants win, as under H3.

### The robustness checks

| Check | Cell | Share won | Base | Verdict |
| --- | --- | --- | --- | --- |
| No overtime | Cost-edge | 0.77 | 0.92 | Smaller; E0 in 26 and 27 seeds |
| | Normal-price | 0.74 | 0.92 | Smaller; E0 in 50 and 50 |
| | Systematic | (0.47) | 0.76 | To drift; E0 in no seed |
| | Universal undercutting | 0.07 | 0.23 | The profit-rate label wins more |
| Entrant at the lowest price | Default | 0.93 | 0.92 | Same; E0 in no seed |
| Shortage step of 0.5 | Default; accelerator | 0.94; 0.78 | 0.92; 0.63 | Same; larger |
| Entrant's parent drawn evenly | Default; universal | 0.90; 0.21 | 0.92; 0.23 | Same |
| Operating-cost floor | Default; universal | 0.93; 0.23 | 0.92; 0.23 | Same |
| Scrapping on unit cost | Default and the 12 Marx cells of E4 | Within 0.04 of the base | | No verdict changes |
| Private designs | Default, 200 seeds | (0.62) | 0.92 | To drift |
| | Default, 1,000 seeds | 0.63 (0.60–0.66) | 0.92 | Smaller, beyond drift |
| 12 and 30 firms | Default | 0.97; 0.98 | 0.92 | Larger |
| | Cost-edge, accelerator, g = 1 % | 0.89; 0.95 | 0.78 | Larger |
| | Universal, accelerator, g = 1 % | 0.32; (0.41) | 0.30 | One cell to drift |

- **One check changes the size of the headline: the diffusion of designs.** When designs
  stay private the unit-cost label wins 0.63, beyond drift on 1,000 seeds. It then gains
  0.05 of the market through the price, against 0.22 at the default, and the industry is
  rougher (11 % of demand lost). Why is not established.
- **Five checks move nothing**: the entrant's price (for the headline), the shortage
  step, the entrant's parent, the floor and the scrapping cost.
- **More firms strengthen the headline**: 0.97 with 12 firms and 0.98 with 30.

### The Morris screening

Twelve parameters, 10 trajectories on a 4-level grid: 130 points of 100 seeds in the three
populations. μ* is the mean absolute effect of moving a parameter across its range on the
share won less the controls' mean; μ is the mean signed effect (figure 7).

| Parameter | μ* (95 % interval) | μ | σ | Mean gap at its lowest and highest level |
| --- | --- | --- | --- | --- |
| Selection intensity χ | 0.42 (0.23–0.60) | +0.28 | 0.45 | 0.21; 0.12 |
| Payout d | 0.37 (0.15–0.59) | −0.34 | 0.39 | 0.32; −0.06 |
| Price cut c | 0.35 (0.22–0.48) | +0.26 | 0.34 | 0.20; 0.13 |
| Entry speed θ | 0.21 (0.11–0.31) | −0.15 | 0.23 | 0.26; 0.06 |
| Plant life T | 0.21 (0.11–0.31) | −0.14 | 0.23 | 0.37; 0.05 |
| Bias β | 0.19 (0.08–0.30) | −0.19 | 0.20 | 0.14; 0.04 |
| Plant size S | 0.17 (0.09–0.25) | +0.03 | 0.22 | |
| Shortage step | 0.14 (0.07–0.22) | +0.01 | 0.20 | 0.05; 0.24 |
| Overtime limit | 0.12 (0.08–0.16) | +0.05 | 0.14 | −0.09; 0.38 |
| Design step A | 0.11 (0.03–0.19) | +0.01 | 0.17 | |
| Draw probability π | 0.08 (0.04–0.12) | −0.06 | 0.08 | |
| Mutation μ | 0.04 (0.02–0.05) | −0.01 | 0.04 | |

![Figure 7. The Morris screening. Figure of the group, `figures/fig6_morris.py`.](img/fig6_morris.png){width=100%}

- **The headline depends on how the market selects and on what firms retain** more than on
  technical change: χ, the payout and the price cut come first; the bias, the design step
  and the draw probability sixth, tenth and eleventh. The ranking of the plan is confirmed.
- **Every large effect comes with a σ as large as μ\***: the effect of a parameter depends
  on the others, and no single direction describes χ or the price cut.
- **Over the grid the unit-cost rule wins about half of the points.** It wins beyond drift
  in 62 points of 130 and the profit-rate rule in 15; 53 are within drift. At the 1 %
  level the counts are 72, 19 and 39.
- **The profit-rate rule's points have a profile.** Of its 19 points at the 1 % level, all
  have a payout of 0.58 or 0.75, 16 a plant life of 15 or 19, and 17 a bias of 2.2 or 3. Scarce funds,
  long-lived and capital-heavy plants: the ground of H3.
- **Many points are not a working industry.** On average 11 % of demand is lost and 0.67 of
  E0's lines hold. Where at most 10 % is lost (86 points) the mean gap is 0.22; elsewhere
  it is 0.06.
- **Limits.** Ten trajectories give wide intervals: the first three and the last two
  parameters are ranked firmly, the middle is not. The levels are not balanced across
  points, so the last column describes, it does not estimate.

### One parameter at a time around the default

300 seeds a cell (figure 8). The default is in bold.

| Parameter | Levels | Share won | Demand lost |
| --- | --- | --- | --- |
| Selection intensity χ | 0.25; 0.5; **1**; 2; 4 | 0.88; 0.95; **0.92**; 0.77; (0.53) | 0.07; 0.07; **0.07**; 0.15; 0.50 |
| Payout d | 0.25; **0.5**; 0.75 | 0.98; **0.92**; (0.53) | 0.06; **0.07**; 0.12 |
| Price cut c | 0.01; **0.02**; 0.035; 0.05 | 0.86; **0.92**; 0.89; 0.85 | 0.02; **0.07**; 0.13; 0.18 |
| Entry speed θ | 1; **5**; 10 | 0.93; **0.92**; 0.93 | 0.02; **0.07**; 0.09 |
| Plant life T | 7; **10**; 15 | 0.93; **0.92**; 0.78 | 0.08; **0.07**; 0.06 |

![Figure 8. One parameter at a time around the default: the share won by the unit-cost label, and the demand lost.](img/figD_oat_en.png){width=92%}

- **Around the default the headline is robust to the price cut, the entry speed and the
  plant life**, and to a weaker selection (0.88 at χ = 0.25).
- **It is lost in two places.** At χ = 4 the industry breaks down: half of demand is lost
  and 5.6 firms are left. At a payout of 0.75 firms cannot finance their plants: rates are
  0.24 and 0.27, and the unit-cost label loses 0.54 of capacity through accumulation.
- **A correction to the plan's reading.** The plan says that the advantage rises with χ.
  That is the mean over the grid (μ = +0.28). At the default it peaks between χ = 0.5 and
  1 and falls beyond.
- **The turbulence comes with the gate.** At an entry speed of 1 the mixed industry is
  calm (2 % of demand lost, a price peak of 1.4 times the price of production) and the
  headline is the same (0.93). But E0 then fails: without draws capacity settles at 1.3
  times demand and 1 seed of 50 passes; at a speed of 2, 26 and 19 seeds pass.

### The horizon

- **200 periods are enough for the headline, not for the slow cells.** At the default the
  share won is 0.92 at 200 periods and 0.97 at 400. At λ = 1 it is 0.55 and 0.72.
- **A verdict "within drift" at 200 periods can be a contest that is not over**: 41 % of
  default seeds and 69 % of seeds at λ = 1 have no takeover by then.

## Where each hypothesis stands

| # | Hypothesis | Verdict | Evidence | Against the plan's read |
| --- | --- | --- | --- | --- |
| H1 | The unit-cost rule wins where the lowest-cost firm sets the price | Met | E1: 0.92 at the default on 2,000 seeds; E6: it invades and resists; OAT: holds around the default | Same. Its conditions are now listed: a cutting rule, retained earnings, a payout of 0.5 or less, designs that diffuse |
| H1′ | The profit-rate rule cannot lose systematically | Infirmed under the cutting rules; holds under universal undercutting | E1: it loses 0.92 of seeds; E6: its invader is driven out in 0.96 of seeds | Same |
| H2 | The advantage grows with the Marx bias | In part: inverted U | Bias block: 0.51, 0.74, 0.88, 0.92, 0.92, 0.91, 0.81, 0.81, 0.77 for β = 0 to 6 | Sharper. The bias is not needed: the neutral set gives 0.66, beyond drift on 1,000 seeds |
| H3 | Where selection runs through accumulation it can favour the profit-rate rule | Met | E4: universal undercutting, systematic cutting with the accelerator; Morris: 15 points; payout of 0.75; reserve never released | Wider: the profit-rate rule wins 21 cells of E4 at the 1 % level, the unit-cost rule 11 |
| H4 | The more firms cut, the smaller the advantage | Met | E1: 0.92, 0.76, 0.23 | Same |
| H5 | Judged at the price of production the advantage shrinks, because the hurdle falls | Outcome met, slower rather than absent; mechanism met at the orders | 0.92 to 0.55 at 200 periods, 0.72 at 400; hurdle at the orders 0.25 to 0.18 | Changed: the plan read the mechanism as not met, on the mean hurdle |
| H6 | The profit-rate adopter does not realise the rate it maximises | Met against its expectation; not met against the unit-cost label | Plants: 0.215 expected, 0.152 realised; labels: 0.151 against 0.149 | Changed: the plan read it between labels only |

## What the analysis changes

| Point | Proposed change |
| --- | --- |
| H2 in the report | "The advantage needs techniques on which the rules disagree; it is largest for a moderate bias and falls as designs cost more capital." Figure 3 of the report on nine levels of β |
| H5 in the report | Give the hurdle at the orders beside the mean. Say that at λ = 1 selection is slower, with the share won at 400 periods |
| H6 in the report | State the two readings; slide 9 can show figure 6 |
| Verdicts on 200 seeds | Report z beside "within drift", or rerun on 1,000 seeds the cells within 0.15 of the controls. Three verdicts change: neutral set, private designs, λ = 0.75 |
| Plan, section 17 | 17 cells of 24 within drift at 0.10, not 15; "the advantage rises with χ" is a mean over the grid |
| The horizon | Add 400 periods as a robustness check of E1 and E3 |
| Register, if the group keeps them | The blocks `lambda`, `drift`, `bias`, `horizon` and `oat` as cells of the plan; a column for the hurdle at the orders in the run row |
| Open in the register | Private designs: beyond drift, so a condition on the size of the headline, not on its existence. The spread of hurdles: not tested, and no longer needed for H5 |

## Limits of this analysis

- **The complementary runs are not in the plan.** They were chosen after reading the
  results, which the report should say where it uses them.
- **Their commit is not recorded.** Git could not be read from the machine that ran them.
  The working tree gave the stored runs of E1 again on 24 runs, on Python 3.10 where the
  project asks for 3.12.
- **The traces are on 200 seeds a cell**, and the phase of the cycle is read on one
  measure: the sales-weighted price against the price of production of the regulating
  technique.
- **One reading of the plan was not recomputed**: who posts the lowest price when it is
  not the cost leader.
- **Every cell reuses the same seeds.** The z statistic treats the mixed population and its
  controls as independent samples, which they are not exactly.
- **Figures 1, 4, 5 and 7 are the group's**, copied from `outputs/figures/`.

## Files

| File | Content |
| --- | --- |
| `docs/results/v4-results-full.md`, `-fr.md`, and their PDF | This report, in English and French |
| `docs/results/v4-results-short.md`, `-fr.md`, and their PDF | Sections 5 and 6 at the size of the final report |
| `docs/results/scripts/complementary.py` | The complementary blocks, through the harness |
| `docs/results/scripts/trace_orders.py` | The traced orders |
| `docs/results/scripts/tables.py`, `figures.py` | Every table and figure of the two reports |
| `docs/results/tables/` | The recomputed tables, one csv each |
| `docs/results/img/` | The figures, in English and French |
| `outputs/complementary/` | The run tables of the complementary blocks and the traces |

Source cited: Shaikh, A. (2016), *Capitalism: Competition, Conflict, Crises*, Oxford
University Press, Table 7.3 (p. 271); in Zotero, library perso, item BMKVYW2U.
