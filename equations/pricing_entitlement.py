"""Who may undercut the lowest price P of its rivals, by what it knows of their costs.

    knowledge = true:       spare capacity, and a unit cost below the true unit cost of a
                            rival posting P
    knowledge = published:  the same, below the visible cost of a rival posting P
    knowledge = none:       spare capacity, and P above the price of production of the
                            firm's own best plant

Source: v5-model.md, section 2, "Step 1, pricing", rule P3 and the option `knowledge`;
v4-final-model.md, "Schedule", step 1, "Cost-edge cutting". The first two differ only in the
costs given to entitled_cost_edge. Spare capacity is a last utilisation below u_full and is
also a condition under `none` (v5-choices.md, reading 2). Equal costs give no edge.
"""
from math import isclose


def entitled_cost_edge(spare: bool, own_cost: float, costs_at_lowest: list[float]) -> bool:
    """Spare capacity and a cost edge over a rival that posts the lowest price."""
    return spare and own_cost < max(costs_at_lowest)


def entitled_own_price(spare: bool, lowest_rival: float, own_normal_price: float) -> bool:
    """Spare capacity and the lowest rival price above the firm's own price of production."""
    above = lowest_rival > own_normal_price and not isclose(lowest_rival, own_normal_price)
    return spare and above
