"""Weekly short-term reversal across sectors, long-short.

Rule: weekly. Rank SECT9 by 5-day return; long the 3 worst and short the 3 best, 0.5 gross per leg, equal-weighted inside each leg.
"""
from strategies.lib import SECT9, bottom_n, on, ret, top_n, week_end

NAME = "Sector 5-day reversal, long-short (control)"
FAMILY = "mean reversion (control)"
SOURCE = ("Lehmann 1990, \"Fads, Martingales, and Market Efficiency\", QJE. "
          "https://doi.org/10.2307/2937816 (Jegadeesh 1990 not checked)")


def signal(d):
    r5 = ret(d.close[SECT9], 5)
    w = bottom_n(r5, 3, gross=0.5) - top_n(r5, 3, gross=0.5)
    return on(w, week_end(d.close.index))
