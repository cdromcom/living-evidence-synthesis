#!/bin/bash
# One cycle of the candidate update (JP, 2026-11-30): a headless Claude Code session searches Elicit and Undermind, the local script screens the new papers with the three embedding models and a majority vote, and the new Elicit and Undermind rows with Decision include get PIRD columns (Sonnet 5.5, batch), and the new rows are added at the bottom of the tab of their source ("Candidates by source: ...") in the screening Google Sheet, with duplicates as Decision "duplicate" in the same tab.
# Runs every Tuesday at 14:00 from 2026-12-08 (launchd, pipeline/config/edu.lives.candidate-update.plist) and once on 2026-11-30 at 14:00 (edu.lives.candidate-update-once.plist, then removed). Never at other times. Log: ~/.cache/lives-bench/screening/daily/run.log
#   bash daily_candidates_run.sh [--once]
export PATH="/Users/ppatel/.local/bin:/Library/Frameworks/Python.framework/Versions/3.14/bin:/usr/local/bin:/usr/bin:/bin"
DIR="${LIVES_CANDIDATE_DIR:-$HOME/.cache/lives-bench/screening/daily}"; mkdir -p "$DIR"; LOG="$DIR/run.log"
SCRIPTS="/Users/ppatel/Documents/living-synthesis/pipeline/scripts"; PROMPT="/Users/ppatel/Documents/living-synthesis/pipeline/prompts/daily-candidates-v1.md"
# Since 2026-12-04 there is one tab per source ("Candidates by source: ..."); this label only names the update in the Merged from tab column and in the Update log.
TITLE="${LIVES_TAB_TITLE:-Weekly update $(date +%Y-%m-%d)}"; [[ "$1" == "--once" ]] && TITLE="Weekly update $(date +%Y-%m-%d) 2pm"
# The weekly job runs on Tuesdays at 14:00, starting 2026-12-08 (JP, 2026-11-30): the Tuesday of 2026-12-01 is skipped.
if [[ "$(date +%F)" < "2026-12-08" && "$1" != "--once" ]]; then echo "$(date '+%F %T') skipped: the weekly updates start on 2026-12-08" >> "$LOG"; exit 0; fi
echo "$(date '+%F %T') start ($TITLE)" >> "$LOG"
# Boolean database searches (PubMed, Europe PMC, ACL Anthology, arXiv, OpenAlex): no Claude session needed. New records are deduplicated and queued, then screened by the three models (the screen
# is slow on this computer, so what is not screened yet waits for the next week).
cd "$SCRIPTS" && timeout 3000 python3 boolean_search.py run >> "$LOG" 2>&1
cd "$SCRIPTS" && timeout 7200 python3 daily_candidates.py screen-pending --max 2000 >> "$LOG" 2>&1
# MetaROR evaluated works (JP, 2026-12-03): new works are read from metaror.org, embedded, rated by Haiku 5.5 and Sonnet 5.5 (batch mode) and prepared as rows; the Claude session below appends them to the tab "Candidates by source: MetaROR" (step 7b of the prompt). A run that stops early is resumed by the next call.
cd "$SCRIPTS" && timeout 7200 python3 metaror_weekly.py run >> "$LOG" 2>&1
# The cycle can be resumed (rows not sent stay in the state), so a session that stops early is started again: up to 3 attempts, the last one with Opus 5.5 (a Sonnet 5.5 session was once stopped by a safeguard message in the middle of a cycle).
for ATTEMPT in 1 2 3; do
  MODEL="claude-sonnet-5-5"; [[ $ATTEMPT == 3 ]] && MODEL="claude-opus-5-5"
  # PIRD columns (JP, 2026-12-04): for the new Elicit and Undermind rows with Decision include, Sonnet 5.5 (batch API) writes P, I, R and D from the title and abstract. It can take longer than a session may wait, so it runs here; `package` holds the rows back until it is done. A call with nothing to do prints a note and returns at once. The run log gets one line with the counts, cost, start and end.
  cd "$SCRIPTS" && echo "$(date '+%F %T') PIRD: $(timeout 7200 python3 daily_candidates.py pird 2>&1 | tail -3)" >> "$LOG"
  RESUME=""; [[ $ATTEMPT -gt 1 ]] && RESUME="
Resume: yes. An earlier attempt of this cycle has already searched and ingested; skip steps 2 to 6 and go on from step 7 (step 1 shows the rows files)."
  echo "$(date '+%F %T') attempt $ATTEMPT ($MODEL)" >> "$LOG"
  cd /tmp && timeout 2400 claude -p "Update label: $TITLE$RESUME
$(cat "$PROMPT")" --model $MODEL --max-turns 80 \
    --allowedTools "Bash(python3 $SCRIPTS/daily_candidates.py:*)" "Bash(python3 $SCRIPTS/screen_rules.py:*)" "Bash(python3 $SCRIPTS/metaror_weekly.py:*)" "Read" "Edit(/tmp/lives_*)" "mcp__claude_ai_Elicit__search_papers" "mcp__claude_ai_Undermind__search_papers" "mcp__claude_ai_Undermind__inspect_deep_searches" "mcp__claude_ai_Undermind__get_paper_info" "mcp__claude_ai_Google_Drive__create_file" "mcp__claude_ai_Google_Drive__trash_file" "mcp__claude_ai_Google_Sheets__get_spreadsheet" "mcp__claude_ai_Google_Sheets__get_values" "mcp__claude_ai_Google_Sheets__update_values" "mcp__claude_ai_Google_Sheets__update_formulas" "mcp__claude_ai_Google_Sheets__update_spreadsheet" "mcp__claude_ai_Google_Sheets__append_values" "mcp__claude_ai_Google_Sheets__copy_sheet_to_another_spreadsheet" \
    >> "$LOG" 2>&1
  LEFT=$(python3 "$SCRIPTS/daily_candidates.py" waiting-for-tab 2>/dev/null)
  LEFTM=$(python3 "$SCRIPTS/metaror_weekly.py" waiting 2>/dev/null)
  [[ "$LEFT" == "[]" && "$LEFTM" == "[]" ]] && break
  echo "$(date '+%F %T') rows not sent yet: $LEFT; MetaROR rows not sent yet: $LEFTM" >> "$LOG"
done
echo "$(date '+%F %T') end (exit $?)" >> "$LOG"
if [[ "$1" == "--once" ]]; then launchctl bootout "gui/$(id -u)/edu.lives.candidate-update-once" 2>/dev/null; rm -f "$HOME/Library/LaunchAgents/edu.lives.candidate-update-once.plist"; fi
