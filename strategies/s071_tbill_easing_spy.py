"""Bill-rate easing filter: stay invested while short rates are flat or falling.

Rule: at each month-end, hold 100% SPY if the daily T-bill rate today is at or below its value 126 days ago;
cash otherwise.
"""
from strategies.lib import month_end, on, one

NAME = "T-bill rate easing filter (SPY)"
FAMILY = "carry/curve/macro-proxy"
SOURCE = ("Jensen, Mercer, Johnson 1996, \"Business Conditions, Monetary Policy, and Expected Security Returns\", "
          "Journal of Financial Economics. https://www.sciencedirect.com/science/article/pii/0304405X96895377")


def signal(d):
    easing = (d.rf <= d.rf.shift(126)).astype(float)
    return on(one(d, "SPY", easing), month_end(d.close.index))
