"""One daily table of exchange markets and a map from exchange tickers to CoinGecko ids.

venue_daily.parquet: venue, pair, base, quote(USD|BTC), date, open, high, low, close(in quote), volume(base units),
                     close_usd, dvol_usd. kind = spot | perp.
venue_map.parquet:   venue, pair, coin_id, overlap_days, med_abs_logdiff, scale (perp 1000X contracts).

Matching: candidates are CoinGecko ids whose symbol equals the ticker base (after the alias table).
The best candidate by median |log(exchange close in USD / CoinGecko price)| over common days wins,
if that median is < 5% over >= 10 common days. BTC-quoted closes are converted with CoinGecko's BTC price.
"""
import glob, json, re, numpy as np, pandas as pd, duckdb
from paths import BINANCE_DATASET, DATA

F = f'{DATA}'
ALIAS = {'XBT': 'BTC', 'XDG': 'DOGE', 'DSH': 'DASH', 'DRK': 'DASH', 'IOT': 'IOTA', 'QTM': 'QTUM', 'BCC': 'BCH', 'BAB': 'BCH',
         'MNA': 'MANA', 'DAT': 'DATA', 'QSH': 'QASH', 'YYW': 'YOYOW', 'SNG': 'SNGLS', 'AID': 'AIDOC', 'SPK': 'SPANK', 'TRI': 'TRIO',
         'RRT': 'RRT', 'XCH': 'XCHF', 'UST': 'USDT', 'ALG': 'ALGO', 'GNT': 'GNT', 'MIT': 'MITH', 'STJ': 'STORJ', 'POY': 'POLY',
         'CND': 'CND', 'ODE': 'ODEM', 'WPR': 'WPR', 'XRA': 'XRA', 'ZCN': 'ZCN', 'CTX': 'CTXC', 'UTN': 'UTNP', 'IQX': 'EOSIQ',
         'GSD': 'GUSD', 'PAS': 'PASS', 'DTH': 'DTH', 'EUT': 'EURT', 'MKR': 'MKR', 'ATO': 'ATOM', 'LYM': 'LYM', 'BFT': 'BFT'}
# quote currencies per venue, longest first. TUSD/BUSD are only checked where they exist (Binance): on Kraken
# 'XBTUSD' must not read as XB + TUSD, nor 'ARBUSD' as AR + BUSD.
QUOTES = {'binance': ('FDUSD', 'USDT', 'USDC', 'BUSD', 'BTC'),
          'kraken': ('USDT', 'USDC', 'USD', 'XBT', 'BTC'), 'bitfinex': ('USDT', 'UST', 'USD', 'BTC'), 'coinbase': ('USDT', 'USDC', 'USD', 'BTC')}


def split(pair, venue):
    p = pair.upper()
    for sep in (':', '-', '_'):
        if sep in p:
            b, q = p.rsplit(sep, 1)
            return (b, 'BTC' if q in ('BTC', 'XBT') else 'USD' if q in ('USD', 'USDT', 'UST', 'USDC', 'BUSD', 'FDUSD') else None) if b else (None, None)
    for q in QUOTES[venue]:
        if p.endswith(q) and len(p) > len(q):
            return p[:-len(q)], ('BTC' if q in ('BTC', 'XBT') else 'USD')
    return None, None


