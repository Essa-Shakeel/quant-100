"""TLT 210-day trend, else SHY, checked at month-end.

Rule: at each month-end, 100% TLT if TLT close > SMA(210), otherwise 100% SHY.
"""
import pandas as pd

from strategies.lib import month_end, on, sma

NAME = "TLT trend else SHY"
FAMILY = "trend"
SOURCE = ("Faber 2007 timing rule applied to duration, \"A Quantitative Approach to Tactical Asset Allocation\". "
          "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461")


def signal(d):
    tlt = d.close["TLT"]
    ma = sma(tlt, 210)
    up = tlt > ma
    # Cash until the average exists; SHY only takes over once the test is valid.
    w = pd.DataFrame({"TLT": up.astype(float),
                      "SHY": ((~up) & ma.notna()).astype(float)}, index=d.close.index)
    return on(w, month_end(d.close.index))
