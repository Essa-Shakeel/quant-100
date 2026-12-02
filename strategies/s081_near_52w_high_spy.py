"""Hold SPY near its 52-week high, otherwise IEF.

Rule: daily. 100% SPY when close >= 0.95 x rolling 252-day max of close (including today), else 100% IEF.
Cash until 252 days of history exist.
"""
import pandas as pd

NAME = "Near 52-week high, else IEF"
FAMILY = "breakout/channel"
SOURCE = "Classic practitioner rule (hold equities near 52-week highs)"


def signal(d):
    spy = d.close["SPY"]
    hi = spy.rolling(252).max()
    near = spy >= 0.95 * hi
    ready = hi.notna()
    w = pd.DataFrame(0.0, index=d.close.index, columns=["SPY", "IEF"])
    w["SPY"] = near.astype(float)
    w["IEF"] = (~near & ready).astype(float)
    return w
