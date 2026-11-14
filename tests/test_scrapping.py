"""Plants that leave: the three reasons, the switches of R2 and R3, and the depreciation
reserve (v5-model.md, section 2, "Step 4, plants that leave, and the reserve")."""
import unittest

from equations.common_capital_stays import capital_stays
from equations.scrapping_below_cost import periods_below_cost
from equations.scrapping_idle_plants import periods_idle
from equations.scrapping_retirement import retirement_reason
from helpers import add_firm, cash_total, empty_industry, industry, tallied
from markets.plant_market import remove_plant
from model.scheduler import produce_and_account, scrap_plants

COST = 137.5 * 20.0     # a plant of C at the default rate
RBAR = 0.16


class TestRules(unittest.TestCase):
    def test_periods_below_cost_are_consecutive(self):
        self.assertEqual(periods_below_cost(0, 60.0, 64.25), 1)
        self.assertEqual(periods_below_cost(1, 60.0, 64.25), 2)
        self.assertEqual(periods_below_cost(1, 64.25, 64.25), 0)
        self.assertEqual(periods_below_cost(1, 70.0, 64.25), 0)

    def test_periods_idle_are_consecutive(self):
        self.assertEqual(periods_idle(0, 0.0), 1)
        self.assertEqual(periods_idle(1, 0.0), 2)
        self.assertEqual(periods_idle(1, 3.5), 0)

    def test_a_plant_leaves_by_age_then_cost_then_idleness(self):
        self.assertEqual(retirement_reason(10, 10, 0, 0, 2, True, True), "age")
        self.assertEqual(retirement_reason(10, 10, 2, 2, 2, True, True), "age")
        self.assertEqual(retirement_reason(4, 10, 2, 2, 2, True, True), "cost")
        self.assertEqual(retirement_reason(4, 10, 1, 2, 2, True, True), "idle")
        self.assertIsNone(retirement_reason(9, 10, 1, 1, 2, True, True))

    def test_a_switch_that_is_off_removes_its_reason(self):
        self.assertEqual(retirement_reason(4, 10, 2, 2, 2, False, True), "idle")
        self.assertIsNone(retirement_reason(4, 10, 2, 0, 2, False, True))
        self.assertEqual(retirement_reason(4, 10, 0, 2, 2, True, False), None)
        self.assertEqual(retirement_reason(4, 10, 2, 2, 2, True, False), "cost")
        self.assertIsNone(retirement_reason(4, 10, 2, 2, 2, False, False))
        self.assertEqual(retirement_reason(10, 10, 2, 2, 2, False, False), "age")


