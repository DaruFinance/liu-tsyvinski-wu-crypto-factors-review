"""Daily Bitfinex candles for USD and BTC pairs: dated Wayback lists + today's list + hand-added names that died before the first full list (Oct 2018)."""
import requests, time, os, sys, json, pandas as pd
from paths import DATA
W=f'{DATA}/bitfinex_symbols_wayback.json'; OUT=f'{DATA}/bitfinex_spot_1d'; os.makedirs(OUT,exist_ok=True); S=requests.Session(); S.headers['User-Agent']='research-client'
def get(u,**q):
    for k in range(6):
        time.sleep(3)
        try:
            r=S.get('https://api-pub.bitfinex.com/v2/'+u,params=q,timeout=60)
            if r.status_code==200: return r.json()
            print('HTTP',r.status_code,u,r.text[:80],flush=True)
            if r.status_code in(400,404,500): return None
        except requests.RequestException as e: print(type(e).__name__,flush=True)
        time.sleep(60*(k+1))
    sys.exit('STOP: repeated failures')
a=set().union(*json.load(open(W)).values()); now=set(get('conf/pub:list:pair:exchange')[0])
hand={'DRK','BFX','BCC','BCU','TH1','CST_BCC','RRT'}; base=set(hand)
for p in a|now:
    for q in('USD','BTC','UST','ETH','EUR'):
        if p.endswith(q) and 'F0' not in p: base.add(p[:-len(q)].rstrip(':')); break
pairs=sorted((b+(':' if len(b)>3 else '')+q) for b in base for q in('USD','BTC') if b!=q); print(len(base),'coins',len(pairs),'candidate pairs',flush=True)
for i,p in enumerate(pairs):
    f=f"{OUT}/{p.replace(':','_')}.parquet"
    if os.path.exists(f) or os.path.exists(f+'.none'): continue
    x=get(f'candles/trade:1D:t{p}/hist',sort=1,limit=10000,start=0)
    if not x or not isinstance(x[0],list): open(f+'.none','w').close(); continue
    d=pd.DataFrame(x,columns=['ts_ms','open','close','high','low','volume']); d.insert(0,'pair',p); d['listed_now']=p in now
    d.to_parquet(f+'.tmp',index=False); os.replace(f+'.tmp',f); print(i+1,'/',len(pairs),p,len(d),pd.to_datetime(x[0][0],unit='ms').date(),pd.to_datetime(x[-1][0],unit='ms').date(),flush=True)
print('DONE')
