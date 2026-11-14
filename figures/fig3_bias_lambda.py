"""Figure 3: the share of seeds won by the unit-cost label against the bias of technical
change (E2, with E1 at beta = 1.5) and against the evaluation price (E3, with E1 at
lambda = 0 after 200 periods), and the hurdle of the profit-rate label at its orders.

    python -m figures.fig3_bias_lambda [folder]

Dots are the mixed population with 95 % Wilson intervals; the grey wash is the range of the
two controls' intervals. The folder holds E1, E2 and E3; it is outputs by default.
"""
import pathlib
import sys

import matplotlib.pyplot as plt

from figures import style

CONTROLS = ("all_unit_cost", "all_profit_rate")
BIAS = ((0.0, "E2", "beta_0"), (0.5, "E2", "beta_0.5"), (1.5, "E1", "baseline"),
        (3.0, "E2", "beta_3"))
LAMBDA = (("λ=0\nT=200", "E1", "baseline"), ("λ=1\nT=200", "E3", "lam_1_T200"),
          ("λ=0\nT=400", "E3", "lam_0_T400"), ("λ=1\nT=400", "E3", "lam_1_T400"))


def panel(axis, points, cells, x) -> None:
    """The mixed population's share won at each point, against the controls' band."""
    mixed = [cells[name][cell, "mixed"] for _, name, cell in points]
    controls = [[cells[name][cell, control] for control in CONTROLS]
                for _, name, cell in points]
    style.control_band(axis, controls, x, label="controls (both labels on one rule)")
    style.dots(axis, x, [style.number(row["share_won"]) for row in mixed], style.UNIT_COST,
               [style.number(row["won_low"]) for row in mixed],
               [style.number(row["won_high"]) for row in mixed], line=False,
               label="mixed population")
    axis.axhline(0.5, color=style.AXIS, linewidth=0.8)
    axis.set_ylim(0.0, 1.0)


def main(folder: str = "outputs") -> pathlib.Path:
    style.apply()
    folder = pathlib.Path(folder)
    cells = {name: style.by_cell(folder / name / "cells.csv") for name in ("E1", "E2", "E3")}
    figure, (left, middle, right) = plt.subplots(1, 3, figsize=(style.WIDTH, 2.9))
    panel(left, BIAS, cells, [value for value, _, _ in BIAS])
    left.set_xticks([value for value, _, _ in BIAS])
    left.set_xlabel("bias of technical change β")
    left.set_ylabel("share of seeds won\nby the unit-cost label")
    left.set_title("Against the bias (E2)")
    figure.legend(*left.get_legend_handles_labels(), loc="lower center", ncols=2,
                  bbox_to_anchor=(0.5, -0.04))

    places = list(range(len(LAMBDA)))
    panel(middle, LAMBDA, cells, places)
    middle.set_xticks(places, [words for words, _, _ in LAMBDA])
    middle.set_title("Against the evaluation\nprice (E3); T: periods")

    hurdles = [cells[name][cell, "mixed"] for _, name, cell in LAMBDA]
    style.dots(right, places, [style.number(row["hurdle_orders_okishio"]) for row in hurdles],
               style.PROFIT_RATE,
               [style.number(row["hurdle_orders_okishio_low"]) for row in hurdles],
               [style.number(row["hurdle_orders_okishio_high"]) for row in hurdles],
               line=False)
    right.axhline(0.16, color=style.INK, linewidth=0.8)
    right.set_xticks(places, [words for words, _, _ in LAMBDA])
    right.set_title("Hurdle of the profit-rate label\nat its orders (mixed)")
    figure.tight_layout(rect=(0.0, 0.07, 1.0, 1.0))
    return style.save(figure, "fig3_bias_lambda")


if __name__ == "__main__":
    print(main(*sys.argv[1:]))
