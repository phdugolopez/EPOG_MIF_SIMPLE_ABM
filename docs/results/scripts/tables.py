"""Every number of the reports of 10 November 2026, recomputed from the run tables.

    python3 docs/results/scripts/tables.py

Reads outputs/<experiment>/runs.csv (the registered plan) and outputs/complementary/ (the
complementary runs and the traces), and writes one csv per table in docs/results/tables/.
Needs pandas and numpy. The share won, its Wilson interval and the verdict "beyond drift"
are those of experiments/stats.py; `z` is added: the share won of the mixed population
against the pooled share of the two controls, as a two-proportion z statistic.
"""
import math
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from experiments.stats import beyond_drift, wilson      # noqa: E402

OUTPUTS = ROOT / "outputs"
EXTRA = OUTPUTS / "complementary"
TABLES = ROOT / "docs" / "results" / "tables"
CONTROLS = (("all_unit_cost", "ctrl_uc"), ("all_profit_rate", "ctrl_pr"))
MEANS = ("cap_share_end", "ds_price", "ds_entry_exit", "ds_rationing", "dk_accumulation",
         "dk_entry", "dk_exit", "hurdle_okishio", "okishio_dearer", "rate_shaikh",
         "rate_okishio", "rate_gap", "lost_share", "kept_shaikh", "kept_okishio",
         "e0_leader", "e0_price", "e0_capacity", "e0_capacity_min", "e0_capacity_max",
         "e0_price_max", "e0_lines", "entries", "exits", "firms_end", "g_ucs", "g_kappa")
E0 = ("e0_pass", "e0_leader", "e0_price", "e0_crossings", "e0_capacity", "e0_capacity_min",
      "e0_capacity_max", "e0_r_new", "e0_rate_industry", "e0_lost", "e0_price_max",
      "e0_leader_ok", "e0_price_ok", "e0_crossings_ok", "e0_capacity_ok", "e0_r_new_ok",
      "e0_lost_ok")


def load(name: str, folder: pathlib.Path = OUTPUTS) -> pd.DataFrame:
    runs = pd.read_csv(folder / name / "runs.csv", low_memory=False)
    runs["win"] = runs.outcome == "win"
    runs["decided"] = runs.outcome.isin(["win", "loss"])
    return runs


def z_statistic(k: int, n: int, k_other: int, n_other: int) -> float:
    """Two-proportion z of k / n against k_other / n_other, with unpooled variances."""
    p, q = k / n, k_other / n_other
    error = math.sqrt(p * (1 - p) / n + q * (1 - q) / n_other)
    return (p - q) / error if error > 0 else float("nan")


def shares(runs: pd.DataFrame, experiment: str) -> pd.DataFrame:
    """One row per cell that has a mixed population: the share won, its interval, the two
    controls, the verdict, the z statistic, the ties, and the means of the mixed runs."""
    rows = []
    for cell, group in runs.groupby("cell", sort=False):
        mixed = group[group.population == "mixed"]
        if mixed.empty:
            continue
        decided = mixed[mixed.decided]
        won, seeds = int(decided.win.sum()), len(decided)
        low, high = wilson(won, seeds)
        row = {"experiment": experiment, "cell": cell, "seeds": len(mixed), "won": won,
               "decided": seeds, "ties": int((mixed.outcome == "tie").sum()),
               "share_won": won / seeds, "won_low": low, "won_high": high}
        intervals = []
        pooled = [0, 0]
        for population, key in CONTROLS:
            control = group[(group.population == population) & group.decided]
            if control.empty:
                continue
            k, n = int(control.win.sum()), len(control)
            row[key] = k / n
            row[key + "_low"], row[key + "_high"] = wilson(k, n)
            intervals.append((row[key + "_low"], row[key + "_high"]))
            pooled = [pooled[0] + k, pooled[1] + n]
        if len(intervals) == 2:
            row["beyond_drift"] = beyond_drift((low, high), *intervals)
            row["gap"] = row["share_won"] - (row["ctrl_uc"] + row["ctrl_pr"]) / 2
            row["z"] = z_statistic(won, seeds, *pooled)
        for column in MEANS:
            row[column] = mixed[column].mean()
        gap = mixed.rate_gap.dropna()
        row["rate_gap_half"] = 1.96 * gap.std(ddof=1) / math.sqrt(len(gap))
        row["takeover_unit_cost"] = (mixed.takeover_label == "shaikh").mean()
        row["takeover_profit_rate"] = (mixed.takeover_label == "okishio").mean()
        rows.append(row)
    return pd.DataFrame(rows)


