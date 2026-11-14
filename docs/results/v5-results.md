# Version 5: results

Results of 14 November 2026 on the frozen model (tag `v5-frozen`), read as section 10 of
`docs/design/v5-plan.md` says, against the predictions of section 6 of
`docs/design/v5-model.md`. Neither was edited after the runs. The numbers come from
`python3 -m experiments.read_v5` (`outputs/read/tables.md`), the figures from
`figures/` (copies in `docs/results/img/v5_*`).

Every experiment uses seeds from 10,000; the pilot used version 4 or scripts on seeds 0 to
149, so every comparison with the pilot is on fresh seeds. A share won is the share of seeds
in which the unit-cost label holds more than half the capacity at the end (ties apart), with
its 95 % Wilson interval; it is **beyond drift** when that interval is disjoint from those of
the two controls (both labels on one rule, same seeds). A mean is given as mean
[95 % interval]. "Gate" beside a cell is the share of seeds that pass all six lines of the
gate, in the mixed population and in the two controls (UC, PR).

Figures (PNG and PDF in `docs/results/img/`): `v5_fig1_conflict_zone` (the menu),
`v5_fig2_typical_run` (seed 10,000), `v5_fig3_bias_lambda` (E2, E3, H5), `v5_fig5_decomposition`
(the channels, E1 and E7), `v5_fig6_morris` (the screening), `v5_fig7_knowledge` (E7) and
`v5_fig8_price_of_production` (H7). Table 3 is `docs/results/tables/v5_tab3_robustness.md`.

## 1. What changed on the way, and what it means for the read

- **The gate failed once.** At stage 4 E0a, without technical change, passed in 35 and 46
  seeds of 50: the industry ran with capacity up to 1.36 times demand, above the ceiling of
  1.2 in G5. Ugo judged that overcapacity admissible; G5 lost its ceiling (a departure,
  `v5-choices.md`, 14 November). The gate then holds by one seed in E0a's unit-cost
  population (46 of 50, 45 needed). The headline is therefore read on a gate that tolerates
  an industry whose capacity averages 1.15 to 1.17 times demand without technical change.
- **The open rules** (stage 5, on the gate alone): R3, idle scrapping, stays (without it
  E0b passes in 25 and 3 seeds of 50); R2, scrapping below operating cost, is removed (it
  never retired a plant: a firm's price never falls below the unit cost of its best plant,
  which is above every operating cost); the entrant's parent is drawn evenly (the gate
  cannot tell the two draws apart, since in a control the label changes no rule).
- **Runs.** 15,350 runs after the gate (E1 3,000, E2 1,800, E3 1,800, E6 800, E7 2,400,
  robustness 5,550) and 19,500 for the screening, none failed: every cell reports 0 errors.

## 2. The gate (frozen model)

Seeds passing, of 50, all unit-cost and all profit-rate:

| Line | E0a (no technical change) | E0b (baseline) |
| --- | --- | --- |
| G1 rate of new plants within 10 % of r̄ | 50, 50 | 46, 48 |
| G2 reverts to r̄ | 50, 50 | 46, 49 |
| G3 price near the price of production, 5 crossings | 46, 50 | 50, 50 |
| G4 average rates apart | 50, 50 | 50, 50 |
| G5 demand lost ≤ 0.10, capacity ≥ 0.9 demand | 50, 50 | 47, 50 |
| G6 the industry survives | 50, 50 | 50, 50 |
| **Every line** | **46, 50** | **46, 48** |

With technical change demand lost averages 0.054 and 0.043 in the controls of E1 (0.063 in
the mixed population), the 4 to 6 % that section 9 of the specification expected.

## 3. The hypotheses

| # | Prediction (pilot) | Result | Verdict |
| --- | --- | --- | --- |
| H1 | Unit-cost wins 0.99 at the baseline; 0.94, 0.92, 0.06 as firms know the true cost, the published technique, nothing | 0.98 at the baseline; 1.00, 0.98, 0.04 at β = 1.5; 0.99, 0.94, 0.15 at β = 0.5; all beyond drift | **Met** |
| H2 | 0.51, 0.88, 0.92, 0.82 at β = 0, 0.5, 1.5, 3 | 0.55 (within drift), 0.93, 0.98, 0.98 | **Met** (the fall at β = 3 is not there) |
| H3 | Under `none` the change through the price is about 0 and the profit-rate label wins | −0.026 [−0.028, −0.024] through the price; the profit-rate label wins 0.96 of seeds | **Met** |
| H5a | 0.55 after 200 periods, 0.72 after 400 at λ = 1 | 0.87, then 0.98 | **Met** (far faster than the pilot) |
| H5b | Hurdle 0.25 at λ = 0, 0.18 at λ = 1 | 0.238 and 0.180 | **Met** |
| H6a | 0.152 realised for 0.215 expected | 0.144 realised for 0.238 expected | **Met** |
| H6b | 0.151 against 0.149 before write-offs; net not measured | Net of write-offs 0.132 against 0.136; before them 0.144 against 0.139 | **Met** |
| H7 | 107 against 84; rate at 100 of 0.140 against 0.236 | β = 1.5: 102.8 against 77.8, 0.153 against 0.257. β = 0.5: 81.3 against 63.8, 0.225 against 0.331 | **Met at β = 1.5, not met at β = 0.5** |

