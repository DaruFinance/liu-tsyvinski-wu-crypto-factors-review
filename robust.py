"""Luck test + robustness for the nine headline strategies, per window. Writes results/robust/*.csv and a markdown summary."""
import os, sys, numpy as np, pandas as pd
from analysis import sort_portfolios, tstat, CHARS, TEN as NINE
from replicate_windows import WINDOWS, window
import mt

P = '/mnt/f/ltw_2022/panel'; R = '/home/daru/research_reviews/ltw_2022/results/robust'; os.makedirs(R, exist_ok=True)
from universe import drop_stables_oos
w_raw = pd.read_parquet(f'{P}/weekly_last.parquet'); w = drop_stables_oos(w_raw); wm = drop_stables_oos(pd.read_parquet(f'{P}/weekly_m100.parquet'))
STABLES = set(open('/home/daru/research_reviews/ltw_2022/stablecoins.txt').read().split())
wk = pd.read_parquet(f'{P}/weeks.parquet').set_index('t')
def winsor_ret(d):
    """Clip next-week returns at the 1st/99th percentile of the universe each week (the paper does NOT do this)."""
    u = d[d.univ]; q = u.groupby('t').ret.quantile([.01, .99]).unstack()
    return d.assign(ret=d.ret.clip(d.t.map(q[0.01]), d.t.map(q[0.99])))


md = ['# Luck test and robustness\n']
for name, (a, b) in WINDOWS.items():
    if name.startswith('tradable'): continue
    ls = {c: window(sort_portfolios(w, c).LS, a, b) for c in CHARS}
    T, extra = mt.run(ls); T.to_csv(f'{R}/{name}_multiple_testing.csv')
    md += [f'## {name}: 25 long-short sorts after multiple-testing corrections\n', T.round(4).to_markdown(), '\n',
           f'Deflated Sharpe, 3-week momentum vs 8 momentum horizons: {extra}\n']
    rows = []
    variants = {
        'baseline': lambda c: sort_portfolios(w, c).LS,
        'terciles': lambda c: sort_portfolios(w, c, n=3).LS,
        'equal_weight': lambda c: sort_portfolios(w, c, weight='ew').LS,
        'floor_10m': lambda c: sort_portfolios(w.assign(univ=w.univ & (w.market_cap > 1e7)), c).LS,
        'delist_minus100': lambda c: sort_portfolios(wm, c).LS,
        'no_stablecoins': lambda c: sort_portfolios(w.assign(univ=w.univ & ~w.coin_id.isin(STABLES)), c).LS,
        'with_stablecoins': lambda c: sort_portfolios(w_raw, c).LS,     # the pre-fix universe (stablecoins kept after Jul 2020 too)
        'drop_2017': lambda c: (lambda s: s[(wk.week_end.reindex(s.index).dt.year != 2017).values])(sort_portfolios(w, c).LS),
        'returns_winsorized_1_99': lambda c: sort_portfolios(winsor_ret(w), c).LS,
    }
    for vn, f in variants.items():
        for c in NINE:
            x = window(f(c), a, b); rows.append({'variant': vn, 'strategy': c, 'mean': x.mean(), 't': tstat(x), 'weeks': x.notna().sum()})
    V = pd.DataFrame(rows); V.to_csv(f'{R}/{name}_variants.csv', index=False)
    md += [f'### {name}: nine strategies under each variant (LS mean / t)\n',
           V.pivot(index='strategy', columns='variant', values='t').round(2).to_markdown(), '\n',
           V.pivot(index='strategy', columns='variant', values='mean').round(4).to_markdown(), '\n']
open(f'{R}/report.md', 'w').write('\n'.join(md)); print('\n'.join(md)[:5000])
