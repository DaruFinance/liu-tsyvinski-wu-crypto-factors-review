"""Public factor library: weekly CMKT, CSMB, CMOM built two ways, 2017 to Nov 2026.
- paper: the paper's construction on the CoinGecko $1M universe (gross, not investable);
- tradable: same 30/40/30 construction inside the tradable universe; long leg spot, short leg Binance perps where they
  existed (else Bitcoin perp, else not computed), net of fees + 10 bp half-spread, funding included.
Output: results/factors/factors_weekly.csv (+ summary). Only public signals; nothing here is a strategy of ours.
"""
import os, numpy as np, pandas as pd
import implement as I
from analysis import factors, tstat
from replicate_windows import WINDOWS, window

P = '/mnt/f/ltw_2022/panel'; R = '/home/daru/research_reviews/ltw_2022/results/factors'; os.makedirs(R, exist_ok=True)
from universe import drop_stables_oos
w = drop_stables_oos(pd.read_parquet(f'{P}/weekly_last.parquet')); tr = pd.read_parquet(f'{P}/tradable.parquet')
wk = pd.read_parquet(f'{P}/weeks.parquet').set_index('t')
F = factors(w).add_suffix('_paper')
I.COSTS = 'fee_10bp'
I.GOOD['MCAP'] = 1; I.GOOD['r3_0'] = 3          # 30/40/30: long small (group 1) / long winners (group 3)
sz = I.run(w, tr, 'MCAP', n=3, cuts=(.3, .7)); mo = I.run(w, tr, 'r3_0', n=3, cuts=(.3, .7))
# tradable market: value-weighted spot return of the tradable universe, net of the drift-rebalancing cost (fee + 10 bp)
s = w[w.univ & w.ret.notna()].merge(tr[['coin_id', 't', 'tradable']], on=['coin_id', 't'], how='left')
s = s[s.tradable.fillna(False).astype(bool)]
mk = ((s.ret - s.rf_next) * s.market_cap).groupby(s.t).sum() / s.market_cap.groupby(s.t).sum()
out = F.join(pd.DataFrame({'CMKT_tradable': mk, 'CSMB_tradable_gross': sz.ls_gross, 'CSMB_tradable_net': sz.ls_net,
                           'CMOM_tradable_gross': mo.ls_gross, 'CMOM_tradable_net': mo.ls_net,
                           'CSMB_short_leg': sz.short_leg, 'CMOM_short_leg': mo.short_leg,
                           'CMOM_turnover': mo.turnover_total, 'CSMB_turnover': sz.turnover_total}), how='outer')
out.insert(0, 'return_week_end', wk.week_end.shift(-1).reindex(out.index).values)
out.insert(0, 'formation_week_end', wk.week_end.reindex(out.index).values)
out = out[out.formation_week_end >= '2016-12-25']
out = out[out.return_week_end.notna()]   # the last formation week has no return week yet
out.to_csv(f'{R}/factors_weekly.csv', index_label='t')
rows = []
for name, (a, b) in WINDOWS.items():
    x = window(out, a, b)
    for c in [c for c in out.columns if c.startswith(('CMKT', 'CSMB', 'CMOM')) and 'leg' not in c and 'turnover' not in c]:
        v = x[c].dropna()
        if len(v) > 10: rows.append({'window': name, 'factor': c, 'mean': v.mean(), 't': tstat(v), 'weeks': len(v), 'sharpe_annual': v.mean() / v.std() * np.sqrt(52)})
S = pd.DataFrame(rows); S.to_csv(f'{R}/factors_summary.csv', index=False); print(S.round(4).to_string(index=False))
