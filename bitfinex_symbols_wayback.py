"""Dated Bitfinex symbol lists from the Wayback Machine: shows which pairs existed when, dead ones included."""
import requests, time, json, re, os
from paths import DATA
O=f'{DATA}/bitfinex_symbols_wayback.json'; S=requests.Session(); S.headers['User-Agent']='research-client'
def get(u, **q):
    for k in range(4):
        try:
            r=S.get(u,params=q,timeout=60)
            if r.status_code==200: return r.text
            print('HTTP',r.status_code,u[:90],flush=True)
        except requests.RequestException as e: print(type(e).__name__,flush=True)
        time.sleep(8*(k+1))
out={}
for u in ('api.bitfinex.com/v1/symbols','api.bitfinex.com/v1/symbols_details','api.bitfinex.com/v2/tickers?symbols=ALL','api-pub.bitfinex.com/v2/tickers?symbols=ALL'):
    t=get('https://web.archive.org/cdx/search/cdx',url=u,output='json',fl='timestamp,original',filter='statuscode:200',collapse='timestamp:6')
    rows=json.loads(t)[1:] if t and t.strip() else []; print(u,len(rows),'monthly snapshots',rows[:1],rows[-1:],flush=True)
    for ts,orig in rows:
        if ts[:4]>'2021': continue
        x=get(f'https://web.archive.org/web/{ts}id_/{orig}'); time.sleep(2)
        if not x: continue
        if 'tickers' in u: p=re.findall(r'"t([A-Z0-9:]{6,12})"',x)
        elif 'details' in u: p=re.findall(r'"pair"\s*:\s*"([a-z0-9:]+)"',x)
        else: p=re.findall(r'"([a-z0-9:]{6,12})"',x)
        if p: out[f'{ts}|{u}']=sorted({i.upper() for i in p}); print(ts,len(out[f'{ts}|{u}']),flush=True)
json.dump(out,open(O,'w')); a=set().union(*out.values()) if out else set(); print('distinct pairs',len(a),'USD',sum(i.endswith('USD') for i in a))
