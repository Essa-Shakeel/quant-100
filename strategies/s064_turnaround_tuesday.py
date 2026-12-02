"""Turnaround Tuesday on SPY.

Rule: if the first trading day of the week closes below the prior trading day's close, hold 100% SPY for the
next day's return only; cash otherwise.
"""
import pandas as pd

from strategies.lib import one

NAME = "Turnaround Tuesday (SPY)"
FAMILY = "seasonality/calendar"
SOURCE = "Classic practitioner rule (Turnaround Tuesday)"


def signal(d):
    spy = d.close["SPY"]
    week = pd.Series(d.close.index.to_period("W"), index=d.close.index)
    first_of_week = week != week.shift(1)
    down_day = spy < spy.shift(1)
    return one(d, "SPY", (first_of_week & down_day).astype(float))
