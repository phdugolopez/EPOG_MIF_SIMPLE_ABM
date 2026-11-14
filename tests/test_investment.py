"""Technical change and investment: the Marx-biased draw, retained earnings, the
depreciation reserve, the order of a plant, its delivery and the diffusion of a design
(v5-model.md, section 2, "Step 5, technical change and investment")."""
import unittest

from equations.investment_draw_marx import draw_marx
from equations.investment_retained_earnings import plants_affordable
from helpers import add_firm, cash_total, empty_industry, tallied
from markets.plant_market import buy_plant
from model.entities import Technique
from model.scheduler import invest, produce_and_account, scrap_plants, start_period

C, D1, D2 = 137.5 * 20.0, 142.31 * 20.0, 157.89 * 20.0      # the cost of a plant
REG_PRICE = 100.2614                                         # of D2 at the default rate


class TestDraws(unittest.TestCase):
    def test_marx_cuts_operating_cost_and_raises_capital(self):
        ucs, kappa = draw_marx(60.0, 150.0, 1.0, 0.0, 0.05, 1.5, 0.8)
        self.assertAlmostEqual(ucs, 57.0, places=12)
        self.assertAlmostEqual(kappa, 161.25, places=12)

    def test_marx_without_bias_leaves_capital_unchanged(self):
        for z in (-2.0, 0.0, 2.0):
            self.assertEqual(draw_marx(60.0, 150.0, 0.5, z, 0.05, 0.0, 0.8), (58.5, 150.0))

class TestInvestmentRules(unittest.TestCase):
    def test_retained_earnings_buy_whole_plants(self):
        self.assertEqual(plants_affordable(5500.0, 2750.0), 2)
        self.assertEqual(plants_affordable(5499.0, 2750.0), 1)
        self.assertEqual(plants_affordable(2749.0, 2750.0), 0)
        self.assertEqual(plants_affordable(-10.0, 2750.0), 0)

    def test_rounding_dust_does_not_cost_a_plant(self):
        self.assertEqual(plants_affordable(2750.0 - 1e-12, 2750.0), 1)

