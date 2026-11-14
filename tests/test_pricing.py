"""Pricing: cost-edge cutting, who is entitled, the floor, and step 1 (v5-model.md,
section 2, "Step 1, pricing")."""
import unittest

from equations.pricing_cutting import cutting_price
from equations.pricing_entitlement import entitled_cost_edge, entitled_own_price
from equations.pricing_visible_cost import visible_cost
from helpers import add_firm, empty_industry, industry
from markets.plant_market import buy_plant
from model.entities import Plant, Technique
from model.scheduler import STEPS, close_period, read_quote, set_prices, start_period


def price(previous=100.0, rival_prices=(100.0,), entitled=True, excess=0.0, floor=75.0,
          cut=0.02, shortage_step=0.25):
    return cutting_price(previous, list(rival_prices), entitled, excess, floor, cut,
                         shortage_step)


class TestShortage(unittest.TestCase):
    def test_a_firm_moves_up_to_the_next_higher_rival_price(self):
        self.assertEqual(price(previous=90.0, rival_prices=(95.0, 92.0, 88.0), excess=0.1),
                         (92.0, False))

    def test_with_no_rival_above_it_rises_by_a_quarter_of_the_excess_share(self):
        posted, cut = price(previous=100.0, rival_prices=(95.0, 100.0), excess=0.1)
        self.assertAlmostEqual(posted, 102.5, places=9)
        self.assertFalse(cut)

    def test_the_rise_follows_the_shortage_step(self):
        posted, cut = price(rival_prices=(95.0,), excess=0.1, shortage_step=0.5)
        self.assertAlmostEqual(posted, 105.0, places=9)
        self.assertFalse(cut)

    def test_no_firm_cuts_after_a_shortage_even_if_entitled(self):
        posted, cut = price(excess=0.01, entitled=True)
        self.assertAlmostEqual(posted, 100.25, places=9)
        self.assertFalse(cut)

    def test_after_a_shortage_a_price_is_never_below_the_floor(self):
        self.assertEqual(price(previous=70.0, rival_prices=(72.0,), excess=0.1, floor=75.0),
                         (75.0, False))

    def test_a_firm_without_a_rival_rises_by_the_same_step_without_a_cap(self):
        for previous in (100.0, 1000.0):
            posted, cut = price(previous=previous, rival_prices=(), excess=0.4)
            self.assertAlmostEqual(posted, 1.1 * previous, places=9)
            self.assertFalse(cut)


class TestCutting(unittest.TestCase):
    def test_an_entitled_firm_undercuts_the_lowest_rival_price(self):
        self.assertEqual(price(rival_prices=(100.0, 104.0)), (98.0, True))

    def test_a_firm_that_is_not_entitled_follows_the_lowest_price_its_own_included(self):
        self.assertEqual(price(previous=100.0, rival_prices=(96.0, 99.0), entitled=False),
                         (96.0, False))
        self.assertEqual(price(previous=94.0, rival_prices=(96.0, 99.0), entitled=False),
                         (94.0, False))

    def test_a_cut_stops_at_the_floor(self):
        self.assertEqual(price(previous=76.0, rival_prices=(76.0,), floor=75.0), (75.0, True))

    def test_a_firm_at_its_floor_does_not_follow_below_it(self):
        self.assertEqual(price(previous=78.0, rival_prices=(74.0,), entitled=False, floor=78.0),
                         (78.0, False))

    def test_without_a_shortage_a_price_does_not_rise(self):
        """A firm already below the cut price stays where it is, and that is not a cut."""
        self.assertEqual(price(previous=90.0, rival_prices=(100.0,)), (90.0, False))
        self.assertEqual(price(previous=90.0, rival_prices=(100.0,), entitled=False),
                         (90.0, False))

    def test_a_firm_that_falls_to_a_floor_above_the_lowest_rival_does_not_cut(self):
        self.assertEqual(price(previous=100.0, rival_prices=(96.0, 99.0), floor=97.0),
                         (97.0, False))

    def test_the_floor_wins_over_the_previous_price(self):
        """Q2: when the floor has moved above last period's price, the firm posts its floor."""
        self.assertEqual(price(previous=75.5, rival_prices=(75.5,), entitled=False, floor=76.0),
                         (76.0, False))

    def test_a_firm_without_a_rival_keeps_its_price_or_takes_its_floor(self):
        self.assertEqual(price(rival_prices=()), (100.0, False))
        self.assertEqual(price(previous=70.0, rival_prices=(), floor=75.0), (75.0, False))


