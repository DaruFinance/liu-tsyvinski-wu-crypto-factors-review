"""Stablecoin list = CoinGecko's current 'stablecoins' category (today's tags, not point in time)
UNION a price rule over each coin's own universe weeks: median price in [0.95, 1.05] USD and median |weekly return| < 1%.
The rule catches dead stablecoins the category no longer lists; gold/fiat-pegged tokens at other prices are not caught (stated)."""
import re, time, requests, pandas as pd
KEY = re.search(r'COINGECKO_API_KEY=["\']?([^\s"\']+)', open('/home/daru/.coingecko_key').read()).group(1)
S = requests.Session(); S.headers.update({'x-cg-pro-api-key': KEY, 'User-Agent': 'research-client'})
cat = set()
for page in range(1, 20):
    r = S.get('https://pro-api.coingecko.com/api/v3/coins/markets', params={'vs_currency': 'usd', 'category': 'stablecoins', 'per_page': 250, 'page': page}, timeout=60)
    r.raise_for_status(); x = r.json()
    if not x: break
    cat |= {c['id'] for c in x}; time.sleep(1)
w = pd.read_parquet('/mnt/f/ltw_2022/panel/weekly_last.parquet', columns=['coin_id', 'univ', 'price', 'ret_next'])
u = w[w.univ]
g = u.groupby('coin_id').agg(med_px=('price', 'median'), med_abs_ret=('ret_next', lambda s: s.abs().median()), weeks=('price', 'size'))
rule = set(g[(g.med_px.between(.95, 1.05)) & (g.med_abs_ret < .01) & (g.weeks >= 4)].index)
allc = sorted(cat | rule)
open('/home/daru/research_reviews/ltw_2022/stablecoins.txt', 'w').write('\n'.join(allc) + '\n')
print('category', len(cat), 'price rule', len(rule), 'both', len(cat & rule), 'union', len(allc), 'in universe', len(set(allc) & set(u.coin_id)))
