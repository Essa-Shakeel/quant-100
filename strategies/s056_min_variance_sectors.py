"""Minimum-variance weights across the nine sector ETFs.

Rule: at each month-end, take the 120-day covariance of SECT9 daily returns, shrink it halfway to its
diagonal, weight by inv(C) @ 1, set negative weights to 0 and normalize to sum 1.
"""
import numpy as np
import pandas as pd

from strategies.lib import SECT9, month_end, on

NAME = "Minimum-variance sector ETFs"
FAMILY = "risk parity/allocation"
SOURCE = ("Clarke, de Silva, Thorley 2006, \"Minimum-Variance Portfolios in the U.S. Equity Market\", "
          "Journal of Portfolio Management. https://www.pm-research.com/content/iijpormgmt/33/1/10")

WINDOW = 120


def signal(d):
    rets = d.close[SECT9].pct_change(fill_method=None)
    w = pd.DataFrame(0.0, index=d.close.index, columns=SECT9)
    for t in d.close.index[month_end(d.close.index).values]:
        win = rets.loc[:t].tail(WINDOW)
        if len(win) < WINDOW or win.isna().any().any():
            continue
        c = win.cov().values
        c = 0.5 * c + 0.5 * np.diag(np.diag(c))
        x = np.clip(np.linalg.solve(c, np.ones(len(SECT9))), 0, None)
        if x.sum() > 0:
            w.loc[t] = x / x.sum()
    return on(w, month_end(d.close.index))
