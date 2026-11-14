"""The initial industry: the menu, the staggered ages, parameters, entities, the population
of model.build, the check of the options and the random streams (v5-model.md, section 2,
"Setting and accounts")."""
import unittest
from dataclasses import FrozenInstanceError, fields, replace

from equations.common_hurdle import hurdle
from equations.common_profit_rate import profit_rate_at_price
from equations.common_regulating_price import price_of_production
from equations.common_technique_choice import choose_technique
from equations.common_unit_cost import unit_cost
from equations.setup_initial_plants import initial_ages
from helpers import cash_total, industry, menu
from model.entities import Firm, Plant, Technique
from parameters import LABELS, OPTIONS, SHAIKH_MENU, START, Parameters



class TestMenu(unittest.TestCase):
    def test_the_public_menu_is_shaikh_s_table(self):
        public = [(technique.name, technique.ucs, technique.kappa)
                  for technique in industry().public]
        self.assertEqual(public, list(SHAIKH_MENU))

    def test_unit_costs_and_prices_of_production(self):
        costs = [round(unit_cost(ucs, kappa, 0.1), 3) for _, ucs, kappa in SHAIKH_MENU]
        self.assertEqual(costs, [78.0, 76.001, 74.999])
        prices = [round(price_of_production(ucs, kappa, 0.1, 0.16), 1)
                  for _, ucs, kappa in SHAIKH_MENU]
        self.assertEqual(prices, [100.0, 98.8, 100.3])

    def test_at_100_the_techniques_earn_the_table_s_multiples_of_the_general_rate(self):
        rates = [profit_rate_at_price(100.0, ucs, kappa, 0.1) for _, ucs, kappa in SHAIKH_MENU]
        self.assertEqual([round(rate / 0.16, 3) for rate in rates], [1.0, 1.054, 0.99])

    def test_the_rules_part_above_a_price_of_85_1(self):
        """The unit-cost rule picks D2 at every price; the profit-rate rule picks D1 above
        a price of about 85.1 (and C far above 100, from about 135)."""
        techniques = [Technique(*row) for row in SHAIKH_MENU]
        for price in (60.0, 75.0, 80.0, 85.0, 85.3, 90.0, 100.0, 120.0):
            h = hurdle("profit_rate", price, techniques, 0.1)
            chosen = choose_technique(techniques, h, 0.1).name
            self.assertEqual(choose_technique(techniques, 0.0, 0.1).name, "D2")
            self.assertEqual(chosen, "D1" if price > 85.2 else "D2", price)


class TestInitialAges(unittest.TestCase):
    def test_staggered_ages_of_the_initial_firms(self):
        self.assertEqual(initial_ages(120.0, 20.0, 10), [0, 1, 3, 5, 6, 8])
        self.assertEqual(initial_ages(140.0, 20.0, 10), [0, 1, 2, 4, 5, 7, 8])

    def test_number_of_plants_is_rounded_half_up_and_at_least_one(self):
        self.assertEqual(len(initial_ages(130.0, 20.0, 10)), 7)
        self.assertEqual(len(initial_ages(129.0, 20.0, 10)), 6)
        self.assertEqual(initial_ages(5.0, 20.0, 10), [0])

    def test_ages_stay_below_the_plant_life(self):
        for life in (7, 10, 19):
            for size in (10.0, 20.0, 40.0):
                ages = initial_ages(140.0, size, life)
                self.assertEqual(ages, sorted(ages))
                self.assertLess(max(ages), life)


class TestParameters(unittest.TestCase):
    def test_delta_is_derived_from_the_plant_life(self):
        self.assertEqual(Parameters().delta, 0.1)
        self.assertEqual(replace(Parameters(), plant_life=20).delta, 0.05)

    def test_parameters_cannot_be_changed_in_place(self):
        with self.assertRaises(FrozenInstanceError):
            Parameters().rbar = 0.05

    def test_the_defaults(self):
        p = Parameters()
        self.assertEqual((p.rbar, p.shortage_step, p.u_max), (0.16, 0.25, 1.2))
        self.assertEqual((p.entry_price, p.reserve), ("undercut", "conditional"))

    def test_the_removed_parameters_are_gone(self):
        """v5-model.md, section 2, "Removed"."""
        names = {field.name for field in fields(Parameters)}
        removed = {"pricing", "price_floor", "monopoly_cap", "shortage_rise", "scrap_cost",
                   "investment", "conflict_share", "menu_scaling", "growth", "bankruptcy",
                   "bankruptcy_loss", "u_target"}
        self.assertFalse(removed & names)

    def test_every_option_is_a_parameter_and_its_default_is_one_of_its_levels(self):
        p = Parameters()
        for name, levels in OPTIONS.items():
            self.assertIn(getattr(p, name), levels, name)

    def test_start_has_one_firm_per_technique_and_label(self):
        pairs = {(name, label) for name, label, _ in START}
        self.assertEqual(pairs, {(name, label) for name, _, _ in SHAIKH_MENU for label in LABELS})
        self.assertEqual(len(START), 6)

    def test_initial_capacity_and_demand(self):
        p = Parameters()
        plants = sum(len(initial_ages(output, p.plant_size, p.plant_life))
                     for _, _, output in p.start)
        self.assertEqual(plants * p.plant_size, 760.0)
        self.assertAlmostEqual(p.demand_ratio * plants * p.plant_size, 674.67, places=2)


