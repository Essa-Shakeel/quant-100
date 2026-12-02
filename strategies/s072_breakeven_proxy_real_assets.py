"""Breakeven proxy: real assets when TIPS outperform nominal Treasuries, bonds otherwise.

Rule: weekly, q = TIP / IEF. If q is above its SMA(120), hold 50% GLD and 50% DBC; else 100% IEF.
Cash while SMA(120) of q is not yet available.
"""
import pandas as pd

from strategies.lib import on, sma, week_end

NAME = "TIPS/IEF breakeven proxy, real assets"
FAMILY = "carry/curve/macro-proxy"
SOURCE = "Classic practitioner rule (inflation-expectation proxy from TIPS vs nominal Treasuries); no paper verified"


def signal(d):
    q = d.close["TIP"] / d.close["IEF"]
    s = sma(q, 120)
    inflation = (q > s).astype(float)
    w = pd.DataFrame({"GLD": 0.5 * inflation, "DBC": 0.5 * inflation, "IEF": (q <= s).astype(float)},
                     index=q.index)
    return on(w, week_end(d.close.index))
