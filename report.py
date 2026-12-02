"""Charts and markdown tables for the results folder."""
import logging

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.ticker import FuncFormatter, LogLocator, NullFormatter  # noqa: E402

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

INK, INK2, MUTED, GRID, AXIS, SURFACE = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
SERIES = ["#2a78d6", "#eb6834", "#1baf7a"]  # validated for colour-vision deficiency; lines are also direct-labelled
BENCH = "#9a9993"
plt.rcParams.update({
    "font.family": ["Segoe UI", "Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 10,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "axes.axisbelow": True,
    "grid.color": GRID, "grid.linewidth": 0.6, "xtick.major.size": 0, "ytick.major.size": 0,
})
FOOT = ("Daily data Jan 2008 to Nov 2026. Net of 5 bps per trade, no leverage, idle cash earns T-bills. "
        "Backtests are not live results and do not predict future returns.")


def _spread(ys, gap):
    """Push label positions apart so they never overlap."""
    order = np.argsort(ys)
    out = np.array(ys, float)
    for a, b in zip(order, order[1:]):
        out[b] = max(out[b], out[a] + gap)
    return out


def equity_chart(curves, series, path, title, subtitle, size=(10, 6.4)):
    fig, (ax, ax2) = plt.subplots(2, 1, figsize=size, sharex=True,
                                  gridspec_kw={"height_ratios": [3, 1], "hspace": 0.1})
    ends = []
    for col, label, short, color in series:
        eq = 10_000 * (1 + curves[col]).cumprod()
        lw = 1.0 if color == BENCH else 1.5
        z = 2 if color == BENCH else 3  # benchmark sits behind the strategies
        ax.plot(eq.index, eq, color=color, lw=lw, label=label, zorder=z)
        ax2.plot(eq.index, (eq / eq.cummax() - 1) * 100, color=color, lw=lw, zorder=z)
        ends.append((np.log10(eq.iloc[-1]), f"{short}  ${eq.iloc[-1]:,.0f}", eq.index[-1]))
    ax.set_yscale("log")
    ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1, 2, 5)))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v / 1000:,.0f}k"))
    ax.yaxis.set_minor_formatter(NullFormatter())
    lo, hi = ax.get_ylim()
    ys = _spread([e[0] for e in ends], (np.log10(hi) - np.log10(lo)) * 0.06)
    for (_, text, x), y in zip(ends, ys):
        ax.annotate(text, xy=(x, 10 ** y), xytext=(8, 0), textcoords="offset points",
                    va="center", fontsize=9, color=INK, annotation_clip=False)
    ax.legend(loc="upper left", frameon=False, fontsize=9, labelcolor=INK2)
    ax.set_ylabel("Growth of $10,000 (log scale)")
    ax2.set_ylabel("Drawdown %")
    ax2.axhline(0, color=AXIS, lw=0.8)
    fig.subplots_adjust(left=0.1, right=0.84, top=0.84, bottom=0.11)
    fig.text(0.1, 0.94, title, fontsize=15, weight="semibold", color=INK)
    fig.text(0.1, 0.895, subtitle, fontsize=10, color=INK2)
    fig.text(0.1, 0.015, FOOT, fontsize=7.5, color=MUTED, wrap=True)
    fig.savefig(path, dpi=160)
    plt.close(fig)


def scatter_chart(df, top, path):
    s = df[(df.family != "benchmark") & df.CAGR.notna()]
    b = df[df.family == "benchmark"]
    fig, ax = plt.subplots(figsize=(10, 6.4))
    ctrl = s.family.str.contains("control")
    ax.scatter(-s[~ctrl].MaxDD * 100, s[~ctrl].CAGR * 100, s=30, color="#a9a8a1", edgecolor=SURFACE, lw=0.8,
               label="Strategy")
    ax.scatter(-s[ctrl].MaxDD * 100, s[ctrl].CAGR * 100, s=30, facecolor="none", edgecolor="#898781", lw=1,
               label="Control (known-weak rule)")
    ax.scatter(-b.MaxDD * 100, b.CAGR * 100, s=60, marker="D", color=INK, edgecolor=SURFACE, lw=1, label="Benchmark")
    for _, r in b.iterrows():
        ax.annotate(r["name"], (-r.MaxDD * 100, r.CAGR * 100), xytext=(8, -3), textcoords="offset points",
                    fontsize=9, color=INK)
    for (_, r), color, dy in zip(top.iterrows(), SERIES, (10, -20, 10)):  # alternate above/below so labels never touch
        ax.scatter(-r.MaxDD * 100, r.CAGR * 100, s=90, color=color, edgecolor=SURFACE, lw=1.5, zorder=3)
        ax.annotate(f"{r.id} {r['name']}", (-r.MaxDD * 100, r.CAGR * 100), xytext=(0, dy), textcoords="offset points",
                    ha="center", fontsize=9, color=INK, weight="semibold",
                    bbox={"boxstyle": "round,pad=0.2", "fc": SURFACE, "ec": "none", "alpha": 0.85})
    ax.axhline(0, color=AXIS, lw=0.8)
    ax.set_xlabel("Worst peak-to-trough loss (%)")
    ax.set_ylabel("Compound annual return (%)")
    ax.legend(loc="upper left", frameon=False, fontsize=9, labelcolor=INK2)
    fig.subplots_adjust(left=0.08, right=0.96, top=0.84, bottom=0.14)
    fig.text(0.08, 0.94, "100 strategies, one test", fontsize=15, weight="semibold", color=INK)
    fig.text(0.08, 0.895, "Each dot is one rule. Up and to the left is better. Coloured: the final top 3.", fontsize=10, color=INK2)
    fig.text(0.08, 0.025, FOOT, fontsize=7.5, color=MUTED)
    fig.savefig(path, dpi=160)
    plt.close(fig)


