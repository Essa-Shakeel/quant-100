"""Betting against beta across sectors, unlevered.

Rule: at each month-end, beta = cov(sector, SPY) / var(SPY) on 252 daily returns. Long the 3 lowest-beta
sectors and short the 3 highest, 0.5 gross per leg, so the book is net short beta.
"""
from strategies.lib import SECT9, bottom_n, month_end, on, top_n

NAME = "Betting against beta, sectors (unlevered)"
FAMILY = "volatility/VIX regime (control)"
SOURCE = ("Frazzini, Pedersen 2014, \"Betting Against Beta\", Journal of Financial Economics. "
          "https://doi.org/10.1016/j.jfineco.2013.10.005")


def signal(d):
    r = d.close[SECT9].pct_change(fill_method=None)
    mkt = d.close["SPY"].pct_change(fill_method=None)
    beta = r.rolling(252).cov(mkt).div(mkt.rolling(252).var(), axis=0)
    w = bottom_n(beta, 3, gross=0.5) - top_n(beta, 3, gross=0.5)
    return on(w, month_end(d.close.index))
