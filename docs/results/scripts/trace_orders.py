"""What each label orders, when, and what its plants then earn (complementary analysis of
10 November 2026, docs/results/v4-results-full.md, sections on H5 and H6).

    python3 docs/results/scripts/trace_orders.py [--seeds 200] [--jobs 4]

The script steps the model as the run viewer does (model.build, then scheduler.STEPS and
close_period) and reads the firms between two steps. It replaces no function of the model
and draws no random number: the period table of a traced run is that of model.run.

For every plant ordered at step 5 or brought by an entrant at step 6 it records the label,
the hurdle of the firm, the phase of the price cycle (the sales-weighted price above or
below the price of production of the regulating technique), the technique against the one
the unit-cost rule would have chosen on the same menu, the rate the plant was expected to
earn at the firm's evaluation price, and the rate it realised over its life.

Output, in outputs/complementary/trace/:
  orders.csv   one row per cell, seed, label, kind (order or entry) and phase: sums
  hurdles.csv  one row per cell, label and kind: the plants ordered by bin of the hurdle
"""
import argparse
import pathlib
import sys
from dataclasses import replace
from math import fsum
from multiprocessing import Pool

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from equations.common_hurdle import evaluation_price            # noqa: E402
from equations.common_technique_choice import choose_technique  # noqa: E402
from equations.common_unit_cost import unit_cost                # noqa: E402
from experiments.harness import write_csv                       # noqa: E402
from model.model import build                                   # noqa: E402
from model.scheduler import (STEPS, close_period, enter_and_exit, invest,  # noqa: E402
                             produce_and_account)
from parameters import Parameters                               # noqa: E402

CELLS = {
    "cost_edge_lam_0": {},
    "cost_edge_lam_0.5": {"lam": 0.5},
    "cost_edge_lam_1": {"lam": 1.0},
    "systematic_lam_0": {"pricing": "systematic"},
    "systematic_lam_1": {"pricing": "systematic", "lam": 1.0},
    "universal_lam_0": {"pricing": "universal"},
    "universal_lam_1": {"pricing": "universal", "lam": 1.0},
    "accelerator": {"investment": "accelerator"},
    "beta_0.5": {"bias": 0.5},
    "beta_3": {"bias": 3.0},
    "beta_6": {"bias": 6.0},
    "neutral": {"tech_change": "neutral"},
    "private_designs": {"public_lag": None},
}
SUMS = ("plants", "hurdle", "hurdle_sq", "premium", "capital_saved", "rate_at_reg_price",
        "dearer", "expected", "capital_time", "expected_capital_time", "profit")
BIN = 0.02
BINS = 50


def record(firm, industry, ratio, kind: str, menu: list) -> dict:
    """What is read about the plants a firm has just ordered, all of one technique."""
    p = industry.params
    technique = firm.pending_plants[0].technique
    cheapest = choose_technique(menu, 0.0, p.delta)
    cost = unit_cost(technique.ucs, technique.kappa, p.delta)
    lowest = unit_cost(cheapest.ucs, cheapest.kappa, p.delta)
    # An entrant judges with the lowest posted price as its own; its price is already cut.
    eval_price = evaluation_price(firm.price, industry.reg_price, p.lam)
    expected = (eval_price - cost) / technique.kappa
    if firm.rule == "profit_rate":
        expected = firm.hurdle
    return {
        "label": firm.label, "kind": kind, "boom": ratio is not None and ratio > 1.0,
        "hurdle": firm.hurdle, "premium": cost / lowest - 1.0,
        "capital_saved": 1.0 - technique.kappa / cheapest.kappa,
        "rate_at_reg_price": (industry.reg_price - cost) / technique.kappa,
        "dearer": technique is not cheapest, "expected": expected,
        "plants": list(firm.pending_plants), "profit": 0.0, "periods": 0,
    }


