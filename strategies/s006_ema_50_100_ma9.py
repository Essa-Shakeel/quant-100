"""EMA 50/100 trend filter on the MA9 assets, checked weekly.

Rule: at each week-end, nine 1/9 sleeves on MA9; a sleeve is long if EMA(50) > EMA(100), else cash.
"""
from strategies.lib import MA9, ema, on, week_end

NAME = "EMA 50/100 trend (MA9 sleeves)"
FAMILY = "trend"
SOURCE = "Clenow 2013, \"Following the Trend\" (EMA 50/100 trend filter)"


def signal(d):
    c = d.close[MA9]
    w = (ema(c, 50) > ema(c, 100)) * (1 / len(MA9))
    return on(w, week_end(d.close.index))
