"""Permanent Portfolio, rebalanced monthly.

Rule: at each month-end, 25% each in SPY, TLT, GLD and SHY.
"""
import pandas as pd

from strategies.lib import month_end, on

NAME = "Permanent Portfolio (25 each)"
FAMILY = "risk parity/allocation"
SOURCE = "Harry Browne, \"Fail-Safe Investing\" (book, no URL)"


def signal(d):
    w = pd.DataFrame({"SPY": 0.25, "TLT": 0.25, "GLD": 0.25, "SHY": 0.25}, index=d.close.index)
    return on(w, month_end(d.close.index))
