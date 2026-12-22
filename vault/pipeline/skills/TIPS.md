---
type: tips
author: Claude (Sonnet 5.5), for Jay Patel (JP)
updated: 2026-12-04
---

# Tips

> **Cloud sync warning (added 2026-12-05).** Keep the vault out of every cloud-sync process (iCloud Drive, OneDrive, Dropbox, Google Drive) or make the sync keep every file on disk. When a sync service is low on space it replaces files with empty stand-ins ("evicted" or "dataless" files). A script that reads one gets 0 bytes or a cut-off file, which broke git packs, PDFs and the selftest on 2026-12-03 to 2026-12-05. Best: put the vault in an unsynced folder (for example `~/lives`) and back it up with git. If it must stay in `~/Documents`: iCloud Drive, right-click the folder in Finder, choose Keep Downloaded (and turn off Optimize Mac Storage); OneDrive, choose Always Keep on This Device; Dropbox, choose Make available offline. Check with `ls -lO FILE` (the flag `dataless` means evicted) and read a file with Python to download it again. Keep Downloaded is a workaround: a service can still pause or fail, so check the count of `dataless` files before a long run.

Short, practical notes learned while running the pipeline. Add one entry per lesson, newest first.

## Google Cloud and the Gemini API (personal Gmail account)

- **Reopen a closed billing account (JP, 2026-11-25).** In the Google Cloud console open Billing and the list of billing accounts. Closed accounts are hidden by default (clear the "Status: Active" filter). Click the **three vertical dots** on the account's row and choose the **active / open** option. Reopening is a payment-profile step, so do it yourself in the browser.
- **Check that the project is really on the paid tier.** In Google AI Studio open the rate-limits page for the project. A "Free tier" badge, or `gemini-4-neon` showing 0 / 0 / 0 for requests per minute, tokens per minute and requests per day, means calls will fail with HTTP 429 (free-tier quota, limit 0). Once billing is active and linked, the badge goes away and the limits are above 0.
- **One-call test.** `call_logger.logged_gemini(...)` with a one-word prompt costs about $0.001. A test is also the quickest way to see that the key belongs to the paid project.
- **Thinking tokens are billed as output.** Set the thinking level per step (`effort` in `logged_gemini`): low for routine steps, high for extraction.
- **Where the key lives.** `GEMINI_API_KEY` in `~/.config/lives-ai-raters/.env`. Never paste it in chat or the repo. Set a spending limit on the credit you loaded.

## Zotero

- Quit Zotero completely (Cmd+Q, not only the window) before a script writes to `zotero.sqlite`. Check with `pgrep -f Zotero.app`.
- Close open Word documents before `tidy_new_papers.py` runs (it converts through Microsoft Word, and an earlier conversion saved a document that had been left open), and read page 1 of every converted PDF.
- Merge duplicates only after a backup; `pipeline/scripts/zotero_merge_duplicates.py` writes one automatically and trashes (never deletes) the older copies.

## Screening sheets
- **Two different sheets.** The whole-library screening sheet (the Zotero folder) is updated by following "Adding new papers to the whole-library screening sheet" in `pipeline/screening/README.md`; do not re-upload that sheet, because that would replace your labels. The weekly candidate tabs ("Candidates by source: <source>") in the screening workbook follow `pipeline/docs/screening/ingest-checklist.md` and `route_tab.py` instead.
- **Count what you write.** Compare the number of cells written with the number expected (a temporary formula works). Formulas written into a filtered sheet skip the hidden rows (`docs/LOG-Screening.md`, lesson 1).

- **One prompt for every source (JP, 2026-12-04).** Screening uses `config/screen_prompt_2026-12-04.txt` for every tab. A script refuses to submit unless the prompt's sha8 (first 8 hex characters of its sha256, `shasum -a 256 FILE | cut -c1-8`) matches `config/screen_prompt_approved.json`; edit the prompt only after JP approves it, then record the new sha8. The guard file was still being written on 2026-12-04 (UNVERIFIED).
- **Sonnet 5.6 decides, Opus 5.6 gives a second opinion (JP, 2026-12-21).** Sonnet 5.6 rates every record and sets the Decision; Perplexity Decider 1.3 rates beside it and decides when Sonnet 5.6 gives no answer; Opus 5.6 rates every include and maybe, and a 0 turns the row grey ("likely no"): read those rows last. Haiku is no longer used in screening (JP, 2026-12-21), and the weekly Haiku comparison, the "Screening evidence (PIRD-OT)" tab, and the "Weekly model comparison" tab (with the GLiDE comparison) are turned off. From 2026-12-19 to 2026-12-21 Haiku 5.5 decided with an Opus 5.5 second opinion. Earlier rule (2026-12-04 evening to 2026-12-15): Sonnet 5.5 decided, and Perplexity ran only when a run's estimated Sonnet cost was above $10. A row with no answer after one retry gets ERROR; look at those rows first.
- **NBER requests.** One request per second at most, a descriptive User-Agent, Tuesdays only (JP's approval of 2026-12-04). Use `nber_weekly.py run --dry` before a real run.

## Downloads, files and the Drive limit (2026-12-04)
- **Brave settings for `find_supp_mat.py`.** Turn off "Ask where to save each file before downloading" and allow automatic downloads for the publisher sites; a Save As window blocks the automation (`pipeline/SETUP.md`, section 5).
- **When a download fails,** open a fresh Brave window with one tab per paper (`open -na "Brave Browser" --args --new-window URL1 URL2 ...`) and ask JP for help in the same reply that reports the failure. Do not bypass bot checks, logins or paywalls.
- **Drive limit.** The Drive connector refuses files over about 7 MB. Run `shrink_pdf.py FILE`; it never splits a file, and when it cannot reach the limit it leaves the original and says so.

## Long runs
- **Keep the Mac awake and plugged in.** JP uses Amphetamine for this (from JP's notes; not written in a repository file), so plug in the charger before a long run. An embedding run of 4,554 texts stalled for 1 hour 43 minutes when swap was full (`docs/LOG-Screening.md`, lesson 13).
- **Wait on a process id or a file, not on `pgrep -f`:** it matches its own command line and never ends (lesson 16). `rapidfuzz` is missing from the `venv-embed` environment, so scripts that import `daily_candidates` run with the system `python3`.
- **Save the batch job at submit time** (`job.json`), so a failed result fetch after the laptop sleeps can be repeated without paying again (Log 2026-12-03).

## Version control for the vault (Obsidian Git)
- The vault is the ground truth but had no history; only the GitHub copy did. Install the **Obsidian Git** plugin and initialize a repository in the vault folder (the `.gitignore` is already there).
- Suggested settings: auto commit every 10 minutes, commit message `vault: {{date}}`, pull and push only if you add a **private** remote. Keep the history local if you prefer.
- The GitHub repository stays the public mirror (`vault/` inside it). Syncing to it is still a pull request made with `check_repo_sync.py`; the vault's own git history is separate.
- PDFs, local run outputs and backups are ignored on purpose (see `.gitignore`).
- Before a risky edit, make a commit by hand. A bad edit on 2026-11-25 damaged a script and the only good copy was the last GitHub push.
