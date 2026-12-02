"""Growth/inflation quadrant allocation on a monthly rebalance.

Rule: at each month-end, growth = SPY 126-day return > 0; inflation = TIP/IEF above its 126-day SMA.
Growth and inflation: 50% DBC + 50% XLE. Growth only: 100% QQQ. Inflation only: 100% GLD.
Neither: 100% TLT. Zero weight until both indicators have history.
"""
import pandas as pd
from strategies.lib import month_end, on, ret, sma

NAME = "Growth/inflation quadrant"
FAMILY = "carry/curve/macro-proxy"
SOURCE = "Bridgewater All Weather growth/inflation quadrant framework (practitioner implementation)"


def signal(d):
    spy_ret = ret(d.close["SPY"], 126)
    ratio = d.close["TIP"] / d.close["IEF"]
    ratio_sma = sma(ratio, 126)
    growth = spy_ret > 0
    inflation = ratio > ratio_sma
    ready = spy_ret.notna() & ratio_sma.notna()

    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    both = growth & inflation
    w.loc[both, "DBC"] = 0.5
    w.loc[both, "XLE"] = 0.5
    w.loc[growth & ~inflation, "QQQ"] = 1.0
    w.loc[~growth & inflation, "GLD"] = 1.0
    w.loc[~growth & ~inflation, "TLT"] = 1.0
    w = w.mul(ready.astype(float), axis=0)
    return on(w, month_end(d.close.index))
