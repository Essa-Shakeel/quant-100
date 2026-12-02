"""Meta ensemble of four rules with volatility targeting.

Rule: daily, base = equal-weight average of the weights of rules 002, 021, 039 and 095. pv = vol(60) of the base
portfolio's own daily returns (weights lagged one day); scale = min(1, 0.08 / pv); weights = scale x base.
"""
import numpy as np

from strategies.lib import base_returns, strategy

NAME = "Meta ensemble, vol-targeted (002/021/039/095)"
FAMILY = "ensemble/combos"
SOURCE = ("Harvey, Hoyle, Korgaonkar, Rattray, Sargaison, Van Hemert 2018, \"The Impact of Volatility Targeting\", "
          "Journal of Portfolio Management. https://doi.org/10.3905/jpm.2018.45.1.014; Carver 2015, Systematic Trading (book)")
MEMBERS = (2, 21, 39, 95)


def signal(d):
    base = sum(strategy(sid, d) for sid in MEMBERS) / len(MEMBERS)
    pv = base_returns(base, d).rolling(60).std() * np.sqrt(252)
    # Warmup (vol NaN) -> cash.
    scale = (0.08 / pv).clip(upper=1.0).fillna(0.0)
    return base.mul(scale, axis=0)
