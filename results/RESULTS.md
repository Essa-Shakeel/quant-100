# Results

All 100 strategies, sorted by out-of-sample Sharpe (2017-2026). Full window Jan 2008 to Nov 2026, net of 5 bps per trade, no leverage. DSR is the Deflated Sharpe Ratio for 100 trials: the probability the Sharpe is real after accounting for how many rules were tried. Values above 0.95 are significant.

## Benchmarks

| # | ID | Strategy | Family | CAGR | Vol | Sharpe | Sortino | Max DD | IS Sharpe | OOS Sharpe | Sharpe, 1 day late | DSR | Turnover/yr | No lookahead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | - | SPY buy & hold | benchmark | 10.9% | 19.8% | 0.55 | 0.78 | -51.9% | 0.42 | 0.70 | 0.55 |  | 0.0 | yes |
| 2 | - | 60/40 SPY/IEF | benchmark | 8.2% | 11.4% | 0.63 | 0.90 | -30.8% | 0.61 | 0.65 | 0.63 |  | 0.0 | yes |

## All strategies

| # | ID | Strategy | Family | CAGR | Vol | Sharpe | Sortino | Max DD | IS Sharpe | OOS Sharpe | Sharpe, 1 day late | DSR | Turnover/yr | No lookahead |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 098 | [Short-term trio union (SPY)](../strategies/s098_short_term_trio_spy.py) | ensemble/combos | 12.4% | 15.6% | 0.73 | 1.12 | -28.7% | 0.69 | 0.79 | 0.42 | 0.67 | 57.1 | yes |
| 2 | 085 | [NR7 trend filter (SPY)](../strategies/s085_nr7_trend_spy.py) | breakout/channel | 3.3% | 7.0% | 0.29 | 0.39 | -25.0% | -0.21 | 0.78 | 0.27 | 0.07 | 25.3 | yes |
| 3 | 033 | [IBS mean reversion (SPY)](../strategies/s033_ibs_spy.py) | mean reversion | 11.7% | 14.1% | 0.76 | 1.21 | -26.1% | 0.77 | 0.75 | 0.44 | 0.70 | 56.3 | yes |
| 4 | 050 | [VIX regime defensive vs cyclical sectors](../strategies/s050_vix_defensive_sector_tilt.py) | volatility/VIX regime | 11.7% | 16.9% | 0.66 | 0.93 | -39.1% | 0.56 | 0.75 | 0.63 | 0.53 | 18.0 | yes |
| 5 | 042 | [VIX vs realized vol timing (SPY)](../strategies/s042_vrp_timing_spy.py) | volatility/VIX regime | 11.7% | 16.4% | 0.67 | 0.97 | -40.4% | 0.61 | 0.74 | 0.57 | 0.56 | 12.8 | yes |
| 6 | 087 | [Prior-week range breakout (QQQ)](../strategies/s087_weekly_range_breakout_qqq.py) | breakout/channel | 6.8% | 13.9% | 0.44 | 0.61 | -28.2% | 0.10 | 0.74 | 0.43 | 0.20 | 16.7 | yes |
| 7 | 040 | [Long-term sector reversal, 3 lowest (control)](../strategies/s040_long_term_reversal_sect.py) | mean reversion (control) | 11.2% | 21.3% | 0.54 | 0.76 | -53.9% | 0.38 | 0.73 | 0.54 | 0.34 | 3.7 | yes |
| 8 | 022 | [Sector relative strength top 3 (SECT9)](../strategies/s022_sector_rs_top3.py) | cross-sectional momentum/rotation | 9.7% | 18.5% | 0.52 | 0.72 | -45.5% | 0.31 | 0.72 | 0.50 | 0.30 | 7.2 | yes |
| 9 | 041 | [Volatility-managed SPY (12% target)](../strategies/s041_vol_managed_spy.py) | volatility/VIX regime | 9.5% | 12.7% | 0.67 | 0.93 | -24.1% | 0.62 | 0.72 | 0.65 | 0.55 | 1.6 | yes |
| 10 | 043 | [VIX percentile regime (SPY/IEF)](../strategies/s043_vix_percentile_regime.py) | volatility/VIX regime | 8.0% | 11.0% | 0.62 | 0.88 | -26.9% | 0.55 | 0.71 | 0.61 | 0.48 | 15.1 | yes |
| 11 | 044 | [Downside volatility-managed SPY (8% target)](../strategies/s044_downside_vol_managed_spy.py) | volatility/VIX regime | 9.0% | 12.1% | 0.65 | 0.90 | -23.4% | 0.60 | 0.71 | 0.62 | 0.53 | 2.1 | yes |
| 12 | 059 | [Adaptive asset allocation](../strategies/s059_adaptive_asset_alloc.py) | risk parity/allocation | 10.4% | 9.5% | 0.94 | 1.33 | -18.0% | 1.23 | 0.70 | 0.91 | 0.90 | 10.9 | yes |
| 13 | 049 | [VIX-sized SPY (target 15 vol, 0.10 band)](../strategies/s049_vix_implied_vol_target.py) | volatility/VIX regime | 8.2% | 11.5% | 0.62 | 0.84 | -26.2% | 0.54 | 0.69 | 0.62 | 0.46 | 3.5 | yes |
| 14 | 008 | [Moving-average ladder (SPY)](../strategies/s008_ma_ladder_spy.py) | trend | 7.8% | 10.8% | 0.62 | 0.84 | -18.0% | 0.55 | 0.69 | 0.65 | 0.47 | 5.0 | yes |
| 15 | 099 | [GTAA aggressive, top 3 (13 assets)](../strategies/s099_gtaa_aggressive_top3.py) | ensemble/combos | 9.5% | 13.9% | 0.62 | 0.86 | -18.1% | 0.58 | 0.66 | 0.56 | 0.47 | 6.7 | yes |
| 16 | 005 | [200-day band (SPY)](../strategies/s005_siegel_200d_band.py) | trend | 8.6% | 11.7% | 0.64 | 0.88 | -21.3% | 0.64 | 0.65 | 0.67 | 0.51 | 3.0 | yes |
| 17 | 071 | [T-bill rate easing filter (SPY)](../strategies/s071_tbill_easing_spy.py) | carry/curve/macro-proxy | 8.1% | 16.3% | 0.47 | 0.67 | -46.9% | 0.33 | 0.65 | 0.48 | 0.23 | 2.3 | yes |
| 18 | 051 | [60/40 SPY / IEF](../strategies/s051_sixty_forty.py) | risk parity/allocation (control) | 8.2% | 11.4% | 0.63 | 0.90 | -30.8% | 0.61 | 0.65 | 0.63 | 0.49 | 0.0 | yes |
| 19 | 023 | [Sector 12-1 momentum long-short (SECT9)](../strategies/s023_sector_mom_12_1_ls.py) | cross-sectional momentum/rotation | 10.4% | 19.4% | 0.53 | 0.74 | -51.6% | 0.43 | 0.65 | 0.54 | 0.32 | 4.3 | yes |
| 20 | 097 | [Halloween effect with trend filter (SPY / IEF)](../strategies/s097_halloween_plus_trend.py) | ensemble/combos | 10.1% | 17.1% | 0.56 | 0.79 | -35.0% | 0.48 | 0.64 | 0.51 | 0.38 | 4.7 | yes |
| 21 | 057 | [Equal weight all 24 ETFs](../strategies/s057_equal_weight_all24.py) | risk parity/allocation (control) | 8.3% | 13.8% | 0.54 | 0.76 | -39.9% | 0.47 | 0.63 | 0.54 | 0.34 | 0.0 | yes |
| 22 | 053 | [Permanent Portfolio (25 each)](../strategies/s053_permanent_portfolio.py) | risk parity/allocation | 6.5% | 7.7% | 0.68 | 0.97 | -18.5% | 0.74 | 0.63 | 0.68 | 0.57 | 0.0 | yes |
| 23 | 025 | [Accelerating dual momentum (SPY/EFA, TLT fallback)](../strategies/s025_accel_dual_momentum.py) | cross-sectional momentum/rotation | 11.9% | 16.3% | 0.68 | 0.97 | -37.5% | 0.75 | 0.63 | 0.68 | 0.58 | 6.6 | yes |
| 24 | 048 | [Vol-targeted 60/40 (8% target, 0.10 band)](../strategies/s048_vol_target_60_40.py) | volatility/VIX regime | 6.6% | 7.8% | 0.68 | 0.95 | -16.9% | 0.76 | 0.62 | 0.70 | 0.57 | 0.6 | yes |
| 25 | 028 | [Sharpe-style momentum top 5 (ALL24)](../strategies/s028_sharpe_mom_top5_all24.py) | cross-sectional momentum/rotation | 7.6% | 12.4% | 0.54 | 0.75 | -20.2% | 0.45 | 0.61 | 0.51 | 0.34 | 5.6 | yes |
| 26 | 045 | [Realized vol regime switch (SPY / TLT)](../strategies/s045_vol_regime_spy_tlt.py) | volatility/VIX regime | 10.4% | 15.8% | 0.62 | 0.89 | -39.0% | 0.63 | 0.61 | 0.53 | 0.47 | 13.9 | yes |
| 27 | 089 | [Trend + RSI(2) blend on SPY](../strategies/s089_trend_plus_rsi2_spy.py) | ensemble/combos | 7.2% | 8.3% | 0.71 | 0.99 | -15.9% | 0.83 | 0.61 | 0.62 | 0.62 | 8.8 | yes |
| 28 | 030 | [Cross-asset 12-1 momentum long-short (ALL24)](../strategies/s030_xs_mom_all24_ls.py) | cross-sectional momentum/rotation | 7.6% | 11.8% | 0.56 | 0.78 | -28.8% | 0.51 | 0.61 | 0.56 | 0.37 | 5.0 | yes |
| 29 | 058 | [Golden Butterfly](../strategies/s058_golden_butterfly.py) | risk parity/allocation | 7.3% | 9.5% | 0.64 | 0.92 | -20.8% | 0.70 | 0.59 | 0.64 | 0.51 | 0.0 | yes |
| 30 | 031 | [Connors RSI(2) pullback (SPY)](../strategies/s031_connors_rsi2_spy.py) | mean reversion | 4.8% | 6.4% | 0.54 | 0.78 | -14.8% | 0.48 | 0.59 | 0.41 | 0.33 | 16.1 | yes |
| 31 | 007 | [MACD 12/26/9 (SPY)](../strategies/s007_macd_spy.py) | trend (control) | 5.8% | 11.3% | 0.43 | 0.61 | -21.7% | 0.29 | 0.59 | 0.28 | 0.18 | 20.9 | yes |
| 32 | 092 | [Defensive asset allocation (DAA)](../strategies/s092_defensive_asset_alloc.py) | ensemble/combos | 7.8% | 9.9% | 0.67 | 0.94 | -20.4% | 0.75 | 0.58 | 0.60 | 0.55 | 12.2 | yes |
| 33 | 056 | [Minimum-variance sector ETFs](../strategies/s056_min_variance_sectors.py) | risk parity/allocation | 9.3% | 15.0% | 0.57 | 0.80 | -39.7% | 0.58 | 0.57 | 0.57 | 0.39 | 1.8 | yes |
| 34 | 003 | [Golden cross (SPY)](../strategies/s003_golden_cross_spy.py) | trend (control) | 9.2% | 14.0% | 0.60 | 0.82 | -33.7% | 0.66 | 0.56 | 0.57 | 0.43 | 0.9 | yes |
| 35 | 012 | [Absolute momentum long-only (MA9)](../strategies/s012_absmom_longonly_ma9.py) | momentum (time-series) | 4.9% | 6.6% | 0.54 | 0.74 | -11.6% | 0.53 | 0.55 | 0.52 | 0.34 | 1.4 | yes |
| 36 | 090 | [Protective asset allocation (PAA2)](../strategies/s090_protective_asset_alloc.py) | ensemble/combos | 7.0% | 9.5% | 0.61 | 0.86 | -23.3% | 0.67 | 0.55 | 0.56 | 0.45 | 5.7 | yes |
| 37 | 026 | [Clenow exponential slope ranking (EQ15, SPY trend filter)](../strategies/s026_clenow_slope_rank.py) | cross-sectional momentum/rotation | 7.0% | 12.7% | 0.48 | 0.66 | -18.5% | 0.41 | 0.55 | 0.43 | 0.25 | 13.5 | yes |
| 38 | 060 | [Flexible asset allocation](../strategies/s060_flexible_asset_alloc.py) | risk parity/allocation | 7.1% | 8.8% | 0.66 | 0.95 | -18.4% | 0.78 | 0.54 | 0.60 | 0.54 | 6.2 | yes |
| 39 | 046 | [Low-volatility sectors (bottom 3 of 9 by vol60)](../strategies/s046_low_vol_sectors.py) | volatility/VIX regime | 8.6% | 15.3% | 0.52 | 0.73 | -41.9% | 0.51 | 0.54 | 0.50 | 0.30 | 3.8 | yes |
| 40 | 014 | [Absolute momentum SPY, else IEF](../strategies/s014_absmom_spy_else_ief.py) | momentum (time-series) | 9.9% | 15.6% | 0.59 | 0.82 | -33.7% | 0.68 | 0.53 | 0.58 | 0.42 | 1.3 | yes |
| 41 | 006 | [EMA 50/100 trend (MA9 sleeves)](../strategies/s006_ema_50_100_ma9.py) | trend | 4.8% | 6.6% | 0.52 | 0.72 | -10.3% | 0.52 | 0.52 | 0.48 | 0.31 | 1.9 | yes |
| 42 | 094 | [Volatility-managed sector momentum](../strategies/s094_vol_managed_sector_mom.py) | ensemble/combos | 7.9% | 13.5% | 0.52 | 0.72 | -36.3% | 0.54 | 0.52 | 0.51 | 0.31 | 3.9 | yes |
| 43 | 015 | [Absolute momentum sectors (SECT9)](../strategies/s015_absmom_sectors.py) | momentum (time-series) | 7.9% | 11.8% | 0.58 | 0.80 | -24.9% | 0.66 | 0.52 | 0.57 | 0.41 | 1.3 | yes |
| 44 | 084 | [Chandelier exit after 50-day breakout (SPY)](../strategies/s084_chandelier_exit_spy.py) | breakout/channel | 4.5% | 8.5% | 0.39 | 0.53 | -17.1% | 0.26 | 0.52 | 0.40 | 0.14 | 7.0 | yes |
| 45 | 081 | [Near 52-week high, else IEF](../strategies/s081_near_52w_high_spy.py) | breakout/channel | 8.3% | 11.2% | 0.64 | 0.89 | -24.0% | 0.79 | 0.51 | 0.56 | 0.51 | 14.8 | yes |
| 46 | 004 | [SMA(200) SPY else TLT](../strategies/s004_sma200_spy_else_tlt.py) | trend | 8.6% | 15.1% | 0.53 | 0.73 | -33.2% | 0.55 | 0.51 | 0.50 | 0.31 | 5.9 | yes |
| 47 | 001 | [Faber 10-month SMA timing (SPY)](../strategies/s001_faber_sma10m_spy.py) | trend | 9.4% | 12.4% | 0.67 | 0.93 | -24.3% | 0.87 | 0.51 | 0.62 | 0.56 | 1.5 | yes |
| 48 | 002 | [Faber GTAA 5](../strategies/s002_faber_gtaa5.py) | trend | 4.8% | 8.0% | 0.45 | 0.62 | -16.8% | 0.41 | 0.50 | 0.35 | 0.21 | 1.9 | yes |
| 49 | 024 | [Equity region top 2 by 6m return (EQ6)](../strategies/s024_eq_region_top2_6m.py) | cross-sectional momentum/rotation | 8.1% | 21.2% | 0.41 | 0.57 | -55.4% | 0.33 | 0.50 | 0.40 | 0.16 | 6.6 | yes |
| 50 | 075 | [Utilities beta rotation (XLU vs SPY, 20-day)](../strategies/s075_utilities_beta_rotation.py) | carry/curve/macro-proxy | 7.7% | 18.7% | 0.42 | 0.58 | -51.5% | 0.35 | 0.49 | 0.41 | 0.17 | 23.3 | yes |
| 51 | 095 | [Risk parity trend (MA9)](../strategies/s095_risk_parity_trend_ma9.py) | ensemble/combos | 5.0% | 5.4% | 0.66 | 0.94 | -9.5% | 0.85 | 0.48 | 0.57 | 0.54 | 2.3 | yes |
| 52 | 077 | [Gold when TIPS trend up (real-yield proxy)](../strategies/s077_gold_real_yield_proxy.py) | carry/curve/macro-proxy | 6.2% | 15.3% | 0.38 | 0.53 | -35.4% | 0.30 | 0.46 | 0.36 | 0.13 | 3.0 | yes |
| 53 | 074 | [XLY/XLP cyclical-defensive ratio switch](../strategies/s074_cyclical_defensive_ratio.py) | carry/curve/macro-proxy | 9.2% | 16.0% | 0.54 | 0.75 | -32.4% | 0.63 | 0.46 | 0.49 | 0.34 | 12.1 | yes |
| 54 | 100 | [Meta ensemble, vol-targeted (002/021/039/095)](../strategies/s100_meta_ensemble_vol_target.py) | ensemble/combos | 5.2% | 7.0% | 0.55 | 0.76 | -10.6% | 0.66 | 0.46 | 0.49 | 0.36 | 12.3 | yes |
| 55 | 052 | [All Seasons (30/40/15/7.5/7.5)](../strategies/s052_all_seasons.py) | risk parity/allocation | 6.2% | 8.4% | 0.59 | 0.84 | -23.4% | 0.76 | 0.45 | 0.59 | 0.42 | 0.0 | yes |
| 56 | 027 | [52-week high proximity (EQ15)](../strategies/s027_high_52w_proximity.py) | cross-sectional momentum/rotation | 8.0% | 16.8% | 0.46 | 0.63 | -43.2% | 0.47 | 0.45 | 0.44 | 0.22 | 13.0 | yes |
| 57 | 068 | [Sector seasonality, same calendar month](../strategies/s068_sector_seasonal_same_month.py) | seasonality/calendar | 6.6% | 20.7% | 0.34 | 0.48 | -55.5% | 0.26 | 0.44 | 0.29 | 0.10 | 16.1 | yes |
| 58 | 032 | [Cumulative RSI(2) pullback (SPY)](../strategies/s032_cumulative_rsi2_spy.py) | mean reversion | 4.2% | 6.8% | 0.43 | 0.62 | -14.1% | 0.44 | 0.43 | 0.51 | 0.19 | 15.8 | yes |
| 59 | 079 | [Donchian 55/20 breakout (MA9)](../strategies/s079_donchian_55_20_ma9.py) | breakout/channel | 3.1% | 4.8% | 0.36 | 0.49 | -5.8% | 0.30 | 0.43 | 0.38 | 0.12 | 5.4 | yes |
| 60 | 072 | [TIPS/IEF breakeven proxy, real assets](../strategies/s072_breakeven_proxy_real_assets.py) | carry/curve/macro-proxy | 6.0% | 11.5% | 0.44 | 0.62 | -26.9% | 0.46 | 0.43 | 0.43 | 0.20 | 10.3 | yes |
| 61 | 021 | [Dual momentum GEM (SPY, EFA, IEF)](../strategies/s021_dual_momentum_gem.py) | cross-sectional momentum/rotation | 7.3% | 15.9% | 0.43 | 0.60 | -33.7% | 0.45 | 0.42 | 0.42 | 0.19 | 3.4 | yes |
| 62 | 064 | [Turnaround Tuesday (SPY)](../strategies/s064_turnaround_tuesday.py) | seasonality/calendar | 4.8% | 7.2% | 0.49 | 0.96 | -13.4% | 0.55 | 0.41 | -0.15 | 0.23 | 46.6 | yes |
| 63 | 088 | [Dual momentum pick, vol-targeted (GEM)](../strategies/s088_vol_target_dual_momentum.py) | ensemble/combos | 6.2% | 11.2% | 0.46 | 0.64 | -19.4% | 0.53 | 0.41 | 0.44 | 0.23 | 4.3 | yes |
| 64 | 054 | [Inverse-vol MA9 (vol60)](../strategies/s054_inverse_vol_ma9.py) | risk parity/allocation | 5.4% | 8.1% | 0.51 | 0.72 | -21.9% | 0.62 | 0.41 | 0.50 | 0.29 | 0.9 | yes |
| 65 | 078 | [Growth/inflation quadrant](../strategies/s078_growth_inflation_quadrant.py) | carry/curve/macro-proxy | 9.9% | 19.0% | 0.52 | 0.74 | -38.8% | 0.67 | 0.40 | 0.47 | 0.30 | 7.6 | yes |
| 66 | 034 | [Bollinger band reversion (SPY)](../strategies/s034_bollinger_reversion_spy.py) | mean reversion | 5.0% | 14.0% | 0.32 | 0.47 | -36.3% | 0.25 | 0.39 | 0.27 | 0.08 | 8.8 | yes |
| 67 | 035 | [Three down days in an uptrend (SPY)](../strategies/s035_three_down_days_spy.py) | mean reversion | 3.2% | 4.2% | 0.44 | 0.68 | -10.1% | 0.53 | 0.38 | 0.13 | 0.19 | 18.0 | yes |
| 68 | 039 | [RSI(2) pullbacks across ETFs, max 5](../strategies/s039_rsi2_multi_etf.py) | mean reversion | 4.7% | 8.4% | 0.42 | 0.58 | -17.2% | 0.46 | 0.37 | 0.34 | 0.17 | 42.4 | yes |
| 69 | 069 | [TLT last five trading days of month](../strategies/s069_tlt_month_end_window.py) | seasonality/calendar | 5.3% | 6.8% | 0.58 | 0.88 | -17.5% | 0.78 | 0.37 | 0.42 | 0.40 | 24.0 | yes |
| 70 | 091 | [Vigilant asset allocation (VAA-G4)](../strategies/s091_vigilant_asset_alloc.py) | ensemble/combos | 5.8% | 13.2% | 0.39 | 0.54 | -19.5% | 0.40 | 0.37 | 0.26 | 0.14 | 15.8 | yes |
| 71 | 038 | [VIX stretch with trend filter (SPY)](../strategies/s038_vix_stretch_spy.py) | mean reversion | 3.9% | 6.3% | 0.41 | 0.58 | -13.2% | 0.45 | 0.37 | 0.35 | 0.16 | 13.3 | yes |
| 72 | 055 | [Equal risk contribution, MA9 (120d cov)](../strategies/s055_equal_risk_contrib_ma9.py) | risk parity/allocation | 5.2% | 7.6% | 0.52 | 0.73 | -20.5% | 0.70 | 0.36 | 0.50 | 0.30 | 0.8 | yes |
| 73 | 020 | [Time-series momentum 6m, inverse-vol (ALL24)](../strategies/s020_tsmom_6m_all24_invvol.py) | momentum (time-series) | 4.1% | 4.1% | 0.65 | 0.90 | -10.1% | 0.96 | 0.36 | 0.59 | 0.52 | 2.7 | yes |
| 74 | 093 | [Low-vol sector momentum with trend gate](../strategies/s093_lowvol_momentum_sectors.py) | ensemble/combos | 8.1% | 12.2% | 0.58 | 0.81 | -24.4% | 0.87 | 0.32 | 0.47 | 0.41 | 7.0 | yes |
| 75 | 061 | [Turn of the month (SPY)](../strategies/s061_turn_of_month_spy.py) | seasonality/calendar | 2.6% | 8.1% | 0.18 | 0.26 | -16.0% | 0.08 | 0.30 | 0.16 | 0.03 | 24.0 | yes |
| 76 | 082 | [Bollinger 50/2 breakout (MA9)](../strategies/s082_bollinger_breakout_ma9.py) | breakout/channel | 2.6% | 4.4% | 0.29 | 0.40 | -6.0% | 0.29 | 0.29 | 0.33 | 0.07 | 4.5 | yes |
| 77 | 018 | [Momentum consistency, positive months (MA9)](../strategies/s018_mom_consistency_ma9.py) | momentum (time-series) | 3.3% | 7.2% | 0.29 | 0.40 | -15.6% | 0.30 | 0.29 | 0.28 | 0.07 | 2.7 | yes |
| 78 | 086 | [Carver breakout (MA9)](../strategies/s086_carver_breakout_ma9.py) | breakout/channel | 2.7% | 7.0% | 0.21 | 0.28 | -18.6% | 0.18 | 0.28 | 0.22 | 0.03 | 2.8 | yes |
| 79 | 062 | [Sell in May (SPY / IEF)](../strategies/s062_sell_in_may.py) | seasonality/calendar | 7.5% | 15.4% | 0.46 | 0.65 | -33.7% | 0.66 | 0.28 | 0.47 | 0.22 | 4.0 | yes |
| 80 | 073 | [DBC/GLD commodity-gold ratio switch](../strategies/s073_commodity_gold_ratio.py) | carry/curve/macro-proxy | 8.4% | 15.7% | 0.50 | 0.72 | -33.6% | 0.76 | 0.27 | 0.59 | 0.28 | 9.1 | yes |
| 81 | 070 | [HYG/IEF credit ratio risk switch](../strategies/s070_credit_ratio_risk_switch.py) | carry/curve/macro-proxy | 8.5% | 12.2% | 0.61 | 0.85 | -37.3% | 1.04 | 0.26 | 0.71 | 0.45 | 10.8 | yes |
| 82 | 083 | [Keltner 20/2 breakout (QQQ)](../strategies/s083_keltner_breakout_qqq.py) | breakout/channel | 3.9% | 8.6% | 0.32 | 0.43 | -19.4% | 0.44 | 0.23 | 0.40 | 0.09 | 8.6 | yes |
| 83 | 063 | [Skip Monday (SPY)](../strategies/s063_skip_monday_spy.py) | seasonality/calendar (control) | 3.8% | 17.2% | 0.22 | 0.31 | -44.4% | 0.24 | 0.21 | 0.05 | 0.04 | 94.6 | yes |
| 84 | 016 | [Time-series momentum, t-stat signal (MA9)](../strategies/s016_tsmom_tstat_signal.py) | momentum (time-series) | 2.8% | 4.5% | 0.33 | 0.44 | -9.4% | 0.48 | 0.20 | 0.27 | 0.09 | 2.5 | yes |
| 85 | 065 | [Pre-holiday (SPY)](../strategies/s065_pre_holiday_spy.py) | seasonality/calendar | 1.6% | 2.8% | 0.08 | 0.12 | -8.9% | 0.05 | 0.15 | -0.27 | 0.01 | 18.5 | yes |
| 86 | 096 | [TSMOM and XSMOM blend (MA9)](../strategies/s096_tsmom_xsmom_blend_ma9.py) | ensemble/combos | 2.6% | 4.0% | 0.30 | 0.42 | -8.4% | 0.51 | 0.11 | 0.25 | 0.07 | 2.7 | yes |
| 87 | 067 | [January size effect (IWM long, SPY short)](../strategies/s067_january_size_effect.py) | seasonality/calendar (control) | 1.7% | 1.4% | 0.17 | 0.25 | -2.9% | 0.26 | 0.10 | 0.12 | 0.02 | 2.0 | yes |
| 88 | 009 | [SMA(200) long-short (MA9)](../strategies/s009_sma200_longshort_ma9.py) | trend | 2.1% | 10.6% | 0.12 | 0.16 | -23.3% | 0.18 | 0.05 | 0.02 | 0.01 | 3.8 | yes |
| 89 | 011 | [Time-series momentum 12m (MA9)](../strategies/s011_tsmom_12m_ma9.py) | momentum (time-series) | 2.5% | 5.2% | 0.24 | 0.33 | -11.8% | 0.53 | -0.05 | 0.19 | 0.04 | 3.3 | yes |
| 90 | 013 | [Time-series momentum, multi-horizon (MA9)](../strategies/s013_tsmom_multi_horizon.py) | momentum (time-series) | 2.2% | 4.5% | 0.19 | 0.26 | -7.1% | 0.49 | -0.06 | 0.07 | 0.03 | 5.8 | yes |
| 91 | 076 | [HYG trend, IEF fallback](../strategies/s076_hy_carry_trend.py) | carry/curve/macro-proxy | 5.0% | 7.6% | 0.49 | 0.70 | -25.9% | 0.93 | -0.06 | 0.50 | 0.26 | 17.9 | yes |
| 92 | 019 | [EWMA crossover, three speeds (MA9)](../strategies/s019_cta_ewma_crossover.py) | momentum (time-series) | 1.9% | 3.8% | 0.13 | 0.18 | -4.8% | 0.33 | -0.06 | 0.12 | 0.01 | 10.5 | yes |
| 93 | 029 | [Bond relative strength top 2 (BOND6)](../strategies/s029_bond_rotation_top2.py) | cross-sectional momentum/rotation | 4.3% | 8.1% | 0.38 | 0.55 | -18.1% | 0.83 | -0.11 | 0.25 | 0.13 | 8.7 | yes |
| 94 | 010 | [TLT trend else SHY](../strategies/s010_tlt_trend_else_shy.py) | trend | 2.4% | 11.8% | 0.14 | 0.20 | -32.9% | 0.45 | -0.24 | 0.11 | 0.01 | 4.6 | yes |
| 95 | 080 | [Donchian 20/10 long-short (MA9)](../strategies/s080_donchian_20_10_ls_ma9.py) | breakout/channel | -1.3% | 10.2% | -0.22 | -0.30 | -38.6% | -0.17 | -0.29 | -0.16 | 0.00 | 22.0 | yes |
| 96 | 066 | [Option-expiration week (SPY)](../strategies/s066_opex_week_spy.py) | seasonality/calendar | 0.0% | 9.7% | -0.09 | -0.13 | -33.1% | 0.14 | -0.38 | 0.00 | 0.00 | 24.0 | yes |
| 97 | 017 | [Time-series momentum, 1-month (MA9)](../strategies/s017_tsmom_1m_ma9.py) | momentum (time-series) (control) | -0.3% | 5.4% | -0.29 | -0.40 | -16.5% | -0.05 | -0.48 | -0.36 | 0.00 | 10.4 | yes |
| 98 | 047 | [Betting against beta, sectors (unlevered)](../strategies/s047_bab_sectors_unlevered.py) | volatility/VIX regime (control) | -1.8% | 9.1% | -0.31 | -0.42 | -42.7% | -0.05 | -0.55 | -0.30 | 0.00 | 0.9 | yes |
| 99 | 037 | [DIA/SPY pairs z-score (log spread)](../strategies/s037_pairs_dia_spy_zscore.py) | mean reversion | 0.4% | 2.0% | -0.50 | -0.69 | -5.9% | -0.37 | -0.59 | -0.57 | 0.00 | 8.9 | yes |
| 100 | 036 | [Sector 5-day reversal, long-short (control)](../strategies/s036_sector_reversal_5d_ls.py) | mean reversion (control) | -2.6% | 7.8% | -0.48 | -0.68 | -48.6% | -0.22 | -0.72 | -0.56 | 0.00 | 67.7 | yes |
