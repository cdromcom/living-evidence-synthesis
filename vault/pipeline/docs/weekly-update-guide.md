# AI disclosure

| Item | Detail |
| --- | --- |
| Model name | Claude Sonnet 5.5 (Anthropic) |
| Model ID | `claude-sonnet-5-5` |
| Version | Sonnet 5.5, as served by the Anthropic API on the date of access; no finer version string is exposed |
| Interface | Claude Code (command-line tool), session `018V3GVoeJtxS7ohnR3WQZHq` |
| Date of access | 2026-12-08 |
| What the AI did | Wrote this file from the pipeline's scripts, launchd settings, configuration files and run logs, and revised it during the session as the sources and automations changed. |
| Use of the output | JP (the first author) read and accepted the file. Facts and numbers come from the pipeline's own logs and files in this repository. |
| Limits | Cost figures are estimates from token counts, not invoices. Text written later by the AI in this file was not checked line by line by a second reader. |

User prompt:

> all of this needs to be somewhere in the READMe and SETUP instructions, IIRC. Is LIVES-DP updated to reflect the current sources, automations, file dependencies, API dependencies, etc? / for this LIVES-DP gsheets, both work and personal accounts have editor access, but I'll try to use m personal account going forward.

---

# Weekly candidate update: sources, automations, files and API dependencies

Last updated 2026-12-08 (JP and Claude). Read `../SETUP.md` first for folders, keys and software. This page describes what runs every Tuesday, where each source's rows go, what each step needs, and what to check when something fails.

## 1. What the weekly update does

Every Tuesday at 14:00 the Mac finds new papers about AI evaluating research outputs, screens each new record with Sonnet 5.6 (since 2026-12-21; Opus 5.6 gives a second opinion on every include and maybe), and puts the new rows into the screening Google Sheet. At the end it sends a report email.

Sheet: "lives-search-screening-2026-11-30-candidates-vs-seed-papers" (id in `config/candidate_sheet_tabs.json`, tab ids included). One tab per source, named "Candidates by source: <source>".

## 2. Automations (macOS launch agents)

| Launch agent | When | What it runs | Notes |
| --- | --- | --- | --- |
| `edu.lives.candidate-update` | Tuesday 14:00 | `scripts/daily_candidates_run.sh` | The weekly run. On the first Tuesday of January, April, July and October it also does a full re-run (`--full`, longer time limits). |
| `edu.lives.missed-jobs-check` | At login and every hour | `scripts/missed_jobs.py` | Reminds you every hour until a job listed in `config/scheduled_jobs.json` has completed (the run writes `~/.cache/lives-bench/screening/daily/last_completed.txt`). |
| `edu.lives.weekly-email` | Every 15 minutes | `scripts/weekly_email.py` | Waits for the Tuesday run to end, then runs post-run steps, 13 data quality checks and sends the email (HEY CLI) to the address in `~/.config/lives-ai-raters/email_to.txt` (one line, not committed). Sends once per Tuesday (marker `email_sent_<date>.txt`). |
| `edu.lives.rerun-failed` | Wednesday and Thursday 15:00 | `scripts/rerun_failed.py run` | Re-runs only the sources that failed on Tuesday, screens the new records, and sends the rows to the sheet. This includes single Elicit and Undermind searches and Undermind's monitored searches. A source that ran out of usage credits is skipped until the next Tuesday run. Each monitored search keeps its own last-checked date (`deep_checked` in `state.json`), so a push by another job, such as citation chasing on Friday, no longer moves its start date. Log `rerun.log`. |

Copies of the plists are in `config/`. Copy them to `~/Library/LaunchAgents/`, change the paths, then `launchctl bootstrap gui/$(id -u) <plist>`. Do not edit `daily_candidates_run.sh` while a run is in progress (bash reads the script as it runs).

## 3. Order of steps in one weekly run