class TestInvest(unittest.TestCase):
    def firm(self, label="shaikh", price=100.0, funds=6000.0, cash=10000.0, plants=4,
             **overrides):
        overrides.setdefault("tech_change", "none")
        ind = empty_industry(**overrides)
        firm = add_firm(ind, label, plants=plants, price=price, cash=cash)
        firm.funds = funds
        firm.active = True
        ind.reg_price = REG_PRICE
        return ind, firm

    def test_unit_cost_firm_buys_the_lowest_unit_cost_its_funds_pay_for(self):
        ind, firm = self.firm()
        invest(ind)
        self.assertEqual([plant.technique.name for plant in firm.pending_plants], ["D2"])
        self.assertEqual(firm.hurdle, 0.0)
        self.assertAlmostEqual(firm.funds, 6000.0 - D2, places=9)
        self.assertAlmostEqual(firm.cash, 10000.0 - D2, places=9)
        self.assertEqual(tallied(ind, "orders_dearer", firm=firm), 0.0)

    def test_profit_rate_firm_buys_the_highest_rate_at_its_price(self):
        ind, firm = self.firm("okishio")
        invest(ind)
        self.assertEqual([plant.technique.name for plant in firm.pending_plants], ["D1", "D1"])
        self.assertAlmostEqual(firm.hurdle, (100.0 - 76.001) / 142.31, places=12)
        self.assertEqual(tallied(ind, "orders_dearer", firm=firm), 2.0)
        self.assertEqual(tallied(ind, "cap_ordered", firm=firm), 40.0)

    def test_below_85_the_two_rules_buy_the_same_technique(self):
        ind, firm = self.firm("okishio", price=80.0)
        invest(ind)
        self.assertEqual([plant.technique.name for plant in firm.pending_plants], ["D2"])
        self.assertEqual(tallied(ind, "orders_dearer", firm=firm), 0.0)

    def test_at_lambda_one_the_profit_rate_firm_judges_at_the_price_of_production(self):
        """At 100.26 D1 earns the most, 0.1705: the hurdle is just above the general rate."""
        ind, firm = self.firm("okishio", price=120.0, lam=1.0)
        invest(ind)
        self.assertEqual({plant.technique.name for plant in firm.pending_plants}, {"D1"})
        self.assertAlmostEqual(firm.hurdle, 0.1705, places=4)

    def test_retained_earnings_buy_the_plants_the_smaller_of_funds_and_cash_pays_for(self):
        for funds, cash, bought in ((10000.0, 4000.0, 1), (4000.0, 10000.0, 1),
                                    (10000.0, 10000.0, 3), (3000.0, 10000.0, 0)):
            ind, firm = self.firm(funds=funds, cash=cash)
            invest(ind)
            self.assertEqual(len(firm.pending_plants), bought, (funds, cash))
            self.assertGreaterEqual(firm.cash, 0.0)

    def test_negative_funds_buy_nothing(self):
        ind, firm = self.firm(funds=-500.0)
        invest(ind)
        self.assertEqual(firm.pending_plants, [])

    def test_an_order_records_the_hurdle_and_the_rate_expected_times_the_plants(self):
        """v5-model.md, section 4. A profit-rate firm at 100 orders 2 plants of D1, whose
        rate at 100 is its hurdle."""
        ind, firm = self.firm(label="okishio", funds=6000.0, cash=9000.0)
        invest(ind)
        self.assertEqual(len(firm.pending_plants), 2)
        rate = (100.0 - 61.77 - 14.231) / 142.31
        self.assertAlmostEqual(firm.hurdle, rate, places=9)
        self.assertAlmostEqual(tallied(ind, "hurdle_orders", firm=firm), 2 * rate, places=9)
        self.assertAlmostEqual(tallied(ind, "expected_orders", firm=firm), 2 * rate, places=9)

    def test_a_unit_cost_firm_records_a_hurdle_of_zero_and_the_rate_at_its_price(self):
        ind, firm = self.firm(funds=6000.0, cash=9000.0)
        invest(ind)
        self.assertEqual(len(firm.pending_plants), 1)                 # D2: 3,157.8
        self.assertEqual(tallied(ind, "hurdle_orders", firm=firm), 0.0)
        rate = (100.0 - 59.21 - 15.789) / 157.89
        self.assertAlmostEqual(tallied(ind, "expected_orders", firm=firm), rate, places=9)

    def test_without_an_order_nothing_is_recorded(self):
        ind, firm = self.firm(funds=100.0, cash=9000.0)
        invest(ind)
        self.assertEqual(tallied(ind, "hurdle_orders", firm=firm), 0.0)
        self.assertEqual(tallied(ind, "expected_orders", firm=firm), 0.0)

    def test_the_order_of_the_firms_does_not_matter(self):
        orders = []
        for reverse in (False, True):
            ind = empty_industry()
            for label in ("shaikh", "okishio", "shaikh"):
                firm = add_firm(ind, label, plants=3, cash=9000.0)
                firm.funds = 7000.0
                firm.active = True
            ind.reg_price = REG_PRICE
            if reverse:
                ind.firms.reverse()
            invest(ind)
            orders.append({firm.id: [plant.technique.ucs for plant in firm.pending_plants]
                           for firm in ind.firms})
        self.assertEqual(orders[0], orders[1])


