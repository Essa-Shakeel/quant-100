"""Cyclical vs defensive consumer ratio: risk-on when discretionary beats staples.

Rule: weekly, q = XLY / XLP. Hold 100% SPY if q is above its SMA(120), else 100% XLP.
Cash while SMA(120) of q is not yet available.
"""
import pandas as pd

from strategies.lib import on, sma, week_end

NAME = "XLY/XLP cyclical-defensive ratio switch"
FAMILY = "carry/curve/macro-proxy"
SOURCE = "Classic practitioner rule (discretionary vs staples risk-appetite ratio); no paper verified"


def signal(d):
    q = d.close["XLY"] / d.close["XLP"]
    s = sma(q, 120)
    w = pd.DataFrame({"SPY": (q > s).astype(float), "XLP": (q <= s).astype(float)}, index=q.index)
    return on(w, week_end(d.close.index))
