"""The experiments as cells (v5-plan.md, section 9; v5-model.md, section 7).

An experiment is a dictionary of cells. A cell has its parameter overrides, the populations
it is run on and its number of seeds; it is run for each of its populations on the same
seeds, from SEED_START. The points of the Morris screening are cells too, built in
experiments/morris.py.
"""
from experiments.populations import ALL, CONTROLS, invasion
from parameters import LABELS

SEED_START = 10_000                 # seeds 0 to 99 are for the tests (v5-plan.md, conventions)
NO_DRAWS = {"tech_change": "none"}
E0_SEEDS = 50


def name(value) -> str:
    """A number as it appears in a cell name: 0.5 -> "0.5", 0.25 -> "0.25", 1.0 -> "1"."""
    return f"{value:g}"


def cells(named: dict, populations: tuple, seeds: int) -> dict:
    """Cells that share their populations and their number of seeds."""
    return {cell: {"overrides": overrides, "populations": populations, "seeds": seeds}
            for cell, overrides in named.items()}


def gate_cells(**setting) -> dict:
    """E0a, without technical change, and E0b, with it, in the two controls on 50 seeds,
    with a setting added to both (v5-model.md, sections 5 and 8)."""
    return cells({"E0a": {**NO_DRAWS, **setting}, "E0b": dict(setting)}, CONTROLS, E0_SEEDS)


def invasion_cell(mutant: str) -> dict:
    """One cell of E6: one firm of the mutant label among 29 of the other, against the
    control in which the mutant follows the residents' rule."""
    control = "all_profit_rate" if mutant == LABELS[0] else "all_unit_cost"
    return {"overrides": invasion(mutant), "populations": ("mixed", control), "seeds": 200,
            "mutant": mutant}


EXPERIMENTS = {
    # The gate: does the industry behave, without and with technical change?
    "E0": gate_cells(),
    # Which rule wins, and what does it do to the price? The baseline, and at beta = 0.5.
    "E1": cells({"baseline": {}, "beta_0.5": {"bias": 0.5}}, ALL, 500),
    # Does the advantage need the bias? (beta = 1.5 is E1.)
    "E2": cells({"beta_" + name(bias): {"bias": bias} for bias in (0.0, 0.5, 3.0)}, ALL, 200),
    # Does the evaluation price matter? (lambda = 0 at 200 periods is E1.)
    "E3": cells({"lam_1_T200": {"lam": 1.0},
                 "lam_1_T400": {"lam": 1.0, "periods": 400},
                 "lam_0_T400": {"lam": 0.0, "periods": 400}}, ALL, 200),
    # Can one firm of a rule invade the other?
    "E6": {f"invader_{mutant}": invasion_cell(mutant) for mutant in LABELS},
    # What must firms know? (published is E1.)
    "E7": cells({f"knowledge_{level}{tag}": {"knowledge": level, **bias}
                 for tag, bias in (("", {}), ("_beta_0.5", {"bias": 0.5}))
                 for level in ("true", "none")}, ALL, 200),
    # Do the devices matter?
    "robustness": {
        **cells({"reserve_flow": {"reserve": "flow"},
                 "reserve_all_funds": {"reserve": "all_funds"},
                 "no_overtime": {"u_max": 1.0},
                 "entry_lowest": {"entry_price": "lowest"},
                 "private_designs": {"public_lag": None},
                 "firms_6": {"firms_per_pair": 1},
                 "payout_0.5": {"payout": 0.5},
                 "chi_0.5": {"chi": 0.5},
                 "entry_label_share": {"entry_label": "share"}}, ALL, 200),
        **cells({"firms_60": {"firms_per_pair": 10}}, ALL, 50),
    },
}


def runs(experiment: dict) -> int:
    """The number of runs of an experiment."""
    return sum(len(cell["populations"]) * cell["seeds"] for cell in experiment.values())