class TestTechnicalChange(unittest.TestCase):
    def firm(self, label="shaikh", active=True, **overrides):
        overrides.setdefault("draw_prob", 1.0)
        ind = empty_industry(**overrides)
        firm = add_firm(ind, label, plants=4, price=100.0)
        firm.active = active
        ind.reg_price = REG_PRICE
        return ind, firm

    def flows(self, ind, firm):
        return tallied(ind, "drawn", firm=firm), tallied(ind, "kept", firm=firm)

    def test_an_active_firm_draws_from_its_best_technique_and_keeps_what_its_rule_prefers(self):
        ind, firm = self.firm(bias=0.0)              # a cut in operating cost: both rules keep it
        invest(ind)
        design = firm.known[0]
        self.assertEqual(self.flows(ind, firm), (1.0, 1.0))
        self.assertEqual(design.kappa, 157.89)       # drawn from D2, the lowest unit cost
        self.assertLess(design.ucs, 59.21)
        self.assertEqual(design.name, "0.0")
        self.assertIsNone(design.first_run)
        self.assertNotIn(design, ind.public)

    def test_the_profit_rate_firm_draws_from_the_technique_its_rule_prefers(self):
        ind, firm = self.firm("okishio", bias=0.0)
        invest(ind)
        self.assertEqual(firm.known[0].kappa, 142.31)        # D1, the highest rate at 100

    def test_a_firm_that_was_not_active_does_not_draw(self):
        ind, firm = self.firm(active=False)
        invest(ind)
        self.assertEqual(self.flows(ind, firm), (0.0, 0.0))

    def test_a_firm_draws_one_period_in_five_at_the_default(self):
        drawn = 0.0
        ind, firm = self.firm(draw_prob=0.2)
        for _ in range(500):
            ind.tally = []
            invest(ind)
            drawn += tallied(ind, "drawn", firm=firm)
        self.assertGreater(drawn, 70.0)
        self.assertLess(drawn, 130.0)

    def test_without_technical_change_no_firm_draws(self):
        ind, firm = self.firm(tech_change="none")
        invest(ind)
        self.assertEqual(self.flows(ind, firm), (0.0, 0.0))
        self.assertEqual(firm.known, [])

    def test_a_design_that_ties_is_not_kept(self):
        ind, firm = self.firm(design_step=0.0)
        invest(ind)
        self.assertEqual(self.flows(ind, firm), (1.0, 0.0))
        self.assertEqual(firm.known, [])

    def test_a_design_that_raises_the_unit_cost_is_not_kept(self):
        ind, firm = self.firm(bias=50.0, bias_spread=0.0)
        invest(ind)
        self.assertEqual(self.flows(ind, firm), (1.0, 0.0))

    def test_the_firm_buys_the_design_it_has_just_kept(self):
        ind, firm = self.firm(bias=0.0)
        firm.cash = 20000.0
        firm.funds = 20000.0
        ind.roe.cash = -20000.0
        invest(ind)
        self.assertTrue(all(plant.technique is firm.known[0] for plant in firm.pending_plants))
        self.assertGreater(len(firm.pending_plants), 0)

    def test_a_firm_takes_five_numbers_a_period_whatever_it_draws(self):
        """The stream is at the same place after three periods with or without a design."""
        after = []
        for overrides in ({"tech_change": "none"}, {"draw_prob": 1.0}, {"draw_prob": 0.5}):
            ind, firm = self.firm(**overrides)
            for _ in range(3):
                invest(ind)
            after.append(firm.rng.random())
        self.assertEqual(len(set(after)), 1)

    def test_a_firm_reads_its_own_stream_only(self):
        ind = empty_industry(draw_prob=1.0, bias=0.0)
        firms = [add_firm(ind, plants=2) for _ in range(2)]
        for firm in firms:
            firm.active = True
        ind.reg_price = REG_PRICE
        before = ind.rng.bit_generator.state
        invest(ind)
        self.assertEqual(ind.rng.bit_generator.state, before)
        self.assertNotEqual(firms[0].known[0].ucs, firms[1].known[0].ucs)


class TestReserve(unittest.TestCase):
    def last_period_of_a_plant(self, rival_price, **overrides):
        """A firm sells the output of its one plant, aged 9, at its unit cost: no profit. Its
        cash is the depreciation accumulated on the plant. The public menu is C alone. A
        rival's new plant sets r_new: 0.23 at a price of 110, 0.09 at a price of 90."""
        ind = empty_industry(tech_change="none", **overrides)
        ind.public = ind.public[:1]
        firm = add_firm(ind, plants=1, age=9, price=78.0, cash=0.9 * C)
        rival = add_firm(ind, "okishio", plants=1, age=0, price=rival_price)
        firm.sales = 20.0
        rival.sales = 20.0
        produce_and_account(ind)
        scrap_plants(ind)
        invest(ind)
        return ind, firm

    def assert_replaced(self, ind, firm):
        self.assertEqual(firm.plants, [])
        self.assertEqual(len(firm.pending_plants), 1)
        self.assertAlmostEqual(firm.cash, 0.0, places=6)
        self.assertAlmostEqual(firm.funds, 0.0, places=6)
        self.assertAlmostEqual(cash_total(ind), 0.0, places=6)

    def assert_withdrawn(self, ind, firm):
        self.assertEqual(firm.plants, [])
        self.assertEqual(firm.pending_plants, [])
        self.assertAlmostEqual(firm.cash, 0.0, places=6)
        self.assertAlmostEqual(firm.funds, 0.0, places=6)
        self.assertAlmostEqual(tallied(ind, "withdrawn", firm=firm), C, places=6)
        self.assertAlmostEqual(cash_total(ind), 0.0, places=6)

    def test_with_r_new_above_rbar_a_firm_with_no_profit_replaces_its_plant(self):
        ind, firm = self.last_period_of_a_plant(rival_price=110.0)
        self.assertAlmostEqual(firm.profit, 0.0, places=9)
        self.assertGreater(ind.r_new, 0.16)
        self.assert_replaced(ind, firm)

    def test_with_r_new_below_rbar_the_reserve_is_paid_out_and_the_plant_is_not_replaced(self):
        ind, firm = self.last_period_of_a_plant(rival_price=90.0)
        self.assertLess(ind.r_new, 0.16)
        self.assert_withdrawn(ind, firm)

