#!/bin/bash
# Resume all four pulls (each skips finished units) with one disk watchdog per pull.
cd /home/daru/research_reviews/ltw_2022 || exit 1
for s in pull_coingecko pull_binance_btc_pairs pull_coinbase pull_bitfinex; do
  case $s in pull_coingecko) log=pull.log;; pull_binance_btc_pairs) log=btc_pairs.log;; pull_coinbase) log=coinbase.log;; pull_bitfinex) log=bitfinex.log;; esac
  echo "=== restart $(date '+%F %T')" >> "$log"
  python3 -u "$s.py" >> "$log" 2>&1 &
  pid=$!; echo "$s $pid"
  python3 /home/daru/safe-pull/watchdog.py --pid "$pid" --c-floor 8 --d-floor 8 --interval 10 >> "watchdog_$s.log" 2>&1 &
done
wait
