"""Bollinger 50/2 upper-band breakout across nine sleeves.

Rule: daily. Per MA9 sleeve (1/9 each), enter long when close > upper BB(50,2) = SMA(50) + 2 x 50-day std;
exit when close < SMA(50). Off state is cash.
"""
from strategies.lib import MA9, sma, state

NAME = "Bollinger 50/2 breakout (MA9)"
FAMILY = "breakout/channel"
SOURCE = 'Bollinger band breakout, classic practitioner rule (see Kaufman, "Trading Systems and Methods")'


def signal(d):
    c = d.close[MA9]
    mid = sma(c, 50)
    upper = mid + 2 * c.rolling(50).std()
    return state(c > upper, c < mid) / len(MA9)
