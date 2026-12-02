"""Month-end Treasury window: hold long bonds only over the last five trading days of each month.

Rule: 100% TLT for returns dated in the last 5 trading days of a month; cash otherwise.
"""
import pandas as pd

from strategies.lib import next_day, one

NAME = "TLT last five trading days of month"
FAMILY = "seasonality/calendar"
SOURCE = "Classic practitioner rule (month-end Treasury flow effect); no paper verified"


def signal(d):
    idx = d.close.index
    # position from the end of its month: 0 = last trading day
    from_end = pd.Series(idx, index=idx).groupby([idx.year, idx.month]).cumcount(ascending=False)
    last5 = (from_end < 5).reindex(next_day(idx)).fillna(False).values.astype(float)
    return one(d, "TLT", last5)
