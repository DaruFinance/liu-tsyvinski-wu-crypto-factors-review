"""Implementable versions of the paper's nine strategies and the three factors, inside the tradable universe.

Long leg: the 'good' quintile, value-weighted, spot, tradable coins only.
Short leg: the 'bad' quintile restricted to coins with a Binance perp that day (value-weighted); funding is earned/paid.
Before perps existed (or a week with no shortable coin in the bad quintile) the short leg is Bitcoin's perp, and before
Bitcoin's perp (Sep 2019) the strategy is reported long-only and long-minus-Bitcoin (gross; BTC could not be shorted in our data).
Costs per side = |change in weight| x (taker fee + half-spread). Weights drift with returns between rebalances.
Break-even cost = gross mean / mean turnover (the one-side cost per unit traded that wipes the return out).
"""
import sys, os, numpy as np, pandas as pd
from analysis import groups, tstat, nw_t

P = os.environ.get('LTW_PANEL', '/mnt/f/ltw_2022/panel')
GOOD = {'MCAP': 1, 'PRC': 1, 'MAXDPRC': 1, 'PRCVOL': 1, 'STDPRCVOL': 1, 'r1_0': 5, 'r2_0': 5, 'r3_0': 5, 'r4_0': 5, 'r4_1': 5}
PERP_FEE = .0005
COSTS = os.environ.get('LTW_COSTS', 'fee_10bp')     # fee_only | fee_10bp | fee_ar (Abdi-Ranaldo from daily bars: an upper bound)


def leg_weights(s, mask):
    x = s[mask]; return (x.market_cap / x.groupby('t').market_cap.transform('sum')).rename('w')


def turnover_cost(W, R, C):
    """W: weights (t x coin) at formation, R: coin returns over t+1, C: one-side cost rate per coin at t. Returns turnover and cost per t."""
    W = W.fillna(0); R = R.reindex_like(W).fillna(0); C = C.reindex_like(W)
    drift = W * (1 + R); drift = drift.div(drift.sum(1).replace(0, np.nan), axis=0).fillna(0)
    prev = drift.shift().fillna(0)
    dw = (W - prev).abs()
    return dw.sum(1), (dw * C.fillna(C.stack().median())).sum(1)


