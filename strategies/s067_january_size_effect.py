"""Turn-of-year small-cap effect: long IWM, short SPY, mid-December to mid-January.

Rule: for returns dated December 15 through January 15, hold +0.5 IWM and -0.5 SPY; cash otherwise.
"""
import pandas as pd

from strategies.lib import next_day

NAME = "January size effect (IWM long, SPY short)"
FAMILY = "seasonality/calendar (control)"
SOURCE = ("Keim 1983, \"Size-Related Anomalies and Stock Return Seasonality\", Journal of Financial Economics. "
          "https://www.sciencedirect.com/science/article/pii/0304405X83900259")


def signal(d):
    nd = next_day(d.close.index)
    # the weight set at close t earns the return dated nd[t]
    win = (nd.month == 12) & (nd.day >= 15) | (nd.month == 1) & (nd.day <= 15)
    w = pd.DataFrame(0.0, index=d.close.index, columns=["IWM", "SPY"])
    w["IWM"] = 0.5 * win
    w["SPY"] = -0.5 * win
    return w