1. Boolean searches of PubMed, Europe PMC, ACL Anthology and OpenAlex (`boolean_search.py run`). A source that returns 0 because of an error is retried up to 3 times (waits of 60 and 120 seconds).
2. `daily_candidates.py screen-pending`: Sonnet 5.6 (batch interface, prompt caching, effort low) screens every new record. Include = relevance 2 or 3, maybe = 1, exclude = 0. Perplexity Decider 1.3 rates every record beside it; Opus 5.6 then gives a second opinion on every include and maybe (a 0 marks the row "likely no"; section 5). Haiku is no longer used in screening (JP, 2026-12-21), and the weekly Haiku comparison, the "Screening evidence (PIRD-OT)" tab, and the "Weekly model comparison" tab (with the GLiDE comparison) are turned off. Sonnet 5.5 screened until 2026-12-15, and Haiku 5.5 with an Opus 5.5 second opinion from 2026-12-17 to 2026-12-21.
3. `preprint_weekly.py run`: PsyArXiv, OSF, Crossref preprint prefixes, bioRxiv, medRxiv, HAL, Zenodo, SSRN (Crossref DOI prefix 10.2139) and OpenReview. New records since the last run minus 28 days are matched locally against the same 11 Boolean version 4 queries.
4. `screen-pending` again.
5. `metaror_weekly.py run` (MetaROR evaluated works listing).
5a. Citation chasing is NOT part of the Tuesday run: it runs every Friday at 14:00 from 2026-12-11 (launch agent `edu.lives.citation-chase`, script `scripts/citation_chase_run.sh`, log `citation_run.log`; JP, 2026-12-10). `citation_chase.py run`: backward and forward citation chasing in OpenAlex from every JP include record (works published 2023 or later), then `screen-pending` in batches of 2,000 so each Sonnet run stays under the USD 10 guard. Rows go to "Candidates by source: Citation chasing"; one Search log row per round ("Citation chasing (OpenAlex)"); provenance in `citation_chase_provenance.jsonl`. Backward chasing runs once per seed; forward chasing re-checks every seed each week, at most 2,000 citing works per seed.
6. A headless Claude session (`claude -p`, Sonnet 5.6 (`claude-sonnet-5-6`; the third attempt uses Opus 5.6), up to 3 attempts, no retry when a tool is missing) searches Elicit and Undermind through their MCP servers and ingests the results (steps 1 to 6 of `prompts/daily-candidates-v1.md`). Elicit and Undermind slots alternate by ISO week (even indices on even weeks); `LIVES_PLAN_ALL=1` runs all.
7. `scripts/sheets_push.py` puts the rows into the sheet through the Google Sheets API (see section 6), appends the Search log and Update log rows, and opens the first changed tab (one tab only) in Brave. If there is no Google key the Claude session does this step instead (old path, step 7 onward of the prompt).
8. `rerun_failed.py note` lists the failed sources in `run.log` and `failed_runs.json` and shows a notification; the email lists them too. The run then writes `last_completed.txt`.
9. `weekly_email.py` re-runs Europe PMC if it failed, screens what it found, pushes any waiting rows, then (since 2026-12-10):
   - `prisma_flow.py` updates the living PRISMA 2020 flow diagram: the "PRISMA 2020 flow" tab of the sheet and the PNG, SVG and HTML diagrams (cumulative and latest update) in `pipeline/runs/prisma/<date>/`, drawn with the PRISMA2020 R package (`prisma_flow.R`). Boxes after title and abstract screening say "pending" until full-text screening starts.
   - `zotero_push.py --apply` adds every record JP marked include to the OASIS Lab Zotero group library, collection SysRev-LLMApp, and skips records already there.
   - `zotero_push.py pdfs --apply` attaches a PDF to each JP include item that has none. It tries the free routes of `find_pdfs.py` once per paper (no SerpAPI) and uploads to the group's Zotero file storage. Papers without an open copy are listed in `~/.cache/lives-bench/zotero-pdfs/manual.csv`; run `python3 scripts/find_pdfs.py manual ~/.cache/lives-bench/zotero-pdfs`, save the PDFs to `~/Downloads`, then `python3 scripts/find_pdfs.py collect ~/.cache/lives-bench/zotero-pdfs`; the next weekly run uploads them.

   It then runs the 13 checks and sends the email; both steps are listed with the other post-run steps.

Duplicates (records already seen from any source) are counted in the logs but are no longer written into the sheet (JP, 2026-12-08).

## 4. Sources

