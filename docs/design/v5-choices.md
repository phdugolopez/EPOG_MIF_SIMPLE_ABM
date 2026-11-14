# Version 5 choices: decisions and departures from the specification

The specification of version 5 is `v5-model.md` (14 November 2026). `v5-plan.md` says how
each rule is built and in which stage. This file is the register: one row per decision of the
specification, the readings taken where it is silent, the outcomes of the open rules, and any
departure, each with its date, written before the code changes.

Order of authority: a row of this file wins over `v5-model.md`; `v5-model.md` wins over
`v4-final-model.md` and the rows of `v4-choices.md`, which hold where it is silent except on
what it removes. Nothing else in `docs/design/` is a specification of version 5.

## Decisions of the specification

"Status" is that of `v5-model.md`: kept (as in v4), changed, new, open (settled on the gate,
section 8 of the specification).

| # | Decision | Status | Source in `v5-model.md` |
| --- | --- | --- | --- |
| S1 | The wage is the numéraire; capital valued at 1 for the whole run; uc = ucs + κ/T | Kept | §2, Setting |
| S2 | r̄ = 0.16; initial menu C, D1, D2 of Shaikh's table; initial price 100; the scaled menu goes | Kept | §2, Setting |
| S3 | Demand exogenous and constant, D = 340/383 of initial capacity; growth goes | Kept | §2, Setting |
| S4 | Thirty firms, five for each pair (technique, label), 6, 6 and 7 plants, ages staggered | Changed (was 6) | §2, Setting |
| S5 | Plant capacity 20, life T = 10, straight-line depreciation whether it runs or not | Kept | §2, Setting |
| S6 | A share 0.4 of a positive profit is paid out; the rest joins the funds | Changed (was 0.5) | §2, Setting |
| S7 | All cash sums to zero every period | Kept | §2, Setting |
| P1 | After a shortage: the next higher rival price, or a rise of 0.25 × the excess-demand share | Kept | §2, Step 1 |
| P2 | Otherwise follow the lowest rival price down, never below the unit cost of the best plant | Kept | §2, Step 1 |
| P3 | Undercut by 2 % with spare capacity and a unit cost below the visible cost of a rival posting the lowest price; option `knowledge` = true, published (default), none | Changed | §2, Step 1 |
| D1 | Replicator on 1/p, χ = 1 | Kept; χ fixed | §2, Steps 2 and 3 |
| D2 | Sales up to 1.2 × normal capacity; one re-allocation; the rest lost | Kept | §2, Steps 2 and 3 |
| R1 | A plant leaves at age T | Kept | §2, Step 4 |
| R2 | A plant leaves after 2 periods with its owner's price below its operating cost | Open | §2, Step 4; §8 |
| R3 | A plant leaves after 2 periods without output | Open | §2, Step 4; §8 |
| R4 | The reserve joins the funds if new plants earned r̄ that period or no plant is in the window, else is paid out as far as cash allows; option `reserve` = conditional (default), flow, all_funds | Kept, as a device | §2, Step 4 |
| R5 | The book value left is written off | Kept | §2, Step 4 |
| T1 | Marx-biased designs, π = 0.2, A = 0.05, β = 1.5, σ = 0.8; `tech_change` = none kept for the gate | Kept | §2, Step 5 |
| T2 | A design is kept if the firm's rule prefers it; public 2 periods after its first plant runs | Kept | §2, Step 5 |
| T3 | The rule that differs: argmin ucs + (1/T + h) κ, h = 0 or the best rate on the menu at p^e | Kept | §2, Step 5 |
| T4 | Evaluation price: own price (λ = 0); λ = 1 is the treatment of E3 | Kept | §2, Step 5 |
| T5 | Retained earnings, whole plants, as far as in cash; delivery next period; the accelerator goes | Kept | §2, Step 5 |
| X1 | Exit with a share below 1 % or no capacity, while two remain | Kept | §2, Step 6 |
| X2 | At most one entrant a period, probability min(1, 5 (r_new − r̄)/r̄) | Kept | §2, Step 6 |
| X3 | The entrant posts 2 % below the lowest price or its unit cost; half the mean capacity; its own rule on the public menu | Kept | §2, Step 6 |
| X4 | The entrant's label copied from an incumbent drawn by share, flipped with probability 0.02 | Open | §2, Step 6; §8 |
| Rm | Removed: `normal_price`, `systematic`, `universal`, the monopoly cap and the rise of 3 %; the floor options; scrapping on unit cost; `reserve` = always, never; the accelerator; the neutral and categories sets; the scaled menu and every r̄ but 0.16; demand growth; bankruptcy | — | §2, end |
| Pa | The parameters of section 3; options left: `knowledge`, `reserve`, `tech_change`, `lam`, `public_lag`, `u_max`, `entry_price`, `entry_label`, `firms_per_pair`, and the switches of R2 and R3 until section 8 | — | §3 |
| Me | Six measures added to the run row: the price of production of R at the end, the rate at the initial price, the rate net of write-offs by label, the hurdle at orders, the expected rate, the reversion | New | §4 |
| G | The gate: six lines on periods 20–199, 50 seeds, both single-rule populations; holds at 9 seeds of 10 in both; read without (E0a) and with (E0b) technical change; nothing else read if it fails | New | §5 |
| H | Hypotheses H1, H2, H3, H5a, H5b, H6a, H6b, H7 and their predictions; H4 dropped, H1′ merged into H1 | — | §6 |
| E | E0a, E0b, E1, E2, E3, E6, E7, the robustness checks, the screening (last, dropped if time is short); seeds from 10,000; beyond drift by disjoint Wilson intervals | — | §7 |
| O | The open rules settled on the gate alone, in the order R3, R2, X4, before any mixed population | — | §8 |
| Q1 | Bias of the main specification: E1 and E7 are run at β = 1.5 and 0.5, so either can lead | For the group | §9 |
| Q2 | H7 is a headline with H1 | For the group; proposed | §9 |
| Q3 | Tolerances of the gate: 10 % | For the group; proposed | §9 |
| Q4 | The 4 to 6 % of demand lost with technical change: accepted and reported | For the group; proposed | §9 |

