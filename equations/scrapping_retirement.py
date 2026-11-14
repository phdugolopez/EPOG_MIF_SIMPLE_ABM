"""Why a plant leaves: its age or its idleness.

    "age"   at age T                                                        (R1)
    "idle"  after scrap_periods consecutive periods without output          (R3)

Source: v5-model.md, section 2, "Step 4, plants that leave, and the reserve". R2, scrapping
below operating cost, was removed on the gate (v5-model.md, section 8; v5-choices.md,
outcomes of the open rules). The first reason that holds, in that order, is the one
recorded. A working plant is never replaced.
"""


def retirement_reason(age: int, life: int, idle: int, periods: int) -> str | None:
    """The reason for which the plant leaves this period; None if it stays."""
    if age >= life:
        return "age"
    if idle >= periods:
        return "idle"
    return None
