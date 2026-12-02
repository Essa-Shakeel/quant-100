"""Union of three short-horizon SPY signals.

Rule: daily, hold 100% SPY if rule 031, 033 or 061 holds SPY today; otherwise cash.
"""
from strategies.lib import one, strategy

NAME = "Short-term trio union (SPY)"
FAMILY = "ensemble/combos"
SOURCE = ("Connors & Alvarez 2009, Short Term Trading Strategies That Work (book); "
          "Lakonishok & Smidt 1988, \"Are Seasonal Anomalies Real?\", Review of Financial Studies")


def signal(d):
    in_spy = (strategy(31, d)["SPY"] != 0) | (strategy(33, d)["SPY"] != 0) | (strategy(61, d)["SPY"] != 0)
    return one(d, "SPY", in_spy.astype(float))
