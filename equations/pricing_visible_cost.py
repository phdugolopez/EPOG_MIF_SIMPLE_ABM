"""The visible cost of a rival: what a firm can know of a rival's unit cost.

    visible cost = the lowest unit cost among the rival's plants in operation whose technique
                   is published; without one, the lowest unit cost of the public menu

Source: v5-model.md, section 2, "Step 1, pricing", rule P3 and the paragraph "Visible cost
of a rival.". A technique is published unless it is on the waiting list: the three initial
techniques from the start, a design two periods after its first plant runs (v5-choices.md,
reading 3).
"""


def visible_cost(published_costs: list[float], menu_costs: list[float]) -> float:
    """The lowest unit cost of the rival's published plants, or of the public menu."""
    if published_costs:
        return min(published_costs)
    return min(menu_costs)
