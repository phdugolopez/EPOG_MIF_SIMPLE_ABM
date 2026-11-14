# Version 5 plan: files, interfaces, tests and stages

Plan of 14 November 2026 for building version 5 from the code of version 4, as
`v5-planning-prompt.md` asks. The specification is `v5-model.md`; where it is silent,
`v4-final-model.md` and the rows of `v4-choices.md` hold, except on what it removes. The
decisions of the specification have one row each in `v5-choices.md`, which also holds the
departures. This plan says how each rule is built, in which stage, and how each hypothesis
will be read; section 14 lists the gaps found in the specification and the reading taken.

## Conventions

- "v4" is the tree at commit `6e00e02` (branch `v5`, cut from `v4-experiments` with the
  specification added). Version 5 is built in that tree by deletion, then by change.
- The rules of the build of `CLAUDE.md` hold with version 5 in place of version 4: pure
  equations, transactions in `markets/`, simultaneous moves, one random stream per firm and
  one for the industry, money summing to zero, readability before the line count, at most
  1,000 lines of model code, one commit a stage on branch `v5`, never push.
- Seeds 0 to 99 are for tests. Every experiment uses seeds from 10,000 (`SEED_START` in
  `experiments/cells.py`, an analysis constant outside the model).
- A rule is settled on the gate alone. No share won is looked at before stage 6.

## 1. Where version 5 is built

In `Projets/ABM-v5`, the git worktree of branch `v5`. Versions 2 to 4 stay read-only in
`../ABM-sources`, `../ABM-v3` and `../ABM-v4`. `outputs/` is not versioned: a rerun of an
experiment with the harness gives the same files.

## 2. Files

### Model code (`parameters.py`, `run.py`, `equations/`, `markets/`, `model/`)

| File | Stage 2 (deletion) | Stage 3 (changes) |
| --- | --- | --- |
| `parameters.py` | Drops `menu_scaling`, `growth`, `pricing`, `price_floor`, `shortage_rise`, `monopoly_cap`, `scrap_cost`, `conflict_share`, `investment`, `bankruptcy`, `bankruptcy_loss`; `reserve` keeps `conditional`; `tech_change` keeps `marx` and `none`. Adds the switches `scrap_below_cost` and `scrap_idle` (R2, R3; both true) | Adds `knowledge` (`true`, `published`, `none`; default `published`); `firms_per_pair` = 5; `payout` = 0.4; `reserve` gains `flow` and `all_funds` |
| `run.py` | Stays | Stays |
| `model/entities.py` | `Firm` loses `capital_in` and `result` | `Firm` gains `depreciation`, the charge of the period |
| `model/model.py` | The menu is Shaikh's table, no scaling | Under `reserve` = `flow` or `all_funds` an initial firm's cash joins its funds |
| `model/scheduler.py` | One price rule (cost edge), one floor (the unit cost of the best plant), one scrap cost (the operating cost), one investment rule, one draw; the switches of R2 and R3; no growth, no bankruptcy | Step 1 reads rivals' costs by `knowledge`; step 3 records the charge and applies `flow`; step 5 applies `all_funds` and tallies the hurdle and the expected rate of each order |
| `model/outputs.py` | Stays | Two industry columns (`reg_unit_cost`, `reg_kappa`) and three flows (`written_off`, `hurdle_orders`, `expected_orders`) |
| `markets/plant_market.py` | `remove_plant` under R4 only | `withdraw` pays capital out, shared by R4, `flow` and `all_funds`; under `flow` and `all_funds` a plant that leaves moves no money; `written_off` is tallied |
| `markets/entry_exit.py` | Loses `capital_in` | The entrant's order tallies its hurdle and expected rate |
| `markets/goods_market.py`, `markets/payments.py` | Stay | Stay |
| `equations/setup_menu.py` | **Goes** (scaled menu) | |
| `equations/pricing_universal.py`, `pricing_floor.py` | **Go** | |
| `equations/pricing_entitlement.py` | Keeps `entitled_cost_edge` | Gains `entitled_own_price` (`knowledge` = `none`) |
| `equations/pricing_visible_cost.py` | | **New**: the visible cost of a rival |
| `equations/investment_accelerator.py`, `investment_draw_neutral.py`, `investment_draw_categories.py` | **Go** | |
| `equations/entry_bankruptcy.py` | **Goes** | |
| `equations/scrapping_below_cost.py` | Keeps `periods_below_cost`; `scrap_cost` goes | |
| `equations/scrapping_retirement.py` | Takes the two switches | |
| `equations/scrapping_reserve.py` | Keeps the conditional rule only | **Replaced** by `common_capital_stays.py`, read by R4, `flow` and `all_funds` |
| `equations/entry_exit_rule.py` | Loses `broke` | |
| Every other equation file | Stays; its docstring cites `v5-model.md` from stage 2 | |

