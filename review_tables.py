"""Every number table in the review, generated from results/ (no hand-copied numbers). Writes results/review_tables.md."""
import json, pandas as pd, numpy as np
R = '/home/daru/research_reviews/ltw_2022/results'; F = '/mnt/f/ltw_2022'
out = []
from decimal import Decimal, ROUND_HALF_UP
def pct(x, d=1):  # round half up, as readers and the page's charts do
    return '' if pd.isna(x) else str(Decimal(str(round(float(100 * x), 10))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)) + '%'
def tt(x): return '' if pd.isna(x) else f'{x:.2f}'
NAMES = {'MCAP': 'Size (market cap)', 'PRC': 'Price', 'MAXDPRC': 'Max daily price', 'r1_0': '1-week momentum', 'r2_0': '2-week momentum',
         'r3_0': '3-week momentum', 'r4_0': '4-week momentum', 'r4_1': '1-to-4-week momentum', 'PRCVOL': 'Dollar volume',
         'STDPRCVOL': 'Volatility of dollar volume', 'AGE': 'Coin age', 'RETVOL': 'Return volatility'}

# T1 universe
t1 = pd.read_csv(f'{R}/main_last/table1_universe.csv').set_index('week_end').loc[2014:2018]
out += ['## T1. Coins above $1M market cap, per year', '', '| Year | Paper (CoinMarketCap) | This review (CoinGecko) |', '|---|---|---|']
out += [f'| {y} | {int(r.paper_coins):,} | {int(r.coins):,} |' for y, r in t1.iterrows()] + ['']

# T2 replication of the ten, three windows
win = {'draft_2014_2018': 'Draft sample 2014-2018', 'jf_2014_2020jul': 'Published sample 2014-Jul 2020', 'oos_2020aug_2026nov': 'New data Aug 2020-Nov 2026'}
S = {k: pd.read_csv(f'{R}/main_last/{k}_sorts.csv').set_index('char') for k in win}
TEN = ['MCAP', 'PRC', 'MAXDPRC', 'r1_0', 'r2_0', 'r3_0', 'r4_0', 'r4_1', 'PRCVOL', 'STDPRCVOL']
out += ['## T2. The ten long-short strategies: weekly return (t-stat)', '',
        '| Strategy | Paper, draft 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |', '|---|---|---|---|---|']
for c in TEN:
    p = S['draft_2014_2018'].loc[c]
    paper = f"{pct(p.paper_ls_mean)} ({tt(p.paper_ls_t)})" if not pd.isna(p.paper_ls_mean) else f"{pct(p.slides_ls_mean)} (slides)"
    out.append(f"| {NAMES[c]} | {paper} | " + ' | '.join(f"{pct(S[k].loc[c].ls_mean)} ({tt(S[k].loc[c].ls_t)})" for k in win) + ' |')
out += ['', 'Paper column: 2019 draft, Tables 3-6; 1-to-4-week momentum is from the Nov 2019 slides (sample to Jun 2019, no t-stat given).', '']
for c in ('AGE', 'RETVOL'):
    out.append(f"Not in the paper's ten, significant out of sample: {NAMES[c]} {pct(S['oos_2020aug_2026nov'].loc[c].ls_mean)} (t {tt(S['oos_2020aug_2026nov'].loc[c].ls_t)}).")
out.append('')

# T2b momentum inside each size half (paper: draft section 5.2, 3-week momentum quintiles within median size halves)
MS = {k: pd.read_csv(f'{R}/main_last/{k}_mom_by_size.csv').set_index('half') for k in win}
out += ['## T2b. 3-week momentum inside each half of the size distribution: weekly long-short return (t-stat)', '',
        '| Size half | Paper, draft 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |', '|---|---|---|---|---|']
