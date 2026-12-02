"""Time-series momentum sized by a t-statistic of returns.

Rule: at each month-end, for each MA9 asset t = mean / std of daily returns over 252 days x sqrt(252); signal = clip(t, -1, 1); weight = signal x (0.10 / vol(60)) / 9, gross capped.
"""
import numpy as np

from strategies.lib import MA9, month_end, on, vol

NAME = "Time-series momentum, t-stat signal (MA9)"
FAMILY = "momentum (time-series)"
SOURCE = ("Baltas & Kosowski 2013, \"Momentum Strategies in Futures Markets and Trend-Following Funds\" (SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1968996")


def signal(d):
    c = d.close[MA9]
    daily = c.pct_change(fill_method=None)
    t = daily.rolling(252).mean() / daily.rolling(252).std() * np.sqrt(252)
    w = t.clip(-1, 1) * (0.10 / vol(c, 60)) / len(MA9)
    return on(w.fillna(0.0), month_end(d.close.index))
