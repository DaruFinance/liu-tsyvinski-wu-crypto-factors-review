"""Portfolio sorts, factors and spanning regressions in the paper's design.

Sorts: each formation week t, coins in the universe are put in quantile groups on a characteristic;
portfolio return = value-weighted (market cap at end of t) return over week t+1, minus rf of t+1.
Long-short = top group minus bottom group (5-1), as the paper reports it (size spreads come out negative).
t-stats: plain (the paper's), plus Newey-West with 4 lags as a check.
"""
import numpy as np, pandas as pd

# 25 characteristics of the 2019 draft, plus r4_1 from the Nov 2019 slides / JF version (which drops RETSKEW and RETKURT): 26 in all
CHARS = ['MCAP', 'PRC', 'MAXDPRC', 'AGE', 'r1_0', 'r2_0', 'r3_0', 'r4_0', 'r4_1', 'r8_0', 'r16_0', 'r50_0', 'r100_0',
         'VOL', 'PRCVOL', 'VOLSCALED', 'BETA', 'BETA2', 'IDIOVOL', 'RETVOL', 'RETSKEW', 'RETKURT', 'MAXRET', 'DELAY',
         'STDPRCVOL', 'DAMIHUD']
NINE = ['MCAP', 'PRC', 'MAXDPRC', 'r1_0', 'r2_0', 'r3_0', 'r4_0', 'PRCVOL', 'STDPRCVOL']          # draft's nine
TEN = NINE + ['r4_1']                                                                             # slides' / JF's ten
# Nov 2019 slides (sample Jan 2014 - Jun 2019): 5-1 means of the ten significant strategies, and the Kraken/Coinbase/Bitfinex USD subset
SLIDES_LS = {'MCAP': -.042, 'PRC': -.030, 'MAXDPRC': -.031, 'r1_0': .025, 'r2_0': .035, 'r3_0': .045, 'r4_0': .023, 'r4_1': .023, 'PRCVOL': -.024, 'STDPRCVOL': -.023}
SLIDES_EXCH_LS = {'MCAP': -.022, 'PRC': -.026, 'MAXDPRC': -.027, 'r1_0': .061, 'r2_0': .053, 'r3_0': .040, 'r4_0': .046, 'r4_1': .022, 'PRCVOL': -.025, 'STDPRCVOL': -.039}

# paper (2019 draft) long-short 5-1 means and t-stats, Tables 3-7
PAPER_LS = {'MCAP': (-.034, -2.557), 'PRC': (-.039, -2.420), 'MAXDPRC': (-.041, -2.483), 'AGE': (-.005, -.358),
            'r1_0': (.027, 1.994), 'r2_0': (.033, 2.442), 'r3_0': (.041, 2.742), 'r4_0': (.025, 2.002),
            'r8_0': (.006, .421), 'r16_0': (.004, .310), 'r50_0': (-.008, -.764), 'r100_0': (-.011, -.804),
            'VOL': (-.002, -.170), 'PRCVOL': (-.032, -2.016), 'VOLSCALED': (-.016, -1.332), 'BETA': (-.013, -1.256),
            'BETA2': (-.012, -1.191), 'IDIOVOL': (.009, .682), 'RETVOL': (-.017, -1.237), 'RETSKEW': (.005, .383),
            'RETKURT': (.006, .647), 'MAXRET': (-.006, -.441), 'DELAY': (-.001, -.159), 'STDPRCVOL': (-.030, -2.269),
            'DAMIHUD': (.026, 1.478), 'r4_1': (np.nan, np.nan)}


def tstat(x):
    x = pd.Series(x).dropna(); return x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan


def nw_t(x, lags=4):
    x = pd.Series(x).dropna().values; n = len(x)
    if n < 10: return np.nan
    e = x - x.mean(); s = e @ e / n
    for l in range(1, lags + 1): s += 2 * (1 - l / (lags + 1)) * (e[l:] @ e[:-l]) / n
    return x.mean() / np.sqrt(s / n)


def groups(v, n, cuts=None):
    """Quantile group 1..n within one week (ties broken by rank order). cuts: e.g. (.3,.7) for 30/40/30."""
    r = v.rank(method='first', pct=True)
    if cuts is None: cuts = np.arange(1, n) / n
    return np.searchsorted(np.asarray(cuts), r.values, side='left') + 1


