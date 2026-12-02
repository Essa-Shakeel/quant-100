"""Aggressive GTAA: top three by blended momentum, each held only above its 210-day SMA.

Rule: at each month-end, universe = MA9 + QQQ IWM TIP HYG. score = mean of ret(21), ret(63), ret(126), ret(252).
Top 3 get 1/3 each if their close > SMA(210), otherwise that third is cash.
"""
from strategies.lib import MA9, month_end, on, ret, sma

NAME = "GTAA aggressive, top 3 (13 assets)"
FAMILY = "ensemble/combos"
SOURCE = ("Faber 2013, \"A Quantitative Approach to Tactical Asset Allocation\" (GTAA update), Journal of Wealth "
          "Management; universe adapted")
UNIVERSE = MA9 + ["QQQ", "IWM", "TIP", "HYG"]


def signal(d):
    c = d.close[UNIVERSE]
    score = sum(ret(c, n) for n in (21, 63, 126, 252)) / 4
    rank = score.rank(axis=1, ascending=False, method="first")
    w = ((rank <= 3) & (c > sma(c, 210))).astype(float) / 3
    return on(w, month_end(d.close.index))
