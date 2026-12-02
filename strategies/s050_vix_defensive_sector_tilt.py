"""Defensive vs cyclical sectors by VIX regime.

Rule: at each week-end, if VIX is above its 252-day rolling median, hold XLP, XLU, XLV at 1/3 each;
otherwise hold XLK, XLY, XLI at 1/3 each.
"""
import pandas as pd

from strategies.lib import on, week_end

NAME = "VIX regime defensive vs cyclical sectors"
FAMILY = "volatility/VIX regime"
SOURCE = "Classic practitioner rule (defensive vs cyclical rotation by vol regime); no primary paper, no URL"

DEFENSIVE = ["XLP", "XLU", "XLV"]
CYCLICAL = ["XLK", "XLY", "XLI"]


def signal(d):
    vix = d.vix
    med = vix.rolling(252).median()
    known = vix.notna() & med.notna()  # no history yet: cash
    high = ((vix > med) & known).astype(float)
    low = ((vix <= med) & known).astype(float)
    w = pd.DataFrame(0.0, index=d.close.index, columns=d.close.columns)
    for t in DEFENSIVE:
        w[t] = high / 3
    for t in CYCLICAL:
        w[t] = low / 3
    return on(w, week_end(d.close.index))
