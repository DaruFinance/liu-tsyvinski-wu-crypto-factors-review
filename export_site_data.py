"""Chart data for the daru.finance review page, from results/ only. Writes one JSON into the site worktree's data/ dir."""
import json, os, sys, numpy as np, pandas as pd
from paths import DATA, HERE
from replicate_windows import WINDOWS, window
from analysis import tstat

R = f'{HERE}/results'; P = f'{DATA}/panel'
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~/daru-finance-site/data/research-review/ltw-crypto-factors.json')
wk = pd.read_parquet(f'{P}/weeks.parquet').set_index('t').week_end
ret_end = wk.shift(-1)
r4 = lambda x: None if pd.isna(x) else round(float(x), 5)
TEN = ['MCAP', 'PRC', 'MAXDPRC', 'r1_0', 'r2_0', 'r3_0', 'r4_0', 'r4_1', 'PRCVOL', 'STDPRCVOL']
WIN3 = ['draft_2014_2018', 'jf_2014_2020jul', 'oos_2020aug_2026nov']
D = {}
t1 = pd.read_csv(f'{R}/main_last/table1_universe.csv').set_index('week_end').loc[2014:2018]
D['coins'] = [{'year': int(y), 'paper': int(r.paper_coins), 'ours': int(r.coins)} for y, r in t1.iterrows()]
D['sorts'] = {}
for k in WIN3:
    S = pd.read_csv(f'{R}/main_last/{k}_sorts.csv').set_index('char')
    D['sorts'][k] = [{'key': c, 'mean': r4(S.loc[c].ls_mean), 'se': r4(abs(S.loc[c].ls_mean / S.loc[c].ls_t)), 't': r4(S.loc[c].ls_t),
                      'paper': r4(S.loc[c].paper_ls_mean), 'slides': r4(S.loc[c].slides_ls_mean)} for c in TEN]
F = pd.read_parquet(f'{R}/main_last/factors_weekly.parquet')
F = F[ret_end.reindex(F.index).values >= np.datetime64('2014-01-01')]
F = F[ret_end.reindex(F.index).values <= np.datetime64('2026-11-30')]
cum = F.fillna(0).cumsum()        # long-short weeks can lose more than 100%, so sums, not compounding
D['factors'] = {'dates': [str(d.date()) for d in ret_end.reindex(F.index)], **{c: [r4(v) for v in cum[c]] for c in ('CMKT', 'CSMB', 'CMOM')}}
C = pd.read_csv(f'{R}/controls/controls.csv')
DEL = [0.0025, 0.005, 0.01, 0.02, 0.03, 0.04]
D['power'] = {'deltas': DEL, 'rows': [{'universe': r.universe, 'window': r.window, 'coins': round(r.avg_coins), 'fp': r4(r.placebo_false_positive_rate),
                                       'power': [r4(r[f'power_{d}']) for d in DEL]} for _, r in C[C.window.isin(WIN3)].iterrows()]}
M = pd.read_csv(f'{R}/controls/strategy_mde.csv')
D['mde'] = {k: [{'key': c, 'mde': r4(M[(M.window == k) & (M.strategy == c)].mde80.iloc[0]), 'paper': r4(M[(M.window == k) & (M.strategy == c)].paper.iloc[0]),
                 'est': r4(M[(M.window == k) & (M.strategy == c)]['mean'].iloc[0])} for c in TEN] for k in WIN3}
D['variants'] = {}
for k in ('jf_2014_2020jul', 'oos_2020aug_2026nov'):
    V = pd.read_csv(f'{R}/robust/{k}_variants.csv').pivot(index='strategy', columns='variant', values='t')
    cols = ['baseline', 'drop_2017', 'floor_10m', 'equal_weight', 'terciles', 'returns_winsorized_1_99', 'delist_minus100', 'no_stablecoins'] if k.startswith('jf') else \
           ['baseline', 'floor_10m', 'equal_weight', 'terciles', 'returns_winsorized_1_99', 'delist_minus100', 'with_stablecoins']
    D['variants'][k] = {'rows': TEN, 'cols': cols, 'matrix': [[r4(V.loc[c, x]) for x in cols] for c in TEN]}
D['tradable'] = {}
for c in ('r4_0', 'r2_0', 'MCAP'):
    for cost in ('fee_only', 'fee_10bp', 'fee_ar'):
        o = pd.read_parquet(f'{R}/tradable/{c}_{cost}_weekly.parquet')
        o = o[(ret_end.reindex(o.index).values >= np.datetime64('2020-08-01')) & (ret_end.reindex(o.index).values <= np.datetime64('2026-11-30'))]
        D['tradable'].setdefault(c, {'dates': [str(d.date()) for d in ret_end.reindex(o.index)], 'gross': [r4(v) for v in o.ls_gross.fillna(0).cumsum()]})
        D['tradable'][c][cost] = [r4(v) for v in o.ls_net.fillna(0).cumsum()]
T = pd.read_csv(f'{R}/tradable/implementable.csv'); o = T[T.window == 'oos_2020aug_2026nov']
D['tradableTable'] = [{'key': c, 'gross': r4(o[(o.strategy == c) & (o.costs == 'fee_only')].ls_gross_mean.iloc[0]), 'grossT': r4(o[(o.strategy == c) & (o.costs == 'fee_only')].ls_gross_t.iloc[0]),
                       'turnover': r4(o[(o.strategy == c) & (o.costs == 'fee_only')].turnover_total.iloc[0]), 'breakeven': r4(o[(o.strategy == c) & (o.costs == 'fee_only')].breakeven_cost_one_side.iloc[0]),
                       **{f'net_{k}': r4(o[(o.strategy == c) & (o.costs == k)].ls_net_mean.iloc[0]) for k in ('fee_only', 'fee_10bp', 'fee_ar')},
                       **{f'netT_{k}': r4(o[(o.strategy == c) & (o.costs == k)].ls_net_t.iloc[0]) for k in ('fee_only', 'fee_10bp', 'fee_ar')}} for c in TEN]
sc = pd.read_csv(f'{R}/tradable/spread_check.csv').dropna(subset=['measured_half_spread_bps', 'ar_daily_half_spread_bps'])
sc = sc.drop_duplicates('coin_id' if False else ['month', 'pair'])
D['spreads'] = [{'pair': r.pair, 'month': r.month, 'measured': round(float(r.measured_half_spread_bps), 2), 'daily': round(float(r.ar_daily_half_spread_bps), 1), 'tercile': r.mcap_tercile} for _, r in sc.iterrows()]
import os; os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(D, open(OUT, 'w'), separators=(',', ':')); print(OUT, os.path.getsize(OUT), 'bytes', list(D))