class TestEntities(unittest.TestCase):
    def firm(self) -> Firm:
        technique = menu()[0]
        cost = technique.kappa * 20.0
        plants = [Plant(technique, 20.0, cost, cost) for _ in range(3)]
        return Firm(id=0, label="shaikh", rule="unit_cost", rng=None, born=0, price=100.0,
                    share=0.5, plants=plants)

    def test_capacity_is_the_sum_over_plants_in_operation(self):
        firm = self.firm()
        self.assertEqual(firm.capacity, 60.0)
        firm.pending_plants.append(firm.plants.pop())
        self.assertEqual(firm.capacity, 40.0)

    def test_objects_are_compared_by_identity(self):
        self.assertNotEqual(self.firm(), self.firm())
        self.assertIsNot(self.firm().plants, self.firm().plants)


class TestBaseline(unittest.TestCase):
    """v5-model.md, rule S4: thirty firms, five for each pair (technique, label)."""

    def setUp(self):
        self.industry = industry()
        self.firms = self.industry.firms

    def test_thirty_firms_five_for_each_pair(self):
        self.assertEqual(len(self.firms), 30)
        self.assertEqual([firm.id for firm in self.firms], list(range(30)))
        pairs = [(firm.plants[0].technique.name, firm.label) for firm in self.firms]
        self.assertEqual(pairs, [(name, label) for name in ("C", "D1", "D2")
                                 for label in LABELS] * 5)
        self.assertEqual([len(firm.plants) for firm in self.firms], [6, 6, 6, 6, 7, 7] * 5)

    def test_capacity_demand_and_shares(self):
        self.assertEqual(sum(firm.capacity for firm in self.firms), 3800.0)
        self.assertAlmostEqual(self.industry.demand_0, 3373.37, places=2)
        for firm in self.firms:
            self.assertAlmostEqual(firm.share, firm.capacity / 3800.0, places=12)
            self.assertAlmostEqual(firm.util, 340 / 383, places=12)
        self.assertAlmostEqual(cash_total(self.industry), 0.0, places=6)

    def test_under_flow_and_all_funds_the_initial_cash_is_in_the_funds(self):
        """v5-choices.md, reading 5: no plant releases anything under these levels."""
        for reserve in ("flow", "all_funds"):
            ind = industry(reserve=reserve)
            self.assertEqual([firm.funds for firm in ind.firms],
                             [firm.cash for firm in ind.firms])
        self.assertEqual({firm.funds for firm in self.firms}, {0.0})

    def test_the_payout_is_four_tenths(self):
        self.assertEqual(self.industry.params.payout, 0.4)


