"""The tables of docs/results/v5-results.md, from the files of the harness (v5-plan.md,
section 10: how each hypothesis is read).

    python3 -m experiments.read_v5 [outputs]

It reads cells.csv and runs.csv of E0, E1, E2, E3, E6, E7 and the robustness checks and
writes outputs/read/tables.md: the gate, a table a experiment (share won by the unit-cost
label with its Wilson interval and the controls', beyond drift or not, the final capacity
share, the decomposition of the change of share, the demand lost, the gate by population,
errors), the measures of each hypothesis with their 95 % intervals, and the verdict that
section 10 of the plan gives. Numpy is not needed.
"""
import csv
import pathlib
import sys

from experiments.gate import gate, read_cells, report, verdicts
from experiments.populations import CONTROLS
from experiments.stats import disjoint, mean_interval

EXPERIMENTS = ("E1", "E2", "E3", "E6", "E7", "robustness")
POPULATION_WORDS = {"mixed": "mixed", "all_unit_cost": "all unit-cost",
                    "all_profit_rate": "all profit-rate"}
RBAR = 0.16
INITIAL_PRICE = 100.0


def read(path: pathlib.Path) -> list[dict]:
    with open(path, newline="") as file:
        return list(csv.DictReader(file))


def number(text) -> float | None:
    if text in ("", None):
        return None
    if text in ("True", "False"):
        return float(text == "True")
    return float(text)


def cells_of(folder: pathlib.Path, name: str) -> dict:
    """The rows of cells.csv of an experiment, by (cell, population)."""
    return {(row["cell"], row["population"]): row for row in read(folder / name / "cells.csv")}


def runs_of(folder: pathlib.Path, name: str) -> list[dict]:
    """The runs of an experiment that did not fail."""
    return [row for row in read(folder / name / "runs.csv") if not row["error"]]


def share(row: dict) -> str:
    """The share won with its interval, as text."""
    if row["share_won"] == "":
        return "–"
    return (f"{float(row['share_won']):.2f} [{float(row['won_low']):.2f}, "
            f"{float(row['won_high']):.2f}]")


def interval(values: list[float], digits: int = 3) -> str:
    mean, low, high = mean_interval(values)
    return f"{mean:.{digits}f} [{low:.{digits}f}, {high:.{digits}f}]"


def column(runs: list[dict], cell: str, population: str, key: str) -> list[float]:
    """A column of the runs of a cell and population, where it is defined."""
    values = [number(row[key]) for row in runs
              if row["cell"] == cell and row["population"] == population]
    return [value for value in values if value is not None]


def difference(runs: list[dict], cell: str, population: str, first: str,
               second: str) -> list[float]:
    """first less second, run by run, where both are defined."""
    out = []
    for row in runs:
        if row["cell"] == cell and row["population"] == population:
            a = number(row[first])
            b = number(row[second])
            if a is not None and b is not None:
                out.append(a - b)
    return out