class TestEntitlement(unittest.TestCase):
    def test_cost_edge_needs_spare_capacity_and_a_strictly_lower_unit_cost(self):
        self.assertTrue(entitled_cost_edge(True, 75.0, [78.0]))
        self.assertFalse(entitled_cost_edge(False, 75.0, [78.0]))
        self.assertFalse(entitled_cost_edge(True, 78.0, [78.0]))
        self.assertFalse(entitled_cost_edge(True, 78.0, [75.0]))

    def test_the_edge_is_over_one_rival_that_posts_the_lowest_price(self):
        self.assertTrue(entitled_cost_edge(True, 76.0, [75.0, 78.0]))
        self.assertFalse(entitled_cost_edge(True, 76.0, [75.0, 76.0]))


class TestQuote(unittest.TestCase):
    def setUp(self):
        self.industry = empty_industry()
        menu = self.industry.public               # operating costs 64.25, 61.77 and 59.21
        self.firm = add_firm(self.industry, technique=menu[2], plants=2, price=90.0)
        other = add_firm(self.industry, technique=menu[0])
        self.firm.plants += other.plants
        self.industry.firms.remove(other)         # one firm: two plants of D2, one of C

    def quote(self):
        return read_quote(self.firm, self.industry)

    def test_the_floor_is_the_unit_cost_of_the_best_plant(self):
        self.assertAlmostEqual(self.quote().cost, 59.21 + 15.789, places=9)

    def test_the_price_of_production_is_that_of_the_best_plant(self):
        self.assertAlmostEqual(self.quote().normal_price, 74.999 + 0.16 * 157.89, places=9)

    def test_spare_capacity_is_a_last_utilisation_below_one(self):
        self.firm.util = 0.99
        self.assertTrue(self.quote().spare)
        for util in (1.0, 1.15):
            self.firm.util = util
            self.assertFalse(self.quote().spare)


class TestSetPrices(unittest.TestCase):
    def test_the_first_period(self):
        """Every firm has spare capacity (0.888). The firms on D1 and D2 have a cost edge
        over a firm posting 100 and cut to 98; those on C have none and follow."""
        ind = industry(firms_per_pair=1)
        set_prices(ind)
        self.assertEqual([firm.price for firm in ind.firms],
                         [100.0, 100.0, 98.0, 98.0, 98.0, 98.0])
        self.assertEqual([firm.cut for firm in ind.firms], [False, False, True, True, True, True])

    def test_a_firm_without_an_edge_does_not_cut_above_its_price_of_production(self):
        """Three firms on D2, price of production 100.26: at 110 none cuts."""
        ind = empty_industry()
        firms = [add_firm(ind, technique=ind.public[2], price=110.0) for _ in range(3)]
        for firm in firms:
            firm.util = 0.8
        set_prices(ind)
        for firm in firms:
            self.assertAlmostEqual(firm.price, 110.0, places=9)

    def test_moves_are_simultaneous(self):
        """In the second period every firm reads the prices of the first, not this period's.
        The firms on C follow to 98. Those on D1 have no edge over the firms posting 98 (the
        other one on D1, and D2) and stay. Those on D2 have one over D1 and cut again."""
        ind = industry(firms_per_pair=1)
        set_prices(ind)
        set_prices(ind)
        prices = [round(firm.price, 4) for firm in ind.firms]
        self.assertEqual(prices, [98.0, 98.0, 98.0, 98.0, 96.04, 96.04])
        self.assertEqual([firm.cut for firm in ind.firms], [False] * 4 + [True] * 2)

    def test_reversing_the_firms_gives_the_same_prices(self):
        straight = industry()
        reverse = industry()
        reverse.firms.reverse()
        for _ in range(3):
            set_prices(straight)
            set_prices(reverse)
        self.assertEqual({firm.id: firm.price for firm in straight.firms},
                         {firm.id: firm.price for firm in reverse.firms})

    def test_after_a_shortage_prices_rise(self):
        ind = industry()
        ind.excess = 0.1
        set_prices(ind)
        for firm in ind.firms:
            self.assertAlmostEqual(firm.price, 102.5, places=9)
        self.assertFalse(any(firm.cut for firm in ind.firms))

    def test_the_one_firm_with_a_plant_keeps_its_price(self):
        ind = empty_industry()
        alone = add_firm(ind, price=100.0)
        add_firm(ind, plants=0, price=60.0)
        set_prices(ind)
        self.assertAlmostEqual(alone.price, 100.0, places=9)
        self.assertFalse(alone.cut)


