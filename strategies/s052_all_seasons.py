"""All Seasons allocation, rebalanced monthly.

Rule: at each month-end, 30% SPY, 40% TLT, 15% IEF, 7.5% GLD, 7.5% DBC.
"""
import pandas as pd

from strategies.lib import month_end, on

NAME = "All Seasons (30/40/15/7.5/7.5)"
FAMILY = "risk parity/allocation"
SOURCE = ("Dalio \"All Seasons\" portfolio as published in Robbins 2014, \"Money: Master the Game\" "
          "(book, no URL)")

# GLD and DBC start in 2004 and 2006; until then their sleeves sit in cash.
WEIGHTS = {"SPY": 0.30, "TLT": 0.40, "IEF": 0.15, "GLD": 0.075, "DBC": 0.075}


def signal(d):
    w = pd.DataFrame(WEIGHTS, index=d.close.index)
    return on(w, month_end(d.close.index))
