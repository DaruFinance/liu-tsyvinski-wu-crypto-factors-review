"""Session 1 census + session 2 coverage, from whatever batches exist so far."""
import duckdb, json, glob
from paths import DATA
B = f'{DATA}/coingecko'; n = len(glob.glob(f'{B}/status/*.json'))
st = [s for f in glob.glob(f'{B}/status/*.json') for s in json.load(open(f))]
L = json.load(open(f'{B}/coin_lists.json')); N = len({c['id'] for s in ('active', 'inactive') for c in L[s]})
print(f'{n} batches, {len(st)} of {N} coins, {sum(s["rows"] == 0 for s in st)} without data, {sum(s["err"] is not None for s in st)} errors')
c = duckdb.connect(); c.execute("set threads=2; set memory_limit='4GB'")
q = c.execute(f"""with d as (select *, year(make_timestamp(ts_ms*1000)) y from read_parquet('{B}/daily/*.parquet'))
select y, count(*) n_rows, count(distinct coin_id) coins, count(distinct case when market_cap>1e6 then coin_id end) coins_over_1m,
 count(distinct case when market_cap>1e6 and inactive then coin_id end) of_which_dead_now,
 round(100*avg((market_cap is null)::int),1) cap_null_pct, round(100*avg(coalesce(market_cap=0,false)::int),1) cap_zero_pct,
 sum((market_cap<0)::int) cap_negative from d group by 1 order by 1""").df()
q['paper_table1'] = q.y.map({2014: 109, 2015: 77, 2016: 155, 2017: 804, 2018: 1583}); q['scaled_over_1m'] = (q.coins_over_1m * N / max(len(st), 1)).round()
print(q.to_string(index=False)); q.to_csv(f'{B}/census_by_year.csv', index=False)
