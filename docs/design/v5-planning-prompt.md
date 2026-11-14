# Prompt for Claude Code: plan, build and run version 5

Paste everything below the line into Claude Code, started in `Projets/ABM-v5` (branch `v5`).

---

You are building version 5 of a group's agent-based model (M2 EPOG, course MIP1) and running
its experiments, unattended. Work through the stages below in order and do not wait for me
between them. Stop only where a stage says "stop".

## What to read first

1. `docs/design/v5-model.md`: the specification. It is the source of truth.
2. `docs/design/v4-final-model.md` and `docs/design/v4-choices.md`: they hold wherever the
   specification is silent, except on what it removes.
3. `CLAUDE.md`: the rules of the build of version 4. They all still apply (pure equations,
   transactions in `markets/`, simultaneous moves, one random stream per firm, money summing
   to zero, readability before the line count, at most 1,000 lines of model code, one commit
   a stage, never push), with version 5 in place of version 4.
4. `docs/literature/2026-11-13_baseline-literature-review.md`: why the baseline is what it is.
5. `docs/design/scripts/`: the pilot scripts. They patch version 4 in memory and show one
   way to write each new rule. They are a reference, not code to copy into the model.

## What you are making

One model with one closure, as section 2 of the specification says: the code of version 4
with its option table removed, three changes of behaviour (rivals' costs read on published
techniques, 30 firms, payout 0.4), six new measures, a new gate, and the experiments of
section 7.

The tree you start from is version 4 and it runs. Simplify it by deletion and then change
it; do not rebuild it from an empty tree.

## Rules for this run

- **Never diverge silently.** If the specification is ambiguous, incomplete or wrong, take
  the reading closest to version 4, write it in the last table of `docs/design/v5-choices.md`
  (what, why, date) before the code changes, and go on.
- **No rule is settled by looking at which label wins.** The open rules are settled on the
  gate alone, as section 8 says, before any mixed population is run.
- **The gate stops the run.** If E0a or E0b fails on your code at the baseline, do not run
  E1 to E7. Write what fails, with the counts line by line, and stop.
- **Predictions before results.** The predictions of section 6 are committed before
  stage 6 starts. Do not edit section 6 afterwards; results go in a separate document.
- **Seeds start at 10,000** for every experiment. Seeds 0 to 99 are for tests only.
- **Nothing outside the specification**: no option, parameter or measure it does not list.
- **Python 3.12 or later**, numpy alone for the model, the harness and the tests.

## Stages

**Stage 0, plan.** Write `docs/design/v5-plan.md`: the files that go, stay and change; the
interface of every new or changed function; the tests; the stages below with what each
commits. Create `docs/design/v5-choices.md` with one row per decision of the specification
and an empty table of departures. Rewrite `CLAUDE.md` and `README.md` for version 5. List
in the plan every gap you found in the specification and the reading you took. Commit.

**Stage 1, the reference.** Before changing any rule, store the period tables of version 4
at its defaults for seeds 0 to 4 as test fixtures. They are the reference of stage 2.
Commit.

**Stage 2, deletion.** Remove what the specification removes (end of its section 2), with
its parameters and tests. Keep `knowledge`, `firms_per_pair`, `payout` and the switches of
R2 and R3 as options. The test: with `knowledge = true`, one firm per pair and a payout of
0.5, the period table equals the stored reference, exactly, for seeds 0 to 4. Every
remaining test of version 4 passes. Commit.

**Stage 3, the three changes and the measures.** One at a time, each with its tests:
`knowledge` (three levels, section 2), the baseline of 30 firms and a payout of 0.4, the
`reserve` levels `flow` and `all_funds`, the six measures of section 4. The label-swap and
firm-order tests pass at every level of every option. The test of stage 2 still passes.
Commit.

**Stage 4, the gate.** Implement the six lines of section 5 as columns of the run row and
a script that says, line by line and by population, whether E0a and E0b hold. Run both at
the baseline on seeds 10,000 to 10,049. If either fails: stop, as above. Commit the code
and the read.

**Stage 5, the open rules.** Section 8, in its order, on the gate alone. Record each
outcome with its counts in `v5-choices.md`. Remove from the code the switch and the rule
that the outcome removes. Rerun E0a and E0b on the model that results: this is the frozen
model. If the gate no longer holds: stop. Tag the commit `v5-frozen`.

**Stage 6, the experiments.** E1, E2, E3, E6, E7 and the robustness checks of section 7,
with the harness, on 10 workers, resumable. Then the screening if everything before it ran
in under two hours. No run may fail silently: count and report errors by cell.

**Stage 7, the read.** Write `docs/results/v5-results.md`: for each hypothesis of section
6, the prediction, the result with its interval and its controls, and "met", "not met" or
"within drift". For H7 give the price of production at the end and the rate at the initial
price by population, and say it in the economic terms of section 6. Give the gate beside
every result. Say plainly where a result differs from the pilot. Redraw the figures of
version 4 that still apply, and one figure for E7 and one for H7. Commit.

## What to hand back

A short final message: whether the gate holds; the outcome of the three open rules; one
line per hypothesis; every departure you registered; what did not run and why; the commits
and the tag. Do not summarise the stages.
