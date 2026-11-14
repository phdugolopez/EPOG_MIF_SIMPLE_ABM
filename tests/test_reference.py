"""The reference of version 4 (v5-plan.md, sections 11 and 14, gap 1).

tests/fixtures/v4_reference.json.gz holds the period table of version 4 at its defaults for
seeds 0 to 4, written in stage 1 with every float as json writes it (repr, which reads back
exactly). Stage 2 deletes what version 5 removes; with the settings below the model must
still give every column of that table, exactly.

    python3 tests/test_reference.py --write     # stage 1 only: store the reference
"""
import gzip
import json
import pathlib
import sys
import unittest
from dataclasses import replace

from model.model import run
from parameters import Parameters

FIXTURE = pathlib.Path(__file__).resolve().parent / "fixtures" / "v4_reference.json.gz"
SEEDS = range(5)
# The settings under which version 5 is version 4.
V4_SETTINGS = {"knowledge": "true", "firms_per_pair": 1, "payout": 0.5, "entry_label": "share"}


def v4_parameters() -> Parameters:
    return replace(Parameters(), **V4_SETTINGS)


def stored() -> dict:
    """The stored tables, by seed."""
    with gzip.open(FIXTURE, "rt") as file:
        return {int(seed): rows for seed, rows in json.load(file).items()}


def write() -> None:
    tables = {seed: run(v4_parameters(), seed).rows for seed in SEEDS}
    with gzip.open(FIXTURE, "wt") as file:
        # A count summed from numpy booleans is a numpy integer: json writes its value.
        json.dump(tables, file, default=lambda number: number.item())


class TestReference(unittest.TestCase):
    def test_every_column_of_the_reference_is_reproduced_exactly(self):
        for seed, reference in stored().items():
            rows = run(v4_parameters(), seed).rows
            with self.subTest(seed=seed):
                self.assertEqual(len(rows), len(reference))
                for row, expected in zip(rows, reference):
                    actual = {key: row[key] for key in expected}
                    self.assertEqual(actual, expected, f"t={expected['t']}")

    def test_the_reference_has_five_seeds_of_200_periods_and_two_labels(self):
        tables = stored()
        self.assertEqual(sorted(tables), list(SEEDS))
        for rows in tables.values():
            self.assertEqual(len(rows), 400)


if __name__ == "__main__":
    if "--write" in sys.argv:
        write()
    else:
        unittest.main()
