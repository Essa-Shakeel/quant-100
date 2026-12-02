"""Time-series and cross-sectional momentum blend on the MA9 assets.

Rule: at each month-end, a = sign(excess(252)); b = 2 x (rank of ret(252) ascending - 1) / (N - 1) - 1 over the
eligible MA9 assets; s = 0.5 a + 0.5 b; w = s x (0.10 / vol(60)) / 9; gross capped at 1.
"""
import numpy as np

from strategies.lib import MA9, excess, month_end, on, ret, vol

NAME = "TSMOM and XSMOM blend (MA9)"
FAMILY = "ensemble/combos"
SOURCE = ("Moskowitz, Ooi, Pedersen 2012, \"Time Series Momentum\", Journal of Financial Economics; "
          "Asness, Moskowitz, Pedersen 2013, \"Value and Momentum Everywhere\", Journal of Finance. "
          "https://doi.org/10.1111/jofi.12021")


def signal(d):
    c = d.close[MA9]
    a = np.sign(excess(d, c, 252))
    r = ret(c, 252)
    n = r.notna().sum(axis=1)
    rank = r.rank(axis=1, ascending=True)
    # With one eligible asset the cross-section is empty: b is undefined, so the score is 0 (no position).
    b = (2 * (rank - 1).div(n - 1, axis=0) - 1).where(n > 1)
    raw = (0.5 * a + 0.5 * b) * (0.10 / vol(c, 60)) / len(MA9)
    w = on(raw.replace([np.inf, -np.inf], np.nan).fillna(0.0), month_end(d.close.index))
    gross = w.abs().sum(axis=1)
    return w.div(gross.clip(lower=1.0), axis=0)
