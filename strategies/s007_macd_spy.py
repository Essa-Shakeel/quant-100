"""MACD(12, 26, 9) timing on SPY.

Rule: daily, MACD = EMA(12) - EMA(26) and signal = EMA(9) of MACD; 100% SPY when MACD > signal, otherwise cash.
"""
from strategies.lib import ema, one

NAME = "MACD 12/26/9 (SPY)"
FAMILY = "trend (control)"
SOURCE = "Appel, MACD (classic practitioner indicator)"


def signal(d):
    spy = d.close["SPY"]
    macd = ema(spy, 12) - ema(spy, 26)
    return one(d, "SPY", (macd > ema(macd, 9)).astype(float))
