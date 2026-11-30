#!/bin/bash
# One cycle of the daily candidate update (JP, 2026-11-30): a headless Claude Code session searches Elicit, the local script screens the new papers with the three embedding models and a majority vote, and the rows are appended to the screening Google Sheet.
# Run by launchd at 9, 10, 11 and 12 o'clock (pipeline/config/edu.lives.daily-candidates.plist); can be run by hand. Log: ~/.cache/lives-bench/screening/daily/run.log
# Stops by itself after LIVES_DAILY_UNTIL (default 2026-12-02: the Elicit plan period ends 2026-12-03); set the variable, or edit this line, to go on.
export PATH="/Users/ppatel/.local/bin:/Library/Frameworks/Python.framework/Versions/3.14/bin:/usr/local/bin:/usr/bin:/bin"
DIR="$HOME/.cache/lives-bench/screening/daily"; mkdir -p "$DIR"; LOG="$DIR/run.log"
UNTIL="${LIVES_DAILY_UNTIL:-2026-12-02}"
if [[ "$(date +%Y-%m-%d)" > "$UNTIL" ]]; then echo "$(date '+%F %T') skipped: after $UNTIL" >> "$LOG"; exit 0; fi
SCRIPTS="/Users/ppatel/Documents/living-synthesis/pipeline/scripts"; PROMPT="/Users/ppatel/Documents/living-synthesis/pipeline/prompts/daily-candidates-v1.md"
echo "$(date '+%F %T') start" >> "$LOG"
cd /tmp && timeout 1500 claude -p "$(cat "$PROMPT")" --model claude-sonnet-5-5 --max-turns 40 \
  --allowedTools "Bash(python3 $SCRIPTS/daily_candidates.py:*)" "Read" "Edit(/tmp/lives_elicit_result.json)" "mcp__claude_ai_Elicit__search_papers" "mcp__claude_ai_Google_Sheets__append_values" "mcp__claude_ai_Google_Sheets__get_values" \
  >> "$LOG" 2>&1
echo "$(date '+%F %T') end (exit $?)" >> "$LOG"
