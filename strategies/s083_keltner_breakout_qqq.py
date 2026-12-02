"""Keltner channel breakout on QQQ.

Rule: daily. Enter when close > EMA(20) + 2 x ATR(20); exit when close < EMA(20). Off state is cash.
"""
from strategies.lib import atr, ema, one, state

NAME = "Keltner 20/2 breakout (QQQ)"
FAMILY = "breakout/channel"
SOURCE = "Keltner channel (Chester Keltner; ATR version popularized by Linda Raschke)"


def signal(d):
    c = d.close["QQQ"]
    mid = ema(c, 20)
    band = mid + 2 * atr(d, 20, cols="QQQ")
    return one(d, "QQQ", state(c > band, c < mid))
