"""Option-expiration week on SPY.

Rule: 100% SPY for returns dated Monday through Friday of the calendar week containing the third Friday of
the month; cash otherwise.
"""
import pandas as pd

from strategies.lib import next_day, one

NAME = "Option-expiration week (SPY)"
FAMILY = "seasonality/calendar"
SOURCE = ("Stivers & Sun 2013, \"Returns and Option Activity over the Option-Expiration Week for S&P 100 "
          "Stocks\", Journal of Banking and Finance. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1571786")


def signal(d):
    idx = d.close.index
    ret_day = pd.Series(pd.DatetimeIndex(next_day(idx)), index=idx)
    month_start = ret_day.dt.to_period("M").dt.start_time
    first_friday = month_start + pd.to_timedelta((4 - month_start.dt.weekday) % 7, unit="D")
    third_friday = first_friday + pd.Timedelta(days=14)
    days_to_friday = (third_friday - ret_day).dt.days
    return one(d, "SPY", days_to_friday.between(0, 4).astype(float))
