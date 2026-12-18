# Common Risk Factors in Cryptocurrency, replicated, extended to 2026 and made tradable

**Paper:** Liu, Yukun, Aleh Tsyvinski and Xi Wu (2022), "Common Risk Factors in Cryptocurrency," *Journal of Finance* 77(2), 1133-1177 (https://doi.org/10.1111/jofi.13119).
**Versions compared:** the April 2019 working paper (sample 2014-2018, free on the Yale Cowles site: https://cowles.yale.edu/sites/default/files/2022-10/LiuTsyvinskiWu2019%20COMMON%20RISK%20FACTORS.pdf; also NBER Working Paper 25882, https://www.nber.org/papers/w25882) and the November 2019 conference slides (sample to June 2019: https://bfi.uchicago.edu/wp-content/uploads/8_Yukun-Liu_presentation_final.pdf). The published Journal of Finance version, which uses a longer sample, is paywalled: Wiley charges $16 for 48 hours of online reading, $27 for online access and $62 for a download, with no free copy of it or its Internet Appendix posted. This review therefore compares against the public 2019 versions and also runs a longer window to July 2020, without the published tables.
**Data:** daily prices, market caps and volumes for every coin CoinGecko lists, live and dead (59,698 ids), from the CoinGecko API (https://www.coingecko.com/en/api). CoinGecko sponsored this work with API access. Exchange data: Binance spot and USD-M perpetuals (data.binance.vision), Kraken, Bitfinex and Coinbase public daily candles.

## The claim

Take the stock-market signals that need only price, volume and market cap. Build their crypto versions and sort all coins above $1M market cap into weekly quintiles. Nine of 25 signals (ten in the slides, which add 1-to-4-week momentum) give long-short returns of 2-4% a week. Three factors explain all of them: the crypto market (CMKT), size (CSMB, small minus big) and 3-week momentum (CMOM, winners minus losers). Momentum works in large coins, not small ones. The introduction adds that the results "virtually do not change" when the short leg is Bitcoin, though section 5.1 notes that 1-, 2- and 4-week momentum then lose significance.

## Verdict

| Question | Answer |
|---|---|
| Does the sample match? | Yes. Coin counts per year are within 14% of the paper (T1). |
| Does the size premium replicate? | In sign and rough size, yes (-2.0% a week in 2014-2018, t -2.09, vs -3.4%). In the window to July 2020 it loses significance without 2017, above a $10M floor, with equal weights or with extreme returns capped. |
| Does 3-week momentum replicate? | It comes back smaller and not significant: 1.7% a week (t 1.21) vs 4.1% (t 2.74). The gap is 1.7 of this review's standard errors (1.1 counting the paper's own error too), and the test needs about 4.0% to catch an effect 80% of the time, so the paper's number cannot be ruled out. 2-week momentum does replicate (4.0%, t 2.62). |
| Does momentum live in large coins? | Not shown in the paper's sample: above-median coins give 1.7% a week (t 1.22) against the paper's 4.2%, and that test needs 3.8% to be reliable. After 2020 it does (1.5%, t 2.75, while below-median coins lose 1.1%, t -2.47). |
| Does shorting Bitcoin instead work? | Not significantly: none of the ten long-minus-Bitcoin spreads is significant in 2014-2018, where the paper has five significant at 5%. The price-sort estimates are close to the paper's, but those tests need about 6% to see them; the momentum estimates are lower. |
| Do the ten survive multiple testing in the paper's sample? | None does, under either BH-FDR or Romano-Wolf. |
| Out of sample (Aug 2020-Nov 2026)? | Size is gone from value-weighted portfolios: -0.1% a week (t -0.43), where the test would catch anything above 0.9% (with equal weights small coins still win, t -2.76). 1-, 4- and 1-to-4-week momentum stay significant at 47-61% of the paper's spreads; 2- and 3-week momentum do not. The momentum factor earns 1.38% a week (t 3.09), or 1.02% (t 1.96) without the spike filter. |
| Can you trade it? | Only at the margin. 4-week momentum earns 1.05% a week gross (t 2.06). On fees alone it nets 0.98% (t 1.91; Newey-West t 2.10); with a 10 bp half-spread and funding, 0.77% (t 1.51; Newey-West 1.65). Size earns nothing significant even before costs. |

Momentum is the one effect that lasts after the paper, in larger coins and value-weighted portfolios. Across all coins its strength depends on the spike filter, and it reverses with equal weights; among tradable coins it does not depend on the filter but clears costs only at the margin. The specific 3-week horizon is not special, and size was a 2017 small-coin effect.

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
- **t-stats:** plain t-stats of the weekly returns (mean over its standard error), as in the paper. The tradable test (T8) also gives Newey-West t-stats with 4 lags.

**T2. The ten long-short strategies: weekly return (t-stat)**

| Strategy | Paper, 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|---|
| Size (market cap) | -3.4% (-2.56) | -2.0% (-2.09) | -1.6% (-2.18) | -0.1% (-0.43) |
| Price | -3.9% (-2.42) | -3.7% (-1.72) | -2.6% (-1.58) | -0.5% (-0.76) |
| Max daily price | -4.1% (-2.48) | -4.0% (-1.83) | -2.8% (-1.68) | -0.4% (-0.67) |
| 1-week momentum | 2.7% (1.99) | 2.2% (1.41) | 2.1% (1.74) | 1.3% (2.18) |
| 2-week momentum | 3.3% (2.44) | 4.0% (2.62) | 3.7% (3.08) | 0.9% (1.19) |
| 3-week momentum | 4.1% (2.74) | 1.7% (1.21) | 1.8% (1.61) | 1.2% (1.56) |
| 4-week momentum | 2.5% (2.00) | 2.3% (1.73) | 2.2% (2.04) | 1.5% (2.45) |
| 1-to-4-week momentum | 2.3% (slides) | 0.9% (0.62) | 0.7% (0.60) | 1.4% (2.47) |
| Dollar volume | -3.2% (-2.02) | -3.9% (-1.05) | -2.5% (-0.90) | 0.6% (1.73) |
| Volatility of dollar volume | -3.0% (-2.27) | -0.5% (-0.26) | 0.1% (0.05) | 0.7% (1.81) |

All 26 sorts are in the appendix (A1).

**What replicates:**
- **Size:** the spread holds at -2.0% a week with t -2.09, against the paper's -3.4% and t -2.56.
- **2-week momentum:** 4.0% a week (t 2.62) against the paper's 3.3%.

**What doesn't, or can't be told:**
- **3-week momentum,** the horizon the factor is built on, gives less than half the paper's spread, though the gap is within this test's noise (section 4).
- **Price-level sorts:** the price and max daily price spreads come back at about the paper's size, but with t-stats of -1.72 and -1.83 they are not significant, and section 4 shows these tests need about a 6% premium to be reliable.
- **The two volume sorts** give t-stats of -1.05 and -0.26, against the paper's -2.02 and -2.27.

**Momentum in large coins.** The paper splits coins at the median market cap each week and sorts on 3-week momentum inside each half. It reports 4.2% a week above the median (significant) and 0.6% below (not significant), and concludes that crypto momentum, unlike stock momentum, lives in large coins.

**T2b. 3-week momentum inside each half of the size distribution: weekly return (t-stat)**

| Size half | Paper, 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|---|
| Above median | 4.2% (significant) | 1.7% (1.22) | 1.7% (1.56) | 1.5% (2.75) |
| Below median | 0.6% (not significant) | -1.5% (-0.61) | -2.3% (-1.27) | -1.1% (-2.47) |

The direction matches, but in the paper's own sample the above-median spread is not significant. With a standard error of 1.4% that test needs 3.8% to be reliable and the paper's 4.2% sits 1.8 standard errors away, so the claim is neither confirmed nor ruled out there. After 2020 it holds: momentum is significant in larger coins and reverses in smaller ones.

**T3. The three factors: weekly mean (t-stat)**

| Factor | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |
|---|---|---|---|
| CMKT | 1.2% (1.69) | 1.2% (2.11) | 0.7% (1.47) |
| CSMB | 1.7% (1.91) | 1.3% (1.84) | -0.1% (-0.34) |
| CMOM | 1.8% (1.43) | 1.6% (1.65) | 1.4% (3.09) |

**T4. Alpha left after the three-factor model (t-stat)**

| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |
|---|---|---|---|
| Size (market cap) | -0.6% (-1.09) | -0.6% (-1.39) | -0.2% (-2.17) |
| 1-week momentum | 1.6% (1.15) | 1.6% (1.45) | 0.3% (0.65) |
| 2-week momentum | 2.5% (1.90) | 2.4% (2.32) | -0.9% (-1.67) |
| 3-week momentum | 0.1% (0.13) | 0.4% (0.57) | -0.7% (-1.74) |
| 4-week momentum | 1.5% (1.29) | 1.4% (1.51) | 0.0% (0.12) |

The three-factor model leaves no significant alpha in 2014-2018, as the paper says. Three points:
- **Much of that spanning is mechanical:** CSMB is itself a market-cap sort, and CMOM is itself a 3-week momentum sort, so each "explains" a strategy it overlaps with by construction. The size sort on CSMB has an R² of 0.67 in 2014-2018 and 0.90 after 2020.
- **There is little to explain:** in 2014-2018 eight of the ten strategies, and CSMB and CMOM themselves, are not significant on their own.
- **Two alphas survive:** 2-week momentum keeps a significant alpha through July 2020 (2.4%, t 2.32), and after 2020 the size strategy keeps a small one (-0.2% a week, t -2.17).

**The momentum factor's in-sample strength is early.** CMOM earns 3.37% a week in 2014-2016 (t 2.13), then -0.55% in 2017-2018 (t -0.27) and 0.13% from 2017 to July 2020 (t 0.10).

## 2. Audit

**The 3-week horizon was chosen in sample.** The working paper says CMOM uses 3-week momentum "because it generates the largest long-short spread in the data," a pick made from eight horizons. With that search counted, the Deflated Sharpe Ratio, the probability that 3-week momentum's Sharpe ratio beats the best of eight horizons with no skill, is 0.09 in 2014-2018 and 0.13 to July 2020. It is computed on this review's returns, where 3-week momentum is not the best horizon, so it says the pick does not hold up in this data; it does not measure how much the paper's own number was inflated.

**T6. After correcting for the number of tests (26 sorts)**

| Sample | Significant at 5%, one at a time | Survive BH-FDR | Survive Romano-Wolf | Clear t > 3 (Harvey-Liu-Zhu) | Deflated Sharpe, 3-week momentum |
|---|---|---|---|---|---|
| 2014-2018 | Size, 2-week momentum, return volatility | none | none | none | 0.09 |
| 2014-Jul 2020 | Size, 2-week and 4-week momentum, return volatility | none | none | 2-week momentum | 0.13 |
| Aug 2020-Nov 2026 | Coin age, 1-, 4-week and 1-to-4-week momentum, return volatility | Coin age | none | Coin age | 0.53 |

The 26 sorts are the draft's 25 plus 1-to-4-week momentum from the slides. Romano-Wolf uses a 4-week block bootstrap with 5,000 draws, on the weeks where all 26 series exist (163 of 260 in 2014-2018 and 245 of 342 to July 2020, because 100-week momentum starts late). Harvey, Liu and Zhu (2016) argue that a new factor should clear t > 3, given how many have been tried.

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
- **Momentum:** it goes the other way, rising to t 2.89 for 4-week momentum with a $10M floor, and it reverses with equal weights.
- **Stablecoins** barely matter before mid-2020 (the last column). The paper does not mention stablecoins, and this review's replication keeps them.

**Dead coins barely matter.** Coins usually fall below the $1M floor long before their data stops. Counting a coin's last week as -100% instead of its last price changes no t-stat by more than 0.10.

**Points the paper does not state:**
- **Dead-coin returns:** how it treats the week a coin disappears.
- **Vendor errors:** whether it filters them. The filter used here removes 0.8% of CoinGecko's coin-days, most of them price spikes that reverse within two weeks; the clearest cases are absurd prints (a price of 2.9e152 dollars, or a market cap above Bitcoin's) and coins that change units overnight (one coin's price rose about 6,700 times in a day while its market cap stayed near $1.2M). This review removes them with five stated rules listed in the Data notes, because without a filter a handful of bad rows dominate the value-weighted portfolios.

## 3. Out of sample, August 2020-November 2026

The new data has six years of weekly returns and about 2,400 coins a week, against about 250 a week in the paper's 2014-2018 window.

**Stablecoins are left out from August 2020 on.** By then about 120 stablecoins a week sat above the $1M floor (624 of the 696 on the list, 5% of the coin-weeks). A coin pegged to the dollar earns about 0% a week, so after a falling market it ranks as a "winner", and value weights make it heavy: Tether sat in the 2-week momentum winner quintile in 57 of the 329 weeks and held a median 38% of it, turning that much of the long leg into cash. Every result in this section and in section 5 excludes them. The list is CoinGecko's stablecoin category plus a price rule (median price within 5% of $1 and median weekly move under 1%). The last column of T7b shows the results with them kept.

**T7b. Sensitivity checks, t-stats, Aug 2020-Nov 2026**

| Strategy | Base | $10M floor | Equal weight | Terciles | Returns capped 1/99% | Dead coins -100% | Stablecoins kept |
|---|---|---|---|---|---|---|---|
| Size | -0.43 | 2.10 | -2.76 | 0.25 | 4.79 | -0.36 | -0.54 |
| 2-week momentum | 1.19 | 2.39 | -1.89 | 3.92 | 3.36 | 1.19 | 2.03 |
| 3-week momentum | 1.56 | 2.72 | -2.13 | 3.73 | 3.68 | 1.56 | 1.73 |
| 4-week momentum | 2.45 | 2.60 | -1.31 | 3.77 | 3.78 | 2.45 | 2.94 |
| 1-to-4-week momentum | 2.47 | 2.34 | 2.43 | 2.37 | 3.94 | 2.47 | 2.46 |

**Results on the new data:**
- **Size:** -0.1% a week (t -0.43) at base, and with extreme returns capped or above a $10M floor it reverses as big coins beat small ones (t 4.79 and 2.10).
- **Momentum:** 1-, 4- and 1-to-4-week momentum are significant (t 2.18, 2.45 and 2.47); 2- and 3-week momentum are not (t 1.19 and 1.56). With terciles or capped returns every horizon is significant, and the momentum factor CMOM earns 1.38% a week (t 3.09).
- **Equal weights reverse it:** small coins beat big ones (size t -2.76) and momentum turns negative (1-week t -2.90, 3-week t -2.13), so the value-weighted results describe the larger coins.
- **Stablecoins inflated momentum:** keeping them raises 2-week momentum from t 1.19 to 2.03 and 4-week from 2.45 to 2.94.
- **Coin age:** older coins beat younger ones by 1.4% a week (t 3.31). It is the only sort to survive BH-FDR and to clear t > 3, though not Romano-Wolf; the paper found nothing for it.

**The authors' own exchange test.** The slides repeat the sorts using only coins with a USD pair on Kraken, Coinbase or Bitfinex. There, size is not significant and momentum is. This review rebuilds that test point in time, keeping a coin only in weeks when one of the three exchanges' own daily history shows it trading against USD.

**T5. Coins with a USD pair on Kraken, Coinbase or Bitfinex that day**

| Strategy | Authors (slides, to Jun 2019) | Ours, 2014-Jun 2019 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|---|
| Size (market cap) | -2.2% | -1.5% (-0.54) | -1.3% (-0.61) | -0.2% (-0.46) |
| 1-week momentum | 6.1% | 1.0% (0.49) | 1.4% (0.92) | 0.3% (0.65) |
| 2-week momentum | 5.3% | 2.8% (1.83) | 2.7% (2.30) | 1.0% (1.89) |
| 3-week momentum | 4.0% | 2.3% (1.32) | 2.2% (1.72) | 0.6% (1.20) |
| 4-week momentum | 4.6% | 2.3% (1.30) | 1.9% (1.50) | 0.7% (1.34) |

Size is insignificant here too, as in the slides. To June 2019, the slides' own window, none of the five is significant (2-week momentum 2.8% a week, t 1.83, with 34 coins a week); to July 2020 only 2-week momentum is (t 2.30), with momentum returns at a quarter to just over half of the slides' numbers. The subset averages only 43 coins a week before mid-2020, fewer than the 106-coin tradable universe in T11, where even a 4% premium is caught only 83% of the time. After 2020 none of the five is significant.

**The full-universe momentum results depend on cleaning.** Rule R3 removes prices that jump more than 5x and come back within 14 days. Most of these are vendor errors (one coin's price sat 100,000 times too low for nine days), but some may be real pump-and-dumps, and dropping those helps momentum.

**T10. With and without rule R3 (t-stats, except the last column, which is the net weekly return)**

| Strategy | 2014-Jul 2020, with / without | Aug 2020-Nov 2026, with / without | Tradable gross, with / without | Tradable net (fees + 10 bp), with / without |
|---|---|---|---|---|
| Size | -2.18 / -2.63 | -0.43 / -1.40 | 0.76 / 1.07 | 0.45% / 0.64% |
| 1-week momentum | 1.74 / 0.82 | 2.18 / 0.60 | 0.44 / 0.40 | -0.30% / -0.32% |
| 2-week momentum | 3.08 / 1.98 | 1.19 / -0.01 | 1.71 / 1.57 | 0.50% / 0.46% |
| 3-week momentum | 1.61 / 0.61 | 1.56 / 0.63 | 1.62 / 1.53 | 0.47% / 0.43% |
| 4-week momentum | 2.04 / 1.62 | 2.45 / 1.23 | 2.06 / 2.06 | 0.77% / 0.78% |
| 1-to-4-week momentum | 0.60 / 1.07 | 2.47 / 2.72 | 0.76 / 0.72 | 0.04% / 0.02% |

Without R3, size gets stronger and short-term momentum weaker across all coins. Inside the tradable universe of section 5 the rule barely moves momentum, since coins listed on major exchanges rarely carry these prints, though size's net return rises from 0.45% to 0.64%. After 2020, only 1-to-4-week momentum, which skips the latest week, holds in the full universe either way, and the momentum factor falls from 1.38% a week (t 3.09) to 1.02% (t 1.96) without the rule.

## 4. Could these tests have seen it?

A test that finds nothing is only informative if it could have found something. So the same pipeline was run on the real panel with a random score in place of each characteristic, 500 times per sample, to count false positives. It was run again 200 times per size with a known weekly premium planted in the real returns (top quintile of the random score +half, bottom quintile -half), to count how often the premium is caught.

**T11. Controls on the real panel**

| Universe | Sample | Coins a week | False positives (target 5%) | Caught at 1%/wk | 2%/wk | 3%/wk | 4%/wk |
|---|---|---|---|---|---|---|---|
| All coins | 2014-2018 | 251 | 6.8% | 10% | 42% | 69% | 88% |
| All coins | 2014-Jul 2020 | 362 | 4.4% | 18% | 59% | 88% | 96% |
| All coins | Aug 2020-Nov 2026 | 2,356 | 4.8% | 90% | 100% | 100% | 100% |
| Tradable | 2014-Jul 2020 | 106 | 5.6% | 11% | 33% | 66% | 83% |
| Tradable | Aug 2020-Nov 2026 | 472 | 6.2% | 81% | 100% | 100% | 100% |

False positives sit between 4% and 7%, close to 5% given that 500 runs carry a sampling error of about 1 percentage point, so the pipeline does not invent effects. Power is the problem in the paper's own sample, where a 3% weekly premium is caught only 69% of the time. The paper's significant spreads of 2.5-4.1% at t 2.0-2.7 sit right at that edge, which is where reported effects come out inflated, because only the draws that happened to land high cleared the bar.

A random score has calmer quintiles than a size sort, whose bottom quintile holds the most volatile coins, so each real strategy needs its own figure. Planted premiums are caught 80% of the time at about 2.8 standard errors of the strategy's own weekly spread, and the simulation, read off the planted-premium grid by linear interpolation, matches that rule within 0.6 percentage points in every full-universe window (0.92% by the rule vs 0.91% simulated after 2020).

**T12. Smallest weekly premium each test catches 80% of the time**

| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 | Paper's spread |
|---|---|---|---|---|
| Size | 2.7% | 2.1% | 0.9% | -3.4% |
| Price | 6.1% | 4.7% | 1.8% | -3.9% |
| Max daily price | 6.1% | 4.7% | 1.8% | -4.1% |
| 1-week momentum | 4.4% | 3.4% | 1.6% | 2.7% |
| 2-week momentum | 4.2% | 3.3% | 2.2% | 3.3% |
| 3-week momentum | 4.0% | 3.2% | 2.1% | 4.1% |
| 4-week momentum | 3.7% | 3.0% | 1.7% | 2.5% |
| 1-to-4-week momentum | 4.0% | 3.1% | 1.6% |  |
| Dollar volume | 10.4% | 7.9% | 1.0% | -3.2% |
| Volatility of dollar volume | 5.4% | 4.1% | 1.1% | -3.0% |

**How each verdict reads against these thresholds:**
- **Size after 2020:** the test would catch any premium above 0.9% a week and finds -0.1%, so the paper's 3.4% is ruled out.
- **Momentum after 2020:** 1-, 2- and 3-week momentum come in 2.5 to 4.0 standard errors below the paper's spreads, so those are ruled out at the published size; 4-week momentum is 1.7 standard errors below and could still match the paper's 2.5%.
- **Price and the two volume sorts in the paper's sample:** these tests need 5-10% premiums to be reliable, so failing to replicate them says little either way.
- **Tradable coins before 2020:** even a 4% premium is caught only 83% of the time, and no claim in this review rests on that window.

## 5. The one change: trade only what was tradable

Of the 1,797 coins (stablecoins excluded) in the 2018 $1M universe, only 208 ever traded on Binance, Kraken, Bitfinex or Coinbase. The rebuilt test therefore keeps a coin in a formation week only if it traded that day with positive volume on one of those four, against USD, a stablecoin or BTC. Stablecoins themselves are left out, as in section 3.

**How the trade works:**
- **Long leg:** spot.
- **Short leg:** Binance USD-M perpetuals, only where one existed that day, paying or earning funding; in a week with no shortable coin in the bad quintile the short is the Bitcoin perp, and before that perp existed the long-short is not computed.
- **Costs:** assumed base-tier taker fees, held constant (Binance 0.10% spot and 0.05% perp, Bitfinex 0.20%, Kraken 0.26%, Coinbase 0.50%), plus a half-spread.

**The spread assumption:**
- **Measured:** spreads estimated from Binance perp trades, as the price change when the aggressor side switches within a second (75 coin-months covering 63 coins in June 2021, 2023 and 2025, each read from the first block of about a million trades in the month's file, hours for liquid coins and days for thin ones), have a median half-spread of 1.4 bp and a maximum of 7.1 bp.
- **Estimated:** an estimator built from daily high/low/close candles (Abdi and Ranaldo, 2017) puts 73 of those 75 samples at a median of 101 bp, about 70 times the trade-based figure.
- **Used here:** 10 bp, applied to both legs, with fees only and the daily-candle estimate reported beside it. The check covers perpetuals only; spot altcoins on Kraken, Coinbase and Bitfinex usually trade wider, so 10 bp may be light for the long leg, which the break-even cost lets a reader judge.

Binance's perps started in September 2019, so before mid-2020 a perp short in the bad quintile existed in only 10-14% of weeks (weeks shorting the Bitcoin perp instead are not counted). The tradable long-short test is therefore reported for the new-data window, August 2020 to November 2026, where a perp short existed in every week and the long leg held about 94 coins.

**T8. Tradable universe, Aug 2020-Nov 2026, weekly**

| Strategy | Gross (t; Newey-West t) | Turnover per week | Break-even cost per side | Net: fees only (t; Newey-West t) | Net: fees + 10 bp half-spread (t; Newey-West t) | Net: fees + daily-bar spread estimate |
|---|---|---|---|---|---|---|
| Size | 0.31% (0.76; 0.64) | 0.23 | 1.35% | 0.47% (1.14; 0.94) | 0.45% (1.08; 0.90) | 0.15% |
| Price | 0.40% (0.72; 0.56) | 0.11 | 3.62% | 0.59% (1.05; 0.80) | 0.58% (1.03; 0.78) | 0.45% |
| Max daily price | 0.42% (0.73; 0.57) | 0.11 | 4.00% | 0.61% (1.04; 0.80) | 0.60% (1.03; 0.79) | 0.48% |
| 1-week momentum | 0.22% (0.44; 0.48) | 3.47 | 0.06% | 0.05% (0.10; 0.10) | -0.30% (-0.58; -0.62) | -3.55% |
| 2-week momentum | 0.89% (1.71; 1.82) | 2.72 | 0.33% | 0.78% (1.49; 1.52) | 0.50% (0.97; 0.98) | -2.01% |
| 3-week momentum | 0.81% (1.62; 1.67) | 2.42 | 0.33% | 0.71% (1.42; 1.41) | 0.47% (0.93; 0.92) | -1.74% |
| 4-week momentum | 1.05% (2.06; 2.36) | 2.09 | 0.50% | 0.98% (1.91; 2.10) | 0.77% (1.51; 1.65) | -1.11% |
| 1-to-4-week momentum | 0.36% (0.76; 0.80) | 2.44 | 0.15% | 0.28% (0.59; 0.61) | 0.04% (0.08; 0.08) | -2.16% |
| Dollar volume | -0.17% (-0.58; -0.50) | 0.53 | -0.31% | -0.09% (-0.33; -0.27) | -0.15% (-0.51; -0.42) | -0.68% |
| Volatility of dollar volume | -0.24% (-0.77; -0.65) | 0.80 | -0.30% | -0.23% (-0.73; -0.59) | -0.31% (-0.99; -0.80) | -1.10% |

**Reading T8:**
- **Funding:** net can exceed gross for size because the perp shorts earned funding.
- **Break-even cost:** the cost per unit traded, one side, that would wipe out the gross return.
- **Momentum clears costs only at the margin:** 4-week momentum is significant gross (t 2.06, Newey-West 2.36) and breaks even at 0.50% per side, above realistic costs. Net of fees alone its t-stat is 1.91 (Newey-West 2.10); with the 10 bp half-spread it is 1.51 (Newey-West 1.65). 2-week momentum is not significant even gross (t 1.71).
- **1-week momentum** turns over 3.5 times a week and breaks even at 0.06%.
- **Size** earns 0.31% a week before costs (t 0.76), leaving nothing to trade.

**Long the good quintile, short Bitcoin.** Most coins could not be shorted, so the paper also reports each strategy as long the good quintile and short Bitcoin (its Table 12), and says the results are "qualitatively similar."

**T2c. Long the good quintile, short Bitcoin: weekly return (t-stat), gross**

| Strategy | Paper, draft 2014-2018 | Ours, 2014-2018 | Caught 80% of the time, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|---|---|
| Size | 3.4% (2.42) | 2.0% (1.93) | 2.9% | 1.5% (1.88) | 0.0% (0.13) |
| Price | 3.9% (2.29) | 3.7% (1.65) | 6.2% | 2.5% (1.46) | 0.4% (0.65) |
| Max daily price | 4.0% (2.36) | 3.9% (1.75) | 6.2% | 2.7% (1.56) | 0.4% (0.56) |
| 1-week momentum | 0.9% (0.69) | 0.2% (0.16) | 3.9% | 0.3% (0.26) | 0.1% (0.19) |
| 2-week momentum | 1.8% (1.50) | 1.4% (1.01) | 3.9% | 1.4% (1.31) | 0.1% (0.30) |
| 3-week momentum | 3.0% (2.25) | 0.9% (0.81) | 3.2% | 0.9% (0.98) | 0.2% (0.36) |
| 4-week momentum | 1.4% (1.20) | 1.2% (0.97) | 3.5% | 1.0% (0.97) | 0.2% (0.53) |
| 1-to-4-week momentum |  | 0.4% (0.36) | 3.0% | -0.1% (-0.11) | -0.2% (-0.54) |
| Dollar volume | 3.2% (1.90) | 3.9% (1.05) | 10.4% | 2.5% (0.87) | -0.7% (-1.77) |
| Volatility of dollar volume | 3.0% (2.11) | 0.5% (0.25) | 5.3% | -0.2% (-0.12) | -0.8% (-1.86) |

Five of the paper's nine are significant at 5%; none of this review's is, in any window. For the two price sorts and dollar volume the 2014-2018 estimates are close to the paper's, but those tests need 6-10% to be reliable; the momentum estimates are below the paper's.

**T9. Factors you could trade, Aug 2020-Nov 2026 (weekly mean, t, annual Sharpe)**

| Factor | Paper construction | Tradable, gross | Tradable, net of costs |
|---|---|---|---|
| CSMB | -0.10% (-0.34, -0.13) | 0.24% (0.60, 0.24) | 0.40% (0.97, 0.39) |
| CMOM | 1.38% (3.09, 1.23) | 0.98% (2.27, 0.90) | 0.74% (1.71, 0.68) |
| CMKT | 0.68% (1.47, 0.58) | 0.72% (1.54, 0.61) | |

About 30% of the paper-style momentum factor is lost to the tradable filter, and costs take a quarter of what is left, leaving a net factor at t 1.71.

## Limitations

- **No CoinMarketCap check.** The paper used CoinMarketCap; this review uses CoinGecko only. The coin counts in T1 are the only bound on how much the vendor matters.
- **Kraken's history lacks early deaths.** Kraken's downloadable daily file has no pair that stopped trading before 2022, so coins that left Kraken earlier are missing from the exchange test (T5) before 2020.
- **Wash trading.** Reported exchange volume in 2018-2019 was heavily inflated by wash trades (Cong, Li, Tang and Yang, 2023), so the two volume sorts inherit that noise.
- **Fees and the stablecoin list are not as of each date.** Fees are fixed base-tier taker rates (Kraken 0.26%, Coinbase 0.50%), lower than the entry tiers both exchanges list today; the stablecoin list is today's.
- **The factor file starts in 2017.** The weekly factor series behind T9 starts in January 2017.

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
- **Stablecoins:** CoinGecko's current stablecoin category plus a price rule (median price within 5% of $1 and median absolute weekly return under 1%); 696 ids in all. Excluded from August 2020 on (section 3).

## Questions for the authors

1. What return does a coin get in the week it disappears from CoinMarketCap?
2. Were CoinMarketCap prints cleaned for vendor errors before sorting, and how?

## Appendix

**A1. All 26 long-short sorts: weekly return (t-stat)**

| Sort | Paper, 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |
|---|---|---|---|---|
| Size (market cap) | -3.4% (-2.56) | -2.0% (-2.09) | -1.6% (-2.18) | -0.1% (-0.43) |
| Price | -3.9% (-2.42) | -3.7% (-1.72) | -2.6% (-1.58) | -0.5% (-0.76) |
| Max daily price | -4.1% (-2.48) | -4.0% (-1.83) | -2.8% (-1.68) | -0.4% (-0.67) |
| Coin age | -0.5% (-0.36) | 0.3% (0.21) | 0.3% (0.24) | 1.4% (3.31) |
| 1-week momentum | 2.7% (1.99) | 2.2% (1.41) | 2.1% (1.74) | 1.3% (2.18) |
| 2-week momentum | 3.3% (2.44) | 4.0% (2.62) | 3.7% (3.08) | 0.9% (1.19) |
| 3-week momentum | 4.1% (2.74) | 1.7% (1.21) | 1.8% (1.61) | 1.2% (1.56) |
| 4-week momentum | 2.5% (2.00) | 2.3% (1.73) | 2.2% (2.04) | 1.5% (2.45) |
| 1-to-4-week momentum | 2.3% (slides) | 0.9% (0.62) | 0.7% (0.60) | 1.4% (2.47) |
| 8-week momentum | 0.6% (0.42) | -0.7% (-0.46) | -0.6% (-0.52) | 0.2% (0.26) |
| 16-week momentum | 0.4% (0.31) | -0.6% (-0.42) | -0.5% (-0.45) | 0.3% (0.42) |
| 50-week momentum | -0.8% (-0.76) | -2.2% (-1.75) | -1.4% (-1.53) | 0.7% (1.52) |
| 100-week momentum | -1.1% (-0.80) | -7.5% (-1.87) | -5.0% (-1.86) | -0.2% (-0.46) |
| Volume | -0.2% (-0.17) | 1.1% (0.53) | 0.8% (0.52) | 0.1% (0.20) |
| Dollar volume | -3.2% (-2.02) | -3.9% (-1.05) | -2.5% (-0.90) | 0.6% (1.73) |
| Scaled volume | -1.6% (-1.33) | -2.0% (-0.77) | -1.2% (-0.60) | -0.1% (-0.17) |
| Beta | -1.3% (-1.26) | -1.4% (-0.72) | -0.9% (-0.63) | 0.3% (0.57) |
| Beta squared | -1.2% (-1.19) | -2.3% (-1.24) | -1.5% (-1.12) | 0.1% (0.23) |
| Idiosyncratic volatility | 0.9% (0.68) | 2.6% (0.66) | 1.4% (0.50) | -1.1% (-1.62) |
| Return volatility | -1.7% (-1.24) | -2.8% (-1.99) | -2.5% (-2.26) | -1.5% (-2.32) |
| Return skewness | 0.5% (0.38) | -0.8% (-0.65) | -0.2% (-0.19) | -0.5% (-1.21) |
| Return kurtosis | 0.6% (0.65) | -0.9% (-0.78) | -0.7% (-0.74) | -0.4% (-0.92) |
| Max daily return | -0.6% (-0.44) | -2.0% (-1.39) | -1.6% (-1.43) | -0.8% (-1.41) |
| Price delay | -0.1% (-0.16) | 2.1% (0.97) | 1.1% (0.69) | 0.4% (1.03) |
| Volatility of dollar volume | -3.0% (-2.27) | -0.5% (-0.26) | 0.1% (0.05) | 0.7% (1.81) |
| Amihud illiquidity | 2.6% (1.48) | -0.2% (-0.11) | -0.6% (-0.42) | -0.7% (-1.45) |

## Reproduce

Code and the derived weekly factor series are available on request. Every table above comes from `review_tables.py`, run on the result files of one run (`run_stables_fix.sh` after the panel steps of `run_full.sh`); counts quoted in the text come from `facts.py`.

## References

- Abdi, F., and A. Ranaldo (2017). A Simple Estimation of Bid-Ask Spreads from Daily Close, High, and Low Prices. *Review of Financial Studies* 30(12), 4437-4480.
- Bailey, D. H., and M. López de Prado (2014). The Deflated Sharpe Ratio. *Journal of Portfolio Management* 40(5), 94-107.
- Benjamini, Y., and Y. Hochberg (1995). Controlling the False Discovery Rate. *Journal of the Royal Statistical Society, Series B* 57(1), 289-300.
- Cong, L. W., X. Li, K. Tang and Y. Yang (2023). Crypto Wash Trading. *Management Science* 69(11), 6427-6454.
- Harvey, C. R., Y. Liu and H. Zhu (2016). ... and the Cross-Section of Expected Returns. *Review of Financial Studies* 29(1), 5-68.
- Liu, Y., A. Tsyvinski and X. Wu (2022). Common Risk Factors in Cryptocurrency. *Journal of Finance* 77(2), 1133-1177.
- Romano, J. P., and M. Wolf (2005). Stepwise Multiple Testing as Formalized Data Snooping. *Econometrica* 73(4), 1237-1282.
