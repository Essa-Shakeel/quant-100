"""Faber GTAA 5: five equal sleeves, each filtered by its own 10-month average.

Rule: at each month-end, each of SPY, EFA, IEF, DBC, VNQ gets a 20% sleeve held only if its close > SMA(210); a failing sleeve goes to cash.
"""
from strategies.lib import month_end, on, sma

NAME = "Faber GTAA 5"
FAMILY = "trend"
SOURCE = ("Faber 2007, \"A Quantitative Approach to Tactical Asset Allocation\", "
          "Journal of Wealth Management. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461")

SLEEVES = ["SPY", "EFA", "IEF", "DBC", "VNQ"]


def signal(d):
    c = d.close[SLEEVES]
    w = (c > sma(c, 210)) * (1 / len(SLEEVES))
    return on(w, month_end(d.close.index))
