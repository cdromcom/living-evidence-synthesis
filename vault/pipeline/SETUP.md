# Setup (do this first)

> **Cloud sync warning (added 2026-12-05).** Keep the vault out of every cloud-sync process (iCloud Drive, OneDrive, Dropbox, Google Drive) or make the sync keep every file on disk. When a sync service is low on space it replaces files with empty stand-ins ("evicted" or "dataless" files). A script that reads one gets 0 bytes or a cut-off file, which broke git packs, PDFs and the selftest on 2026-12-03 to 2026-12-05. Best: put the vault in an unsynced folder (done on 2026-12-05: `~/living-synthesis`, with a link at `~/Documents/living-synthesis`) and back it up with git. If it must stay in `~/Documents`: iCloud Drive, right-click the folder in Finder, choose Keep Downloaded (and turn off Optimize Mac Storage); OneDrive, choose Always Keep on This Device; Dropbox, choose Make available offline. Check with `ls -lO FILE` (the flag `dataless` means evicted) and read a file with Python to download it again. Keep Downloaded is a workaround: a service can still pause or fail, so check the count of `dataless` files before a long run.

Nearly every script in `pipeline/scripts/` assumes the folder layout, accounts, keys and browser settings below. If one of them is missing, scripts fail partway through a run (a missing key stops a batch after it has started; a missing folder makes a script scan nothing). Finish this page before running anything else. Written 2026-12-04 from the setup used on JP's Mac.

## 1. Folder layout

Scripts build paths from your home folder (`Path.home()`), so you can use any user name, but the folders must have these names.

| Folder | Purpose |
| --- | --- |
| `~/living-synthesis/` (since 2026-12-05; `~/Documents/living-synthesis` is a symbolic link to it so old paths still work) | The vault: this repo's `vault/` folder. Contains `pipeline/` (code, docs, config) and `sysrev/dgraph/` (discourse-graph pages). Set `LIVES_VAULT` to use another location. |
| `~/Documents/living-synthesis/sysrev/dgraph/source/pdfs/seed-papers/` | Study report PDFs for the seed papers. |
| `~/Documents/living-synthesis/sysrev/dgraph/source/pdfs/off-shoot-papers/` | Study report PDFs for papers found by the searches. A folder `<report name> - Supplementary` beside a report holds its supplementary files. |
| `~/Documents/living-synthesis/sysrev/dgraph/source/pdfs/archived-db2023/` | Reports set aside after screening. Scripts skip this folder. |
| `~/Documents/living-synthesis/sysrev/dgraph/source/pdfs/archived-excluded-2026-12-04/` | Six reports on proposals and ethics review that JP archived on 2026-12-04 (Ding, Fukataki, Mike, Sandstrom and Thelwall, Tran and Nguyen, Williams). |
| `~/.cache/lives-bench/` | Working files that are not committed: `screening/` (lists, state, results), `models/`, and the virtual environments `venv-embed`, `venv-howfairis`, `venv-tables`. Safe to rebuild, slow to rebuild. |
| `~/.config/lives-ai-raters/.env` | API keys, one `NAME=value` per line. Never commit this file. |

PDFs are never committed to the repository. Keep them in the folders above only.

## 2. Software

- Python 3.12 or newer, `pip install -r pipeline/requirements.txt` (PyMuPDF must be version 2.2 with `pymupdf-layout`; version 1.27 finds half as many table values).
- Retired per JP 2026-12-04 (screening runs through APIs, so this environment is not needed for screening; on 2026-12-04 Perplexity Decider 1.3 decided with Sonnet 5.5 as a second opinion, from 2026-12-19 Haiku 5.5 decided with an Opus 5.5 second opinion, and since 2026-12-21 Sonnet 5.6 decides with an Opus 5.6 second opinion, see `pipeline/skills/Skill.md`, "Screening candidate papers: current process"; the embedding model for duplicate-node candidates still uses it): screening by embeddings needs its own virtual environment: `python3 -m venv ~/.cache/lives-bench/venv-embed` and `pip install -r pipeline/requirements-screening.txt` (a Mac with 24 GB was used).
- `gh` (GitHub command line), signed in with `gh auth login`. Supplementary-file downloads from GitHub use it, because anonymous access allows 60 requests an hour.
- `poppler` (`brew install poppler`) for `pdftoppm`.
- `fetchpdf` (`pip install fetchpdf`, added 2026-12-10) for step 1b of `find_pdfs.py` and step 0 of `find_supp_mat.py fetch`. It reads its settings only from a file named `.env.local`; make `~/.env.local` a link to the keys file (`ln -s ~/.config/lives-ai-raters/.env ~/.env.local`) and add the three lines it needs under its own names: `EMAIL=${UNPAYWALL_EMAIL}`, `OPENALEXAPIKEY=${OPENALEX_API_KEY}`, `SERPAPI_API_KEY=${SERP_API_Key}` (and `ELSEVIER_TDM_API_KEY=${ELSEVIER_API_KEY}` if you have an Elsevier key; it gives full text only on the campus network). Because of the link, fetchpdf also loads `ANTHROPIC_API_KEY`; if it starts the Claude command line, that run is billed to the API account.
- UMD library access for fetchpdf (optional): in your own terminal run `fetchpdf fetchcookies --redirector "https://proxy-um.researchport.umd.edu/login?url=" --name "UMD Libraries" --browser brave` and sign in with your UMD account. On 2026-12-10 it worked for IEEE, SAGE, Springer and Oxford Academic. When the sign-in lapses, `fetchpdf cookies refresh` re-opens the tabs. Reading Brave's cookies needs Full Disk Access for that terminal app; the cookies are then kept in `~/.config/fetchpdf/cookies/` (owner-only), so pipeline runs do not need it.
- Playwright's browser for fetchpdf's browser-based downloads and for printing HTML full text: `python3 -m playwright install chromium-headless-shell` (run it again after upgrading Playwright).
- Run `python3 pipeline/scripts/selftest.py` after installing. It should pass.