class TestFirmsWithoutAPlant(unittest.TestCase):
    """Decision 14 of v4: a firm without a plant in operation keeps its price and is no
    one's rival."""

    def build(self, excess=0.0):
        ind = empty_industry()
        leader = add_firm(ind, technique=ind.public[2], price=90.0)
        dear = add_firm(ind, price=100.0)
        empty = add_firm(ind, plants=0, price=80.0)
        for firm in ind.firms:
            firm.util = 0.5
        ind.excess = excess
        set_prices(ind)
        return leader, dear, empty

    def test_it_keeps_its_price_and_does_not_cut(self):
        for excess in (0.0, 0.2):
            leader, dear, empty = self.build(excess)
            self.assertEqual((empty.price, empty.cut), (80.0, False), excess)

    def test_it_is_no_one_s_rival(self):
        """Its price of 80 is below every other and is read by no firm."""
        leader, dear, empty = self.build()
        self.assertEqual((leader.price, leader.cut), (90.0, False))
        self.assertEqual((dear.price, dear.cut), (90.0, False))

    def test_an_entrant_of_the_last_period_is_a_rival(self):
        """Its plants are delivered at the start of the period, so its price counts."""
        ind = empty_industry()
        incumbent = add_firm(ind, price=100.0)
        entrant = add_firm(ind, plants=0, price=80.0, cash=5000.0)
        buy_plant(ind, entrant, ind.public[2], "entry")
        ind.time = 1
        start_period(ind)
        set_prices(ind)
        self.assertAlmostEqual(incumbent.price, 80.0, places=9)
        self.assertEqual(entrant.util, 1.0)
        self.assertFalse(entrant.cut)


class TestFullRun(unittest.TestCase):
    def test_no_price_is_below_the_floor(self):
        ind = industry(seed=2)
        for _ in range(80):
            for step in STEPS:
                step(ind)
                if step is set_prices:
                    for firm in ind.firms:
                        if firm.plants:
                            floor = read_quote(firm, ind).cost
                            self.assertGreaterEqual(firm.price, floor - 1e-9)
            close_period(ind)


def with_design(ind, firm, ucs: float, kappa: float = 150.0) -> Technique:
    """Give a firm one plant of a design of its own that has run and is not yet public."""
    design = Technique(f"design of {firm.id}", ucs, kappa, first_run=0)
    ind.waiting.append(design)
    cost = kappa * ind.params.plant_size
    firm.plants.append(Plant(design, ind.params.plant_size, cost, cost))
    return design


class TestVisibleCost(unittest.TestCase):
    def test_the_lowest_published_cost_or_the_menu_s(self):
        self.assertEqual(visible_cost([78.0, 75.0], [78.0, 76.0, 75.0]), 75.0)
        self.assertEqual(visible_cost([], [78.0, 76.0, 74.999]), 74.999)

    def test_a_rival_on_a_published_technique_shows_its_true_cost(self):
        ind = empty_industry()
        rival = add_firm(ind, technique=ind.public[1])
        quote = read_quote(rival, ind)
        self.assertEqual(quote.visible, quote.cost)

    def test_a_design_still_waiting_is_not_seen(self):
        """A rival with a plant of D1 and one of a cheaper design shows D1's cost; with the
        design alone it shows the lowest unit cost of the menu, D2's."""
        ind = empty_industry()
        rival = add_firm(ind, technique=ind.public[1])
        with_design(ind, rival, ucs=55.0)
        quote = read_quote(rival, ind)
        self.assertAlmostEqual(quote.cost, 55.0 + 15.0, places=9)
        self.assertAlmostEqual(quote.visible, 61.77 + 14.231, places=9)
        alone = add_firm(ind, plants=0)
        with_design(ind, alone, ucs=55.0)
        self.assertAlmostEqual(read_quote(alone, ind).visible, 59.21 + 15.789, places=9)

    def test_a_design_that_has_become_public_is_seen(self):
        ind = empty_industry()
        rival = add_firm(ind, technique=ind.public[1])
        design = with_design(ind, rival, ucs=55.0)
        ind.waiting.remove(design)
        quote = read_quote(rival, ind)
        self.assertEqual(quote.visible, quote.cost)