def run(w, tr, char, n=5, cuts=None, uni='tradable'):
    s = w[w.univ & w[char].notna() & w.ret.notna()].merge(tr, on=['coin_id', 't'], how='left')
    for c in ('tradable', 'shortable'): s[c] = s[c].fillna(False).astype(bool)
    if uni == 'tradable': s = s[s.tradable]
    s = s[s.groupby('t')[char].transform('size') >= n].copy()
    s['g'] = s.groupby('t')[char].transform(lambda v: groups(v, n, cuts))
    hs = {'fee_only': 0.0, 'fee_10bp': .0010, 'fee_ar': s.half_spread.fillna(s.half_spread.median())}[COSTS]
    s['cost_spot'] = s.fee.fillna(.0026) + hs
    s['cost_perp'] = PERP_FEE + hs
    s['xr'] = s.ret - s.rf_next
    good = GOOD.get(char, n); bad = 1 if good == n else n
    L = s[s.g == good]; S = s[s.g == bad]
    wl = L.market_cap / L.groupby('t').market_cap.transform('sum')
    long_g = (wl * L.xr).groupby(L.t).sum()
    Wl = pd.DataFrame({'t': L.t, 'c': L.coin_id, 'w': wl}).pivot(index='t', columns='c', values='w')
    Rl = L.pivot(index='t', columns='coin_id', values='ret'); Cl = L.pivot(index='t', columns='coin_id', values='cost_spot')
    to_l, cost_l = turnover_cost(Wl, Rl, Cl)
    Ss = S[S.shortable]
    ws = Ss.market_cap / Ss.groupby('t').market_cap.transform('sum')
    short_r = (ws * Ss.ret).groupby(Ss.t).sum(); fund = (ws * Ss.funding_next.fillna(0)).groupby(Ss.t).sum()
    Ws = pd.DataFrame({'t': Ss.t, 'c': Ss.coin_id, 'w': ws}).pivot(index='t', columns='c', values='w')
    Rs = Ss.pivot(index='t', columns='coin_id', values='ret'); Cs = Ss.pivot(index='t', columns='coin_id', values='cost_perp')
    to_s, cost_s = turnover_cost(Ws, Rs, Cs)
    # Bitcoin perp as the fallback short leg
    b = w[w.coin_id == 'bitcoin'].set_index('t').merge(tr[tr.coin_id == 'bitcoin'].set_index('t')[['shortable', 'funding_next']], left_index=True, right_index=True, how='left')
    idx = long_g.index
    out = pd.DataFrame(index=idx)
    out['long_gross'] = long_g; out['long_net'] = long_g - cost_l.reindex(idx).fillna(0); out['turnover_long'] = to_l.reindex(idx)
    has_short = short_r.reindex(idx).notna()
    btc_ok = b.shortable.reindex(idx).fillna(False).astype(bool)
    out['short_leg'] = np.where(has_short, 'perp_quintile', np.where(btc_ok, 'btc_perp', 'none'))
    sr = short_r.reindex(idx).where(has_short, b.ret.reindex(idx))
    fu = fund.reindex(idx).where(has_short, b.funding_next.reindex(idx).fillna(0))
    cs = cost_s.reindex(idx).where(has_short, 2 * PERP_FEE)     # BTC perp hedge rebalanced fully each week (upper bound)
    out['ls_gross'] = np.where(out.short_leg != 'none', long_g + s.groupby('t').rf_next.first().reindex(idx) - sr, np.nan)
    out['ls_net'] = out.ls_gross + fu - cost_l.reindex(idx).fillna(0) - cs
    out['turnover_total'] = out.turnover_long + np.where(has_short, to_s.reindex(idx), 2.0)
    out['long_minus_btc_gross'] = long_g - (b.ret - b.rf_next).reindex(idx)
    out['n_long'] = L.groupby('t').size().reindex(idx); out['n_short_perp'] = Ss.groupby('t').size().reindex(idx)
    return out


def summary(o, col):
    x = o[col].dropna(); return {'mean': x.mean(), 't': tstat(x), 't_nw': nw_t(x), 'weeks': len(x)}


if __name__ == '__main__':
    from replicate_windows import WINDOWS, window
    from universe import drop_stables_oos
    w = drop_stables_oos(pd.read_parquet(f'{P}/weekly_last.parquet')); tr = pd.read_parquet(f'{P}/tradable.parquet')
    R = os.environ.get('LTW_TRAD_OUT', '/home/daru/research_reviews/ltw_2022/results/tradable'); os.makedirs(R, exist_ok=True)
    rows = []
    for costs in ('fee_only', 'fee_10bp', 'fee_ar'):
        COSTS = costs
        for c in GOOD:
            o = run(w, tr, c); o.to_parquet(f'{R}/{c}_{costs}_weekly.parquet')
            for name, (a, b_) in WINDOWS.items():
                x = window(o, a, b_)
                if not len(x): continue
                r = {'strategy': c, 'window': name, 'costs': costs, 'avg_long_coins': x.n_long.mean(),
                     'share_weeks_perp_short': (x.short_leg == 'perp_quintile').mean()}
                for col in ('long_gross', 'long_net', 'long_minus_btc_gross', 'ls_gross', 'ls_net'):
                    sm = summary(x, col); r[f'{col}_mean'] = sm['mean']; r[f'{col}_t'] = sm['t']; r[f'{col}_t_nw'] = sm['t_nw']
                r['turnover_total'] = x.turnover_total.mean()
                r['breakeven_cost_one_side'] = r['ls_gross_mean'] / r['turnover_total'] if r['turnover_total'] else np.nan
                rows.append(r)
    T = pd.DataFrame(rows); T.to_csv(f'{R}/implementable.csv', index=False); print(T.round(4).to_string())
