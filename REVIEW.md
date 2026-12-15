# Common Risk Factors in Cryptocurrency, replicated, extended to 2026 and made tradable

**Paper:** Liu, Yukun, Aleh Tsyvinski and Xi Wu (2022), "Common Risk Factors in Cryptocurrency," *Journal of Finance* 77(2), 1133-1177.
**Versions compared:** the April 2019 working paper (sample 2014-2018, free on the Yale Cowles site) and the November 2019 conference slides (sample to June 2019). The published Journal of Finance version, which uses a longer sample, is paywalled: Wiley charges $16 for 48 hours of online reading, $27 for online access and $62 for a download, with no free copy of it or its Internet Appendix posted. This review therefore compares against the public 2019 versions and also runs a longer window to July 2020, without the published tables.
**Data:** daily prices, market caps and volumes for every coin CoinGecko lists, live and dead (59,698 ids), from the CoinGecko API (https://www.coingecko.com/en/api). Exchange data: Binance spot and USD-M perpetuals (data.binance.vision), Kraken, Bitfinex and Coinbase public daily candles.

## The claim

Take the stock-market signals that need only price, volume and market cap. Build their crypto versions and sort all coins above $1M market cap into weekly quintiles. Nine of 25 signals (ten in the slides, which add 1-to-4-week momentum) give long-short returns of 2-4% a week. Three factors explain all of them: the crypto market (CMKT), size (CSMB, small minus big) and 3-week momentum (CMOM, winners minus losers).

## Verdict

| Question | Answer |
|---|---|
| Does the sample match? | Yes. Coin counts per year are within 14% of the paper (T1). |
| Does the size premium replicate? | In sign and rough size, yes (-2.0% a week in 2014-2018, t -2.09, vs -3.4%). In the window to July 2020 it loses significance without 2017, above a $10M floor, with equal weights or with extreme returns capped. |
| Does 3-week momentum replicate? | Not at the paper's size: 1.7% a week (t 1.21) vs 4.1% (t 2.74), a gap of 1.7 of this review's standard errors (1.1 counting the paper's own error too). 2-week momentum does replicate (4.0%, t 2.62). |
| Do the ten survive multiple testing in the paper's sample? | None does, under either BH-FDR or Romano-Wolf. |
| Out of sample (Aug 2020-Nov 2026)? | Size is gone: -0.2% a week (t -0.54), where the test would catch anything above 0.9%. Momentum survives at 30-70% of the paper's spreads, and the momentum factor earns 1.72% a week (t 3.93). |
| Can you trade it? | Only marginally: 4-week momentum nets 0.95% a week after fees, a 10 bp half-spread and funding, but at t 1.81 that is not significant at 5%; on fees alone it is (t 2.22). Size earns nothing significant even before costs. |

Momentum is a lasting effect in larger, tradable coins, where it does not depend on data cleaning, though after realistic costs its significance is borderline; the specific 3-week horizon is not special, and size was a 2017 small-coin effect.

## 1. Replication on the paper's sample

**T1. Coins above $1M market cap, per year**

| Year | Paper (CoinMarketCap) | This review (CoinGecko) |
|---|---|---|
| 2014 | 109 | 94 |
| 2015 | 77 | 70 |
| 2016 | 155 | 142 |
| 2017 | 804 | 732 |
| 2018 | 1,583 | 1,804 |

The method follows the paper exactly:
- **Weeks:** 52 a year, the last one 8 days (9 in leap years).
- **Returns:** from daily closes, value-weighted quintiles held for one week.
- **Winsorizing:** 1%/99% on every characteristic except returns.
- **Risk-free rate:** the 1-month T-bill rate (Fama-French file).
- **Factors:** 30/40/30 splits.

**T2. The ten long-short strategies: weekly return (t-stat)**

| Strategy | Paper, 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|---|
| Size (market cap) | -3.4% (-2.56) | -2.0% (-2.09) | -1.6% (-2.18) | -0.2% (-0.54) |
| Price | -3.9% (-2.42) | -3.7% (-1.72) | -2.6% (-1.58) | -0.5% (-0.85) |
| Max daily price | -4.1% (-2.48) | -4.0% (-1.83) | -2.8% (-1.68) | -0.4% (-0.60) |
| 1-week momentum | 2.7% (1.99) | 2.2% (1.41) | 2.1% (1.74) | 1.4% (2.50) |
| 2-week momentum | 3.3% (2.44) | 4.0% (2.62) | 3.7% (3.08) | 1.4% (2.03) |
| 3-week momentum | 4.1% (2.74) | 1.7% (1.21) | 1.8% (1.61) | 1.2% (1.73) |
| 4-week momentum | 2.5% (2.00) | 2.3% (1.73) | 2.2% (2.04) | 1.7% (2.94) |
| 1-to-4-week momentum | 2.3% (slides) | 0.9% (0.62) | 0.7% (0.60) | 1.4% (2.46) |
| Dollar volume | -3.2% (-2.02) | -3.9% (-1.05) | -2.5% (-0.90) | 0.5% (1.61) |
| Volatility of dollar volume | -3.0% (-2.27) | -0.5% (-0.26) | 0.1% (0.05) | 0.7% (1.84) |

**What replicates:**
- **Size:** the spread holds at -2.0% a week with t -2.09, against the paper's -3.4% and t -2.56.
- **2-week momentum:** 4.0% a week (t 2.62) against the paper's 3.3%.

**What doesn't, or can't be told:**
- **3-week momentum,** the horizon the factor is built on, gives less than half the paper's spread.
- **Price-level sorts:** the price and max daily price spreads come back at about the paper's size, but with t-stats of -1.72 and -1.83 they are not significant, and section 4 shows these tests need about a 6% premium to be reliable.
- **The two volume sorts** give t-stats of -1.05 and -0.26, against the paper's -2.02 and -2.27.

**T3. The three factors: weekly mean (t-stat)**

| Factor | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |
|---|---|---|---|
| CMKT | 1.2% (1.69) | 1.2% (2.11) | 0.6% (1.48) |
| CSMB | 1.7% (1.91) | 1.3% (1.84) | -0.0% (-0.13) |
| CMOM | 1.8% (1.43) | 1.6% (1.65) | 1.7% (3.93) |

**T4. Alpha left after the three-factor model (t-stat)**

| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |
|---|---|---|---|
| Size (market cap) | -0.6% (-1.09) | -0.6% (-1.39) | -0.2% (-1.68) |
| 1-week momentum | 1.6% (1.15) | 1.6% (1.45) | 0.2% (0.50) |
| 2-week momentum | 2.5% (1.90) | 2.4% (2.32) | -0.5% (-0.94) |
| 3-week momentum | 0.1% (0.13) | 0.4% (0.57) | -0.9% (-1.87) |
| 4-week momentum | 1.5% (1.29) | 1.4% (1.51) | 0.0% (0.04) |

The three-factor model leaves no significant alpha in 2014-2018, as the paper says. Two caveats apply:
- **Much of that spanning is mechanical:** CSMB is itself a market-cap sort, and CMOM is itself a 3-week momentum sort, so each "explains" a strategy it overlaps with by construction. The size sort on CSMB has an R² of 0.67 in 2014-2018 and 0.90 after 2020.
- **One alpha survives:** 2-week momentum keeps a significant alpha through July 2020 (2.4%, t 2.32).

## 2. Audit

**The 3-week horizon was chosen in sample.** The working paper says CMOM uses 3-week momentum "because it generates the largest long-short spread in the data," a pick made from eight horizons. With that search counted, the Deflated Sharpe Ratio, the probability that 3-week momentum's Sharpe ratio beats the best of eight horizons with no skill, is 0.09 in 2014-2018 and 0.13 to July 2020.

**T6. After correcting for the number of tests (26 sorts)**

| Sample | Significant at 5%, one at a time | Survive BH-FDR | Survive Romano-Wolf | Deflated Sharpe, 3-week momentum |
|---|---|---|---|---|
| 2014-2018 | Size, 2-week momentum, return volatility | none | none | 0.09 |
| 2014-Jul 2020 | Size, 2-week and 4-week momentum, return volatility | none | none | 0.13 |
| Aug 2020-Nov 2026 | Coin age, 1-, 2-, 4-week and 1-to-4-week momentum, return volatility | Coin age, 4-week momentum | Coin age | 0.53 |

The 26 sorts are the draft's 25 plus 1-to-4-week momentum from the slides. Romano-Wolf uses a 4-week block bootstrap with 5,000 draws.

**The size premium comes from 2017 and the smallest coins.**

**T7a. Sensitivity checks, t-stats, 2014-Jul 2020**

| Strategy | Base | No 2017 | $10M floor | Equal weight | Terciles | Returns capped 1/99% | Dead coins -100% | No stablecoins |
|---|---|---|---|---|---|---|---|---|
| Size | -2.18 | -0.42 | 0.31 | -1.50 | -2.13 | -0.77 | -2.17 | -2.21 |
| 2-week momentum | 3.08 | 2.53 | 3.30 | -1.11 | 3.04 | 3.18 | 3.08 | 3.11 |
| 3-week momentum | 1.61 | 1.88 | 2.52 | -0.82 | 1.98 | 1.63 | 1.61 | 1.61 |
| 4-week momentum | 2.04 | 2.72 | 2.89 | -1.36 | 2.53 | 2.23 | 2.04 | 1.87 |

**What the checks show:**
- **Size:** four changes each remove its significance: dropping 2017, raising the floor to $10M, equal weights (t -1.50) or capping weekly returns at the 1st and 99th percentile. The paper caps every variable except returns, so a few huge weekly returns from micro-cap coins carry the small-coin quintile.
- **Momentum:** it goes the other way, rising to t 2.89 for 4-week momentum with a $10M floor, and it reverses with equal weights, which fits the paper's own finding that momentum lives in coins above median size.

**Dead coins barely matter.** Coins usually fall below the $1M floor long before their data stops. Counting a coin's last week as -100% instead of its last price changes no t-stat by more than 0.10.

**Points the paper does not state:**
- **Dead-coin returns:** how it treats the week a coin disappears.
- **Vendor errors:** whether it filters them. The filter used here removes 0.8% of CoinGecko's coin-days, most of them price spikes that reverse within two weeks; the clearest cases are absurd prints (a price of 2.9e152 dollars, or a market cap above Bitcoin's) and coins that change units overnight (one coin's price rose about 6,700 times in a day while its market cap stayed near $1.2M). This review removes them with five stated rules listed in the Data notes, because without a filter a handful of bad rows dominate the value-weighted portfolios.

## 3. Out of sample, August 2020-November 2026

The new data has six years of weekly returns and about 2,500 coins a week, against about 250 a week in the paper's 2014-2018 window.

**T7b. Sensitivity checks, t-stats, Aug 2020-Nov 2026**

| Strategy | Base | $10M floor | Equal weight | Terciles | Returns capped 1/99% |
|---|---|---|---|---|---|
| Size | -0.54 | 2.00 | -2.78 | 0.02 | 4.80 |
| 2-week momentum | 2.03 | 2.78 | -1.63 | 4.39 | 3.89 |
| 3-week momentum | 1.73 | 2.92 | -1.93 | 3.54 | 3.63 |
| 4-week momentum | 2.94 | 2.95 | -1.09 | 3.68 | 3.93 |
| 1-to-4-week momentum | 2.46 | 2.57 | 2.53 | 3.33 | 3.56 |

**Results on the new data:**
- **Size:** -0.2% a week (t -0.54) at base, and with extreme returns capped or above a $10M floor it reverses as big coins beat small ones (t 4.80 and 2.00).
- **Momentum:** it holds across horizons, from 1.2% a week (3-week, t 1.73) to 1.7% (4-week, t 2.94), and with terciles or capped returns it is stronger than in the paper's own sample, with the momentum factor CMOM earning 1.72% a week (t 3.93).
- **Coin age:** older coins beat younger ones by 1.4% a week (t 3.49), making age one of only two sorts to survive BH-FDR and the only one to survive Romano-Wolf, although the paper found nothing for it.

**The authors' own exchange test.** The slides repeat the sorts using only coins with a USD pair on Kraken, Coinbase or Bitfinex. There, size is not significant and momentum is. This review rebuilds that test point in time, keeping a coin only in weeks when one of the three exchanges' own daily history shows it trading against USD.

**T5. Coins with a USD pair on Kraken, Coinbase or Bitfinex that day**

| Strategy | Authors (slides, to Jun 2019) | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|
| Size | -2.2% | -1.3% (-0.61) | -0.3% (-0.86) |
| 1-week momentum | 6.1% | 1.4% (0.92) | 0.7% (1.57) |
| 2-week momentum | 5.3% | 2.7% (2.30) | 1.2% (2.39) |
| 3-week momentum | 4.0% | 2.2% (1.72) | 1.1% (1.98) |
| 4-week momentum | 4.6% | 1.9% (1.50) | 1.0% (1.90) |

Size is insignificant here too, as in the slides, but only 2-week momentum is significant to July 2020 (t 2.30), with momentum returns at a quarter to just over half of the slides' numbers, and the subset averages only 43 coins a week before mid-2020, fewer than the 106-coin tradable universe in T11, where even a 4% premium is caught only 83% of the time.

**The full-universe momentum results depend on cleaning.** Rule R3 removes prices that jump more than 5x and come back within 14 days. Most of these are vendor errors (one coin's price sat 100,000 times too low for nine days), but some may be real pump-and-dumps, and dropping those helps momentum.

**T10. With and without rule R3 (t-stats, except the last column, which is the net weekly return)**

| Strategy | 2014-Jul 2020, with / without | Aug 2020-Nov 2026, with / without | Tradable gross, with / without | Tradable net (fees + 10 bp), with / without |
|---|---|---|---|---|
| Size | -2.18 / -2.63 | -0.54 / -1.54 | 0.77 / 1.06 | 0.45% / 0.63% |
| 2-week momentum | 3.08 / 1.98 | 2.03 / 0.67 | 2.24 / 2.08 | 0.80% / 0.75% |
| 3-week momentum | 1.61 / 0.61 | 1.73 / 0.98 | 1.57 / 1.52 | 0.47% / 0.45% |
| 4-week momentum | 2.04 / 1.62 | 2.94 / 1.55 | 2.39 / 2.36 | 0.95% / 0.94% |
| 1-to-4-week momentum | 0.60 / 1.07 | 2.46 / 2.49 | 1.00 / 0.95 | 0.16% / 0.14% |

Without R3, size gets stronger and short-term momentum weaker across all coins. Inside the tradable universe of section 5 the rule barely moves momentum, since coins listed on major exchanges rarely carry these prints, though size's net return rises from 0.45% to 0.63%. After 2020, only 1-to-4-week momentum, which skips the latest week, holds in the full universe either way.

## 4. Could these tests have seen it?

A test that finds nothing is only informative if it could have found something. So the same pipeline was run on the real panel with a random score in place of each characteristic, 500 times per sample, to count false positives. It was run again 200 times per size with a known weekly premium planted in the real returns (top quintile of the random score +half, bottom quintile -half), to count how often the premium is caught.

**T11. Controls on the real panel**

| Universe | Sample | Coins a week | False positives (target 5%) | Caught at 1%/wk | 2%/wk | 3%/wk | 4%/wk |
|---|---|---|---|---|---|---|---|
| All coins | 2014-2018 | 251 | 6.8% | 10% | 42% | 69% | 88% |
| All coins | 2014-Jul 2020 | 362 | 6.0% | 19% | 61% | 87% | 99% |
| All coins | Aug 2020-Nov 2026 | 2,476 | 5.2% | 93% | 100% | 100% | 100% |
| Tradable | 2014-Jul 2020 | 106 | 3.0% | 10% | 40% | 71% | 83% |
| Tradable | Aug 2020-Nov 2026 | 487 | 5.8% | 86% | 100% | 100% | 100% |

False positives sit between 3% and 7%, close to 5% given that 500 runs carry a sampling error of about 1 percentage point, so the pipeline does not invent effects. Power is the problem in the paper's own sample, where a 3% weekly premium is caught only 69% of the time. The paper's significant spreads of 2.5-4.1% at t 2.0-2.7 sit right at that edge, which is where reported effects come out inflated, because only the draws that happened to land high cleared the bar.

A random score has calmer quintiles than a size sort, whose bottom quintile holds the most volatile coins, so each real strategy needs its own figure. Planted premiums are caught 80% of the time at about 2.8 standard errors of the strategy's own weekly spread, and the simulation, read off the planted-premium grid by linear interpolation, matches that rule within 0.6 percentage points in every full-universe window (0.91% by the rule vs 0.89% simulated after 2020).

**T12. Smallest weekly premium each test catches 80% of the time**

| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 | Paper's spread |
|---|---|---|---|---|
| Size | 2.7% | 2.1% | 0.9% | -3.4% |
| Price | 6.1% | 4.7% | 1.8% | -3.9% |
| 1-week momentum | 4.4% | 3.4% | 1.5% | 2.7% |
| 2-week momentum | 4.2% | 3.3% | 1.9% | 3.3% |
| 3-week momentum | 4.0% | 3.2% | 1.9% | 4.1% |
| 4-week momentum | 3.7% | 3.0% | 1.6% | 2.5% |
| Dollar volume | 10.4% | 7.9% | 0.9% | -3.2% |

**How each verdict reads against these thresholds:**
- **Size after 2020:** the test would catch any premium above 0.9% a week and finds -0.2%, so the paper's 3.4% is ruled out.
- **Momentum after 2020:** 1-, 2- and 3-week momentum come in 2.4 to 4.2 standard errors below the paper's spreads, so those are ruled out at the published size; 4-week momentum is 1.4 standard errors below and could still match the paper's 2.5%.
- **Price and the two volume sorts in the paper's sample:** these tests need 4-10% premiums to be reliable, so failing to replicate them says little either way.
- **Tradable coins before 2020:** even a 4% premium is caught only 83% of the time, and no claim in this review rests on that window.

## 5. The one change: trade only what was tradable

Of the 1,797 coins (stablecoins excluded) in the 2018 $1M universe, only 208 ever traded on Binance, Kraken, Bitfinex or Coinbase. The rebuilt test therefore keeps a coin in a formation week only if it traded that day with positive volume on one of those four, against USD, a stablecoin or BTC.

**How the trade works:**
- **Long leg:** spot.
- **Short leg:** Binance USD-M perpetuals, only where one existed that day, paying or earning funding; in a week with no shortable coin in the bad quintile the short is the Bitcoin perp, and before that perp existed the long-short is not computed.
- **Costs:** assumed base-tier taker fees, held constant (Binance 0.10% spot and 0.05% perp, Bitfinex 0.20%, Kraken 0.26%, Coinbase 0.50%), plus a half-spread.

**The spread assumption:**
- **Measured:** spreads estimated from Binance perp trades, as the price change when the aggressor side switches within a second (75 coin-months covering 63 coins in June 2021, 2023 and 2025, each read from the first block of about a million trades in the month's file, hours for liquid coins and days for thin ones), have a median half-spread of 1.4 bp and a maximum of 7.1 bp.
- **Estimated:** an estimator built from daily high/low/close candles puts 73 of those 75 samples at a median of 101 bp, about 70 times the trade-based figure.
- **Used here:** 10 bp, applied to both legs, with fees only and the daily-candle estimate reported beside it. The check covers perpetuals only; spot altcoins on Kraken, Coinbase and Bitfinex usually trade wider, so 10 bp may be light for the long leg, which the break-even cost lets a reader judge.

Binance's perps started in September 2019, so before mid-2020 a perp short in the bad quintile existed in only 10-16% of weeks (weeks shorting the Bitcoin perp instead are not counted). The tradable long-short test is therefore reported for the new-data window, August 2020 to November 2026, where a perp short existed in every week and the long leg held about 97 coins.

**T8. Tradable universe, Aug 2020-Nov 2026, weekly**

| Strategy | Gross (t) | Turnover per week | Break-even cost per side | Net, fees only (t) | Net, fees + 10 bp (t) |
|---|---|---|---|---|---|
| Size | 0.32% (0.77) | 0.23 | 1.38% | 0.47% (1.14) | 0.45% (1.09) |
| 1-week momentum | 0.22% (0.42) | 3.48 | 0.06% | 0.03% (0.06) | -0.32% (-0.60) |
| 2-week momentum | 1.20% (2.24) | 2.71 | 0.44% | 1.08% (2.01) | 0.80% (1.50) |
| 3-week momentum | 0.81% (1.57) | 2.43 | 0.33% | 0.71% (1.38) | 0.47% (0.91) |
| 4-week momentum | 1.24% (2.39) | 2.13 | 0.58% | 1.16% (2.22) | 0.95% (1.81) |
| 1-to-4-week momentum | 0.50% (1.00) | 2.44 | 0.20% | 0.40% (0.81) | 0.16% (0.32) |

**Reading T8:**
- **Funding:** net can exceed gross for size because the perp shorts earned funding.
- **Break-even cost:** the cost per unit traded, one side, that would wipe out the gross return.
- **Momentum survives costs, narrowly:** 2-week and 4-week momentum break even at 0.44% and 0.58% per side, above realistic costs, but their net returns at fees plus 10 bp have t-stats of 1.50 and 1.81, short of 5% significance.
- **1-week momentum doesn't:** it turns over 3.5 times a week and breaks even at 0.06%.
- **Size** earns 0.32% a week before costs (t 0.77), leaving nothing to trade.

**T9. Factors you could trade, Aug 2020-Nov 2026 (weekly mean, t, annual Sharpe)**

| Factor | Paper construction | Tradable, gross | Tradable, net of costs |
|---|---|---|---|
| CSMB | -0.04% (-0.13, -0.05) | 0.22% (0.55, 0.22) | 0.37% (0.93, 0.37) |
| CMOM | 1.72% (3.93, 1.56) | 0.99% (2.27, 0.90) | 0.74% (1.71, 0.68) |
| CMKT | 0.63% (1.48, 0.59) | 0.66% (1.55, 0.61) | |

About 40% of the paper-style momentum factor is lost to the tradable filter, and costs take a quarter of what is left, leaving a net factor at t 1.71.

## Data notes

- **Coverage:** 59,698 CoinGecko ids (20,828 active, 38,870 inactive). 53,255 returned price history (53,242 with a usable daily point). Four ids could not be queried because of characters in the id.
- **Timing:** CoinGecko's 00:00 UTC point is used as the previous day's close.
- **Vendor-error filter**, applied before anything else (rules 1, 3 and 2 in that order on daily data, then 4 and 5 on weekly returns):
  1. A market cap above Bitcoin's is set missing (34 coin-days).
  2. A day where price and market cap move more than 10x apart is set missing (5,924 coin-days).
  3. A price more than 5x away from the last valid price that comes back within 1.5x inside 14 days is set missing for the excursion (207,811 coin-days).
  4. A weekly return is unusable if price and market cap moved more than 10x apart, or the price moved more than 100x with no market cap.
  5. A weekly gain above 100x is treated as a data break, not a return (price and market cap jumping together by hundreds of times overnight and staying there). Rules 4 and 5 together remove 476 coin-weeks in the universe.
- **Matching exchange tickers to CoinGecko:** a candidate coin must have the same symbol and a price within 5% (median) over at least 10 common days; the longest common history wins, with matched pairs covering 98-99.7% of each exchange's USD volume.
- **Not point in time:** the stablecoin list (CoinGecko's current category plus a price rule) and the base-tier fee schedules.

## Questions for the authors

1. What return does a coin get in the week it disappears from CoinMarketCap?
2. Were CoinMarketCap prints cleaned for vendor errors before sorting, and how?

## Reproduce

Code: `ltw_2022/` (pull, panel, characteristics, sorts, tradable rebuild, multiple testing). Each table above comes from `review_tables.py`.
