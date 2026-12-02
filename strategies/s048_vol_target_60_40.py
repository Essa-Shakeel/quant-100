"""Volatility-targeted 60/40 with a 0.10 rebalance band.

Rule: base = 60% SPY + 40% IEF. Scale = min(1, 0.08 / vol(60) of the base portfolio's daily returns),
recomputed daily, but the position only changes when the target scale moves more than 0.10 from the held one.
"""
import numpy as np
import pandas as pd

from strategies.lib import base_returns

NAME = "Vol-targeted 60/40 (8% target, 0.10 band)"
FAMILY = "volatility/VIX regime"
SOURCE = ("Harvey, Hoyle, Korgaonkar, Rattray, Sargaison, Van Hemert 2018, \"The Impact of Volatility Targeting\", "
          "Journal of Portfolio Management. https://doi.org/10.3905/jpm.2018.45.1.014")


def hold_band(target, band):
    """Keep the held value until the target moves more than `band`; flat while the target is unknown."""
    out, cur = [], np.nan
    for x in target:
        if np.isnan(x):
            cur = np.nan
            out.append(0.0)
            continue
        if np.isnan(cur) or abs(x - cur) > band:
            cur = x
        out.append(cur)
    return np.array(out)


def signal(d):
    base = pd.DataFrame({"SPY": 0.6, "IEF": 0.4}, index=d.close.index)
    pv = base_returns(base, d).rolling(60).std() * np.sqrt(252)
    scale = (0.08 / pv).clip(upper=1.0)
    held = hold_band(scale.values, 0.10)
    return pd.DataFrame({"SPY": 0.6 * held, "IEF": 0.4 * held}, index=d.close.index)
