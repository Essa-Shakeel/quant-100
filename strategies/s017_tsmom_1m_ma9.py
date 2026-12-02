"""Short-horizon time-series momentum (one-month lookback), a control.

Rule: at each month-end, for each MA9 asset weight = sign(21-day excess return) x (0.10 / vol(60)) / 9, gross capped.
"""
import numpy as np

from strategies.lib import MA9, excess, month_end, on, vol

NAME = "Time-series momentum, 1-month (MA9)"
FAMILY = "momentum (time-series) (control)"
SOURCE = ("Moskowitz, Ooi, Pedersen 2012, \"Time Series Momentum\", Journal of Financial Economics "
          "(1-month lookback variant). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2089463")


def signal(d):
    c = d.close[MA9]
    w = np.sign(excess(d, c, 21)) * (0.10 / vol(c, 60)) / len(MA9)
    return on(w.fillna(0.0), month_end(d.close.index))
