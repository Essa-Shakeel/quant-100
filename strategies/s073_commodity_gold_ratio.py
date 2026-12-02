"""Commodity/gold ratio: equities when commodities lead gold, long bonds otherwise.

Rule: weekly, q = DBC / GLD. Hold 100% SPY if q is above its SMA(120), else 100% TLT.
Cash while SMA(120) of q is not yet available.
"""
import pandas as pd

from strategies.lib import on, sma, week_end

NAME = "DBC/GLD commodity-gold ratio switch"
FAMILY = "carry/curve/macro-proxy"
SOURCE = "Classic practitioner rule (commodity/gold growth gauge, analog of copper/gold ratio); no paper verified"


def signal(d):
    q = d.close["DBC"] / d.close["GLD"]
    s = sma(q, 120)
    w = pd.DataFrame({"SPY": (q > s).astype(float), "TLT": (q <= s).astype(float)}, index=q.index)
    return on(w, week_end(d.close.index))
