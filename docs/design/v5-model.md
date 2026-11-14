# ABM version 5: model, baseline, gate, hypotheses and experiments

Specification of 14 November 2026, for the group to accept or amend before any code is written.
It replaces `v5-rules-draft.md`. Where it is silent, `v4-final-model.md` and the rows of
`v4-choices.md` hold, unless they concern an option this document removes.

Every figure marked "pilot" comes from version 4 or from scripts that replace functions of
version 4 in memory (`docs/design/scripts/`, `docs/literature/scripts/`), on 20 to 150 seeds.
They are predictions to retest on the code of version 5, on seeds version 4 never used.

## At a glance

- **One model, one closure.** One industry of a larger economy; the general rate of profit
  (taux de profit général) is given from outside, r̄ = 0.16. The option table of version 4
  goes: one price rule, one investment rule, one innovation set.
- **Three changes of behaviour.** A firm reads a rival's cost on the rival's published
  technique, not on its true cost. The industry starts with 30 firms, not 6. The payout
  ratio is 0.4, not 0.5.
- **Why.** The first answers the objection that firms cannot know each other's costs, and
  changes nothing (pilot: 0.92 against 0.94). The other two make the industry pass its gate
  with technical change as well as without (pilot: 30 and 30 seeds of 30).
- **A stricter gate.** It counts what the empirical literature measures: the rate on new
  plants gravitates around r̄ and reverts to it, the price gravitates around the price of
  production (prix de production), average rates stay apart. It is read without and with
  technical change.
- **Seven hypotheses, one new.** H7: an industry of unit-cost firms ends with a higher price
  of production, an industry of profit-rate firms with a lower one. It is the one-industry
  form of the Okishio–Shaikh debate, and a headline with H1.
- **Six experiments, about 15,000 runs** (35,000 with the optional screening), against
  150,900 in version 4.
- **Version 4 is the pilot.** The predictions of section 6 are written before the runs.
- **Four points wait for the group** (section 9); none blocks the build.

## 1. Purpose and closure

Firms differ by one rule, the choice of technique. The question is which rule market selection
favours, through which channel, and what the winning rule does to the industry's price.

With r̄ given, the rate of new plants gravitates around r̄ by construction of the question. The
model therefore does not test the law of the falling rate of profit. What it says about the
law is read on two measures (section 4): the price of production of the regulating technique,
and the rate that technique would earn at the initial price.

## 2. The rules

Status: **kept** (as in v4), **changed**, **new**, **open** (settled on the gate, section 8).

### Setting and accounts

| # | Rule | Justification | Status |
| --- | --- | --- | --- |
| S1 | The wage is the numéraire; capital is valued at 1 for the whole run. A technique is (ucs, κ); unit cost uc = ucs + κ/T | Shaikh 2016, Tables 7.10–7.11. No revaluation of capital: a limit to state | Kept |
| S2 | r̄ = 0.16. Initial menu C, D1, D2 of Shaikh's table; initial price 100 | The rate and the price of that table (pp. 314–315) | Kept; the scaled menu goes |
| S3 | Demand is exogenous and constant, D = 340/383 of initial capacity | One industry | Kept; growth goes |
| S4 | **Thirty firms**: five for each pair (technique, label), with 6, 6 and 7 plants on C, D1 and D2, ages staggered as in v4 | Pilot: with 6 firms a price war involves the whole market and 8 % of demand is lost; with 30 the gate holds with technical change | Changed (was 6) |
| S5 | A plant has capacity 20, lives T = 10 periods, depreciates straight-line whether it runs or not | Salter 1966 | Kept |
| S6 | Profit is sales less operating cost less depreciation. **A share 0.4 of a positive profit is paid out**; the rest joins the funds | Retained earnings: Nelson and Winter 1982; Duménil and Lévy 1995. The value is set on the gate: each new plant is heavier than the one it replaces, and the difference is paid out of retained profit | Changed (was 0.5) |
| S7 | All cash, the rest of the economy included, sums to zero every period | Stock-flow check | Kept |

### Step 1, pricing

