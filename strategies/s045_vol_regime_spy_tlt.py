"""Realized-volatility regime switch between SPY and TLT.

Rule: at each week-end, hold 100% SPY if SPY vol(20) < SPY vol(120), otherwise 100% TLT.
"""
import pandas as pd

from strategies.lib import on, vol, week_end

NAME = "Realized vol regime switch (SPY / TLT)"
FAMILY = "volatility/VIX regime"
SOURCE = "Classic practitioner rule (short vs long realized-vol regime switch); no primary paper, no URL"


def signal(d):
    spy = d.close["SPY"]
    v20, v120 = vol(spy, 20), vol(spy, 120)
    known = v20.notna() & v120.notna()  # no history yet: cash
    calm = (v20 < v120) & known
    w = pd.DataFrame({"SPY": calm.astype(float), "TLT": (known & ~calm).astype(float)}, index=d.close.index)
    return on(w, week_end(d.close.index))
