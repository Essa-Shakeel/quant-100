"""Long-short 200-day trend across the MA9 assets.

Rule: at each month-end, each MA9 asset gets +1/9 if close > SMA(200) and -1/9 if below; no position before SMA(200) exists.
"""
from strategies.lib import MA9, month_end, on, sma

NAME = "SMA(200) long-short (MA9)"
FAMILY = "trend"
SOURCE = "Classic practitioner rule; long-short trend as in Hurst, Ooi, Pedersen 2017"


def signal(d):
    c = d.close[MA9]
    ma = sma(c, 200)
    side = (c > ma).astype(float) - (c < ma).astype(float)
    w = side.where(ma.notna(), 0.0) / len(MA9)
    return on(w, month_end(d.close.index))
