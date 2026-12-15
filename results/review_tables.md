## T1. Coins above $1M market cap, per year

| Year | Paper (CoinMarketCap) | This review (CoinGecko) |
|---|---|---|
| 2014 | 109 | 94 |
| 2015 | 77 | 70 |
| 2016 | 155 | 142 |
| 2017 | 804 | 732 |
| 2018 | 1,583 | 1,804 |

## T2. The ten long-short strategies: weekly return (t-stat)

| Strategy | Paper, draft 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|---|
| Size (market cap) | -3.4% (-2.56) | -2.2% (-2.30) | -1.8% (-2.38) | -3.2% (-1.07) |
| Price | -3.9% (-2.42) | -3.7% (-1.72) | -2.6% (-1.57) | -1.0% (-1.32) |
| Max daily price | -4.1% (-2.48) | -4.0% (-1.83) | -2.8% (-1.68) | -0.8% (-1.20) |
| 1-week momentum | 2.7% (1.99) | 2.2% (1.41) | 2.1% (1.74) | 1.1% (1.95) |
| 2-week momentum | 3.3% (2.44) | 4.0% (2.62) | 3.7% (3.08) | 1.0% (1.42) |
| 3-week momentum | 4.1% (2.74) | 1.7% (1.21) | 1.8% (1.61) | 0.7% (0.97) |
| 4-week momentum | 2.5% (2.00) | 2.3% (1.73) | 2.2% (2.04) | 1.4% (2.29) |
| 1-to-4-week momentum | 2.3% (slides) | 0.9% (0.62) | 0.7% (0.60) | 1.3% (2.28) |
| Dollar volume | -3.2% (-2.02) | -4.0% (-1.07) | -2.6% (-0.92) | 0.4% (1.00) |
| Volatility of dollar volume | -3.0% (-2.27) | -0.6% (-0.31) | 0.0% (0.00) | 0.4% (1.03) |

Paper column: 2019 draft, Tables 3-6; 1-to-4-week momentum is from the Nov 2019 slides (sample to Jun 2019, no t-stat given).

Not in the paper's ten, significant out of sample: Coin age 1.4% (t 3.52).
Not in the paper's ten, significant out of sample: Return volatility -1.3% (t -2.00).

## T3. The three factors: weekly mean (t-stat)

| Factor | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |
|---|---|---|---|
| CMKT | 1.2% (1.69) | 1.2% (2.11) | 0.6% (1.48) |
| CSMB | 1.8% (2.03) | 1.4% (1.95) | 1.6% (0.98) |
| CMOM | 1.8% (1.43) | 1.6% (1.65) | 1.5% (3.38) |

## T4. Alpha left after the three-factor model (t-stat)

| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |
|---|---|---|---|
| Size (market cap) | -0.7% (-1.27) | -0.7% (-1.56) | -0.2% (-0.87) |
| Price | -1.6% (-0.79) | -0.9% (-0.59) | -0.5% (-0.76) |
| Max daily price | -1.7% (-0.87) | -1.0% (-0.66) | -0.5% (-0.66) |
| 1-week momentum | 1.7% (1.19) | 1.7% (1.48) | -0.0% (-0.07) |
| 2-week momentum | 2.5% (1.89) | 2.4% (2.30) | -0.7% (-1.38) |
| 3-week momentum | 0.1% (0.13) | 0.4% (0.57) | -1.2% (-2.38) |
| 4-week momentum | 1.5% (1.29) | 1.4% (1.51) | -0.1% (-0.17) |
| 1-to-4-week momentum | 0.1% (0.09) | -0.1% (-0.06) | 0.3% (0.63) |
| Dollar volume | -2.9% (-0.77) | -1.8% (-0.61) | 0.2% (0.61) |
| Volatility of dollar volume | 0.4% (0.20) | 0.7% (0.51) | 0.3% (0.85) |

## T5. The authors' own exchange test, rebuilt day by day (coins with a USD pair on Kraken, Coinbase or Bitfinex)

| Strategy | Authors (slides, to Jun 2019) | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|
| Size (market cap) | -2.2% | -1.3% (-0.61) | -0.3% (-0.86) |
| 1-week momentum | 6.1% | 1.4% (0.92) | 0.7% (1.57) |
| 2-week momentum | 5.3% | 2.7% (2.30) | 1.2% (2.39) |
| 3-week momentum | 4.0% | 2.2% (1.72) | 1.1% (1.98) |
| 4-week momentum | 4.6% | 1.9% (1.50) | 1.0% (1.90) |

