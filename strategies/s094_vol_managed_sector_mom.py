"""Volatility-managed sector momentum.

Rule: at each month-end, base = rule 023 weights; the base portfolio's own daily returns (weights lagged one day, gross
of costs) give sv = vol(126); scale = min(1, 0.12 / sv); weights = scale x base.
"""
import numpy as np

from strategies.lib import base_returns, month_end, on, strategy

NAME = "Volatility-managed sector momentum"
FAMILY = "ensemble/combos"
SOURCE = ("Barroso & Santa-Clara 2015, \"Momentum Has Its Moments\", Journal of Financial Economics. "
          "https://doi.org/10.1016/j.jfineco.2014.11.010")


def signal(d):
    base = strategy(23, d)
    sv = base_returns(base, d).rolling(126).std() * np.sqrt(252)
    # Warmup (vol NaN) -> cash.
    scale = (0.12 / sv).clip(upper=1.0).fillna(0.0)
    return on(base.mul(scale, axis=0), month_end(d.close.index))
