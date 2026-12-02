"""Chandelier exit on SPY after a 50-day breakout.

Rule: daily. Enter when close > 50-day high (excluding today). Exit when close < highest high since entry
minus 3 x ATR(22). Entry and exit on the same day resolve to exit. Off state is cash.
"""
import numpy as np
import pandas as pd
from strategies.lib import atr, one

NAME = "Chandelier exit after 50-day breakout (SPY)"
FAMILY = "breakout/channel"
SOURCE = "Chandelier Exit, Chuck LeBeau (classic practitioner rule)"


def signal(d):
    c = d.close["SPY"]
    cl, hi, at = c.values, d.high["SPY"].values, atr(d, 22, cols="SPY").values
    entry = (c > c.rolling(50).max().shift(1)).values
    pos = np.zeros(len(c))
    on_, peak = False, np.nan
    for i in range(len(c)):
        if on_:
            peak = max(peak, hi[i])
        elif entry[i]:
            on_, peak = True, hi[i]
        if on_ and cl[i] < peak - 3 * at[i]:
            on_ = False
        pos[i] = on_
    return one(d, "SPY", pd.Series(pos, index=c.index))