Average coins in the subset per week: 43 (2014-Jul 2020), 340 (after).

## T6. After correcting for the number of tests (26 sorts)

| Sample | Significant at 5%, one test at a time | Survive BH-FDR | Survive Romano-Wolf | Deflated Sharpe probability, 3-week momentum (8 horizons tried) |
|---|---|---|---|---|
| Draft sample 2014-2018 | Size (market cap), 2-week momentum, Return volatility | none | none | 0.09 |
| Published sample 2014-Jul 2020 | Size (market cap), 2-week momentum, 4-week momentum, Return volatility | none | none | 0.13 |
| New data Aug 2020-Nov 2026 | Coin age, 4-week momentum, 1-to-4-week momentum, Return volatility | Coin age | none | 0.24 |

## T7a. Robustness, t-stats, Published sample 2014-Jul 2020

| Strategy | Base | No 2017 | $10M floor | Equal weight | Terciles | Returns capped 1/99% | Dead coins -100% | No stablecoins |
|---|---|---|---|---|---|---|---|---|
| Size (market cap) | -2.38 | -0.73 | 0.31 | -1.68 | -2.22 | -0.77 | -2.37 | -2.41 |
| 2-week momentum | 3.08 | 2.53 | 3.30 | -1.11 | 3.04 | 3.18 | 3.08 | 3.11 |
| 3-week momentum | 1.61 | 1.88 | 2.52 | -0.82 | 1.98 | 1.63 | 1.61 | 1.61 |
| 4-week momentum | 2.04 | 2.72 | 2.89 | -1.36 | 2.53 | 2.23 | 2.04 | 1.87 |
| 1-to-4-week momentum | 0.60 | 1.38 | 1.96 | 0.91 | 2.21 | 1.00 | 0.61 | 0.58 |

## T7b. Robustness, t-stats, New data Aug 2020-Nov 2026

| Strategy | Base | No 2017 | $10M floor | Equal weight | Terciles | Returns capped 1/99% | Dead coins -100% | No stablecoins |
|---|---|---|---|---|---|---|---|---|
| Size (market cap) | -1.07 | -1.07 | 2.03 | -1.20 | -0.99 | 4.81 | -1.06 | -1.05 |
| 2-week momentum | 1.42 | 1.42 | 2.51 | -1.47 | 4.15 | 3.80 | 1.42 | 0.62 |
| 3-week momentum | 0.97 | 0.97 | 2.56 | -1.50 | 3.16 | 3.54 | 0.98 | 0.72 |
| 4-week momentum | 2.29 | 2.29 | 2.73 | -1.24 | 3.46 | 3.84 | 2.29 | 1.87 |
| 1-to-4-week momentum | 2.28 | 2.28 | 2.51 | 0.44 | 3.26 | 3.56 | 2.28 | 2.26 |

## T8. Tradable universe, Aug 2020-Nov 2026: long the good quintile (spot), short the bad quintile (Binance perps), weekly

| Strategy | Gross (t) | Turnover per week | Break-even cost per side | Net: fees only (t) | Net: fees + 10 bp half-spread (t) | Net: fees + daily-bar spread estimate |
|---|---|---|---|---|---|---|
| Size (market cap) | 0.32% (0.77) | 0.23 | 1.38% | 0.47% (1.14) | 0.45% (1.09) | 0.16% |
| Price | 0.34% (0.61) | 0.10 | 3.47% | 0.53% (0.94) | 0.52% (0.92) | 0.41% |
| Max daily price | 0.38% (0.65) | 0.09 | 4.38% | 0.57% (0.97) | 0.56% (0.95) | 0.45% |
| 1-week momentum | 0.22% (0.42) | 3.48 | 0.06% | 0.03% (0.06) | -0.32% (-0.60) | -3.45% |
| 2-week momentum | 1.20% (2.24) | 2.71 | 0.44% | 1.08% (2.01) | 0.80% (1.50) | -1.59% |
| 3-week momentum | 0.81% (1.57) | 2.43 | 0.33% | 0.71% (1.38) | 0.47% (0.91) | -1.65% |
| 4-week momentum | 1.24% (2.39) | 2.13 | 0.58% | 1.16% (2.22) | 0.95% (1.81) | -0.89% |
| 1-to-4-week momentum | 0.50% (1.00) | 2.44 | 0.20% | 0.40% (0.81) | 0.16% (0.32) | -1.94% |
| Dollar volume | -0.18% (-0.67) | 0.53 | -0.35% | -0.12% (-0.42) | -0.17% (-0.61) | -0.70% |
| Volatility of dollar volume | -0.23% (-0.76) | 0.80 | -0.28% | -0.22% (-0.72) | -0.30% (-0.98) | -1.08% |

