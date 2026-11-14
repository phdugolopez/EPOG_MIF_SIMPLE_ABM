"""The plant market: a plant is bought, a plant leaves with its depreciation reserve, and
capital leaves the industry (v5-model.md, section 2, "Step 4, plants that leave, and the
reserve", and "Step 5, technical change and investment").
"""
from equations.common_capital_stays import capital_stays
from markets.payments import pay
from model.entities import Plant
from model.outputs import count


def buy_plant(industry, firm, technique, cause: str) -> None:
    """The firm orders one plant of a technique and pays for it now.

    The plant is delivered at the start of the next period. cause is "ordered" for an order
    of step 5 and "entry" for a plant of an entrant.
    """
    size = industry.params.plant_size
    cost = technique.kappa * size

    # The plant is paid in cash and out of the funds.
    pay(firm, industry.roe, cost)
    firm.funds -= cost

    # It is on order until the next period opens.
    plant = Plant(technique, capacity=size, cost=cost, book_value=cost)
    firm.pending_plants.append(plant)
    count(industry, firm, "cap_" + cause, size)
    count(industry, firm, "orders", 1)


def record_order(industry, firm, plants: int, rate: float) -> None:
    """The hurdle of a firm and the rate it expects of the technique it orders, each times
    the plants ordered (v5-model.md, section 4)."""
    count(industry, firm, "hurdle_orders", firm.hurdle * plants)
    count(industry, firm, "expected_orders", rate * plants)


def withdraw(industry, firm, amount: float) -> float:
    """The firm pays an amount of its capital to the rest of the economy, as far as its cash
    allows, and returns what it paid."""
    paid = min(amount, max(firm.cash, 0.0))
    pay(firm, industry.roe, paid)
    count(industry, firm, "withdrawn", paid)
    return paid


def remove_plant(industry, firm, plant, reason: str) -> None:
    """A plant leaves its firm; reason is "age", "cost" or "idle".

    Under `reserve` = conditional its depreciation reserve joins the funds if capital stays
    in the industry, and is otherwise paid to the rest of the economy (R4); under `flow` and
    `all_funds` the reserve has followed the depreciation and no money moves. The book value
    left is written off (R5).
    """
    p = industry.params
    firm.plants.remove(plant)

    # The reserve is what the plant has depreciated so far.
    reserve = plant.cost - plant.book_value
    if p.reserve == "conditional" and capital_stays(industry.r_new, p.rbar):
        firm.funds += reserve
        count(industry, firm, "cap_released", plant.capacity)
    elif p.reserve == "conditional":
        withdraw(industry, firm, reserve)

    # What is left of its value is lost.
    firm.write_offs += plant.book_value
    count(industry, firm, "written_off", plant.book_value)
    count(industry, firm, "cap_retired", plant.capacity)
    count(industry, firm, "cap_retired_" + reason, plant.capacity)
