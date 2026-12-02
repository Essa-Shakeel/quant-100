"""High-yield trend: hold HYG while it is above its 100-day average, Treasuries otherwise.

Rule: daily, 100% HYG when HYG close > SMA(100), else 100% IEF. Cash until SMA(100) exists.
"""
import pandas as pd

from strategies.lib import sma

NAME = "HYG trend, IEF fallback"
FAMILY = "carry/curve/macro-proxy"
SOURCE = "Classic practitioner rule (high-yield carry with trend filter); no paper verified"


def signal(d):
    h = d.close["HYG"]
    s = sma(h, 100)
    return pd.DataFrame({"HYG": (h > s).astype(float), "IEF": (h <= s).astype(float)}, index=h.index)