class TestAllFunds(unittest.TestCase):
    """v5-model.md, the option `reserve` = all_funds: a firm orders plants only if new
    plants earned the general rate, and otherwise pays out all its funds."""

    def firm(self, r_new, funds=6000.0, cash=9000.0):
        ind = empty_industry(tech_change="none", reserve="all_funds")
        firm = add_firm(ind, plants=2, cash=cash)
        firm.funds = funds
        ind.r_new = r_new
        ind.reg_price = REG_PRICE
        invest(ind)
        return ind, firm

    def test_with_new_plants_at_the_general_rate_it_orders_as_under_retained_earnings(self):
        for r_new in (0.16, 0.30, None):
            ind, firm = self.firm(r_new)
            self.assertEqual(len(firm.pending_plants), 1)               # 6,000 / 3,157.8
            self.assertEqual(tallied(ind, "withdrawn"), 0.0)

    def test_below_it_it_orders_nothing_and_pays_out_its_funds(self):
        ind, firm = self.firm(0.10)
        self.assertEqual(firm.pending_plants, [])
        self.assertAlmostEqual(tallied(ind, "withdrawn"), 6000.0, places=9)
        self.assertAlmostEqual(firm.funds, 0.0, places=9)
        self.assertAlmostEqual(firm.cash, 3000.0, places=9)
        self.assertAlmostEqual(cash_total(ind), 0.0, places=9)

    def test_it_pays_out_its_funds_as_far_as_they_are_in_cash(self):
        ind, firm = self.firm(0.10, funds=6000.0, cash=2500.0)
        self.assertAlmostEqual(tallied(ind, "withdrawn"), 2500.0, places=9)
        self.assertAlmostEqual(firm.funds, 3500.0, places=9)
        self.assertEqual(firm.cash, 0.0)

    def test_negative_funds_pay_nothing_out(self):
        ind, firm = self.firm(0.10, funds=-100.0)
        self.assertEqual(tallied(ind, "withdrawn"), 0.0)
        self.assertEqual(firm.funds, -100.0)


