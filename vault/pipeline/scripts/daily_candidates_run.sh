#!/bin/bash
# RETIRED per JP 2026-12-04: the three-embedding-model vote, Haiku and Sonnet as the decider are retired; Perplexity pplx-decider-v1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, no answer after one retry = ERROR) and Sonnet 5.5 is consulted in its own columns (scripts/screen_core.py, prompt config/screen_prompt_2026-12-04.txt, approved by its sha8 in config/screen_prompt_approved.json). Every call below screens through screen_core.
# One cycle of the candidate update (JP, 2026-11-30): a headless Claude Code session searches Elicit and Undermind, the local script screens the new papers with screen_core (Perplexity decides, Sonnet 5.5 is consulted), and the new rows are added at the bottom of the tab of their source ("Candidates by source: ...") in the screening Google Sheet, with duplicates as Decision "duplicate" in the same tab.
# Runs every Tuesday at 14:00 from 2026-12-08 (launchd, pipeline/config/edu.lives.candidate-update.plist) and once on 2026-11-30 at 14:00 (edu.lives.candidate-update-once.plist, then removed). Never at other times. Log: ~/.cache/lives-bench/screening/daily/run.log
#   bash daily_candidates_run.sh [--once]
export PATH="/Users/ppatel/.local/bin:/Library/Frameworks/Python.framework/Versions/3.14/bin:/usr/local/bin:/usr/bin:/bin"
DIR="${LIVES_CANDIDATE_DIR:-$HOME/.cache/lives-bench/screening/daily}"; mkdir -p "$DIR"; LOG="$DIR/run.log"
SCRIPTS="/Users/ppatel/living-synthesis/pipeline/scripts"; PROMPT="/Users/ppatel/living-synthesis/pipeline/prompts/daily-candidates-v1.md"
export LIVES_EMBED_COMPARE=1 LIVES_EMBED_MODEL=gemma   # JP, 2026-12-08: weekly embedding comparison column (EmbeddingGemma 2, local); Sonnet 5.5 still screens every record
# Since 2026-12-04 there is one tab per source ("Candidates by source: ..."); this label only names the update in the Merged from tab column and in the Update log.
TITLE="${LIVES_TAB_TITLE:-Weekly update $(date +%Y-%m-%d)}"; [[ "$1" == "--once" ]] && TITLE="Weekly update $(date +%Y-%m-%d) 2pm"
# The weekly job runs on Tuesdays at 14:00, starting 2026-12-08 (JP, 2026-11-30): the Tuesday of 2026-12-01 is skipped.
if [[ "$(date +%F)" < "2026-12-08" && "$1" != "--once" ]]; then echo "$(date '+%F %T') skipped: the weekly updates start on 2026-12-08" >> "$LOG"; exit 0; fi
echo "$(date '+%F %T') start ($TITLE)" >> "$LOG"
RUNSTAMP=$(date +%Y%m%d_%H%M%S)   # rows files written from now on belong to this run (find_pdfs.py weekly, JP 2026-12-11)
# Boolean database searches (PubMed, Europe PMC, ACL Anthology, OpenAlex; arXiv left out since 2026-12-04): no Claude session needed. New records are deduplicated and queued, then screened by screen_core in resumable chunks (what is not screened yet waits for the next week).
# Quarterly full re-run (JP 2026-12-05): on the first Tuesday of January, April, July and October the Boolean sources and the preprint-server routes run over 2023-01-01 to today (--full), so records that were indexed late are found; the dedupe queues and screens only unseen records, and each route prints its unseen count before queuing. Other weeks: only what is new since the last run minus 28 days.
FULL=""; [[ "$(date +%u)" == 2 && $((10#$(date +%d))) -le 7 && " 01 04 07 10 " == *" $(date +%m) "* ]] && FULL="--full"
BTIME=3000; PTIME=7200; [[ -n "$FULL" ]] && BTIME=21600 && PTIME=43200 && echo "$(date '+%F %T') quarterly full re-run (--full)" >> "$LOG"
cd "$SCRIPTS" && timeout $BTIME python3 boolean_search.py run $FULL >> "$LOG" 2>&1
cd "$SCRIPTS" && timeout 7200 python3 daily_candidates.py screen-pending --max 2000 >> "$LOG" 2>&1
# Preprint servers (JP approved 2026-12-04: all preprint-server fetches weekly): PsyArXiv, the other OSF servers, Crossref preprint prefixes (EarthArXiv, engrXiv, ChemRxiv, TechRxiv, ScienceOpen, Preprints.org, Research Square, Authorea), bioRxiv, medRxiv, HAL and Zenodo. Only records new since the last run (minus 14 days) are fetched, matched with the same 11 Boolean v4 queries, deduplicated against the one-time download and everything seen, and queued for the tab "Candidates by source: preprint servers"; the screen-pending call after it screens them. A failing route does not stop the others. arXiv is not searched weekly any more (one-time snapshot done; the weekly OpenAlex ingest covers arXiv).
cd "$SCRIPTS" && timeout $PTIME python3 preprint_weekly.py run $FULL >> "$LOG" 2>&1
cd "$SCRIPTS" && timeout 7200 python3 daily_candidates.py screen-pending --max 2000 >> "$LOG" 2>&1
# MetaROR evaluated works (JP, 2026-12-03): new works are read from metaror.org, screened by screen_core (Perplexity decides; Sonnet 5.5 consulted, batch mode) and prepared as rows; the Claude session below appends them to the tab "Candidates by source: MetaROR" (step 7b of the prompt). A run that stops early is resumed by the next call.
cd "$SCRIPTS" && timeout 7200 python3 metaror_weekly.py run >> "$LOG" 2>&1
# NBER dropped from the weekly run (JP, 2026-12-08: not informative)
# cd "$SCRIPTS" && timeout 7200 python3 nber_weekly.py run >> "$LOG" 2>&1
# The cycle can be resumed (rows not sent stay in the state), so a session that stops early is started again: up to 3 attempts, the last one with Opus 5.5 (a Sonnet 5.5 session was once stopped by a safeguard message in the middle of a cycle).
# JP, 2026-12-08: with a Google service account key the rows go into the sheet through the Sheets API (sheets_push.py), and the Claude session only searches Elicit and Undermind (steps 1 to 6); without a key the session does everything as before
PUSH=0; ENVF=/Users/ppatel/.config/lives-ai-raters/.env
KEYF=$(grep -E '^GOOGLE_SERVICE_ACCOUNT_FILE=' "$ENVF" 2>/dev/null | head -1 | cut -d= -f2- | tr -d "\"'"); [[ -n "$KEYF" && -f "$KEYF" ]] && PUSH=1
EXTRA=""; [[ $PUSH == 1 ]] && EXTRA="
SEARCH-ONLY MODE (JP, 2026-12-08): do steps 1 to 6 only (waiting-for-tab, plan, the Elicit and Undermind searches, ingest, DOIs), then stop. Do NOT run package, do NOT write to the Google Sheet and do NOT run confirm-all: the script sheets_push.py does that after you."
for ATTEMPT in 1 2 3; do
  MODEL="claude-sonnet-5-5"; [[ $ATTEMPT == 3 ]] && MODEL="claude-opus-5-5"
  echo "$(date '+%F %T') attempt $ATTEMPT ($MODEL)" >> "$LOG"
  START_BYTES=$(wc -c < "$LOG")
  cd /tmp && timeout 2400 claude -p "Update label: $TITLE
$(cat "$PROMPT")$EXTRA" --model $MODEL --max-turns 80 \
    --allowedTools "Bash(python3 $SCRIPTS/daily_candidates.py:*)" "Bash(python3 $SCRIPTS/screen_rules.py:*)" "Bash(python3 $SCRIPTS/metaror_weekly.py:*)" "Bash(python3 $SCRIPTS/nber_weekly.py:*)" "Read" "Edit(/tmp/lives_*)" "mcp__elicit__search_papers" "mcp__undermind__search_papers" "mcp__undermind__inspect_deep_searches" "mcp__undermind__get_paper_info" "mcp__claude_ai_Google_Drive__create_file" "mcp__claude_ai_Google_Drive__trash_file" "mcp__claude_ai_Google_Sheets__get_spreadsheet" "mcp__claude_ai_Google_Sheets__get_values" "mcp__claude_ai_Google_Sheets__update_values" "mcp__claude_ai_Google_Sheets__update_formulas" "mcp__claude_ai_Google_Sheets__update_spreadsheet" "mcp__claude_ai_Google_Sheets__append_values" "mcp__claude_ai_Google_Sheets__copy_sheet_to_another_spreadsheet" \
    >> "$LOG" 2>&1
  LEFT=$(python3 "$SCRIPTS/daily_candidates.py" waiting-for-tab 2>/dev/null)
  LEFTM=$(python3 "$SCRIPTS/metaror_weekly.py" waiting 2>/dev/null)
  LEFTN=$(python3 "$SCRIPTS/nber_weekly.py" waiting 2>/dev/null)
  [[ $PUSH == 1 ]] && break   # the rows are sent by sheets_push.py below
  [[ "$LEFT" == "[]" && "$LEFTM" == "[]" && "$LEFTN" == "[]" ]] && break
  # JP, 2026-12-08: a missing tool or a refused upload fails the same way on every attempt (2026-12-08: three attempts, one on Opus, same result), so a retry only costs money
  if tail -c +$((START_BYTES+1)) "$LOG" | grep -qiE "not available in this session|are not available|aren.t available|not connected|sent by reference|no such tool"; then echo "$(date '+%F %T') attempt $ATTEMPT failed because a tool is missing; no more attempts (they would fail the same way)" >> "$LOG"; break; fi
  echo "$(date '+%F %T') rows not sent yet: $LEFT; MetaROR rows not sent yet: $LEFTM; NBER rows not sent yet: $LEFTN" >> "$LOG"
done
if [[ $PUSH == 1 ]]; then
  cd "$SCRIPTS" && python3 sheets_push.py >> "$LOG" 2>&1 || echo "$(date '+%F %T') sheets_push.py failed (exit $?); the rows stay waiting in the state and go into the sheet next time" >> "$LOG"
  URL1=$(grep -E "^OPEN: https://docs.google.com/spreadsheets/" "$LOG" | tail -1 | cut -d" " -f2); [[ -n "$URL1" ]] && open -na "Brave Browser" --args --new-window "$URL1" 2>/dev/null   # one tab only (JP, 2026-12-08)
fi
# PDFs and supplementary materials (JP 2026-12-11): the papers this run marked include go through find_pdfs.py (free sources, fetchpdf, Google Scholar);
# the ones still missing wait in ~/.cache/lives-bench/screening/pdfs/weekly/manual.csv for `find_pdfs.py manual`. Nothing is written to the Google Sheet,
# to Drive or to the vault. The supplement step (find_supp_mat.py) stays manual: it needs JP's four answers from `find_supp_mat.py start`.
echo "$(date '+%F %T') PDFs for this run's includes: start" >> "$LOG"
cd "$SCRIPTS" && timeout 10800 python3 find_pdfs.py weekly --since "$RUNSTAMP" >> "$LOG" 2>&1 || echo "$(date '+%F %T') find_pdfs.py weekly stopped (exit $?)" >> "$LOG"
echo "$(date '+%F %T') end (exit $?)" >> "$LOG"
date '+%F %T' > "$DIR/last_completed.txt"   # completion marker read by missed_jobs.py (JP, 2026-12-05: remind every hour until a missed job has run)
# Weekly reminder (JP, 2026-12-05), after every Tuesday routine has finished: ProQuest Dissertations & Theses has no free API, so a Human Expert checks it by hand through TDM Studio (if UMD has it) for new dissertations on AI-assisted research evaluation.
NOTE="Weekly reminder: all Tuesday routines finished. Human Expert: check ProQuest Dissertations & Theses for new dissertations by hand (TDM Studio); no automated route exists."
echo "$(date '+%F %T') $NOTE" >> "$LOG"
[[ "$1" != "--once" ]] && osascript -e "display notification \"Check ProQuest for new dissertations by hand (TDM Studio)\" with title \"LIVES weekly update finished\"" 2>/dev/null
if [[ "$1" == "--once" ]]; then launchctl bootout "gui/$(id -u)/edu.lives.candidate-update-once" 2>/dev/null; rm -f "$HOME/Library/LaunchAgents/edu.lives.candidate-update-once.plist"; fi
