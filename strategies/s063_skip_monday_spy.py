"""Skip Mondays: SPY on every day except Monday.

Rule: 100% SPY for every return except those dated Monday (cash from Friday close to Monday close).
"""
import pandas as pd

from strategies.lib import next_day, one

NAME = "Skip Monday (SPY)"
FAMILY = "seasonality/calendar (control)"
SOURCE = ("French 1980, \"Stock Returns and the Weekend Effect\", Journal of Financial Economics. "
          "https://www.sciencedirect.com/science/article/pii/0304405X80900215")


def signal(d):
    idx = d.close.index
    ret_day = pd.DatetimeIndex(next_day(idx))
    return one(d, "SPY", pd.Series((ret_day.weekday != 0).astype(float), index=idx))
