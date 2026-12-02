"""Variance risk premium timing on SPY.

Rule: daily. 100% SPY when VIX > 100 x SPY vol(21), i.e. implied above realized; otherwise cash.
"""
from strategies.lib import one, vol

NAME = "VIX vs realized vol timing (SPY)"
FAMILY = "volatility/VIX regime"
SOURCE = ("Bollerslev, Tauchen, Zhou 2009, \"Expected Stock Returns and Variance Risk Premia\", RFS. "
          "https://doi.org/10.1093/rfs/hhp008 (timing rule is practitioner)")


def signal(d):
    spy = d.close["SPY"]
    # VIX is in percent points and vol() is a decimal, so scale vol by 100.
    return one(d, "SPY", (d.vix > 100 * vol(spy, 21)).astype(float))
