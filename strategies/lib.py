"""Shared helpers for strategy files. Definitions follow the conventions in SPEC.md."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import engine as E  # noqa: E402

EQ6 = ["SPY", "QQQ", "IWM", "DIA", "EFA", "EEM"]
BOND6 = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP"]
SECT9 = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "XLU"]
EQ15 = EQ6 + SECT9
MA9 = ["SPY", "EFA", "EEM", "TLT", "IEF", "LQD", "GLD", "DBC", "VNQ"]
ALL24 = EQ6 + BOND6 + ["GLD", "DBC", "VNQ"] + SECT9


# --- price features (work on a Series or a DataFrame of closes) ---
def ret(c, n):
    return c / c.shift(n) - 1


def sma(c, n):
    return c.rolling(n).mean()


def ema(c, n):
    return c.ewm(span=n, adjust=False, min_periods=n).mean()


def vol(c, n):
    return c.pct_change(fill_method=None).rolling(n).std() * np.sqrt(252)


def mom12_1(c):
    return c.shift(21) / c.shift(252) - 1


def bill(d, n):
    """Compounded T-bill return over the last n days (Series)."""
    return np.exp(np.log1p(d.rf).rolling(n).sum()) - 1


def excess(d, c, n):
    r = ret(c, n)
    return r.sub(bill(d, n), axis=0) if isinstance(r, pd.DataFrame) else r - bill(d, n)


def rsi(c, n):
    ch = c.diff()
    up = ch.clip(lower=0).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    dn = (-ch.clip(upper=0)).ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    return 100 - 100 / (1 + up / dn)


def atr(d, n, cols=None):
    h, l, c = (x if cols is None else x[cols] for x in (d.high, d.low, d.close))
    pc = c.shift(1)
    tr = np.maximum(h - l, np.maximum((h - pc).abs(), (l - pc).abs()))
    return tr.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()


# --- calendar (dates only, never future prices) ---
def next_day(idx):
    """Next trading date for each date; the last one is approximated by the next business day."""
    return pd.DatetimeIndex(list(idx[1:]) + [idx[-1] + pd.offsets.BDay(1)])


def month_end(idx):
    return pd.Series(next_day(idx).month != idx.month, index=idx)


def week_end(idx):
    return pd.Series(next_day(idx).to_period("W") != idx.to_period("W"), index=idx)


def on(w, mask):
    """Keep only rebalance rows; the engine holds them until the next rebalance."""
    return w[mask.reindex(w.index).fillna(False).values]


# --- portfolio construction ---
def state(entry, exit):
    """1 from the first entry until the first exit (exit wins on the same day), else 0."""
    s = (entry.astype(float) * np.nan).mask(entry.fillna(False).astype(bool), 1.0)
    s = s.mask(exit.fillna(False).astype(bool), 0.0)
    return s.ffill().fillna(0.0)


def top_n(score, n, gross=1.0):
    """Equal weight on the n highest scores among eligible (non-NaN) columns."""
    r = score.rank(axis=1, ascending=False, method="first")
    w = (r <= n).astype(float)
    return w.div(w.sum(axis=1).replace(0, np.nan), axis=0).fillna(0.0) * gross


def bottom_n(score, n, gross=1.0):
    return top_n(-score, n, gross)


def one(d, col, x):
    """Weight frame holding series x in a single ticker."""
    return pd.DataFrame({col: x}, index=d.close.index)


def strategy(sid, d):
    """Clean daily weights of another strategy in this folder, by id (e.g. 1 or '001')."""
    p = next(Path(__file__).parent.glob(f"s{int(sid):03d}_*.py"))
    spec = importlib.util.spec_from_file_location(p.stem, p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return E.weights(m.signal(d), d)


def base_returns(w, d):
    """Daily gross-of-cost returns of weights w (lagged one day), for vol scaling."""
    held = E.weights(w, d).shift(1).fillna(0.0)
    return (held * d.close.pct_change(fill_method=None).fillna(0.0)).sum(axis=1)
