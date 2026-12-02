"""Fixed 60/40 stock-bond mix, rebalanced monthly.

Rule: at each month-end, 60% SPY and 40% IEF.
"""
import pandas as pd

from strategies.lib import month_end, on

NAME = "60/40 SPY / IEF"
FAMILY = "risk parity/allocation (control)"
SOURCE = "Classic benchmark allocation; no primary paper, no URL"


def signal(d):
    w = pd.DataFrame({"SPY": 0.6, "IEF": 0.4}, index=d.close.index)
    return on(w, month_end(d.close.index))
