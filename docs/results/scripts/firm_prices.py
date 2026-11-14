"""Each firm's posted price, period by period, under the four price rules.

    python3 docs/results/scripts/firm_prices.py [--seed 0] [--tech marx|neutral|categories|none] [--floor unit_cost|mean_unit_cost] [--payout 0]

The script steps the model as the run viewer does (model.build, then scheduler.STEPS and
close_period) and reads the firms right after step 1, when every firm with a plant in
operation has posted its price. It replaces no function of the model. Technical change is at
its default (Marx-biased designs, beta = 1.5) unless --tech names another option of
`tech_change`; besides that, only the option `pricing` changes.

Writes docs/results/tables/firm_prices_seed<seed>[_<tech>][_<floor>].csv: one row a firm and period, with the
firm's label, its posted price, whether it cut, its share of sales, the unit cost of its best
plant, the industry's regulating price of production, and the period's shortage: excess, the
demand above the normal capacity in operation as a share of demand (step 2, the signal the
next period's prices respond to), and lost, the demand no firm could serve; the firm's profit
after depreciation and its capital at purchase cost at step 3 (their ratio is the profit rate
of model/outputs.py).
"""
import argparse
import pathlib
import sys
from dataclasses import replace

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from equations.common_unit_cost import unit_cost                # noqa: E402
from model.model import build                                   # noqa: E402
from model.scheduler import STEPS, close_period, produce_and_account, set_prices  # noqa: E402
from parameters import Parameters                               # noqa: E402

RULES = ("cost_edge", "normal_price", "systematic", "universal")
TABLES = ROOT / "docs" / "results" / "tables"


def trace(rule: str, seed: int, tech: str = "marx", floor: str = "unit_cost",
          payout: float | None = None) -> list[dict]:
    """The posted prices of one run."""
    p = replace(Parameters(), pricing=rule, tech_change=tech, price_floor=floor)
    if payout is not None:
        p = replace(p, payout=payout)
    industry = build(p, seed)
    rows = []
    for _ in range(p.periods):
        posted = []
        for step in STEPS:
            step(industry)
            if step is set_prices:
                # Every firm with a plant in operation has just posted its price.
                posted = [(firm, firm.price, firm.cut, min(
                    unit_cost(plant.technique.ucs, plant.technique.kappa, p.delta)
                    for plant in firm.plants)) for firm in industry.firms if firm.plants]
            if step is produce_and_account:
                # Profit after depreciation and capital at purchase cost, as model/outputs.py
                # reads them at step 3, before any plant is scrapped.
                accounts = {firm.id: (firm.profit, sum(plant.cost for plant in firm.plants))
                            for firm in industry.firms}
        # Sales are known after step 2; the regulating price after step 3.
        sold = sum(firm.sales for firm, *_ in posted) or 1.0
        for firm, price, cut, floor in posted:
            rows.append({"rule": rule, "seed": seed, "t": industry.time, "firm": firm.id,
                         "label": firm.label, "born": firm.born, "price": price,
                         "cut": int(cut), "sales_share": firm.sales / sold,
                         "best_unit_cost": floor, "reg_price": industry.reg_price,
                         "excess": industry.excess, "lost": industry.lost,
                         "profit": accounts.get(firm.id, (0.0, 0.0))[0],
                         "capital": accounts.get(firm.id, (0.0, 0.0))[1]})
        close_period(industry)
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--tech", default="marx")
    parser.add_argument("--floor", default="unit_cost")
    parser.add_argument("--payout", type=float, default=None)
    args = parser.parse_args()
    rows = [row for rule in RULES for row in trace(rule, args.seed, args.tech, args.floor, args.payout)]
    table = pd.DataFrame(rows)
    suffix = ("" if args.tech == "marx" else f"_{args.tech}") + ("" if args.floor == "unit_cost" else f"_{args.floor}")
    suffix += "" if args.payout is None else f"_payout{args.payout:g}"
    target = TABLES / f"firm_prices_seed{args.seed}{suffix}.csv"
    table.to_csv(target, index=False)
    print(target, len(table))


if __name__ == "__main__":
    main()
