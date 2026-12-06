#!/bin/bash
# Screens the queued records with two models (EmbeddingGemma 2, harrier) in chunks of 2500; safe to start twice.
pgrep -f "daily_candidates.py screen-pending" >/dev/null && exit 0
cd /Users/ppatel/Documents/living-synthesis/pipeline/scripts
export PATH="/Library/Frameworks/Python.framework/Versions/3.14/bin:/usr/local/bin:/usr/bin:/bin"
export LIVES_SCREEN_MODELS="EmbeddingGemma 2,harrier-oss-v1-0.6b"
while true; do out=$(caffeinate -i python3 daily_candidates.py screen-pending --max 2500 2>&1 | grep "pending_left"); echo "$(date +%T) $out" >> ~/.cache/lives-bench/boolean/screen_queue.log; echo "$out" | grep -q '"pending_left": 0' && break; [ -z "$out" ] && break; done
