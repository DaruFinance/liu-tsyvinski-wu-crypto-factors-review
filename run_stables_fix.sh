#!/bin/bash
# Rerun of every step downstream of the panel after the stablecoin rule (universe.py). Stops at the first failure.
set -e
cd /home/daru/research_reviews/ltw_2022
step() { echo "=== $(date '+%F %T') $*"; /usr/bin/time -f "    %e s, peak %M KB" nice -n 19 env "$@"; }
step python3 replicate.py last main_last
step python3 replicate.py m100 main_m100
step python3 implement.py
step python3 robust.py
step python3 factors_tradable.py
step LTW_PANEL=/mnt/f/ltw_2022/panel_noR3 python3 replicate.py last noR3_last
step LTW_PANEL=/mnt/f/ltw_2022/panel_noR3 LTW_TRAD_OUT=/home/daru/research_reviews/ltw_2022/results/tradable_noR3 python3 implement.py
step python3 controls.py
step python3 mde.py
step python3 rule_check.py
step python3 review_tables.py
echo "=== $(date '+%F %T') ALL DONE"