class TestScrapPlants(unittest.TestCase):
    def firm(self, price=100.0, plants=2, age=0, **overrides):
        ind = empty_industry(**overrides)
        return ind, add_firm(ind, plants=plants, age=age, price=price, cash=20000.0)

    def step(self, ind, firm, sales):
        firm.sales = sales
        produce_and_account(ind)
        scrap_plants(ind)

    def test_a_plant_leaves_at_the_age_t(self):
        ind, firm = self.firm(age=8)
        self.step(ind, firm, 40.0)
        self.assertEqual(len(firm.plants), 2)
        self.step(ind, firm, 40.0)
        self.assertEqual(firm.plants, [])
        self.assertEqual(tallied(ind, "cap_retired_age", label="shaikh"), 40.0)

    def test_a_plant_leaves_after_two_periods_with_the_price_below_its_operating_cost(self):
        ind, firm = self.firm(price=60.0)
        self.step(ind, firm, 0.0)
        self.assertEqual([plant.below_cost for plant in firm.plants], [1, 1])
        self.step(ind, firm, 0.0)
        self.assertEqual(firm.plants, [])
        self.assertEqual(tallied(ind, "cap_retired_cost", label="shaikh"), 40.0)

    def test_one_period_above_the_cost_resets_the_count(self):
        ind, firm = self.firm(price=60.0)
        self.step(ind, firm, 0.0)
        firm.price = 70.0
        self.step(ind, firm, 40.0)
        firm.price = 60.0
        self.step(ind, firm, 0.0)
        self.assertEqual(len(firm.plants), 2)
        self.assertEqual([plant.below_cost for plant in firm.plants], [1, 1])

    def test_a_plant_leaves_after_two_periods_without_output(self):
        ind, firm = self.firm()
        self.step(ind, firm, 20.0)
        self.assertEqual([plant.idle for plant in firm.plants], [0, 1])
        self.step(ind, firm, 20.0)
        self.assertEqual(len(firm.plants), 1)
        self.assertEqual(tallied(ind, "cap_retired_idle", label="shaikh"), 20.0)

    def test_one_period_with_output_resets_the_idle_count(self):
        ind, firm = self.firm()
        self.step(ind, firm, 20.0)
        self.step(ind, firm, 30.0)
        self.step(ind, firm, 20.0)
        self.assertEqual(len(firm.plants), 2)

    def test_overtime_on_one_plant_leaves_the_other_idle(self):
        """Overtime starts only when every offered plant is full, so a plant is idle only if
        the firm sells no more than the normal capacity of the others."""
        ind, firm = self.firm()
        self.step(ind, firm, 20.0)
        self.step(ind, firm, 21.0)
        self.assertEqual([plant.output for plant in firm.plants], [20.0, 1.0])
        self.assertEqual([plant.idle for plant in firm.plants], [0, 0])

    def test_a_price_that_covers_the_operating_cost_and_not_the_unit_cost_keeps_a_plant(self):
        """At a price of 70 a plant of C covers its operating cost (64.25), not its unit cost
        (78): it runs and stays."""
        ind, firm = self.firm(price=70.0)
        self.step(ind, firm, 40.0)
        self.step(ind, firm, 40.0)
        self.assertEqual(len(firm.plants), 2)

    def test_without_r2_a_plant_below_its_operating_cost_stays(self):
        """At a price of 60 a plant of C is not offered: it is below cost and idle. Without
        R2 it leaves idle; without R2 and R3 it stays."""
        for switches, reason in (({}, "cap_retired_cost"),
                                 ({"scrap_below_cost": False}, "cap_retired_idle")):
            ind, firm = self.firm(price=60.0, **switches)
            self.step(ind, firm, 0.0)
            self.step(ind, firm, 0.0)
            self.assertEqual(firm.plants, [])
            self.assertEqual(tallied(ind, reason), 40.0)
        ind, firm = self.firm(price=60.0, scrap_below_cost=False, scrap_idle=False)
        for _ in range(4):
            self.step(ind, firm, 0.0)
        self.assertEqual(len(firm.plants), 2)

    def test_without_r3_an_idle_plant_stays(self):
        ind, firm = self.firm(scrap_idle=False)
        for _ in range(4):
            self.step(ind, firm, 20.0)
        self.assertEqual([plant.idle for plant in firm.plants], [0, 4])
        self.assertEqual(len(firm.plants), 2)

    def test_initial_plants_retire_on_the_dates_their_staggered_ages_give(self):
        """Without investment, a plant of initial age a leaves in period T - 1 - a."""
        ind = industry()
        left = {}
        for t in range(10):
            ind.time = t
            for firm in ind.firms:
                firm.sales = firm.capacity
            produce_and_account(ind)
            before = {firm.id: len(firm.plants) for firm in ind.firms}
            scrap_plants(ind)
            for firm in ind.firms:
                left.setdefault(firm.id, []).extend([t] * (before[firm.id] - len(firm.plants)))
        self.assertEqual(left[0], [1, 3, 4, 6, 8, 9])
        self.assertEqual(left[4], [1, 2, 4, 5, 7, 8, 9])
        self.assertTrue(all(firm.plants == [] for firm in ind.firms))

    def test_the_reserve_of_a_plant_that_leaves_joins_the_funds_without_a_plant_in_the_window(self):
        """A plant of age T leaves with a reserve equal to its cost, 2,750. The firm sold
        nothing, so its funds are the loss of 275, its last depreciation. No plant is left in
        the window of r_new, so the reserve joins the funds."""
        ind, firm = self.firm(plants=1, age=9)
        self.step(ind, firm, 0.0)
        self.assertEqual(firm.plants, [])
        self.assertIsNone(ind.r_new)
        self.assertAlmostEqual(firm.funds, 2475.0, places=9)
        self.assertAlmostEqual(firm.cash, 20000.0, places=9)


class TestCapitalStays(unittest.TestCase):
    def test_when_new_plants_earn_the_general_rate(self):
        self.assertTrue(capital_stays(0.20, RBAR))
        self.assertTrue(capital_stays(0.16, RBAR))
        self.assertFalse(capital_stays(0.1599, RBAR))
        self.assertFalse(capital_stays(-0.02, RBAR))

    def test_when_no_plant_is_in_the_window(self):
        self.assertTrue(capital_stays(None, RBAR))


