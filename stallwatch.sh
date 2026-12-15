#!/bin/bash
# One line per problem: a pull log not growing for 10 min while its process lives, a pull that exited, or DONE.
cd /home/daru/research_reviews/ltw_2022 || exit 1
declare -A said
while true; do
  for p in pull_coingecko:pull.log pull_binance_btc_pairs:btc_pairs.log pull_coinbase:coinbase.log pull_bitfinex:bitfinex.log; do
    s=${p%%:*}; l=${p##*:}; age=$(( $(date +%s) - $(stat -c %Y "$l") ))
    if pgrep -f "$s.py" >/dev/null; then
      [ $age -gt 600 ] && [ "${said[$s]}" != stall ] && { echo "STALL $s: log idle ${age}s"; said[$s]=stall; }
      [ $age -le 600 ] && said[$s]=
    elif [ "${said[$s]}" != ended ]; then
      echo "ENDED $s: $(tr -d '\0' < "$l" | tail -n 1)"; said[$s]=ended
    fi
  done
  sleep 60
done
