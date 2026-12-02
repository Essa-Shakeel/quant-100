"""Donchian 20/10 long-short channel system across nine sleeves.

Rule: daily. Per MA9 sleeve (1/9 each): go long when close > 20-day high, exit long when close < 10-day low;
go short when close < 20-day low, exit short when close > 10-day high. Highs and lows exclude today.
Off state is cash.
"""
from strategies.lib import MA9, state

NAME = "Donchian 20/10 long-short (MA9)"
FAMILY = "breakout/channel"
SOURCE = 'Turtle system 1 in Faith 2007, "Way of the Turtle" (long-short variant)'


def signal(d):
    c = d.close[MA9]
    hi20 = c.rolling(20).max().shift(1)
    lo20 = c.rolling(20).min().shift(1)
    hi10 = c.rolling(10).max().shift(1)
    lo10 = c.rolling(10).min().shift(1)
    longs = state(c > hi20, c < lo10)
    shorts = state(c < lo20, c > hi10)
    return (longs - shorts) / len(MA9)
