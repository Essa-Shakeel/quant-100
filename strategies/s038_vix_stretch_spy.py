"""VIX stretch with a trend filter on SPY.

Rule: daily. Enter when VIX > 1.05 x SMA(10) of VIX for 3 consecutive days and SPY close > SMA(200); exit when SPY RSI(2) > 65; otherwise cash.
"""
from strategies.lib import one, rsi, sma, state

NAME = "VIX stretch with trend filter (SPY)"
FAMILY = "mean reversion"
SOURCE = "Connors & Alvarez 2009, \"Short Term Trading Strategies That Work\" (book, no URL)"


def signal(d):
    spy, vix = d.close["SPY"], d.vix
    stretched = (vix > 1.05 * sma(vix, 10)).astype(float)
    three_days = stretched.rolling(3).min() == 1
    return one(d, "SPY", state(three_days & (spy > sma(spy, 200)), rsi(spy, 2) > 65))
