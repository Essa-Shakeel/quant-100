"""Fixed-income relative strength.

Rule: at each month-end, rank BOND6 by ret(63) and hold the top 2 at 50% each.
"""
from strategies.lib import BOND6, month_end, on, ret, top_n

NAME = "Bond relative strength top 2 (BOND6)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = "Classic practitioner rule (fixed-income relative strength). No primary source checked; no URL."


def signal(d):
    score = ret(d.close[BOND6], 63)
    return on(top_n(score, 2), month_end(d.close.index))