class TestRemovePlant(unittest.TestCase):
    def leave(self, r_new, age=10, cash=5000.0, reason="age", reserve="conditional"):
        ind = empty_industry(reserve=reserve)
        firm = add_firm(ind, plants=2, age=age, cash=cash)
        ind.r_new = r_new
        remove_plant(ind, firm, firm.plants[0], reason)
        return ind, firm

    def test_reserve_released_joins_the_funds_and_moves_no_cash(self):
        for r_new in (0.16, 0.30, None):
            ind, firm = self.leave(r_new)
            self.assertEqual(len(firm.plants), 1)
            self.assertAlmostEqual(firm.funds, COST, places=9)
            self.assertEqual(firm.cash, 5000.0)
            self.assertEqual(tallied(ind, "cap_released", label="shaikh"), 20.0)
            self.assertEqual(tallied(ind, "withdrawn", label="shaikh"), 0.0)

    def test_reserve_withdrawn_is_paid_to_the_rest_of_the_economy(self):
        ind, firm = self.leave(0.10)
        self.assertEqual(len(firm.plants), 1)
        self.assertEqual(firm.funds, 0.0)
        self.assertAlmostEqual(firm.cash, 5000.0 - COST, places=9)
        self.assertAlmostEqual(ind.roe.cash, -5000.0 + COST, places=9)
        self.assertAlmostEqual(cash_total(ind), 0.0, places=9)
        self.assertAlmostEqual(tallied(ind, "withdrawn", label="shaikh"), COST, places=9)
        self.assertEqual(tallied(ind, "cap_released", label="shaikh"), 0.0)

    def test_a_firm_short_of_cash_pays_what_it_has(self):
        ind, firm = self.leave(0.10, cash=100.0)
        self.assertEqual(firm.cash, 0.0)
        self.assertEqual(firm.funds, 0.0)
        self.assertEqual(tallied(ind, "withdrawn", label="shaikh"), 100.0)
        self.assertAlmostEqual(cash_total(ind), 0.0, places=9)

    def test_a_plant_scrapped_early_releases_its_depreciation_and_writes_off_the_rest(self):
        for r_new, funds, cash in ((0.20, 0.3 * COST, 5000.0), (0.10, 0.0, 5000.0 - 0.3 * COST)):
            ind, firm = self.leave(r_new, age=3, reason="idle")
            self.assertAlmostEqual(firm.funds, funds, places=9)
            self.assertAlmostEqual(firm.cash, cash, places=9)
            self.assertAlmostEqual(firm.write_offs, 0.7 * COST, places=9)

    def test_under_flow_and_all_funds_a_plant_that_leaves_moves_no_money(self):
        for reserve in ("flow", "all_funds"):
            for r_new in (0.10, 0.30, None):
                ind, firm = self.leave(r_new, age=3, reserve=reserve)
                self.assertEqual(firm.funds, 0.0)
                self.assertEqual(firm.cash, 5000.0)
                self.assertEqual(tallied(ind, "withdrawn"), 0.0)
                self.assertEqual(tallied(ind, "cap_released"), 0.0)
                self.assertAlmostEqual(firm.write_offs, 0.7 * COST, places=9)
                self.assertEqual(tallied(ind, "cap_retired"), 20.0)

    def test_the_tally_counts_the_capacity_that_leaves_by_reason(self):
        for reason in ("age", "cost", "idle"):
            ind, firm = self.leave(0.20, reason=reason)
            self.assertEqual(tallied(ind, "cap_retired", label="shaikh"), 20.0)
            self.assertEqual(tallied(ind, "cap_retired_" + reason, label="shaikh"), 20.0)
            by_reason = sum(tallied(ind, "cap_retired_" + other)
                            for other in ("age", "cost", "idle"))
            self.assertEqual(by_reason, 20.0)
            self.assertEqual(tallied(ind, "cap_retired", label="okishio"), 0.0)

    def test_the_book_value_written_off_is_tallied(self):
        ind, firm = self.leave(0.20, age=3, reason="idle")
        self.assertAlmostEqual(tallied(ind, "written_off", firm=firm), 0.7 * COST, places=9)
        ind, firm = self.leave(0.20, age=10)
        self.assertEqual(tallied(ind, "written_off", firm=firm), 0.0)

    def test_the_tally_is_kept_by_firm(self):
        ind = empty_industry()
        first, second = add_firm(ind, plants=2, age=10), add_firm(ind, plants=2, age=10)
        remove_plant(ind, first, first.plants[0], "age")
        remove_plant(ind, second, second.plants[0], "idle")
        remove_plant(ind, second, second.plants[0], "idle")
        self.assertEqual(tallied(ind, "cap_retired", firm=first), 20.0)
        self.assertEqual(tallied(ind, "cap_retired", firm=second), 40.0)
        self.assertEqual(tallied(ind, "cap_retired", label="shaikh"), 60.0)
        self.assertEqual({flow.firm_id for flow in ind.tally}, {first.id, second.id})


if __name__ == "__main__":
    unittest.main()
