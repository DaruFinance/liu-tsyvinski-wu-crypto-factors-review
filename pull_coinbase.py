"""Daily candles for every USD- or BTC-quoted Coinbase product, including ones no longer trading. One connection, resumable."""
import requests, time, os, sys, json, datetime as D, pandas as pd
from paths import DATA
OUT=f'{DATA}/coinbase_spot_1d'; os.makedirs(OUT,exist_ok=True); S=requests.Session(); S.headers['User-Agent']='research-client'
A='https://api.exchange.coinbase.com/products'
def get(u,**q):
    for k in range(6):
        time.sleep(.35)
        try:
            r=S.get(u,params=q,timeout=40)
            if r.status_code==200: return r.json()
            if r.status_code==404: return None
            print('HTTP',r.status_code,u[-40:],flush=True)
        except requests.RequestException as e: print(type(e).__name__,flush=True)
        time.sleep(15*(k+1))
    sys.exit('STOP: repeated failures')
P=get(A); json.dump(P,open(f'{OUT}/_products.json','w')); P=sorted((p for p in P if p['quote_currency'] in('USD','BTC')),key=lambda p:p['id'])
print(len(P),'products',flush=True); DAY=86400; T0=int(D.datetime(2015,1,1,tzinfo=D.timezone.utc).timestamp()); T1=int(D.datetime(2026,12,14,tzinfo=D.timezone.utc).timestamp())
for i,p in enumerate(P):
    f=f"{OUT}/{p['id']}.parquet"
    if os.path.exists(f) or os.path.exists(f+'.none'): continue
    r=[]; t=T0
    while t<T1:
        e=min(t+299*DAY,T1-DAY); iso=lambda s:D.datetime.fromtimestamp(s,D.timezone.utc).isoformat()
        r+=get(f"{A}/{p['id']}/candles",granularity=DAY,start=iso(t),end=iso(e)) or []; t=e+DAY
    if not r: open(f+'.none','w').close(); print(p['id'],'no data',p['status'],flush=True); continue
    d=pd.DataFrame(r,columns=['time','low','high','open','close','volume']).drop_duplicates('time').sort_values('time'); d.insert(0,'product',p['id']); d['status_now']=p['status']
    d.to_parquet(f+'.tmp',index=False); os.replace(f+'.tmp',f); print(i+1,'/',len(P),p['id'],len(d),p['status'],flush=True)
print('DONE')