### Harness, experiments, figures, tests

| File | What happens |
| --- | --- |
| `experiments/harness.py` | Stage 4: seeds from `SEED_START`; otherwise as v4 |
| `experiments/cells.py` | Stage 2: the cells of v4 that use a removed option go. Stage 4: E0a and E0b. Stage 5: the readings of section 8. Stage 6: the experiments of section 7 of the specification |
| `experiments/populations.py` | Stage 6: `invasion` gives 29 residents and one mutant, on D1, one firm per pair; `homogeneous` goes |
| `experiments/summary.py` | Stage 3: the six measures; stage 4: the gate columns replace the E0 columns of v4 |
| `experiments/gate.py` | Stage 4, **new**, replaces `e0_gate.py`: E0a and E0b line by line and by population |
| `experiments/stats.py` | Stays |
| `experiments/morris.py` | Stage 6: the twelve factors of section 7, χ in 0.25–1, seeds from 10,000 |
| `experiments/show_run.py` | Stage 2: its options follow the parameters; otherwise stays (the viewer) |
| `experiments/e5_channels.py` | **Goes** (no E4, no E5) |
| `experiments/read_v5.py` | Stage 7, **new**: the tables of `v5-results.md` from the `cells.csv` and `runs.csv` of the experiments |
| `figures/fig1_conflict_zone.py`, `fig2_typical_run.py`, `fig6_morris.py`, `style.py` | Stay, adapted in stage 7 |
| `figures/fig3_bias_lambda.py` | Stage 7: E2 and E3 of version 5 |
| `figures/fig4_heatmaps.py` | **Goes** (E4) |
| `figures/fig5_decomposition.py` | Stage 7: the decomposition of E1 and E7 |
| `figures/fig7_knowledge.py`, `figures/fig8_price_of_production.py` | Stage 7, **new**: E7 and H7 |
| `figures/tab3_robustness.py` | Stage 7: the robustness checks of version 5 |
| `tests/` | See section 11 |
| `docs/design/v5-plan.md`, `v5-choices.md` | This plan and the register |
| `docs/results/v5-results.md` | Stage 7, **new** |

## 3. `parameters.py` as it will be

```python
LABELS = ("shaikh", "okishio")
EPS = 1e-9
MONEY_EPS = 1e-6
SHAIKH_MENU = (("C", 64.25, 137.50), ("D1", 61.77, 142.31), ("D2", 59.21, 157.89))
START = ...                                  # as v4: (technique, label, output) six times

OPTIONS = {
    "rule_shaikh": ("unit_cost", "profit_rate"),
    "rule_okishio": ("unit_cost", "profit_rate"),
    "knowledge": ("true", "published", "none"),
    "reserve": ("conditional", "flow", "all_funds"),
    "tech_change": ("marx", "none"),
    "entry_price": ("undercut", "lowest"),
    "entry_label": ("share", "even"),
    "scrap_below_cost": (True, False),       # R2, until section 8 settles it
    "scrap_idle": (True, False),             # R3, until section 8 settles it
}

@dataclass(frozen=True)
class Parameters:
    periods: int = 200
    rule_shaikh: str = "unit_cost"
    rule_okishio: str = "profit_rate"
    start: tuple = START
    firms_per_pair: int = 5
    plant_size: float = 20.0
    initial_price: float = 100.0
    demand_ratio: float = 340 / 383
    rbar: float = 0.16                       # one value; not an option
    plant_life: int = 10
    knowledge: str = "published"
    price_cut: float = 0.02
    u_full: float = 1.0
    shortage_step: float = 0.25
    chi: float = 1.0
    u_max: float = 1.2
    payout: float = 0.4
    scrap_periods: int = 2
    scrap_below_cost: bool = True
    scrap_idle: bool = True
    reserve: str = "conditional"
    tech_change: str = "marx"
    bias: float = 1.5
    bias_spread: float = 0.8
    design_step: float = 0.05
    draw_prob: float = 0.2
    public_lag: int | None = 2
    lam: float = 0.0
    entry_speed: float = 5.0
    mutation: float = 0.02
    entry_window: int = 5
    entry_size: float = 0.5
    entry_price: str = "undercut"
    entry_label: str = "share"
    exit_share: float = 0.01
    min_firms: int = 2
```

Stage 2 leaves `firms_per_pair` = 1 and `payout` = 0.5, so that the default of stage 2 is
the default of v4; stage 3 sets the baseline. Stage 5 removes the switches that section 8
removes and may change the default of `entry_label`.

## 4. Data structures