## Readings taken where the specification is silent

The gaps of section 14 of `v5-plan.md`, decided on 14 November 2026 before any code
changed. Each takes the reading closest to v4 or to the pilot scripts.

| # | What | Why | Date |
| --- | --- | --- | --- |
| 1 | The stage-2 test compares every column of the stored v4 table, exactly; columns added later are not compared | The specification adds measures that the reference cannot hold | 14 Nov |
| 2 | `knowledge` = none keeps spare capacity as a condition of the cut | v4's normal-price rule and the pilot (`entitled_own`) | 14 Nov |
| 3 | Published = not on the waiting list: the initial techniques and every design that has joined the public menu, even if dropped from its frontier | The pilot's `visible_cost` | 14 Nov |
| 4 | With several rivals at the lowest price, an edge over one of them is enough | v4's cost edge (`max` over them) | 14 Nov |
| 5 | Under `flow` and `all_funds` an initial firm's cash joins its funds; `flow` reads last period's r_new, `all_funds` this period's at step 5; undefined r_new counts as earning r̄; `all_funds` pays out min(funds, cash) | The pilot (`v5_newgate.py`) | 14 Nov |
| 6 | Write-offs are the book value of plants that leave at step 4, not of plants leaving with an exiting firm | v4 | 14 Nov |
| 7 | The hurdle and the expected rate at orders are weighted by plants bought, an entrant's included | v4's count of `orders` | 14 Nov |
| 8 | G2 on pairs of consecutive periods in the window with r_new defined; undefined (fails) with fewer than 3 pairs or no spread | The pilot, made explicit | 14 Nov |
| 9 | G3's crossings counted as in v4 | v4's `crossings` | 14 Nov |
| 10 | G4's industry rate is the mean over periods of the period's rate | The pilot | 14 Nov |
| 11 | G5 reads capacity in operation at step 3; G6 capacity after step 6 of the last period | v4 | 14 Nov |
| 12 | "Within 10 %" includes the bound; "9 of 10" is 45 of 50 | v4 | 14 Nov |
| 13 | R2's 1 % is capacity retired on cost over capacity retired, pooled over E0a and E0b and both populations | The plain reading | 14 Nov |
| 14 | X4: if the gate fails with the even draw, the draw by share stays the default and the even draw is the robustness check | "Otherwise the reverse" | 14 Nov |
| 15 | E6: 29 residents and one mutant, 6 plants each on D1, one firm per pair, μ = 0 | v4's invasion cell at 30 firms | 14 Nov |
| 16 | E3's λ = 0 at 200 periods is E1's baseline | It is the same cell | 14 Nov |
| 17 | E2 reruns β = 0.5 at 200 seeds | The table of section 7 | 14 Nov |
| 18 | Robustness: 6 firms = one per pair, 60 = ten per pair (50 seeds); no overtime = u_max 1; the X4 alternative is added | The table of section 7 and §8 | 14 Nov |
| 19 | The screening: v4's ranges, χ 0.25–1 on a log scale, outcomes as v4 plus `pop_end`, seeds from 10,000 | v4's Morris | 14 Nov |
| 20 | Every firm still takes four uniforms and one normal a period | Streams, and the reference, as v4 | 14 Nov |
| 21 | r̄ stays a field with the one value 0.16 | Not an option | 14 Nov |
| 22 | The rate at the initial price reads `initial_price` and R at step 3 of the last period | — | 14 Nov |
| 23 | Equation files cite `v5-model.md` and a section; a formula only v4 states also names `v4-final-model.md` | The rule of v4, moved to v5 | 14 Nov |
| 24 | If stage 5 removes a switch, the reference test is retired and replaced by the table of the frozen model for seeds 0 to 4 | v4's behaviour is then not in the code | 14 Nov |
| 25 | The speed rule is 1 s a run at the baseline | Thirty firms; the specification expects about five times v4 | 14 Nov |
| 26 | The run viewer stays, outside the model, with the options of version 5 | An analysis tool | 14 Nov |

