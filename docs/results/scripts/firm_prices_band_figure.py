"""Figure: the mean posted price weighted by sales, its 95 % band, and the shortages, one run.

    python3 docs/results/scripts/firm_prices_band_figure.py [--seed 0] [--tech marx] [--floor unit_cost]

Reads docs/results/tables/firm_prices_seed<seed>[_<tech>][_<floor>].csv (firm_prices.py) and draws one
panel a price rule: the mean of the posted prices weighted by sales (solid line), the band
between their 2.5th and 97.5th percentiles weighted by sales (shaded), the regulating price
of production (dashed), and the shortages as grey columns: light grey where demand exceeded
the normal capacity in operation (the signal prices rise on the next period), dark grey
where some demand went unserved. Writes docs/results/img/firm_prices_band_seed<seed>[_<tech>][_<floor>].png.
"""
import argparse
import pathlib
import sys

import numpy as np
import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from figures import style  # noqa: E402

style.apply()
plt = style.plt
IMG = ROOT / "docs" / "results" / "img"
TITLES = {"cost_edge": "Cost-edge cutting (default)", "normal_price": "Normal-price cutting",
          "systematic": "Systematic cutting", "universal": "Universal undercutting"}
SHORT, LOST = "#efeeea", "#d9d6cf"


def weighted_quantile(values, weights, q):
    """The q-quantile of values weighted by weights (midpoint rule on the sorted values)."""
    order = np.argsort(values)
    values, weights = np.asarray(values)[order], np.asarray(weights)[order]
    if weights.sum() <= 0:
        return np.nan
    cum = (np.cumsum(weights) - 0.5 * weights) / weights.sum()
    return float(np.interp(q, cum, values))


def per_period(rows):
    out = []
    for t, s in rows.groupby("t"):
        w = s.sales_share.values
        if w.sum() <= 0:
            w = np.ones(len(s))
        out.append({"t": t, "mean": float(np.average(s.price, weights=w)),
                    "low": weighted_quantile(s.price.values, w, 0.025),
                    "high": weighted_quantile(s.price.values, w, 0.975),
                    "reg": s.reg_price.iloc[0], "excess": s.excess.iloc[0], "lost": s.lost.iloc[0]})
    return pd.DataFrame(out).set_index("t")


def shade(ax, flags, colour):
    """A grey column over each run of flagged periods."""
    t, start = None, None
    for t, on in flags.items():
        if on and start is None:
            start = t
        if not on and start is not None:
            ax.axvspan(start - 0.5, t - 0.5, color=colour, lw=0, zorder=0)
            start = None
    if start is not None:
        ax.axvspan(start - 0.5, t + 0.5, color=colour, lw=0, zorder=0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--tech", default="marx")
    parser.add_argument("--floor", default="unit_cost")
    args = parser.parse_args()
    tech = ("" if args.tech == "marx" else f"_{args.tech}") + ("" if args.floor == "unit_cost" else f"_{args.floor}")
    table = pd.read_csv(ROOT / "docs" / "results" / "tables" / f"firm_prices_seed{args.seed}{tech}.csv")
    paths = {rule: per_period(table[table.rule == rule]) for rule in TITLES}
    top = max(path.high.max() for path in paths.values())
    bottom = min(min(path.low.min(), path.reg.min()) for path in paths.values())

    fig, axes = plt.subplots(4, 1, figsize=(style.WIDTH, 8.6), sharex=True)
    for ax, rule in zip(axes, TITLES):
        path = paths[rule]
        shade(ax, path.excess > 0, SHORT)
        shade(ax, path.lost > 1e-9, LOST)
        ax.fill_between(path.index, path.low, path.high, color=style.UNIT_COST, alpha=0.35,
                        lw=0, step="mid")
        ax.plot(path.index, path["mean"], color=style.UNIT_COST, lw=1.1)
        ax.plot(path.index, path.reg, color=style.INK, lw=1.1, ls=(0, (4, 2)))
        note = (f"Mean price {(path['mean'] / path.reg).mean():.2f} × pp_R; demand above normal "
                f"capacity in {100 * (path.excess > 0).mean():.0f} % of periods, "
                f"some unserved in {100 * (path.lost > 1e-9).mean():.0f} %")
        ax.set_title(f"{TITLES[rule]}   ", loc="left", fontweight="bold")
        ax.text(0.01, 0.95, note, transform=ax.transAxes, ha="left", va="top",
                color=style.SECONDARY, fontsize=7,
                bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85, "pad": 1.5})
        ax.set_ylim(5 * np.floor(0.95 * bottom / 5), 10 * np.ceil(1.03 * top / 10))
        ax.set_xlim(path.index.min() - 0.5, path.index.max() + 0.5)
        ax.grid(axis="y", color=style.GRID, lw=0.5)
        ax.set_ylabel("Price")
    axes[-1].set_xlabel("Period")
    handles = [plt.Line2D([], [], color=style.UNIT_COST, lw=1.2),
               plt.Rectangle((0, 0), 1, 1, color=style.UNIT_COST, alpha=0.35, lw=0),
               plt.Line2D([], [], color=style.INK, lw=1.1, ls=(0, (4, 2))),
               plt.Rectangle((0, 0), 1, 1, color=SHORT, lw=0),
               plt.Rectangle((0, 0), 1, 1, color=LOST, lw=0)]
    labels = ["mean price, weighted by sales", "95 % band, weighted by sales",
              "regulating price of production", "demand above normal capacity",
              "some demand unserved"]
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False, fontsize=7,
               bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.955))
    target = IMG / f"firm_prices_band_seed{args.seed}{tech}.png"
    fig.savefig(target, dpi=200)
    print(target)


if __name__ == "__main__":
    main()
