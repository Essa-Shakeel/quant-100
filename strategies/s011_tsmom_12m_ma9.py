"""Time-series momentum on the MA9 assets, 12-month excess return, volatility-scaled.

Rule: at each month-end, for each MA9 asset w = sign(excess(252)) x (0.10 / vol(60)) / 9; gross capped at 1.
"""
import numpy as np

from strategies.lib import MA9, excess, month_end, on, vol

NAME = "Time-series momentum 12m (MA9)"
FAMILY = "momentum (time-series)"
SOURCE = ("Moskowitz, Ooi, Pedersen 2012, \"Time Series Momentum\", Journal of Financial Economics. "
          "https://www.sciencedirect.com/science/article/pii/S0304405X11002613")


def signal(d):
    c = d.close[MA9]
    raw = np.sign(excess(d, c, 252)) * (0.10 / vol(c, 60)) / len(MA9)
    # Missing history or zero volatility gives no position, not an infinite weight.
    w = on(raw.replace([np.inf, -np.inf], np.nan).fillna(0.0), month_end(d.close.index))
    gross = w.abs().sum(axis=1)
    return w.div(gross.clip(lower=1.0), axis=0)
