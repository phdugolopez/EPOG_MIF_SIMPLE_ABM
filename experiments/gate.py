"""Reads cells.csv of an experiment and says, line by line and population by population,
whether E0a and E0b hold (v5-model.md, section 5; v5-plan.md, section 8).

    python3 -m experiments.gate outputs/E0

For each cell run in the two controls it prints the seeds that pass each line of the gate
and all six, in each population, and whether the cell holds: at least 9 seeds of 10 pass
every line, in both populations. It ends with status 1 when E0a or E0b is in the file and
does not hold: then no other experiment is read.
"""
import csv
import pathlib
import sys

from experiments.populations import CONTROLS
from experiments.summary import GATE_LINES

GATE_CELLS = ("E0a", "E0b")
HOLDS_AT = 0.9
WORDS = {"g1": "G1 rate of new plants near rbar", "g2": "G2 reverts to rbar",
         "g3": "G3 price near the price of production", "g4": "G4 average rates apart",
         "g5": "G5 demand served, capacity follows", "g6": "G6 the industry survives",
         "gate": "every line"}


def read_cells(folder) -> list[dict]:
    """The rows of cells.csv in a folder of the harness."""
    with open(pathlib.Path(folder) / "cells.csv", newline="") as file:
        return list(csv.DictReader(file))


def passed(row: dict, column: str) -> int:
    """The seeds of a row of cells.csv in which a column of true and false is true: its
    mean times the seeds that ran."""
    seeds = int(row["n_seeds"]) - int(row["n_error"])
    return round(float(row[column]) * seeds)


def verdicts(cells: list[dict]) -> list[dict]:
    """One verdict for each cell that has its two controls, in the order of the file."""
    by_cell = {}
    for row in cells:
        by_cell.setdefault(row["cell"], {})[row["population"]] = row
    out = []
    for cell, rows in by_cell.items():
        if all(control in rows for control in CONTROLS):
            controls = [rows[control] for control in CONTROLS]
            seeds = [int(row["n_seeds"]) - int(row["n_error"]) for row in controls]
            counts = {line: [passed(row, line + "_ok") for row in controls]
                      for line in GATE_LINES}
            counts["gate"] = [passed(row, "gate_pass") for row in controls]
            errors = [int(row["n_error"]) for row in controls]
            holds = all(k >= HOLDS_AT * n and n > 0 for k, n in zip(counts["gate"], seeds))
            out.append({"cell": cell, "seeds": seeds, "errors": errors, "counts": counts,
                        "holds": holds})
    return out


def report(found: list[dict]) -> str:
    """The verdicts as lines of text, the two controls in the order unit cost, profit rate."""
    lines = []
    for verdict in found:
        lines.append(f"{verdict['cell']}: seeds passing, all unit-cost and all profit-rate "
                     f"({verdict['seeds'][0]} and {verdict['seeds'][1]} seeds; errors "
                     f"{verdict['errors'][0]} and {verdict['errors'][1]})")
        for line, words in WORDS.items():
            counts = verdict["counts"][line]
            lines.append(f"  {words:42s} {counts[0]:4d} {counts[1]:4d}")
        holds = "holds" if verdict["holds"] else "does not hold"
        lines.append(f"  {verdict['cell']} {holds}: at least {HOLDS_AT:.0%} of seeds must pass "
                     f"every line in both populations")
    return "\n".join(lines)


def gate(found: list[dict]) -> bool | None:
    """Whether E0a and E0b both hold; None when neither is in the file."""
    held = [verdict["holds"] for verdict in found if verdict["cell"] in GATE_CELLS]
    if not held:
        return None
    return all(held)


if __name__ == "__main__":
    found = verdicts(read_cells(sys.argv[1]))
    print(report(found))
    held = gate(found)
    if held is None:
        print("Neither E0a nor E0b is in this file: these verdicts are outside the gate.")
    elif held:
        print("The gate holds.")
    else:
        print("The gate does not hold. Read nothing else.")
        sys.exit(1)