### H1: the unit-cost rule wins where firms can recognise a cost advantage

| Cell | Share won | Controls (UC, PR) | Final capacity share | Gate (mixed, UC, PR) |
| --- | --- | --- | --- | --- |
| E1 baseline (published, β = 1.5) | 0.98 [0.97, 0.99] | 0.51, 0.51 | 0.89 | 0.83, 0.93, 0.98 |
| E1 β = 0.5 | 0.94 [0.91, 0.95] | 0.50, 0.50 | 0.75 | 0.96, 0.96, 0.96 |
| E7 true cost, β = 1.5 | 1.00 [0.98, 1.00] | 0.51, 0.47 | 0.89 | 0.83, 0.94, 0.96 |
| E7 true cost, β = 0.5 | 0.99 [0.97, 1.00] | 0.53, 0.57 | 0.80 | 0.94, 0.95, 0.96 |
| E7 nothing, β = 1.5 | **0.04** [0.02, 0.07] | 0.47, 0.54 | 0.45 | 0.94, 0.64, 1.00 |
| E7 nothing, β = 0.5 | **0.15** [0.11, 0.20] | 0.52, 0.45 | 0.47 | 1.00, 0.99, 1.00 |

Every share is beyond drift. Where firms can recognise a cost edge, on true costs or on
published techniques, the unit-cost label wins almost every seed and ends with most of the
capacity; where they know nothing of their rivals' costs, the profit-rate label wins 85 to
96 % of seeds. The Standard Interpretation, under which the profit-rate rule cannot lose,
is contradicted in both directions of the test: it loses wherever cost edges can be
recognised. Reading rivals' costs on published techniques rather than true costs changes
little (0.98 against 1.00; 0.94 against 0.99).

Two qualifications. Under `none` the profit-rate label wins narrowly: the unit-cost label
ends with 0.45 and 0.47 of capacity on average, against 0.89 and 0.75 when it wins. And with
`none` at β = 1.5 the all-unit-cost control passes the gate in only 0.64 of seeds.

**E6, invasion** (29 residents and one mutant on D1, no mutation): one unit-cost firm among
profit-rate firms ends with 0.099 [0.085, 0.114] of capacity against 0.036 in its control,
and holds more than 0.1 in 0.33 of seeds against 0.07. One profit-rate firm among unit-cost
firms ends with 0.000 against 0.033 in its control, and never holds 0.1. The unit-cost rule
invades; the profit-rate rule is driven out. Gate: 0.92 and 0.87 in the mixed populations,
0.95 and 0.88 in the controls.

