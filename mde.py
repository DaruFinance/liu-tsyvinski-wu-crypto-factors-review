"""Smallest weekly premium each strategy's own test catches 80% of the time: 2.8 x the standard error of its weekly
long-short spread (1.96 + 0.84). controls.py checks the rule against simulated planted premiums."""
import pandas as pd
R = '/home/daru/research_reviews/ltw_2022/results'
TEN = ['MCAP', 'PRC', 'MAXDPRC', 'r1_0', 'r2_0', 'r3_0', 'r4_0', 'r4_1', 'PRCVOL', 'STDPRCVOL']
rows = []
for k in ('draft_2014_2018', 'jf_2014_2020jul', 'oos_2020aug_2026nov'):
    S = pd.read_csv(f'{R}/main_last/{k}_sorts.csv').set_index('char')
    for c in TEN:
        se = abs(S.loc[c].ls_mean / S.loc[c].ls_t)
        rows.append({'window': k, 'strategy': c, 'mean': S.loc[c].ls_mean, 'se': se, 'mde80': 2.8 * se, 'paper': S.loc[c].paper_ls_mean})
M = pd.DataFrame(rows); M.to_csv(f'{R}/controls/strategy_mde.csv', index=False)
print(M.pivot(index='strategy', columns='window', values='mde80').mul(100).round(1))