`Firm` loses `capital_in` and `result` (bankruptcy) in stage 2 and gains `depreciation`,
the depreciation charged in the period, in stage 3: step 3 sets it, `flow` reads it. The
`Quote` of step 1 gains `visible`, the visible cost of the firm as a rival sees it. Nothing
else changes.

## 5. The period

The steps and their order are those of v4. What changes:

- **Step 1, pricing.** One rule, cost-edge cutting, with the floor at the unit cost of the
  best plant. The firm's rivals are the other firms with a plant in operation; P their
  lowest price. After a shortage, P1 as v4. Otherwise the firm may cut when, by
  `knowledge`:
  - `true`: it has spare capacity and its unit cost is below the true unit cost of a rival
    posting P (v4);
  - `published`: the same, with the rival's **visible cost** in place of its true cost;
  - `none`: it has spare capacity and P is above the price of production of its own best
    plant (section 14, gap 2).
- **Step 3, accounts.** Each firm's depreciation of the period is summed into
  `firm.depreciation`. Under `reserve` = `flow` it joins the funds if `capital_stays` holds
  on the r_new of the previous period (r_new is set later in step 3), and is otherwise paid
  out by `markets.plant_market.withdraw`, as far as cash allows. Under `all_funds` it joins
  the funds.
- **Step 4, scrapping.** R2 and R3 are read only when their switch is on. Under
  `conditional` a plant that leaves releases its reserve by R4 (`capital_stays` on this
  period's r_new) or pays it out by `withdraw`; under `flow` and `all_funds` it moves no
  money. In every case its book value is written off and tallied (`written_off`).
- **Step 5, investment.** Under `all_funds`, if `capital_stays` does not hold on this
  period's r_new, the firm orders nothing and pays out its funds, as far as they are in
  cash, by `withdraw`. Every order tallies `hurdle_orders` (h × plants) and
  `expected_orders` (the rate of the technique ordered at the evaluation price × plants).
- **Step 6, entry.** The entrant's plants tally the same two flows, at its own hurdle and
  evaluation price.

## 6. Equations

| File | Formula | Interface |
| --- | --- | --- |
| `pricing_visible_cost.py` (new) | lowest unit cost of the rival's plants in operation on a published technique; without one, lowest unit cost of the public menu | `visible_cost(published_costs: list[float], menu_costs: list[float]) -> float` |
| `pricing_entitlement.py` | cost edge: spare and own cost < max(costs of the rivals posting P); own price: spare and P > own price of production | `entitled_cost_edge(spare, own_cost, costs_at_lowest) -> bool`; `entitled_own_price(spare, lowest_rival, own_normal_price) -> bool` |
| `common_capital_stays.py` (new, from `scrapping_reserve.py`) | r_new ≥ r̄, or r_new undefined | `capital_stays(r_new: float \| None, rbar: float) -> bool` |
| `scrapping_retirement.py` | age T; below cost for 2 periods (if R2); idle for 2 periods (if R3) | `retirement_reason(age, life, below_cost, idle, periods, below_cost_rule: bool, idle_rule: bool) -> str \| None` |
| `scrapping_below_cost.py` | periods with the price below the operating cost | `periods_below_cost(previous, price, cost) -> int` |
| `entry_exit_rule.py` | a share below 1 % or no capacity, while 2 remain | `leaving(shares, capacities, exit_share, min_firms) -> list[bool]` |

The transaction `markets.plant_market.withdraw(industry, firm, amount) -> float` pays an
amount of the firm's capital to the rest of the economy, at most its cash, tallies it as
`withdrawn` and returns what it paid. The expected rate of an order uses
`common_profit_rate.profit_rate_at_price`. Every equation file cites `v5-model.md` and a
section of it.

## 7. Period table and run row

**Period table.** The columns of v4 stay, so that the reference of stage 1 can be compared
column by column. Stage 3 adds two industry columns, `reg_unit_cost` and `reg_kappa`, the
unit cost and κ of the regulating technique at step 3, and three flows: `written_off` (the
book value written off at step 4), `hurdle_orders` and `expected_orders`.

**Run row.** The columns of v4 that do not read a removed option stay. The E0 columns of v4
are replaced by those of the gate (section 8). Added in stage 3:

| Column | Definition | Read by |
| --- | --- | --- |
| `pop_end` | `reg_price` at the last period: uc_R + r̄ κ_R | H7 |
| `rate_initial_price` | (initial price − `reg_unit_cost`) / `reg_kappa` at the last period | H7 |
| `rate_net_<label>` | (Σ profit − Σ `written_off`) / Σ capital of the label over the run | H6b |
| `hurdle_orders_<label>` | Σ `hurdle_orders` / Σ `orders` of the label | H5b |
| `expected_rate_<label>` | Σ `expected_orders` / Σ `orders` of the label | H6a |
| `g2_psi`, `g2_longrun` | the reversion of section 8 | Gate |

`<label>` is `shaikh` or `okishio`; in the mixed population the profit-rate label is
`okishio`.

## 8. The gate

Read on periods 20 to 199 of each run (the `t` of the period table), in
`experiments/summary.py`. Columns of the run row:

| Line | Columns | Holds when |
| --- | --- | --- |
| G1 | `g1_r_new`: mean of r_new over the periods where it is defined | \|`g1_r_new` − r̄\| ≤ 0.1 r̄ |
| G2 | `g2_psi`, `g2_a`, `g2_longrun`: least squares of d_t on d_{t−1} and a constant, d = r_new − r̄, on the pairs of consecutive periods both in the window with r_new defined | ψ < 1 and \|a / (1 − ψ)\| ≤ 0.1 r̄; undefined (fails) with fewer than 3 pairs or no spread in d_{t−1} |
| G3 | `g3_price`: mean of `price_over_reg`; `g3_crossings`: crossings of 1, counted as in v4 | \|`g3_price` − 1\| ≤ 0.10 and `g3_crossings` ≥ 5 |
| G4 | `g4_rate_industry`: mean over the periods of Σ profit / Σ capital; `g4_spread`: mean of `rate_high` − `rate_low` | `g4_rate_industry` < `g1_r_new` and `g4_spread` > 0 |
| G5 | `g5_lost`: Σ lost / Σ demand; `g5_capacity`: mean of capacity at step 3 over demand | `g5_lost` ≤ 0.10 and `g5_capacity` ≥ 0.9 (no ceiling since the departure of 14 November in `v5-choices.md`; the specification had 0.9–1.2) |
| G6 | `g6_capacity_end`: capacity in operation and on order after step 6 of the last period | > 0 |

`g<n>_ok` says whether a line holds and `gate_pass` whether all six do. Reported, not
counted: `gate_leader` (share of periods in which a firm posting the lowest price has the
lowest unit cost), `gate_capacity_min` and `gate_capacity_max` (the range of capacity over
demand), `gate_price_max` (the highest price over the price of production).

`python3 -m experiments.gate outputs/E0` reads `cells.csv` of an experiment whose cells
include `E0a` and `E0b` and prints, cell by cell and population by population, the seeds that
pass each line and all six, and whether the cell holds (at least 45 seeds of 50, 0.9, in both
populations). It ends with status 1 if E0a or E0b does not hold.

## 9. Experiments

Every cell is run in its populations on seeds 10,000 to 10,000 + n − 1. Runs in brackets.

| Experiment | Cells | Populations | Seeds | Runs |
| --- | --- | --- | --- | --- |
| `E0` | `E0a` (`tech_change` none), `E0b` (defaults) | the two controls | 50 | 200 |
| `R3`, `R2`, `X4` (stage 5) | E0a and E0b with the setting of section 8 | the two controls | 50 | 200 each |
| `E1` | `baseline`, `beta_0.5` | the three | 500 | 3,000 |
| `E2` | `beta_0`, `beta_0.5`, `beta_3` | the three | 200 | 1,800 |
| `E3` | `lam_1_T200`, `lam_1_T400`, `lam_0_T400` | the three | 200 | 1,800 |
| `E6` | `invader_shaikh`, `invader_okishio`: 29 residents and one mutant on D1, μ = 0 | mixed and the one-rule control | 200 | 800 |
| `E7` | `knowledge_true`, `knowledge_none`, and both at β = 0.5 | the three | 200 | 2,400 |
| `robustness` | `reserve_flow`, `reserve_all_funds`, `no_overtime`, `entry_lowest`, `private_designs`, `firms_6`, `payout_0.5`, `chi_0.5`, and the level of `entry_label` that is not the default after stage 5, at 200 seeds; `firms_60` at 50 | the three | 200 (50) | 5,550 |
| `morris` | 12 factors, 10 trajectories, 130 points | the three | 50 | 19,500 |

Without the screening: 15,550 runs after the gate. The screening runs only if everything
before it ran in under two hours. The harness counts errors by cell (`n_error` in
`cells.csv`) and the read of stage 7 reports them.

The Morris factors and ranges: payout 0.25–0.75, price cut 0.01–0.05, shortage step
0.1–0.5, overtime limit 1–1.4, T 7–19 (whole), plant size 10–40, entry speed 1–10, largest
step 0.02–0.10, draw probability 0.1–0.4, β 0.5–3, χ 0.25–1 (on a log scale, as v4),
mutation 0–0.05. Outcomes: the gap of the share won to the controls' mean, the final
capacity share, the demand lost, the share of gate lines held, the gap in realised rates,
and `pop_end`.

## 10. How each hypothesis will be read

Written before any mixed population is run. "Beyond drift": the 95 % Wilson interval of the
share won by the unit-cost label is disjoint from those of the two controls. A mean is given
with its 95 % interval (mean ± 1.96 s/√n). The gate (`gate_pass`, by population) is given
beside every cell.

| # | Read on | Met when | Within drift when |
| --- | --- | --- | --- |
| H1 | E1 (both cells), E7, E6 | The unit-cost label wins beyond drift (share > 0.5) at the baseline and with `knowledge` = true, and loses beyond drift (share < 0.5) with `knowledge` = none, at β = 1.5 and 0.5. E6 is reported beside: the unit-cost invader against its control and the profit-rate invader against its control | The share at the baseline or under `none` is not beyond drift |
| H2 | E2 and E1 | At β = 0 the share is within drift or below one half, and at β = 3 it is not above the share at β = 1.5 (intervals overlap, or it is lower) | — (the reading is the comparison) |
| H3 | E7 (`none`), E1 | Under `none`: the 95 % interval of the change of the unit-cost label's sales share through the price (`ds_price`) contains 0 or is negative, and the profit-rate label wins beyond drift. The decomposition of E1 is reported beside | The share under `none` is within drift |
| H5a | E3, E1 | At λ = 1 after 200 periods the share is below that of E1's baseline with disjoint intervals, and after 400 periods it is above that after 200 | The cell at λ = 1 is within drift |
| H5b | E3, E1 | `hurdle_orders_okishio` in the mixed population is lower at λ = 1 than at λ = 0, with disjoint intervals | — |
| H6a | E1, mixed | The mean over runs of `expected_rate_okishio` − `rate_okishio` is positive with an interval above 0 | — |
| H6b | E1, mixed | The mean over runs of `rate_net_okishio` − `rate_net_shaikh` is not positive with an interval above 0 (it is ≤ 0 or its interval contains 0) | — |
| H7 | the two controls of E1, both cells | `pop_end` is above 100 in the all-unit-cost control and below 100 in the all-profit-rate control, and `rate_initial_price` below 0.16 and above 0.16 respectively, each with an interval that excludes the reference | — |

A result that differs from the pilot of section 6 of the specification is said so in
`v5-results.md`, with both numbers.

## 11. Tests

`python3 -m unittest discover -s tests`. A mechanism test builds a small industry by hand
(`tests/helpers.py`) and calls one step function.

| Stage | File | What it asserts |
| --- | --- | --- |
| 1 | `test_reference.py` (new), `tests/fixtures/v4_reference.json.gz` | The period table of v4 at its defaults for seeds 0 to 4, stored with every float written by `repr`; in stage 1 the tree reproduces it exactly |
| 2 | `test_reference.py` | With `knowledge` = true (from stage 3), one firm per pair, a payout of 0.5 and `entry_label` = share, every column of the reference equals the column of the new table, exactly, for seeds 0 to 4 |
| 2 | every test file | The tests of removed options go (universal undercutting, the normal-price and systematic rules, the floors, scrapping on unit cost, `always` and `never`, the accelerator, the neutral and categories sets, the scaled menu, growth, bankruptcy); `test_bankruptcy.py` and `test_channels.py` go; every other test of v4 passes |
| 2 | `test_scrapping.py` | With `scrap_below_cost` off no plant leaves on cost; with `scrap_idle` off none leaves idle |
| 3 | `test_pricing.py` | Visible cost: a rival on a published technique shows its true cost; on a design still waiting it shows its best published plant, or the lowest unit cost of the menu; equal costs give no edge; under `published` a firm with a design of its own does not see a rival's unpublished edge; under `none` a firm cuts while P is above its own price of production and has spare capacity, whatever its rivals' costs; under `true` the rule is v4's |
| 3 | `test_setup.py` | 30 firms at the baseline, 5 for each pair, capacity 3,800, demand 3,373.4; the payout is 0.4 |
| 3 | `test_scrapping.py`, `test_accounts.py`, `test_investment.py` | `flow`: the charge joins the funds when r_new of the previous period is at least r̄ or undefined, and is paid out otherwise, up to cash; a plant that leaves moves no money. `all_funds`: the charge joins the funds; at r_new < r̄ the firm orders nothing and pays out min(funds, cash); at r_new ≥ r̄ it orders as under retained earnings. Initial cash joins the funds under both. Money sums to zero under each level |
| 3 | `test_experiments.py` | The six measures on hand-made period tables and on a run |
| 3 | `test_neutrality.py` | Label swap and firm order at every level of `knowledge` and `reserve`, both levels of `tech_change`, `entry_label`, `entry_price`, and the switches off, in the three populations |
| 4 | `test_experiments.py` | Each gate line on hand-made period tables (G2 on a known autoregression; the window; undefined periods); `experiments.gate` on a hand-made `cells.csv`; the harness's seeds start at 10,000 |
| 6 | `test_experiments.py`, `test_morris.py` | The cells and run counts of section 9 |
| 7 | `test_figures.py` | The figure scripts that remain, where matplotlib is installed |

`test_budget.py` and `test_readability.py` hold throughout; the readability test reads
`v5-model.md` for the sections an equation file must cite.

## 12. Readability

As in v4 (plan of v4, section 12), with `v5-model.md` in place of `v4-final-model.md`. Each
step function reads like its row of the rules of section 2 of the specification.

## 13. Stages

| Stage | What | Commit |
| --- | --- | --- |
| 0 | This plan, `v5-choices.md`, `CLAUDE.md` and `README.md` for version 5 | "Stage 0: plan and register of version 5" |
| 1 | The period tables of v4 for seeds 0 to 4 stored as fixtures, and their test | "Stage 1: the reference of version 4" |
| 2 | Deletion, with parameters and tests; the reference test passes; every remaining test of v4 passes | "Stage 2: deletion" |
| 3 | `knowledge`; 30 firms and a payout of 0.4; `flow` and `all_funds`; the six measures; each with its tests; the neutrality tests at every level | "Stage 3: knowledge, baseline, reserve levels, measures" |
| 4 | The gate (columns and script); E0a and E0b at the baseline, 50 seeds each from 10,000; the read in section 15 of this plan. Stop if either fails | "Stage 4: the gate" |
| 5 | Section 8 of the specification, in order, on the gate; each outcome in `v5-choices.md`; the switch and the rule that an outcome removes leave the code; E0a and E0b on the frozen model. Stop if the gate fails. Tag `v5-frozen` | "Stage 5: the open rules and the frozen model" |
| 6 | E1, E2, E3, E6, E7, the robustness checks, then the screening if time allows | "Stage 6: the experiments" |
| 7 | `docs/results/v5-results.md`, the figures | "Stage 7: the read" |

The predictions of section 6 of the specification were committed with it (`6e00e02`) and
section 10 of this plan with stage 0, before stage 6. Neither is edited afterwards.

## 14. Gaps in the specification and the readings taken

Each reading is the one closest to v4 or to the pilot scripts; each has a row in the table of
readings of `v5-choices.md`.

1. **"Equals the stored reference."** Stage 3 adds columns to the period table, which the
   reference cannot hold. The test compares every column of the reference, exactly; added
   columns are not compared. The reference test needs `entry_label` = share once stage 5
   may change that default.
2. **`knowledge` = none and spare capacity.** The specification says the firm undercuts
   "while the lowest rival price is above the price of production of its own best plant".
   Spare capacity is kept as a condition, as in v4's normal-price rule and the pilot
   (`price_info.py`, `entitled_own`).
3. **What "published" means.** A technique is published unless it is on the waiting list:
   the three initial techniques, and every design that has joined the public menu, even if
   the frontier later drops it. Under `public_lag` = none only the initial techniques are
   published. As the pilot.
4. **Several rivals post P.** The firm has an edge if its cost is below the cost (true or
   visible) of at least one of them, as v4 (`max` over them).
5. **`flow` and `all_funds`, what the specification leaves out.** Under both, an initial
   firm's cash (the depreciation accumulated on its plants) joins its funds at the start,
   since no plant that leaves releases anything any more (pilot, `run`). `flow` reads the
   r_new of the previous period, as the specification says; `all_funds` reads that of the
   period at step 5 (pilot). Under both an undefined r_new counts as earning r̄, as in R4.
   `all_funds` pays out min(funds, cash) (pilot).
6. **Write-offs.** The book value written off is that of the plants that leave at step 4
   (R5); the plants of a firm that exits leave with it, as in v4, and are not counted.
7. **Orders.** The hurdle and the expected rate are weighted by the plants bought, at step 5
   and by an entrant, as v4 counts `orders`.
8. **G2.** The pairs are consecutive periods both in the window, both with r_new defined.
   With fewer than 3 pairs, or no spread in d_{t−1}, ψ is undefined and the line fails.
9. **G3.** Crossings are counted as in v4: an undefined period or a ratio of exactly 1 is on
   neither side and is skipped.
10. **G4.** "Mean industry rate" is the mean over the periods of the period's rate (Σ profit
    over Σ purchase cost of the plants in operation), as the pilot; it is compared with the
    mean r_new of G1.
