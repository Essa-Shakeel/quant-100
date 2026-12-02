"""Donchian 55/20 channel breakout across nine sleeves.

Rule: daily. Per MA9 sleeve (1/9 each), enter long when close > 55-day high, exit when close < 20-day low.
Highs and lows exclude today. Off state is cash.
"""
from strategies.lib import MA9, state

NAME = "Donchian 55/20 breakout (MA9)"
FAMILY = "breakout/channel"
SOURCE = 'Donchian channel; Turtle system 2 in Faith 2007, "Way of the Turtle"'


def signal(d):
    c = d.close[MA9]
    hi = c.rolling(55).max().shift(1)
    lo = c.rolling(20).min().shift(1)
    return state(c > hi, c < lo) / len(MA9)
