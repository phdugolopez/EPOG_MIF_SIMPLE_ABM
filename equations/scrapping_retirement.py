"""Why a plant leaves: its age, its cost, or its idleness.

    "age"   at age T                                                        (R1)
    "cost"  after scrap_periods consecutive periods with the price below    (R2, if on)
            its operating cost
    "idle"  after scrap_periods consecutive periods without output          (R3, if on)

Source: v5-model.md, section 2, "Step 4, plants that leave, and the reserve". R2 and R3 are
open rules, each with a switch until section 8 settles it. The first reason that holds, in that
order, is the one recorded. A working plant is never replaced.
"""


def retirement_reason(age: int, life: int, below_cost: int, idle: int, periods: int,
                      below_cost_rule: bool, idle_rule: bool) -> str | None:
    """The reason for which the plant leaves this period; None if it stays."""
    if age >= life:
        return "age"
    if below_cost_rule and below_cost >= periods:
        return "cost"
    if idle_rule and idle >= periods:
        return "idle"
    return None
