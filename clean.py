"""Vendor-error filter for the CoinGecko daily panel. Applied once, before anything else; counts are logged.

R1  Market cap above Bitcoin's market cap that day (any coin but bitcoin) -> market cap set missing.
    No coin has ever been larger than Bitcoin, so these are unit/supply errors.
R2  Price and market cap disagree: on a day where log(price change) and log(market-cap change) differ by more than
    log(10), one of the two is broken (e.g. compound-usdt 2022-06-17: price 2.9e152, market cap unchanged).
    Both are set missing for that coin-day.
R3  Spike that reverses (run first, on the raw prices): price is more than 5x away from the last valid price and comes
    back within 1.5x of that level within 14 days -> price and market cap set missing on the spike days. This rule uses up to 14 days of later data,
    which is acceptable only because it removes prints the vendor itself never traded on; it is reported, and a
    robustness run without R3 is in the write-up.
R4  (weekly, in chars.py) a weekly return is unusable when price and market cap moved > 10x apart, or the price moved
    > 100x with no market cap at the end of the week (token swaps, redenominations), or rose more than 100x in the week
    (price and market cap jumping together by hundreds of times overnight and staying there: unit changes, not trades).
    Unusable in every delisting variant.
"""
import numpy as np, pandas as pd


def r3_spikes(d, window_days=14):
    """Spike that reverses, on the raw series: a day whose price is > 5x away from the last valid price before it,
    with the price back within 1.5x of that level within `window_days`. Marks the whole excursion."""
    bad = np.zeros(len(d), bool)
    lp = np.log(d.price.values); dt = d.date.values.astype('datetime64[D]').astype(np.int64); cid = d.coin_id.values
    n = len(d); i = 1
    while i < n:
        # find previous valid row of the same coin
        j = i - 1
        while j >= 0 and cid[j] == cid[i] and not np.isfinite(lp[j]): j -= 1
        if j >= 0 and cid[j] == cid[i] and np.isfinite(lp[i]) and abs(lp[i] - lp[j]) > np.log(5) and dt[i] - dt[j] <= 3:
            k = i + 1
            while k < n and cid[k] == cid[i] and dt[k] - dt[i] <= window_days:
                if np.isfinite(lp[k]) and abs(lp[k] - lp[j]) < np.log(1.5):
                    bad[i:k] = True; i = k - 1; break
                k += 1
        i += 1
    return bad


def apply(d: pd.DataFrame, use_r3=True):
    d = d.sort_values(['coin_id', 'date']).reset_index(drop=True)
    log = {}
    btc = d[d.coin_id == 'bitcoin'].set_index('date').market_cap
    r1 = (d.coin_id != 'bitcoin') & (d.market_cap > d.date.map(btc))
    d.loc[r1, 'market_cap'] = np.nan; log['R1_mcap_above_btc'] = int(r1.sum())
    if use_r3:
        bad = r3_spikes(d)
        d.loc[bad, ['price', 'market_cap']] = np.nan; log['R3_spike_reverts_days'] = int(bad.sum())
    g = d.groupby('coin_id', sort=False)
    consec = (d.date - g.date.shift()).dt.days == 1
    dp = np.log(d.price) - np.log(g.price.shift()); dm = np.log(d.market_cap) - np.log(g.market_cap.shift())
    r2 = consec & (np.abs(dp - dm) > np.log(10))
    d.loc[r2, ['price', 'market_cap']] = np.nan; log['R2_price_mcap_disagree'] = int(r2.sum())
    return d, log


def weekly_return_ok(px0, px1, mc0, mc1):
    """R4, weekly: a return is unusable when price and market cap moved inconsistently (> 10x apart in log terms), the
    price moved more than 100x while the market cap is missing at the end (token swaps / redenominations), or the price
    rose more than 100x in the week (data breaks such as tominet Dec 2025, everscale May 2026)."""
    rp = np.log(px1 / px0); rm = np.log(mc1 / mc0)
    bad = (np.isfinite(rm) & (np.abs(rp - rm) > np.log(10))) | (~np.isfinite(rm) & (np.abs(rp) > np.log(100))) | (rp > np.log(101))
    return ~bad
