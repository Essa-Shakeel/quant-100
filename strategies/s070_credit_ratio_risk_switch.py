"""Credit ratio risk switch: high-yield vs Treasuries trend as a risk gauge.

Rule: weekly, q = HYG / IEF. Hold 100% SPY if q is above its SMA(120), else 100% IEF.
Cash while SMA(120) of q is not yet available.
"""
import pandas as pd

from strategies.lib import on, sma, week_end

NAME = "HYG/IEF credit ratio risk switch"
FAMILY = "carry/curve/macro-proxy"
SOURCE = ("Classic practitioner rule; rationale in Gilchrist & Zakrajsek 2012, \"Credit Spreads and Business "
          "Cycle Fluctuations\", American Economic Review. https://www.aeaweb.org/articles?id=10.1257/aer.102.4.1692")


def signal(d):
    q = d.close["HYG"] / d.close["IEF"]
    s = sma(q, 120)
    # NaN comparisons are False, so both legs stay flat during warmup
    w = pd.DataFrame({"SPY": (q > s).astype(float), "IEF": (q <= s).astype(float)}, index=q.index)
    return on(w, week_end(d.close.index))
