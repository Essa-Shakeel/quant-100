"""Siegel 200-day band on SPY.

Rule: daily state. Enter when close > 1.01 x SMA(200), exit when close < 0.99 x SMA(200); off = cash.
"""
from strategies.lib import one, sma, state

NAME = "200-day band (SPY)"
FAMILY = "trend"
SOURCE = "Siegel, \"Stocks for the Long Run\" (200-day moving average with 1% band)"


def signal(d):
    spy = d.close["SPY"]
    ma = sma(spy, 200)
    return one(d, "SPY", state(spy > 1.01 * ma, spy < 0.99 * ma))
