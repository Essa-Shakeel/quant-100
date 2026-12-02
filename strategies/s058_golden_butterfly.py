"""Golden Butterfly: five equal sleeves, rebalanced monthly.

Rule: at each month-end, 20% each in SPY, IWM, TLT, SHY and GLD.
"""
import pandas as pd

from strategies.lib import month_end, on

NAME = "Golden Butterfly"
FAMILY = "risk parity/allocation"
SOURCE = "Tyler, Golden Butterfly portfolio, PortfolioCharts.com (no URL verified)"

HOLDINGS = ["SPY", "IWM", "TLT", "SHY", "GLD"]


def signal(d):
    w = pd.DataFrame(0.2, index=d.close.index, columns=HOLDINGS)
    return on(w, month_end(d.close.index))
