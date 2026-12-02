"""Inverse-volatility weights on the MA9 universe, rebalanced monthly.

Rule: at each month-end, weight each MA9 ticker proportional to 1 / vol(60), normalized to sum to 1.
Only tickers with a valid vol on that date get weight.
"""
from strategies.lib import MA9, month_end, on, vol

NAME = "Inverse-vol MA9 (vol60)"
FAMILY = "risk parity/allocation"
SOURCE = ("Asness, Frazzini, Pedersen 2012, \"Leverage Aversion and Risk Parity\", Financial Analysts Journal. "
          "https://ideas.repec.org/a/taf/ufajxx/v68y2012i1p47-59.html")


def signal(d):
    v = vol(d.close[MA9], 60)
    inv = (1 / v).where(v > 0)  # NaN vol drops the ticker from that day's weights
    w = inv.div(inv.sum(axis=1), axis=0).fillna(0.0)
    return on(w, month_end(d.close.index))
