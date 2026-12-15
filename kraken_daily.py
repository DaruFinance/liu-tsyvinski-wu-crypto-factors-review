"""Daily candles only, read straight out of Kraken's zip (zip CRC is checked on read)."""
import zipfile, collections, pandas as pd
Z = '/mnt/f/kraken_ohlcvt/Kraken_OHLCVT_Full.zip'; OUT = '/mnt/f/ltw_2022/kraken_spot_1d.parquet'
z = zipfile.ZipFile(Z); n = [i for i in z.namelist() if i.endswith('.csv') and '__MACOSX' not in i]
print(len(n), 'csv files; intervals', collections.Counter(i.rsplit('_', 1)[1] for i in n))
print('sample', n[:3]); fr = []; empty = 0
for i in n:
    if not i.endswith('_1440.csv'): continue
    try: d = pd.read_csv(z.open(i), header=None, names=['time', 'open', 'high', 'low', 'close', 'volume', 'trades'])
    except pd.errors.EmptyDataError: empty += 1; continue
    d.insert(0, 'pair', i.split('/')[-1][:-9]); fr.append(d)
d = pd.concat(fr, ignore_index=True); print('empty', empty, 'dup', d.duplicated(['pair', 'time']).sum(), 'off-midnight', (d.time % 86400 != 0).sum(), 'nulls', d.isna().sum().sum())
d.to_parquet(OUT, index=False)
d['t'] = pd.to_datetime(d.time, unit='s'); end = d.t.max()
g = d.groupby('pair').t.agg(['min', 'max', 'size']); print(len(g), 'pairs', d.t.min().date(), end.date())
dead = g[g['max'] < end - pd.Timedelta(days=30)]; print('pairs that stopped trading >30d before end:', len(dead)); print('last year of dead pairs', dead['max'].dt.year.value_counts().sort_index().to_dict())
fiat = ('EUR', 'GBP', 'JPY', 'CAD', 'AUD', 'CHF', 'USD', 'USDT', 'USDC', 'DAI', 'KRW')
d['y'] = d.t.dt.year; d = d[d.volume > 0]
usd = d[d.pair.str.endswith('USD')].assign(b=lambda x: x.pair.str[:-3]); btc = d[d.pair.str.endswith(('XBT', 'BTC'))].assign(b=lambda x: x.pair.str[:-3])
for y in range(2013, 2021):
    a = set(usd[usd.y == y].b) - set(fiat); b = set(btc[btc.y == y].b) - set(fiat); print(y, 'USD coins', len(a), '| USD or BTC', len(a | b), sorted(a | b) if y < 2018 else '')
for c in ('NMC', 'XVN', 'ICN', 'DAO', 'LUNA', 'LUNA2', 'GNO', 'REP', 'BSV', 'FTT', 'XMR', 'USDT'):
    print(c, {p: (str(r['min'].date()), str(r['max'].date())) for p, r in g[g.index.str.startswith(c)].iterrows() if p.endswith(('USD', 'XBT', 'BTC'))})