for h, lab_, pp in (('above_median', 'Above median', '4.2% (significant)'), ('below_median', 'Below median', '0.6% (not significant)')):
    out.append(f'| {lab_} | {pp} | ' + ' | '.join(f"{pct(MS[k].loc[h].ls_mean)} ({tt(MS[k].loc[h].ls_t)})" for k in win) + ' |')
h_ = MS['draft_2014_2018'].loc['above_median']; se_ = abs(h_.ls_mean / h_.ls_t)
out += ['', 'Paper column: 2019 draft, section 5.2 (the draft gives no t-stats for this test).',
        f"Above-median test, 2014-2018: standard error {pct(se_)}; premium caught 80% of the time {pct(2.8 * se_)}; the paper's 4.2% is {(0.042 - h_.ls_mean) / se_:.1f} standard errors above this review's estimate.", '']

# T2c long the good quintile, short Bitcoin (paper: draft Table 12)
PAPER_T12 = {'MCAP': (.034, 2.423), 'PRC': (.039, 2.295), 'MAXDPRC': (.040, 2.358), 'r1_0': (.009, .694), 'r2_0': (.018, 1.498), 'r3_0': (.030, 2.248),
             'r4_0': (.014, 1.204), 'PRCVOL': (.032, 1.896), 'STDPRCVOL': (.030, 2.109)}
SB = {k: pd.read_csv(f'{R}/main_last/{k}_short_btc.csv') for k in win}
for k in SB: SB[k]['char'] = SB[k].strategy.str.replace(r'_q[15]_minus_btc$', '', regex=True); SB[k] = SB[k].set_index('char')
out += ['## T2c. Long the good quintile, short Bitcoin: weekly return (t-stat)', '',
        '| Strategy | Paper, draft 2014-2018 | Ours, 2014-2018 | Caught 80% of the time, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |', '|---|---|---|---|---|---|']
for c in TEN:
    pp = f'{pct(PAPER_T12[c][0])} ({tt(PAPER_T12[c][1])})' if c in PAPER_T12 else ''
    d_ = SB['draft_2014_2018'].loc[c]; mde_ = 2.8 * abs(d_['mean'] / d_.t)
    out.append(f'| {NAMES[c]} | {pp} | {pct(d_["mean"])} ({tt(d_.t)}) | {pct(mde_)} | ' + ' | '.join(f"{pct(SB[k].loc[c, 'mean'])} ({tt(SB[k].loc[c].t)})" for k in ('jf_2014_2020jul', 'oos_2020aug_2026nov')) + ' |')
out += ['', 'Paper column: 2019 draft, Table 12 (gross; Bitcoin could not be shorted in this review\'s data before September 2019, so these are paper-style gross spreads).', '']

# T3 factors + spanning
from replicate_windows import WINDOWS, window
from analysis import tstat
Fw = pd.read_parquet(f'{R}/main_last/factors_weekly.parquet')
fac = {k: {f_: (window(Fw[f_], *WINDOWS[k]).mean(), tstat(window(Fw[f_], *WINDOWS[k]))) for f_ in ('CMKT', 'CSMB', 'CMOM')} for k in win}
out += ['## T3. The three factors: weekly mean (t-stat)', '', '| Factor | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |', '|---|---|---|---|']
for f_ in ('CMKT', 'CSMB', 'CMOM'):
    out.append(f'| {f_} | ' + ' | '.join(f'{pct(fac[k][f_][0])} ({tt(fac[k][f_][1])})' for k in win) + ' |')
for a_, b_ in (('2014-01-01', '2016-12-31'), ('2017-01-01', '2018-12-31'), ('2017-01-01', '2020-07-31')):
    x_ = window(Fw['CMOM'], a_, b_); out.append(f'CMOM, return weeks {a_} to {b_}: {pct(x_.mean(), 2)} a week (t {tt(tstat(x_))}, {len(x_)} weeks).')
