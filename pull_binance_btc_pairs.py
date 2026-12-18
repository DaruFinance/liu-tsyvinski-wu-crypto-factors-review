"""Daily spot klines of every BTC-quoted Binance pair (delisted included) from the public archive. One connection, resumable."""
import io, os, re, sys, time, zipfile, requests, pandas as pd
from paths import DATA
import xml.etree.ElementTree as ET
OUT = f'{DATA}/binance_spot_btc_1d'; os.makedirs(OUT, exist_ok=True)
LIST = 'https://s3-ap-northeast-1.amazonaws.com/data.binance.vision'; DL = 'https://data.binance.vision/'
NS = '{http://s3.amazonaws.com/doc/2006-03-01/}'; S = requests.Session()
def get(u, **q):
    for k in range(6):
        try:
            r = S.get(u, params=q, timeout=60)
            if r.status_code == 200: return r.content
            print('HTTP', r.status_code, u[-70:], flush=True)
        except requests.RequestException as e: print('retry', type(e).__name__, flush=True)
        time.sleep(5 * (k + 1))
    raise RuntimeError(u)
def ls(prefix, what):
    out, mark = [], ''
    while True:
        x = ET.fromstring(get(LIST, delimiter='/', prefix=prefix, marker=mark))
        page = [e.text for e in (x.iter(NS + 'Key') if what == 'files' else (p.find(NS + 'Prefix') for p in x.iter(NS + 'CommonPrefixes')))]
        out += page
        if x.findtext(NS + 'IsTruncated') != 'true': return out
        mark = x.findtext(NS + 'NextMarker') or page[-1]
R = 'data/spot/monthly/klines/'
syms = sorted(p.split('/')[-2] for p in ls(R, 'dirs')); btc = [s for s in syms if s.endswith('BTC')]
print(len(syms), 'spot symbols,', len(btc), 'quoted in BTC', flush=True)
if len(sys.argv) > 1: btc = btc[:int(sys.argv[1])]
C = ['open_time', 'open', 'high', 'low', 'close', 'volume', 'close_time', 'quote_volume', 'trades', 'taker_buy_volume', 'taker_buy_quote_volume', 'ignore']
for i, s in enumerate(btc):
    f = f'{OUT}/{s}.parquet'
    if os.path.exists(f): continue
    fr = []
    for k in [k for k in ls(f'{R}{s}/1d/', 'files') if k.endswith('.zip')]:
        z = zipfile.ZipFile(io.BytesIO(get(DL + k))); d = pd.read_csv(z.open(z.namelist()[0]), header=None, names=C, dtype=str)
        fr.append(d[d.open_time.str.isdigit()])
    if not fr: print('no 1d files', s, flush=True); continue
    d = pd.concat(fr).drop(columns=['ignore', 'close_time']).astype(float); d['open_time'] = d.open_time.astype('int64')
    us = d.open_time > 10**14; d.loc[us, 'open_time'] //= 1000   # archive switched to microseconds in 2025
    odd = (d.open_time % 86400000 != 0) & (d.volume == 0)   # archive artifact (e.g. LRCBTC 2017-09): empty off-midnight rows
    if odd.any(): print('dropped', int(odd.sum()), 'empty off-midnight rows', s, flush=True); d = d[~odd]
    d = d.sort_values('open_time'); assert not d.open_time.duplicated().any() and (d.open_time % 86400000 == 0).all(), s
    d.insert(0, 'symbol', s); d.to_parquet(f + '.tmp', index=False); os.replace(f + '.tmp', f)
    print(i + 1, '/', len(btc), s, len(d), flush=True)
print('DONE', flush=True)
