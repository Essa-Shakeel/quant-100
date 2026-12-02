"""NR7 range contraction with a trend filter on SPY.

Rule: daily. Trigger when today's high-low range is the narrowest of the last 7 days, close > SMA(200),
and close > (high + low) / 2. Each trigger holds 100% SPY for the next 5 return days; a new trigger
extends the window. Cash otherwise.
"""
import pandas as pd
from strategies.lib import sma

NAME = "NR7 trend filter (SPY)"
FAMILY = "breakout/channel"
SOURCE = ('NR7 pattern from Crabel 1990, "Day Trading with Short Term Price Patterns and Opening '
          'Range Breakout" (daily adaptation)')


def signal(d):
    c, hi, lo = d.close["SPY"], d.high["SPY"], d.low["SPY"]
    rng = hi - lo
    trig = (rng == rng.rolling(7).min()) & (c > sma(c, 200)) & (c > (hi + lo) / 2)
    w = pd.DataFrame(0.0, index=c.index, columns=["SPY"])
    w["SPY"] = trig.astype(float).rolling(5, min_periods=1).max()
    return w
