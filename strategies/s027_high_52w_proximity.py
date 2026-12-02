"""Nearness to the 52-week high.

Rule: at each month-end, rank EQ15 by close / rolling max of close over 252 days (today included) and hold the top 3 at 1/3 each.
"""
from strategies.lib import EQ15, month_end, on, top_n

NAME = "52-week high proximity (EQ15)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = ("George & Hwang 2004, \"The 52-Week High and Momentum Investing\", Journal of Finance. "
          "https://www.bauer.uh.edu/tgeorge/papers/gh4-paper.pdf")


def signal(d):
    c = d.close[EQ15]
    score = c / c.rolling(252).max()
    return on(top_n(score, 3), month_end(d.close.index))