11. **G5 and G6.** Capacity in G5 is normal capacity in operation at step 3; G6 reads
    capacity in operation and on order after step 6 of the last period, as v4's line
    "alive".
12. **Tolerances.** Within 10 % includes the bound. "9 seeds of 10" is at least 45 of 50.
13. **R2's 1 %.** Capacity retired on cost over capacity retired, pooled over the two
    readings and the two populations of the runs with R2 on the model that step 1 of
    section 8 leaves; also reported by reading.
14. **X4, "otherwise the reverse".** If the gate fails with the even draw, the draw by share
    stays the default and the even draw is a robustness check.
15. **E6.** Thirty firms of 6 plants on D1, 29 of the resident label and one of the mutant
    label, one firm per pair, μ = 0; the control puts the mutant on the residents' rule.
    D_0 = 340/383 × 3,600.
16. **E3** has three cells; λ = 0 at 200 periods is E1's baseline (500 seeds, the same first
    200).
17. **E2 at β = 0.5** is run again at 200 seeds, though E1 holds it at 500.
18. **Robustness.** "6 firms" is one firm per pair, "60 firms" ten per pair (50 seeds), "no
    overtime" u_max = 1. The check of X4 (gap 14) is added to the list.
19. **The screening.** The ranges of v4's Morris, χ 0.25–1 on a log scale; outcomes as v4
    plus `pop_end`; seeds from 10,000.
