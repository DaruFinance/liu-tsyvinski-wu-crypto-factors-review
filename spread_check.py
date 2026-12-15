"""Calibrate the cost assumption: measured half-spreads from Binance USD-M perp trades vs the daily-bar Abdi-Ranaldo estimate.

Measured spread: consecutive trades (by trade id) that switch aggressor side (buyer-initiated <-> seller-initiated) within 1 second;
|log price change| across the switch ~ one full spread. Mean per coin-sample after trimming the top 0.5%, halved (median kept too). Read from the first row group
of the month's file only (first hours/days of the month), to keep I/O small.
Sample: 25 random coins with a perp, in June 2021, June 2023, June 2025, stratified by market-cap tercile.
"""
import os, numpy as np, pandas as pd, pyarrow.parquet as pq

T = '/mnt/f/binance_um_trades_parquet'; P = '/mnt/f/ltw_2022/panel'
M = pd.read_parquet(f'{P}/venue_map.parquet'); M = M[(M.venue == 'binance') & (M.kind == 'perp')]
tr = pd.read_parquet(f'{P}/tradable.parquet'); wk = pd.read_parquet(f'{P}/weeks.parquet')
w = pd.read_parquet(f'{P}/weekly_last.parquet', columns=['coin_id', 't', 'market_cap', 'univ'])
rng = np.random.default_rng(11); rows = []
for ym in ('2021-06', '2023-06', '2025-06'):
    t = wk[wk.week_end >= pd.Timestamp(ym + '-01')].t.iloc[0] - 1
    cand = w[(w.t == t) & w.univ].merge(M[['pair', 'coin_id']], on='coin_id').merge(tr[tr.t == t][['coin_id', 'half_spread']], on='coin_id', how='left')
    cand = cand[cand.pair.map(lambda p: os.path.exists(f'{T}/{p}/{p}-trades-{ym}.parquet'))]
    cand['terc'] = pd.qcut(cand.market_cap.rank(method='first'), 3, labels=['small', 'mid', 'large'])
    pick = cand.groupby('terc', observed=True).apply(lambda g: g.sample(min(len(g), 9 if g.name != 'large' else 7), random_state=int(rng.integers(1e9)))).reset_index(drop=True)
    for _, r in pick.iterrows():
        f = pq.ParquetFile(f'{T}/{r.pair}/{r.pair}-trades-{ym}.parquet')
        x = f.read_row_group(0, columns=['id', 'price', 'time', 'is_buyer_maker']).to_pandas().sort_values('id')   # some files interleave days
        lp = np.log(x.price.values.astype(float)); s = x.is_buyer_maker.values; dt = np.diff(x.time.values)
        flip = (s[1:] != s[:-1]) & (dt >= 0) & (dt <= 1000)
        d = np.abs(np.diff(lp))[flip]
        d = d[d <= np.quantile(d, .995)] if len(d) else d                                                        # trim the top 0.5% (book sweeps)
        rows.append({'month': ym, 'pair': r.pair, 'coin_id': r.coin_id, 'mcap_tercile': r.terc, 'market_cap_m': r.market_cap / 1e6,
                     'trades_read': len(x), 'measured_half_spread_bps': d.mean() / 2 * 1e4 if len(d) else np.nan, 'measured_median_bps': np.median(d) / 2 * 1e4 if len(d) else np.nan,
                     'ar_daily_half_spread_bps': r.half_spread * 1e4})
R = pd.DataFrame(rows); R.to_csv('/home/daru/research_reviews/ltw_2022/results/tradable/spread_check.csv', index=False)
print(R.round(1).to_string(index=False))
print(R.groupby(['month', 'mcap_tercile'], observed=True)[['measured_half_spread_bps', 'ar_daily_half_spread_bps']].median().round(1))
