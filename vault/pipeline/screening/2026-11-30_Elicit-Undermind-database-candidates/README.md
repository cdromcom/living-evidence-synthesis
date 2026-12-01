---
author: Claude Sonnet 5.5, for JP
created: 2026-12-01
page_type: readme
---

# Screening: Elicit, Undermind and database candidates (living review)

Abstracts and labels may be kept in this repository (JP, 2026-12-01). PDFs stay in Google Drive and the vault pdfs folder; they never go in the repository.

## What is here
- `search_log.csv`: one row per source per run (hits, fetched, duplicates removed, new, include/maybe/exclude), copied from the tab Search log.
- `candidates_2026-11-30_2pm.csv`: the candidate tab with full abstracts (the labels column is empty until JP labels it; export the labeled tab again then).
- `update_log.csv`: one row per weekly update, copied from the tab Update log.
- `drive_folder_index.md`: the Drive folder tree and the file names and links.
- Strings, term lists and scripts: `pipeline/config/boolean_searches.json`, `pipeline/config/screening_queries.json`, `pipeline/scripts/boolean_search.py`, `daily_candidates.py`, `screen_papers.py`; the approved strings: `pipeline/skills/Search proposal - Boolean strings v4 (2026-12-01).md`.

## How the two copies stay in step
The Google Sheet is the working copy; this folder is a dated snapshot (copied by Claude after each update, on request). The repository is not synced automatically and a person edits the sheet, so the sheet is the source of truth. Last snapshot: 2026-12-01.

## AI triage and human screening
The three embedding models vote include, maybe or exclude by similarity to the seed papers (AI triage). Only the Human Expert's yes or no labels in the sheet are screening decisions.