def _pct(x):
    return "" if x != x else f"{x * 100:.1f}%"


def _num(x):
    return "" if x != x else f"{x:.2f}"


def table(rows, link=True):
    head = ("| # | ID | Strategy | Family | CAGR | Vol | Sharpe | Sortino | Max DD | IS Sharpe | OOS Sharpe "
            "| Sharpe, 1 day late | DSR | Turnover/yr | No lookahead |\n" + "|" + "---|" * 15)
    out = [head]
    for i, (_, r) in enumerate(rows.iterrows(), 1):
        name = f"[{r['name']}](../strategies/s{r.id}_{r.slug}.py)" if link and r.family != "benchmark" else r["name"]
        if isinstance(r.get("error"), str):
            out.append(f"| {i} | {r.id} | {name} | {r.family} | error: {r.error} |" + " |" * 10)
            continue
        out.append(f"| {i} | {r.id} | {name} | {r.family} | {_pct(r.CAGR)} | {_pct(r.Vol)} | {_num(r.Sharpe)} "
                   f"| {_num(r.Sortino)} | {_pct(r.MaxDD)} | {_num(r.IS_Sharpe)} | {_num(r.OOS_Sharpe)} "
                   f"| {_num(r.Sharpe_late)} | {_num(r.get('DSR', np.nan))} | {r.Turnover_yr:.1f} | {'yes' if r.lookahead_ok else 'NO'} |")
    return "\n".join(out)


def write(df, top, curves, d, out):
    spy = df[df.name == "SPY buy & hold"].iloc[0]
    for (_, r), color in zip(top.iterrows(), SERIES):
        stem = f"s{r.id}_{r.slug}"
        equity_chart(curves, [(stem, r["name"], "Strategy", color), ("SPY buy & hold", "SPY buy & hold", "SPY", BENCH)],
                     out / f"{stem}.png", r["name"],
                     f"CAGR {_pct(r.CAGR)} vs {_pct(spy.CAGR)}  ·  Sharpe {r.Sharpe:.2f} vs {spy.Sharpe:.2f}  ·  "
                     f"Max drawdown {_pct(r.MaxDD)} vs {_pct(spy.MaxDD)}", size=(8, 8))
    series = [(f"s{r.id}_{r.slug}", f"{r.id} {r['name']}", r.id, c) for (_, r), c in zip(top.iterrows(), SERIES)]
    equity_chart(curves, series + [("SPY buy & hold", "SPY buy & hold", "SPY", BENCH)], out / "top3_equity.png",
                 "Top 3 strategies vs SPY", "Three different ideas: daily mean reversion, volatility regime, multi-asset allocation")
    scatter_chart(df, top, out / "all_strategies.png")
    s = df[df.family != "benchmark"].sort_values("OOS_Sharpe", ascending=False, na_position="last")
    md = ["# Results", "",
          f"All {len(s)} strategies, sorted by out-of-sample Sharpe (2017-2026). Full window Jan 2008 to Nov 2026, "
          "net of 5 bps per trade, no leverage. DSR is the Deflated Sharpe Ratio for 100 trials: the probability the "
          "Sharpe is real after accounting for how many rules were tried. Values above 0.95 are significant.", "",
          "## Benchmarks", "", table(df[df.family == "benchmark"], link=False), "",
          "## All strategies", "", table(s), ""]
    (out / "RESULTS.md").write_text("\n".join(md), encoding="utf-8")
