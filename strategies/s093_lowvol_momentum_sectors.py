"""Low-volatility sector momentum with a trend gate.

Rule: at each month-end, among SECT9 keep those with vol(126) at or below the cross-sectional median; hold the top 3
of those by ret(126) at 1/3 each, only if SPY close > SMA(200); otherwise 100% IEF.
"""
from strategies.lib import SECT9, month_end, on, ret, sma, vol

NAME = "Low-vol sector momentum with trend gate"
FAMILY = "ensemble/combos"
SOURCE = ("Blitz & van Vliet 2007, \"The Volatility Effect: Lower Risk Without Lower Return\", Journal of Portfolio "
          "Management. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=980865; Faber 2007 trend filter")


def signal(d):
    c = d.close[SECT9]
    v = vol(c, 126)
    keep = v.le(v.median(axis=1), axis=0)
    rank = ret(c, 126).where(keep).rank(axis=1, ascending=False, method="first")
    sectors = (rank <= 3).astype(float) / 3
    spy = d.close["SPY"]
    trend_on = (spy > sma(spy, 200)).astype(float)
    w = sectors.mul(trend_on, axis=0)
    w["IEF"] = 1.0 - trend_on
    return on(w, month_end(d.close.index))