| # | Rule | Justification | Status |
| --- | --- | --- | --- |
| P1 | After a shortage a firm moves up to the next higher rival price, or raises its own by 0.25 times the excess-demand share | Price-setting on supply and demand (Shaikh 2016, p. 316). The step has no source | Kept |
| P2 | Otherwise it follows the lowest rival price down, never below the unit cost of its best plant | Followers tie their price to the leader's; cuts are limited by costs (Table 7.3, lines 1, 2, 4) | Kept |
| P3 | It undercuts the lowest rival price by 2 % if it had spare capacity last period and its own unit cost is below the **visible cost** of a rival posting that price | The lowest reproducible cost leads the price (Table 7.3, line 3; p. 265). A technique is public two periods after its first plant runs, as for imitation | Changed |

**Visible cost of a rival.** The lowest unit cost among the rival's plants in operation whose
technique is published (it is not on the waiting list; the three initial techniques are
published from the start). If the rival has no such plant, the lowest unit cost of the public
menu. A firm's own cost is the true unit cost of its best plant. Equal costs give no edge.

One option, `knowledge`, replaces P3 for experiment E7: `true` (the rival's true cost, the
rule of v4), `published` (default), `none` (a firm undercuts while the lowest rival price is
above the price of production of its own best plant, and knows nothing of its rivals).

### Steps 2 and 3, demand and production

| # | Rule | Justification | Status |
| --- | --- | --- | --- |
| D1 | Market shares follow a replicator on 1/p, χ = 1 | Silverberg, Dosi and Orsenigo 1988. Market selection is weak in the data (Bottazzi et al. 2010); pilot: at χ = 5 a firm 25 % dearer than the mean loses its whole share in one period and 57 % of demand is lost | Kept; χ fixed |
| D2 | A firm sells up to 1.2 times its normal capacity; unserved demand is re-allocated once; the rest is lost | Shaikh 2016, p. 159. Without overtime the v4 gate held in half the seeds. The value has no source | Kept |

### Step 4, plants that leave, and the reserve

| # | Rule | Justification | Status |
| --- | --- | --- | --- |
| R1 | A plant leaves at age T | S5 | Kept |
| R2 | A plant leaves after 2 periods with its owner's price below its operating cost | Salter 1966, pp. 56–57 | Open |
| R3 | A plant leaves after 2 periods without output | No source | Open |
| R4 | When a plant leaves, what it has depreciated so far (its reserve) joins the funds if new plants earned at least r̄ that period, or if no plant is in the window; otherwise the firm pays it to the rest of the economy, as far as its cash allows | Shaikh 2016, p. 264: investment slows where new capital earns less than elsewhere. The form of the rule is the model's device for capital leaving | Kept, on the pilot below; to present as a device |
| R5 | What is left of the plant's book value is written off | Accounting | Kept |

**Where the money goes.** A plant is paid in full when ordered. Its depreciation is charged
against profit each period, so that amount is not paid out: it stays in the firm's cash and
is not investible until the plant leaves. When a plant leaves early, at age a, the firm has
recovered a/T of its cost that way; that part follows R4. The rest, the book value, was
spent at purchase and is never recovered: a loss of capital that moves no cash. An idle
plant goes on being depreciated while it waits.

One option, `reserve`, replaces R4 for robustness: `conditional` (default), `flow` (each
period's depreciation joins the funds if new plants earned r̄ in the previous period, and
is paid out otherwise; a plant that leaves moves no money), `all_funds` (depreciation joins
the funds as it is charged; a firm orders plants only if new plants earned r̄, and
otherwise pays out all its funds).

### Step 5, technical change and investment

| # | Rule | Justification | Status |
| --- | --- | --- | --- |
| T1 | With probability 0.2 a firm with a plant in operation draws a design from its best technique: operating cost × (1 − a), capital × (1 + k·a), a uniform on (0, 0.05], k = β·e^{0.8z}, z standard normal, β = 1.5 | Marx-biased set: Shaikh 2016, p. 324 | Kept; `none` kept as an option for the gate |
| T2 | A design is kept if the firm's own rule prefers it; it is public 2 periods after its first plant runs | Imitation; Dosi and Roventini 2025 | Kept |
| T3 | **The rule that differs.** A firm picks the technique that minimises ucs + (1/T + h)·κ. Unit-cost rule: h = 0. Profit-rate rule: h = the best rate on its menu at its evaluation price, at least 0 | Shaikh 2016, pp. 314–317; Okishio 1961; Duménil and Lévy 2005, p. 209 | Kept |
| T4 | Evaluation price: the firm's own price (λ = 0) | Choices are made at market prices (Shaikh 2016, p. 321) | Kept; λ = 1, the price of production of the regulating technique, is the treatment of E3 |
| T5 | A firm buys the whole plants its funds pay for, as far as they are in cash; a plant ordered in t produces in t + 1 | Retained earnings (S6). No debt | Kept; the accelerator goes |

