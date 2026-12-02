"""Volatility-managed SPY.

Rule: month-end. SPY weight = min(1, 0.12 / vol(21)); the remainder is cash.
"""
from strategies.lib import month_end, on, one, vol

NAME = "Volatility-managed SPY (12% target)"
FAMILY = "volatility/VIX regime"
SOURCE = ("Moreira & Muir 2017, \"Volatility-Managed Portfolios\", JF. "
          "https://doi.org/10.1111/jofi.12513")


def signal(d):
    spy = d.close["SPY"]
    w = (0.12 / vol(spy, 21)).clip(upper=1).fillna(0.0)
    return on(one(d, "SPY", w), month_end(d.close.index))
