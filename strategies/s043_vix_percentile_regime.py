"""VIX percentile regime allocation between SPY and IEF.

Rule: weekly. p = percentile rank of VIX within its last 252 values (today included). p < 0.5: 100% SPY; 0.5 <= p < 0.8: 50% SPY + 50% IEF; p >= 0.8: 100% IEF.
"""
import numpy as np
import pandas as pd

from strategies.lib import on, week_end

NAME = "VIX percentile regime (SPY/IEF)"
FAMILY = "volatility/VIX regime"
SOURCE = "Classic practitioner rule (VIX regime allocation), no paper (no URL)"


def signal(d):
    p = d.vix.rolling(252).rank(pct=True).values
    low = p < 0.5
    mid = (p >= 0.5) & (p < 0.8)
    high = p >= 0.8
    spy = np.select([low, mid], [1.0, 0.5], default=0.0)
    ief = np.select([mid, high], [0.5, 1.0], default=0.0)
    w = pd.DataFrame({"SPY": spy, "IEF": ief}, index=d.close.index)
    return on(w, week_end(d.close.index))