20. **Four uniforms.** Every firm still takes four uniforms and one normal a period though
    two uniforms are no longer read, so that streams, and the reference, are those of v4.
21. **r̄.** Stays a field of `Parameters` with the one value 0.16; no experiment changes it.
22. **The rate at the initial price** reads the parameter `initial_price` (100) and R at
    step 3 of the last period.
23. **Equation files** cite `v5-model.md` and one of its sections; a formula that only v4
    states also names `v4-final-model.md`.
24. **After stage 5.** If a switch is removed, v4's behaviour is no longer in the code and
    the reference test cannot pass: it is then retired with a row in the register, and the
    stage-2 test is replaced by the table of the frozen model for seeds 0 to 4.
25. **Speed.** At 30 firms a run takes longer than the 0.2 s of v4's rule; the rule of
    version 5 is 1 s at the baseline (section 7 of the specification expects about five
    times v4).
26. **The viewer** (`show_run.py`) stays as an analysis tool outside the model, with the
    options of version 5.

## 15. The runs of stage 4: the gate at the baseline

`python3 -m experiments.harness E0 --jobs 10` on commit "Stage 4", seeds 10,000 to 10,049,
200 runs, no error, 8 s; `python3 -m experiments.gate outputs/E0` ends with status 1.

**The gate does not hold: E0a fails in the all-unit-cost population.** Seeds that pass each
line, of 50, all unit-cost and all profit-rate:

