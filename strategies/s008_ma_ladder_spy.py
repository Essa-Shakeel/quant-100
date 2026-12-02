"""Three-horizon moving-average ladder on SPY, checked weekly.

Rule: at each week-end, SPY weight = (true conditions among close > SMA(50), SMA(100), SMA(200)) / 3; the rest is cash.
"""
from strategies.lib import one, on, sma, week_end

NAME = "Moving-average ladder (SPY)"
FAMILY = "trend"
SOURCE = "Classic practitioner rule (multi-horizon moving-average ensemble)"


def signal(d):
    spy = d.close["SPY"]
    votes = sum((spy > sma(spy, n)).astype(float) for n in (50, 100, 200)) / 3
    # All three lookbacks must exist, otherwise the rule stays in cash.
    w = one(d, "SPY", votes.where(sma(spy, 200).notna(), 0.0))
    return on(w, week_end(d.close.index))
