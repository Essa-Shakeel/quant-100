"""Time-series momentum averaged over three horizons.

Rule: at each month-end, for each MA9 asset s = mean of sign(excess) at 21, 63 and 252 days; weight = s x (0.10 / vol(60)) / 9, gross capped.
"""
import numpy as np

from strategies.lib import MA9, excess, month_end, on, vol

NAME = "Time-series momentum, multi-horizon (MA9)"
FAMILY = "momentum (time-series)"
SOURCE = ("Hurst, Ooi, Pedersen 2017, \"A Century of Evidence on Trend-Following Investing\", "
          "Journal of Portfolio Management. https://doi.org/10.3905/jpm.2017.44.1.015")


def signal(d):
    c = d.close[MA9]
    s = sum(np.sign(excess(d, c, n)) for n in (21, 63, 252)) / 3
    w = s * (0.10 / vol(c, 60)) / len(MA9)
    return on(w.fillna(0.0), month_end(d.close.index))