### Step 6, entry and exit

| # | Rule | Justification | Status |
| --- | --- | --- | --- |
| X1 | A firm leaves with a share below 1 % or without capacity, while two remain | Dosi and Roventini 2025 | Kept |
| X2 | At most one entrant a period, with probability min(1, 5·(r_new − r̄)/r̄) | Capital flows in while new investment earns more than the general rate (Shaikh 2016, p. 264) | Kept |
| X3 | The entrant posts 2 % below the lowest price, or the unit cost of its plants if higher; it has half the mean capacity; it chooses on the public menu by its own rule | Entrants undercut (Geroski, in Shaikh 2016, p. 282). Without the undercut the v4 gate failed in every seed | Kept |
| X4 | Its label is copied from an incumbent drawn by market share and flipped with probability 0.02 | Imitation of success (Alchian 1950). The weight by share has no source and carried 0.16 of the market in v4 | Open |

**Removed**, with their parameters and tests: the price rules `normal_price`, `systematic`
and `universal`, the monopoly cap and the rise of 3 %; the floor options; scrapping on unit
cost; `reserve = always` and `never`; the accelerator; the neutral and categories sets; the
scaled menu and every r̄ but 0.16; demand growth; bankruptcy.

## 3. Parameters

| Parameter | Value | Against v4 |
| --- | --- | --- |
| Periods | 200 (400 in E3) | — |
| Firms for each pair (technique, label) | 5 | Was 1 |
| Payout ratio | 0.4 | Was 0.5 |
| Knowledge of rivals' costs | published | New option |
| General rate r̄; plant life T; plant size | 0.16; 10; 20 | — |
| Price cut; shortage step; overtime limit | 0.02; 0.25; 1.2 | — |
| Selection intensity χ | 1 | Fixed |
| Bias β; spread; largest step; draw probability; lag before public | 1.5; 0.8; 0.05; 0.2; 2 | — |
| Evaluation-price weight λ | 0 | — |
| Entry speed; mutation; entry window; entrant's size | 5; 0.02; 5; 0.5 | — |
| Exit share; least firms; periods before scrapping | 0.01; 2; 2 | — |

Options left in the code, each used by an experiment or a check of section 7: `knowledge`,
`reserve`, `tech_change` (marx, none), `lam`, `public_lag`, `u_max`, `entry_price`
(undercut, lowest), `entry_label` (share, even), `firms_per_pair`, and the two switches of
the open rules R2 and R3 until section 8 settles them.

## 4. Measures added to the run row

| Measure | Definition | Read by |
| --- | --- | --- |
| Price of production of the regulating technique at the end | uc_R + r̄·κ_R, R the lowest unit cost in operation at the last period | H7 |
| Rate at the initial price | (100 − uc_R) / κ_R | H7 |
| Rate net of write-offs, by label | (profits − book value written off) over the purchase cost of the plants in operation, summed over the run | H6 |
| Hurdle at the time of orders, profit-rate label | Mean of h over its orders, weighted by plants ordered | H5 |
| Expected rate of the profit-rate label | Mean over its orders of the rate of the technique ordered at the evaluation price | H6 |
| Reversion of the rate of new plants | ψ and a/(1 − ψ) of the regression below | Gate |

## 5. The gate

Read on periods 20 to 199 of each seed, on the two single-rule populations, 50 seeds. A seed
passes when every line holds. The gate holds when at least 9 seeds of 10 pass in both
populations. The tolerances of 10 % and the ceilings of G5 are conventions of the group, set
on 14 November before the runs of version 5: no source gives one.

| Line | Measure | Holds when | Backing |
| --- | --- | --- | --- |
| G1, the rate of new plants gravitates around r̄ | Mean of r_new over the periods where it is defined | Within 10 % of r̄ | Shaikh 2016, p. 264; Tsoulfidis and Tsaliki 2005; Vaona 2011, 2012; Tescari and Vaona 2014 |
| G2, and reverts to it | Least squares of d_t on d_{t−1} with a constant a, d = r_new − r̄, on consecutive defined periods: slope ψ | ψ < 1 and the long-run deviation a/(1 − ψ) within 10 % of r̄ | The autoregression of that literature (Shaikh 2016, p. 313, n. 33) |
| G3, the price gravitates around the price of production | Sales-weighted price over the price of production of the regulating technique | Mean within 10 % of 1, and at least 5 crossings of 1 | Shaikh 2016, pp. 265–268 |
| G4, average rates are not equalised | Industry rate (profits over the purchase cost of plants in operation) against r_new; highest less lowest rate of a firm | Mean industry rate below mean r_new; mean spread above 0 | Shaikh 2016, p. 264, n. 4, and Table 7.3; Mueller 1986 |
| G5, demand is served and capacity follows it | Demand lost over demand; normal capacity over demand | At most 0.10; mean within 0.9–1.2 | None |
| G6, the industry survives | Capacity at the last period | Above 0 | — |

