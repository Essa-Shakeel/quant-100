"""Low-volatility sector tilt.

Rule: at each month-end, hold the three SECT9 sectors with the lowest vol(60) at 1/3 each.
"""
from strategies.lib import SECT9, bottom_n, month_end, on, vol

NAME = "Low-volatility sectors (bottom 3 of 9 by vol60)"
FAMILY = "volatility/VIX regime"
SOURCE = ("Ang, Hodrick, Xing, Zhang 2006, \"The Cross-Section of Volatility and Expected Returns\", "
          "Journal of Finance. https://doi.org/10.1111/j.1540-6261.2006.00836.x; "
          "Baker, Bradley, Wurgler 2011, \"Benchmarks as Limits to Arbitrage\", Financial Analysts Journal (no URL)")


def signal(d):
    v = vol(d.close[SECT9], 60)
    return on(bottom_n(v, 3), month_end(d.close.index))
