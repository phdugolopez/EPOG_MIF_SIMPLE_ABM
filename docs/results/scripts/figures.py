"""The figures of the complementary analysis of 10 November 2026, in English and French.

    python3 docs/results/scripts/tables.py
    python3 docs/results/scripts/figures.py

Reads docs/results/tables/ and writes docs/results/img/<name>_<en|fr>.png and .pdf. The
style is that of figures/style.py: blue is the unit-cost label, orange the profit-rate
label, grey what is neither; no figure has a second axis; text is never in a data colour.

  figA_bias     the share won, the gap in realised rates and the three channels against
                the bias beta, at the default (H2)
  figB_lambda   the share won against lambda at 200 and 400 periods, the hurdle of the
                profit-rate label averaged over periods and at its orders, and what its
                plants cost against the unit-cost rule's choice (H5)
  figC_rates    the rate each label's plants were expected to earn when ordered and the
                rate they realised, by phase of the price cycle (H6)
  figD_oat      one parameter at a time around the default: the share won and the demand
                lost (sensitivity)
  fig3_short    figure 3 of the short report: the share won against the bias and against
                lambda, and the hurdle of the profit-rate label, in one row
"""
import pathlib
import sys

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

import matplotlib.pyplot as plt                      # noqa: E402
from matplotlib.ticker import FuncFormatter          # noqa: E402

from figures import style                            # noqa: E402

TABLES = ROOT / "docs" / "results" / "tables"
IMAGES = ROOT / "docs" / "results" / "img"
RBAR = 0.16

TEXT = {
    "en": {
        "won": "Share of seeds won by\nthe unit-cost label",
        "won_bias": "Share of seeds won by the unit-cost label,\nby bias β of technical "
                    "change (default price rule)",
        "controls": "range of the two controls",
        "rate_gap": "Realised rate, unit-cost less\nprofit-rate label",
        "price": "Change in its sales share\nthrough the price",
        "entry_exit": "… through entry and exit",
        "accumulation": "Change in its capacity share\nthrough accumulation",
        "bias": "Bias β", "weight": "Weight λ of the price of production",
        "weight_short": "Weight λ",
        "won_lambda": "Share of seeds won by the\nunit-cost label",
        "periods_200": "200 periods", "periods_400": "400 periods",
        "hurdle": "Hurdle of the profit-rate\nlabel over r̄",
        "hurdle_mean": "mean over periods\nand firms", "hurdle_order": "at its orders",
        "choice": "Its plants against the\nunit-cost rule's choice",
        "premium": "unit cost: dearer by", "saved": "capital: cheaper by",
        "rates": "Rate of the plants ordered during the run: expected when ordered, "
                 "and realised",
        "lam_0": "judged at the firm's own price (λ = 0)",
        "lam_1": "judged at the price of production (λ = 1)",
        "expected": "expected", "realised": "realised", "general": "general rate r̄",
        "rows": ("profit-rate label,\nordered in a boom", "profit-rate label,\nordered "
                 "in a war", "unit-cost label,\nordered in a boom", "unit-cost label,\n"
                 "ordered in a war"),
        "rate": "Rate of profit", "lost": "Share of\ndemand lost",
        "oat": {"chi": "selection χ", "payout": "payout d", "price_cut": "price cut c",
                "entry_speed": "entry speed θ", "plant_life": "plant life T"},
        "default": "default",
    },
    "fr": {
        "won": "Part des graines gagnées\npar le label coût unitaire",
        "won_bias": "Part des graines gagnées par le label coût unitaire,\nselon le biais β "
                    "du progrès technique (règle de prix par défaut)",
        "controls": "étendue des deux contrôles",
        "rate_gap": "Taux réalisé, label coût unitaire\nmoins label taux de profit",
        "price": "Variation de sa part des ventes\npar le prix",
        "entry_exit": "… par les entrées et sorties",
        "accumulation": "Variation de sa part de capacité\npar l'accumulation",
        "bias": "Biais β", "weight": "Poids λ du prix de production",
        "weight_short": "Poids λ",
        "won_lambda": "Part des graines gagnées par\nle label coût unitaire",
        "periods_200": "200 périodes", "periods_400": "400 périodes",
        "hurdle": "Taux plancher du label taux\nde profit, rapporté à r̄",
        "hurdle_mean": "moyenne sur les\npériodes et les firmes",
        "hurdle_order": "à ses commandes",
        "choice": "Ses installations face au\nchoix de la règle du coût unitaire",
        "premium": "coût unitaire : plus cher de", "saved": "capital : moins cher de",
        "rates": "Taux des installations commandées pendant la simulation : attendu à la "
                 "commande, et réalisé",
        "lam_0": "jugé au prix de la firme (λ = 0)",
        "lam_1": "jugé au prix de production (λ = 1)",
        "expected": "attendu", "realised": "réalisé", "general": "taux général r̄",
        "rows": ("label taux de profit,\ncommandé en phase haute", "label taux de "
                 "profit,\ncommandé en guerre de prix", "label coût unitaire,\ncommandé "
                 "en phase haute", "label coût unitaire,\ncommandé en guerre de prix"),
        "rate": "Taux de profit", "lost": "Part de la\ndemande perdue",
        "oat": {"chi": "sélection χ", "payout": "distribution d", "price_cut": "baisse c",
                "entry_speed": "entrée θ", "plant_life": "durée T"},
        "default": "défaut",
    },
}


