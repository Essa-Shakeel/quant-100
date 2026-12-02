"""Carver breakout signal across nine sleeves.

Rule: daily. Per MA9 sleeve: x = (close - midpoint) / range of the 160-day close high and low (today included);
f = EMA(40) of x; weight = clip(2 x f, -1, 1) / 9. Shorts allowed.
"""
import numpy as np
from strategies.lib import MA9, ema

NAME = "Carver breakout (MA9)"
FAMILY = "breakout/channel"
SOURCE = ('Robert Carver, breakout trading rule in pysystemtrade (open source, '
          'https://github.com/pst-group/pysystemtrade) and "Leveraged Trading" 2019')
N = 160


def signal(d):
    c = d.close[MA9]
    hi = c.rolling(N).max()
    lo = c.rolling(N).min()
    span = (hi - lo).replace(0, np.nan)
    x = (c - (hi + lo) / 2) / span
    f = ema(x, 40)
    return (2 * f).clip(-1, 1).div(len(MA9)).fillna(0.0)
