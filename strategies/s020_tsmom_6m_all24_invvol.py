"""Six-month time-series momentum across all 24 ETFs, inverse-volatility weighted.

Rule: at each month-end, longs are the ALL24 tickers with a positive 126-day excess return; each long gets (1 / vol(60)) divided by the sum of (1 / vol(60)) over all eligible tickers. The share of non-longs stays in cash.
"""
import numpy as np

from strategies.lib import ALL24, excess, month_end, on, vol

NAME = "Time-series momentum 6m, inverse-vol (ALL24)"
FAMILY = "momentum (time-series)"
SOURCE = ("Moskowitz, Ooi, Pedersen 2012, \"Time Series Momentum\", Journal of Financial Economics; "
          "inverse-vol breadth variant. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2089463")


def signal(d):
    c = d.close[ALL24]
    ex = excess(d, c, 126)
    inv_vol = 1 / vol(c, 60)
    eligible = ex.notna() & inv_vol.notna()
    inv_vol = inv_vol.where(eligible, 0.0)
    longs = (ex > 0) & eligible
    total = inv_vol.sum(axis=1).replace(0, np.nan)
    w = inv_vol.where(longs, 0.0).div(total, axis=0)
    return on(w.fillna(0.0), month_end(d.close.index))
