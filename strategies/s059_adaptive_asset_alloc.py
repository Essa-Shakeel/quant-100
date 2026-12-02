"""Adaptive asset allocation: minimum-variance weights on the strongest five of ten ETFs.

Rule: at each month-end, keep the five highest 126-day returns. Covariance = 60-day correlation scaled by
20-day volatility. Weight by inv(C) @ 1, set negative weights to 0 and normalize to sum 1.
"""
import numpy as np
import pandas as pd

from strategies.lib import month_end, on, ret, top_n, vol

NAME = "Adaptive asset allocation"
FAMILY = "risk parity/allocation"
SOURCE = ("Butler, Philbrick, Gordillo 2012, \"Adaptive Asset Allocation: A Primer\", SSRN. "
          "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2328254")

UNIVERSE = ["SPY", "IWM", "EFA", "EEM", "VNQ", "IEF", "TLT", "LQD", "DBC", "GLD"]
KEEP = 5
CORR_WINDOW = 60
VOL_WINDOW = 20


def signal(d):
    close = d.close[UNIVERSE]
    rets = close.pct_change(fill_method=None)
    picked = top_n(ret(close, 126), KEEP) > 0
    vols = vol(close, VOL_WINDOW)
    w = pd.DataFrame(0.0, index=close.index, columns=UNIVERSE)
    for t in close.index[month_end(close.index).values]:
        sel = picked.loc[t]
        names = sel[sel].index
        win = rets.loc[:t, names].tail(CORR_WINDOW)
        v = vols.loc[t, names]
        if len(names) == 0 or len(win) < CORR_WINDOW or win.isna().any().any() or v.isna().any():
            continue
        cov = win.corr().values * np.outer(v.values, v.values)
        x = np.clip(np.linalg.solve(cov, np.ones(len(names))), 0, None)
        if x.sum() > 0:
            w.loc[t, names] = x / x.sum()
    return on(w, month_end(close.index))
