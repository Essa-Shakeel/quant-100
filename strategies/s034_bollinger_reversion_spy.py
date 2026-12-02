"""Bollinger band reversion on SPY.

Rule: daily. Enter when close < lower Bollinger band (SMA(20) - 2 x std(20)); exit when close > SMA(20); otherwise cash.
"""
from strategies.lib import one, sma, state

NAME = "Bollinger band reversion (SPY)"
FAMILY = "mean reversion"
SOURCE = "Bollinger 2001, \"Bollinger on Bollinger Bands\" (book, no URL)"


def signal(d):
    spy = d.close["SPY"]
    mid = sma(spy, 20)
    lower = mid - 2 * spy.rolling(20).std()
    return one(d, "SPY", state(spy < lower, spy > mid))