def number(value: float, language: str, digits: int = 2) -> str:
    """A number as the language writes it: a decimal comma in French."""
    text = f"{value:.{digits}f}".rstrip("0").rstrip(".") if digits else f"{value:.0f}"
    return text.replace(".", ",") if language == "fr" else text


def ticks(axis, language: str, which: str = "y", digits: int = 2, percent: bool = False):
    """Tick labels in the language's number format."""
    def label(value, _):
        if percent:
            return number(100 * value, language, 0) + " %"
        return number(value, language, digits)
    target = axis.yaxis if which == "y" else axis.xaxis
    target.set_major_formatter(FuncFormatter(label))


def save(figure, name: str, language: str) -> None:
    IMAGES.mkdir(parents=True, exist_ok=True)
    figure.savefig(IMAGES / f"{name}_{language}.pdf", bbox_inches="tight")
    figure.savefig(IMAGES / f"{name}_{language}.png", bbox_inches="tight", dpi=170)
    plt.close(figure)


def band(axis, rows: pd.DataFrame, x: list) -> None:
    """The range of the two controls' intervals over the cells, as a grey wash."""
    low = rows[["ctrl_uc_low", "ctrl_pr_low"]].min().min()
    high = rows[["ctrl_uc_high", "ctrl_pr_high"]].max().max()
    axis.fill_between([min(x), max(x)], low, high, color=style.MUTED, alpha=0.18,
                      linewidth=0, zorder=1)
    axis.axhline(0.5, color=style.AXIS, linewidth=0.8)


def fig_bias(extra: pd.DataFrame, language: str) -> None:
    words = TEXT[language]
    levels = (0, 0.25, 0.5, 1, 1.5, 2, 3, 4, 6)
    cells = [("defaults", "defaults") if level == 1.5 else ("bias", f"beta_{level:g}")
             for level in levels]
    rows = pd.concat([extra[(extra.experiment == block) & (extra.cell == cell)]
                      for block, cell in cells])
    x = list(range(len(levels)))
    names = [number(level, language) for level in levels]
    figure = plt.figure(figsize=(style.WIDTH, 4.3), constrained_layout=True)
    grid = figure.add_gridspec(2, 3, height_ratios=[1.25, 1])
    won = figure.add_subplot(grid[0, :2])
    gap = figure.add_subplot(grid[0, 2])
    band(won, rows, [-0.4, len(levels) - 0.6])
    style.dots(won, x, rows.share_won, style.UNIT_COST, rows.won_low, rows.won_high)
    won.set_title(words["won_bias"])
    won.set_ylim(0.0, 1.02)
    won.set_xlim(-0.4, len(levels) - 0.6)
    won.annotate(words["controls"], (len(levels) - 0.7, 0.36), ha="right", fontsize=7,
                 color=style.SECONDARY)
    gap.axhline(0.0, color=style.AXIS, linewidth=0.8)
    style.dots(gap, x, rows.rate_gap, style.SECONDARY, rows.rate_gap - rows.rate_gap_half,
               rows.rate_gap + rows.rate_gap_half)
    gap.set_title(words["rate_gap"])
    ticks(gap, language, digits=3)
    ticks(won, language)
    panels = [figure.add_subplot(grid[1, index]) for index in range(3)]
    for axis, column in zip(panels, ("ds_price", "ds_entry_exit", "dk_accumulation")):
        axis.axhline(0.0, color=style.AXIS, linewidth=0.8)
        style.dots(axis, x, rows[column], style.SECONDARY)
        axis.set_title(words[column.split("_", 1)[1]])
        axis.set_ylim(-0.05, 0.42)
        ticks(axis, language)
    for axis in panels[1:]:
        axis.tick_params(labelleft=False)
    # The narrow panels name every other level, the wide one all of them.
    sparse = [name if index % 2 == 0 else "" for index, name in enumerate(names)]
    won.set_xticks(x, names)
    for axis in (gap, *panels):
        axis.set_xticks(x, sparse)
    for axis in (won, gap, *panels):
        axis.grid(axis="x", visible=False)
    panels[1].set_xlabel(words["bias"])
    save(figure, "figA_bias", language)


