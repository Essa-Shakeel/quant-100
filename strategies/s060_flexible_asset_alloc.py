"""Flexible asset allocation: rank seven ETFs on momentum, volatility and correlation.

Rule: at each month-end, rank the universe (1 = best) on 84-day return (higher is better), 84-day volatility
(lower is better) and mean 84-day correlation to the others (lower is better). Score = rank_mom + 0.5 x rank_vol
+ 0.5 x rank_corr. Hold the three lowest scores at 1/3 each; a pick with 84-day return <= 0 goes to cash.
"""
import pandas as pd

from strategies.lib import month_end, on, ret, vol

NAME = "Flexible asset allocation"
FAMILY = "risk parity/allocation"
SOURCE = ("Keller & van Putten 2012, \"Generalized Momentum and Flexible Asset Allocation (FAA): "
          "An Heuristic Approach\", SSRN. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2193735")

UNIVERSE = ["SPY", "EFA", "EEM", "SHY", "IEF", "DBC", "VNQ"]
LOOKBACK = 84
HOLD = 3


def signal(d):
    close = d.close[UNIVERSE]
    rets = close.pct_change(fill_method=None)
    mom = ret(close, LOOKBACK)
    vols = vol(close, LOOKBACK)
    w = pd.DataFrame(0.0, index=close.index, columns=UNIVERSE)
    for t in close.index[month_end(close.index).values]:
        win = rets.loc[:t].tail(LOOKBACK)
        if len(win) < LOOKBACK:
            continue
        names = win.columns[win.notna().all()]
        if len(names) < HOLD:
            continue
        corr = win[names].corr()
        mean_corr = (corr.sum() - 1) / (len(names) - 1)
        score = mom.loc[t, names].rank(ascending=False) + 0.5 * vols.loc[t, names].rank() + 0.5 * mean_corr.rank()
        for name in score.nsmallest(HOLD).index:
            if mom.loc[t, name] > 0:
                w.loc[t, name] = 1 / HOLD
    return on(w, month_end(close.index))
