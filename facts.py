"""Counts quoted in the review's prose that are not in a table. Writes results/facts.md.
- stablecoins in the out-of-sample universe, and Tether's weight in the 2-week momentum winner quintile
- the 2018 universe against coins that ever traded on Binance, Kraken, Bitfinex or Coinbase (tradable_census.py output)
- the vendor-error filter counts (clean.py log) and the share of coin-days they touch
"""
import json, numpy as np, pandas as pd
from analysis import groups
from replicate_windows import ret_end
from universe import STABLES

P = '/mnt/f/ltw_2022/panel'; R = '/home/daru/research_reviews/ltw_2022/results'
out = ['# Facts quoted in the text', '']
w = pd.read_parquet(f'{P}/weekly_last.parquet', columns=['coin_id', 't', 'univ', 'r2_0', 'ret', 'market_cap'])
e = ret_end.reindex(w.t).values
oos = (e >= np.datetime64('2020-08-01')) & (e <= np.datetime64('2026-11-30'))
u = w[w.univ & oos]
st = u.coin_id.isin(STABLES)
out += [f'- Stablecoin list: {len(STABLES)} ids; {u[st].coin_id.nunique()} of them in the $1M universe at some point Aug 2020-Nov 2026.',
        f'- Stablecoin coin-weeks in that universe: {st.sum():,} of {len(u):,} ({st.mean():.1%}); {st.sum() / u.t.nunique():.0f} a week on average.']
s = u[u.r2_0.notna() & u.ret.notna()].copy()
s['g'] = s.groupby('t').r2_0.transform(lambda v: groups(v, 5))
s['wq'] = s.market_cap / s.groupby(['t', 'g']).market_cap.transform('sum')
q5 = s[(s.coin_id == 'tether') & (s.g == 5)]
out += [f'- Tether in the 2-week momentum winner quintile (with stablecoins kept): {len(q5)} of {s.t.nunique()} weeks; median weight there {q5.wq.median():.0%}; above half in {(q5.wq > .5).mean():.0%} of those weeks.']
c = pd.read_csv('/mnt/f/ltw_2022/tradable_census_by_year.csv', index_col=0)
out += [f"- 2018, stablecoins excluded: {int(c.loc[2018, 'coingecko_univ_1m']):,} coins in the $1M universe; {int(c.loc[2018, 'coingecko_univ_and_ever_on_these_venues']):,} of them ever traded on Binance, Kraken, Bitfinex or Coinbase."]
cl = json.load(open(f'{P}/clean_log.json'))
n_days = len(pd.read_parquet(f'{P}/daily_clean.parquet', columns=['coin_id']))
out += [f'- Vendor-error filter on daily data: {cl}; {sum(cl.values()):,} coin-days of {n_days:,} ({sum(cl.values()) / n_days:.1%}).']
open(f'{R}/facts.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
