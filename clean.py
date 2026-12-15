"""Vendor-error filter for the CoinGecko daily panel. Applied once, before anything else; counts are logged.

R1  Market cap above Bitcoin's market cap that day (any coin but bitcoin) -> market cap set missing.
    No coin has ever been larger than Bitcoin, so these are unit/supply errors.
R2  Price and market cap disagree: on a day where log(price change) and log(market-cap change) differ by more than
    log(10), one of the two is broken (e.g. compound-usdt 2022-06-17: price 2.9e152, market cap unchanged).
    Both are set missing for that coin-day.
R3  Spike that reverses: price moves by more than 5x in a day and comes back within 1.5x of the pre-spike level
    within 7 days -> price and market cap set missing on the spike days. This rule uses up to 7 days of later data,
    which is acceptable only because it removes prints the vendor itself never traded on; it is reported, and a
    robustness run without R3 is in the write-up.
"""
import numpy as np, pandas as pd


def apply(d: pd.DataFrame, use_r3=True):
    d = d.sort_values(['coin_id', 'date']).reset_index(drop=True)
    log = {}
    btc = d[d.coin_id == 'bitcoin'].set_index('date').market_cap
    r1 = (d.coin_id != 'bitcoin') & (d.market_cap > d.date.map(btc))
    d.loc[r1, 'market_cap'] = np.nan; log['R1_mcap_above_btc'] = int(r1.sum())
    g = d.groupby('coin_id', sort=False)
    consec = (d.date - g.date.shift()).dt.days == 1
    lp = np.log(d.price); lm = np.log(d.market_cap)
    dp = lp - g.price.shift().pipe(np.log); dm = lm - g.market_cap.shift().pipe(np.log)
    r2 = consec & (np.abs(dp - dm) > np.log(10))
    d.loc[r2, ['price', 'market_cap']] = np.nan; log['R2_price_mcap_disagree'] = int(r2.sum())
    if use_r3:
        lp = np.log(d.price); g = d.groupby('coin_id', sort=False)
        prev = g.price.shift().pipe(np.log)
        jump = consec & (np.abs(lp - prev) > np.log(5))
        bad = np.zeros(len(d), bool)
        idx = np.where(jump.values)[0]
        lpv = lp.values; prv = prev.values; cid = d.coin_id.values
        for i in idx:
            for k in range(1, 8):
                j = i + k
                if j >= len(d) or cid[j] != cid[i]: break
                if np.isfinite(lpv[j]) and abs(lpv[j] - prv[i]) < np.log(1.5):
                    bad[i:j] = True; break
        d.loc[bad, ['price', 'market_cap']] = np.nan; log['R3_spike_reverts_days'] = int(bad.sum())
    return d, log
