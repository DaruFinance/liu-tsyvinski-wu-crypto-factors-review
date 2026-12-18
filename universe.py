"""Universe rule shared by every downstream step.

Stablecoins leave the universe for formation weeks whose return is earned from Aug 2020 on (the out-of-sample
window and everything built on it: full-universe sorts, factors, the tradable test, the factor library).
Before that the paper's construction is kept as it was (the paper did not drop them), so the 2014-Jul 2020
replication is unchanged. The list is stablecoins.txt: CoinGecko's current category plus a price rule
(today's tags, not point in time; stated in the review).
"""
import os, numpy as np, pandas as pd

STABLES = set(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stablecoins.txt')).read().split())
OOS_START = np.datetime64('2020-08-01')


def drop_stables_oos(w):
    """Set univ=False for stablecoin coin-weeks whose return week ends on or after 1 Aug 2020."""
    from replicate_windows import ret_end
    e = ret_end.reindex(w.t).values
    out = (e >= OOS_START) & w.coin_id.isin(STABLES).values
    return w.assign(univ=w.univ & ~out)
