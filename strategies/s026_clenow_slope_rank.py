"""Clenow exponential-slope ranking with an SPY trend filter.

Rule: at each week-end, score EQ15 by the annualized exponential regression slope of ln(close) over 90 days, times R^2. Pick the top 4, weight by 1/vol(20) normalized to 1, and hold only if SPY close > SMA(200), else cash.
"""
import numpy as np

from strategies.lib import EQ15, on, sma, vol, week_end

NAME = "Clenow exponential slope ranking (EQ15, SPY trend filter)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = "Clenow 2015, \"Stocks on the Move\" (adapted to ETFs). Book not verified online; no URL."


def _score(y):
    if np.isnan(y).any():
        return np.nan
    x = np.arange(len(y))
    slope, _ = np.polyfit(x, y, 1)
    r2 = np.corrcoef(x, y)[0, 1] ** 2
    return (np.exp(slope) ** 252 - 1) * r2


def signal(d):
    c = d.close
    score = np.log(c[EQ15]).rolling(90).apply(_score, raw=True)
    pick = score.rank(axis=1, ascending=False, method="first") <= 4

    inv = (1 / vol(c[EQ15], 20)).where(pick, 0.0)
    w = inv.div(inv.sum(axis=1).replace(0, np.nan), axis=0).fillna(0.0)
    spy_up = c["SPY"] > sma(c["SPY"], 200)
    w = w.mul(spy_up.astype(float), axis=0)
    return on(w, week_end(c.index))
