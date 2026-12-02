"""Long-term sector reversal, using the return from 756 to 252 days ago.

Rule: month-end. Rank SECT9 by close.shift(252) / close.shift(756) - 1; hold the 3 lowest equally weighted; cash until 756 days of history exist.
"""
from strategies.lib import SECT9, bottom_n, month_end, on

NAME = "Long-term sector reversal, 3 lowest (control)"
FAMILY = "mean reversion (control)"
SOURCE = ("De Bondt & Thaler 1985, \"Does the Stock Market Overreact?\", JF. "
          "https://doi.org/10.1111/j.1540-6261.1985.tb05004.x")


def signal(d):
    c = d.close[SECT9]
    score = c.shift(252) / c.shift(756) - 1
    return on(bottom_n(score, 3), month_end(d.close.index))