**Against the pilot.** At the baseline 0.98 against 0.99 (pilot at 30 firms); true cost
1.00 against 0.94 and published 0.98 against 0.92 (the pilot's 6 firms and payout 0.5);
nothing 0.04 against 0.06. The ranking is the pilot's; with 30 firms the two knowledge
levels that allow a cost edge are both near 1.

### H2: the advantage needs the bias and does not keep growing with it

| β | Share won | Controls (UC, PR) | Beyond drift | Gate (mixed, UC, PR) |
| --- | --- | --- | --- | --- |
| 0 | 0.55 [0.48, 0.62] | 0.49, 0.52 | no | 1.00, 1.00, 0.99 |
| 0.5 | 0.93 [0.88, 0.95] | 0.51, 0.52 | yes | 0.96, 0.96, 0.96 |
| 1.5 (E1) | 0.98 [0.97, 0.99] | 0.51, 0.51 | yes | 0.83, 0.93, 0.98 |
| 3 | 0.98 [0.96, 0.99] | 0.52, 0.59 | yes | 0.70, 0.93, 0.94 |

Without bias the two rules choose alike once the initial menu is behind them and the share is
within drift; with any bias the unit-cost label wins. From β = 1.5 to 3 the share stays at
0.98: it does not keep growing (there is no room left), so the hypothesis is met.
**Against the pilot**, the share does not fall at β = 3 (pilot 0.82). In E2 at β = 3 the
all-profit-rate control's interval, [0.52, 0.66], misses one half, and the mixed population
passes the gate in only 0.70 of seeds.

### H3: where selection runs through accumulation, the profit-rate rule can win

Change of the unit-cost label's share over the run (mixed population, mean [95 %]):

| Cell | Sales share through the price | Through entry and exit | Capacity share through accumulation | Share won |
| --- | --- | --- | --- | --- |
| E1 baseline | +0.245 [0.239, 0.252] | +0.159 [0.150, 0.167] | +0.313 [0.301, 0.325] | 0.98 |
| E1 β = 0.5 | +0.194 [0.185, 0.203] | +0.070 [0.065, 0.076] | +0.178 [0.167, 0.189] | 0.94 |
| E7 nothing, β = 1.5 | −0.026 [−0.028, −0.024] | −0.006 [−0.009, −0.003] | −0.053 [−0.057, −0.049] | 0.04 |
| E7 nothing, β = 0.5 | −0.015 [−0.016, −0.014] | −0.002 [−0.004, 0.001] | −0.027 [−0.029, −0.024] | 0.15 |

When firms know nothing of their rivals, no firm cuts on a cost edge: the price no longer
selects (its term falls from +0.25 to −0.03), no demand is lost (0.000), and the small,
steady advantage of the profit-rate label in accumulation decides the run. The prediction
"about 0" is met as section 10 reads it (an interval that contains 0 or is negative); the
term is in fact slightly negative, in the profit-rate label's favour. With a cost edge
recognised, the unit-cost label gains through all three channels, most through accumulation.

### H5a and H5b: judged at the price of production, selection is slower, and the hurdle lower

| Cell | Share won | Controls (UC, PR) | Hurdle of the profit-rate label at its orders | Gate (mixed, UC, PR) |
| --- | --- | --- | --- | --- |
| λ = 0, 200 periods (E1) | 0.98 [0.97, 0.99] | 0.51, 0.51 | 0.238 [0.233, 0.242] | 0.83, 0.93, 0.98 |
| λ = 1, 200 periods | 0.87 [0.82, 0.91] | 0.49, 0.44 | 0.180 [0.179, 0.182] | 0.52, 0.94, 0.61 |
| λ = 0, 400 periods | 1.00 [0.98, 1.00] | 0.48, 0.50 | 0.234 | 1.00, 1.00, 1.00 |
| λ = 1, 400 periods | 0.98 [0.95, 0.99] | 0.48, 0.41 | 0.183 | 0.98, 1.00, 0.99 |

At λ = 1 the unit-cost label still wins beyond drift, but less often after 200 periods
(0.87, disjoint from 0.98), and it catches up by 400 (0.98): selection is slower, not
reversed. The profit-rate label's hurdle at its orders falls from 0.238 to 0.180, just above
r̄, as the register of v3 (Q11) expects. Both parts are met. **Against the pilot** the
slowing is much smaller (0.55 and 0.72 in v4 with six firms). At λ = 1 after 200 periods the
mixed population and the all-profit-rate control pass the gate in only 0.52 and 0.61 of
seeds, and the profit-rate control's interval at 400 periods, [0.34, 0.48], misses one half.

By construction the profit-rate rule picks the technique with the best rate at its
evaluation price, so the rate it expects of its orders equals its hurdle whenever the hurdle
is positive (0.238 both, `tests/test_experiments.py`); H5b and H6a read the same number.

### H6a and H6b: what the profit-rate adopter realises

E1, mixed population, rates over the run:

| Cell | Expected (profit-rate) | Realised (profit-rate) | Gap | Net of write-offs, profit-rate | Net, unit-cost | Difference (PR − UC) |
| --- | --- | --- | --- | --- | --- | --- |
| β = 1.5 | 0.238 | 0.144 | 0.094 [0.090, 0.098] | 0.132 | 0.136 | −0.003 [−0.004, −0.003] |
| β = 0.5 | 0.189 | 0.137 | 0.052 [0.050, 0.054] | 0.131 | 0.133 | −0.002 [−0.003, −0.002] |

The profit-rate adopter realises far less than it expected (H6a met). Before write-offs it
realises slightly more than the unit-cost firm (0.144 against 0.139 at β = 1.5); net of the
book value written off when its plants are scrapped early, slightly less (H6b met). The
profit-rate firm's higher margin per unit of capital is paid for by heavier plants that
leave before they are written down. **Against the pilot**: realised 0.144 for 0.215 expected
in v4 became 0.144 for 0.238; the net comparison is new.

### H7: the two rules send the industry's price opposite ways

E1 controls and mixed population, at the last period: the price of production uc_R + r̄κ_R
of the regulating technique, and the rate (100 − uc_R)/κ_R it would earn at the initial
price (figure 8):

| β | Population | Price of production at the end | Rate at the initial price | Gate |
| --- | --- | --- | --- | --- |
| 1.5 | all unit-cost | **102.8** [102.4, 103.1] | **0.153** [0.152, 0.154] | 0.93 |
| 1.5 | mixed | 92.2 [91.7, 92.8] | 0.188 [0.186, 0.190] | 0.83 |
| 1.5 | all profit-rate | **77.8** [77.6, 77.9] | **0.257** [0.256, 0.258] | 0.98 |
| 0.5 | all unit-cost | 81.3 [81.0, 81.6] | 0.225 [0.224, 0.226] | 0.96 |
| 0.5 | mixed | 71.0 [70.7, 71.4] | 0.279 [0.277, 0.282] | 0.96 |
| 0.5 | all profit-rate | 63.8 [63.7, 63.9] | 0.331 [0.330, 0.332] | 0.96 |

At the strong bias the prediction holds exactly as stated: from a price of production of
100, an industry of unit-cost firms ends at 102.8, one of profit-rate firms at 77.8; at the
initial price the regulating technique of the first would earn 0.153, below the general
rate, that of the second 0.257, above it. In economic terms: the same technical progress
makes the good cheaper to its buyers when profit-rate firms run the industry and slightly
dearer when unit-cost firms do, because the techniques these pick tie up so much capital
that the normal return on it costs more than the saving in operating cost. With H1, the
rule that wins the competition is the one that leaves the industry worse off at the normal
rate: the prisoner's dilemma of Baldani and Michl (2000).

At the weak bias (β = 0.5) the strong form fails: the unit-cost industry's price of
production also falls, to 81.3, and its rate at the initial price rises to 0.225. Only the
ordering survives: at both biases the unit-cost industry ends dearer (by 25 and 17.5) and
with a lower rate at the initial price than the profit-rate industry, and the mixed
population, which the unit-cost label wins, lies between them. So H7 is **met at β = 1.5 and
not met at β = 0.5**; whether it is a headline depends on the group's choice of β (section 9
of the specification, first decision). **Against the pilot**: 102.8 against 107 and 77.8
against 84; rates 0.153 against 0.140 and 0.257 against 0.236. The direction is the pilot's,
the unit-cost industry's rise is smaller.

