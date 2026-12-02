"""Gold vs real yields: hold gold while TIPS trend up (real yields falling).

Rule: weekly, 100% GLD when TIP close > SMA(200) of TIP (real yields falling), else cash.
"""
from strategies.lib import one, on, sma, week_end

NAME = "Gold when TIPS trend up (real-yield proxy)"
FAMILY = "carry/curve/macro-proxy"
SOURCE = ("Classic practitioner rule; gold vs real yields discussed in Erb & Harvey 2013, "
          "\"The Golden Dilemma\", Financial Analysts Journal. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2078535")


def signal(d):
    t = d.close["TIP"]
    w = one(d, "GLD", (t > sma(t, 200)).astype(float))
    return on(w, week_end(d.close.index))