def sort_portfolios(w, char, n=5, weight='vw', retcol='ret', cuts=None):
    """Weekly excess returns of the n portfolios (columns 1..n) and 'LS' = n - 1. Index: formation week t."""
    s = w[w.univ & w[char].notna() & w[retcol].notna()][['t', char, retcol, 'market_cap', 'rf_next']]
    s = s[s.groupby('t')[char].transform('size') >= n]
    s['g'] = s.groupby('t')[char].transform(lambda v: groups(v, n, cuts))
    s['wt'] = s.market_cap if weight == 'vw' else 1.0
    s['xr'] = s[retcol] - s.rf_next
    p = (s.xr * s.wt).groupby([s.t, s.g]).sum() / s.wt.groupby([s.t, s.g]).sum()
    p = p.unstack('g'); p['LS'] = p[n] - p[1]
    p['n_coins'] = s.groupby('t').size()
    return p


def summarize(p, n=5):
    cols = list(range(1, n + 1)) + ['LS']
    return pd.DataFrame({'mean': p[cols].mean(), 't': [tstat(p[c]) for c in cols], 't_nw': [nw_t(p[c]) for c in cols]}, index=cols)


def factors(w, retcol='ret'):
    """CMKT (value-weighted universe), CSMB (small - big, 30/40/30 on MCAP), CMOM (top - bottom, 30/40/30 on r3_0)."""
    u = w[w.univ & w[retcol].notna()]
    mk = ((u[retcol] - u.rf_next) * u.market_cap).groupby(u.t).sum() / u.market_cap.groupby(u.t).sum()
    sz = sort_portfolios(w, 'MCAP', n=3, retcol=retcol, cuts=(.3, .7))
    mo = sort_portfolios(w, 'r3_0', n=3, retcol=retcol, cuts=(.3, .7))
    return pd.DataFrame({'CMKT': mk, 'CSMB': sz[1] - sz[3], 'CMOM': mo[3] - mo[1]})


def ols(y, X):
    d = pd.concat([y.rename('y'), X], axis=1).dropna()
    A = np.c_[np.ones(len(d)), d[X.columns].values]; b, *_ = np.linalg.lstsq(A, d.y.values, rcond=None)
    e = d.y.values - A @ b; s2 = e @ e / (len(d) - A.shape[1]); se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
    r2 = 1 - (e @ e) / ((d.y - d.y.mean()) @ (d.y - d.y.mean()))
    return dict(zip(['alpha'] + list(X.columns), b)), dict(zip(['alpha'] + list(X.columns), b / se)), r2, len(d)


def spanning(p_ls, F, models=(('CMKT',), ('CMKT', 'CSMB'), ('CMKT', 'CMOM'), ('CMKT', 'CSMB', 'CMOM'))):
    rows = []
    for m in models:
        b, t, r2, n = ols(p_ls, F[list(m)])
        rows.append({'model': '+'.join(m), 'alpha': b['alpha'], 't_alpha': t['alpha'], 'r2': r2, 'n_weeks': n,
                     **{f'b_{k}': b[k] for k in m}, **{f't_{k}': t[k] for k in m}})
    return pd.DataFrame(rows)


def double_sort_mom(w, retcol='ret'):
    """Median size split, then momentum (r3_0) quintiles inside each half; LS per half."""
    s = w[w.univ & w.r3_0.notna() & w[retcol].notna()].copy()
    s['half'] = s.groupby('t').MCAP.transform(lambda v: groups(v, 2))
    out = {}
    for h, lab in ((1, 'below_median'), (2, 'above_median')):
        p = sort_portfolios(s[s.half == h].assign(univ=True), 'r3_0', retcol=retcol)
        out[lab] = (p.LS.mean(), tstat(p.LS), len(p.LS.dropna()))
    return out


def short_btc(w, char, long_group, retcol='ret', n=5):
    """Long the 'good' quintile, short Bitcoin (paper Section 5.1)."""
    p = sort_portfolios(w, char, n=n, retcol=retcol)
    b = w[w.coin_id == 'bitcoin'].set_index('t')
    btc = b[retcol] - b.rf_next
    return (p[long_group] - btc.reindex(p.index)).rename(f'{char}_q{long_group}_minus_btc')
