"""Equal risk contribution across the MA9 universe, rebalanced monthly.

Rule: at each month-end, C = covariance of MA9 daily returns over the last 120 days. Weights are the long-only
portfolio where every asset contributes the same share of risk, found by solving the convex form
min 0.5 x'Cx - (1/N) sum(log x), x > 0, then scaling x to sum to 1 (Spinu 2013).
"""
import numpy as np
import pandas as pd
from scipy.optimize import minimize

from strategies.lib import MA9, month_end, on

NAME = "Equal risk contribution, MA9 (120d cov)"
FAMILY = "risk parity/allocation"
SOURCE = ("Maillard, Roncalli, Teiletche 2010, \"The Properties of Equally Weighted Risk Contribution Portfolios\", "
          "Journal of Portfolio Management. https://doi.org/10.3905/jpm.2010.36.4.060; "
          "solver: Spinu 2013, \"An Algorithm for Computing Risk Parity Weights\", SSRN 2297383")


def erc_weights(cov):
    n = len(cov)
    cov = cov / np.mean(np.diag(cov))  # scale-free: daily covariances are tiny and stop the solver early
    b = np.full(n, 1.0 / n)
    x0 = 1 / np.sqrt(np.diag(cov))
    res = minimize(lambda x: 0.5 * x @ cov @ x - b @ np.log(x), x0, jac=lambda x: cov @ x - b / x,
                   method="L-BFGS-B", bounds=[(1e-12, None)] * n, options={"ftol": 1e-15, "gtol": 1e-12})
    return res.x / res.x.sum()


def signal(d):
    rets = d.close[MA9].pct_change(fill_method=None)
    dates = d.close.index[month_end(d.close.index).values]
    w = pd.DataFrame(0.0, index=d.close.index, columns=MA9)
    for t in dates:
        window = rets.loc[:t].tail(120)
        names = window.columns[window.notna().all()]  # only tickers with a full 120-day window
        if len(names) == 0:
            continue
        w.loc[t, names] = erc_weights(window[names].cov().values)
    return on(w, month_end(d.close.index))