Average coins in the long leg: 97. Net returns include funding paid or earned by the perp short.

Spread check on 75 Binance perp coin-samples (Jun 2021, Jun 2023, Jun 2025): measured half-spread median 1.1 bp, max 504.0 bp; the daily-bar estimate for the same coins: median 101 bp.

## T9. Factors you could trade, Aug 2020-Nov 2026 (weekly mean, t, annual Sharpe)

| Factor | Paper construction | Tradable, gross | Tradable, net of costs |
|---|---|---|---|
| CSMB | 1.61% (0.98, 0.39) | 0.22% (0.55, 0.22) | 0.37% (0.93, 0.37) |
| CMOM | 1.54% (3.38, 1.34) | 0.99% (2.27, 0.90) | 0.74% (1.71, 0.68) |
| CMKT | 0.63% (1.48, 0.59) | 0.66% (1.55, 0.61) | |

## Data notes

Vendor-error filter: {'R1_mcap_above_btc': 34, 'R3_spike_reverts_days': 207811, 'R2_price_mcap_disagree': 5924}.

## T10. With and without cleaning rule R3: t-stats

| Strategy | 2014-Jul 2020, with / without | Aug 2020-Nov 2026, with / without | Tradable gross, with / without | Tradable net (fees + 10 bp), with / without |
|---|---|---|---|---|
| Size (market cap) | -2.38 / -2.78 | -1.07 / -1.28 | 0.77 / 1.06 | 0.45% / 0.63% |
| 2-week momentum | 3.08 / 1.97 | 1.42 / 0.25 | 2.24 / 2.08 | 0.80% / 0.75% |
| 3-week momentum | 1.61 / 0.59 | 0.97 / 0.40 | 1.57 / 1.52 | 0.47% / 0.45% |
| 4-week momentum | 2.04 / 1.61 | 2.29 / 1.06 | 2.39 / 2.36 | 0.95% / 0.94% |
| 1-to-4-week momentum | 0.60 / 1.07 | 2.28 / 2.45 | 1.00 / 0.95 | 0.16% / 0.14% |

## T11. Controls on the real panel: random-score sorts (500 placebo runs, 200 runs per planted premium)

| Universe | Sample | Coins a week | False positives (target 5%) | Power at 1%/wk | 2%/wk | 3%/wk | 4%/wk |
|---|---|---|---|---|---|---|---|
| full | 2014-2018 | 251 | 3.4% | 18% | 43% | 68% | 91% |
| full | 2014-Jul 2020 | 362 | 5.8% | 20% | 62% | 89% | 98% |
| full | Aug 2020-Nov 2026 | 2477 | 5.2% | 88% | 100% | 100% | 100% |
| tradable | 2014-2018 | 66 | 5.2% | 6% | 12% | 32% | 46% |
| tradable | 2014-Jul 2020 | 106 | 3.0% | 14% | 31% | 64% | 79% |
| tradable | Aug 2020-Nov 2026 | 487 | 5.0% | 81% | 100% | 100% | 100% |

## T12. Smallest weekly premium each test would catch 80% of the time (2.8 x standard error)

| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 | Paper (draft) |
|---|---|---|---|---|
| Size (market cap) | 2.7% | 2.1% | 8.5% | -3.4% |
| Price | 6.1% | 4.7% | 2.0% | -3.9% |
| Max daily price | 6.1% | 4.7% | 2.0% | -4.1% |
| 1-week momentum | 4.4% | 3.4% | 1.6% | 2.7% |
| 2-week momentum | 4.2% | 3.3% | 2.0% | 3.3% |
| 3-week momentum | 4.0% | 3.2% | 2.1% | 4.1% |
| 4-week momentum | 3.7% | 3.0% | 1.7% | 2.5% |
| 1-to-4-week momentum | 4.0% | 3.1% | 1.6% |  |
| Dollar volume | 10.4% | 7.9% | 1.1% | -3.2% |
| Volatility of dollar volume | 5.4% | 4.1% | 1.2% | -3.0% |