def load():
    fr = []
    def add(venue, kind, d, pair, ts, unit, o, h, l, c, v):
        b, q = zip(*d[pair].map(lambda x: split(x, venue))) if len(d) else ((), ())
        fr.append(pd.DataFrame({'venue': venue, 'kind': kind, 'pair': d[pair].values, 'base': b, 'quote': q,
                                'date': pd.to_datetime(d[ts], unit=unit).dt.normalize().values,
                                'open': d[o].values, 'high': d[h].values, 'low': d[l].values, 'close': d[c].values, 'volume': d[v].values}))
    k = pd.read_parquet(f'{F}/kraken_spot_1d.parquet'); add('kraken', 'spot', k, 'pair', 'time', 's', 'open', 'high', 'low', 'close', 'volume')
    b = pd.concat([pd.read_parquet(f) for f in glob.glob(f'{F}/bitfinex_spot_1d/*.parquet')]); add('bitfinex', 'spot', b, 'pair', 'ts_ms', 'ms', 'open', 'high', 'low', 'close', 'volume')
    c = pd.concat([pd.read_parquet(f) for f in glob.glob(f'{F}/coinbase_spot_1d/*.parquet')]); add('coinbase', 'spot', c, 'product', 'time', 's', 'open', 'high', 'low', 'close', 'volume')
    n = pd.concat([pd.read_parquet(f) for f in glob.glob(f'{F}/binance_spot_btc_1d/*.parquet')]); add('binance', 'spot', n, 'symbol', 'open_time', 'ms', 'open', 'high', 'low', 'close', 'volume')
    con = duckdb.connect(); con.execute("set threads=4")
    for kind, feed in (('spot', 'spot_klines_1d'), ('perp', 'futures_klines_1d')):
        q = ' union all '.join(f"select regexp_extract(filename,'{feed}/([^/]+)/',1) symbol, open_time, open, high, low, close, volume "
                               f"from read_parquet('{BINANCE_DATASET}/{p}/{feed}/*/*.parquet', filename=true)" for p in ('1_full', '2_holdout', '3_new'))
        d = con.execute(q).df()
        d['open_time'] = np.where(d.open_time > 10**14, d.open_time // 1000, d.open_time)
        add('binance', kind, d, 'symbol', 'open_time', 'ms', 'open', 'high', 'low', 'close', 'volume')
    v = pd.concat(fr, ignore_index=True).dropna(subset=['base', 'quote'])
    v = v[~v.base.isin(['EUR', 'GBP', 'AUD', 'CAD', 'CHF', 'JPY', 'USD'])]          # fiat FX pairs, not coins
    v = v[(v.close > 0) & (v.date <= '2026-12-12')]
    v['base_n'] = v.base.map(lambda x: ALIAS.get(x, x))
    # perp contracts quoted per 1000 / 1000000 units (1000PEPEUSDT): note the multiplier
    m = v.base_n.str.extract(r'^(1000000|1000|100|10)(.+)$')
    v['mult'] = np.where(m[0].notna() & (v.kind == 'perp') | m[0].notna() & v.base_n.str.match(r'^1000'), pd.to_numeric(m[0], errors='coerce'), 1.0)
    v.loc[v.mult.isna(), 'mult'] = 1.0
    v['base_n'] = np.where(v.mult > 1, m[1], v.base_n)
    return v


def build():
    v = load()
    cg = pd.read_parquet(f'{DATA}/panel/daily_clean.parquet', columns=['coin_id', 'date', 'price'])
    btc = cg[cg.coin_id == 'bitcoin'].set_index('date').price
    v['close_usd'] = np.where(v.quote == 'USD', v.close, v.close * v.date.map(btc)) / v.mult
    v['dvol_usd'] = v.volume * v.close_usd * v.mult
    L = json.load(open(f'{F}/coingecko/coin_lists.json'))
    sym = pd.DataFrame([(c['id'], c['symbol'].upper()) for s in ('active', 'inactive') for c in L[s]], columns=['coin_id', 'symbol']).drop_duplicates('coin_id')
    have = set(cg.coin_id.unique())
    sym = sym[sym.coin_id.isin(have)]
    pairs = v.groupby(['venue', 'kind', 'pair', 'base_n']).size().reset_index()[['venue', 'kind', 'pair', 'base_n']]
    cand = pairs.merge(sym, left_on='base_n', right_on='symbol')
    # one join: every (exchange pair, candidate coin) on common days, then the median |log price ratio| per candidate
    e = v.dropna(subset=['close_usd'])[['venue', 'kind', 'pair', 'date', 'close_usd']].merge(cand[['venue', 'kind', 'pair', 'coin_id']], on=['venue', 'kind', 'pair'])
    e = e.merge(cg.dropna(), on=['coin_id', 'date'])
    e['ald'] = np.abs(np.log(e.close_usd / e.price))
    sc = e.groupby(['venue', 'kind', 'pair', 'coin_id']).ald.agg(['median', 'size']).reset_index()
    # among candidates whose prices agree (median |log ratio| < 5% over >= 10 common days), the one with the LONGEST
    # common history wins: a bridged/wrapped copy can track the price as closely over a short life (Kraken ETHUSD case)
    sc = sc[(sc['size'] >= 10) & (sc['median'] < 0.05)].sort_values(['size', 'median'], ascending=[False, True]).groupby(['venue', 'kind', 'pair']).head(1)
    out = sc[['venue', 'kind', 'pair', 'coin_id', 'size', 'median']].values.tolist()
    M = pd.DataFrame(out, columns=['venue', 'kind', 'pair', 'coin_id', 'overlap_days', 'med_abs_logdiff'])
    v.to_parquet(f'{F}/panel/venue_daily.parquet', index=False); M.to_parquet(f'{F}/panel/venue_map.parquet', index=False)
    allp = v.groupby(['venue', 'kind']).pair.nunique()
    print(pd.DataFrame({'pairs': allp, 'matched': M.groupby(['venue', 'kind']).pair.nunique()}))
    dv = v.merge(M[['venue', 'kind', 'pair']], on=['venue', 'kind', 'pair'], how='left', indicator=True)
    print('share of USD volume matched, by venue:', (dv[dv._merge == 'both'].groupby('venue').dvol_usd.sum() / dv.groupby('venue').dvol_usd.sum()).round(3).to_dict())


if __name__ == '__main__':
    build()
