# CLAUDE.md

Version 5 of the group's agent-based model (M2 EPOG, MIP1): one industry in which firms that
choose techniques by the lowest unit cost (Shaikh, h = 0) compete with firms that choose by the
highest profit rate at an evaluation price (the criterion of Okishio's theorem). One model,
one closure (r̄ = 0.16 given), thirty firms. It is built from the code of version 4 by
deletion, then by change. Version 4 is in `../ABM-v4`, version 3 in `../ABM-v3` and version 2
in `../ABM-sources`; all are read-only.

## Authority

- The specification is `docs/design/v5-model.md`. Where it is silent,
  `docs/design/v4-final-model.md` and the rows of `docs/design/v4-choices.md` hold, except on
  what it removes.
- `docs/design/v5-choices.md` is the register: a row of it wins over the specification.
  `docs/design/v5-plan.md` says how each rule is built, in which stage, and how each
  hypothesis is read. Everything else in `docs/design/` is a record of versions 2 to 4.
- Any departure goes into the last table of `v5-choices.md` (what, why, date) before the
  code changes; never diverge silently.
- Section 6 of the specification and section 10 of the plan (the predictions and how they
  are read) are not edited once stage 6 has started. Results go in `docs/results/`.

## Rules for the build

- **Neutrality.** The label is read only to look up the rule and in inheritance at entry; a
  rule only to look up the hurdle. Ties are never broken by a firm's place or serial number.
  The label-swap and firm-order tests pass at every level of every option.
- **Nothing outside the specification.** No option, parameter or measure it does not list.
  No debt, interest or bankruptcy, no demand growth, no other price rule, no accelerator, no
  scaled menu, no other r̄.
- **Rules as options, not patches.** A rule that varies is chosen in one place by a field of
  `Parameters`. No experiment replaces a function of the model.
- **Names of files.** Equation files are `equations/<step>_<equation>.py`, where `<step>` is
  `setup`, `pricing`, `demand`, `accounts`, `scrapping`, `investment`, `entry`, or `common`
  for a definition several steps use. Test files carry the step's name.
- **Equations are pure functions**: no state, no random draw. What moves cash, plants or firms
  is a transaction in `markets/`.
- **Simultaneous moves.** Every step computes all firms from the state at the start of the
  step. Sums over firms or plants use `math.fsum`.
- **Randomness.** One stream per firm and one for the industry, from
  `numpy.random.SeedSequence(seed)`; no other source. Seeds 0 to 99 are for tests; every
  experiment uses seeds from 10,000.
- **Money.** Every flow of cash goes through `markets.payments.pay`; all cash, the rest of the
  economy included, sums to zero in every period, and `check` asserts it.
- **Constants.** Every constant of the model is in `parameters.py`.
- **Python.** The model, the harness and the tests run on `python3` (3.12 or later) with numpy
  alone. The figures need matplotlib, in `../ABM-sources/.venv/bin/python`.
- **Speed.** A run at the baseline takes at most 1 s; profile only if it is slower.
- **Commits.** One commit at the end of each stage on branch `v5`; never push.

## Readability comes before the line count

The model code is `parameters.py`, `run.py`, `equations/`, `markets/` and `model/`.
`tests/test_budget.py` and `tests/test_readability.py` enforce what a machine can check.

- At most 1,000 lines, counted without blank lines, comment lines and docstrings. No line is
  saved at the cost of a name, a step or a comment.
- A comprehension that filters, a sort key or a `lambda` has a comment line above its
  statement that says in plain words what it selects and why.
- No statement does two things: no `a, b = x, y`, no `;`, no conditional expression inside a
  call.
- A step function reads top to bottom like its rules in section 2 of the specification, one
  stage a block, each block opened by a comment.
- Names say what a thing is in the model's words. A name of one letter is a symbol of the
  specification or a loop index: `p` (the parameters), `c`, `z`, `t`, `u`, `i`, `j`, `k`, `n`.
- Each equation file opens with its formula and its source: `v5-model.md` and a section.
- Lines of at most 100 characters.

## Commands

```bash
python3 -m unittest discover -s tests            # every test; test_budget prints the line count
python3 run.py 7                                 # one run -> outputs/periods.csv, run.csv
python3 -m experiments.harness E0 --jobs 10      # outputs/E0/runs.csv, cells.csv; --resume
python3 -m experiments.gate outputs/E0           # E0a and E0b line by line; status 1 if not
python3 -m experiments.harness E1 --jobs 10 --resume
python3 -m experiments.morris --jobs 10          # outputs/morris/; numpy alone
python3 -m experiments.read_v5                   # the tables of docs/results/v5-results.md
python3 -m experiments.show_run --seed 7 knowledge=none population=all_unit_cost
../ABM-sources/.venv/bin/python -m figures.fig2_typical_run 10000
```

The harness starts its workers by `spawn`: call it from a module or a script file with a
`__main__` guard, never from a script on standard input.

## Where the build stands

Stages 0 to 4 are done; **the gate does not hold at the baseline, so the build stopped
there**, as the planning prompt says. Stages 0 to 3: the plan and the register; the v4
reference (`tests/fixtures/`, reproduced exactly under `knowledge` = true, one firm per
pair, a payout of 0.5); the deletion; `knowledge`, 30 firms and a payout of 0.4, the
`reserve` levels `flow` and `all_funds`, the six measures. Stage 4: the gate as columns of
the run row and `experiments/gate.py`. On seeds 10,000 to 10,049 E0b holds (46 and 48 of
50) and E0a does not (35 and 46): in the all-unit-cost population 14 seeds have capacity
above 1.2 times demand (G5) and 4 too few price crossings (G3). The read is in section 15
of `docs/design/v5-plan.md`. Stages 5 to 7 wait for the group's decision on the gate.
