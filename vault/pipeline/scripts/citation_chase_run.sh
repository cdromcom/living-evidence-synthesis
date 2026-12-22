#!/bin/bash
# Citation chasing (JP, 2026-12-10; every other Friday since JP 2026-12-17): Fridays 14:00 counted from 2026-12-11 (12-11, 12-25, 01-08, ...). Launch agent edu.lives.citation-chase.
# 1. Chase: backward and forward from every JP include (OpenAlex, then Semantic Scholar; works from 2023 on)
# 2. Deduplicate: every candidate is checked against every record already seen from any source (same DOI or same normalized title,
#    daily_candidates state 'seen'); duplicates are counted and dropped, only unseen records go on (both inside citation_chase.py run)
# 3. Fill missing abstracts of the unseen records (Semantic Scholar by DOI, then Europe PMC)
# 4. Screen: screen-pending in batches of 2,000 (Sonnet 5.6 decides and Opus 5.6 gives the second opinion, screen_core.py DECIDER, JP 2026-12-21; Haiku 5.5 decided from 2026-12-17)
# 5. Push: sheets_push.py writes the rows to "Candidates by source: Citation chasing", the Search log row (with "Duplicates removed") and the Update log row
export PATH="/Users/ppatel/.local/bin:/Library/Frameworks/Python.framework/Versions/3.14/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
DIR="${LIVES_CANDIDATE_DIR:-$HOME/.cache/lives-bench/screening/daily}"; mkdir -p "$DIR"; LOG="$DIR/citation_run.log"
SCRIPTS="/Users/ppatel/living-synthesis/pipeline/scripts"
if [[ "$(date +%F)" < "2026-12-11" && "$1" != "--once" ]]; then echo "$(date '+%F %T') skipped: citation chasing starts on 2026-12-11" >> "$LOG"; exit 0; fi
# Every other Friday since 2026-12-11 (JP, 2026-12-17): launchd fires every Friday; the off weeks exit here. A missed run is started by hand with --once (missed_jobs.py reminds every hour until it completes).
if [[ "$1" != "--once" ]] && ! python3 "$SCRIPTS/missed_jobs.py" on-week citation-chase; then echo "$(date '+%F %T') skipped: off week (citation chasing runs every other Friday)" >> "$LOG"; exit 0; fi
echo "$(date '+%F %T') start" >> "$LOG"
echo "$(date '+%F %T') steps 1 to 3: chase, deduplicate against every source, fill abstracts" >> "$LOG"
cd "$SCRIPTS" && timeout 7200 python3 citation_chase.py run >> "$LOG" 2>&1; CHASE=$?
echo "$(date '+%F %T') deduplication result: $(grep -E '^Citation chasing \(OpenAlex\): candidates' "$LOG" | tail -1)" >> "$LOG"
echo "$(date '+%F %T') step 4: screening the unseen records" >> "$LOG"
for K in 1 2 3; do cd "$SCRIPTS" && timeout 7200 python3 daily_candidates.py screen-pending --max 2000 >> "$LOG" 2>&1; tail -1 "$LOG" | grep -q '"pending_left": 0' && break; done
echo "$(date '+%F %T') step 5: push to the sheet" >> "$LOG"
cd "$SCRIPTS" && python3 sheets_push.py >> "$LOG" 2>&1 || echo "$(date '+%F %T') sheets_push.py failed (exit $?); the rows stay waiting and go into the sheet with the next push" >> "$LOG"
# cd "$SCRIPTS" && timeout 7200 python3 haiku_parallel.py "$(date +%F)" --citations 2>&1 | tail -n 1 >> "$LOG"   # Haiku 5.5 beside the deciders, for comparison (JP, 2026-12-15)   # turned off: JP 2026-12-21 dropped Haiku from screening
# cd "$SCRIPTS" && timeout 3600 python3 screening_evidence.py "$(date +%F)" --citations 2>&1 | tail -n 4 >> "$LOG"   # GLiDE beside Perplexity (JP, 2026-12-15)   # turned off: JP 2026-12-21 dropped Haiku from screening
echo "$(date '+%F %T') end" >> "$LOG"
if [[ $CHASE != 0 ]]; then echo "$(date '+%F %T') the chase failed (exit $CHASE); not marked as completed" >> "$LOG"; osascript -e 'display notification "Citation chasing FAILED; see citation_run.log" with title "LIVES weekly citation chasing"' 2>/dev/null; exit 1; fi   # JP, 2026-12-15
date '+%F %T' > "$DIR/citation_last_completed.txt"   # completion marker read by missed_jobs.py
osascript -e 'display notification "Citation chasing finished; see the Citation chasing tab" with title "LIVES weekly citation chasing"' 2>/dev/null
