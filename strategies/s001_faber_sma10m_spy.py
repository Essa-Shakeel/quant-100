"""Faber 10-month moving average timing on SPY.

Rule: at each month-end, hold 100% SPY if close > SMA(210), otherwise cash (T-bills).
"""
from strategies.lib import month_end, on, one, sma

NAME = "Faber 10-month SMA timing (SPY)"
FAMILY = "trend"
SOURCE = ("Faber 2007, \"A Quantitative Approach to Tactical Asset Allocation\", "
          "Journal of Wealth Management. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461")


def signal(d):
    spy = d.close["SPY"]
    w = one(d, "SPY", (spy > sma(spy, 210)).astype(float))
    return on(w, month_end(d.close.index))