Two readings, both required at the baseline:

- **E0a, without technical change** (`tech_change = none`).
- **E0b, with technical change**, at the defaults.

Reported beside the gate and not counted: the share of periods in which a firm posting the
lowest price has the lowest unit cost (true by construction without draws), the range of
capacity within a run, the highest price over the price of production.

If E0a or E0b fails on the code of version 5, no other experiment is read, and the failure
is reported with the line that fails.

Pilot, at 30 firms and a payout of 0.4 (30 seeds): E0a holds in 29 and 28 seeds, E0b in 30
and 30. At 6 firms E0b fails on demand lost (about 8 %). At a payout of 0.5 and 30 firms
E0b fails on G1 (0.183). At 60 firms E0a fails on capacity (1.24).

## 6. Hypotheses, with the predictions of the pilot

| # | Hypothesis | Prediction (pilot) | Read on |
| --- | --- | --- | --- |
| H1 | The unit-cost rule wins where firms can recognise a cost advantage, and loses where they cannot. The Standard Interpretation predicts that the profit-rate rule cannot lose | Wins 0.99 of seeds at the baseline; 0.94, 0.92 and 0.06 as firms know the true cost, the published technique, or nothing (6 firms, payout 0.5) | E1, E6, E7 |
| H2 | The advantage needs the bias of technical change and does not keep growing with it | 0.51, 0.88, 0.92, 0.82 at β = 0, 0.5, 1.5, 3 (v4) | E2 |
| H3 | Where selection runs through accumulation and not through the price, the profit-rate rule can win | With `knowledge = none` the change of share through the price is about 0 and the profit-rate label wins | E7, and the decomposition of E1 |
| H5a | Judged at the price of production (λ = 1), selection of the unit-cost rule is slower | 0.55 after 200 periods, 0.72 after 400 (v4) | E3 |
| H5b | Because the hurdle of the profit-rate rule at the time of its orders is lower | 0.25 at λ = 0, 0.18 at λ = 1 (v4) | E3 |
| H6a | The profit-rate adopter realises less than the rate it expected | 0.152 realised for 0.215 expected (v4) | E1 |
| H6b | It realises no more than the unit-cost firm, net of write-offs | 0.151 against 0.149 before write-offs (v4); net of them not measured | E1 |
| H7 | The two rules send the industry's price opposite ways: an all-unit-cost industry ends with a higher price of production, an all-profit-rate industry with a lower one | 107 against 84, from 100; at the initial price, a rate of 0.140 against 0.236, from 0.16 (v4 defaults, 150 seeds) | The two controls of E1 |

H7 in economic terms: the same technical progress makes the good cheaper to its buyers when
profit-rate firms run the industry, and dearer when unit-cost firms do, because the
techniques these pick tie up so much capital that the normal return on it costs more than
the saving. With H1, the rule that wins the competition is the one that leaves the industry
worse off at the normal rate: the prisoner's dilemma of Baldani and Michl (2000).

Dropped: H4 (the more firms cut, the smaller the advantage), with the price rules. H1′ is
merged into H1.

## 7. Experiments

Each cell is a mixed population run against its two controls on the same seeds. Seeds start
at 10,000: version 4 used 0 to 1,999. A share won is beyond drift when its 95 % Wilson
interval is disjoint from those of the two controls, as in v4.

