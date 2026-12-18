"""Check chars.py against direct computations on random coin-weeks."""
import numpy as np, pandas as pd
from paths import DATA
P = f'{DATA}/panel'
w = pd.read_parquet(f'{P}/weekly_last.parquet'); d = pd.read_parquet(f'{P}/daily_clean.parquet'); wk = pd.read_parquet(f'{P}/weeks.parquet')
cm = pd.read_parquet(f'{P}/cmkt_daily.parquet').set_index('date').cmkt_d
rf = pd.read_parquet(f'{DATA}/ref/rf_daily.parquet').set_index('date').rf.reindex(cm.index).ffill().fillna(0) * 252 / 365
x = cm - rf
# 1) week calendar
c = wk.assign(y=wk.week_end.dt.year)
assert (c.groupby('y').size().loc[2014:2025] == 52).all(); assert set(c.ndays.unique()) <= {7, 8, 9}
assert c[(c.y == 2016) & (c.wid % 100 == 52)].ndays.iloc[0] == 9 and c[(c.y == 2017) & (c.wid % 100 == 52)].ndays.iloc[0] == 8
# 2) rolling regressions vs lstsq
s = w[w.univ & w.BETA.notna()].sample(40, random_state=3); errs = []
for _, r in s.iterrows():
    e = wk.set_index('wid').loc[r.wid]; first = e.week_end - pd.Timedelta(days=int(e.ndays) - 1)
    win = pd.date_range(first - pd.Timedelta(days=365), first - pd.Timedelta(days=1))
    y = d[d.coin_id == r.coin_id].set_index('date').ret_d.reindex(win) - rf.reindex(win)
    X = pd.DataFrame({'m': x.reindex(win), 'm1': x.shift(1).reindex(win), 'm2': x.shift(2).reindex(win)})
    ok = y.notna() & X.notna().all(1); yy = y[ok].values; XX = X[ok].values
    A1 = np.c_[np.ones(len(yy)), XX[:, 0]]; b1, *_ = np.linalg.lstsq(A1, yy, rcond=None); res1 = yy - A1 @ b1
    A3 = np.c_[np.ones(len(yy)), XX]; b3, *_ = np.linalg.lstsq(A3, yy, rcond=None); res3 = yy - A3 @ b3
    sst = ((yy - yy.mean()) ** 2).sum(); delay = (1 - (res3 ** 2).sum() / sst) - (1 - (res1 ** 2).sum() / sst)
    errs.append((ok.sum() - r.reg_n, b1[1] - r.BETA, np.sqrt((res1 ** 2).sum() / (len(yy) - 2)) - r.IDIOVOL, delay - r.DELAY))
e = np.abs(np.array(errs)); print('max |diff| n, beta, idiovol, delay:', e.max(0))
# winsorized values can differ from raw: only compare rows not at the clip bounds
# 3) momentum + next-week return on random rows
s = w[w.univ & w.r3_0.notna() & w.ret_next.notna()].sample(200, random_state=5)
end = wk.set_index('t').week_end
for _, r in s.iterrows():
    p = d[d.coin_id == r.coin_id].set_index('date').price
    assert abs(p[end[r.t]] / p[end[r.t - 3]] - 1 - r.r3_0) < 1e-9 and abs(p[end[r.t + 1]] / p[end[r.t]] - 1 - r.ret_next) < 1e-9
print('momentum and next-week return: 200/200 match')