## 3. Accounts and keys

Put these in `~/.config/lives-ai-raters/.env`. Only the first block is needed for searching and screening; the rest are needed for rating and quality signals.

| Key | Used for |
| --- | --- |
| `OPENALEX_API_KEY`, `UNPAYWALL_EMAIL`, `ARXIV_CONTACT`, `SEMANTIC_SCHOLAR_API_KEY` | Finding papers, open-access PDFs, citation data. The two contact values are your own email address, sent to those services. |
| `ANTHROPIC_API_KEY` | Extraction with Claude; screening (Sonnet 5.6 decides, Opus 5.6 gives the second opinion on includes and maybes, since 2026-12-21; Haiku is no longer used in screening, JP 2026-12-21). The pipeline uses the batch interface only, with prompt caching. |
| `OPENAI_API_KEY`, `GEMINI_API_KEY`, `PERPLEXITY_API_KEY`, `LIQUID_API_KEY`, `BASETEN_API_KEY`, `SUBQ_API_KEY`, `TYPESAFE_API_KEY`, `TINKER_API_KEY` | Second and third raters and the decision models. |
| `PANGRAM_API_KEY` | AI-generated text check. |
| `SERP_API_Key`, `SCHOLARDATA_API_URL`, `NCBI_API_KEY`, `IEEE_XPLORE_API_KEY` | Optional search helpers (`NCBI_API_KEY` raises the PubMed rate limit; IEEE Xplore is switched off in the weekly run). |
| `GOOGLE_SERVICE_ACCOUNT_FILE` | Full path of the Google service account JSON key that lets `sheets_push.py` write the screening sheet (section 4). Keep the key file next to `.env`, mode 600, never committed. |

**Current screening process (JP, 2026-12-21; every source, every weekly run, citation chasing included).** Claude Sonnet 5.6 (`claude-sonnet-5-6`, effort low, batch API with prompt caching) rates every new record 0 to 3 with the approved PIRD-OT prompt (version 4, `config/screen_prompt_pirdot_2026-12-04.txt`, sha8 `5c92a023`) and sets the Decision: 2 or 3 include, 1 maybe, 0 exclude. Perplexity Decider 1.3 rates every record beside it and decides only the records Sonnet 5.6 gives no answer for. Claude Opus 5.6 (`claude-opus-5-6`, effort medium, batch API with prompt caching, same prompt) then gives a second opinion on every include and maybe. A rating of 0 from Opus 5.6 marks the row "likely no" and turns it grey, so JP reads it last; Opus never changes the Decision. When Opus 5.6 rates a paper 0 but Perplexity's probability of relevance 1 to 3 is 0.3 or more, the row instead says "check: models disagree" (column "Opus 5.6 and Perplexity disagree?") and turns light orange, so JP looks at it before the grey rows. Haiku is no longer used in screening (JP, 2026-12-21), and the weekly Haiku comparison, the "Screening evidence (PIRD-OT)" tab, and the "Weekly model comparison" tab (with the GLiDE comparison) are turned off. Thinking cannot be turned off on the 5.6 models (effort `none` returns an error), so the first pass uses effort low. **Why Sonnet 5.6 then Opus 5.6: higher recall and higher precision.** On JP's 447 labeled records (86 relevant), Sonnet 5.6 then Opus 5.6 sent 132 records to JP and found 85 of the 86 relevant records (recall 0.988, precision 0.64). The earlier process, Haiku 5.5 then Opus 5.5, sent 140 and found 84 of 86 (recall 0.977, precision 0.60); Sonnet 5.6 alone sent 134 and found 85 of 86 (precision 0.63). On the locked test split (150 records, 29 relevant), Sonnet 5.6 then Opus 5.6 found 29 of 29 with precision 0.67. The one relevant record that every setup missed is "SciReplicate-Bench". JP chose this process because recall 0.988 is what matters; precision 0.64 is tolerable because weekly ingests are small. Cost per record at batch price: Sonnet 5.6 about USD 0.0039; Opus 5.6 about USD 0.0087 at full input price, about USD 0.005 with the prompt cache. Code: `screen_core.py` (`DECIDER = 'first'`, `FIRST_MODEL`, `SECOND_MODEL`, `screen_core.second_opinion`); tab columns "Sonnet 5.6 relevance (0-3)", "Sonnet 5.6: names an AI system?", "Sonnet 5.6: AI evaluates research outputs?", "Sonnet 5.6: human or benchmark comparison?", "Sonnet 5.6: reason", "Opus 5.6 second opinion (0-3)", "Opus 5.6: likely no?", "Opus 5.6: reason", and "Opus 5.6 and Perplexity disagree?", added on 2026-12-21 at the right end of all 16 candidate tabs (the Haiku 5.5 and Opus 5.5 columns stay for older rows and are blank on new rows); evaluation files in `pipeline/evals/screening-2026-12-21-models-5-6/`.