Fn = pd.read_parquet(f'{R}/noR3_last/factors_weekly.parquet'); x_ = window(Fn['CMOM'], *WINDOWS['oos_2020aug_2026nov'])
out.append(f'CMOM without cleaning rule R3, Aug 2020-Nov 2026: {pct(x_.mean(), 2)} a week (t {tt(tstat(x_))}).')
out.append('')
sp = {k: pd.read_csv(f'{R}/main_last/{k}_spanning.csv') for k in win}
out += ['## T4. Alpha left after the three-factor model (t-stat)', '', '| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 |', '|---|---|---|---|']
for c in TEN:
    cells = []
    for k in win:
        r = sp[k][(sp[k].strategy == c) & (sp[k].model == 'CMKT+CSMB+CMOM')].iloc[0]; cells.append(f'{pct(r.alpha)} ({tt(r.t_alpha)})')
    out.append(f'| {NAMES[c]} | ' + ' | '.join(cells) + ' |')
out.append('')

# T5 exchange subset
ex = {k: pd.read_csv(f'{R}/main_last/{k}_exchange_subset.csv').set_index('strategy') for k in ('draft_2014_2018', 'slides_2014_2019jun', 'jf_2014_2020jul', 'oos_2020aug_2026nov')}
out += ["## T5. The authors' own exchange test, rebuilt day by day (coins with a USD pair on Kraken, Coinbase or Bitfinex)", '',
        '| Strategy | Authors (slides, to Jun 2019) | Ours, 2014-Jun 2019 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |', '|---|---|---|---|---|']
for c in ('MCAP', 'r1_0', 'r2_0', 'r3_0', 'r4_0'):
    out.append(f"| {NAMES[c]} | {pct(ex['jf_2014_2020jul'].loc[c].slides_exchange_subset_ls)} | " + ' | '.join(f"{pct(ex[k].loc[c].ls_mean)} ({tt(ex[k].loc[c].ls_t)})" for k in ('slides_2014_2019jun', 'jf_2014_2020jul', 'oos_2020aug_2026nov')) + ' |')
out += ['', f"Average coins in the subset per week: {ex['slides_2014_2019jun'].loc['MCAP'].avg_coins:.0f} (2014-Jun 2019), {ex['jf_2014_2020jul'].loc['MCAP'].avg_coins:.0f} (2014-Jul 2020), {ex['oos_2020aug_2026nov'].loc['MCAP'].avg_coins:.0f} (after).", '']

# T6 multiple testing
out += ['## T6. After correcting for the number of tests (26 sorts)', '', '| Sample | Significant at 5%, one test at a time | Survive BH-FDR | Survive Romano-Wolf | Clear Harvey-Liu-Zhu t > 3 | Deflated Sharpe probability, 3-week momentum (8 horizons tried) |', '|---|---|---|---|---|---|']
rr = open(f'{R}/robust/report.md').read(); import re
dsr = [float(m) for m in re.findall(r"'dsr_prob_r3_0': np\.float64\(([0-9.]+)\)", rr)]
wins_mt = ['draft_2014_2018', 'slides_2014_2019jun', 'jf_2014_2020jul', 'oos_2020aug_2026nov']
for k, d in zip(wins_mt, dsr):
    if k == 'slides_2014_2019jun': continue
    M = pd.read_csv(f'{R}/robust/{k}_multiple_testing.csv', index_col=0)
    nm = lambda L: ', '.join(NAMES.get(i, i) for i in L) or 'none'
    out.append(f"| {win[k]} | {nm(M[M.p < .05].index)} | {nm(M[M.bh_reject_5pct].index)} | {nm(M[M.rw_reject_5pct].index)} | {nm(M[M.hlz_t_gt_3].index)} | {d:.2f} |")
rwn = {k: pd.read_csv(f'{R}/robust/{k}_multiple_testing.csv', index_col=0)[['weeks', 'rw_weeks']].max() for k in ('draft_2014_2018', 'jf_2014_2020jul', 'oos_2020aug_2026nov')}
out += ['', 'Romano-Wolf runs on the weeks where all 26 series exist: ' + ', '.join(f"{int(v.rw_weeks)} of {int(v.weeks)} ({win[k]})" for k, v in rwn.items()) + '.']
out.append('')

