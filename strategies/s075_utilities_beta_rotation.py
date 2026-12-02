"""Utilities beta rotation: hold utilities when they out-run the market over 20 days.

Rule: weekly, if XLU ret(20) > SPY ret(20) hold 100% XLU for the next week, else 100% SPY.
Cash until both 20-day returns exist.
"""
import pandas as pd

from strategies.lib import on, ret, week_end

NAME = "Utilities beta rotation (XLU vs SPY, 20-day)"
FAMILY = "carry/curve/macro-proxy"
SOURCE = ("Bilello & Gayed 2014, \"An Intermarket Approach to Beta Rotation: The Strategy, Signal and Power of "
          "Utilities\" (Dow Award paper). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2417974")


def signal(d):
    c = d.close
    xlu_leads = (ret(c["XLU"], 20) > ret(c["SPY"], 20)).astype(float)
    w = pd.DataFrame({"XLU": xlu_leads, "SPY": (ret(c["XLU"], 20) <= ret(c["SPY"], 20)).astype(float)},
                     index=c.index)
    return on(w, week_end(c.index))