def trace(task: tuple) -> tuple:
    """One run: the sums by (label, kind, phase) and the histogram of hurdles at order."""
    cell, overrides, seed = task
    p = replace(Parameters(), **overrides)
    industry = build(p, seed)
    records = []
    owner = {}
    for _ in range(p.periods):
        known = set()
        ratio = None
        for step in STEPS:
            if step is enter_and_exit:
                known = {firm.id for firm in industry.firms}
            step(industry)
            if step is produce_and_account:
                sold = fsum(firm.sales for firm in industry.firms)
                if sold > 0.0 and industry.reg_price > 0.0:
                    price = fsum(firm.price * firm.sales for firm in industry.firms) / sold
                    ratio = price / industry.reg_price
                # The profit of every plant in operation that was ordered during the run.
                for firm in industry.firms:
                    for plant in firm.plants:
                        entry = owner.get(id(plant))
                        if entry is not None:
                            entry["profit"] += plant.profit / len(entry["plants"])
                            entry["periods"] += 1.0 / len(entry["plants"])
            if step is invest:
                for firm in industry.firms:
                    if firm.pending_plants:
                        entry = record(firm, industry, ratio, "order",
                                       industry.public + firm.known)
                        records.append(entry)
                        for plant in firm.pending_plants:
                            owner[id(plant)] = entry
            if step is enter_and_exit:
                for firm in industry.firms:
                    if firm.id not in known and firm.pending_plants:
                        entry = record(firm, industry, ratio, "entry", industry.public)
                        records.append(entry)
                        for plant in firm.pending_plants:
                            owner[id(plant)] = entry
        close_period(industry)

    sums = {}
    bins = {}
    for entry in records:
        plants = len(entry["plants"])
        cost = entry["plants"][0].cost
        # profit and periods are means over the plants of the order; back to totals.
        capital_time = cost * entry["periods"] * plants
        key = (entry["label"], entry["kind"], entry["boom"])
        row = sums.setdefault(key, dict.fromkeys(SUMS, 0.0))
        row["plants"] += plants
        row["hurdle"] += plants * entry["hurdle"]
        row["hurdle_sq"] += plants * entry["hurdle"] ** 2
        row["premium"] += plants * entry["premium"]
        row["capital_saved"] += plants * entry["capital_saved"]
        row["rate_at_reg_price"] += plants * entry["rate_at_reg_price"]
        row["dearer"] += plants * entry["dearer"]
        row["expected"] += plants * entry["expected"]
        row["capital_time"] += capital_time
        row["expected_capital_time"] += capital_time * entry["expected"]
        row["profit"] += entry["profit"] * plants
        counts = bins.setdefault((entry["label"], entry["kind"]), [0.0] * BINS)
        counts[min(BINS - 1, int(entry["hurdle"] / BIN))] += plants
    rows = [{"cell": cell, "seed": seed, "label": label, "kind": kind, "boom": int(boom), **row}
            for (label, kind, boom), row in sorted(sums.items())]
    return cell, rows, bins


def main(seeds: int, jobs: int) -> pathlib.Path:
    folder = ROOT / "outputs" / "complementary" / "trace"
    folder.mkdir(parents=True, exist_ok=True)
    tasks = [(cell, overrides, seed) for cell, overrides in CELLS.items()
             for seed in range(seeds)]
    rows = []
    histogram = {}
    with Pool(jobs) as pool:
        for cell, run_rows, bins in pool.imap(trace, tasks, chunksize=4):
            rows += run_rows
            for (label, kind), counts in bins.items():
                total = histogram.setdefault((cell, label, kind), [0.0] * BINS)
                for index, count in enumerate(counts):
                    total[index] += count
    write_csv(folder / "orders.csv", rows, ["cell", "seed", "label", "kind", "boom", *SUMS])
    table = [{"cell": cell, "label": label, "kind": kind,
              **{f"{index * BIN:.2f}": count for index, count in enumerate(counts)}}
             for (cell, label, kind), counts in sorted(histogram.items())]
    write_csv(folder / "hurdles.csv", table, list(table[0]))
    return folder


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--seeds", type=int, default=200)
    parser.add_argument("--jobs", type=int, default=4)
    arguments = parser.parse_args()
    print(main(arguments.seeds, arguments.jobs))
