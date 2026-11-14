"""The retirements of a gate experiment by reason, pooled over its runs (v5-model.md,
section 8, step 2; v5-choices.md, reading 13).

    python3 -m experiments.open_rules R3 [--jobs 10]

It runs the cells of the experiment in their populations on the seeds of the harness and
prints, by cell and population and pooled over them, the capacity retired by age, on cost
(R2) and idle (R3), as shares of the capacity retired. The share on cost decides step 2:
R2 is removed if it is below 1 % and the gate holds without it.
"""
import argparse
import multiprocessing
import os
from dataclasses import replace
from math import fsum

from experiments.cells import EXPERIMENTS, SEED_START
from experiments.populations import POPULATIONS
from model.model import run
from parameters import Parameters

REASONS = ("age", "cost", "idle")


def retired(task: tuple) -> tuple:
    """The capacity retired over one run, in total and by reason."""
    cell, population, overrides, seed = task
    params = replace(Parameters(), **overrides, **POPULATIONS[population])
    rows = run(params, seed).rows
    # A reason the model no longer has (R2 after stage 5) retires nothing.
    totals = {reason: fsum(row.get("cap_retired_" + reason, 0.0) for row in rows)
              for reason in REASONS}
    totals["all"] = fsum(row["cap_retired"] for row in rows)
    return cell, population, totals


def pooled(results: list, keep) -> dict:
    """The shares of the capacity retired by reason, over the results that keep selects."""
    # The runs of the selection.
    chosen = [totals for cell, population, totals in results if keep(cell, population)]
    every = fsum(totals["all"] for totals in chosen)
    return {reason: fsum(totals[reason] for totals in chosen) / every for reason in REASONS}


def main(name: str, jobs: int) -> list:
    experiment = EXPERIMENTS[name]
    tasks = [(cell, population, spec["overrides"], seed)
             for cell, spec in experiment.items() for population in spec["populations"]
             for seed in range(SEED_START, SEED_START + spec["seeds"])]
    with multiprocessing.get_context("spawn").Pool(jobs) as pool:
        results = pool.map(retired, tasks, chunksize=4)
    groups = sorted({(cell, population) for cell, population, _ in results})
    for cell, population in groups:
        shares = pooled(results, lambda c, q: (c, q) == (cell, population))
        print(f"{cell:6s} {population:16s} " + "  ".join(f"{reason} {shares[reason]:.4f}"
                                                         for reason in REASONS))
    shares = pooled(results, lambda c, q: True)
    print("pooled                  " + "  ".join(f"{reason} {shares[reason]:.4f}"
                                                 for reason in REASONS))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("experiment", choices=sorted(EXPERIMENTS))
    parser.add_argument("--jobs", type=int, default=os.cpu_count())
    arguments = parser.parse_args()
    main(arguments.experiment, arguments.jobs)
