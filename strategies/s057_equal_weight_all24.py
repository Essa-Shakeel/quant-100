"""Equal weight across every eligible ETF in the 24-ETF universe.

Rule: at each month-end, hold 1/N in every ticker of ALL24 that has a price that day.
"""
import numpy as np

from strategies.lib import ALL24, month_end, on

NAME = "Equal weight all 24 ETFs"
FAMILY = "risk parity/allocation (control)"
SOURCE = ("DeMiguel, Garlappi, Uppal 2009, \"Optimal Versus Naive Diversification: How Inefficient is the "
          "1/N Portfolio Strategy?\", Review of Financial Studies. "
          "https://academic.oup.com/rfs/article-abstract/22/5/1915/1592901")


def signal(d):
    elig = d.close[ALL24].notna().astype(float)
    w = elig.div(elig.sum(axis=1).replace(0, np.nan), axis=0).fillna(0.0)
    return on(w, month_end(d.close.index))
