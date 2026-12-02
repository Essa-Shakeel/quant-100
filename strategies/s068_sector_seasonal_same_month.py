"""Sector seasonality: buy the sectors that did best in the same calendar month in past years.

Rule: at each month-end, for the coming calendar month M, score each SECT9 sector by its mean return in
month M over the prior 3 to 10 years available (at least 3 needed). Hold the top 3 at 1/3 each for month M.
"""
import numpy as np
import pandas as pd

from strategies.lib import SECT9, month_end, next_day, on, top_n

NAME = "Sector seasonality, same calendar month"
FAMILY = "seasonality/calendar"
SOURCE = ("Heston & Sadka 2008, \"Seasonality in the Cross-Section of Stock Returns\", "
          "Journal of Financial Economics (adapted to sectors). "
          "https://www.sciencedirect.com/science/article/pii/S0304405X0700195X")


def signal(d):
    c = d.close[SECT9]
    # monthly returns keyed by (year, month); a month only appears once it has closed
    mr = c.groupby([c.index.year, c.index.month]).last().pct_change(fill_method=None)
    yrs = mr.index.get_level_values(0)
    mos = mr.index.get_level_values(1)
    nds = next_day(c.index)
    w = pd.DataFrame(0.0, index=c.index, columns=SECT9)
    for i in np.flatnonzero(month_end(c.index).values):
        nxt = nds[i]
        past = mr[(mos == nxt.month) & (yrs < nxt.year)].tail(10)
        score = past.mean().where(past.count() >= 3)
        w.iloc[i] = top_n(score.to_frame().T, 3).iloc[0].values
    return on(w, month_end(c.index))
