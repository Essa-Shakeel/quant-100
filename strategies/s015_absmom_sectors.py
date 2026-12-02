"""Absolute momentum on the nine sector ETFs.

Rule: at each month-end, nine 1/9 sleeves on SECT9; a sleeve is long if its 252-day excess return is above zero, otherwise cash.
"""
from strategies.lib import SECT9, excess, month_end, on

NAME = "Absolute momentum sectors (SECT9)"
FAMILY = "momentum (time-series)"
SOURCE = ("Moskowitz, Ooi, Pedersen 2012, \"Time Series Momentum\", Journal of Financial Economics, "
          "applied to sector ETFs. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2089463")


def signal(d):
    ex = excess(d, d.close[SECT9], 252)
    w = (ex > 0).astype(float) / len(SECT9)
    return on(w, month_end(d.close.index))
