"""Sell in May: SPY from November to April, IEF from May to October.

Rule: 100% SPY for returns dated November through April; 100% IEF for returns dated May through October.
"""
import numpy as np
import pandas as pd

from strategies.lib import next_day

NAME = "Sell in May (SPY / IEF)"
FAMILY = "seasonality/calendar"
SOURCE = ("Bouman & Jacobsen 2002, \"The Halloween Indicator, 'Sell in May and Go Away': Another Puzzle\", "
          "American Economic Review. https://www.aeaweb.org/articles?id=10.1257/000282802762024683")


def signal(d):
    idx = d.close.index
    ret_day = pd.DatetimeIndex(next_day(idx))
    summer = np.isin(ret_day.month, range(5, 11))
    return pd.DataFrame({"SPY": (~summer).astype(float), "IEF": summer.astype(float)}, index=idx)
