"""Defensive asset allocation with a canary breadth test.

Rule: at each month-end, score as in rule 091. Canaries EEM and IEF: b = number with score <= 0. Cash fraction CF is
0, 0.5 or 1 for b = 0, 1, 2. Hold the top 6 risky assets by score at (1 - CF) / 6 each; CF goes to the top-scoring of
SHY, IEF, LQD.
"""
import numpy as np
import pandas as pd

from strategies.lib import month_end, on, ret

NAME = "Defensive asset allocation (DAA)"
FAMILY = "ensemble/combos"
SOURCE = ("Keller & Keuning 2018, \"Breadth Momentum and the Canary Universe: Defensive Asset Allocation (DAA)\" "
          "(SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3212862")
RISKY = ["SPY", "QQQ", "IWM", "DIA", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "HYG", "LQD"]
CANARY = ["EEM", "IEF"]
SAFE = ["SHY", "IEF", "LQD"]


def score(c):
    return 12 * ret(c, 21) + 4 * ret(c, 63) + 2 * ret(c, 126) + ret(c, 252)


def signal(d):
    sc = score(d.close)
    breadth = (sc[CANARY] <= 0).sum(axis=1)  # NaN (ineligible) is not counted
    cash = pd.Series(np.select([breadth == 0, breadth == 1], [0.0, 0.5], default=1.0), index=d.close.index)
    w = (sc[RISKY].rank(axis=1, ascending=False, method="first") <= 6).astype(float)
    w = w.mul((1 - cash) / 6, axis=0)
    safe = sc[SAFE].fillna(-np.inf).idxmax(axis=1).where(sc[SAFE].notna().any(axis=1))
    for t in SAFE:
        w[t] = w.get(t, 0.0) + (safe == t).astype(float) * cash  # LQD is in both lists
    return on(w.fillna(0.0), month_end(d.close.index))
