#!/bin/bash
set -e
cd /home/daru/research_reviews/ltw_2022
step() { echo "=== $(date "+%F %T") $*"; /usr/bin/time -f "    %e s, peak %M KB" nice python3 "$@"; }
step chars.py m100
step stables.py
step venues.py
step tradable.py
step replicate.py last main_last
step replicate.py m100 main_m100
step implement.py
step robust.py
step census.py
step tradable_census.py
echo "=== $(date '+%F %T') ALL DONE"
