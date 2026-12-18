"""Sessions 3-7: Table 1, Tables 3-7 (all 25 sorts), factors and spanning (Tables 8-11), momentum double sort,
short-Bitcoin version, each for: draft window (2014-2018), JF window (2014 - Jul 2020) and out of sample (Aug 2020 - Nov 2026).
Writes CSVs + one markdown report to results/<tag>/."""
import os, sys, numpy as np, pandas as pd
from analysis import *

P = os.environ.get('LTW_PANEL', '/mnt/f/ltw_2022/panel')
DELIST = sys.argv[1] if len(sys.argv) > 1 else 'last'
TAG = sys.argv[2] if len(sys.argv) > 2 else f'main_{DELIST}'
R = f'/home/daru/research_reviews/ltw_2022/results/{TAG}'; os.makedirs(R, exist_ok=True)
from universe import drop_stables_oos
w = drop_stables_oos(pd.read_parquet(f'{P}/weekly_{DELIST}.parquet')); wk = pd.read_parquet(f'{P}/weeks.parquet').set_index('t')
from replicate_windows import WINDOWS, window, ret_end
WINDOWS = {k: v for k, v in WINDOWS.items() if not k.startswith('tradable')}
tr = pd.read_parquet(f'{P}/tradable.parquet')[['coin_id', 't', 'usd_kcb']]
w = w.merge(tr, on=['coin_id', 't'], how='left'); w['usd_kcb'] = w.usd_kcb.fillna(False).astype(bool)
md = [f'# Replication run `{TAG}` (delisting-week return: {DELIST})\n']
# ---- Table 1: universe per year (formation weeks in the year) ----
u = w[w.univ].merge(wk[['week_end']], left_on='t', right_index=True)
t1 = u.groupby(u.week_end.dt.year).agg(coins=('coin_id', 'nunique'), mcap_mean_mil=('market_cap', lambda x: x.mean() / 1e6),
                                        mcap_median_mil=('market_cap', lambda x: x.median() / 1e6),
                                        vol_mean_thous=('volume', lambda x: x.mean() / 1e3), vol_median_thous=('volume', lambda x: x.median() / 1e3))
t1['paper_coins'] = pd.Series({2014: 109, 2015: 77, 2016: 155, 2017: 804, 2018: 1583})
t1.to_csv(f'{R}/table1_universe.csv'); md += ['## Table 1: coins in the universe per year\n', t1.round(2).to_markdown(), '\n']
F_all = factors(w)
for name, (a, b) in WINDOWS.items():
    md.append(f'\n## Window {name} (return weeks {a} to {b})\n')
    F = window(F_all, a, b)
    fs = pd.DataFrame({c: [F[c].mean(), tstat(F[c]), F[c].std()] for c in F}, index=['mean', 't', 'sd']).T
    md += ['### Factors\n', fs.round(4).to_markdown(), f'\nweeks: {len(F)}\n']
    rows, ls = [], {}
    for c in CHARS:
        p = window(sort_portfolios(w, c), a, b); s = summarize(p); ls[c] = p.LS
        rows.append({'char': c, **{f'q{k}': s.loc[k, 'mean'] for k in range(1, 6)}, 'ls_mean': s.loc['LS', 'mean'], 'ls_t': s.loc['LS', 't'],
                     'ls_t_nw': s.loc['LS', 't_nw'], 'avg_coins': p.n_coins.mean(), 'weeks': len(p),
                     'paper_ls_mean': PAPER_LS[c][0], 'paper_ls_t': PAPER_LS[c][1], 'slides_ls_mean': SLIDES_LS.get(c, np.nan)})
    T = pd.DataFrame(rows); T.to_csv(f'{R}/{name}_sorts.csv', index=False)
    md += ['### All 25 quintile sorts (value-weighted, weekly excess returns; LS = Q5 - Q1)\n', T.round(4).to_markdown(index=False), '\n']
    sp = []
    for c in TEN:
        d = spanning(ls[c], F); d.insert(0, 'strategy', c); sp.append(d)
    S = pd.concat(sp); S.to_csv(f'{R}/{name}_spanning.csv', index=False)
    md += ['### Spanning: LS alphas under 1-, 2- and 3-factor models\n', S[['strategy', 'model', 'alpha', 't_alpha', 'r2', 'n_weeks']].round(4).to_markdown(index=False), '\n']
    ds = double_sort_mom(w[ret_end.reindex(w.t).between(a, b).values])
    pd.DataFrame([{'half': k, 'ls_mean': v[0], 'ls_t': v[1], 'weeks': v[2]} for k, v in ds.items()]).to_csv(f'{R}/{name}_mom_by_size.csv', index=False)
    md += [f'### Momentum by size half (r3_0 quintile LS): below median {ds["below_median"][0]:.4f} (t {ds["below_median"][1]:.2f}), '
           f'above median {ds["above_median"][0]:.4f} (t {ds["above_median"][1]:.2f}); paper: 0.006 (n.s.) and 0.042 (sig.)\n']
    ex = []
    for c in TEN:
        p = window(sort_portfolios(w.assign(univ=w.univ & w.usd_kcb), c), a, b)
        ex.append({'strategy': c, 'ls_mean': p.LS.mean(), 'ls_t': tstat(p.LS), 'avg_coins': p.n_coins.mean(), 'weeks': p.LS.notna().sum(), 'slides_exchange_subset_ls': SLIDES_EXCH_LS[c]})
    pd.DataFrame(ex).to_csv(f'{R}/{name}_exchange_subset.csv', index=False)
    md += ['### Authors\' exchange subset, rebuilt point in time: coins with a USD pair traded that day on Kraken, Coinbase or Bitfinex\n', pd.DataFrame(ex).round(4).to_markdown(index=False), '\n']
    sb = []
    for c, g in (('MCAP', 1), ('PRC', 1), ('MAXDPRC', 1), ('PRCVOL', 1), ('STDPRCVOL', 1), ('r1_0', 5), ('r2_0', 5), ('r3_0', 5), ('r4_0', 5), ('r4_1', 5)):
        x = window(short_btc(w, c, g).to_frame(), a, b).iloc[:, 0]; sb.append({'strategy': x.name, 'mean': x.mean(), 't': tstat(x), 'weeks': x.notna().sum()})
    pd.DataFrame(sb).to_csv(f'{R}/{name}_short_btc.csv', index=False)
    md += ['### Long the good quintile, short Bitcoin\n', pd.DataFrame(sb).round(4).to_markdown(index=False), '\n']
F_all.to_parquet(f'{R}/factors_weekly.parquet')
open(f'{R}/report.md', 'w').write('\n'.join(md)); print('\n'.join(md)[:6000])
