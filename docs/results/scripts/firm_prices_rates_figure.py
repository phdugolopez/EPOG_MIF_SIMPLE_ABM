"""Figure: prices and profit rates of the firms, with their dispersion and the shortages.

    python3 docs/results/scripts/firm_prices_rates_figure.py [--seed 0] [--tech marx] [--payout 0]

Reads docs/results/tables/firm_prices_seed<seed>[_<tech>].csv (firm_prices.py). Two panels a
price rule. Above: the mean posted price weighted by sales, its 95 % band weighted by sales,
the regulating price of production and the regulating unit cost (the lowest unit cost of a
firm's best plant in the period, which is uc_R: R is the technique in operation with the
lowest unit cost). Below: the firms' realised profit rates (profit after
depreciation over capital at purchase cost, as model/outputs.py reads them), their mean
weighted by capital, that is the industry's rate, its 95 % band weighted by capital, and the
general rate r-bar. Grey columns as in firm_prices_band_figure.py: light where demand
exceeded normal capacity, dark where some demand went unserved.
Writes docs/results/img/firm_prices_rates_seed<seed>[_<tech>].png.
"""
import argparse
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from firm_prices_band_figure import LOST, SHORT, TITLES, per_period, shade, weighted_quantile  # noqa: E402
from figures import style  # noqa: E402
from parameters import Parameters  # noqa: E402

style.apply()
plt = style.plt
IMG = ROOT / "docs" / "results" / "img"
RATE = style.PROFIT_RATE


def rates(rows):
    out = []
    for t, s in rows[rows.capital > 0].groupby("t"):
        r = (s.profit / s.capital).values
        k = s.capital.values
        out.append({"t": t, "rate": s.profit.sum() / s.capital.sum(),
                    "low": weighted_quantile(r, k, 0.025), "high": weighted_quantile(r, k, 0.975)})
    return pd.DataFrame(out).set_index("t")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--tech", default="marx")
    parser.add_argument("--payout", type=float, default=None)
    args = parser.parse_args()
    tech = "" if args.tech == "marx" else f"_{args.tech}"
    tech += "" if args.payout is None else f"_payout{args.payout:g}"
    table = pd.read_csv(ROOT / "docs" / "results" / "tables" / f"firm_prices_seed{args.seed}{tech}.csv")
    rbar = Parameters().rbar
    prices = {rule: per_period(table[table.rule == rule]) for rule in TITLES}
    for rule in TITLES:
        prices[rule]["uc_R"] = table[table.rule == rule].groupby("t").best_unit_cost.min()
    profit = {rule: rates(table[table.rule == rule]) for rule in TITLES}
    p_top = max(path.high.max() for path in prices.values())
    p_bottom = min(min(path.low.min(), path.uc_R.min()) for path in prices.values())
    r_top = max(path.high.max() for path in profit.values())
    r_bottom = min(path.low.min() for path in profit.values())

    fig, axes = plt.subplots(8, 1, figsize=(style.WIDTH, 15.5), sharex=True,
                             gridspec_kw={"height_ratios": [1.15, 0.85] * 4})
    for i, rule in enumerate(TITLES):
        ax, bx = axes[2 * i], axes[2 * i + 1]
        path, rate = prices[rule], profit[rule]
        for a in (ax, bx):
            shade(a, path.excess > 0, SHORT)
            shade(a, path.lost > 1e-9, LOST)
            a.grid(axis="y", color=style.GRID, lw=0.5)
        ax.fill_between(path.index, path.low, path.high, color=style.UNIT_COST, alpha=0.35,
                        lw=0, step="mid")
        ax.plot(path.index, path["mean"], color=style.UNIT_COST, lw=1.1)
        ax.plot(path.index, path.reg, color=style.INK, lw=1.1, ls=(0, (4, 2)))
        ax.plot(path.index, path.uc_R, color=style.SECONDARY, lw=1.1)
        ax.set_ylim(5 * np.floor(0.95 * p_bottom / 5), 10 * np.ceil(1.03 * p_top / 10))
        ax.set_ylabel("Price")
        ax.set_title(f"{TITLES[rule]}   ", loc="left", fontweight="bold")
        ax.text(0.01, 0.95, f"Mean price {(path['mean'] / path.reg).mean():.2f} × pp_R; uc_R "
                f"{path.uc_R.iloc[0]:.1f} → {path.uc_R.iloc[-1]:.1f}, pp_R "
                f"{path.reg.iloc[0]:.1f} → {path.reg.iloc[-1]:.1f}",
                transform=ax.transAxes, ha="left", va="top", color=style.SECONDARY,
                fontsize=7, bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85,
                                  "pad": 1.5})
        bx.fill_between(rate.index, rate.low, rate.high, color=RATE, alpha=0.3, lw=0, step="mid")
        bx.plot(rate.index, rate.rate, color=RATE, lw=1.1)
        bx.axhline(rbar, color=style.INK, lw=1.1, ls=(0, (1, 1.5)))
        bx.axhline(0, color=style.SECONDARY, lw=0.5)
        bx.set_ylim(min(-0.02, 0.05 * np.floor(r_bottom / 0.05)), 0.1 * np.ceil(r_top / 0.1))
        bx.set_ylabel("Profit rate")
        bx.text(0.01, 0.95, f"Industry rate {rate.rate.mean():.3f} on average, median "
                f"{rate.rate.median():.3f}; r̄ = {rbar:.2f}", transform=bx.transAxes,
                ha="left", va="top", color=style.SECONDARY, fontsize=7,
                bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85, "pad": 1.5})
    axes[-1].set_xlabel("Period")
    axes[-1].set_xlim(prices["cost_edge"].index.min() - 0.5, prices["cost_edge"].index.max() + 0.5)
    handles = [plt.Line2D([], [], color=style.UNIT_COST, lw=1.2),
               plt.Rectangle((0, 0), 1, 1, color=style.UNIT_COST, alpha=0.35, lw=0),
               plt.Line2D([], [], color=style.INK, lw=1.1, ls=(0, (4, 2))),
               plt.Line2D([], [], color=style.SECONDARY, lw=1.1),
               plt.Line2D([], [], color=RATE, lw=1.2),
               plt.Rectangle((0, 0), 1, 1, color=RATE, alpha=0.3, lw=0),
               plt.Line2D([], [], color=style.INK, lw=1.1, ls=(0, (1, 1.5))),
               plt.Rectangle((0, 0), 1, 1, color=SHORT, lw=0),
               plt.Rectangle((0, 0), 1, 1, color=LOST, lw=0)]
    labels = ["mean price, weighted by sales", "95 % band, weighted by sales",
              "regulating price of production", "regulating unit cost",
              "industry profit rate (weighted by capital)",
              "95 % band of firms' rates, by capital", "general rate r̄",
              "demand above normal capacity", "some demand unserved"]
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, fontsize=7,
               bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    target = IMG / f"firm_prices_rates_seed{args.seed}{tech}.png"
    fig.savefig(target, dpi=200)
    print(target)


if __name__ == "__main__":
    main()