## 4. Robustness (table 3)

Mixed population against its controls, 200 seeds (60 firms: 50):

| Check | Share won | Beyond drift | Final capacity share | Demand lost | Gate (mixed, UC, PR) |
| --- | --- | --- | --- | --- | --- |
| Baseline (E1) | 0.98 [0.97, 0.99] | yes | 0.89 | 0.063 | 0.83, 0.93, 0.98 |
| Reserve: flow | 1.00 [0.98, 1.00] | yes | 0.98 | 0.122 | **0.06, 0.01, 0.56** |
| Reserve: all funds | 0.88 [0.82, 0.91] | yes | 0.83 | 0.088 | **0.00, 0.00, 0.01** |
| No overtime | 0.89 [0.83, 0.92] | yes | 0.78 | 0.099 | **0.41, 0.46, 0.74** |
| Entrant at the lowest price | 0.99 [0.96, 1.00] | yes | 0.72 | 0.010 | 0.98, 0.95, 0.99 |
| Designs never public | 0.91 [0.86, 0.94] | yes | 0.88 | 0.132 | **0.04, 0.02, 0.17** |
| 6 firms | 0.94 [0.90, 0.97] | yes | 0.88 | 0.084 | **0.62, 0.61, 0.93** |
| 60 firms | 1.00 [0.93, 1.00] | yes | 0.82 | 0.012 | 1.00, 0.96, 1.00 |
| Payout 0.5 | 0.98 [0.95, 0.99] | yes | 0.85 | 0.057 | **0.63, 0.21, 0.89** |
| χ = 0.5 | 0.97 [0.94, 0.99] | yes | 0.64 | 0.029 | 0.98, 0.99, 1.00 |
| Entrant's parent drawn by share | 0.99 [0.97, 1.00] | yes | 0.90 | 0.062 | 0.84, 0.94, 0.97 |

The headline holds under every device: the unit-cost label wins beyond drift in each cell
(0.88 to 1.00). But under six of them the industry no longer passes the gate (bold): the
other reserve rules (as the pilot found), designs that never become public, no overtime, six
firms and a payout of 0.5. Those results are read as what the rule of selection does in an
industry that does not behave as the gate asks, not as confirmations at the same standing.
The gate holds with the entrant at the lowest price, 60 firms, χ = 0.5 and the parent drawn
by share. With 60 firms and technical change capacity averages 1.03 to 1.07 times demand and
about 1 % of demand is lost; the excess capacity the pilot found at 60 firms (1.24) was
without technical change, which this check does not run.

