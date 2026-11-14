"""Prices, costs and innovation, for the brief on the price of production.

    python3 docs/results/scripts/brief_prices.py [--seeds 100] [--jobs 4]

The script steps the model as the run viewer does (model.build, then scheduler.STEPS and
close_period) and reads the industry between two steps. It replaces no function of the model
and changes no parameter beyond those of each block.

For every period it records the industry's price (posted prices weighted by sales), the
regulating technique R (the lowest unit cost in operation), its unit cost uc_R, its capital per
unit kappa_R and its price of production uc_R + rbar kappa_R. For every design a firm keeps it
records what the design does to the unit cost and to the price of production, against the
technique it was drawn from (the firm's best before the draw, recomputed with the model's own
equations just before step 5).

Writes into docs/results/tables/:
    brief_run_seed0.csv   the default cell, seed 0, period by period
    brief_paths.csv       mean over seeds, period by period, for every block
    brief_end.csv         the last period, mean and 95 % interval over seeds, for every block
    brief_designs.csv     the designs kept, by block, label and window of periods

The raw tables of every block are kept in outputs/complementary/brief/; a block already
there is not run again, so the script can be run in several goes (--budget).
"""
import argparse
import pathlib
import sys
from dataclasses import replace
import time
from math import sqrt
from multiprocessing import Pool

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from equations.common_hurdle import evaluation_price, hurdle    # noqa: E402
from equations.common_regulating_price import price_of_production  # noqa: E402
from equations.common_technique_choice import choose_technique  # noqa: E402
from equations.common_unit_cost import unit_cost                # noqa: E402
from experiments.populations import POPULATIONS                 # noqa: E402
from model.model import build                                   # noqa: E402
from model.scheduler import STEPS, close_period, invest         # noqa: E402
from parameters import Parameters                               # noqa: E402

TABLES = ROOT / "docs" / "results" / "tables"

# Each block: its parameter overrides (a population is a set of overrides too).
BLOCKS = {f"beta_{b:g}": {"bias": b} for b in (0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0)}
BLOCKS.update({
    "neutral": {"tech_change": "neutral"},
    "no_draws": {"tech_change": "none"},
    "mixed_lam_1": {"lam": 1.0},
    "all_unit_cost": dict(POPULATIONS["all_unit_cost"]),
    "all_profit_rate_lam_0": dict(POPULATIONS["all_profit_rate"]),
    "all_profit_rate_lam_1": dict(POPULATIONS["all_profit_rate"], lam=1.0),
})


def run_traced(job):
    """One run, read period by period. Returns the period table and the designs kept."""
    block, seed = job
    p = replace(Parameters(), **BLOCKS[block])
    industry = build(p, seed)
    periods, designs = [], []
    for _ in range(p.periods):
        for step in STEPS:
            if step is invest:
                # Each firm's best technique and the length of its own menu, just before step 5.
                before = {}
                for firm in industry.firms:
                    menu = industry.public + firm.known
                    eval_price = evaluation_price(firm.price, industry.reg_price, p.lam)
                    h = hurdle(firm.rule, eval_price, menu, p.delta)
                    before[id(firm)] = (choose_technique(menu, h, p.delta), len(firm.known))
            step(industry)
            if step is invest:
                # A design a firm kept is the last entry of its own menu.
                for firm in industry.firms:
                    if id(firm) not in before:
                        continue
                    parent, known = before[id(firm)]
                    for design in firm.known[known:]:
                        designs.append({
                            "block": block, "seed": seed, "t": industry.time,
                            "label": firm.label, "rule": firm.rule,
                            "d_uc": unit_cost(design.ucs, design.kappa, p.delta)
                            - unit_cost(parent.ucs, parent.kappa, p.delta),
                            "d_pp": price_of_production(design.ucs, design.kappa, p.delta, p.rbar)
                            - price_of_production(parent.ucs, parent.kappa, p.delta, p.rbar),
                            "parent_ratio": parent.ucs / parent.kappa,
                        })
        # The end of the period completes its two rows; time moves on.
        close_period(industry)
        # The industry's price: the two labels' prices weighted by their sales.
        rows = industry.rows[-2:]
        sold = sum(row["sales"] for row in rows)
        price = (sum(row["price"] * row["sales"] for row in rows if row["sales"] > 0) / sold
                 if sold > 0 else None)
        reg = industry.reg
        periods.append({
            "block": block, "seed": seed, "t": industry.time - 1, "price": price,
            "reg_price": industry.reg_price,
            "uc_R": unit_cost(reg.ucs, reg.kappa, p.delta),
            "ucs_R": reg.ucs, "kappa_R": reg.kappa, "rk_R": p.rbar * reg.kappa,
            "r_new": industry.r_new,
            "share_uc": next((row["share_end"] for row in rows if row["label"] == "shaikh"), None),
        })
    return periods, designs


def interval(values):
    """Mean and normal 95 % interval of a mean over seeds."""
    values = np.asarray([v for v in values if v is not None and np.isfinite(v)], dtype=float)
    mean = values.mean()
    half = 1.96 * values.std(ddof=1) / sqrt(len(values)) if len(values) > 1 else 0.0
    return mean, mean - half, mean + half


