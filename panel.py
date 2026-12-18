"""Weekly coin panel in Liu, Tsyvinski & Wu's convention, from the CoinGecko daily pull.

Conventions (paper, 2019 draft Section 2):
- 52 weeks a year: weeks 1-51 are 7 days, week 52 is the rest of the year (8 days, 9 in leap years).
- Weekly return = last close of week / last close of previous week - 1. Returns are NOT winsorized.
- Universe at formation week t: price, volume and market cap present on the last day of t, market cap > $1M.
- Non-return characteristics winsorized at 1%/99% each week (done in chars.py, after the universe filter).

CoinGecko's daily point stamped 00:00 UTC on day D is the snapshot at the START of D, i.e. the close of D-1.
So close_date = stamp - 1 day. CoinMarketCap (the paper's source) uses the day's close: same thing.

Market cap or price <= 0 is treated as MISSING (CoinGecko writes 0 and -1 where it has no value).
"""
import duckdb, numpy as np, pandas as pd, os, sys
from paths import DATA

F = DATA
OUT = os.environ.get('LTW_PANEL', f'{F}/panel')


def week_index(dates: pd.Series) -> pd.DataFrame:
    """Year, week number (1..52) and a global week id for each calendar date."""
    doy = dates.dt.dayofyear
    wk = np.minimum((doy - 1) // 7 + 1, 52)
    y = dates.dt.year
    return pd.DataFrame({'year': y.values, 'week': wk.values, 'wid': (y * 100 + wk).values})


def load_daily(limit_coins=None):
    c = duckdb.connect(); c.execute("set threads=4; set memory_limit='12GB'")
    q = f"""select coin_id, ts_ms, price, market_cap, volume, inactive
            from read_parquet('{F}/coingecko/daily/*.parquet')
            where ts_ms % 86400000 = 0"""
    d = c.execute(q).df()
    if limit_coins:
        keep = set(d.coin_id.drop_duplicates().sample(limit_coins, random_state=1)) | {'bitcoin'}   # BTC prices convert BTC-quoted pairs
        d = d[d.coin_id.isin(keep)]
    d['date'] = pd.to_datetime(d.ts_ms - 86400000, unit='ms')          # close date
    for k in ('price', 'market_cap'):
        d.loc[~(d[k] > 0), k] = np.nan
    d.loc[~(d.volume >= 0), 'volume'] = np.nan
    d = d.drop(columns='ts_ms').sort_values(['coin_id', 'date']).reset_index(drop=True)
    import clean, json
    d, log = clean.apply(d, use_r3=os.environ.get('LTW_NO_R3') != '1')
    print('vendor-error filter:', log); json.dump(log, open(f'{OUT}/clean_log.json', 'w'))
    return d


def build(limit_coins=None):
    os.makedirs(OUT, exist_ok=True)
    d = load_daily(limit_coins)
    d = d[(d.date >= '2013-12-01') & (d.date <= '2026-12-12')]
    w = week_index(d.date); d[['year', 'week', 'wid']] = w.values
    # daily simple return on consecutive calendar days only (a gap leaves NaN, never a multi-day jump)
    g = d.groupby('coin_id', sort=False)
    prev_date = g.date.shift(); prev_px = g.price.shift()
    d['ret_d'] = np.where((d.date - prev_date).dt.days == 1, d.price / prev_px - 1, np.nan)
    d['dollar_vol'] = d.volume            # CoinGecko total_volumes is already in USD
    d.to_parquet(f'{OUT}/daily_clean.parquet', index=False)

    # week calendar: last calendar day of each week id
    cal = pd.DataFrame({'date': pd.date_range('2013-12-01', '2026-12-12', freq='D')})
    cal[['year', 'week', 'wid']] = week_index(cal.date).values
    wend = cal.groupby('wid').date.max().rename('week_end').reset_index()
    wend['ndays'] = cal.groupby('wid').size().values
    # keep full weeks only (the data starts and ends mid-week): 7 days, or 365/366 - 357 for week 52
    full = np.where(wend.wid % 100 == 52, np.where(wend.week_end.dt.is_leap_year, 9, 8), 7)
    wend = wend[wend.ndays.values == full].reset_index(drop=True)
    wend['t'] = np.arange(len(wend))
    wend.to_parquet(f'{OUT}/weeks.parquet', index=False)

    # value on the LAST calendar day of the week (no carrying forward: missing on that day = missing)
    last = d.merge(wend[['wid', 'week_end']], on='wid')
    last = last[last.date == last.week_end][['coin_id', 'wid', 'price', 'market_cap', 'volume', 'inactive']]
    # coin's last observed price inside each week (used only for the delisting-week return)
    lastobs = d.dropna(subset=['price']).groupby(['coin_id', 'wid']).agg(px_lastobs=('price', 'last'), date_lastobs=('date', 'last')).reset_index()
    wk = last.merge(lastobs, on=['coin_id', 'wid'], how='outer').merge(wend[['wid', 't']], on='wid')
    wk = wk.sort_values(['coin_id', 't']).reset_index(drop=True)
    wk.to_parquet(f'{OUT}/weekly_raw.parquet', index=False)
    print('daily rows', len(d), 'coins', d.coin_id.nunique(), 'weekly rows', len(wk))


if __name__ == '__main__':
    build(int(sys.argv[1]) if len(sys.argv) > 1 else None)
