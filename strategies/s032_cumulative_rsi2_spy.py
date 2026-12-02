"""Cumulative RSI(2) pullback in an uptrend, on SPY.

Rule: daily. Enter when close > SMA(200) and RSI(2) today + RSI(2) yesterday < 35; exit when RSI(2) > 65. Off = cash.
"""
from strategies.lib import one, rsi, sma, state

NAME = "Cumulative RSI(2) pullback (SPY)"
FAMILY = "mean reversion"
SOURCE = "Connors & Alvarez 2009, \"Short Term Trading Strategies That Work\" (Cumulative RSI; book, no URL)."


def signal(d):
    spy = d.close["SPY"]
    r = rsi(spy, 2)
    enter = (spy > sma(spy, 200)) & (r + r.shift(1) < 35)
    leave = r > 65
    return one(d, "SPY", state(enter, leave))
