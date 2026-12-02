"""SPY sized by implied volatility, with the rest in cash.

Rule: SPY weight = min(1, 15 / VIX), where VIX is in percent points. The position only changes when the
weight moves more than 0.10 from the held weight; the remainder is cash.
"""
import numpy as np
import pandas as pd

NAME = "VIX-sized SPY (target 15 vol, 0.10 band)"
FAMILY = "volatility/VIX regime"
SOURCE = ("Classic practitioner rule (implied-vol sizing; contrast with realized-vol sizing in Moreira & Muir 2017, "
          "Journal of Finance); no URL")


def hold_band(target, band):
    """Keep the held value until the target moves more than `band`; flat while the target is unknown."""
    out, cur = [], np.nan
    for x in target:
        if np.isnan(x):
            cur = np.nan
            out.append(0.0)
            continue
        if np.isnan(cur) or abs(x - cur) > band:
            cur = x
        out.append(cur)
    return np.array(out)


def signal(d):
    target = (15 / d.vix).clip(upper=1.0)
    return pd.DataFrame({"SPY": hold_band(target.values, 0.10)}, index=d.close.index)
