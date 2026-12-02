"""Dual momentum pick with volatility-targeted sizing.

Rule: at each month-end, hold the asset that rule 021 holds, at min(1, 0.10 / vol(20)) of capital; the rest is cash.
"""
import numpy as np
import pandas as pd

from strategies.lib import month_end, on, strategy, vol

NAME = "Dual momentum pick, vol-targeted (GEM)"
FAMILY = "ensemble/combos"
SOURCE = ("Antonacci 2014, Dual Momentum Investing (book); "
          "Moreira & Muir 2017, \"Volatility Managed Portfolios\", Journal of Finance. https://doi.org/10.1111/jofi.12513")


def signal(d):
    pick = strategy(21, d)
    held = pick.abs().values
    rows = np.arange(len(held))
    col = held.argmax(axis=1)
    has = held.max(axis=1) > 0
    vol20 = vol(d.close, 20).values[rows, col]
    # Warmup (vol NaN) or no pick -> cash.
    scale = np.nan_to_num(np.where(has, np.minimum(1.0, 0.10 / vol20), 0.0))
    w = np.zeros(held.shape)
    w[rows, col] = scale
    out = pd.DataFrame(w, index=d.close.index, columns=pick.columns)
    return on(out, month_end(d.close.index))