# T7 robustness
V = {k: pd.read_csv(f'{R}/robust/{k}_variants.csv') for k in ('jf_2014_2020jul', 'oos_2020aug_2026nov')}
cols = ['baseline', 'drop_2017', 'floor_10m', 'equal_weight', 'terciles', 'returns_winsorized_1_99', 'delist_minus100', 'no_stablecoins']
lab = {'baseline': 'Base', 'drop_2017': 'No 2017', 'floor_10m': '$10M floor', 'equal_weight': 'Equal weight', 'terciles': 'Terciles',
       'returns_winsorized_1_99': 'Returns capped 1/99%', 'delist_minus100': 'Dead coins -100%', 'no_stablecoins': 'No stablecoins',
       'with_stablecoins': 'Stablecoins kept'}
cols_oos = [c for c in cols if c not in ('drop_2017', 'no_stablecoins')] + ['with_stablecoins']
for k in V:
    cols_k = cols if k.startswith('jf') else cols_oos
    P_ = V[k].pivot(index='strategy', columns='variant', values='t')
    out += [f'## T7{"a" if k.startswith("jf") else "b"}. Robustness, t-stats, {win[k]}', '', '| Strategy | ' + ' | '.join(lab[c] for c in cols_k) + ' |', '|---' * (len(cols_k) + 1) + '|']
    for c in ('MCAP', 'r2_0', 'r3_0', 'r4_0', 'r4_1'):
        out.append(f'| {NAMES[c]} | ' + ' | '.join(tt(P_.loc[c, x]) for x in cols_k) + ' |')
    out.append('')

# T8 tradable test
T = pd.read_csv(f'{R}/tradable/implementable.csv')
o = T[T.window == 'oos_2020aug_2026nov']
g = o[o.costs == 'fee_only'].set_index('strategy')
n10 = o[o.costs == 'fee_10bp'].set_index('strategy'); nar = o[o.costs == 'fee_ar'].set_index('strategy')
out += ['## T8. Tradable universe, Aug 2020-Nov 2026: long the good quintile (spot), short the bad quintile (Binance perps), weekly', '',
        '| Strategy | Gross (t; Newey-West t) | Turnover per week | Break-even cost per side | Net: fees only (t; Newey-West t) | Net: fees + 10 bp half-spread (t; Newey-West t) | Net: fees + daily-bar spread estimate |', '|---|---|---|---|---|---|---|']
for c in TEN:
    out.append(f"| {NAMES[c]} | {pct(g.loc[c].ls_gross_mean, 2)} ({tt(g.loc[c].ls_gross_t)}; {tt(g.loc[c].ls_gross_t_nw)}) | {g.loc[c].turnover_total:.2f} | {pct(g.loc[c].breakeven_cost_one_side, 2)} | "
               f"{pct(g.loc[c].ls_net_mean, 2)} ({tt(g.loc[c].ls_net_t)}; {tt(g.loc[c].ls_net_t_nw)}) | {pct(n10.loc[c].ls_net_mean, 2)} ({tt(n10.loc[c].ls_net_t)}; {tt(n10.loc[c].ls_net_t_nw)}) | {pct(nar.loc[c].ls_net_mean, 2)} |")
out += ['', f"Average coins in the long leg: {g.ls_gross_mean.index.map(lambda c: g.loc[c].avg_long_coins).to_series().median():.0f}. Net returns include funding paid or earned by the perp short.", '']
sc = pd.read_csv(f'{R}/tradable/spread_check.csv')
out += [f"Spread check on {len(sc)} Binance perp coin-samples (Jun 2021, Jun 2023, Jun 2025): measured half-spread median {sc.measured_half_spread_bps.median():.1f} bp, "
        f"max {sc.measured_half_spread_bps.max():.1f} bp; the daily-bar estimate for the same coins: median {sc.ar_daily_half_spread_bps.median():.0f} bp.", '']