RAW = ROOT / "outputs" / "complementary" / "brief"


def run_blocks(blocks, seeds, jobs, budget):
    """The runs of each block, kept as raw tables in outputs/complementary/brief/; a block
    already there is not run again. Stops before a block once `budget` seconds have passed."""
    RAW.mkdir(parents=True, exist_ok=True)
    started = time.time()
    for block in blocks:
        target = RAW / f"{block}_periods.csv.gz"
        if target.exists():
            continue
        if time.time() - started > budget:
            print("budget spent: run again to go on")
            return False
        with Pool(jobs) as pool:
            results = pool.map(run_traced, [(block, seed) for seed in range(seeds)], chunksize=4)
        designs = pd.DataFrame([row for _, rows in results for row in rows])
        designs.to_csv(RAW / f"{block}_designs.csv.gz", index=False)
        pd.DataFrame([row for rows, _ in results for row in rows]).to_csv(target, index=False)
        print(block, seeds, "seeds,", len(designs), "designs kept")
    return True


def read_or_none(file):
    """A raw table, or None when it is empty."""
    try:
        return pd.read_csv(file)
    except pd.errors.EmptyDataError:
        return None


def aggregate():
    """The tables of the brief, from the raw tables."""
    periods = pd.concat([pd.read_csv(file) for file in sorted(RAW.glob("*_periods.csv.gz"))])
    # A block without technical change keeps no design: its file is empty.
    designs = pd.concat([read_or_none(file) for file in sorted(RAW.glob("*_designs.csv.gz"))])

    TABLES.mkdir(parents=True, exist_ok=True)
    # The default cell, seed 0, period by period.
    one = periods[(periods.block == "beta_1.5") & (periods.seed == 0)]
    one.drop(columns=["block", "seed"]).to_csv(TABLES / "brief_run_seed0.csv", index=False)

    # Means over seeds, period by period.
    paths = (periods.groupby(["block", "t"])[["price", "reg_price", "uc_R", "rk_R", "kappa_R",
                                              "r_new"]].mean().reset_index())
    paths.to_csv(TABLES / "brief_paths.csv", index=False)

    # The last period: mean and interval over seeds; the lowest mean of the price of production
    # over the run and when it is reached; the price over the price of production over the run.
    end = []
    last = periods.t.max()
    for block, group in periods.groupby("block"):
        final = group[group.t == last]
        path = paths[paths.block == block].set_index("t").reg_price
        row = {"block": block, "seeds": final.seed.nunique()}
        for column in ("reg_price", "uc_R", "rk_R", "kappa_R", "price"):
            mean, low, high = interval(final[column])
            row.update({column: mean, column + "_low": low, column + "_high": high})
        row["reg_price_min"] = path.min()
        row["reg_price_min_t"] = int(path.idxmin())
        ratio = (group.price / group.reg_price).replace([np.inf, -np.inf], np.nan)
        row["price_over_reg"] = ratio.mean()
        # How often the regulating unit cost and price of production rise when R changes.
        group = group.sort_values(["seed", "t"])
        d_uc = group.groupby("seed").uc_R.diff()
        d_pp = group.groupby("seed").reg_price.diff()
        changed = d_uc.abs() > 1e-12
        row["periods_R_changes"] = changed.mean()
        row["uc_R_up_share"] = (d_uc[changed] > 1e-12).mean()
        row["pp_R_up_share"] = (d_pp[changed] > 1e-12).mean()
        end.append(row)
    pd.DataFrame(end).to_csv(TABLES / "brief_end.csv", index=False)

    # The designs kept: what they do to the unit cost and the price of production.
    designs["window"] = pd.cut(designs.t, [-1, 49, 149, 10_000],
                               labels=["t < 50", "50 <= t < 150", "t >= 150"])
    designs["both_fall"] = (designs.d_uc < 0) & (designs.d_pp < 0)
    designs["uc_falls_pp_rises"] = (designs.d_uc < 0) & (designs.d_pp >= 0)
    designs["uc_rises"] = designs.d_uc >= 0
    columns = dict(kept=("d_uc", "size"), both_fall=("both_fall", "mean"),
                   uc_falls_pp_rises=("uc_falls_pp_rises", "mean"),
                   uc_rises=("uc_rises", "mean"), mean_d_uc=("d_uc", "mean"),
                   mean_d_pp=("d_pp", "mean"), parent_ratio=("parent_ratio", "mean"))
    by_window = designs.groupby(["block", "rule", "window"], observed=True).agg(**columns)
    whole = designs.groupby(["block", "rule"], observed=True).agg(**columns).reset_index()
    whole["window"] = "all"
    pd.concat([whole, by_window.reset_index()]).to_csv(TABLES / "brief_designs.csv", index=False)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", type=int, default=100)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--blocks", nargs="*", default=list(BLOCKS))
    parser.add_argument("--budget", type=float, default=1e9,
                        help="seconds after which no new block is started")
    args = parser.parse_args()
    if run_blocks(args.blocks, args.seeds, args.jobs, args.budget):
        aggregate()
        print("tables written")


if __name__ == "__main__":
    main()
