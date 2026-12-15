"""Check of the 2.8-standard-error rule against the simulated power curves in controls.csv.
rule_2p8se: 2.8 x the standard error implied by the 50% crossing (50% power at 1.96 SE);
simulated_80pct: the 80% crossing, by linear interpolation of the planted-premium grid (0.25%-4%; capped at 4% where power never reaches 80%)."""
import numpy as np, pandas as pd
R = '/home/daru/research_reviews/ltw_2022/results/controls'
C = pd.read_csv(f'{R}/controls.csv'); d = [0.0025, 0.005, 0.01, 0.02, 0.03, 0.04]; rows = []
for _, r in C.iterrows():
    p = [r[f'power_{x}'] for x in d]; se = np.interp(0.5, p, d) / 1.96
    rows.append({'universe': r.universe, 'window': r.window, 'rule_2p8se': 2.8 * se, 'simulated_80pct': np.interp(0.8, p, d), 'grid_capped': max(p) < 0.8})
X = pd.DataFrame(rows); X['diff'] = X.rule_2p8se - X.simulated_80pct; X.to_csv(f'{R}/rule_check.csv', index=False); print(X.round(4).to_string(index=False))
