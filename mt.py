"""Multiple testing on the 25 long-short series of a window:
- BH-FDR (5%) on two-sided p-values of the plain t-stats;
- Romano-Wolf stepdown (studentized max-|t|, circular block bootstrap, 4-week blocks, 5,000 draws, centred);
- Harvey-Liu-Zhu |t| > 3 hurdle;
- Deflated Sharpe Ratio (Bailey & Lopez de Prado 2014) for 3-week momentum, trials = the 8 momentum horizons.
"""
import numpy as np, pandas as pd
from scipy import stats


def bh(p, q=.05):
    p = np.asarray(p); m = len(p); o = np.argsort(p); thr = q * np.arange(1, m + 1) / m
    ok = p[o] <= thr; k = np.max(np.where(ok)[0]) + 1 if ok.any() else 0
    rej = np.zeros(m, bool); rej[o[:k]] = True
    adj = np.minimum.accumulate((p[o] * m / np.arange(1, m + 1))[::-1])[::-1]; padj = np.empty(m); padj[o] = np.minimum(adj, 1)
    return rej, padj


def block_idx(T, b, rng):
    starts = rng.integers(0, T, size=int(np.ceil(T / b))); return (starts[:, None] + np.arange(b)[None, :]).ravel()[:T] % T


def romano_wolf(X, B=5000, block=4, seed=7):
    """X: T x K matrix of weekly LS returns (complete rows). Returns stepdown adjusted p-values."""
    X = np.asarray(X); T, K = X.shape; rng = np.random.default_rng(seed)
    mu = X.mean(0); sd = X.std(0, ddof=1); t = mu / (sd / np.sqrt(T))
    Xc = X - mu; tb = np.empty((B, K))
    for i in range(B):
        x = Xc[block_idx(T, block, rng)]; tb[i] = x.mean(0) / (x.std(0, ddof=1) / np.sqrt(T))
    order = np.argsort(-np.abs(t)); p = np.empty(K); prev = 0
    for j, k in enumerate(order):
        rest = order[j:]; mx = np.abs(tb[:, rest]).max(1)
        prev = max(prev, (mx >= abs(t[k])).mean()); p[k] = prev
    return t, p


def dsr(sr_best, sr_trials, T, skew, kurt):
    """Probability the best weekly Sharpe beats the expected max of N unskilled trials (per-period Sharpe units)."""
    N = len(sr_trials); v = np.var(sr_trials, ddof=1); g = 0.5772156649
    e_max = np.sqrt(v) * ((1 - g) * stats.norm.ppf(1 - 1 / N) + g * stats.norm.ppf(1 - 1 / (N * np.e)))
    z = (sr_best - e_max) * np.sqrt(T - 1) / np.sqrt(1 - skew * sr_best + (kurt - 1) / 4 * sr_best ** 2)
    return stats.norm.cdf(z), e_max


def run(ls: dict):
    """ls: name -> weekly LS series. Uses weeks where all series exist for Romano-Wolf; per-series t for the rest."""
    names = list(ls); D = pd.concat(ls, axis=1)
    t = np.array([D[c].mean() / (D[c].std() / np.sqrt(D[c].notna().sum())) for c in names])
    n = np.array([D[c].notna().sum() for c in names])
    p = 2 * stats.t.sf(np.abs(t), n - 1)
    rej, padj = bh(p)
    C = D.dropna(); _, prw = romano_wolf(C.values)
    out = pd.DataFrame({'t': t, 'p': p, 'bh_padj': padj, 'bh_reject_5pct': rej, 'rw_padj': prw, 'rw_reject_5pct': prw < .05,
                        'hlz_t_gt_3': np.abs(t) > 3, 'weeks': n, 'rw_weeks': len(C)}, index=names)
    mom = [c for c in names if c.startswith('r') and c.endswith('_0')]
    srs = np.array([D[c].mean() / D[c].std() for c in mom]); x = D['r3_0'].dropna()
    prob, emax = dsr(x.mean() / x.std(), srs, len(x), stats.skew(x), stats.kurtosis(x, fisher=False))
    return out, {'dsr_prob_r3_0': prob, 'expected_max_weekly_sr_8_trials': emax, 'r3_0_weekly_sr': x.mean() / x.std(), 'momentum_trials': len(mom)}
