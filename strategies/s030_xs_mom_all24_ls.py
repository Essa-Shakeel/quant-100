"""Cross-asset momentum long-short across all 24 ETFs.

Rule: at each month-end, rank ALL24 by (12-1 momentum) / vol(252); long the top 6 and short the bottom 6, 0.5 gross per leg.
"""
from strategies.lib import ALL24, bottom_n, mom12_1, month_end, on, top_n, vol

NAME = "Cross-asset 12-1 momentum long-short (ALL24)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = ("Asness, Moskowitz, Pedersen 2013, \"Value and Momentum Everywhere\", Journal of Finance. "
          "https://doi.org/10.1111/jofi.12021")


def signal(d):
    c = d.close[ALL24]
    score = mom12_1(c) / vol(c, 252)
    w = top_n(score, 6, 0.5) + bottom_n(score, 6, 0.5)
    return on(w, month_end(d.close.index))