## 5. The screening

Morris on twelve parameters over the ranges of section 7 of the specification (χ 0.25–1),
10 trajectories, 130 points, 50 seeds, three populations: 19,500 runs, no error (figure 6,
`docs/results/tables/v5_morris.csv`). mu* is the mean absolute effect of moving a parameter
across its range, with its 95 % interval; mu its signed mean.

| Outcome | Largest effects (mu*, sign of mu) |
| --- | --- |
| Share won less the controls' mean | price cut 0.54 (+), payout 0.49 (−), overtime limit 0.32 (+), χ 0.32 (+), plant life 0.24 (−) |
| Final capacity share of the unit-cost label | price cut 0.31 (+), payout 0.27 (−), plant life 0.18 (−), overtime limit 0.14 (+), χ 0.14 (+) |
| Demand lost | price cut 0.28 (+), payout 0.16, design step 0.15 (−), overtime limit 0.11 (−) |
| Share of the gate's lines that hold | plant life 0.30 (−), payout 0.27, price cut 0.26 (−), design step 0.18 (+), overtime 0.18 (+) |
| Realised rate, unit-cost less profit-rate | price cut 0.08 (−), plant life 0.05, payout 0.04 |
| Price of production at the end | **bias 26.4 (+)**, price cut 12.5 (+), design step 8.9 (−), payout 6.7 (−), draw probability 6.0 (−) |

**What the headline depends on.** The share won turns on three parameters: a larger price
cut helps the unit-cost label, a larger payout and longer-lived plants help the profit-rate
label, and the overtime limit and χ follow. The bias, which decides H2 between 0 and 0.5,
barely matters across 0.5 to 3. Over the 130 points the unit-cost label wins beyond drift in
60, loses in 33 (17 beyond drift) and is within drift in the rest; the losing points have on
average a payout of 0.60 (0.48 where it wins), a price cut of 0.018 (0.026), plants that
live 15.5 periods (12.9) and less overtime (1.13 against 1.25).

**And the gate.** Most of the box takes the industry outside the gate: the mixed population
passes it in at least 0.9 of seeds at only 15 points, all at the smallest price cut (0.01).
Among those 15 the unit-cost label wins beyond drift at 6 (payout 0.25 to 0.42, plant life
7), and loses or is within drift at the 9 with a payout of 0.58 to 0.75 and plants of 11 to
19 periods (one loss beyond drift, 0.10 of seeds). The baseline's payout of 0.4 and plant
life of 10 lie on the winning side of that line, but close to it: **H1 holds at the baseline
and its neighbours, not over the whole box**, and the payout, set on the gate (section 11
of the specification), is one of the two parameters it depends on most.

**H7 and the bias.** The price of production at the end rises with the bias more than with
anything else (mu* 26 on a range of 2.5), which is the reading of H7 at the two levels of β:
the unit-cost industry's price ends above 100 at β = 1.5 and below it at β = 0.5.

## 6. Where the results differ from the pilot

- H2: no fall of the share at β = 3 (0.98 against 0.82).
- H5a: selection at λ = 1 is slowed much less (0.87 and 0.98 against 0.55 and 0.72).
- H1: with 30 firms the true-cost and published-technique levels both give about 1.00 and
  0.98 (pilot, 6 firms: 0.94 and 0.92).
- H6b: before write-offs the profit-rate label realises more than the unit-cost label, net
  of them less (the pilot measured only the first).
- H7: the unit-cost industry's price of production rises less (102.8 against 107), and at
  β = 0.5 it falls, which the strong form of H7 does not allow.
- The gate: E0a passes on the pilot's seeds 0 to 29 in 29 and 28 seeds of 30, as the pilot
  said, but on the fresh seeds only once G5 lost its ceiling.
- Under `none` the change of share through the price is slightly negative, not zero.

## 7. Limits

Those of section 11 of the specification, and: the gate holds by one seed in E0a's
unit-cost population, after a departure decided on the stage-4 read; six robustness devices
take the industry outside the gate; over the screened box the unit-cost label loses where
the payout is high and plants live long, and the industry passes the gate only at the
smallest price cut; H5b and H6a read the same number for the profit-rate
label; a few control intervals miss one half (E2 β = 3, E3 λ = 1, as expected of about 5 %
of some forty control intervals), which leaves every "beyond drift" verdict unchanged.