| Line | E0a, unit cost | E0a, profit rate | E0b, unit cost | E0b, profit rate |
| --- | --- | --- | --- | --- |
| G1 rate of new plants within 10 % of r̄ | 50 | 50 | 46 | 48 |
| G2 reverts to r̄ (ψ < 1, long-run deviation within 10 %) | 50 | 50 | 46 | 49 |
| G3 price within 10 % of the price of production, 5 crossings | 46 | 50 | 50 | 50 |
| G4 industry rate below r_new, spread above 0 | 50 | 50 | 50 | 50 |
| G5 demand lost ≤ 0.10, capacity over demand in 0.9–1.2 | 36 | 46 | 47 | 50 |
| G6 capacity at the end | 50 | 50 | 50 | 50 |
| **Every line** | **35** | **46** | **46** | **48** |
| Holds (45 of 50 in both populations) | **no** | | **yes** | |

What fails, seed by seed:

- **E0a, all unit-cost (15 seeds fail).** G5 fails in 14, always on capacity, never on
  demand lost (at most 0.003): mean capacity over demand 1.21 to 1.36 (seeds 10005, 10006,
  10008, 10011, 10012, 10019, 10028, 10029, 10036, 10041, 10043, 10045, 10046, 10049). G3
  fails in 4 on the crossings alone (2, 3, 4 and 4 crossings; the mean price is 0.985 to
  1.000): seeds 10006, 10011, 10036 (also G5) and 10047. Over the 50 seeds capacity over
  demand averages 1.172 (1.085 to 1.364).