class TestInitialIndustry(unittest.TestCase):
    """The industry of version 4, one firm for each pair."""

    def setUp(self):
        self.industry = industry(firms_per_pair=1)
        self.firms = self.industry.firms

    def test_six_firms_one_per_technique_and_label(self):
        self.assertEqual([firm.id for firm in self.firms], list(range(6)))
        self.assertEqual([firm.label for firm in self.firms], ["shaikh", "okishio"] * 3)
        self.assertEqual([firm.rule for firm in self.firms], ["unit_cost", "profit_rate"] * 3)
        names = [firm.plants[0].technique.name for firm in self.firms]
        self.assertEqual(names, ["C", "C", "D1", "D1", "D2", "D2"])

    def test_plants_capacity_and_demand(self):
        self.assertEqual([len(firm.plants) for firm in self.firms], [6, 6, 6, 6, 7, 7])
        self.assertEqual(sum(firm.capacity for firm in self.firms), 760.0)
        self.assertAlmostEqual(self.industry.demand_0, 674.67, places=2)
        self.assertEqual(self.industry.demand, self.industry.demand_0)

    def test_staggered_ages_and_book_values(self):
        self.assertEqual([plant.age for plant in self.firms[0].plants], [0, 1, 3, 5, 6, 8])
        self.assertEqual([plant.age for plant in self.firms[4].plants], [0, 1, 2, 4, 5, 7, 8])
        for firm in self.firms:
            for plant in firm.plants:
                self.assertEqual(plant.cost, plant.technique.kappa * 20.0)
                self.assertAlmostEqual(plant.book_value, plant.cost * (1 - plant.age / 10),
                                       places=9)

    def test_prices_shares_and_utilisation(self):
        for firm in self.firms:
            self.assertEqual(firm.price, 100.0)
            self.assertAlmostEqual(firm.share, firm.capacity / 760.0, places=12)
            self.assertAlmostEqual(firm.sales, firm.share * self.industry.demand_0, places=9)
            self.assertAlmostEqual(firm.util, 340 / 383, places=12)
        self.assertAlmostEqual(sum(firm.share for firm in self.firms), 1.0, places=12)

    def test_cash_is_the_depreciation_accumulated_on_the_plants(self):
        cash = [round(firm.cash, 2) for firm in self.firms]
        self.assertEqual(cash, [6325.0, 6325.0, 6546.26, 6546.26, 8526.06, 8526.06])
        self.assertEqual([firm.funds for firm in self.firms], [0.0] * 6)
        self.assertAlmostEqual(self.industry.roe.cash, -42794.64, places=2)
        self.assertAlmostEqual(cash_total(self.industry), 0.0, places=9)

    def test_public_menu_and_no_private_design(self):
        self.assertEqual([technique.name for technique in self.industry.public],
                         ["C", "D1", "D2"])
        self.assertEqual([technique.first_run for technique in self.industry.public], [0, 0, 0])
        self.assertTrue(all(firm.known == [] for firm in self.firms))
        self.assertEqual(self.industry.tally, [])

    def test_controls_change_the_rule_and_keep_the_labels(self):
        control = industry(rule_okishio="unit_cost", firms_per_pair=1)
        self.assertEqual([firm.label for firm in control.firms], ["shaikh", "okishio"] * 3)
        self.assertEqual({firm.rule for firm in control.firms}, {"unit_cost"})
        control = industry(rule_shaikh="profit_rate", firms_per_pair=1)
        self.assertEqual({firm.rule for firm in control.firms}, {"profit_rate"})

    def test_two_firms_per_pair_double_firms_and_demand(self):
        double = industry(firms_per_pair=2)
        self.assertEqual(len(double.firms), 12)
        self.assertEqual(sum(firm.capacity for firm in double.firms), 1520.0)
        self.assertAlmostEqual(double.demand_0, 2 * self.industry.demand_0, places=9)
        self.assertAlmostEqual(cash_total(double), 0.0, places=9)

    def test_plant_size_keeps_normal_outputs_and_utilisation(self):
        small = industry(plant_size=10.0, firms_per_pair=1)
        self.assertEqual([len(firm.plants) for firm in small.firms], [12, 12, 12, 12, 14, 14])
        self.assertAlmostEqual(small.demand_0, self.industry.demand_0, places=9)

    def test_plant_life_moves_ages_and_cash(self):
        short = industry(plant_life=7, firms_per_pair=1)
        for firm in short.firms:
            self.assertLess(max(plant.age for plant in firm.plants), 7)
            expected = sum(plant.cost * plant.age / 7 for plant in firm.plants)
            self.assertAlmostEqual(firm.cash, expected, places=6)


class TestOptions(unittest.TestCase):
    def test_every_level_of_every_option_builds(self):
        for name, levels in OPTIONS.items():
            for level in levels:
                built = industry(**{name: level})
                self.assertEqual(len(built.firms), 6 * built.params.firms_per_pair,
                                 (name, level))

    def test_a_misspelt_level_is_refused(self):
        for name in OPTIONS:
            with self.assertRaises(ValueError, msg=name):
                industry(**{name: "cost-edge"})

    def test_the_names_of_version_3_and_of_the_notebook_are_refused(self):
        for overrides in ({"reserve": "always"}, {"tech_change": "neutral"},
                          {"reserve": "released"}, {"entry_label": "even odds"},
                          {"rule_okishio": "okishio"}, {"tech_change": None}):
            with self.assertRaises(ValueError, msg=overrides):
                industry(**overrides)

    def test_the_message_names_the_option_and_its_levels(self):
        with self.assertRaises(ValueError) as refused:
            industry(tech_change="nnoe")
        message = str(refused.exception)
        self.assertIn("tech_change", message)
        self.assertIn("marx", message)


class TestStreams(unittest.TestCase):
    def draws(self, firm):
        return list(firm.rng.random(4))

    def test_same_seed_same_numbers_another_seed_other_numbers(self):
        same = [self.draws(firm) for firm in industry(seed=1).firms]
        self.assertEqual(same, [self.draws(firm) for firm in industry(seed=1).firms])
        self.assertNotEqual(same, [self.draws(firm) for firm in industry(seed=2).firms])

    def test_every_firm_and_the_industry_have_their_own_stream(self):
        ind = industry()
        streams = [tuple(self.draws(firm)) for firm in ind.firms] + [tuple(ind.rng.random(4))]
        self.assertEqual(len(set(streams)), 31)

    def test_a_stream_is_keyed_by_the_serial_number_not_the_place(self):
        """Firm 3 draws the same numbers among 6 firms and among 12, and wherever it stands."""
        six, twelve = industry(seed=5, firms_per_pair=1), industry(seed=5, firms_per_pair=2)
        twelve.firms.reverse()
        third = next(firm for firm in twelve.firms if firm.id == 3)
        self.assertEqual(self.draws(six.firms[3]), self.draws(third))

    def test_the_streams_do_not_depend_on_the_parameters(self):
        """Populations and cells are compared on the same numbers."""
        base, other = industry(seed=4), industry(seed=4, tech_change="none", lam=1.0)
        self.assertEqual([self.draws(firm) for firm in base.firms],
                         [self.draws(firm) for firm in other.firms])
        self.assertEqual(list(base.rng.random(3)), list(other.rng.random(3)))


if __name__ == "__main__":
    unittest.main()
