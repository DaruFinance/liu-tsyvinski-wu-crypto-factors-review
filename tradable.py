"""Tradable-universe rebuild (the review's one economic change).

Per coin-week (formation week t), point in time:
- tradable: the coin had a spot market quoted in USD/stablecoin or BTC, on Kraken, Bitfinex, Coinbase or Binance,
  with positive volume on the LAST day of week t (the day the portfolio is formed).
- shortable: the coin had a Binance USD-M perpetual with positive volume on that day.
- half-spread: Abdi & Ranaldo (2017) estimator from daily high/low/close on the coin's highest-volume venue,
  averaged over the 30 days to the end of week t; negative estimates set to 0.
Costs (one side, fraction of traded value): venue taker fee + half-spread. Funding: shorts pay -funding.
"""
import glob, numpy as np, pandas as pd, duckdb
from paths import BINANCE_DATASET, DATA
F = DATA; P = f'{F}/panel'
# base-tier taker fees, assumed constant through time (an assumption, stated in the write-up; the break-even cost does not depend on it)
FEE = {('binance', 'spot'): .0010, ('binance', 'perp'): .0005, ('bitfinex', 'spot'): .0020, ('coinbase', 'spot'): .0050, ('kraken', 'spot'): .0026}


def ar_spread(g):
    """Abdi-Ranaldo two-day estimate: s^2 = 4 (c_t - eta_t)(c_t - eta_{t+1}), eta = mean of log high and log low."""
    c = np.log(g.close); eta = (np.log(g.high) + np.log(g.low)) / 2
    consecutive = (g.date.shift(-1) - g.date).dt.days == 1
    s2 = 4 * (c - eta) * (c - eta.shift(-1))
    return np.sqrt(np.maximum(s2.where(consecutive), 0))


def build():
    v = pd.read_parquet(f'{P}/venue_daily.parquet'); M = pd.read_parquet(f'{P}/venue_map.parquet')
    v = v.merge(M[['venue', 'kind', 'pair', 'coin_id']], on=['venue', 'kind', 'pair'])
    v = v.sort_values(['venue', 'kind', 'pair', 'date'])
    v['spread'] = v.groupby(['venue', 'kind', 'pair'], group_keys=False).apply(ar_spread)
    v['fee'] = [FEE[(a, b)] for a, b in zip(v.venue, v.kind)]
    weeks = pd.read_parquet(f'{P}/weeks.parquet')
    spot = v[(v.kind == 'spot') & (v.volume > 0)]
    # last day of each formation week
    last = spot.merge(weeks[['week_end', 't']], left_on='date', right_on='week_end')
    best = last.sort_values('dvol_usd').groupby(['coin_id', 't']).tail(1)[['coin_id', 't', 'venue', 'pair', 'fee']]
    tr = last.groupby(['coin_id', 't']).agg(n_venues=('venue', 'nunique'), dvol_venues=('dvol_usd', 'sum')).reset_index().merge(best, on=['coin_id', 't'])
    # 30-day average spread of the chosen pair up to week end
    sp = spot[['venue', 'pair', 'date', 'spread']].copy()
    sp = sp.set_index('date').groupby(['venue', 'pair']).spread.rolling('30D', min_periods=5).mean().reset_index()
    sp = sp.merge(weeks[['week_end', 't']], left_on='date', right_on='week_end')[['venue', 'pair', 't', 'spread']]
    tr = tr.merge(sp, on=['venue', 'pair', 't'], how='left').rename(columns={'spread': 'half_spread_raw'})
    tr['half_spread'] = (tr.half_spread_raw / 2).fillna(tr.groupby('t').half_spread_raw.transform('median') / 2)
    tr['tradable'] = True
    k = last[last.venue.isin(['kraken', 'coinbase', 'bitfinex']) & (last.quote == 'USD')].groupby(['coin_id', 't']).size().rename('n_kcb').reset_index()
    tr = tr.merge(k, on=['coin_id', 't'], how='left'); tr['usd_kcb'] = tr.n_kcb.notna()
    perp = v[(v.kind == 'perp') & (v.volume > 0)].merge(weeks[['week_end', 't']], left_on='date', right_on='week_end')
    sh = perp.sort_values('dvol_usd').groupby(['coin_id', 't']).tail(1)[['coin_id', 't', 'pair']].rename(columns={'pair': 'perp_pair'})
    sh['shortable'] = True
    # funding over week t+1 for each perp (sum of settlements inside the holding week)
    con = duckdb.connect()
    fq = ' union all '.join(f"select regexp_extract(filename,'funding/([^/]+)/',1) perp_pair, funding_time, funding_rate from read_parquet('{BINANCE_DATASET}/{p}/funding/*/*.parquet', filename=true)" for p in ('1_full', '2_holdout', '3_new'))
    fu = con.execute(fq).df(); fu['date'] = pd.to_datetime(fu.funding_time, unit='ms')
    edges = pd.concat([weeks.week_end.iloc[:1] - pd.Timedelta(days=7), weeks.week_end]).reset_index(drop=True) + pd.Timedelta(days=1)
    fu['t_hold'] = np.searchsorted(edges.values, fu.date.values, side='right') - 1   # holding week index (week t+1 -> its own t)
    fw = fu.groupby(['perp_pair', 't_hold']).funding_rate.sum().reset_index()
    fw['t'] = fw.t_hold - 1                                                            # attach to formation week
    sh = sh.merge(fw[['perp_pair', 't', 'funding_rate']], on=['perp_pair', 't'], how='left').rename(columns={'funding_rate': 'funding_next'})
    out = tr.merge(sh, on=['coin_id', 't'], how='outer')
    for c in ('tradable', 'shortable', 'usd_kcb'): out[c] = out[c].astype('boolean').fillna(False).astype(bool)
    out.to_parquet(f'{P}/tradable.parquet', index=False)
    y = out.merge(weeks[['t', 'week_end']], on='t'); y['y'] = y.week_end.dt.year
    print(y.groupby('y').agg(tradable=('tradable', 'sum'), shortable=('shortable', 'sum')).div(52).round(1).rename(columns=lambda c: c + '_avg_per_week'))


if __name__ == '__main__':
    build()