- **E0a, all profit-rate (4 seeds fail, holds alone).** G5 on capacity in all 4: 1.21 to
  1.26 (seeds 10000, 10008, 10010, 10039). Mean 1.146.
- **E0b (holds: 46 and 48).** Unit cost: 4 seeds fail G1 and G2 (r_new 0.176 to 0.180),
  three of them also G5 (demand lost 0.109 to 0.116, capacity 0.89 to 0.90). Profit rate:
  2 seeds fail G1 (r_new 0.177 and 0.178), one also G2. Demand lost averages 0.061 and
  0.048, as section 9 of the specification expects.

**Not an error of the code.** Without technical change every technique is published, so
`knowledge` = published is v4's rule, and the code is v4 at 30 firms and a payout of 0.4. On
the pilot's own seeds, 0 to 29 (test seeds), the same code gives 29 and 28 seeds of 30, the
pilot's numbers (`v5-model.md`, section 5): the pilot is reproduced. The failure is one of
seeds. The pilot's margin on G5 was thin: without technical change capacity over demand
averages 1.135 and 1.147 on seeds 0 to 29, against a ceiling of 1.2, and on seeds 10,000 to
10,049 more seeds cross it.

**What is not run.** As the planning prompt says, nothing after the gate: not the open rules
of section 8 (stage 5), no mixed population, none of E1 to E7, the robustness checks or the
screening (stage 6), no read of the hypotheses (stage 7). No share won has been computed on
an experiment seed.

