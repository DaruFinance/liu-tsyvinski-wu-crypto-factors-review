"""Daily price / market cap / volume for every CoinGecko coin ID, active and inactive.
One connection, resumable. Coins go in a fixed random order, so a partial pull is an unbiased sample.
Nulls are kept as nulls: a missing market cap is never written as zero."""
import json, os, random, re, sys, time, datetime as D
import requests, pyarrow as pa, pyarrow.parquet as pq
OUT = '/mnt/f/ltw_2022/coingecko'; API = 'https://pro-api.coingecko.com/api/v3'
T0 = int(D.datetime(2013, 12, 1, tzinfo=D.timezone.utc).timestamp())
T1 = int(D.datetime(2026, 12, 14, tzinfo=D.timezone.utc).timestamp())
BATCH, MAX_CALLS, KEEP_CREDITS, PACE = 250, 70000, 300000, 60 / 400
KEY = re.search(r'COINGECKO_API_KEY=["\']?([^\s"\']+)', open('/home/daru/.coingecko_key').read()).group(1)
S = requests.Session(); S.headers.update({'x-cg-pro-api-key': KEY, 'User-Agent': 'research-client'})
calls = 0; last = 0.0

def get(path, **q):
    global calls, last
    for k in range(8):
        if calls >= MAX_CALLS: sys.exit('STOP: call cap reached')
        time.sleep(max(0, last + PACE - time.time())); last = time.time(); calls += 1
        try: r = S.get(API + path, params=q, timeout=60)
        except requests.RequestException as e:
            print('retry', type(e).__name__, flush=True); time.sleep(5 * (k + 1)); continue
        if r.status_code == 200:
            try: return r.json()
            except ValueError: time.sleep(5); continue
        if r.status_code in (401, 403): sys.exit(f'STOP: HTTP {r.status_code} {r.text[:200]}')
        if r.status_code in (400, 404): return {'_err': r.status_code, '_body': r.text[:200]}
        print('retry HTTP', r.status_code, flush=True); time.sleep(int(r.headers.get('Retry-After') or 15 * (k + 1)))
    return {'_err': 'retries', '_body': ''}

def save(path, obj):
    with open(path + '.tmp', 'w') as f: json.dump(obj, f)
    os.replace(path + '.tmp', path)

lf = f'{OUT}/coin_lists.json'
if not os.path.exists(lf):
    L = {s: get('/coins/list', status=s) for s in ('active', 'inactive')}
    assert all(isinstance(v, list) and len(v) > 10000 for v in L.values())
    save(lf, {'pulled_utc': D.datetime.now(D.timezone.utc).isoformat(), **L})
L = json.load(open(lf)); inactive = {c['id'] for c in L['inactive']}
ids = sorted({c['id'] for s in ('active', 'inactive') for c in L[s]}); random.Random(20261214).shuffle(ids)
if len(sys.argv) > 1: ids = ids[:int(sys.argv[1])]
os.makedirs(f'{OUT}/daily', exist_ok=True); os.makedirs(f'{OUT}/status', exist_ok=True)
t = time.time(); n = 0
for b in range(0, len(ids), BATCH):
    tag = f'{b // BATCH:04d}'; sf = f'{OUT}/status/{tag}.json'
    if os.path.exists(sf): continue
    if (b // BATCH) % 10 == 0:
        left = get('/key').get('current_remaining_monthly_calls')
        if left is not None and left < KEEP_CREDITS: sys.exit(f'STOP: only {left} credits left')
    col = {k: [] for k in ('coin_id', 'ts_ms', 'price', 'market_cap', 'volume', 'inactive')}; st = []
    for c in ids[b:b + BATCH]:
        r = get(f'/coins/{c}/market_chart/range', vs_currency='usd', **{'from': T0, 'to': T1}, interval='daily'); n += 1
        if '_err' in r: st.append({'id': c, 'rows': 0, 'err': r['_err'], 'body': r['_body']}); continue
        m = {}
        for j, k in enumerate(('prices', 'market_caps', 'total_volumes')):
            for ts, v in r.get(k) or []: m.setdefault(ts, [None] * 3)[j] = v
        for ts in sorted(m):
            p, mc, v = m[ts]
            for k, x in zip(col, (c, ts, p, mc, v, c in inactive)): col[k].append(x)
        st.append({'id': c, 'rows': len(m), 'err': None})
    tb = pa.table({'coin_id': pa.array(col['coin_id'], pa.string()), 'ts_ms': pa.array(col['ts_ms'], pa.int64()),
                   **{k: pa.array([None if x is None else float(x) for x in col[k]], pa.float64()) for k in ('price', 'market_cap', 'volume')},
                   'inactive': pa.array(col['inactive'], pa.bool_())})
    p = f'{OUT}/daily/{tag}.parquet'; pq.write_table(tb, p + '.tmp', compression='zstd'); os.replace(p + '.tmp', p); save(sf, st)
    print(tag, 'coins', b + len(st), '/', len(ids), 'rows', tb.num_rows, 'errors', sum(s['err'] is not None for s in st), f'{n / (time.time() - t) * 60:.0f}/min', flush=True)
print('DONE', flush=True)
