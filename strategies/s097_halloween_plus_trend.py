"""Halloween effect with a trend filter for the May to October return days.

Rule: daily, a return dated November to April is held at 100% SPY. A return dated May to October is held at 100% SPY
only if SPY close > SMA(200) on the decision day, otherwise 100% IEF.
"""
import pandas as pd

from strategies.lib import next_day, sma

NAME = "Halloween effect with trend filter (SPY / IEF)"
FAMILY = "ensemble/combos"
SOURCE = ("Bouman & Jacobsen 2002, \"The Halloween Indicator, 'Sell in May and Go Away': Another Puzzle\", "
          "American Economic Review. https://doi.org/10.1257/000282802762024683; Faber 2007 trend filter")
WINTER = [11, 12, 1, 2, 3, 4]


def signal(d):
    idx = d.close.index
    spy = d.close["SPY"]
    trend = (spy > sma(spy, 200)).astype(float)
    # Calendar rule: the weight decided at close t earns the return of the next trading day.
    winter = pd.Series(next_day(idx).month, index=idx).isin(WINTER)
    w = pd.DataFrame(index=idx)
    w["SPY"] = trend.where(~winter, 1.0)
    w["IEF"] = (1 - trend).where(~winter, 0.0)
    return w
