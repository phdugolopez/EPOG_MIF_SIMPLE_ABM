"""The runs behind docs/literature/2026-11-13_baseline-literature-review.md.

    python3 docs/literature/scripts/closures.py regimes 150 default captive
    python3 docs/literature/scripts/closures.py populations 150 default captive beta05

Run from the root of the tree. It reads the model and writes nothing: no parameter, rule or
file of the model is changed, and every setting below is an option of parameters.py.

regimes      the mixed population in one cell, seeds 0 to n - 1. Early is periods 0 to 9 and
             late is periods 150 to 199.
populations  the mixed population and the two controls in one cell: the regulating technique
             at the last period, its price of production at rbar, and the rate it would earn
             at the initial price of 100 (the rate at a constant product wage).
"""
import collections
import statistics
import sys
from dataclasses import replace

sys.dont_write_bytecode = True
sys.path.insert(0, ".")

from experiments.populations import POPULATIONS      # noqa: E402
from experiments.summary import run_row              # noqa: E402
from model.model import run                          # noqa: E402
from parameters import Parameters                    # noqa: E402

CELLS = {
    "default": {},
    "payout0": {"payout": 0.0},
    "always": {"reserve": "always"},
    "captive": {"payout": 0.0, "reserve": "always"},
    "captive_none": {"payout": 0.0, "reserve": "always", "tech_change": "none"},
    "captive_neutral": {"payout": 0.0, "reserve": "always", "tech_change": "neutral"},
    "default_none": {"tech_change": "none"},
    "default_neutral": {"tech_change": "neutral"},
    "chi2": {"chi": 2.0},
    "chi5": {"chi": 5.0},
    "chi5_payout0": {"chi": 5.0, "payout": 0.0},
    "chi5_captive": {"chi": 5.0, "payout": 0.0, "reserve": "always"},
    "beta05": {"bias": 0.5},
    "beta05_captive": {"bias": 0.5, "payout": 0.0, "reserve": "always"},
}
INITIAL_PRICE = 100.0


def number(text) -> float:
    """A cell of the period table as a number; nan when it is undefined."""
    try:
        return float(text)
    except (TypeError, ValueError):
        return float("nan")


def mean(values) -> float:
    """The mean of the values that are defined."""
    kept = [value for value in values if value == value]
    return sum(kept) / len(kept) if kept else float("nan")


def industry_series(rows: list[dict]) -> list[dict]:
    """One row a period for the whole industry, from the two label rows of the period table."""
    by_period = collections.defaultdict(list)
    for row in rows:
        by_period[int(row["t"])].append(row)
    series = []
    for t in sorted(by_period):
        pair = by_period[t]
        capacity = sum(number(row["capacity"]) for row in pair)
        capital = sum(number(row["capital"]) for row in pair)
        sales = sum(number(row["sales"]) for row in pair)
        profit = sum(number(row["profit"]) for row in pair)
        demand = number(pair[0]["demand"])
        sold = [row for row in pair if number(row["sales"]) > 0.0]
        installed = [row for row in pair if number(row["capacity"]) > 0.0]
        series.append({
            "t": t,
            "price": sum(number(r["price"]) * number(r["sales"]) for r in sold) / sales
                     if sales > 0.0 else float("nan"),
            "reg_price": number(pair[0]["reg_price"]),
            "price_over_reg": number(pair[0]["price_over_reg"]),
            "unit_cost": sum(number(r["unit_cost"]) * number(r["capacity"]) for r in installed)
                         / capacity if capacity > 0.0 else float("nan"),
            "kappa": sum(number(r["kappa"]) * number(r["capacity"]) for r in installed)
                     / capacity if capacity > 0.0 else float("nan"),
            "rate": profit / capital if capital > 0.0 else float("nan"),
            "r_new": number(pair[0]["r_new"]),
            "capacity_over_demand": capacity / demand,
        })
    return series


def regimes(seeds: int, names: list[str]) -> None:
    """The mixed population, cell by cell."""
    for name in names:
        params = replace(Parameters(), **CELLS[name])
        cells = collections.defaultdict(list)
        outcomes = collections.Counter()
        for seed in range(seeds):
            industry = run(params, seed=seed)
            row = run_row(industry.rows, params, seed)
            outcomes[row["outcome"]] += 1
            series = industry_series(industry.rows)
            early = [period for period in series if period["t"] < 10]
            late = [period for period in series if period["t"] >= 150]
            for key in ("price", "reg_price", "unit_cost", "kappa", "rate"):
                cells[key + "_early"].append(mean(period[key] for period in early))
                cells[key + "_late"].append(mean(period[key] for period in late))
            for key in ("price_over_reg", "r_new", "capacity_over_demand"):
                cells[key + "_late"].append(mean(period[key] for period in late))
            cells["lost"].append(number(row["lost_share"]))
            cells["cap_share"].append(number(row["cap_share_end"]))
            cells["hurdle"].append(number(row["hurdle_okishio"]))
        m = {key: mean(values) for key, values in cells.items()}
        decided = outcomes["win"] + outcomes["loss"]
        won = outcomes["win"] / decided if decided else float("nan")
        print(f"{name:16s} n={seeds} | price {m['price_early']:6.1f} -> {m['price_late']:6.1f}"
              f" | price of production {m['reg_price_early']:6.1f} -> {m['reg_price_late']:6.1f}"
              f" | price over it, late {m['price_over_reg_late']:.2f}"
              f" | unit cost {m['unit_cost_early']:5.1f} -> {m['unit_cost_late']:5.1f}"
              f" | kappa {m['kappa_early']:4.0f} -> {m['kappa_late']:4.0f}"
              f" | industry rate {m['rate_early']:.3f} -> {m['rate_late']:.3f}"
              f" | r_new late {m['r_new_late']:.3f}"
              f" | capacity/demand late {m['capacity_over_demand_late']:.2f}"
              f" | demand lost {m['lost']:.3f}"
              f" | hurdle of the profit-rate label {m['hurdle']:.3f}"
              f" | unit-cost label: capacity share {m['cap_share']:.2f}, share won {won:.2f}"
              f" ({dict(outcomes)})", flush=True)


def populations(seeds: int, names: list[str]) -> None:
    """The regulating technique at the end of the run, population by population."""
    for name in names:
        for population, overrides in POPULATIONS.items():
            params = replace(Parameters(), **CELLS[name], **overrides)
            prices, rates, costs, kappas = [], [], [], []
            for seed in range(seeds):
                technique = run(params, seed=seed).reg
                unit_cost = technique.ucs + params.delta * technique.kappa
                costs.append(unit_cost)
                kappas.append(technique.kappa)
                prices.append(unit_cost + params.rbar * technique.kappa)
                rates.append((INITIAL_PRICE - unit_cost) / technique.kappa)
            # Seeds in which the price of production ends above that of C at the start (100).
            above = sum(1 for price in prices if price > INITIAL_PRICE) / seeds
            print(f"{name:16s} {population:16s} n={seeds} | unit cost {mean(costs):5.1f}"
                  f" | kappa {mean(kappas):4.0f}"
                  f" | price of production {mean(prices):6.1f} (sd {statistics.pstdev(prices):.1f},"
                  f" above 100 in {above:.2f} of seeds)"
                  f" | rate at the initial price {mean(rates):.3f}"
                  f" (sd {statistics.pstdev(rates):.3f}; start {params.rbar:.3f})", flush=True)


if __name__ == "__main__":
    mode, seeds, names = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
    if mode == "regimes":
        regimes(seeds, names)
    else:
        populations(seeds, names)
