"""Accelerating dual momentum on SPY and EFA, with a TLT fallback.

Rule: at each month-end, score SPY and EFA by ret(21) + ret(63) + ret(126). Hold 100% of the higher scorer if its score is above 0, otherwise 100% TLT.
"""
import pandas as pd

from strategies.lib import month_end, on, ret

NAME = "Accelerating dual momentum (SPY/EFA, TLT fallback)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = ("Accelerating Dual Momentum, EngineeredPortfolio.com (public practitioner source); EFA substituted "
          "for intl small caps. https://engineeredportfolio.com/2018/05/02/accelerating-dual-momentum-investing/")


def signal(d):
    c = d.close
    pair = ["SPY", "EFA"]
    score = ret(c[pair], 21) + ret(c[pair], 63) + ret(c[pair], 126)
    ready = score.notna().all(axis=1)
    holds_risk = ready & (score.max(axis=1) > 0)
    spy_leads = score["SPY"] >= score["EFA"]

    w = pd.DataFrame(0.0, index=c.index, columns=c.columns)
    w["SPY"] = (holds_risk & spy_leads).astype(float)
    w["EFA"] = (holds_risk & ~spy_leads).astype(float)
    # Warmup (no score yet) stays in cash, per the unavailable-indicator rule.
    w["TLT"] = (ready & ~holds_risk).astype(float)
    return on(w, month_end(c.index))
