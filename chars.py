"""Weekly characteristics (paper Table 2), universe flag, next-week returns and market factor.

Input: panel/daily_clean.parquet, panel/weeks.parquet, panel/weekly_raw.parquet (panel.py), ref/rf_daily.parquet.
Output: panel/weekly.parquet (one row per coin-week: chars at formation week t, return over week t+1),
        panel/cmkt.parquet (weekly market return and rf).

Everything at formation week t uses data up to the last day of week t only.
"""
import numpy as np, pandas as pd, sys, os

P = os.environ.get('LTW_PANEL', '/mnt/f/ltw_2022/panel')
MIN_REG_DAYS = 60          # daily obs needed in the 365-day window for BETA / IDIOVOL / DELAY (not stated in paper)


def rf_weekly(weeks):
    rf = pd.read_parquet('/mnt/f/ltw_2022/ref/rf_daily.parquet')          # columns date, rf (daily decimal, per trading day)
    cal = pd.DataFrame({'date': pd.date_range(weeks.week_end.min() - pd.Timedelta(days=9), weeks.week_end.max(), freq='D')})
    cal = cal.merge(rf, on='date', how='left')
    # Ken French RF is per trading day; spread each trading day's accrual over the calendar days until the next one
    cal['rf'] = cal.rf.ffill() * 252 / 365
    cal['rf'] = cal.rf.fillna(cal.rf.dropna().iloc[-1] if cal.rf.notna().any() else 0.0)
    w = weeks.copy(); start = w.week_end.shift().fillna(w.week_end.iloc[0] - pd.Timedelta(days=7))
    s = cal.set_index('date').rf
    w['rf'] = [float(np.prod(1 + s.loc[a + pd.Timedelta(days=1):b]) - 1) for a, b in zip(start, w.week_end)]
    w['rf_carried'] = w.week_end > rf.date.max()      # rf after the end of the French file = last value carried
    return w[['wid', 't', 'rf', 'rf_carried']]


def rolling_reg(daily, weeks):
    """BETA, IDIOVOL, DELAY from daily excess returns over the 365 days before each formation week."""
    d = daily[['coin_id', 'date', 'ret_d', 'market_cap']].copy()
    dates = pd.date_range(d.date.min(), d.date.max(), freq='D'); di = {x: i for i, x in enumerate(dates)}
    # daily value-weighted market: coins with market cap > $1M the previous day, weights = previous-day market cap
    d = d.sort_values(['coin_id', 'date'])
    d['w_prev'] = d.groupby('coin_id').market_cap.shift()
    d.loc[(d.date - d.groupby('coin_id').date.shift()).dt.days != 1, 'w_prev'] = np.nan
    m = d[(d.w_prev > 1e6) & d.ret_d.notna()]
    mk = (m.ret_d * m.w_prev).groupby(m.date).sum() / m.w_prev.groupby(m.date).sum()
    mk = mk.reindex(dates)
    rf = pd.read_parquet('/mnt/f/ltw_2022/ref/rf_daily.parquet').set_index('date').rf.reindex(dates).ffill().fillna(0) * 252 / 365
    x0 = (mk - rf).values; x1 = np.r_[np.nan, x0[:-1]]; x2 = np.r_[np.nan, np.nan, x0[:-2]]
    # only coins that are ever in the $1M universe need these
    ever = d.loc[d.market_cap > 1e6, 'coin_id'].unique(); d = d[d.coin_id.isin(ever)]
    cid = {c: i for i, c in enumerate(ever)}
    Y = np.full((len(dates), len(ever)), np.nan, dtype=np.float64)
    Y[d.date.map(di).values, d.coin_id.map(cid).values] = d.ret_d.values - rf.values[d.date.map(di).values]
    ok = ~np.isnan(Y) & ~np.isnan(x2)[:, None] & ~np.isnan(x0)[:, None]
    Y0 = np.where(ok, Y, 0.0); O = ok.astype(np.float64)
    X = [np.nan_to_num(v) for v in (x0, x1, x2)]
    # windowed sums of everything the two regressions need, per coin (masked by the coin's availability);
    # each term is built and cumulated in place (float64), one at a time, to keep peak memory at ~15 matrices
    def term(k):
        if k == 'n': return O.copy()
        if k == 'y': return Y0.copy()
        if k == 'yy': return Y0 * Y0
        if k.endswith('y'): return Y0 * X[int(k[1])][:, None]
        if len(k) == 2: return O * X[int(k[1])][:, None]
        return O * (X[int(k[1])] * X[int(k[3])])[:, None]
    keys = ['n', 'y', 'yy'] + [f'x{i}' for i in range(3)] + [f'x{i}y' for i in range(3)] + [f'x{i}x{j}' for i in range(3) for j in range(i, 3)]
    C = {}
    for k in keys:
        a = term(k); np.cumsum(a, axis=0, out=a); C[k] = a
    del Y0, O
    out = []
    for _, r in weeks.iterrows():
        # window: the 365 days before the formation week (ends the day before the week's first day)
        first = r.week_end - pd.Timedelta(days=int(r.ndays) - 1)
        e = di.get(first - pd.Timedelta(days=1)); s = di.get(first - pd.Timedelta(days=365))
        if e is None or s is None: continue
        S = {k: C[k][e] - (C[k][s - 1] if s > 0 else 0.0) for k in C}
        n = S['n']; good = n >= MIN_REG_DAYS
        if not good.any(): continue
        def solve(k):  # OLS of y on [1, x0..x_{k-1}] from sums; returns SSR
            idx = ['1'] + [f'x{i}' for i in range(k)]
            def sxx(a, b):
                if a == '1' and b == '1': return S['n']
                if a == '1': return S[b]
                if b == '1': return S[a]
                a, b = sorted([a, b]); return S[a + b]            # e.g. 'x0' + 'x1' -> 'x0x1'
            A = np.stack([np.stack([sxx(a, b) for b in idx], -1) for a in idx], -2)
            v = np.stack([S['y'] if a == '1' else S[f'{a}y'] for a in idx], -1)
            beta = np.full(v.shape, np.nan)
            g = good & (np.abs(np.linalg.det(np.where(good[:, None, None], A, np.eye(len(idx))))) > 1e-18)
            beta[g] = np.linalg.solve(A[g], v[g][..., None])[..., 0]
            ssr = S['yy'] - 2 * np.einsum('ij,ij->i', beta, v) + np.einsum('ij,ijk,ik->i', beta, A, beta)
            return beta, np.maximum(ssr, 0), g
        b1, ssr1, g1 = solve(1); b3, ssr3, g3 = solve(3)
        sst = S['yy'] - S['y'] ** 2 / np.where(n > 0, n, np.nan)
        r2_1 = 1 - ssr1 / sst; r2_3 = 1 - ssr3 / sst
        res = pd.DataFrame({'coin_id': ever, 'wid': r.wid, 'BETA': b1[:, 1], 'IDIOVOL': np.sqrt(ssr1 / np.maximum(n - 2, 1)),
                            'DELAY': r2_3 - r2_1, 'reg_n': n})
        out.append(res[good & g1])
    return pd.concat(out, ignore_index=True), pd.DataFrame({'date': dates, 'cmkt_d': mk.values})


