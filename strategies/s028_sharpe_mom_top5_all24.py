"""Risk-adjusted momentum across all 24 ETFs.

Rule: at each month-end, rank ALL24 by excess(252) / vol(252) and hold the top 5 at 20% each.
"""
from strategies.lib import ALL24, excess, month_end, on, top_n, vol

NAME = "Sharpe-style momentum top 5 (ALL24)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = "Classic practitioner rule (risk-adjusted momentum ranking). No primary source checked; no URL."


def signal(d):
    c = d.close[ALL24]
    score = excess(d, c, 252) / vol(c, 252)
    return on(top_n(score, 5), month_end(d.close.index))
