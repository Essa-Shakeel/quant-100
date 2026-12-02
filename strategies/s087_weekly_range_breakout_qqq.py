"""Prior-week range breakout on QQQ.

Rule: daily. Enter when close > the highest high of the prior calendar week; exit when close < the lowest
low of the prior calendar week. Off state is cash.
"""
import pandas as pd
from strategies.lib import one, state

NAME = "Prior-week range breakout (QQQ)"
FAMILY = "breakout/channel"
SOURCE = "Classic practitioner rule (prior-week range breakout)"


def signal(d):
    q = d.close["QQQ"]
    wk = q.index.to_period("W")
    # the prior week is complete before any day of the current week, so no lookahead
    prior_hi = pd.Series(d.high["QQQ"].groupby(wk).max().shift(1).reindex(wk).values, index=q.index)
    prior_lo = pd.Series(d.low["QQQ"].groupby(wk).min().shift(1).reindex(wk).values, index=q.index)
    return one(d, "QQQ", state(q > prior_hi, q < prior_lo))
