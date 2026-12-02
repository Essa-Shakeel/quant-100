"""Vigilant asset allocation: breadth-gated switch between risky and safe assets.

Rule: at each month-end, score = 12 x ret(21) + 4 x ret(63) + 2 x ret(126) + 1 x ret(252). If every eligible risky
asset scores above zero, hold 100% of the top-scoring risky asset; otherwise 100% of the top-scoring safe asset.
"""
import numpy as np
import pandas as pd

from strategies.lib import month_end, on, ret

NAME = "Vigilant asset allocation (VAA-G4)"
FAMILY = "ensemble/combos"
SOURCE = ("Keller & Keuning 2017, \"Breadth Momentum and Vigilant Asset Allocation (VAA): Winning More by Losing "
          "Less\" (SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624")
RISKY = ["SPY", "EFA", "EEM", "HYG"]
SAFE = ["LQD", "IEF", "SHY"]


def score(c):
    return 12 * ret(c, 21) + 4 * ret(c, 63) + 2 * ret(c, 126) + ret(c, 252)


def top_name(sc):
    """Column with the highest score per row; NaN where no column is eligible."""
    best = sc.fillna(-np.inf).idxmax(axis=1)
    return best.where(sc.notna().any(axis=1))


def signal(d):
    sc = score(d.close)
    risky, safe = sc[RISKY], sc[SAFE]
    # Ineligible (NaN) risky assets are left out of the breadth test.
    all_positive = ((risky > 0) | risky.isna()).all(axis=1) & risky.notna().any(axis=1)
    pick = top_name(risky).where(all_positive, top_name(safe))
    w = pd.DataFrame({t: (pick == t).astype(float) for t in RISKY + SAFE}, index=d.close.index)
    return on(w, month_end(d.close.index))
