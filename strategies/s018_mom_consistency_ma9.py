"""Momentum consistency: count of positive months.

Rule: at each month-end, for each MA9 asset count positive returns among the last 12 non-overlapping 21-day returns; a 1/9 sleeve is long if the count is 8 or more, short if 4 or less, otherwise cash.
"""
from strategies.lib import MA9, month_end, on

NAME = "Momentum consistency, positive months (MA9)"
FAMILY = "momentum (time-series)"
SOURCE = ("Adapted from Da, Gurun, Warachka 2014, \"Frog in the Pan: Continuous Information and Momentum\", "
          "Review of Financial Studies. https://doi.org/10.1093/rfs/hhu003")


def signal(d):
    c = d.close[MA9]
    # k = 0 is the most recent 21-day block; each block ends where the next one starts
    blocks = [c.shift(21 * k) / c.shift(21 * (k + 1)) - 1 for k in range(12)]
    count = sum((b > 0).astype(float) for b in blocks)
    ready = sum(b.notna().astype(float) for b in blocks) == 12
    w = ((count >= 8).astype(float) - (count <= 4).astype(float)) / len(MA9)
    return on(w.where(ready, 0.0), month_end(d.close.index))
