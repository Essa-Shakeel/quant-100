"""Risk parity across the MA9 assets with a trend gate.

Rule: at each month-end, w_i = (1 / vol(60)_i) normalized over the MA9 assets; keep w_i only if close_i > SMA(200),
otherwise that share is cash.
"""
from strategies.lib import MA9, month_end, on, sma, vol

NAME = "Risk parity trend (MA9)"
FAMILY = "ensemble/combos"
SOURCE = ("Clare, Seaton, Smith, Thomas 2016, \"The Trend is Our Friend: Risk Parity, Momentum and Trend Following "
          "in Global Asset Allocation\", Journal of Behavioral and Experimental Finance. "
          "https://doi.org/10.1016/j.jbef.2016.01.002")


def signal(d):
    c = d.close[MA9]
    inv = 1 / vol(c, 60)
    share = inv.div(inv.sum(axis=1), axis=0)
    w = share.where(c > sma(c, 200), 0.0)
    return on(w.fillna(0.0), month_end(d.close.index))
