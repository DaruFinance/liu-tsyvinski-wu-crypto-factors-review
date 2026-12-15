"""Coins (CoinGecko ids, via the price-checked ticker map) with a traded USD/stablecoin or BTC spot market, per year,
next to the CoinGecko $1M universe and the paper's Table 1. Point in time: a coin counts in a year if it had volume that year."""
import pandas as pd
P = '/mnt/f/ltw_2022/panel'
v = pd.read_parquet(f'{P}/venue_daily.parquet', columns=['venue', 'kind', 'pair', 'quote', 'date', 'volume'])
M = pd.read_parquet(f'{P}/venue_map.parquet')[['venue', 'kind', 'pair', 'coin_id']]
v = v[(v.kind == 'spot') & (v.volume > 0)].merge(M, on=['venue', 'kind', 'pair'])
stab = set(open('/home/daru/research_reviews/ltw_2022/stablecoins.txt').read().split())
v = v[~v.coin_id.isin(stab)]; v['y'] = v.date.dt.year
out = pd.DataFrame({'any_venue': v.groupby('y').coin_id.nunique()})
for x in ('kraken', 'bitfinex', 'coinbase', 'binance'): out[x] = v[v.venue == x].groupby('y').coin_id.nunique()
out['usd_pair_on_kraken_coinbase_bitfinex'] = v[v.venue.isin(['kraken', 'coinbase', 'bitfinex']) & (v.quote == 'USD')].groupby('y').coin_id.nunique()
w = pd.read_parquet(f'{P}/weekly_last.parquet', columns=['coin_id', 't', 'univ']); wk = pd.read_parquet(f'{P}/weeks.parquet')[['t', 'week_end']]
u = w[w.univ].merge(wk, on='t'); u = u[~u.coin_id.isin(stab)]
out['coingecko_univ_1m'] = u.groupby(u.week_end.dt.year).coin_id.nunique()
tr = set(v.coin_id)
out['coingecko_univ_and_ever_on_these_venues'] = u[u.coin_id.isin(tr)].groupby(u.week_end.dt.year).coin_id.nunique()
out['paper_table1'] = pd.Series({2014: 109, 2015: 77, 2016: 155, 2017: 804, 2018: 1583, 2019: 1064})
out = out.loc[2014:2026]; print(out.fillna(0).astype(int).to_string()); out.to_csv('/mnt/f/ltw_2022/tradable_census_by_year.csv')