# T9 factor library
FS = pd.read_csv(f'{R}/factors/factors_summary.csv'); fo = FS[FS.window == 'oos_2020aug_2026nov'].set_index('factor')
out += ['## T9. Factors you could trade, Aug 2020-Nov 2026 (weekly mean, t, annual Sharpe)', '', '| Factor | Paper construction | Tradable, gross | Tradable, net of costs |', '|---|---|---|---|']
for f_ in ('CSMB', 'CMOM'):
    a = fo.loc[f'{f_}_paper']; b = fo.loc[f'{f_}_tradable_gross']; c = fo.loc[f'{f_}_tradable_net']
    out.append(f'| {f_} | {pct(a["mean"], 2)} ({tt(a.t)}, {a.sharpe_annual:.2f}) | {pct(b["mean"], 2)} ({tt(b.t)}, {b.sharpe_annual:.2f}) | {pct(c["mean"], 2)} ({tt(c.t)}, {c.sharpe_annual:.2f}) |')
a = fo.loc['CMKT_paper']; b = fo.loc['CMKT_tradable']
out += [f'| CMKT | {pct(a["mean"], 2)} ({tt(a.t)}, {a.sharpe_annual:.2f}) | {pct(b["mean"], 2)} ({tt(b.t)}, {b.sharpe_annual:.2f}) | |', '']

# data notes
cl = json.load(open(f'{F}/panel/clean_log.json'))
out += ['## Data notes', '', f"Vendor-error filter: {cl}.", '']
open(f'{R}/review_tables.md', 'w').write('\n'.join(out)); print('\n'.join(out))

# T10 sensitivity to cleaning rule R3 (spike that reverses)
rows = ['MCAP', 'r1_0', 'r2_0', 'r3_0', 'r4_0', 'r4_1']
A = {k: pd.read_csv(f'{R}/main_last/{k}_sorts.csv').set_index('char') for k in ('jf_2014_2020jul', 'oos_2020aug_2026nov')}
B = {k: pd.read_csv(f'{R}/noR3_last/{k}_sorts.csv').set_index('char') for k in A}
ta = pd.read_csv(f'{R}/tradable/implementable.csv'); tb = pd.read_csv(f'{R}/tradable_noR3/implementable.csv')
sel = lambda d: d[(d.window == 'oos_2020aug_2026nov') & (d.costs == 'fee_10bp')].set_index('strategy')
ta, tb = sel(ta), sel(tb)
out2 = ['## T10. With and without cleaning rule R3: t-stats', '', '| Strategy | 2014-Jul 2020, with / without | Aug 2020-Nov 2026, with / without | Tradable gross, with / without | Tradable net (fees + 10 bp), with / without |', '|---|---|---|---|---|']
for c in rows:
    out2.append(f"| {NAMES[c]} | {tt(A['jf_2014_2020jul'].loc[c].ls_t)} / {tt(B['jf_2014_2020jul'].loc[c].ls_t)} | {tt(A['oos_2020aug_2026nov'].loc[c].ls_t)} / {tt(B['oos_2020aug_2026nov'].loc[c].ls_t)} | "
                f"{tt(ta.loc[c].ls_gross_t)} / {tt(tb.loc[c].ls_gross_t)} | {pct(ta.loc[c].ls_net_mean, 2)} / {pct(tb.loc[c].ls_net_mean, 2)} |")
open(f'{R}/review_tables.md', 'a').write('\n' + '\n'.join(out2) + '\n'); print('\n'.join(out2))