**Earlier process (JP, 2026-12-19 to 2026-12-21; replaced by the Sonnet 5.6 process above; every source, every weekly run, citation chasing included).** Claude Haiku 5.5 (batch API) rates every new record 0 to 3 with the approved PIRD-OT prompt (`config/screen_prompt_pirdot_2026-12-04.txt`, sha8 `5c92a023`) and sets the Decision: 2 or 3 include, 1 maybe, 0 exclude. Perplexity Decider 1.3 rates every record beside it and decides only the records Haiku gives no answer for. Claude Opus 5.5 (batch API, same prompt, medium effort) then gives a second opinion on every include and maybe. A rating of 0 from Opus marks the row "likely no" and turns it grey, so JP reads it last; Opus never changes the Decision. When Opus rates a paper 0 but Perplexity's probability of relevance 1 to 3 is 0.3 or more, the row instead says "check: models disagree" (column "Opus 5.5 and Perplexity disagree?") and turns light orange, so JP looks at it before the grey rows (in the 2026-12-19 test, 9 of the 64 papers Opus rated 0, including both papers it set aside while they were still labeled relevant). All screening calls use prompt caching on the shared prompt (`llm_batch.plan_caching`; in the 2026-12-19 test, 203 of 204 Opus requests read the prompt from the cache, 77% of the input tokens). **Why Opus 5.5: high recall and good precision.** On JP's 447 labeled records (86 relevant after JP corrected 2 labels on 2026-12-19), Haiku sent 204 records to JP. Opus rated 64 of them 0, and none of the 64 was relevant: it kept 84 of 84 relevant records (recall 1.00 for the second-opinion step; the whole screen's recall stays 84 of 86, 0.98, because Haiku itself missed 2). The share of relevant records among those left for JP (precision) rose from 0.41 with Haiku alone to 0.60. On the locked test split, Opus kept 28 of 28 relevant records with precision 0.65. Before JP's label corrections, Opus set aside 2 of 86 relevant records; JP then relabeled both as not relevant (they classify or extract rather than check quality). Cost: about USD 0.005 per record with the prompt cache, about USD 1.70 a week for the second opinion and about USD 2.10 a week for all screening (forecast from the 2026-12-08 and 2026-12-15 runs). Fable 5.2 gave the same result (precision 0.61) at about 1.7 times the cost; it was chosen first on 2026-12-19 and replaced by Opus 5.5 the same day. Code: `screen_core.second_opinion`; tab columns "Opus 5.5 second opinion (0-3)", "Opus 5.5: likely no?", "Opus 5.5: reason" (plus "Haiku: reason"), at the right end of every candidate tab; evaluation files in `pipeline/evals/screening-2026-12-19-second/`.

Earlier (2026-12-15 to 2026-12-17, replaced by the process above): Perplexity Decider 1.3 decided every candidate in the weekly update (`PERPLEXITY_API_KEY` is required; the run log says "Perplexity Decider 1.3 decides this run"). A record rated 0 becomes maybe when its probability of relevance 1 to 3 is 0.3 or more. Haiku 5.5 (`ANTHROPIC_API_KEY`, needs credit) and GLiDE with a 0.03 cutoff (`GLIDE_API_KEY`, Fastino) rate the same records every week for comparison only; see the tabs "Screening evidence (PIRD-OT)" and "Weekly model comparison". NBER was dropped from the weekly run on 2026-12-08.

Other accounts: Elicit and Undermind (weekly candidate searches; add both as user-level MCP servers with `claude mcp add --scope user --transport http elicit https://elicit.com/api/mcp` and `... undermind https://mcp.undermind.ai/mcp`, then sign in once with `/mcp`), Google (Drive and Sheets for the review sheets), the HEY command line (`hey`, for the weekly email), GitHub (this repository), Zotero (the weekly update adds JP include records to the OASIS Lab group collection SysRev-LLMApp; put `ZOTERO_API_KEY`, `ZOTERO_LIBRARY_ID=2451508`, `ZOTERO_LIBRARY_TYPE=group` and `ZOTERO_COLLECTION_KEY=ZTFUBDZ7` in `.env`; the key needs write access to the group; `pip install pyzotero`).

The living PRISMA 2020 flow diagram needs R with the packages PRISMA2020 and rsvg, and pandoc (Homebrew, `/opt/homebrew/bin/pandoc`).

The weekly report email goes to the address in `~/.config/lives-ai-raters/email_to.txt` (one line with your address; create it, never commit it).

The full list of sources, API dependencies and files of the weekly update is in `pipeline/docs/weekly-update-guide.md`.

## 4. Google files

Several scripts contain the Google Sheet and Drive folder ids used by JP's project (the hackathon sheet, the screening sheet, the Drive backup folders). Copy the sheets to your own Drive and replace those ids before running any `*_to_gsheet.py` script, or the scripts write to JP's files and fail on yours. This part is still being cleaned up.

**Weekly write access (added 2026-12-08).** The weekly job writes to the screening sheet through the Google Sheets API:
1. In Google Cloud (any account), create a project and enable the Google Sheets API.
2. Create a service account in that project and download a JSON key into `~/.config/lives-ai-raters/` (mode 600).
3. Add `GOOGLE_SERVICE_ACCOUNT_FILE=<full path of the key file>` to `.env`.
4. Share the spreadsheet with the service account's email address (`...@<project>.iam.gserviceaccount.com`) as Editor.
Test with `python3 pipeline/scripts/sheets_push.py --dry`. Without the key the weekly run falls back to a Claude session that does the sheet step with the Google Sheets connector.

## 5. Mac and browser settings (for `find_supp_mat.py`)

The supplementary-file download opens publisher pages in a browser and clicks download links. It was built and tested with Brave on macOS. Chrome should work with the same settings (the page names differ: `chrome://settings/content/automaticDownloads` instead of `brave://settings/content/automaticDownloads`). Edge or Firefox are untested.

1. Install the Claude in Chrome extension in the browser you will use and sign in.
2. Turn off "Ask where to save each file before downloading" in the browser's download settings. A Save As window blocks the automation.
3. Allow automatic downloads for the publisher sites. The file `~/.cache/lives-bench/screening/supp_mat/brave_allowed_download_sites.txt` (created by `find_supp_mat.py`) lists the sites JP allowed (Springer, Nature, Wiley, Elsevier, Cell, MDPI, Frontiers, OUP, Cambridge, JAMA, GitHub, Zenodo, OSF and others). Add each one under Settings, Privacy, Site settings, Automatic downloads.
4. Downloads land in the last folder you used. Set `~/Downloads` as the download folder; `find_supp_mat.py take N` moves new files into the right supplementary folder by their creation time.
5. macOS only: the script uses `osascript` to read and close browser tabs, `open -na` to open windows, and the Trash for removed files. On Linux or Windows replace those calls first.
6. The first time `osascript` talks to the browser, macOS asks for permission. Allow it.

Run `python3 pipeline/scripts/find_supp_mat.py start` and answer its questions; it prints the next step after every command.

Before a long run (several papers or a batch set), read `pipeline/docs/run-memory-and-stability.md` and start `pipeline/scripts/ram_watch.py`; a frozen Mac stopped the 2026-12-06 overnight runs.

## 6. Weekly update (macOS launch agents)

Three launch agents run the weekly update; copies of the plists are in `pipeline/config/`. Copy them to `~/Library/LaunchAgents/`, edit the paths, then run `launchctl bootstrap gui/$(id -u) <plist>`.

| Plist | When | Purpose |
| --- | --- | --- |
| `edu.lives.candidate-update.plist` | Tuesday 15:00 | The weekly candidate update (`daily_candidates_run.sh`). |
| `edu.lives.missed-jobs-check.plist` | Login and hourly | Reminds you when a scheduled job did not run (the Mac was off). |
| `edu.lives.weekly-email.plist` | Every 15 minutes | Sends the Tuesday report email after the run ends. |

Skip them if you run the update by hand. Details, steps and troubleshooting: `pipeline/docs/weekly-update-guide.md`.

## 7. What is not in this repository

PDFs, API keys, the `~/.cache/lives-bench/` working files, and run folders that JP has not validated yet. Abstracts and labels are included.