def experiment_table(cells: dict) -> list[str]:
    """One row a cell: the mixed population against its controls."""
    lines = ["| Cell | Share won, mixed | All unit-cost | All profit-rate | Beyond drift | "
             "Final capacity share | Through the price | Entry and exit | Accumulation | "
             "Demand lost | Gate (mixed, UC, PR) | Errors |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    names = list(dict.fromkeys(cell for cell, _ in cells))
    for name in names:
        mixed = cells.get((name, "mixed"))
        if mixed is None:
            continue
        controls = [cells.get((name, control)) for control in CONTROLS]
        gate_shares = [f"{float(row['gate_pass']):.2f}" if row else "–"
                       for row in [mixed] + controls]
        errors = sum(int(row["n_error"]) for row in [mixed] + controls if row)
        drift = {"True": "yes", "False": "no"}.get(mixed.get("beyond_drift", ""), "–")
        lines.append(
            f"| {name} | {share(mixed)} | "
            + " | ".join(share(row) if row else "–" for row in controls)
            + f" | {drift} | {float(mixed['cap_share_end']):.2f} | "
            f"{float(mixed['ds_price']):+.3f} | {float(mixed['ds_entry_exit']):+.3f} | "
            f"{float(mixed['dk_accumulation']):+.3f} | {float(mixed['lost_share']):.3f} | "
            f"{', '.join(gate_shares)} | {errors} |")
    return lines


def wins_beyond_drift(row: dict, above: bool) -> bool:
    """The share won is beyond drift and above (or below) one half."""
    if row.get("beyond_drift") != "True" or row["share_won"] == "":
        return False
    return (float(row["share_won"]) > 0.5) == above


def low_high(row: dict) -> tuple[float, float]:
    return float(row["won_low"]), float(row["won_high"])


def hypotheses(folder: pathlib.Path) -> list[str]:
    """The measures of each hypothesis and the verdict of section 10 of the plan."""
    e1 = cells_of(folder, "E1")
    e2 = cells_of(folder, "E2")
    e3 = cells_of(folder, "E3")
    e6 = cells_of(folder, "E6")
    e7 = cells_of(folder, "E7")
    r1 = runs_of(folder, "E1")
    r3 = runs_of(folder, "E3")
    r7 = runs_of(folder, "E7")
    out = ["## Hypotheses", ""]

    # H1.
    rows = {"baseline": e1["baseline", "mixed"], "beta_0.5": e1["beta_0.5", "mixed"],
            "true": e7["knowledge_true", "mixed"], "true, beta 0.5":
            e7["knowledge_true_beta_0.5", "mixed"], "none": e7["knowledge_none", "mixed"],
            "none, beta 0.5": e7["knowledge_none_beta_0.5", "mixed"]}
    wins = [wins_beyond_drift(rows[key], True)
            for key in ("baseline", "beta_0.5", "true", "true, beta 0.5")]
    loses = [wins_beyond_drift(rows[key], False) for key in ("none", "none, beta 0.5")]
    out += ["### H1", ""] + [f"- {key}: {share(row)}, beyond drift "
                             f"{row.get('beyond_drift')}" for key, row in rows.items()]
    for mutant in ("shaikh", "okishio"):
        cell = f"invader_{mutant}"
        control = "all_profit_rate" if mutant == "shaikh" else "all_unit_cost"
        mixed = e6[cell, "mixed"]
        other = e6[cell, control]
        out.append(f"- E6, one {mutant} invader: mutant's final share "
                   f"{float(mixed['mutant_share_end']):.3f} "
                   f"[{float(mixed['mutant_share_end_low']):.3f}, "
                   f"{float(mixed['mutant_share_end_high']):.3f}] against "
                   f"{float(other['mutant_share_end']):.3f} "
                   f"[{float(other['mutant_share_end_low']):.3f}, "
                   f"{float(other['mutant_share_end_high']):.3f}] in its control; invades "
                   f"(share > 0.1) in {float(mixed['invaded']):.2f} of seeds against "
                   f"{float(other['invaded']):.2f}")
    verdict = "met" if all(wins) and all(loses) else "not met"
    if not all(row.get("beyond_drift") == "True" for row in rows.values()):
        verdict += "; within drift in part"
    out += [f"- Verdict: {verdict}", ""]

    # H2.
    shares = {"0": e2["beta_0", "mixed"], "0.5": e2["beta_0.5", "mixed"],
              "1.5": e1["baseline", "mixed"], "3": e2["beta_3", "mixed"]}
    out += ["### H2", ""] + [f"- beta = {key}: {share(row)}, beyond drift "
                             f"{row.get('beyond_drift')}" for key, row in shares.items()]
    zero = shares["0"]
    needs_bias = zero.get("beyond_drift") != "True" or float(zero["share_won"]) < 0.5
    grows = (float(shares["3"]["share_won"]) > float(shares["1.5"]["share_won"])
             and disjoint(low_high(shares["3"]), low_high(shares["1.5"])))
    out += [f"- Verdict: {'met' if needs_bias and not grows else 'not met'} (needs the "
            f"bias: {needs_bias}; keeps growing from 1.5 to 3: {grows})", ""]

    # H3.
    out += ["### H3", ""]
    met = True
    for cell in ("knowledge_none", "knowledge_none_beta_0.5"):
        price = column(r7, cell, "mixed", "ds_price")
        mean, low, high = mean_interval(price)
        row = e7[cell, "mixed"]
        accumulation = column(r7, cell, "mixed", "dk_accumulation")
        entry = column(r7, cell, "mixed", "ds_entry_exit")
        out.append(f"- {cell}: change of the sales share through the price "
                   f"{interval(price)}, through entry and exit {interval(entry)}, capacity "
                   f"share through accumulation {interval(accumulation)}; share won "
                   f"{share(row)}")
        met = met and low <= 0.0 and wins_beyond_drift(row, False)
    for cell in ("baseline", "beta_0.5"):
        out.append(f"- E1 {cell}: through the price "
                   f"{interval(column(r1, cell, 'mixed', 'ds_price'))}, entry and exit "
                   f"{interval(column(r1, cell, 'mixed', 'ds_entry_exit'))}, accumulation "
                   f"{interval(column(r1, cell, 'mixed', 'dk_accumulation'))}")
    out += [f"- Verdict: {'met' if met else 'not met'}", ""]

    # H5a and H5b.
    base = e1["baseline", "mixed"]
    lam200 = e3["lam_1_T200", "mixed"]
    lam400 = e3["lam_1_T400", "mixed"]
    lam0_400 = e3["lam_0_T400", "mixed"]
    slower = float(lam200["share_won"]) < float(base["share_won"]) and disjoint(
        low_high(lam200), low_high(base))
    rising = float(lam400["share_won"]) > float(lam200["share_won"])
    out += ["### H5a", "",
            f"- lambda = 0, 200 periods (E1): {share(base)}",
            f"- lambda = 1, 200 periods: {share(lam200)}, beyond drift "
            f"{lam200.get('beyond_drift')}",
            f"- lambda = 1, 400 periods: {share(lam400)}, beyond drift "
            f"{lam400.get('beyond_drift')}",
            f"- lambda = 0, 400 periods: {share(lam0_400)}",
            f"- Verdict: {'met' if slower and rising else 'not met'} (slower at 200: "
            f"{slower}; higher at 400 than at 200: {rising})", ""]
    h0 = column(r1, "baseline", "mixed", "hurdle_orders_okishio")
    h1 = column(r3, "lam_1_T200", "mixed", "hurdle_orders_okishio")
    lower = mean_interval(h1)[2] < mean_interval(h0)[1]
    out += ["### H5b", "",
            f"- hurdle of the profit-rate label at its orders, lambda = 0: {interval(h0)}",
            f"- lambda = 1: {interval(h1)}",
            f"- Verdict: {'met' if lower else 'not met'}", ""]

    # H6a and H6b.
    out += ["### H6a and H6b", ""]
    h6a = True
    h6b = True
    for cell in ("baseline", "beta_0.5"):
        gap = difference(r1, cell, "mixed", "expected_rate_okishio", "rate_okishio")
        net = difference(r1, cell, "mixed", "rate_net_okishio", "rate_net_shaikh")
        out += [f"- E1 {cell}: expected rate of the profit-rate label "
                f"{interval(column(r1, cell, 'mixed', 'expected_rate_okishio'))}, realised "
                f"{interval(column(r1, cell, 'mixed', 'rate_okishio'))}, gap "
                f"{interval(gap)}",
                f"- E1 {cell}: realised net of write-offs, profit-rate "
                f"{interval(column(r1, cell, 'mixed', 'rate_net_okishio'))}, unit-cost "
                f"{interval(column(r1, cell, 'mixed', 'rate_net_shaikh'))}, difference "
                f"{interval(net)}; before write-offs "
                f"{interval(column(r1, cell, 'mixed', 'rate_okishio'))} and "
                f"{interval(column(r1, cell, 'mixed', 'rate_shaikh'))}"]
        h6a = h6a and mean_interval(gap)[1] > 0.0
        h6b = h6b and not mean_interval(net)[1] > 0.0
    out += [f"- Verdict H6a: {'met' if h6a else 'not met'}; H6b: "
            f"{'met' if h6b else 'not met'}", ""]

    # H7.
    out += ["### H7", ""]
    met = True
    for cell in ("baseline", "beta_0.5"):
        for population in ("all_unit_cost", "all_profit_rate", "mixed"):
            price = column(r1, cell, population, "pop_end")
            rate = column(r1, cell, population, "rate_initial_price")
            out.append(f"- E1 {cell}, {POPULATION_WORDS[population]}: price of production "
                       f"at the end {interval(price, 1)}, rate at the initial price "
                       f"{interval(rate)}")
            mean_price = mean_interval(price)
            mean_rate = mean_interval(rate)
            if population == "all_unit_cost":
                met = met and mean_price[1] > INITIAL_PRICE and mean_rate[2] < RBAR
            if population == "all_profit_rate":
                met = met and mean_price[2] < INITIAL_PRICE and mean_rate[1] > RBAR
    out += [f"- Verdict: {'met' if met else 'not met'}", ""]
    return out


def main(folder: str = "outputs") -> pathlib.Path:
    folder = pathlib.Path(folder)
    found = verdicts(read_cells(folder / "E0"))
    text = ["# Tables of version 5", "", "## The gate (frozen model)", "", "```",
            report(found), "```", f"Gate holds: {gate(found)}", ""]
    for name in EXPERIMENTS:
        text += [f"## {name}", ""] + experiment_table(cells_of(folder, name)) + [""]
    text += hypotheses(folder)
    path = folder / "read" / "tables.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(text) + "\n")
    return path


if __name__ == "__main__":
    print(main(*sys.argv[1:]))