def gate(runs: pd.DataFrame, experiment: str) -> pd.DataFrame:
    """The measures of E0 by cell and population, with the seeds that pass."""
    table = runs.groupby(["cell", "population"], sort=False)[list(E0)].mean().reset_index()
    counts = runs.groupby(["cell", "population"], sort=False).e0_pass.agg(["sum", "size"])
    table.insert(2, "seeds_pass", counts["sum"].to_numpy())
    table.insert(3, "seeds", counts["size"].to_numpy())
    table.insert(0, "experiment", experiment)
    return table


def invasion(runs: pd.DataFrame) -> pd.DataFrame:
    """E6: the mutant label's final capacity share and how often it ends above 0.1."""
    rows = []
    for (cell, population), group in runs.groupby(["cell", "population"], sort=False):
        share = group.mutant_share_end
        rows.append({"cell": cell, "population": population, "seeds": len(group),
                     "mutant_share": share.mean(),
                     "mutant_share_half": 1.96 * share.std(ddof=1) / math.sqrt(len(group)),
                     "above_0.1": group.invaded.astype(bool).mean(),
                     "extinct": (share <= 1e-9).mean(), "above_0.9": (share > 0.9).mean()})
    return pd.DataFrame(rows)


def e4_effects(table: pd.DataFrame) -> pd.DataFrame:
    """E4: the mean gap of the cells at each level of each factor."""
    parts = table.cell.str.extract(
        r"^(?P<tech>marx|categories)_(?P<pricing>cost_edge|systematic|universal)_"
        r"(?P<investment>retained|accelerator)_g(?P<growth>[\d.]+)_rbar(?P<rbar>[\d.]+)$")
    data = pd.concat([table[["share_won", "gap", "beyond_drift", "z"]], parts], axis=1)
    rows = []
    for factor in parts.columns:
        for level, group in data.groupby(factor, sort=False):
            rows.append({"factor": factor, "level": level, "cells": len(group),
                         "mean_share_won": group.share_won.mean(),
                         "mean_gap": group.gap.mean(),
                         "unit_cost_wins": int(((group.z > 2.576)).sum()),
                         "profit_rate_wins": int((group.z < -2.576).sum()),
                         "beyond_drift": int(group.beyond_drift.sum())})
    return pd.DataFrame(rows)


def rate_regression(runs: pd.DataFrame) -> pd.DataFrame:
    """E5: the gap in realised rates on the share of the profit-rate label's orders that
    are not the cheapest, with an intercept for each cell."""
    mixed = runs[runs.population == "mixed"].dropna(subset=["okishio_dearer", "rate_gap"])
    samples = {"all cells": mixed}
    for part in ("rbar0.16", "rbar0.1", "marx", "categories", "retained", "accelerator"):
        samples[part] = mixed[mixed.cell.str.contains(rf"(?:^|_){part}(?:_|$)")]
    rows = []
    for name, sample in samples.items():
        x = sample.okishio_dearer - sample.groupby("cell").okishio_dearer.transform("mean")
        y = sample.rate_gap - sample.groupby("cell").rate_gap.transform("mean")
        slope = (x * y).sum() / (x * x).sum()
        freedom = len(sample) - sample.cell.nunique() - 1
        error = math.sqrt(((y - slope * x) ** 2).sum() / freedom / (x * x).sum())
        rows.append({"sample": name, "slope": slope, "se": error, "runs": len(sample),
                     "cells": sample.cell.nunique()})
    return pd.DataFrame(rows)


def control_calibration(tables: dict) -> pd.DataFrame:
    """Every control group of every experiment: its z against one half."""
    rows = []
    for experiment, runs in tables.items():
        controls = runs[runs.population.isin(["all_unit_cost", "all_profit_rate"])
                        & runs.decided & ~runs.cell.str.startswith("no_draws")]
        for (cell, population), group in controls.groupby(["cell", "population"]):
            k, n = int(group.win.sum()), len(group)
            rows.append({"experiment": experiment, "cell": cell, "population": population,
                         "won": k, "decided": n, "z": (k - n / 2) / math.sqrt(n / 4)})
    return pd.DataFrame(rows)