| # | Question | Cells | Seeds | Runs |
| --- | --- | --- | --- | --- |
| E0a, E0b | Does the industry behave? | Two single-rule populations, without and with technical change | 50 | 200 |
| E1 | Which rule wins, and what does it do to the price? | The baseline; the same at β = 0.5 (section 9) | 500 | 3,000 |
| E2 | Does the advantage need the bias? | β = 0, 0.5, 3 (1.5 is E1) | 200 | 1,800 |
| E3 | Does the evaluation price matter? | λ = 1, at 200 and at 400 periods; λ = 0 at 400 periods | 200 | 1,800 |
| E6 | Can one firm of a rule invade the other? | 1 among 29, both ways, on D1, mutation 0, with a one-rule control | 200 | 800 |
| E7 | What must firms know? | `knowledge` = true, none (published is E1); the same at β = 0.5 | 200 | 2,400 |
| Robustness | Do the devices matter? | `reserve` = flow, all_funds; no overtime; the entrant at the lowest price; designs never public; 6 firms; 60 firms (50 seeds); payout 0.5; χ = 0.5 | 200 | about 5,000 |
| Screening | What does the headline depend on? | Morris on payout, price cut, shortage step, overtime limit, T, plant size, entry speed, largest step, draw probability, β, χ in 0.25–1, mutation; 10 trajectories, 50 seeds | 50 | about 20,000 |

The screening is last and is dropped if time is short. Without it the plan is about 15,000
runs. A run at the baseline takes about five times a run of v4.

Reported with every cell: the share won with its interval and the controls', the final
capacity share, the decomposition of the change of share (through the price, through entry
and exit, through accumulation), the demand lost, the lines of the gate.

## 8. The open rules, settled on the gate alone

Before any mixed population is run, in this order, on E0a and E0b:

1. **R3, idle scrapping.** Run both readings without it. If the gate holds in both, R3 is
   removed.
2. **R2, scrapping below operating cost.** The same, on the model that step 1 leaves. If
   the gate holds and fewer than 1 % of retirements came from R2 with it, R2 is removed;
   otherwise it stays.
3. **X4, the entrant's label.** Run both readings with the incumbent drawn evenly. If the
   gate holds, the even draw becomes the default and the draw by share a robustness check;
   otherwise the reverse.

Each outcome is recorded in `v5-choices.md` with its counts before E1 is run. No rule is
settled by looking at which label wins.

## 9. For the group to decide

| Decision | Options | Proposed | If nobody decides |
| --- | --- | --- | --- |
| Bias of the main specification | β = 1.5, the value of every pilot run; β = 0.5, where the price falls with cost (97 to 75 in v4) and the unit-cost rule still won 0.88 | 0.5 for the text, 1.5 as the strong-bias case | E1 and E7 are run at both, so either can lead |
| H7 as a headline | With H1; a secondary read-out | With H1 | With H1 |
| Tolerances of the gate | 10 %; another value | 10 % | 10 % |
| The 4 to 6 % of demand lost with technical change at the baseline | Accept and report; look for a rule that removes it | Accept and report, as a property of price wars | Accept and report |

## 10. What the pilot showed, in one table

| Question | Result | Seeds |
| --- | --- | --- |
| Reading rivals' costs on published techniques | Gate 50 and 49 of 50; unit-cost label wins 0.92 (true cost: 0.94) | 50; 150 |
| No knowledge of rivals | Gate 50 and 50; unit-cost label wins 0.06 | 50; 150 |
| Reserve rules, new gate without technical change | conditional 50 and 49; flow 0 and 5 (rate 0.184); all_funds 0 and 0 (0.219); funds held in the firm 0 and 0 (0.109) | 50 |
| Payout, 6 firms, with technical change | 0.5: rate 0.184 and 0.170; 0.4: 0.168 and 0.159; 0.25: the price stops crossing without technical change | 50 |
| Faster or larger entry | No effect: entry is already saturated | 50 |
| 30 firms, payout 0.4 | Gate 29 and 28 of 30 without technical change, 30 and 30 with; unit-cost label wins 0.99, controls 0.50 and 0.43 | 30; 80 |
| 60 firms | Gate with technical change 20 and 20 of 20, demand lost 1 %; without, capacity 1.24 | 20 |
| Captive capital (reserve always, payout 0) | The price falls to unit cost and the rate to zero, with or without technical change; the two rules coincide | 150 |

## 11. Limits to state in the report

- The general rate is given: the model cannot show a fall of the general rate.
- Capital is never revalued and never gets cheaper.
- The reserve rule, the shortage step, the overtime limit, idle scrapping and the tolerances
  of the gate have no source.
- With technical change 4 to 6 % of demand is lost at the baseline.
- The payout ratio and the number of firms were set on the gate.
- Sources cited from abstracts or from memory are listed in
  `docs/literature/2026-11-13_baseline-literature-review.md`, section 6; they are to be
  opened before the report cites them.
