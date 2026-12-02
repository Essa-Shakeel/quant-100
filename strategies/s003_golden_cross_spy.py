"""Golden cross on SPY: long while the 50-day average sits above the 200-day average.

Rule: daily, 100% SPY when SMA(50) > SMA(200), otherwise cash (T-bills).
"""
from strategies.lib import one, sma

NAME = "Golden cross (SPY)"
FAMILY = "trend (control)"
SOURCE = ("Classic practitioner rule; tested in Brock, Lakonishok, LeBaron 1992, "
          "\"Simple Technical Trading Rules and the Stochastic Properties of Stock Returns\", "
          "Journal of Finance. https://doi.org/10.1111/j.1540-6261.1992.tb04681.x")


def signal(d):
    spy = d.close["SPY"]
    return one(d, "SPY", (sma(spy, 50) > sma(spy, 200)).astype(float))
