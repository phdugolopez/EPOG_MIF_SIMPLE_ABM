"""The periods a plant has spent with its owner's price below its operating cost.

    periods = previous + 1  if price < ucs, else 0

Source: v5-model.md, section 2, "Step 4, plants that leave, and the reserve", rule R2. The
periods are consecutive: one period at or above the cost starts the count again.
"""


def periods_below_cost(previous: int, price: float, cost: float) -> int:
    """Consecutive periods with the price below the cost, this period included."""
    if price < cost:
        return previous + 1
    return 0
