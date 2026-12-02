"""Top 2 equity regions by 6-month return.

Rule: at each month-end, rank EQ6 by ret(126) and hold the top 2 at 50% each. No absolute filter, always invested.
"""
from strategies.lib import EQ6, month_end, on, ret, top_n

NAME = "Equity region top 2 by 6m return (EQ6)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = ("Asness, Moskowitz, Pedersen 2013, \"Value and Momentum Everywhere\", Journal of Finance. "
          "https://doi.org/10.1111/jofi.12021")


def signal(d):
    score = ret(d.close[EQ6], 126)
    return on(top_n(score, 2), month_end(d.close.index))
