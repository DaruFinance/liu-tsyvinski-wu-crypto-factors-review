#!/bin/bash
# Resume all four pulls (each skips finished units). If DISK_WATCHDOG points at a disk watchdog script, one runs per pull.
cd "$(dirname "$0")" || exit 1
for s in pull_coingecko pull_binance_btc_pairs pull_coinbase pull_bitfinex; do
  case $s in pull_coingecko) log=pull.log;; pull_binance_btc_pairs) log=btc_pairs.log;; pull_coinbase) log=coinbase.log;; pull_bitfinex) log=bitfinex.log;; esac
  echo "=== restart $(date '+%F %T')" >> "$log"
  python3 -u "$s.py" >> "$log" 2>&1 &
  pid=$!; echo "$s $pid"
  WD="${DISK_WATCHDOG:-$HOME/safe-pull/watchdog.py}"
  [ -f "$WD" ] && python3 "$WD" --pid "$pid" --c-floor 8 --d-floor 8 --interval 10 >> "watchdog_$s.log" 2>&1 &
done
wait
