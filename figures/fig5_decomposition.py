"""Figure 5: through which channel the unit-cost label's share changes, in E1 and E7.

    python -m figures.fig5_decomposition [folder]

For each cell, the mean over the seeds of the mixed population, with its 95 % interval, of
the change of the unit-cost label's sales share through the price (the replicator) and
through entry and exit, and of the change of its capacity share through accumulation
(orders less retirements).
"""
import pathlib
import sys

import matplotlib.pyplot as plt
import numpy as np

from figures import style

CELLS = (("E1", "baseline", "published\nβ = 1.5"), ("E7", "knowledge_true", "true\nβ = 1.5"),
         ("E7", "knowledge_none", "none\nβ = 1.5"), ("E1", "beta_0.5", "published\nβ = 0.5"),
         ("E7", "knowledge_true_beta_0.5", "true\nβ = 0.5"),
         ("E7", "knowledge_none_beta_0.5", "none\nβ = 0.5"))
CHANNELS = (("ds_price", "sales share, through the price", style.UNIT_COST),
            ("ds_entry_exit", "sales share, through entry and exit", style.MUTED),
            ("dk_accumulation", "capacity share, through accumulation", style.PROFIT_RATE))


def main(folder: str = "outputs") -> pathlib.Path:
    style.apply()
    folder = pathlib.Path(folder)
    cells = {name: style.by_cell(folder / name / "cells.csv") for name in ("E1", "E7")}
    figure, axis = plt.subplots(figsize=(style.WIDTH, 2.8))
    places = np.arange(len(CELLS))
    width = 0.26
    for offset, (key, words, colour) in zip((-width, 0.0, width), CHANNELS):
        rows = [cells[name][cell, "mixed"] for name, cell, _ in CELLS]
        means = np.array([style.number(row[key]) for row in rows])
        low = means - np.array([style.number(row[key + "_low"]) for row in rows])
        high = np.array([style.number(row[key + "_high"]) for row in rows]) - means
        axis.bar(places + offset, means, width, color=colour, label=words,
                 yerr=[low, high], error_kw={"elinewidth": 0.8, "ecolor": style.INK})
    axis.axhline(0.0, color=style.AXIS, linewidth=0.8)
    axis.set_xticks(places, [words for _, _, words in CELLS])
    axis.set_xlabel("what firms know of their rivals' costs, and the bias")
    axis.set_ylabel("change of the unit-cost\nlabel's share over the run")
    axis.legend(loc="lower center", ncols=3, bbox_to_anchor=(0.5, 1.0))
    figure.tight_layout()
    return style.save(figure, "fig5_decomposition")


if __name__ == "__main__":
    print(main(*sys.argv[1:]))