class TestKnowledge(unittest.TestCase):
    def two_firms(self, knowledge, own_ucs, rival_ucs):
        """Two firms at 100 with spare capacity, each on a design of its own still waiting:
        the firm's at own_ucs, the rival's at rival_ucs (kappa 150, depreciation 15)."""
        ind = empty_industry(knowledge=knowledge)
        firm = add_firm(ind, plants=0, price=100.0)
        rival = add_firm(ind, plants=0, price=100.0)
        with_design(ind, firm, own_ucs)
        with_design(ind, rival, rival_ucs)
        for each in ind.firms:
            each.util = 0.8
        set_prices(ind)
        return firm, rival

    def test_true_reads_the_rival_s_true_cost(self):
        firm, rival = self.two_firms("true", own_ucs=57.0, rival_ucs=55.0)
        self.assertEqual((firm.price, firm.cut), (100.0, False))
        self.assertEqual((rival.price, rival.cut), (98.0, True))

    def test_published_sees_only_the_menu_behind_a_design_still_waiting(self):
        """Both firms are below the menu's lowest unit cost (75.0): each sees an edge over
        the other and both cut, though one is dearer than the other."""
        firm, rival = self.two_firms("published", own_ucs=57.0, rival_ucs=55.0)
        self.assertEqual((firm.price, firm.cut), (98.0, True))
        self.assertEqual((rival.price, rival.cut), (98.0, True))

    def test_published_gives_no_edge_at_the_menu_s_cost(self):
        firm, rival = self.two_firms("published", own_ucs=59.999, rival_ucs=55.0)
        self.assertEqual((firm.price, firm.cut), (100.0, False))

    def test_none_cuts_above_its_own_price_of_production_whatever_the_rivals_cost(self):
        """Three firms on D2, price of production 100.26: at 110 all cut under `none`, and
        none under the two other levels."""
        for knowledge, expected in (("none", 107.8), ("true", 110.0), ("published", 110.0)):
            ind = empty_industry(knowledge=knowledge)
            firms = [add_firm(ind, technique=ind.public[2], price=110.0) for _ in range(3)]
            for firm in firms:
                firm.util = 0.8
            set_prices(ind)
            for firm in firms:
                self.assertAlmostEqual(firm.price, expected, places=9, msg=knowledge)

    def test_none_does_not_cut_at_or_below_its_own_price_of_production_even_with_an_edge(self):
        ind = empty_industry(knowledge="none")
        low = add_firm(ind, technique=ind.public[2], price=100.0)
        dear = add_firm(ind, technique=ind.public[0], price=100.0)
        for firm in ind.firms:
            firm.util = 0.8
        set_prices(ind)
        self.assertEqual((low.price, low.cut), (100.0, False))
        self.assertEqual((dear.price, dear.cut), (100.0, False))

    def test_none_needs_spare_capacity(self):
        self.assertTrue(entitled_own_price(True, 110.0, 100.26))
        self.assertFalse(entitled_own_price(False, 110.0, 100.26))
        self.assertFalse(entitled_own_price(True, 100.26, 100.26))
        self.assertFalse(entitled_own_price(True, 99.0, 100.26))

    def test_reversing_the_firms_gives_the_same_prices_at_every_level(self):
        for knowledge in ("true", "published", "none"):
            straight = industry(knowledge=knowledge)
            reverse = industry(knowledge=knowledge)
            reverse.firms.reverse()
            for _ in range(3):
                set_prices(straight)
                set_prices(reverse)
            self.assertEqual({firm.id: firm.price for firm in straight.firms},
                             {firm.id: firm.price for firm in reverse.firms}, knowledge)


if __name__ == "__main__":
    unittest.main()
