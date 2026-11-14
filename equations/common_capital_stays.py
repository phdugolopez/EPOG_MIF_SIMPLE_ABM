"""Whether capital stays in the industry: r_new >= rbar, or r_new is undefined.

Source: v5-model.md, section 2, "Step 4, plants that leave, and the reserve", rule R4 and the
option `reserve`. New plants that earn at least the general rate keep their owners' capital in
the industry (Shaikh 2016, p. 264); without a plant in the window of r_new nothing says what a
new plant earns, and capital stays.
"""


def capital_stays(r_new: float | None, rbar: float) -> bool:
    """True when new plants earned at least the general rate, or none is in the window."""
    return r_new is None or r_new >= rbar
