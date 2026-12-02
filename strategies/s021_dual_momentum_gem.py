"""Global equities momentum: dual momentum rotation.

Rule: at each month-end, if SPY's 252-day excess return is above zero, hold 100% of whichever of SPY and EFA has the higher 252-day return; otherwise hold 100% IEF.
"""
import pandas as pd

from strategies.lib import excess, month_end, on, ret

NAME = "Dual momentum GEM (SPY, EFA, IEF)"
FAMILY = "cross-sectional momentum/rotation"
SOURCE = "Antonacci 2014, \"Dual Momentum Investing\" (book, McGraw-Hill). https://www.mheducation.com/highered/mhp/product/dual-momentum-investing-innovative-strategy-higher-returns-lower-risk.html"


def signal(d):
    ex = excess(d, d.close["SPY"], 252)
    risk_on = ex > 0
    r = ret(d.close[["SPY", "EFA"]], 252)
    spy_leads = r["SPY"] >= r["EFA"]
    w = pd.DataFrame({"SPY": (risk_on & spy_leads).astype(float),
                      "EFA": (risk_on & ~spy_leads).astype(float),
                      "IEF": (ex.notna() & ~risk_on).astype(float)}, index=d.close.index)
    return on(w, month_end(d.close.index))