**What waits for the group.** The ceiling of 1.2 in G5 is a convention set on 14 November
(`v5-model.md`, section 5, and the third decision of section 9); the line that fails is
that ceiling, without technical change, in the all-unit-cost population. Whether to keep
the gate as it is, change a convention, or change the model is the group's decision, to
take before the runs continue; the build does not settle it by looking at this result.

### 15.1 The gate after the departure on G5 (14 November)

Ugo judged the overcapacity admissible; G5 lost its ceiling (`v5-choices.md`, departures).
The same 200 runs again, seeds 10,000 to 10,049, no error; `experiments.gate` ends with
status 0.

| Line | E0a, unit cost | E0a, profit rate | E0b, unit cost | E0b, profit rate |
| --- | --- | --- | --- | --- |
| G1 | 50 | 50 | 46 | 48 |
| G2 | 50 | 50 | 46 | 49 |
| G3 | 46 | 50 | 50 | 50 |
| G4 | 50 | 50 | 50 | 50 |
| G5 (no ceiling) | 50 | 50 | 47 | 50 |
| G6 | 50 | 50 | 50 | 50 |
| **Every line** | **46** | **50** | **46** | **48** |

**The gate holds**, by one seed in E0a's unit-cost population (46 of 50, where 45 are
needed): the four seeds that fail it fail G3 on the crossings (2 to 4). Capacity over demand
without technical change averages 1.17 and 1.15, up to 1.36.

## 16. The runs of stage 5: the open rules and the frozen model

Section 8 of the specification, in its order, on E0a and E0b alone (seeds 10,000 to
10,049, two controls, 200 runs a reading, no error). Seeds passing every line, all
unit-cost and all profit-rate; the outcomes and their reasons are rows of `v5-choices.md`.

| Step | Reading | E0a | E0b | Outcome |
| --- | --- | --- | --- | --- |
| 1 | Without R3 (idle scrapping) | 49, 50 | **25, 3** | The gate fails: R3 stays, its switch goes |
| 2 | Without R2 (below operating cost), R3 kept | 46, 50 | 46, 48 | The gate holds; R2 retired 0.0000 of capacity with it: R2 goes |
| 3 | Parent of an entrant drawn evenly | 46, 50 | 46, 48 | The gate holds: the even draw is the default |

Without R3 the profit-rate population without technical change is fine, but with technical
change idle plants stay on the books: r_new rises above the band (G1 holds in 26 and 3
seeds), the price leaves its band (G3 in 48 and 21) and demand lost or capacity fails G5
(29 and 7). R2 never acts: a firm's price never falls below the unit cost of its best plant,
which is above the operating cost of every plant, so no plant is ever below cost; the runs
without it are those with it. In a control both labels follow one rule, so the gate cannot
tell the two draws of X4 apart; the rule of section 8 makes the even draw the default.

**The frozen model** (tag `v5-frozen`): R3 always on, R2 removed with its switch, equation
and counter, `entry_label` = even (share is a robustness check). E0a and E0b on it: 46 and
50, 46 and 48, line by line as in section 15.1. The v4 reference still holds, column
`cap_retired_cost` apart, which is zero throughout v4's tables. 408 tests pass; the model
code counts 871 lines.

## 17. The runs of stage 6

On the frozen model (`v5-frozen`), `python3 -m experiments.harness <name> --jobs 10` for E1,
E2, E3, E6, E7 and the robustness checks: 15,350 runs in 14.5 minutes, no error in any cell.
Everything before the screening ran well under two hours, so the screening ran:
`python3 -m experiments.morris --jobs 10`, 130 points, 50 seeds, three populations, 19,500
runs. The read is `docs/results/v5-results.md`; the tables of the read script are copied in
`docs/results/tables/v5_tables.md` and table 3 in `docs/results/tables/v5_tab3_robustness.md`.

Built in stage 6 and 7 beside what section 2 lists: `experiments/open_rules.py` (the
retirements of a gate experiment by reason, for step 2 of section 8), `experiments/read_v5.py`,
figures 3, 5, 7 and 8 and table 3 rewritten for the cells of version 5.
