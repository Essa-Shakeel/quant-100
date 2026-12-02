"""Backtest every strategy in strategies/ and write results/.

    python run.py                 # all strategies, tables and charts
    python run.py --ids 1-11      # a subset, printed only (for development)
"""
import argparse
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import engine as E

ROOT = Path(__file__).parent
OUT = ROOT / "results"
# Final picks after review (see README "How the top 3 were chosen"): 098 was dropped as a near-copy of 033
# (daily return correlation 0.91) and its slot went to the candidate with the highest Deflated Sharpe.
FINAL_TOP3 = ["033", "050", "059"]


def strategies(lo=1, hi=999):
    for p in sorted((ROOT / "strategies").glob("s[0-9][0-9][0-9]_*.py")):
        if lo <= int(p.stem[1:4]) <= hi:
            spec = importlib.util.spec_from_file_location(p.stem, p)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            yield p.stem, m


def late_sharpe(sig, d):
    """Sharpe if every trade happens one day late: a simple test of how fragile the timing is."""
    r = E.backtest(sig, d, delay=1)[0][E.EVAL_START:]
    return E.sharpe(r - d.rf.shift(1).fillna(0.0)[E.EVAL_START:])


def evaluate(lo, hi, d):
    rows, curves = [], {}
    bench = {"SPY buy & hold": {"SPY": 1.0}, "60/40 SPY/IEF": {"SPY": 0.6, "IEF": 0.4}}
    for name, w in bench.items():
        sig = pd.DataFrame(w, index=d.close.index)
        r, t, g = E.backtest(sig, d)
        rows.append({"id": "-", "name": name, "family": "benchmark", "lookahead_ok": True, **E.stats(r, t, g, d),
                     "Sharpe_late": late_sharpe(sig, d)})
        curves[name] = r
    for stem, m in strategies(lo, hi):
        row = {"id": stem[1:4], "slug": stem[5:], "name": getattr(m, "NAME", stem),
               "family": getattr(m, "FAMILY", ""), "source": getattr(m, "SOURCE", "")}
        try:
            sig = m.signal(d)
            r, t, g = E.backtest(sig, d)
            row.update(E.stats(r, t, g, d))
            row["Sharpe_late"] = late_sharpe(sig, d)
            row["lookahead_ok"] = E.lookahead_ok(m.signal, d)
            curves[stem] = r
        except Exception as ex:  # a broken strategy must not stop the other 99
            row["error"] = f"{type(ex).__name__}: {ex}"
        rows.append(row)
        print(f"{stem:38s} " + (row.get("error") or
              f"CAGR {row['CAGR']:6.1%}  Sharpe {row['Sharpe']:5.2f}  MaxDD {row['MaxDD']:6.1%}  "
              f"IS {row['IS_Sharpe']:5.2f}  OOS {row['OOS_Sharpe']:5.2f}  lookahead_ok={row['lookahead_ok']}"))
    return pd.DataFrame(rows), pd.DataFrame(curves)


def rank(df):
    """SPEC.md ranking rule: robust candidates, ranked by out-of-sample Sharpe, 3 distinct families."""
    s = df[df.family != "benchmark"].copy()
    ok = s.get("error", pd.Series(np.nan, index=s.index)).isna() & s.lookahead_ok.eq(True)
    sr_ds = s.loc[ok, "_sr_d"].astype(float)
    sr0 = E.dsr_threshold(sr_ds.values, n_trials=len(s))
    s["DSR"] = [E.psr(r._sr_d, sr0, r._n, r._skew, r._kurt) if k else np.nan for (_, r), k in zip(s.iterrows(), ok)]
    spy_dd = df.loc[df.name == "SPY buy & hold", "MaxDD"].iloc[0]
    s["family_base"] = s.family.str.replace(r"\s*\(control\)", "", regex=True)
    cand = s[ok & ~s.family.str.contains("control") & (s.IS_Sharpe > 0)
             & (s.OOS_Sharpe >= 0.5 * s.IS_Sharpe) & (s.MaxDD > spy_dd)]
    cand = cand.sort_values(["OOS_Sharpe", "DSR", "MaxDD"], ascending=[False, False, False])
    s["rule_top3"] = s.index.isin(cand.drop_duplicates("family_base").head(3).index)
    s["top3"] = s.id.isin(FINAL_TOP3)
    top = s.set_index("id").loc[FINAL_TOP3].reset_index()
    s["candidate"] = s.index.isin(cand.index)
    return pd.concat([df[df.family == "benchmark"], s]), top


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", default="1-999")
    a = ap.parse_args().ids.split("-")
    lo, hi = int(a[0]), int(a[-1])
    d = E.load()
    df, curves = evaluate(lo, hi, d)
    if (lo, hi) != (1, 999):
        return
    df, top = rank(df)
    OUT.mkdir(exist_ok=True)
    df.drop(columns=[c for c in df if c.startswith("_")]).to_csv(OUT / "results.csv", index=False, float_format="%.4f")
    import report
    report.write(df, top, curves[E.EVAL_START:], d, OUT)
    print("\nRule top 3:", ", ".join(df[df.get("rule_top3", False) == True].id))  # noqa: E712
    print("Final top 3:", ", ".join(top.id + " " + top.name))


if __name__ == "__main__":
    sys.exit(main())
