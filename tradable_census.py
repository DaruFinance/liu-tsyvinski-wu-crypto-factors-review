"""Coins with a traded USD/stable or BTC market on any venue, per year-end and per year, 2014-2020 (the paper's window)."""
import glob, pandas as pd, duckdb
F = '/mnt/f/ltw_2022'; STABLE = ('USD', 'USDT', 'UST', 'USDC', 'BUSD', 'TUSD', 'PAX', 'DAI')
def norm(b): return {'XBT': 'BTC', 'XDG': 'DOGE', 'DSH': 'DASH', 'DRK': 'DASH', 'IOT': 'IOTA', 'QTM': 'QTUM', 'BCC': 'BCH'}.get(b, b)
def split(p):
    p = p.replace(':', '').replace('-', '').replace('_', '')
    for q in sorted(STABLE + ('BTC', 'XBT'), key=len, reverse=True):
        if p.endswith(q) and len(p) > len(q): return norm(p[:-len(q)]), ('BTC' if q in ('BTC', 'XBT') else 'USD')
    return None, None
rows = []
def add(venue, d, pair, ts, vol, unit):
    d = d[d[vol] > 0]; b, q = zip(*d[pair].map(split)) if len(d) else ((), ())
    rows.append(pd.DataFrame({'venue': venue, 'coin': b, 'quote': q, 'day': pd.to_datetime(d[ts], unit=unit).dt.normalize().values}))
k = pd.read_parquet(f'{F}/kraken_spot_1d.parquet'); add('kraken', k, 'pair', 'time', 'volume', 's')
for v, pat, pc, tc, u in (('bitfinex', 'bitfinex_spot_1d', 'pair', 'ts_ms', 'ms'), ('coinbase', 'coinbase_spot_1d', 'product', 'time', 's'), ('binance_btc', 'binance_spot_btc_1d', 'symbol', 'open_time', 'ms')):
    fs = glob.glob(f'{F}/{pat}/*.parquet'); add(v, pd.concat([pd.read_parquet(f) for f in fs]), pc, tc, 'volume', u)
bu = duckdb.sql(f"select regexp_extract(filename,'spot_klines_1d/([^/]+)/',1) symbol, open_time, volume from read_parquet('/mnt/f/binance_dataset/1_full/spot_klines_1d/*/*.parquet', filename=true) where open_time < 1609459200000").df()
add('binance_usdt', bu, 'symbol', 'open_time', 'volume', 'ms')
d = pd.concat(rows).dropna(); d = d[(d.coin != 'BTC') | (d.quote == 'USD')]; d = d[~d.coin.isin(STABLE)]
d['y'] = d.day.dt.year; d = d[(d.y >= 2014) & (d.y <= 2020)]
out = pd.DataFrame({'any_day_in_year': d.groupby('y').coin.nunique()})
for v in d.venue.unique(): out[v] = d[d.venue == v].groupby('y').coin.nunique()
out['usd_pair_only'] = d[d.quote == 'USD'].groupby('y').coin.nunique()
ye = d[d.day.dt.month.eq(12) & d.day.dt.day.ge(25)]; out['traded_last_week_of_year'] = ye.groupby('y').coin.nunique()
out['paper_table1'] = pd.Series({2014: 109, 2015: 77, 2016: 155, 2017: 804, 2018: 1583})
print(out.fillna(0).astype(int).to_string()); out.to_csv(f'{F}/tradable_census_by_year.csv')
