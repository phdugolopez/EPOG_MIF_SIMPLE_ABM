"""The populations an experiment runs its cells on, as parameter overrides (v5-plan.md,
section 9).

A cell is run for every population of its experiment on the same seeds. In a control both
labels follow one rule, so a label that wins there wins by drift. `invasion` gives the
initial population of E6.
"""
from parameters import LABELS

POPULATIONS = {
    "mixed": {},                                         # each label on its own rule
    "all_unit_cost": {"rule_okishio": "unit_cost"},      # control: both on the unit-cost rule
    "all_profit_rate": {"rule_shaikh": "profit_rate"},   # control: both on the profit-rate rule
}
CONTROLS = ("all_unit_cost", "all_profit_rate")
ALL = ("mixed",) + CONTROLS


def invasion(mutant: str, residents: int = 29, technique: str = "D1",
             output: float = 120.0) -> dict:
    """E6: thirty firms of 6 plants on D1, 29 of the resident label and one of the mutant
    label, one firm per pair, without mutation at entry (v5-choices.md, reading 15)."""
    resident = LABELS[1] if mutant == LABELS[0] else LABELS[0]
    start = ((technique, resident, output),) * residents + ((technique, mutant, output),)
    return {"start": start, "firms_per_pair": 1, "mutation": 0.0}