# T11 controls: placebo false-positive rate and power, T12 per-strategy detectable effect
C = pd.read_csv(f'{R}/controls/controls.csv')
lab = {'draft_2014_2018': '2014-2018', 'jf_2014_2020jul': '2014-Jul 2020', 'oos_2020aug_2026nov': 'Aug 2020-Nov 2026'}
o3 = ['## T11. Controls on the real panel: random-score sorts (500 placebo runs, 200 runs per planted premium)', '',
      '| Universe | Sample | Coins a week | False positives (target 5%) | Power at 1%/wk | 2%/wk | 3%/wk | 4%/wk |', '|---|---|---|---|---|---|---|---|']
for _, r in C[C.window.isin(lab)].iterrows():
    o3.append(f"| {r.universe} | {lab[r.window]} | {r.avg_coins:.0f} | {pct(r.placebo_false_positive_rate)} | {pct(r['power_0.01'], 0)} | {pct(r['power_0.02'], 0)} | {pct(r['power_0.03'], 0)} | {pct(r['power_0.04'], 0)} |")
Mx = pd.read_csv(f'{R}/controls/strategy_mde.csv')
o3 += ['', '## T12. Smallest weekly premium each test would catch 80% of the time (2.8 x standard error)', '', '| Strategy | 2014-2018 | 2014-Jul 2020 | Aug 2020-Nov 2026 | Paper (draft) |', '|---|---|---|---|---|']
for c in TEN:
    x = Mx[Mx.strategy == c].set_index('window')
    o3.append(f"| {NAMES[c]} | {pct(x.loc['draft_2014_2018'].mde80)} | {pct(x.loc['jf_2014_2020jul'].mde80)} | {pct(x.loc['oos_2020aug_2026nov'].mde80)} | {pct(x.loc['draft_2014_2018'].paper)} |")
open(f'{R}/review_tables.md', 'a').write('\n' + '\n'.join(o3) + '\n'); print('\n'.join(o3))

# A1 all 26 sorts, paper vs ours, three windows
from analysis import CHARS
FULL = {'MCAP': 'Size (market cap)', 'PRC': 'Price', 'MAXDPRC': 'Max daily price', 'AGE': 'Coin age', 'r1_0': '1-week momentum', 'r2_0': '2-week momentum',
        'r3_0': '3-week momentum', 'r4_0': '4-week momentum', 'r4_1': '1-to-4-week momentum', 'r8_0': '8-week momentum', 'r16_0': '16-week momentum',
        'r50_0': '50-week momentum', 'r100_0': '100-week momentum', 'VOL': 'Volume', 'PRCVOL': 'Dollar volume', 'VOLSCALED': 'Scaled volume',
        'BETA': 'Beta', 'BETA2': 'Beta squared', 'IDIOVOL': 'Idiosyncratic volatility', 'RETVOL': 'Return volatility', 'RETSKEW': 'Return skewness',
        'RETKURT': 'Return kurtosis', 'MAXRET': 'Max daily return', 'DELAY': 'Price delay', 'STDPRCVOL': 'Volatility of dollar volume', 'DAMIHUD': 'Amihud illiquidity'}
oa = ['## A1. All 26 long-short sorts: weekly return (t-stat)', '', '| Sort | Paper, draft 2014-2018 | Ours, 2014-2018 | Ours, 2014-Jul 2020 | Ours, Aug 2020-Nov 2026 |', '|---|---|---|---|---|']
for c in CHARS:
    p = S['draft_2014_2018'].loc[c]
    paper = f"{pct(p.paper_ls_mean)} ({tt(p.paper_ls_t)})" if not pd.isna(p.paper_ls_mean) else (f"{pct(p.slides_ls_mean)} (slides)" if not pd.isna(p.slides_ls_mean) else '')
    oa.append(f"| {FULL[c]} | {paper} | " + ' | '.join(f"{pct(S[k].loc[c].ls_mean)} ({tt(S[k].loc[c].ls_t)})" for k in win) + ' |')
open(f'{R}/review_tables.md', 'a').write('\n' + '\n'.join(oa) + '\n'); print('\n'.join(oa))
