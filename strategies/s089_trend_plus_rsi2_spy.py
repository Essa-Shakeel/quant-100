"""Trend filter and RSI(2) mean reversion blended on SPY.

Rule: daily, SPY weight = 0.5 x rule 001 SPY weight + 0.5 x rule 031 SPY weight; the rest is cash.
"""
from strategies.lib import one, strategy

NAME = "Trend + RSI(2) blend on SPY"
FAMILY = "ensemble/combos"
SOURCE = ("Faber 2007, \"A Quantitative Approach to Tactical Asset Allocation\", Journal of Wealth Management; "
          "Connors & Alvarez 2009, Short Term Trading Strategies That Work (book)")


def signal(d):
    trend = strategy(1, d)["SPY"]
    rsi2 = strategy(31, d)["SPY"]
    return one(d, "SPY", 0.5 * trend + 0.5 * rsi2)
