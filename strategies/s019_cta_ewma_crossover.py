"""EWMA crossover signal with a risk-scaled response, daily.

Rule: daily, for each MA9 asset and each (S, L) in (8, 24), (16, 48), (32, 96): x = EMA(S) - EMA(L); y = x / std(close, 63); z = y / std(y, 252); u = z x exp(-z^2 / 4) / 0.89. Signal = mean of the three u; weight = signal x (0.10 / vol(60)) / 9, gross capped.
"""
import numpy as np

from strategies.lib import MA9, ema, vol

NAME = "EWMA crossover, three speeds (MA9)"
FAMILY = "momentum (time-series)"
SOURCE = ("Baz, Granger, Harvey, Le Roux, Rattray 2015, \"Dissecting Investment Strategies in the Cross Section "
          "and Time Series\" (SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2695101")
PAIRS = [(8, 24), (16, 48), (32, 96)]


def signal(d):
    c = d.close[MA9]
    us = []
    for fast, slow in PAIRS:
        x = ema(c, fast) - ema(c, slow)
        y = x / c.rolling(63).std()
        z = y / y.rolling(252).std()
        us.append(z * np.exp(-z ** 2 / 4) / 0.89)
    s = sum(us) / len(us)
    return (s * (0.10 / vol(c, 60)) / len(MA9)).fillna(0.0)
