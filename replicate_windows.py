"""Sample windows, by the week a return is EARNED in (formation week t, return week t+1)."""
import pandas as pd
from paths import DATA
wk = pd.read_parquet(__import__('os').environ.get('LTW_PANEL', f'{DATA}/panel') + '/weeks.parquet').set_index('t')
ret_end = wk.week_end.shift(-1)
WINDOWS = {'draft_2014_2018': ('2014-01-01', '2018-12-31'), 'slides_2014_2019jun': ('2014-01-01', '2019-06-30'), 'jf_2014_2020jul': ('2014-01-01', '2020-07-31'),
           'oos_2020aug_2026nov': ('2020-08-01', '2026-11-30'), 'tradable_2017_2020jul': ('2017-01-01', '2020-07-31')}


def window(df, a, b):
    e = ret_end.reindex(df.index); return df[((e >= a) & (e <= b)).values]
