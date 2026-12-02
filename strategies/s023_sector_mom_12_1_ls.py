"""Sector momentum long-short on 12-1 momentum.

Rule: at each month-end, rank the nine sector ETFs by 12-1 momentum; long the top 3 and short the bottom 3, 0.5 gross per leg, equal weight inside each leg.
"""
from strategies.lib import SECT9, bottom_n, mom12_1, month_end, on, top_n

NAME = "Sector 12-1 momentum long-short (SECT9)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = ("Jegadeesh & Titman 1993, Journal of Finance; Moskowitz & Grinblatt 1999, "
          "\"Do Industries Explain Momentum?\", Journal of Finance. https://doi.org/10.1111/0022-1082.00146")


def signal(d):
    score = mom12_1(d.close[SECT9])
    w = top_n(score, 3, 0.5) + bottom_n(score, 3, 0.5)
    return on(w, month_end(d.close.index))
