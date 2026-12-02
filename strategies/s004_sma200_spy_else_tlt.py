"""SPY or TLT on a 200-day average, checked weekly.

Rule: at each week-end, 100% SPY if close > SMA(200), otherwise 100% TLT.
"""
import pandas as pd

from strategies.lib import on, sma, week_end

NAME = "SMA(200) SPY else TLT"
FAMILY = "trend"
SOURCE = "Classic practitioner rule (200-day filter with long-bond fallback)"


def signal(d):
    spy = d.close["SPY"]
    ma = sma(spy, 200)
    spy_on = spy > ma
    # Cash until the average exists, so the TLT leg never runs on warmup data.
    w = pd.DataFrame({"SPY": spy_on.astype(float),
                      "TLT": ((~spy_on) & ma.notna()).astype(float)}, index=d.close.index)
    return on(w, week_end(d.close.index))