| Type | Source | How it is read | Tab |
| --- | --- | --- | --- |
| Bibliographic database | PubMed | NCBI E-utilities, Boolean v4 | PubMed |
| Bibliographic database | Europe PMC | REST search, Boolean v4 | Europe PMC |
| Bibliographic database | ACL Anthology | Boolean v4 | databases 2023+ |
| Bibliographic database | OpenAlex | API with key, Boolean v4 | databases 2023+ |
| Preprint server | PsyArXiv, OSF Preprints and other OSF servers, Crossref preprint prefixes, bioRxiv, medRxiv, HAL | Listing of new records, local Boolean v4 matching | preprint servers |
| Preprint server | SSRN | Crossref listing of DOI prefix 10.2139, local matching | SSRN |
| Data and software repository | Zenodo | Listing of new records, local matching | Zenodo |
| Peer-review platform | OpenReview | `api2.openreview.net/notes/search`, one quoted phrase per request (the service caps results at about 5,000 and needs no login), local matching | OpenReview |
| Evaluated works | MetaROR | Public listing at metaror.org | MetaROR |
| AI search tool | Elicit | MCP server `elicit` (https://elicit.com/api/mcp), four slots, half per week | Elicit and Undermind |
| AI search tool | Undermind | MCP server `undermind` (https://mcp.undermind.ai/mcp), five slots plus four monitored deep searches | Elicit and Undermind |

Not in the weekly run: NBER (dropped 2026-12-08; its tab "Candidates by source: NBER (all 2023+)" keeps the 2026-12-04 load), arXiv (the weekly route was retired; the tab keeps older rows), Semantic Scholar, DBLP and IEEE Xplore (switched off in `config/boolean_searches.json`, key `weekly_new_sources`; OpenAlex covers most of their records), ProQuest Dissertations (no free API; a reminder asks you to check by hand).

Queries: `config/boolean_searches.json` (11 Boolean version 4 queries) and `config/screening_queries.json` (Elicit and Undermind slots).

## 5. Screening

- **Current screening process (JP, 2026-12-21; every source, every weekly run, citation chasing included).** Claude Sonnet 5.6 (`claude-sonnet-5-6`, effort low, batch API with prompt caching) rates every new record 0 to 3 with the approved PIRD-OT prompt (version 4, `config/screen_prompt_pirdot_2026-12-04.txt`, sha8 `5c92a023`) and sets the Decision: 2 or 3 include, 1 maybe, 0 exclude. Perplexity Decider 1.3 rates every record beside it and decides only the records Sonnet 5.6 gives no answer for. Claude Opus 5.6 (`claude-opus-5-6`, effort medium, batch API with prompt caching, same prompt) then gives a second opinion on every include and maybe. A rating of 0 from Opus 5.6 marks the row "likely no" and turns it grey, so JP reads it last; Opus never changes the Decision. When Opus 5.6 rates a paper 0 but Perplexity's probability of relevance 1 to 3 is 0.3 or more, the row instead says "check: models disagree" (column "Opus 5.6 and Perplexity disagree?") and turns light orange, so JP looks at it before the grey rows. Haiku is no longer used in screening (JP, 2026-12-21), and the weekly Haiku comparison, the "Screening evidence (PIRD-OT)" tab, and the "Weekly model comparison" tab (with the GLiDE comparison) are turned off. Thinking cannot be turned off on the 5.6 models (effort `none` returns an error), so the first pass uses effort low. **Why Sonnet 5.6 then Opus 5.6: higher recall and higher precision.** On JP's 447 labeled records (86 relevant), Sonnet 5.6 then Opus 5.6 sent 132 records to JP and found 85 of the 86 relevant records (recall 0.988, precision 0.64). The earlier process, Haiku 5.5 then Opus 5.5, sent 140 and found 84 of 86 (recall 0.977, precision 0.60); Sonnet 5.6 alone sent 134 and found 85 of 86 (precision 0.63). On the locked test split (150 records, 29 relevant), Sonnet 5.6 then Opus 5.6 found 29 of 29 with precision 0.67. The one relevant record that every setup missed is "SciReplicate-Bench". JP chose this process because recall 0.988 is what matters; precision 0.64 is tolerable because weekly ingests are small. Cost per record at batch price: Sonnet 5.6 about USD 0.0039; Opus 5.6 about USD 0.0087 at full input price, about USD 0.005 with the prompt cache. Code: `screen_core.py` (`DECIDER = 'first'`, `FIRST_MODEL`, `SECOND_MODEL`, `screen_core.second_opinion`); tab columns "Sonnet 5.6 relevance (0-3)", "Sonnet 5.6: names an AI system?", "Sonnet 5.6: AI evaluates research outputs?", "Sonnet 5.6: human or benchmark comparison?", "Sonnet 5.6: reason", "Opus 5.6 second opinion (0-3)", "Opus 5.6: likely no?", "Opus 5.6: reason", and "Opus 5.6 and Perplexity disagree?", added on 2026-12-21 at the right end of all 16 candidate tabs (the Haiku 5.5 and Opus 5.5 columns stay for older rows and are blank on new rows); evaluation files in `pipeline/evals/screening-2026-12-21-models-5-6/`.
- **Earlier process (JP, 2026-12-19 to 2026-12-21; replaced by the Sonnet 5.6 process above; every source, every weekly run, citation chasing included).** Claude Haiku 5.5 (batch API) rates every new record 0 to 3 with the approved PIRD-OT prompt (`config/screen_prompt_pirdot_2026-12-04.txt`, sha8 `5c92a023`) and sets the Decision: 2 or 3 include, 1 maybe, 0 exclude. Perplexity Decider 1.3 rates every record beside it and decides only the records Haiku gives no answer for. Claude Opus 5.5 (batch API, same prompt, medium effort) then gives a second opinion on every include and maybe. A rating of 0 from Opus marks the row "likely no" and turns it grey, so JP reads it last; Opus never changes the Decision. When Opus rates a paper 0 but Perplexity's probability of relevance 1 to 3 is 0.3 or more, the row instead says "check: models disagree" (column "Opus 5.5 and Perplexity disagree?") and turns light orange, so JP looks at it before the grey rows (in the 2026-12-19 test, 9 of the 64 papers Opus rated 0, including both papers it set aside while they were still labeled relevant). All screening calls use prompt caching on the shared prompt (`llm_batch.plan_caching`; in the 2026-12-19 test, 203 of 204 Opus requests read the prompt from the cache, 77% of the input tokens). **Why Opus 5.5: high recall and good precision.** On JP's 447 labeled records (86 relevant after JP corrected 2 labels on 2026-12-19), Haiku sent 204 records to JP. Opus rated 64 of them 0, and none of the 64 was relevant: it kept 84 of 84 relevant records (recall 1.00 for the second-opinion step; the whole screen's recall stays 84 of 86, 0.98, because Haiku itself missed 2). The share of relevant records among those left for JP (precision) rose from 0.41 with Haiku alone to 0.60. On the locked test split, Opus kept 28 of 28 relevant records with precision 0.65. Before JP's label corrections, Opus set aside 2 of 86 relevant records; JP then relabeled both as not relevant (they classify or extract rather than check quality). Cost: about USD 0.005 per record with the prompt cache, about USD 1.70 a week for the second opinion and about USD 2.10 a week for all screening (forecast from the 2026-12-08 and 2026-12-15 runs). Fable 5.2 gave the same result (precision 0.61) at about 1.7 times the cost; it was chosen first on 2026-12-19 and replaced by Opus 5.5 the same day. Code: `screen_core.second_opinion`; tab columns "Opus 5.5 second opinion (0-3)", "Opus 5.5: likely no?", "Opus 5.5: reason" (plus "Haiku: reason"), at the right end of every candidate tab; evaluation files in `pipeline/evals/screening-2026-12-19-second/`.
- Earlier (2026-12-04 to 2026-12-15): Sonnet 5.5 decided through the batch API, using the approved prompt in `config/screen_prompt_approved.json`, at about 0.0045 USD per record (the OpenReview backfill of 1,593 records was estimated at 7.17 USD).
- Optional comparison (off by default): set `LIVES_EMBED_COMPARE=1` (on in the weekly run since 2026-12-08 with `LIVES_EMBED_MODEL=gemma`, EmbeddingGemma 2, local; other choices gemini2, openai3l). The "JP: note" column gets the model name, a max-seed score and a regression score with would-skip flags, and `log.txt` gets a 2x2 count for each. It never changes the decision. Seed corpus: `config/seed_corpus_2026-12-08.json` (121 papers). Result of the 2026-12-08 test: no model reaches 99 percent recall at 50 percent skip, so every record still goes to Sonnet.
- State and results: `~/.cache/lives-bench/screening/daily/` (`state.json`, `log.txt`, `rows_*.json`).

## 6. Google Sheets access

The weekly job writes with a Google service account, not with a Claude session.

1. Google Cloud project with the Sheets API enabled (Google Cloud console, APIs and Services, Library, Google Sheets API, Enable).
2. A service account (JP's is named lives-dp-agent), with a JSON key saved in `~/.config/lives-ai-raters/` (mode 600, never committed).
3. Line in `~/.config/lives-ai-raters/.env`: `GOOGLE_SERVICE_ACCOUNT_FILE=/Users/<you>/.config/lives-ai-raters/<key file>.json`.
4. The spreadsheet shared with the service account address as Editor. Both JP's work and personal Google accounts also have Editor access.

`sheets_push.py` skips rows whose Source id is already in the tab, appends the rest, copies the formats and dropdowns of row 3, reads the Source id column again and stops if any new id is not there exactly once, then marks the rows files as sent (`daily_candidates.py confirm-all`). With no key, it exits with code 2 and the run falls back to the Claude session. Test: `python3 scripts/sheets_push.py --dry` packages and prints counts without writing.

## 7. MCP servers (Claude Code)

Elicit and Undermind are added at user level (`claude mcp add --scope user --transport http <name> <url>`), so a headless session started from any folder sees them. Undermind needs one interactive sign-in (`/mcp` in Claude Code). Claude Code stores the sign-in and refreshes it; `claude mcp list` shows "Needs authentication" if one expires. Tool names used by the job: `mcp__elicit__search_papers`, `mcp__undermind__search_papers`, `mcp__undermind__inspect_deep_searches`, `mcp__undermind__get_paper_info`.

## 8. Credentials and outside services

| Service | Used for | Where the key lives |
| --- | --- | --- |
| Anthropic API | Screening (batch, prompt caching): Sonnet 5.6 decides, Opus 5.6 gives the second opinion on includes and maybes (since 2026-12-21; Haiku is no longer used in screening, JP 2026-12-21); Sonnet, Haiku and Opus in other stages | `ANTHROPIC_API_KEY` in `.env` |
| Perplexity | Perplexity Decider 1.3 rates every record beside Sonnet 5.6 and decides the records Sonnet 5.6 gives no answer for | `PERPLEXITY_API_KEY` |
| OpenAlex | Boolean search | `OPENALEX_API_KEY` |
| NCBI | PubMed | `NCBI_API_KEY` |
| Unpaywall, arXiv | Contact email sent to those services | `UNPAYWALL_EMAIL`, `ARXIV_CONTACT` |
| Semantic Scholar, IEEE Xplore | Optional, switched off for the weekly run | `SEMANTIC_SCHOLAR_API_KEY`, `IEEE_XPLORE_API_KEY` |
| Gemini, OpenAI | Other raters; embedding comparison (optional) | `GEMINI_API_KEY`, `OPENAI_API_KEY` |
| Google Sheets API | Writing the screening sheet | `GOOGLE_SERVICE_ACCOUNT_FILE` |
| Elicit, Undermind | Weekly AI searches | MCP sign-in in Claude Code |
| HEY CLI | The weekly email | HEY sign-in of the `hey` command (`~/.config/hey-cli`) |
| Crossref, Zenodo, HAL, OSF, bioRxiv, medRxiv, MetaROR, OpenReview, Europe PMC, ACL | Public APIs, no key (polite request rates built into the scripts) | none |

## 9. Files and folders the weekly update reads or writes

| Path | Purpose |
| --- | --- |
| `pipeline/scripts/daily_candidates_run.sh` | The weekly run. |
| `pipeline/scripts/boolean_search.py`, `preprint_weekly.py`, `metaror_weekly.py`, `daily_candidates.py`, `screen_core.py`, `route_match.py`, `sheets_push.py`, `weekly_email.py`, `missed_jobs.py`, `prisma_flow.py`, `prisma_flow.R`, `zotero_push.py`, `citation_chase.py` | Steps listed above. |
| `pipeline/runs/prisma/<date>/` | PRISMA 2020 flow diagrams of each weekly update (CSV inputs, PNG, SVG, HTML). |
| `pipeline/prompts/daily-candidates-v1.md` | Instructions for the Claude session. |
| `pipeline/config/boolean_searches.json`, `screening_queries.json`, `candidate_sheet_tabs.json`, `candidates-by-source-heads.json`, `scheduled_jobs.json`, `screen_prompt_approved.json` | Queries, tab ids, column heads, schedule, prompt. |
| `pipeline/assets/lives-turtle.svg`, `.png` | Logo in the email. |
| `~/.cache/lives-bench/screening/daily/` | State, logs (`run.log`, `log.txt`, `email.out`, `email.err`), `rows_*.json`, `post_<date>.json`, `last_completed.txt`, `email_sent_<date>.txt`. Not committed. |
| `~/.config/lives-ai-raters/.env` and the Google key file | Secrets. Not committed. |

## 9a. Environment variables

`LIVES_CANDIDATE_DIR` (state folder), `LIVES_PREPRINT_STATE`, `LIVES_PLAN_ALL=1` (all Elicit and Undermind slots), `LIVES_EMBED_COMPARE=1` and `LIVES_EMBED_THRESHOLD` (embedding comparison), `LIVES_OFFLINE`.

## 10. When something fails

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| A source shows 0 results with an error in the Search log | The service was down (for example Europe PMC HTTP 503) | The run retries 3 times; the email job re-runs Europe PMC after the run, and `rerun_failed.py` re-runs every failed source on Wednesday and Thursday at 15:00 (`rerun_failed.py status` shows what is missing; `run --once` runs it now). Check `run.log` for "attempt N failed". |
| Rows stay waiting (`daily_candidates.py waiting-for-tab` is not `[]`) | `sheets_push.py` failed or no key | Run `python3 scripts/sheets_push.py`. It is safe to repeat. |
| `sheets_push.py` says 403 Sheets API disabled | API not enabled in the Google Cloud project | Enable it in the Google Cloud project of the service account (section 6). |
| `sheets_push.py` says 403 or 404 on the sheet | Sheet not shared with the service account | Share it as Editor. |
| The Claude session says Elicit or Undermind tools are not available | MCP server not signed in or not added at user level | `claude mcp list`, then `/mcp` to sign in. |
| Workbook export stops with IllegalCharacterError | A control character in a title | Fixed 2026-12-08 in `daily_candidates.py`; the script now strips them. |
| The PRISMA step fails with "requires pandoc" | pandoc not on the launch agent's PATH | `prisma_flow.py` adds `/opt/homebrew/bin` for the R step; install pandoc with Homebrew if it is missing. |
| The Zotero PDF step reports upload failures | The group's Zotero file storage is full (it uses the group owner's quota) | Check storage at zotero.org/settings/storage; the PDFs stay in `~/.cache/lives-bench/zotero-pdfs/pdfs/` and upload on the next run. |
| The Zotero step fails with 403 | The Zotero key has no write access to the OASIS Lab group | Make a new key at zotero.org/settings/keys with write access to the group and put it in `.env` as `ZOTERO_API_KEY`. |
| No email arrives | The email job did not see "end" in `run.log`, or HEY is signed out | Read `email.out` and `email.err`; run `python3 scripts/weekly_email.py --dry-run`. |

## 11. Known gaps (2026-12-08)

- Elicit and Undermind need a live Claude Code sign-in; if one expires the weekly run skips that source and the email says so.
- The email's sheet check samples source ids; it reported a false failure on 2026-12-08 because it ran before the rows reached the sheet.
- Rows that ended in `ERROR` (4 OpenReview records on 2026-12-08) stay in the tab until re-screened.
- The first full weekly push through `sheets_push.py` with real rows has not run yet; only a scratch tab test.
