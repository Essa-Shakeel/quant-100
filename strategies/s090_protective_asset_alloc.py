"""Protective asset allocation with a bond fallback.

Rule: at each month-end, mom = close / SMA(252) - 1 for the risky list. The bond fraction BF = min(1, (N - n) / (N / 2)),
where N is the eligible count and n the count with mom > 0. Hold the top 6 positive-mom assets at (1 - BF) / 6 each,
BF in IEF, leftover in cash.
"""
from strategies.lib import month_end, on, sma

NAME = "Protective asset allocation (PAA2)"
FAMILY = "ensemble/combos"
SOURCE = ("Keller & Keuning 2016, \"Protective Asset Allocation (PAA): A Simple Momentum-Based Alternative for "
          "Term Deposits\" (SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734")
RISKY = ["SPY", "QQQ", "IWM", "DIA", "EFA", "EEM", "VNQ", "DBC", "GLD", "HYG", "LQD", "TLT"]


def signal(d):
    c = d.close[RISKY]
    mom = c / sma(c, 252) - 1
    n_eligible = mom.notna().sum(axis=1)
    positive = mom > 0
    n_pos = positive.sum(axis=1)
    # No eligible asset (no history) -> bond fraction 0 and everything in cash.
    bond = ((n_eligible - n_pos) / (n_eligible / 2)).clip(upper=1.0).fillna(0.0)
    top6 = positive & (mom.rank(axis=1, ascending=False, method="first") <= 6)
    w = top6.astype(float).mul((1 - bond) / 6, axis=0)
    w["IEF"] = bond
    return on(w.fillna(0.0), month_end(d.close.index))
