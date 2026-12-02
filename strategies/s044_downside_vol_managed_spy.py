"""Downside volatility-managed SPY.

Rule: month-end. dv = sqrt(mean(min(r,0)^2 over 21 days) x 252) on SPY daily returns r; SPY weight = min(1, 0.08 / dv); the remainder is cash.
"""
import numpy as np

from strategies.lib import month_end, on, one

NAME = "Downside volatility-managed SPY (8% target)"
FAMILY = "volatility/VIX regime"
SOURCE = ("Downside variant of Moreira & Muir 2017; Qiao, Yan, Deng 2020, \"Downside Volatility-Managed "
          "Portfolios\", JPM 46(7). https://jpm.pm-research.com/content/46/7/13")


def signal(d):
    spy = d.close["SPY"]
    r = spy.pct_change(fill_method=None)
    dv = np.sqrt(r.clip(upper=0).pow(2).rolling(21).mean() * 252)
    w = (0.08 / dv).clip(upper=1).fillna(0.0)
    return on(one(d, "SPY", w), month_end(d.close.index))
