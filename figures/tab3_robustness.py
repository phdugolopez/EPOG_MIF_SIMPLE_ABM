"""Table 3: the robustness checks against the baseline (E1). For each check, the share of
seeds won by the unit-cost label with its interval, beyond drift or not, the controls'
shares, the final capacity share, the demand lost and the share of seeds that pass the gate
in each population.

    python3 -m figures.tab3_robustness [folder]

Writes outputs/figures/tab3_robustness.md. Needs no matplotlib.
"""
import csv
import pathlib
import sys

ROWS = (("Baseline (E1)", "E1", "baseline"),
        ("Reserve: flow", "robustness", "reserve_flow"),
        ("Reserve: all funds", "robustness", "reserve_all_funds"),
        ("No overtime", "robustness", "no_overtime"),
        ("Entrant at the lowest price", "robustness", "entry_lowest"),
        ("Designs never public", "robustness", "private_designs"),
        ("6 firms", "robustness", "firms_6"),
        ("60 firms (50 seeds)", "robustness", "firms_60"),
        ("Payout 0.5", "robustness", "payout_0.5"),
        ("χ = 0.5", "robustness", "chi_0.5"),
        ("Entrant's parent drawn by share", "robustness", "entry_label_share"))


def by_cell(path: pathlib.Path) -> dict:
    with open(path, newline="") as file:
        return {(row["cell"], row["population"]): row for row in csv.DictReader(file)}


def share(row: dict) -> str:
    if row["share_won"] == "":
        return "–"
    return (f"{float(row['share_won']):.2f} [{float(row['won_low']):.2f}, "
            f"{float(row['won_high']):.2f}]")


def main(folder: str = "outputs", out: str = "outputs/figures") -> pathlib.Path:
    folder = pathlib.Path(folder)
    cells = {name: by_cell(folder / name / "cells.csv") for name in ("E1", "robustness")}
    lines = ["| Check | Share won | Beyond drift | All unit-cost | All profit-rate | "
             "Final capacity share | Demand lost | Gate (mixed, UC, PR) |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for words, name, cell in ROWS:
        found = cells[name]
        mixed = found[cell, "mixed"]
        controls = [found[cell, "all_unit_cost"], found[cell, "all_profit_rate"]]
        drift = {"True": "yes", "False": "no"}.get(mixed.get("beyond_drift", ""), "–")
        gate = ", ".join(f"{float(row['gate_pass']):.2f}" for row in [mixed] + controls)
        lines.append(f"| {words} | {share(mixed)} | {drift} | {share(controls[0])} | "
                     f"{share(controls[1])} | {float(mixed['cap_share_end']):.2f} | "
                     f"{float(mixed['lost_share']):.3f} | {gate} |")
    path = pathlib.Path(out) / "tab3_robustness.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")
    return path


if __name__ == "__main__":
    print(main(*sys.argv[1:]))
