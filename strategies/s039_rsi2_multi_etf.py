"""Connors RSI(2) pullbacks across ETFs, at most five positions.

Rule: daily, per ticker in EQ15. Enter when close > SMA(200) and RSI(2) < 10; exit when close > SMA(5). Each active position gets 20%. If more than five are active, keep the five with the lowest RSI(2) on their entry day.
"""
from strategies.lib import EQ15, rsi, sma, state, top_n

NAME = "RSI(2) pullbacks across ETFs, max 5"
FAMILY = "mean reversion"
SOURCE = "Connors & Alvarez 2009, \"High Probability ETF Trading\" (no URL)"


def signal(d):
    c = d.close[EQ15]
    rsi2 = rsi(c, 2)
    held = state((c > sma(c, 200)) & (rsi2 < 10), c > sma(c, 5))
    # RSI(2) on the day each position opened, carried until it closes.
    opened = held.eq(1) & held.shift(1).fillna(0).ne(1)
    entry_rsi = rsi2.where(opened).ffill().where(held.eq(1))
    keep = top_n(-entry_rsi, 5) > 0
    return keep.astype(float) * 0.2
