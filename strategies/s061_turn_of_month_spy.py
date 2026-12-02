"""Turn-of-the-month effect on SPY.

Rule: 100% SPY for the returns of the last trading day of each month and of the first 3 trading days of
the next month; cash otherwise.
"""
import pandas as pd

from strategies.lib import next_day, one

NAME = "Turn of the month (SPY)"
FAMILY = "seasonality/calendar"
SOURCE = ("Lakonishok & Smidt 1988, \"Are Seasonal Anomalies Real? A Ninety-Year Perspective\", "
          "Review of Financial Studies. https://academic.oup.com/rfs/article-abstract/1/4/403/1566965; "
          "McConnell & Xu 2008, Financial Analysts Journal")


def signal(d):
    idx = d.close.index
    ret_day = pd.DatetimeIndex(next_day(idx))  # the return each close is invested for
    after = pd.DatetimeIndex(next_day(ret_day))  # the trading day after that return
    x = pd.Series(ret_day, index=idx)
    rank_in_month = x.groupby(x.dt.to_period("M")).cumcount() + 1
    last_of_month = pd.Series(after, index=idx).dt.month != x.dt.month
    return one(d, "SPY", ((rank_in_month <= 3) | last_of_month).astype(float))
