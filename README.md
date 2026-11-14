# Real competition ABM, version 5: the unit-cost rule against the profit-rate rule

An agent-based model of one industry in which firms that choose techniques by the lowest unit
cost (Shaikh) compete with firms that choose by the highest profit rate at an evaluation price
(the criterion of Okishio's theorem). Group project, M2 EPOG, MIP1 (Funalot & Bassi), built on
the course template
[pierrefunalot/EPOG_MIF_SIMPLE_ABM](https://github.com/pierrefunalot/EPOG_MIF_SIMPLE_ABM).

Version 5 is one model with one closure: one industry of a larger economy, the general rate of
profit given (r̄ = 0.16), thirty firms, one price rule, one investment rule, one innovation
set. It is built from the code of version 4 by deletion, then by three changes of behaviour
(firms read rivals' costs on published techniques, thirty firms, a payout of 0.4), six new
measures and a stricter gate. It is written for a reader: at most 1,000 lines of model code,
comments and docstrings excluded.

- Specification: `docs/design/v5-model.md`.
- Decisions, readings and departures: `docs/design/v5-choices.md`.
- Files, interfaces, tests, stages and how each hypothesis is read: `docs/design/v5-plan.md`.
- Why the baseline is what it is: `docs/literature/2026-11-13_baseline-literature-review.md`.
- Results: `docs/results/v5-results.md` (stage 7).
- Rules for the build: `CLAUDE.md`.

The other files of `docs/design/` and `docs/results/` are the records of versions 2 to 4.

## The model in one equation

Two rules choose a technique j = (ucs, κ), operating cost and capital per unit of normal
output, by the same line and differ only by the hurdle h:

```text
j* = argmin over the menu of  ucs + (δ + h) κ
h  = 0                                          unit-cost rule
h  = max(0, best rate on the menu at p^e)       profit-rate rule
p^e = (1 − λ) own price + λ price of production of the regulating technique
```

A period opens with the deliveries and has six steps: pricing, demand, production and
accounts, scrapping (and the reserve), technical change and investment, entry and exit.

## Install and test

Python 3.12 or later. The model, the harness and the tests need only numpy:

```bash
python3 -m unittest discover -s tests
python3 run.py                # one run at the baseline -> outputs/periods.csv, run.csv
python3 -m experiments.harness E0 --jobs 10      # outputs/E0/runs.csv and cells.csv
python3 -m experiments.gate outputs/E0           # do E0a and E0b hold, line by line?
python3 -m experiments.harness E1 --jobs 10 --resume
python3 -m experiments.morris --jobs 10          # the screening
python3 -m experiments.show_run --seed 7 knowledge=none
```

The figures need matplotlib:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m figures.fig2_typical_run 10000
```

## Layout

```text
parameters.py     every parameter, constant and option
equations/        one rule per file, pure functions, named <step>_<equation>.py
markets/          the transactions: payments, goods, plants, entry and exit
model/            entities.py, model.py (the industry at t = 0, one run), scheduler.py (the
                  period: STEPS and close_period), outputs.py (the tally, the period table)
run.py            one run at the baseline
experiments/      summary.py (the run row, with the gate), cells.py, populations.py,
                  stats.py, harness.py, gate.py, show_run.py (the viewer), morris.py
figures/          style.py and one script per exhibit
tests/            one test file per step; test_budget.py and test_readability.py
docs/design/      the specification of version 5 and the records of versions 2 to 4
```
