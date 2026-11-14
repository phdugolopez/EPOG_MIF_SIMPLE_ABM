"""Bankruptcy: a firm has lost more than a share of the capital it entered with.

    bankrupt  if  result < -bankruptcy_loss x capital_in

Source: v4-final-model.md, "Schedule", step 6, and v4-choices.md, departures, 13 Nov.
result is the firm's profit cumulated since it entered, less the book value of the plants it
wrote off: the change in its net worth (cash plus the book value of its plants), dividends
and withdrawn reserve added back, since they are paid to its owners. capital_in is its net worth at entry: the purchase cost of its
initial plants, or an entrant's equity.
"""


def bankrupt(result: float, capital_in: float, loss_share: float) -> bool:
    """Whether the firm's losses since entry exceed loss_share of its capital at entry."""
    return result < -loss_share * capital_in