def fig_lambda(plan: pd.DataFrame, extra: pd.DataFrame, labels: pd.DataFrame,
               language: str) -> None:
    words = TEXT[language]
    figure, (won, hurdle, choice) = plt.subplots(
        1, 3, figsize=(style.WIDTH, 2.9), constrained_layout=True,
        gridspec_kw={"width_ratios": [1.25, 1, 1]})
    # The share won at 200 periods on the largest number of seeds run, and at 400 periods.
    short = pd.concat([
        extra[extra.cell == "defaults"],
        plan[plan.cell.isin(["lam_0.25_cost_edge", "lam_0.5_cost_edge"])],
        extra[(extra.experiment == "lambda")]])
    long = extra[extra.experiment == "horizon"]
    lambdas = [0.0, 0.25, 0.5, 0.75, 1.0]
    band(won, pd.concat([short, long]), [-0.06, 1.06])
    style.dots(won, lambdas, short.share_won, style.LOW, short.won_low, short.won_high)
    style.dots(won, [0.0, 1.0], long.share_won, style.HIGH, long.won_low, long.won_high)
    won.annotate(words["periods_400"], (1.0, long.share_won.iloc[-1]), xytext=(7, 0),
                 textcoords="offset points", va="center", fontsize=7, color=style.INK)
    won.annotate(words["periods_200"], (1.0, short.share_won.iloc[-1]), xytext=(7, 0),
                 textcoords="offset points", va="center", fontsize=7, color=style.INK)
    won.set_title(words["won_lambda"])
    won.set_ylim(0.0, 1.02)

    # The hurdle of the profit-rate label: the mean of the period table, and at its orders.
    e3 = plan[plan.cell.str.match(r"lam_[\d.]+_cost_edge$")]
    hurdle.axhline(1.0, color=style.AXIS, linewidth=0.8)
    style.dots(hurdle, lambdas, e3.hurdle_okishio / RBAR, style.MUTED)
    traced = labels[labels.cell.str.startswith("cost_edge_lam") & (labels.label == "okishio")]
    style.dots(hurdle, [0.0, 0.5, 1.0], traced.hurdle_at_order / RBAR, style.PROFIT_RATE)
    hurdle.annotate(words["hurdle_order"], (0.0, traced.hurdle_at_order.iloc[0] / RBAR),
                    xytext=(7, 2), textcoords="offset points", fontsize=7, color=style.INK)
    hurdle.annotate(words["hurdle_mean"], (0.5, e3.hurdle_okishio.iloc[2] / RBAR),
                    xytext=(0, -36), textcoords="offset points", fontsize=7,
                    color=style.INK, ha="center")
    hurdle.set_title(words["hurdle"])
    hurdle.set_ylim(0.8, 1.7)

    # What the profit-rate label orders, against what the unit-cost rule would have chosen.
    choice.axhline(0.0, color=style.AXIS, linewidth=0.8)
    style.dots(choice, [0.0, 0.5, 1.0], traced.premium, style.PROFIT_RATE)
    style.dots(choice, [0.0, 0.5, 1.0], traced.capital_saved, style.MUTED)
    choice.annotate(words["premium"], (0.5, traced.premium.iloc[1]), xytext=(0, -13),
                    textcoords="offset points", fontsize=7, color=style.INK, ha="center")
    choice.annotate(words["saved"], (0.5, traced.capital_saved.iloc[1]), xytext=(0, 8),
                    textcoords="offset points", fontsize=7, color=style.INK, ha="center")
    choice.set_title(words["choice"])
    choice.set_ylim(0.0, 0.25)
    ticks(choice, language, percent=True)
    ticks(won, language)
    ticks(hurdle, language, digits=1)
    for axis in (won, hurdle, choice):
        axis.set_xticks(lambdas, [number(value, language) for value in lambdas])
        axis.set_xlim(-0.08, 1.08)
    # Room at the right of the first panel for the names of its two curves.
    won.set_xlim(-0.08, 1.62)
    hurdle.set_xlabel(words["weight"])
    save(figure, "figB_lambda", language)


