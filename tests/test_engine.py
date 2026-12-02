"""Hand-worked checks for the engine. Run: python -m pytest tests  (or python tests/test_engine.py)"""
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import engine as E  # noqa: E402


def make(prices, rf=0.0, start="2015-06-01"):
    idx = pd.bdate_range(start, periods=len(next(iter(prices.values()))))
    close = pd.DataFrame(prices, index=idx)
    return SimpleNamespace(close=close, open=close, high=close, low=close, volume=close * 0 + 1e6,
                           vix=pd.Series(20.0, index=idx), rf=pd.Series(rf, index=idx))


def test_next_day_execution_and_cost():
    d = make({"SPY": [100, 110, 99, 99, 108.9]})
    port, turnover, _ = E.backtest(pd.DataFrame({"SPY": 1.0}, index=d.close.index), d)
    # day 0: buy at close, pay 5 bps; then earn +10%, -10%, 0%, +10%
    assert np.allclose(port.values, [-0.0005, 0.10, -0.10, 0.0, 0.10])
    assert turnover.sum() == 1.0


def test_gross_capped_at_one():
    d = make({"SPY": [100, 101, 102], "TLT": [100, 100, 100]})
    w = E.weights(pd.DataFrame({"SPY": 1.0, "TLT": 1.0}, index=d.close.index), d)
    assert np.allclose(w.values, 0.5)


def test_cash_earns_rf_and_monthly_rows_ffill():
    d = make({"SPY": [100, 120, 90, 100]}, rf=0.001)
    port, _, _ = E.backtest(pd.DataFrame({"SPY": [0.0]}, index=d.close.index[:1]), d)
    assert np.allclose(port.values[1:], 0.001)  # flat all period: only T-bill accrual


def test_lookahead_detected():
    d = make({"SPY": list(100 + np.arange(45) % 7)})
    peek = lambda d: pd.DataFrame({"SPY": (d.close.SPY.shift(-1) > d.close.SPY).astype(float)})
    honest = lambda d: pd.DataFrame({"SPY": (d.close.SPY > d.close.SPY.shift(1)).astype(float)})
    assert not E.lookahead_ok(peek, d)
    assert E.lookahead_ok(honest, d)


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("engine tests ok")