class TestBuyPlant(unittest.TestCase):
    def setUp(self):
        self.industry = empty_industry()
        self.firm = add_firm(self.industry, cash=10000.0)
        self.firm.funds = 4000.0
        self.d2 = self.industry.public[2]
        self.cost = self.d2.kappa * 20.0

    def test_the_firm_pays_now_and_its_funds_fall(self):
        buy_plant(self.industry, self.firm, self.d2, "ordered")
        self.assertAlmostEqual(self.firm.cash, 10000.0 - self.cost, places=9)
        self.assertAlmostEqual(self.firm.funds, 4000.0 - self.cost, places=9)
        self.assertAlmostEqual(self.industry.roe.cash, -10000.0 + self.cost, places=9)
        self.assertAlmostEqual(cash_total(self.industry), 0.0, places=9)

    def test_the_plant_is_new_and_on_order(self):
        buy_plant(self.industry, self.firm, self.d2, "ordered")
        plant = self.firm.pending_plants[0]
        self.assertIs(plant.technique, self.d2)
        self.assertEqual((plant.capacity, plant.age, plant.cost, plant.book_value),
                         (20.0, 0, self.cost, self.cost))
        self.assertEqual(self.firm.capacity, 20.0)

    def test_the_tally_separates_orders_from_entry(self):
        buy_plant(self.industry, self.firm, self.d2, "ordered")
        buy_plant(self.industry, self.firm, self.d2, "entry")
        flows = [tallied(self.industry, key, firm=self.firm)
                 for key in ("cap_ordered", "cap_entry", "orders")]
        self.assertEqual(flows, [20.0, 20.0, 2.0])

    def test_a_plant_ordered_in_t_is_in_operation_from_t_plus_1(self):
        buy_plant(self.industry, self.firm, self.d2, "ordered")
        self.assertEqual(len(self.firm.plants), 1)
        self.industry.time = 1
        start_period(self.industry)
        self.assertEqual(len(self.firm.plants), 2)
        self.assertEqual(self.firm.pending_plants, [])
        self.assertEqual(self.firm.capacity, 40.0)

    def test_the_start_of_a_period_empties_the_tally(self):
        buy_plant(self.industry, self.firm, self.d2, "ordered")
        self.assertEqual(len(self.industry.tally), 2)
        self.industry.time = 1
        start_period(self.industry)
        self.assertEqual(self.industry.tally, [])


class TestDiffusion(unittest.TestCase):
    def build_a_private_design(self, design=None, **overrides):
        """Firm 0 orders a plant of its own design in period 0, among two firms. By default
        the design is cheaper and heavier than D2, so it beats no technique of the menu."""
        ind = empty_industry(**overrides)
        owner = add_firm(ind, cash=10000.0)
        add_firm(ind, label="okishio")
        design = design or Technique("design", 55.0, 170.0)
        owner.known.append(design)
        buy_plant(ind, owner, design, "ordered")
        return ind, owner, design

    def step_to(self, ind, t):
        ind.time = t
        start_period(ind)

    def test_a_design_is_public_two_periods_after_its_first_plant_produces(self):
        ind, owner, design = self.build_a_private_design()
        self.assertIsNone(design.first_run)
        self.step_to(ind, 1)
        self.assertEqual(design.first_run, 1)
        self.assertIn(design, ind.waiting)
        self.step_to(ind, 2)
        self.assertNotIn(design, ind.public)
        self.assertIn(design, owner.known)
        self.step_to(ind, 3)
        self.assertIn(design, ind.public)
        self.assertNotIn(design, ind.waiting)
        self.assertNotIn(design, owner.known)
        self.assertEqual(len(ind.public), 4)

    def test_the_public_menu_keeps_its_frontier(self):
        """A design with a lower unit cost and less capital than D2 takes its place."""
        better = Technique("better than D2", 58.0, 150.0)
        ind, owner, design = self.build_a_private_design(design=better)
        for t in (1, 2):
            self.step_to(ind, t)
            self.assertEqual([technique.name for technique in ind.public], ["C", "D1", "D2"])
        self.step_to(ind, 3)
        self.assertEqual([technique.name for technique in ind.public],
                         ["C", "D1", "better than D2"])

    def test_a_design_never_becomes_public_without_a_lag(self):
        ind, owner, design = self.build_a_private_design(public_lag=None)
        for t in range(1, 12):
            self.step_to(ind, t)
        self.assertNotIn(design, ind.public)
        self.assertIn(design, owner.known)

    def test_a_design_that_is_never_built_stays_private(self):
        ind = empty_industry()
        owner = add_firm(ind)
        design = Technique("design", 55.0, 170.0)
        owner.known.append(design)
        for t in range(1, 12):
            self.step_to(ind, t)
        self.assertNotIn(design, ind.public)
        self.assertIsNone(design.first_run)

    def test_an_initial_technique_is_not_made_public_twice(self):
        ind = empty_industry()
        firm = add_firm(ind, cash=10000.0)
        buy_plant(ind, firm, ind.public[1], "ordered")
        for t in range(1, 6):
            self.step_to(ind, t)
        self.assertEqual(len(ind.public), 3)
        self.assertEqual(ind.waiting, [])


if __name__ == "__main__":
    unittest.main()
