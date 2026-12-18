"""Negative and positive controls for the sorting pipeline, on the REAL panel (real coins, real weights, real fat tails).

Negative control (placebo): each formation week every coin gets a random score; quintile value-weighted LS on it.
  Repeated N_PLACEBO times per window and universe -> how often |t| > 1.96 by chance (should be ~5%).
Positive control (planted premium): same random score, plus a known premium planted in next-week returns:
  coins in the top quintile of the random score get +delta/2, bottom quintile -delta/2 (a pure LS premium of delta per week).
  Detection rate = share of runs with t > 1.96, per delta. Minimum detectable effect (MDE) = smallest delta with >= 80% power.
Universes: full $1M universe, and the tradable universe (traded that day on Binance/Kraken/Bitfinex/Coinbase).
Everything else (weights, returns, weeks) is the real data, so power reflects the real noise the paper's tests faced.
"""
import os, numpy as np, pandas as pd
from replicate_windows import WINDOWS, ret_end

P = '/mnt/f/ltw_2022/panel'; R = '/home/daru/research_reviews/ltw_2022/results/controls'; os.makedirs(R, exist_ok=True)
N_PLACEBO, N_POWER = 500, 200
DELTAS = [0.0025, 0.005, 0.01, 0.02, 0.03, 0.04]
from universe import drop_stables_oos
w = drop_stables_oos(pd.read_parquet(f'{P}/weekly_last.parquet', columns=['coin_id', 't', 'univ', 'ret', 'rf_next', 'market_cap']))
tr = pd.read_parquet(f'{P}/tradable.parquet', columns=['coin_id', 't', 'tradable'])
w = w[w.univ & w.ret.notna()].merge(tr, on=['coin_id', 't'], how='left'); w['tradable'] = w.tradable.fillna(False).astype(bool)
w['xr'] = w.ret - w.rf_next
SEED = 20261215
rng = None   # set per (universe, window) below, so each cell's draws do not depend on the cells run before it


def prep(d):
    """Arrays sorted by week, with week boundaries, for fast repeated sorting."""
    d = d[d.groupby('t').t.transform('size') >= 5].sort_values('t')
    t = d.t.values; starts = np.r_[0, np.flatnonzero(np.diff(t)) + 1]; ends = np.r_[starts[1:], len(t)]
    return dict(t=np.unique(t), xr=d.xr.values, mc=d.market_cap.values, starts=starts, ends=ends, n=len(d))


def ls_series(A, delta=0.0):
    """One random-score run: weekly VW quintile LS (Q5 - Q1), with an optional planted premium delta."""
    out = np.empty(len(A['starts']))
    score = rng.random(A['n'])
    for k, (a, b) in enumerate(zip(A['starts'], A['ends'])):
        s = score[a:b]; r = np.argsort(np.argsort(s)) / (b - a)          # pct rank in [0,1)
        g = np.minimum((r * 5).astype(int), 4)
        x = A['xr'][a:b] + delta / 2 * (g == 4) - delta / 2 * (g == 0); m = A['mc'][a:b]
        hi = g == 4; lo = g == 0
        out[k] = (x[hi] * m[hi]).sum() / m[hi].sum() - (x[lo] * m[lo]).sum() / m[lo].sum()
    return out


def tstat(x): return x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))


rows = []
for uni in ('full', 'tradable'):
    d = w if uni == 'full' else w[w.tradable]
    for name, (a, b) in WINDOWS.items():
        e = ret_end.reindex(d.t).values
        A = prep(d[(e >= np.datetime64(a)) & (e <= np.datetime64(b))])
        rng = np.random.default_rng([SEED, ('full', 'tradable').index(uni), list(WINDOWS).index(name)])
        if len(A['starts']) < 52: continue
        tp = np.array([tstat(ls_series(A)) for _ in range(N_PLACEBO)])
        r = {'universe': uni, 'window': name, 'weeks': len(A['starts']), 'avg_coins': A['n'] / len(A['starts']),
             'placebo_false_positive_rate': np.mean(np.abs(tp) > 1.96), 'placebo_t_sd': tp.std()}
        for dl in DELTAS:
            tt = np.array([tstat(ls_series(A, dl)) for _ in range(N_POWER)])
            r[f'power_{dl}'] = np.mean(tt > 1.96)
        pw = [(dl, r[f'power_{dl}']) for dl in DELTAS]
        r['mde_80pct'] = next((dl for dl, p in pw if p >= .8), np.nan)
        rows.append(r); print(r, flush=True)
C = pd.DataFrame(rows); C.to_csv(f'{R}/controls.csv', index=False); print(C.round(3).to_string(index=False))
