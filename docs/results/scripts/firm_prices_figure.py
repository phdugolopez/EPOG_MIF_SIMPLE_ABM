"""Figure: each firm's posted price under the four price rules, one run (seed 0).

    python3 docs/results/scripts/firm_prices_figure.py [--seed 0] [--tech marx] [--first 0 --last 199]

Reads docs/results/tables/firm_prices_seed<seed>[_<tech>].csv (firm_prices.py) and draws one panel a
price rule: a thin line a firm, blue for the unit-cost label and orange for the profit-rate
label, and the regulating price of production as a dashed line. Writes
docs/results/img/firm_prices_seed<seed>[_<tech>][_<first>_<last>].png.
"""
import argparse
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from figures import style  # noqa: E402

style.apply()
plt = style.plt
IMG = ROOT / "docs" / "results" / "img"
TITLES = {"cost_edge": "Cost-edge cutting (default)", "normal_price": "Normal-price cutting",
          "systematic": "Systematic cutting", "universal": "Universal undercutting"}
COLOUR = {"shaikh": style.UNIT_COST, "okishio": style.PROFIT_RATE}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--first", type=int, default=0)
    parser.add_argument("--last", type=int, default=199)
    parser.add_argument("--tech", default="marx")
    parser.add_argument("--ymin", type=float, default=60.0)
    parser.add_argument("--ymax", type=float, default=170.0)
    args = parser.parse_args()
    tech = "" if args.tech == "marx" else f"_{args.tech}"
    table = pd.read_csv(ROOT / "docs" / "results" / "tables" / f"firm_prices_seed{args.seed}{tech}.csv")
    table = table[(table.t >= args.first) & (table.t <= args.last)]

    fig, axes = plt.subplots(4, 1, figsize=(style.WIDTH, 8.6), sharex=True)
    for ax, rule in zip(axes, TITLES):
        rows = table[table.rule == rule]
        # One line a firm, drawn only while it has a plant in operation; a firm that is out
        # for a while gets a break in its line. The profit-rate label is drawn first, so an
        # orange line shows only where a profit-rate firm posts a price of its own.
        for label in ("okishio", "shaikh"):
            for firm, path in rows[rows.label == label].groupby("firm"):
                path = path.sort_values("t").set_index("t")
                full = path.reindex(range(path.index.min(), path.index.max() + 1))
                ax.plot(full.index, full.price, color=COLOUR[label], lw=0.7, alpha=0.8,
                        solid_capstyle="butt")
        reg = rows.groupby("t").reg_price.first()
        ax.plot(reg.index, reg.values, color=style.INK, lw=1.1, ls=(0, (4, 2)))
        alive = rows.groupby("t").firm.nunique().mean()
        over = (rows.price > args.ymax).sum()
        note = f"{rows.firm.nunique()} firms over the run, {alive:.0f} at a time"
        if over:
            note += f"; peaks up to {rows.price.max():.0f} cut off"
        if rows.groupby("t").price.agg(lambda x: x.max() - x.min()).max() < 1e-9:
            ax.text(0.01, 0.92, "Every firm posts the same price in every period: the lines "
                    "lie on top of each other", transform=ax.transAxes, va="top",
                    color=style.SECONDARY, fontsize=7.5)
        ax.set_title(f"{TITLES[rule]}   ", loc="left", fontweight="bold")
        ax.text(1.0, 1.02, note, transform=ax.transAxes, ha="right", va="bottom",
                color=style.SECONDARY, fontsize=7.5)
        ax.set_ylim(args.ymin, args.ymax)
        ax.grid(axis="y", color=style.GRID, lw=0.5)
        ax.set_ylabel("Posted price")
    axes[-1].set_xlabel("Period")
    handles = [plt.Line2D([], [], color=style.UNIT_COST, lw=1.2),
               plt.Line2D([], [], color=style.PROFIT_RATE, lw=1.2),
               plt.Line2D([], [], color=style.INK, lw=1.1, ls=(0, (4, 2)))]
    fig.legend(handles, ["firm of the unit-cost label", "firm of the profit-rate label",
                         "regulating price of production"],
               loc="upper center", ncol=3, frameon=False, fontsize=7.5,
               bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.975))
    suffix = "" if (args.first, args.last) == (0, 199) else f"_{args.first}_{args.last}"
    target = IMG / f"firm_prices_seed{args.seed}{tech}{suffix}.png"
    fig.savefig(target, dpi=200)
    print(target)


if __name__ == "__main__":
    main()
