"""Sector relative strength, top three.

Rule: at each month-end, score = mean of the 21, 63, 126 and 252-day returns for each sector ETF; hold the top three equally weighted.
"""
from strategies.lib import SECT9, month_end, on, ret, top_n

NAME = "Sector relative strength top 3 (SECT9)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = "Faber 2010, \"Relative Strength Strategies for Investing\" (SSRN). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1585517"


def signal(d):
    c = d.close[SECT9]
    score = sum(ret(c, n) for n in (21, 63, 126, 252)) / 4
    return on(top_n(score, 3), month_end(d.close.index))