def morris_points() -> pd.DataFrame:
    """The 130 points of the screening with their outcomes in the mixed population."""
    sample = pd.read_csv(OUTPUTS / "morris" / "sample.csv").set_index("cell")
    table = shares(load("morris"), "morris").set_index("cell")
    keep = ["share_won", "won_low", "won_high", "ctrl_uc", "ctrl_pr", "beyond_drift", "gap",
            "z", "cap_share_end", "lost_share", "e0_lines", "rate_gap", "ds_price",
            "dk_accumulation"]
    return sample.join(table[keep]).reset_index()


def traces() -> tuple[pd.DataFrame, pd.DataFrame]:
    """The traced orders: by cell and label, and for the orders of step 5 by phase."""
    orders = pd.read_csv(EXTRA / "trace" / "orders.csv")
    sums = ["plants", "hurdle", "hurdle_sq", "premium", "capital_saved", "rate_at_reg_price",
            "dearer", "expected", "capital_time", "expected_capital_time", "profit"]

    def summary(group: pd.DataFrame) -> dict:
        total = group[sums].sum()
        plants = total.plants
        mean = total.hurdle / plants
        return {"plants_per_run": plants / group.seed.nunique(), "hurdle_at_order": mean,
                "hurdle_sd": math.sqrt(max(0.0, total.hurdle_sq / plants - mean ** 2)),
                "premium": total.premium / plants,
                "capital_saved": total.capital_saved / plants,
                "rate_at_reg_price": total.rate_at_reg_price / plants,
                "dearer": total.dearer / plants,
                "expected": total.expected_capital_time / total.capital_time,
                "realised": total.profit / total.capital_time}

    by_label = [{"cell": cell, "label": label, **summary(group),
                 "entry_share": group[group.kind == "entry"].plants.sum() / group.plants.sum()}
                for (cell, label), group in orders.groupby(["cell", "label"], sort=False)]
    step5 = orders[orders.kind == "order"]
    by_phase = []
    for (cell, label, boom), group in step5.groupby(["cell", "label", "boom"], sort=False):
        whole = step5[(step5.cell == cell) & (step5.label == label)].plants.sum()
        by_phase.append({"cell": cell, "label": label, "phase": "boom" if boom else "war",
                         "share_of_orders": group.plants.sum() / whole, **summary(group)})
    return pd.DataFrame(by_label), pd.DataFrame(by_phase)


def write(table: pd.DataFrame, name: str) -> None:
    TABLES.mkdir(parents=True, exist_ok=True)
    table.to_csv(TABLES / f"{name}.csv", index=False, float_format="%.6g")
    print(f"{name}.csv: {len(table)} rows")


if __name__ == "__main__":
    plan = ("E0r", "reruns", "homogeneous", "E1", "E2", "E3", "E4", "reserve", "robustness",
            "fixed_menu")
    loaded = {name: load(name) for name in plan}
    with_draws = {name: runs[~runs.cell.str.startswith("no_draws")]
                  for name, runs in loaded.items()}
    write(pd.concat([shares(runs, name) for name, runs in with_draws.items()]), "shares_plan")
    extra = ("defaults", "lambda", "drift", "bias", "horizon", "oat")
    write(pd.concat([shares(load(name, EXTRA), name) for name in extra]),
          "shares_complementary")
    gates = [gate(load("E0"), "E0"), gate(loaded["E1"], "E1")]
    gates += [gate(runs[runs.cell.str.startswith("no_draws")], name)
              for name, runs in loaded.items() if runs.cell.str.startswith("no_draws").any()]
    gates.append(gate(load("gate", EXTRA), "gate"))
    write(pd.concat(gates), "e0_gate")
    write(invasion(load("E6")), "e6_invasion")
    write(e4_effects(shares(loaded["E4"], "E4")), "e4_effects")
    write(rate_regression(loaded["E4"]), "e5_regression")
    calibration = control_calibration({**with_draws, "morris": load("morris")})
    write(calibration, "controls")
    write(pd.read_csv(OUTPUTS / "morris" / "morris.csv"), "morris_effects")
    write(morris_points(), "morris_points")
    labels, phases = traces()
    write(labels, "trace_by_label")
    write(phases, "trace_by_phase")
