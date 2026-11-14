"""Figure 7 (E7): what firms must know. The share of seeds won by the unit-cost label when
firms read a rival's true cost, its cost on published techniques (the baseline, E1), or
nothing, at beta = 1.5 and 0.5.

    python -m figures.fig7_knowledge [folder]

Dots are the mixed population with 95 % Wilson intervals; the grey wash is the range of the
two controls' intervals.
"""
import pathlib
import sys

import matplotlib.pyplot as plt

from figures import style

CONTROLS = ("all_unit_cost", "all_profit_rate")
LEVELS = (("true", "true cost"), ("published", "published\ntechniques"), ("none", "nothing"))


def cell(level: str, tag: str) -> tuple[str, str]:
    """The experiment and the cell of a level of knowledge at a bias."""
    if level == "published":
        return "E1", "baseline" if tag == "" else "beta_0.5"
    return "E7", f"knowledge_{level}{tag}"


def main(folder: str = "outputs") -> pathlib.Path:
    style.apply()
    folder = pathlib.Path(folder)
    cells = {name: style.by_cell(folder / name / "cells.csv") for name in ("E1", "E7")}
    figure, panels = plt.subplots(1, 2, figsize=(style.WIDTH, 2.6), sharey=True)
    places = list(range(len(LEVELS)))
    for axis, (tag, title) in zip(panels, (("", "β = 1.5"), ("_beta_0.5", "β = 0.5"))):
        found = [cell(level, tag) for level, _ in LEVELS]
        mixed = [cells[name][key, "mixed"] for name, key in found]
        controls = [[cells[name][key, control] for control in CONTROLS] for name, key in found]
        style.control_band(axis, controls, places, label="controls")
        style.dots(axis, places, [style.number(row["share_won"]) for row in mixed],
                   style.UNIT_COST, [style.number(row["won_low"]) for row in mixed],
                   [style.number(row["won_high"]) for row in mixed], label="mixed population")
        axis.axhline(0.5, color=style.AXIS, linewidth=0.8)
        axis.set_xticks(places, [words for _, words in LEVELS])
        axis.set_ylim(0.0, 1.0)
        axis.set_title(title)
        axis.set_xlabel("what a firm knows of its rivals' costs")
    panels[0].set_ylabel("share of seeds won by the unit-cost label")
    panels[0].legend(loc="lower left")
    figure.tight_layout()
    return style.save(figure, "fig7_knowledge")


if __name__ == "__main__":
    print(main(*sys.argv[1:]))