def fig_rates(phases: pd.DataFrame, language: str) -> None:
    words = TEXT[language]
    order = (("okishio", "boom"), ("okishio", "war"), ("shaikh", "boom"), ("shaikh", "war"))
    colours = {"okishio": style.PROFIT_RATE, "shaikh": style.UNIT_COST}
    figure, panels = plt.subplots(1, 2, figsize=(style.WIDTH, 2.6), sharey=True,
                                  constrained_layout=True)
    places = list(range(len(order)))[::-1]
    for axis, cell, title in zip(panels, ("cost_edge_lam_0", "cost_edge_lam_1"),
                                 (words["lam_0"], words["lam_1"])):
        axis.axvline(RBAR, color=style.AXIS, linewidth=0.8)
        for place, (label, phase) in zip(places, order):
            row = phases[(phases.cell == cell) & (phases.label == label)
                         & (phases.phase == phase)].iloc[0]
            colour = colours[label]
            axis.hlines(place, row.realised, row.expected, color=colour, linewidth=1.0,
                        zorder=2)
            axis.plot(row.expected, place, linestyle="none", marker="o",
                      markersize=style.MARKER, markerfacecolor=style.SURFACE,
                      markeredgecolor=colour, markeredgewidth=1.2, zorder=3)
            axis.plot(row.realised, place, linestyle="none", marker="o",
                      markersize=style.MARKER, color=colour, markeredgecolor=style.SURFACE,
                      markeredgewidth=style.RING, zorder=4)
        axis.set_title(title)
        axis.set_xlim(0.08, 0.40)
        axis.set_ylim(-0.6, len(order) - 0.4)
        axis.grid(axis="y", visible=False)
        ticks(axis, language, which="x")
    panels[0].set_yticks(places, words["rows"])
    # The two marks are named once, on the first row of the first panel.
    top = phases[(phases.cell == "cost_edge_lam_0") & (phases.label == "okishio")
                 & (phases.phase == "boom")].iloc[0]
    panels[0].annotate(words["expected"], (top.expected, places[0]), xytext=(0, 7),
                       textcoords="offset points", ha="center", fontsize=7, color=style.INK)
    panels[0].annotate(words["realised"], (top.realised, places[0]), xytext=(0, 7),
                       textcoords="offset points", ha="center", fontsize=7, color=style.INK)
    panels[1].annotate(words["general"], (RBAR, places[0] + 0.42), xytext=(4, 0),
                       textcoords="offset points", fontsize=7, color=style.SECONDARY)
    figure.supxlabel(words["rates"], fontsize=8.0, color=style.SECONDARY)
    save(figure, "figC_rates", language)


def fig_short(plan: pd.DataFrame, extra: pd.DataFrame, labels: pd.DataFrame,
              language: str) -> None:
    words = TEXT[language]
    figure, (bias, won, hurdle) = plt.subplots(
        1, 3, figsize=(style.WIDTH, 2.35), constrained_layout=True,
        gridspec_kw={"width_ratios": [1.45, 1.25, 1]})

    # Left: the share won on nine levels of the bias, at the default rule.
    levels = (0, 0.25, 0.5, 1, 1.5, 2, 3, 4, 6)
    cells = [("defaults", "defaults") if level == 1.5 else ("bias", f"beta_{level:g}")
             for level in levels]
    rows = pd.concat([extra[(extra.experiment == block) & (extra.cell == cell)]
                      for block, cell in cells])
    x = list(range(len(levels)))
    band(bias, rows, [-0.4, len(levels) - 0.6])
    style.dots(bias, x, rows.share_won, style.UNIT_COST, rows.won_low, rows.won_high)
    bias.set_xticks(x, [number(level, language) for level in levels])
    bias.set_xlim(-0.4, len(levels) - 0.6)
    bias.set_xlabel(words["bias"])
    bias.set_title(words["won_lambda"])
    bias.grid(axis="x", visible=False)

    # Centre: the share won against lambda, at 200 and at 400 periods.
    short = pd.concat([
        extra[extra.cell == "defaults"],
        plan[plan.cell.isin(["lam_0.25_cost_edge", "lam_0.5_cost_edge"])],
        extra[(extra.experiment == "lambda")]])
    long = extra[extra.experiment == "horizon"]
    lambdas = [0.0, 0.25, 0.5, 0.75, 1.0]
    band(won, pd.concat([short, long]), [-0.06, 1.06])
    style.dots(won, lambdas, short.share_won, style.LOW, short.won_low, short.won_high)
    style.dots(won, [0.0, 1.0], long.share_won, style.HIGH, long.won_low, long.won_high)
    won.annotate(words["periods_400"], (1.0, long.share_won.iloc[-1]), xytext=(7, 0),
                 textcoords="offset points", va="center", fontsize=7, color=style.INK)
    won.annotate(words["periods_200"], (1.0, short.share_won.iloc[-1]), xytext=(7, 0),
                 textcoords="offset points", va="center", fontsize=7, color=style.INK)
    won.set_title(words["won_lambda"])
    won.set_xlim(-0.08, 1.7)
    won.tick_params(labelleft=False)
    for axis in (bias, won):
        axis.set_ylim(0.0, 1.02)
    ticks(bias, language)

    # Right: the hurdle of the profit-rate label, the mean and at its orders.
    e3 = plan[plan.cell.str.match(r"lam_[\d.]+_cost_edge$")]
    traced = labels[labels.cell.str.startswith("cost_edge_lam") & (labels.label == "okishio")]
    hurdle.axhline(1.0, color=style.AXIS, linewidth=0.8)
    style.dots(hurdle, lambdas, e3.hurdle_okishio / RBAR, style.MUTED)
    style.dots(hurdle, [0.0, 0.5, 1.0], traced.hurdle_at_order / RBAR, style.PROFIT_RATE)
    hurdle.annotate(words["hurdle_order"], (0.0, traced.hurdle_at_order.iloc[0] / RBAR),
                    xytext=(7, 2), textcoords="offset points", fontsize=7, color=style.INK)
    hurdle.annotate(words["hurdle_mean"], (0.5, e3.hurdle_okishio.iloc[2] / RBAR),
                    xytext=(0, -30), textcoords="offset points", fontsize=7,
                    color=style.INK, ha="center")
    hurdle.set_title(words["hurdle"])
    hurdle.set_ylim(0.8, 1.7)
    hurdle.set_xlim(-0.08, 1.08)
    ticks(hurdle, language, digits=1)
    for axis in (won, hurdle):
        axis.set_xticks(lambdas, [number(value, language) for value in lambdas])
        axis.set_xlabel(words["weight_short"])
    save(figure, "fig3_short", language)