def build(delist='last'):
    daily = pd.read_parquet(f'{P}/daily_clean.parquet')
    weeks = pd.read_parquet(f'{P}/weeks.parquet'); wr = pd.read_parquet(f'{P}/weekly_raw.parquet')
    # ---- within-week daily stats (formation week) ----
    daily = daily.merge(weeks[['wid', 't']], on='wid')
    daily['absret_per_dvol'] = daily.ret_d.abs() / daily.dollar_vol.where(daily.dollar_vol > 0)
    daily['coin_vol'] = daily.volume / daily.price
    g = daily.groupby(['coin_id', 'wid'])
    ws = pd.DataFrame({
        'MAXDPRC': g.price.max(), 'avg_coin_vol': g.coin_vol.mean(), 'avg_dvol': g.dollar_vol.mean(),
        'RETVOL': g.ret_d.std(), 'RETSKEW': g.ret_d.skew(), 'RETKURT': g.ret_d.apply(lambda s: s.kurt()),
        'MAXRET': g.ret_d.max(), 'sd_dvol': g.dollar_vol.std(), 'DAMIHUD': g.absret_per_dvol.mean(),
        'n_days': g.price.count()}).reset_index()
    first_seen = daily.dropna(subset=['price']).groupby('coin_id').t.min().rename('t_first')
    del g
    w = wr.merge(ws, on=['coin_id', 'wid'], how='left').merge(first_seen, on='coin_id', how='left')
    w = w.sort_values(['coin_id', 't']).reset_index(drop=True)
    gw = w.groupby('coin_id', sort=False)
    # ---- characteristics ----
    w['MCAP'] = np.log(w.market_cap); w['PRC'] = np.log(w.price); w['MAXDPRC'] = np.log(w.MAXDPRC)
    w['AGE'] = w.t - w.t_first
    px = w.price
    for k in (1, 2, 3, 4, 8, 16, 50, 100):
        lag = gw.price.shift(k); tl = gw.t.shift(k)
        w[f'r{k}_0'] = np.where(w.t - tl == k, px / lag - 1, np.nan)
    # slides / JF version: one-to-four-week momentum r4_1 = price(t-1) / price(t-4) - 1 (skips the latest week)
    p1 = gw.price.shift(1); p4 = gw.price.shift(4)
    w['r4_1'] = np.where((w.t - gw.t.shift(4) == 4) & (w.t - gw.t.shift(1) == 1), p1 / p4 - 1, np.nan)
    w['VOL'] = np.log(w.avg_coin_vol.where(w.avg_coin_vol > 0)); w['PRCVOL'] = np.log(w.avg_dvol.where(w.avg_dvol > 0))
    w['VOLSCALED'] = np.log((w.avg_dvol / w.market_cap).where(w.avg_dvol > 0))
    w['STDPRCVOL'] = np.log(w.sd_dvol.where(w.sd_dvol > 0))
    reg, cm_d = rolling_reg(daily, weeks)
    w = w.merge(reg, on=['coin_id', 'wid'], how='left'); w['BETA2'] = w.BETA ** 2
    # ---- next-week return (held over week t+1) ----
    nx_px = gw.price.shift(-1); nx_t = gw.t.shift(-1); nx_last = gw.px_lastobs.shift(-1)
    adj = (nx_t - w.t) == 1
    w['ret_next'] = np.where(adj & nx_px.notna(), nx_px / w.price - 1, np.nan)
    import clean
    nx_mc = gw.market_cap.shift(-1)
    ok = clean.weekly_return_ok(w.price.values, nx_px.values, w.market_cap.values, np.where(adj, nx_mc.values, np.nan))
    w['ret_bad'] = adj & nx_px.notna() & ~ok
    w.loc[w.ret_bad, 'ret_next'] = np.nan
    # coin present at end of t but no end-of-week price in t+1: it stopped trading during t+1 (or a gap)
    # dead for good = no later data AND the coin's last price is > 30 days before the end of the data (not just the sample end)
    last_px_date = daily.dropna(subset=['price']).groupby('coin_id').date.max()
    alive_at_end = w.coin_id.map(last_px_date) >= daily.date.max() - pd.Timedelta(days=30)
    later_any = (gw.t.transform('max') > w.t) | alive_at_end
    stop = w.price.notna() & w.ret_next.isna()
    w['delist_week'] = stop
    w['ret_next_last'] = np.where(stop & adj & nx_last.notna(), nx_last / w.price - 1, np.where(stop, 0.0, np.nan))   # sell at last observed price
    # the same R4 check on this path: a last-observed price that moved > 100x with no end-of-week market cap is a
    # redenomination or bad print, not a return (plebbit, May 2026: price x6,600 overnight, market cap flat)
    fb_ok = clean.weekly_return_ok(w.price.values, nx_last.values, w.market_cap.values, np.full(len(w), np.nan))
    fb_bad = stop & adj & nx_last.notna() & ~fb_ok
    w['ret_bad'] = w.ret_bad | fb_bad
    w.loc[fb_bad, 'ret_next_last'] = np.nan
    w['ret_next_m100'] = np.where(stop & ~later_any, -1.0, w.ret_next_last)                                           # dead for good -> -100%
    w.loc[w.ret_bad, ['ret_next_last', 'ret_next_m100']] = np.nan     # an unusable return stays unusable in every variant
    if delist == 'last': w['ret'] = w.ret_next.fillna(w.ret_next_last)
    elif delist == 'm100': w['ret'] = w.ret_next.fillna(w.ret_next_m100)
    else: w['ret'] = w.ret_next
    # ---- universe at formation week t ----
    w['univ'] = w.price.notna() & w.volume.notna() & (w.market_cap > 1e6)
    # ---- winsorize non-return characteristics 1/99 within the universe each week ----
    NR = ['MCAP', 'PRC', 'MAXDPRC', 'AGE', 'VOL', 'PRCVOL', 'VOLSCALED', 'BETA', 'BETA2', 'IDIOVOL', 'RETVOL', 'RETSKEW', 'RETKURT', 'MAXRET', 'DELAY', 'STDPRCVOL', 'DAMIHUD']
    u = w.univ
    for c in NR:
        q = w[u].groupby('wid')[c].quantile([.01, .99]).unstack()
        lo = w.wid.map(q[0.01]); hi = w.wid.map(q[0.99])
        w.loc[u, c] = w.loc[u, c].clip(lo[u], hi[u])
    rf = rf_weekly(weeks)
    w = w.merge(rf[['wid', 'rf']], on='wid')
    # market factor: value-weighted (formation-week market cap) next-week return of the universe, minus rf of week t+1
    rf_next = rf.set_index('t').rf.shift(-1)
    w['rf_next'] = w.t.map(rf_next)
    uu = w[u & w.ret.notna()]
    mk = (uu.ret * uu.market_cap).groupby(uu.t).sum() / uu.market_cap.groupby(uu.t).sum()
    cm = pd.DataFrame({'t': mk.index, 'mkt_next': mk.values}); cm['rf_next'] = cm.t.map(rf_next); cm['CMKT_next'] = cm.mkt_next - cm.rf_next
    cm = cm.merge(weeks[['t', 'wid', 'week_end']], on='t')
    w.to_parquet(f'{P}/weekly_{delist}.parquet', index=False); cm.to_parquet(f'{P}/cmkt_{delist}.parquet', index=False)
    cm_d.to_parquet(f'{P}/cmkt_daily.parquet', index=False)
    print('R4 unusable weekly returns in universe:', int((w.ret_bad & w.univ).sum()))
    print('coin-weeks', len(w), 'in universe', int(u.sum()), 'delist-week rows in universe', int((w.delist_week & u).sum()))


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'last')
