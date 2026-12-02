"""Internal bar strength (IBS) mean reversion, on SPY.

Rule: daily. IBS = (close - low) / (high - low), or 0.5 when high == low. Enter when IBS < 0.2; exit when IBS > 0.8. Off = cash.
"""
from strategies.lib import one, state

NAME = "IBS mean reversion (SPY)"
FAMILY = "mean reversion"
SOURCE = ("Pagonidis 2014 (Alexander Soffronow Pagonidis), \"The IBS Effect: Mean Reversion in Equity ETFs\", "
          "NAAIM white paper. https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf")


def signal(d):
    h, lo, c = d.high["SPY"], d.low["SPY"], d.close["SPY"]
    rng = h - lo
    ibs = ((c - lo) / rng).where(rng != 0, 0.5)
    return one(d, "SPY", state(ibs < 0.2, ibs > 0.8))
