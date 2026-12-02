"""Quant 100 backtest engine.

Real Yahoo Finance daily data, next-day execution, 5 bps costs, no leverage,
cash earns the 13-week T-bill rate, and honest statistics (in/out-of-sample
split, t-stat, Probabilistic and Deflated Sharpe Ratio, lookahead check).
"""
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, skew

TICKERS = ("SPY QQQ IWM DIA EFA EEM TLT IEF SHY LQD HYG TIP GLD DBC VNQ "
           "XLK XLF XLE XLV XLY XLP XLI XLB XLU").split()
START, EVAL_START, OOS_START, END = "2004-01-01", "2008-01-01", "2017-01-01", "2026-12-01"
COST = 0.0005  # 5 bps per unit of turnover (one-way), liquid ETFs
CACHE = Path(__file__).parent / "data" / "prices.csv"  # local cache, gitignored (Yahoo data is not redistributed)


def load(cache=CACHE):
    """Download (once) and return d.close/open/high/low/volume (DataFrames), d.vix, d.rf (daily T-bill return)."""
    if cache.exists():
        raw = pd.read_csv(cache, header=[0, 1], index_col=0, parse_dates=True)
    else:
        import yfinance as yf
        raw = yf.download(TICKERS + ["^VIX", "^IRX"], start=START, end=END, auto_adjust=True, progress=False)
        cache.parent.mkdir(exist_ok=True)
        raw.to_csv(cache)
    days = raw["Close"]["SPY"].dropna().index  # NYSE trading days
    f = lambda k: raw[k][TICKERS].reindex(days)
    idx = raw["Close"][["^VIX", "^IRX"]].reindex(days).ffill()
    return SimpleNamespace(close=f("Close"), open=f("Open"), high=f("High"), low=f("Low"),
                           volume=f("Volume"), vix=idx["^VIX"], rf=(idx["^IRX"] / 100 / 252).fillna(0.0))


def weights(sig, d):
    """Clean a strategy's output: align, forward-fill rebalance rows, drop pre-inception tickers, cap gross at 1."""
    if isinstance(sig, pd.Series):
        raise TypeError("signal() must return a DataFrame of weights (dates x tickers)")
    w = sig.reindex(columns=d.close.columns).reindex(d.close.index, method="ffill").fillna(0.0)
    w = w.where(d.close.notna(), 0.0)
    return w.div(w.abs().sum(axis=1).clip(lower=1.0), axis=0)


def backtest(sig, d, delay=0):
    """Weights decided at close t earn the close t -> t+1 return (delay=1: one day later). Returns (returns, turnover, gross)."""
    w = weights(sig, d).shift(delay).fillna(0.0)
    held = w.shift(1).fillna(0.0)
    ret = d.close.pct_change(fill_method=None).fillna(0.0)
    turnover = (w - w.shift(1, fill_value=0.0)).abs().sum(axis=1)
    cash = (1 - held.abs().sum(axis=1)).clip(lower=0)
    # shortcut: weights are held constant between signal changes (no drift), drift rebalancing costs not charged
    port = (held * ret).sum(axis=1) + cash * d.rf.shift(1).fillna(0.0) - COST * turnover
    return port, turnover, held.abs().sum(axis=1)


def sharpe(ex):
    s = ex.std()
    return float(ex.mean() / s * np.sqrt(252)) if s > 0 else 0.0


def stats(port, turnover, gross, d):
    """Headline stats over the evaluation window."""
    r = port[EVAL_START:]
    ex = r - d.rf.shift(1).fillna(0.0)[EVAL_START:]
    eq = (1 + r).cumprod()
    yrs = len(r) / 252
    sr = sharpe(ex)
    sr_d = sr / np.sqrt(252)
    sk, ku = float(skew(ex)), float(kurtosis(ex, fisher=False))
    mdd = float((eq / eq.cummax() - 1).min())
    cagr = float(eq.iloc[-1] ** (1 / yrs) - 1)
    down = np.sqrt((ex.clip(upper=0) ** 2).mean()) * np.sqrt(252)
    return {
        "CAGR": cagr, "Vol": float(r.std() * np.sqrt(252)), "Sharpe": sr,
        "Sortino": float(ex.mean() * 252 / down) if down > 0 else 0.0,
        "MaxDD": mdd, "Calmar": cagr / -mdd if mdd < 0 else 0.0,
        "IS_Sharpe": sharpe(ex[:OOS_START][:-1]), "OOS_Sharpe": sharpe(ex[OOS_START:]),
        "t_stat": sr_d * np.sqrt(len(ex)),
        "PSR": psr(sr_d, 0.0, len(ex), sk, ku),
        "Exposure": float(gross[EVAL_START:].mean()), "Turnover_yr": float(turnover[EVAL_START:].sum() / yrs),
        "Final_x": float(eq.iloc[-1]), "_sr_d": sr_d, "_skew": sk, "_kurt": ku, "_n": len(ex),
    }


def psr(sr_d, sr0_d, n, sk, ku):
    """Probabilistic Sharpe Ratio (Bailey & Lopez de Prado 2012), daily-unit Sharpe."""
    den = np.sqrt(max(1 - sk * sr_d + (ku - 1) / 4 * sr_d ** 2, 1e-12))
    return float(norm.cdf((sr_d - sr0_d) * np.sqrt(n - 1) / den))


def dsr_threshold(sr_ds, n_trials):
    """Expected max Sharpe of n_trials skill-less strategies (Bailey & Lopez de Prado 2014), daily units."""
    g = 0.5772156649
    v = float(np.var(sr_ds, ddof=1))
    return np.sqrt(v) * ((1 - g) * norm.ppf(1 - 1 / n_trials) + g * norm.ppf(1 - 1 / (n_trials * np.e)))


def lookahead_ok(signal, d, cut="2015-06-30"):
    """Signal up to `cut` must not change when future data is removed."""
    trunc = SimpleNamespace(**{k: v[:cut] for k, v in vars(d).items()})
    a = weights(signal(d), d)[:cut]
    b = weights(signal(trunc), trunc)[:cut]
    return bool(np.allclose(a.values, b.reindex_like(a).values, atol=1e-9))