def fig_oat(extra: pd.DataFrame, language: str) -> None:
    words = TEXT[language]
    levels = {"chi": (0.25, 0.5, 1.0, 2.0, 4.0), "payout": (0.25, 0.5, 0.75),
              "price_cut": (0.01, 0.02, 0.035, 0.05), "entry_speed": (1.0, 5.0, 10.0),
              "plant_life": (7, 10, 15)}
    default = {"chi": 1.0, "payout": 0.5, "price_cut": 0.02, "entry_speed": 5.0,
               "plant_life": 10}
    figure, panels = plt.subplots(2, len(levels), figsize=(style.WIDTH, 3.6), sharey="row",
                                  constrained_layout=True,
                                  gridspec_kw={"height_ratios": [1.3, 1],
                                               "width_ratios": [5, 3, 4.8, 3, 3]})
    for column, (name, values) in enumerate(levels.items()):
        cells = ["defaults" if value == default[name] else f"{name}_{value:g}"
                 for value in values]
        rows = pd.concat([extra[extra.cell == cell] for cell in cells])
        x = list(range(len(values)))
        won, lost = panels[0, column], panels[1, column]
        band(won, rows, [-0.5, len(values) - 0.5])
        style.dots(won, x, rows.share_won, style.UNIT_COST, rows.won_low, rows.won_high)
        style.dots(lost, x, rows.lost_share, style.SECONDARY)
        won.set_title(words["oat"][name])
        won.set_ylim(0.0, 1.02)
        lost.set_ylim(0.0, 0.55)
        names = [number(value, language, 3) for value in values]
        for axis in (won, lost):
            axis.set_xlim(-0.5, len(values) - 0.5)
            axis.set_xticks(x, names)
            axis.grid(axis="x", visible=False)
        won.tick_params(labelbottom=False)
        # The default level is marked on the lower axis.
        place = values.index(default[name])
        lost.get_xticklabels()[place].set_fontweight("bold")
    ticks(panels[0, 0], language)
    ticks(panels[1, 0], language)
    panels[0, 0].set_ylabel(words["won"], fontsize=7.5)
    panels[1, 0].set_ylabel(words["lost"], fontsize=7.5)
    save(figure, "figD_oat", language)


if __name__ == "__main__":
    style.apply()
    plan = pd.read_csv(TABLES / "shares_plan.csv")
    extra = pd.read_csv(TABLES / "shares_complementary.csv")
    labels = pd.read_csv(TABLES / "trace_by_label.csv")
    phases = pd.read_csv(TABLES / "trace_by_phase.csv")
    for language in ("en", "fr"):
        fig_bias(extra, language)
        fig_lambda(plan, extra, labels, language)
        fig_rates(phases, language)
        fig_oat(extra, language)
        fig_short(plan, extra, labels, language)
    print(sorted(path.name for path in IMAGES.glob("fig*.png")))