## Outcomes of the open rules

Filled in stage 5, with the counts, before any mixed population is run.

| Rule | Reading | Counts | Outcome | Date |
| --- | --- | --- | --- | --- |
| R3, idle scrapping | E0a and E0b without R3 (experiment `R3`, seeds 10,000 to 10,049) | Seeds passing every line, all unit-cost and all profit-rate: E0a 49 and 50, E0b **25 and 3**. Without R3, E0b fails G1 (26, 3), G2 (27, 4), G3 (48, 21) and G5 (29, 7) | The gate does not hold: **R3 stays**. Its switch leaves the code; the rule is always on | 14 Nov |
| R2, scrapping below operating cost | E0a and E0b without R2, on the model step 1 leaves (R3 kept): experiment `R2`. Retirements by reason pooled over E0 (R2 and R3 on), `experiments/open_rules.py` | Gate without R2: E0a 46 and 50, E0b 46 and 48, the counts of E0 line by line. Share of capacity retired on cost with R2: **0.0000** in each of the four groups (age 0.83, idle 0.17 pooled); the runs without R2 are identical to those with it | The gate holds and fewer than 1 % of retirements come from R2: **R2 is removed**, with its switch, its equation and its counter. R2 never acts because a firm's price never falls below the unit cost of its best plant, which is above the operating cost of every plant it owns | 14 Nov |
| X4, the entrant's label | E0a and E0b with the incumbent drawn evenly, on the model steps 1 and 2 leave: experiment `X4` | E0a 46 and 50, E0b 46 and 48, the counts of `R2` line by line. In a control both labels follow one rule, so the label an entrant copies changes no rule and the gate cannot tell the two draws apart: the runs are the same | The gate holds: **the even draw becomes the default**, the draw by share a robustness check (cell `entry_label_share`) | 14 Nov |

**The frozen model** (tag `v5-frozen`): R3 always on, R2 removed, `entry_label` = even by
default. The reference test of v4 still holds: R2 never acted in v4's tables either (their
column `cap_retired_cost` is zero throughout), so the test compares every column but that
one, and reading 24 is not needed.

## Open

The four points of section 9 of the specification wait for the group; none blocks the build.

## Departures from the specification

| What | Why | Date |
| --- | --- | --- |
| G5 loses its ceiling: the line holds when demand lost is at most 0.10 and mean capacity over demand is at least 0.9. Capacity over demand, its mean and its range, is still reported beside the gate | Decided by Ugo after the read of stage 4 (`v5-plan.md`, section 15): the overcapacity of the industry without technical change is admissible. With the ceiling of 1.2, E0a failed in the all-unit-cost population (35 of 50), 14 seeds on capacity (1.21 to 1.36). The ceiling was a convention of the group with no source (`v5-model.md`, section 5). This change was decided knowing that it makes E0a's verdict turn; no share won had been computed | 14 Nov |
