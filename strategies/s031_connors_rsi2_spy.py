"""Connors RSI(2) pullback in an uptrend, on SPY.

Rule: daily. Enter when close > SMA(200) and RSI(2) < 10; exit when close > SMA(5). Off = cash.
"""
from strategies.lib import one, rsi, sma, state

NAME = "Connors RSI(2) pullback (SPY)"
FAMILY = "mean reversion"
SOURCE = "Connors & Alvarez 2009, \"Short Term Trading Strategies That Work\" (book; no URL)."


def signal(d):
    spy = d.close["SPY"]
    enter = (spy > sma(spy, 200)) & (rsi(spy, 2) < 10)
    leave = spy > sma(spy, 5)
    return one(d, "SPY", state(enter, leave))
