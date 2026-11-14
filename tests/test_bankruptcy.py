"""Bankruptcy (v4-choices.md, departures, 13 Nov): the equation, the exit rule with it, the
accounting identity that defines the result, and the option in a run."""
import unittest
from dataclasses import replace
from math import fsum

from equations.entry_bankruptcy import bankrupt
from equations.entry_exit_rule import leaving
from model.model import build, run
from model.scheduler import STEPS, close_period
from parameters import Parameters


class TestEquation(unittest.TestCase):
    def test_a_firm_is_bankrupt_past_the_share_of_its_capital(self):
        self.assertFalse(bankrupt(-499.0, 1000.0, 0.5))
        self.assertFalse(bankrupt(-500.0, 1000.0, 0.5))
        self.assertTrue(bankrupt(-501.0, 1000.0, 0.5))
        self.assertFalse(bankrupt(200.0, 1000.0, 0.5))

    def test_the_default_share_is_one_half_and_the_option_is_off(self):
        self.assertEqual(Parameters().bankruptcy_loss, 0.5)
        self.assertEqual(Parameters().bankruptcy, "off")


class TestExitRule(unittest.TestCase):
    def test_a_bankrupt_firm_leaves_whatever_its_share(self):
        out = leaving([0.5, 0.3, 0.2], [100.0, 60.0, 40.0], 0.01, 2, [False, True, False])
        self.assertEqual(out, [False, True, False])

    def test_min_firms_keeps_the_largest_bankrupt_firms(self):
        out = leaving([0.5, 0.3, 0.2], [100.0, 60.0, 40.0], 0.01, 2, [True, True, True])
        self.assertEqual(out, [False, False, True])

    def test_without_flags_the_rule_is_unchanged(self):
        shares = [0.5, 0.3, 0.195, 0.005]
        capacities = [100.0, 0.0, 60.0, 20.0]
        self.assertEqual(leaving(shares, capacities, 0.01, 2),
                         leaving(shares, capacities, 0.01, 2, [False] * 4))


class TestResult(unittest.TestCase):
    def test_net_worth_is_capital_in_plus_result_when_nothing_is_paid_out(self):
        """With no dividend and no withdrawn reserve, cash plus the book value of the plants,
        in operation and on order, is the capital at entry plus the result."""
        params = replace(Parameters(), periods=80, payout=0.0, reserve="always")
        industry = build(params, seed=3)
        for _ in range(params.periods):
            for step in STEPS:
                step(industry)
            for firm in industry.firms:
                worth = firm.cash + fsum(plant.book_value
                                         for plant in firm.plants + firm.pending_plants)
                self.assertAlmostEqual(worth, firm.capital_in + firm.result - firm.write_offs,
                                       delta=1e-6 * max(1.0, firm.capital_in))
            close_period(industry)


class TestOption(unittest.TestCase):
    def test_off_is_the_model_without_bankruptcy(self):
        params = replace(Parameters(), periods=60)
        self.assertEqual(run(params, 5).rows, run(replace(params, bankruptcy="off"), 5).rows)

    def test_on_with_no_loss_allowed_makes_firms_leave(self):
        base = replace(Parameters(), periods=120, payout=0.0, pricing="universal",
                       reserve="always", tech_change="categories", chi=4.0,
                       rule_okishio="unit_cost")
        exits_off = sum(row["exits"] for row in run(base, 7).rows)
        harsh = replace(base, bankruptcy="on", bankruptcy_loss=0.0)
        exits_on = sum(row["exits"] for row in run(harsh, 7).rows)
        self.assertGreater(exits_on, exits_off)

    def test_a_misspelt_level_is_refused(self):
        with self.assertRaises(ValueError):
            build(replace(Parameters(), bankruptcy="yes"), 0)


if __name__ == "__main__":
    unittest.main()
