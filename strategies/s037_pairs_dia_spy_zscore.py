"""Log-price spread between DIA and SPY, z-score reversion.

Rule: daily. s = ln(DIA) - ln(SPY); z = (s - mean(s, 60)) / std(s, 60). Short the spread (-0.5 DIA, +0.5 SPY) when z > 2; long it (+0.5 DIA, -0.5 SPY) when z < -2; exit to cash when abs(z) < 0.5.
"""
import numpy as np
import pandas as pd

NAME = "DIA/SPY pairs z-score (log spread)"
FAMILY = "mean reversion"
SOURCE = ("Gatev, Goetzmann, Rouwenhorst 2006, \"Pairs Trading: Performance of a Relative-Value "
          "Arbitrage Rule\", RFS. https://doi.org/10.1093/rfs/hhj020")


def signal(d):
    spy, dia = d.close["SPY"], d.close["DIA"]
    s = np.log(dia) - np.log(spy)
    z = (s - s.rolling(60).mean()) / s.rolling(60).std()
    # Position depends on the path: it is held from entry until |z| falls below 0.5.
    pos = np.zeros(len(z))
    cur = 0
    for i, v in enumerate(z.values):
        if cur == 0:
            if v > 2:
                cur = -1
            elif v < -2:
                cur = 1
        elif abs(v) < 0.5:
            cur = 0
        pos[i] = cur
    pos = pd.Series(pos, index=z.index)
    return pd.DataFrame({"DIA": 0.5 * pos, "SPY": -0.5 * pos}, index=d.close.index)
