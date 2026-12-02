"""Pre-holiday effect on SPY.

Rule: 100% SPY for the return of any day X that precedes a market holiday, i.e. the calendar gap from X to
the next trading day is more than 1 day when X is Monday to Thursday, or more than 3 days when X is Friday.
Cash otherwise.
"""
import numpy as np
import pandas as pd

from strategies.lib import next_day, one

NAME = "Pre-holiday (SPY)"
FAMILY = "seasonality/calendar"
SOURCE = ("Ariel 1990, \"High Stock Returns before Holidays: Existence and Evidence on Possible Causes\", "
          "Journal of Finance. https://onlinelibrary.wiley.com/doi/abs/10.1111/j.1540-6261.1990.tb03731.x")


def signal(d):
    idx = d.close.index
    ret_day = pd.DatetimeIndex(next_day(idx))
    after = pd.DatetimeIndex(next_day(ret_day))
    gap = np.asarray((after - ret_day).days)
    friday = ret_day.weekday == 4
    pre_holiday = np.where(friday, gap > 3, gap > 1)
    return one(d, "SPY", pd.Series(pre_holiday.astype(float), index=idx))
