# Common Risk Factors in Cryptocurrency: replication and extension

Code for a research review of Liu, Tsyvinski and Wu (2022), "Common Risk Factors in Cryptocurrency", *Journal of Finance* 77(2), 1133-1177 (https://doi.org/10.1111/jofi.13119).

The code rebuilds the paper's weekly coin panel from CoinGecko, recomputes the 25 price, volume and market-cap characteristics, reruns the quintile sorts and the three-factor model (market, size, momentum) on the paper's windows, and then:

- extends the sample out of sample, August 2020 to November 2026;
- tests robustness: data-error filters, value vs equal weights, size floors, capped returns, BH-FDR and Romano-Wolf multiple-testing corrections, deflated Sharpe ratios;
- runs placebo and planted-premium controls and the minimum detectable effect per strategy, so a null result can be read against the power of the test;
- rebuilds each strategy with coins that actually traded on Binance, Kraken, Bitfinex or Coinbase, perpetual shorts, funding and costs (fees, measured spreads, break-even cost).

`REVIEW.md` is the write-up. `results/` holds the aggregated outputs it cites (portfolio and factor returns, t-statistics, tables). The repository holds no raw market data. The one coin-level table, `results/tradable/spread_check.csv`, lists the 75 coin-months of the spread check with their market cap from CoinGecko.

## Data

Nothing here ships market data. Every input is pulled by the scripts into a data directory outside the repo (`LTW_DATA`, default `/mnt/f/ltw_2022`; see `paths.py` for every location and its environment variable).

| Source | Script | Notes |
|---|---|---|
| CoinGecko API, daily price / market cap / volume for every coin id, live and dead | `pull_coingecko.py`, `stables.py` | Needs your own CoinGecko Pro key: set `COINGECKO_API_KEY`, or put `COINGECKO_API_KEY=...` in `~/.coingecko_key`. The full pull is about 60,000 coins (~650 MB). |
| Binance public archive (https://data.binance.vision), BTC-quoted spot pairs | `pull_binance_btc_pairs.py` | Free, no account. |
| Binance spot daily klines and USD-M funding | read by `venues.py`, `tradable.py`, `tradable_census.py` | Expected as a local copy of the public archive under `LTW_BINANCE_DATASET` (`1_full`, `2_holdout`, `3_new` parts, parquet). |
| Binance USD-M trades | `spread_check.py` | Only for the measured-spread check (`LTW_BINANCE_UM_TRADES`). |
| Coinbase and Bitfinex public candle APIs | `pull_coinbase.py`, `pull_bitfinex.py`, `bitfinex_symbols_wayback.py` | Free, no account. Delisted Bitfinex pairs come from dated Wayback Machine symbol lists. |
| Kraken OHLCVT full-history zip | `kraken_daily.py` | Kraken's free download (`LTW_KRAKEN_ZIP`). |
| Risk-free rate | none | `ref/rf_daily.parquet` (columns `date`, `rf`, daily decimal) from the RF column of Kenneth French's daily Fama-French factors file, divided by 100. |

The pulls are resumable: `run_all.sh` restarts all four and each skips finished units. After a crash, delete any parquet file that fails `pyarrow.parquet.read_metadata` before resuming.

## Running

Python 3.10, packages in `requirements.txt` (`pip install -r requirements.txt`).

```bash
./run_all.sh                 # data pulls (long; resumable)
python3 kraken_daily.py      # Kraken daily candles from the zip
./run_full.sh                # panel -> chars -> stables -> venues -> tradable -> replicate -> implement -> robust -> censuses
./run_stables_fix.sh         # current universe rule (stablecoins out after Jul 2020): replicate, implement, robust,
                             # factors_tradable, the no-R3 variant, controls, MDE, rule check, review tables
python3 facts.py             # counts quoted in the text
```

The variant without the spike filter R3 needs its own panel: `LTW_NO_R3=1 LTW_PANEL=$LTW_DATA/panel_noR3 python3 panel.py`, then `chars.py` with the same `LTW_PANEL`, and the same `LTW_PANEL` for the downstream steps (as `run_stables_fix.sh` does).

Peak memory is about 20 GB (in `chars.py`); a full rerun from the panel takes about 25 minutes on a desktop machine.

## Files

| File | Role |
|---|---|
| `paths.py` | Data and output locations, CoinGecko key lookup |
| `panel.py`, `clean.py` | Daily-to-weekly panel; vendor-error rules R1-R4 (market cap above Bitcoin's, price/market-cap disagreement, spikes that revert, weekly breaks) |
| `universe.py`, `stables.py`, `stablecoins.txt` | Universe rule and stablecoin list |
| `chars.py`, `analysis.py` | Characteristics; sorts, factors, spanning tests, t-statistics |
| `replicate.py`, `replicate_windows.py` | Paper windows (draft 2014-2018, slides 2014-Jun 2019, published 2014-Jul 2020, out of sample Aug 2020-Nov 2026) |
| `venues.py`, `tradable.py`, `implement.py`, `factors_tradable.py` | Exchange matching, tradable universe, costed long-short tests, tradable factor library |
| `robust.py`, `mt.py` | Robustness variants and multiple testing |
| `controls.py`, `mde.py`, `rule_check.py` | Placebo and planted-premium controls, minimum detectable effects |
| `spread_check.py` | Measured perp spreads vs the daily-bar estimate |
| `census.py`, `tradable_census.py`, `facts.py`, `review_tables.py` | Counts and tables for the write-up |
| `export_site_data.py` | Chart data for the web version of the review |

## License

MIT, see `LICENSE`.

## Data attribution

Price, market cap and volume data: [CoinGecko](https://www.coingecko.com). Exchange data: the public archives and APIs of Binance, Coinbase, Bitfinex and Kraken listed above.
