"""Who may undercut the lowest price P of its rivals.

    cost edge:  spare capacity, and a unit cost below that of a rival posting P

Source: v5-model.md, section 2, "Step 1, pricing", rule P3; v4-final-model.md, "Schedule", step
1, "Cost-edge cutting". Spare capacity is a last utilisation below u_full. Equal unit costs
give no edge.
"""


def entitled_cost_edge(spare: bool, own_cost: float, costs_at_lowest: list[float]) -> bool:
    """Spare capacity and a unit-cost edge over a rival that posts the lowest price."""
    return spare and own_cost < max(costs_at_lowest)
