#!/bin/bash
# Resumes the three-model screen of the queued records if it is not already running (safe to start any number of times). Uses all three models; rescoring of any two-model rows comes first.
pgrep -f "daily_candidates.py screen-pending" >/dev/null && exit 0
cd /Users/ppatel/Documents/living-synthesis/pipeline/scripts
export PATH="/Library/Frameworks/Python.framework/Versions/3.14/bin:/usr/local/bin:/usr/bin:/bin"
python3 daily_candidates.py rescore >> ~/.cache/lives-bench/boolean/screen_queue.log 2>&1 && true
while true; do out=$(caffeinate -i python3 daily_candidates.py screen-pending --max 2500 2>&1 | grep "pending_left"); echo "$(date +%T) $out" >> ~/.cache/lives-bench/boolean/screen_queue.log; echo "$out" | grep -q '"pending_left": 0' && break; [ -z "$out" ] && break; done
