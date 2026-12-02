"""Three down closes in an uptrend, on SPY.

Rule: daily. Enter when close has fallen three days in a row and close > SMA(200); exit on the first close above the prior close; otherwise cash.
"""
from strategies.lib import one, sma, state

NAME = "Three down days in an uptrend (SPY)"
FAMILY = "mean reversion"
SOURCE = "Practitioner rule (Connors-style multiple-days-down), no paper (no URL)"


def signal(d):
    spy = d.close["SPY"]
    falling = (spy.diff() < 0).astype(float)
    three_down = falling.rolling(3).min() == 1
    return one(d, "SPY", state(three_down & (spy > sma(spy, 200)), spy > spy.shift(1)))
