"""Figure 8 (H7): where each rule takes the industry's price. For the two controls of E1
and the mixed population, at beta = 1.5 and 0.5: the price of production of the regulating
technique at the end, and the rate that technique would earn at the initial price of 100.

    python -m figures.fig8_price_of_production [folder]

Each run is a faint dot; the large dot is the mean, with its 95 % interval. The lines mark
the starting values: a price of production of 100 and a rate of 0.16.
"""
import pathlib
import sys

import matplotlib.pyplot as plt
import numpy as np

from figures import style

POPULATIONS = ("all_unit_cost", "mixed", "all_profit_rate")
CELLS = (("baseline", "β = 1.5"), ("beta_0.5", "β = 0.5"))
MEASURES = (("pop_end", "price of production at the end", 100.0),
            ("rate_initial_price", "rate at the initial price", 0.16))


def main(folder: str = "outputs") -> pathlib.Path:
    style.apply()
    runs = [row for row in style.read(pathlib.Path(folder) / "E1" / "runs.csv")
            if not row["error"]]
    figure, panels = plt.subplots(1, 2, figsize=(style.WIDTH, 2.8))
    rng = np.random.default_rng(0)
    for axis, (key, words, start) in zip(panels, MEASURES):
        ticks = []
        for group, (cell, title) in enumerate(CELLS):
            for place, population in enumerate(POPULATIONS):
                x = group * 4 + place
                values = np.array([style.number(row[key]) for row in runs
                                   if row["cell"] == cell and row["population"] == population])
                values = values[~np.isnan(values)]
                colour = style.POPULATION_COLOUR[population]
                jitter = x + rng.uniform(-0.25, 0.25, size=len(values))
                axis.plot(jitter, values, linestyle="none", marker="o", markersize=1.5,
                          color=colour, alpha=0.25)
                half = 1.96 * values.std(ddof=1) / np.sqrt(len(values))
                style.dots(axis, [x], [values.mean()], colour, [values.mean() - half],
                           [values.mean() + half], line=False,
                           label=style.POPULATION_WORDS[population] if group == 0 else None)
                ticks.append((x, f"{style.POPULATION_WORDS[population]}\n{title}"))
        axis.axhline(start, color=style.INK, linewidth=0.8)
        axis.set_xticks([x for x, _ in ticks], [label for _, label in ticks], fontsize=6.0)
        axis.set_title(words)
    panels[0].legend(loc="upper right")
    figure.tight_layout()
    return style.save(figure, "fig8_price_of_production")


if __name__ == "__main__":
    print(main(*sys.argv[1:]))
