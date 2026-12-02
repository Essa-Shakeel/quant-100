"""Absolute momentum, long or cash, on the MA9 sleeves.

Rule: at each month-end, nine 1/9 sleeves on MA9; a sleeve is long if its 252-day excess return is above zero, otherwise cash.
"""
from strategies.lib import MA9, excess, month_end, on

NAME = "Absolute momentum long-only (MA9)"
FAMILY = "momentum (time-series)"
SOURCE = "Antonacci 2013, \"Absolute Momentum: A Simple Rule-Based Strategy and Universal Trend-Following Overlay\" (SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2244633"


def signal(d):
    ex = excess(d, d.close[MA9], 252)
    w = (ex > 0).astype(float) / len(MA9)
    return on(w, month_end(d.close.index))
