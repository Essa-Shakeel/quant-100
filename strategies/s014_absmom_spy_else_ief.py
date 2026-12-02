"""Absolute momentum on SPY with an IEF fallback.

Rule: at each month-end, 100% SPY if SPY's 252-day excess return is above zero, otherwise 100% IEF.
"""
import pandas as pd

from strategies.lib import excess, month_end, on

NAME = "Absolute momentum SPY, else IEF"
FAMILY = "momentum (time-series)"
SOURCE = ("Antonacci 2013, \"Absolute Momentum: A Simple Rule-Based Strategy and Universal Trend-Following Overlay\" (SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2244633")


def signal(d):
    ex = excess(d, d.close["SPY"], 252)
    up = ex > 0
    w = pd.DataFrame({"SPY": up.astype(float),
                      "IEF": (ex.notna() & ~up).astype(float)}, index=d.close.index)
    return on(w, month_end(d.close.index))
