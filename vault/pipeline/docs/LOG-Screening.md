# LOG-Screening: what we learned about running the searches (2026-11-24 to 2026-12-02)

Sheet rules (year gate, seed label, dropdowns, blank rows, Option A metrics) and the ingest checklist are in `screening/README.md` (2026-12-02).

Written 2026-12-02 by Claude Sonnet 5.5 for the Human Expert (JP). It records search settings, dates of access, which sources and APIs caused problems, and lessons about automating the pipeline, for later reporting (PRISMA-S, TRIPOD-LLM) and for the weekly runs. Facts come from the Search log tab, the ABOUT tab (section E, Work log), and the session; items marked "not verified" were not checked against the source.

Files that go with this log: `search-strings-2026-12-02.md` (all strings as run), `arxiv-short-queries-v3-preview-2026-12-01.md` (PRESS table for the arXiv queries), `arxiv-support-message-draft-2026-12-02.md`.

## 1. Sources, settings and dates of access

| Source | How it was searched | Date of access | Date range | Notes |
|---|---|---|---|---|
| Elicit | Connector in a headless Claude Code session; 4 natural-language searches, 100 results each (`config/screening_queries.json`) | 2026-11-24 (first dataset), 2026-11-30 | from 2023-01-01 | Personal account; weekly job from 2026-12-08 (Tuesday 14:00) |
| Undermind | Connector; sample-abstract searches (2 pages of 50) and 4 followed deep searches | 2026-11-30 | from 2023-01-01 | Personal account |
| PubMed | Boolean v4 string, `[tiab]` plus MeSH, `english[la]` | 2026-11-30 | 2023-01-01 on (per config; Search log says 2020) | 5,117 hits |
| Europe PMC | Boolean v4, `TITLE_ABS`/`MESH` fields. First run had `LANG:"eng"`; re-run on 2026-12-01 without it | 2026-11-30 and 2026-12-01 | 2023-01-01 to the run day | The language filter removed every preprint (0 of 4,867 hits); re-run: 6,383 hits, 1,753 preprints |
| ACL Anthology | Local copy of `anthology+abstracts.bib.gz`, word matching | 2026-11-30 | 2023-01-01 on | 1,391 hits |
| OpenAlex | API, `title_and_abstract.search`, English | 2026-12-01 | 2023-01-01 on (per config; Search log says 2020) | 29,969 hits; key used |
| arXiv API | Long string, 21 categories: count only | 2026-12-01 | | 3,873 hits, never fetched; API then refused every request (HTTP 403) |
| arXiv, local snapshot | Version 4 queries (11) on the Kaggle snapshot Cornell-University/arxiv, file dated 2026-11-28 | 2026-12-02 | 2023-01-01 to 2026-12-02 | 6,054 unique matches; see Search log |
| Semantic Scholar | Batch API by DOI, only to fill missing abstracts | 2026-12-01 | | 180 of 2,329 records filled (7.7%) |
| MetaROR, evaluated works | Public WordPress interface of metaror.org (`/wp-json/wp/v2/article`, robots.txt allows all agents), then the page of each work (1 second apart); no search string | 2026-12-03 (82 works, all in the tab "Candidates MetaROR evaluated works 2026-12-03") | none (all evaluated works) | Weekly from 2026-12-08 through `metaror_weekly.py`: only works whose MetaROR wp_id is not yet known are read, embedded and rated |
| Zotero folder SysRev-LLMApp | Exports of libraries 1 and 3 (2026-11-25) | 2026-12-02 | added 2020-02-19 to 2026-10-23 | Own collection, not a search |

Not searched so far, although the first protocol draft listed them: Scopus, medRxiv (direct), Google Scholar.

Known inconsistency to fix before reporting: the Search log rows of 2026-11-30 and 2026-12-01 say "2020-01-01 to ..." while `config/boolean_searches.json` has `start_date` 2023-01-01 (JP, 2026-12-02: all searches from 2023). The eligibility text in the protocol still says 2020.

## 2. Sources and APIs that caused problems

| Source | What went wrong | What we did | Open |
|---|---|---|---|
| arXiv API (`export.arxiv.org`) | HTTP 403 with an empty body on every request from this computer, starting after about ten count queries on 2026-12-01 (3.2 s apart, one connection). Persisted from the usual network, two VPN exits and home wifi; a browser page on `arxiv.org` still loaded. Adding a contact address to the user agent did not help | Stopped retrying (arXiv's robots page says repeated requests after a 403 are treated as an attack); used the Kaggle metadata snapshot and local matching | Draft message to arXiv user support (`arxiv-support-message-draft-2026-12-02.md`) not sent; the weekly arXiv step needs the API or OAI-PMH, probably on the same host |
| arXiv bulk S3 | Full text only (PDF and LaTeX, about 9 TB), requester pays; no metadata | Not used | |
| Kaggle snapshot | Needs a signed-in Kaggle account, so I could not download it; JP downloaded it | `arxiv_local_search.py` runs the queries on the file | Snapshot is dated 2026-11-28; matching is our own, not arXiv's |
| Europe PMC | `LANG:"eng"` silently dropped all preprints (they have no language field); hit counts change from day to day | Removed the filter; re-run | Check the same trap in other databases (PubMed `english[la]`, OpenAlex `language:en`) |
| Semantic Scholar | HTTP 429 without a key (2 of 100 abstracts); with the key 7.7% of missing abstracts filled; first full run lost all results because it saved only at the end | Retry with backoff, save after every chunk | Low yield: mostly publisher-restricted records |
| Pangram | Bulk job refused with HTTP 402 (insufficient credits); credit balance and per-abstract price not confirmed | 5-abstract trial worked (pangram-4.1) | JP to check usage and top up |
| alphaXiv connector | Not connected in the session | None | Semantic search only, no Boolean syntax |
| Elicit and Undermind | Run through connectors in a headless Claude session on JP's personal accounts | Weekly job | Not shareable |
| PubMed, OpenAlex, ACL Anthology | Worked | | |

## 3. Lessons about automating the pipeline

1. **Count what you write.** Several writes looked fine and were not: formulas written into a filtered Google Sheet skip the hidden rows (PubMed maybe tab: 115 of 745 rows filled until the filter was removed); `COUNTIF(range,"?*")` fails on text over 255 characters, so use `SUMPRODUCT(--(LEN(range)>0))`; a chain of VLOOKUPs over five lookup tabs returned blanks. After each bulk write, count the filled cells with a temporary formula and compare with the expected number.
2. **Sorting breaks columns outside the sort range.** New columns were widened into the filter ranges so that a sort carries them with their rows (DB tabs: A:W and A:U; PubMed maybe: A:S).
3. **The weekly job's state.** The list of screened records that are not yet in a tab is now `waiting_for_tab` (was `unsent`); 36 groups left over from the database searches were cleared on 2026-12-02 so the weekly tab holds only new Elicit and Undermind records. The pipeline's list of seen records is the source of duplicates; run-by-run duplicates are logged in a Duplicates tab at the end of the workbook.
4. **Seed set.** Until 2026-12-02 the vault seed list was built from the PDF file names, so the embedding models saw titles only (no abstracts) and 28 seeds, because the supplement filter missed "Supp Mat - Wrightson et al 2025". The protocol says 27. Since 2026-12-02 (evening) the default seeds are the abstracts of the 27 seed PDFs (`config/seed_abstracts.json`, also in tab Seed papers column B); `LIVES_SEED_MODE=titles` gives the old behaviour. If a seed paper is added, add its abstract to that file.
5. **Two models are enough for ranking.** On the 28 seeds: both of two models voting similar returns 22, the 3-model majority 25, either of two 28 of 28. DNA-VL-STEER-2B roughly doubles the time and was run only where JP asked for a three-model majority.
6. **Title-only LLM screen.** Claude Haiku 5.5 needs thinking turned off for short JSON answers (`effort='none'` in `llm_batch.py`). On the first 88 labeled records, "relevance 2 or more" kept all 14 yes papers (specificity 0.61); rough, because of the few yes labels.
7. **Config drift.** The search start date in the config (2023) differed from the dates logged (2020) and from the protocol text; keep one source of truth and print the dates in every log row.
8. **Large files.** The arXiv snapshot (5.3 GB) and its zip (1.8 GB) sit in `pipeline/screening`; move them out of the project folder.
9. **Privacy and permissions.** A security plugin refuses any command that carries the user's email address. The address is set by the user as `ARXIV_CONTACT` in `~/.config/lives-ai-raters/.env`; scripts read it from the environment. Browser-style user agents were not used to get past the arXiv block.
10. **Models named in the record.** Every run records the exact model names (Claude Sonnet 5.5 for operating the tools, Claude Haiku 5.5 for title screening, EmbeddingGemma 2, harrier-oss-v1-0.6b and DNA-VL-STEER-2B for embeddings, pangram-4.1); see the ABOUT tab, section E.

11. **No text caps in embeddings (JP's rule, 2026-12-02).** Do not cut text characters or tokens without asking JP. The old code cut each text at 2,000 characters (13,204 of 38,328 records; 169 of 4,564 arXiv records) and the worker set `max_seq_length = 512`. Both caps are removed; the worker reads each model's limit from its config and stops with a message if a text is longer (longest arXiv text 626 tokens; limits 32,768 to 262,144). The older tabs were screened with the caps and have not been redone (daily reminder, TODO-JP.md section 0d).
12. **Seed text must resemble candidate text.** Four seed variants on the same 4,564 arXiv records gave include / maybe / exclude of 634 / 2,731 / 1,199 (seed titles), 17 / 118 / 4,429 (SRC page TL;DR + question + methods, 3,300 to 5,900 characters), 176 / 414 / 3,974 (TL;DR only) and 141 / 352 / 4,071 (seed abstracts, used in the tab). Seed leave-one-out by majority vote was 24, 25 and 25 of 27 for the last three. The very low counts with the long SRC pages probably come from thresholds set on long-to-long similarity (not verified).
13. **Memory stalls.** Embedding 4,554 texts in one call with the 2B model stalled for 1 h 43 min when swap was full (11 of 12 GB) and saved nothing; `screen_papers.py` now embeds in chunks of 200 and saves after each chunk. Close memory-heavy apps and keep the Mac awake and plugged in (Amphetamine) before an hour-long run.
14. **Haiku 5.5 on title plus full abstract** (arXiv, 4,564 records, batch API): 0 failures, 4.54 million input and 156,104 output tokens, USD 0.266 actual; relevance 3 = 131, 2 = 127, 1 = 657, 0 = 3,649. Prompt caching did not apply (system prompt about 370 tokens, below the 512-token minimum). Against the embedding decision, 45 of the 131 records Haiku rated 3 are exclude (unread). The embedding screen alone should not be used to hide records; the tab is sorted by Haiku relevance first.
15. **A formula range that is too short.** Analysis row 55 counted labels only to row 2000; the arXiv tab has 4,564 rows. Use a range that covers the longest tab (now row 5000).
16. **Gotchas with the shell tools.** `rapidfuzz` is missing from the embedding virtual environment, so scripts that import `daily_candidates` run with system `python3`; the embedding worker itself uses the virtual environment. Wait loops based on `pgrep -f` never end because they match their own command line; wait on a PID or a file.
17. **Sonnet 5.5 second read of the arXiv include and maybe records** (493 records plus the 27 seed abstracts, batch API, 4 minutes, USD 0.981 actual against an estimate of about 1.1): 0 failures; `thinking: disabled` is rejected by Sonnet 5.5, so `llm_batch.py` has `effort='between_tools'`. Sonnet did not see Haiku's answers. 24 of 27 seeds rated 3. Same relevance as Haiku on 308 of 493 (62%), within one step on 476 (97%). Accuracy against humans is unknown until JP labels a sample (columns W and X of the arXiv tab).
18. **Sonnet 5.5 against JP's Elicit labels** (111 labelled records, 84 from 2023 on: 61 yes, 23 no; batch API, about 2 minutes and USD 0.23 to 0.39 per run, higher than the estimate because Sonnet writes longer answers): relevance 3+ gives recall 0.80, specificity 0.57, precision 0.83, the same as the embedding majority vote; relevance 2+ gives recall 0.93, specificity 0.39, precision 0.80. Rewording, yes and no examples, and removing research proposals, ethics review materials and course reports from the prompt changed 1 to 3 records, within the noise of 23 no papers. The same 10 papers JP rated no (lower quality) stay false yes. JP's decision: relevance 2 or 3 with the final prompt (config/sonnet_screen_prompt_2026-12-03.txt) for all tabs.
19. **Sonnet 5.5 final prompt on the arXiv and preprint-server tabs** (493 and 277 include or maybe records, 770 answers, 0 failed, USD 1.48): relevance 2 or 3 for 109 and 85 records. The first result fetch failed with `httpx.ReadError: Bad file descriptor` after the laptop slept; the batches had finished, so `sonnet_new_prompt_fetch.py` rebuilt the job from the batch ids and fetched again. Save the job dict (`job.json`) at submit time. Writing 770 answers into the Google Sheet: upload a helper xlsx, open it, File > Save as Google Sheets, copy the sheet into the workbook, fill column formulas with `VLOOKUP` on Source id, convert to values with `PASTE_VALUES`, delete the helper sheet. The Drive upload by script needs a synthetic drop on the `v9czFf` element of the Drive page.
20. **MetaROR as a weekly step** (`scripts/metaror_weekly.py`, 2026-12-03). The weekly job lists the evaluated works of metaror.org, keeps the works whose wp_id (source id `MetaROR:<wp_id>`) is not in `state['metaror']['ids']`, reads their pages, embeds them with the three models, rates them with Haiku 5.5 and Sonnet 5.5 (final prompt; both batches, job ids written to `jobs.json` the moment they are submitted), and writes `metaror_rows_<stamp>.json` with columns A to AO. The Claude session appends those rows to the MetaROR tab (step 7b of the prompt); columns W and X are blank and existing rows are never edited. A new version of a work with the same title is a new record and column AO says yes. The DOI and title keys of every new record join the seen list. Running it twice on the same day finds no new work. First use on the real state seeds the 82 works already in the tab. Test of 2026-12-03 (temporary state folder): see the entry in `logs/Log.md`. Not done: the new rows get no decision colour or dropdown (an append writes values only), and the Elicit and Undermind weekly tab and the MetaROR tab stay separate tabs.

## 4. What to report for each search (PRISMA-S checklist)

Platform and interface, the string exactly as run (this folder, `search-strings-2026-12-02.md`), the date of the run, date limits, language and category limits, the number of hits, the number fetched, the number of duplicates removed and the rule, the number screened, and the models used. The Search log tab has most of these columns; the notes column of each row should say which filters were on (for example "no language filter" or "8 arXiv categories").

## 5. To do

*Update 2026-12-04: the screening step changed after this log was written. Perplexity Decider 1.3 decides (relevance 2 or 3 include, 1 maybe, 0 exclude, ERROR after one retry) with Sonnet 5.5 as a second opinion; the embedding vote and Haiku are retired, so the two Haiku items below are superseded. Details: `skills/Skill.md`, "Screening candidate papers".*

- Apply the arXiv process (abstract seeds, no caps, Haiku title-and-abstract screen) to the older tabs (TODO-JP.md section 0d; est. 6 to 9 hours of re-embedding, about USD 2.12 for Haiku on all 38,328 records).
- Label a sample of the arXiv tab (include, maybe and a few exclude rows, including records where Sonnet and Haiku disagree) to measure Haiku and Sonnet accuracy.
- Align the start date (2023 or 2020) across config, protocol, Search log and ABOUT.
- Send or drop the arXiv support message; decide how the weekly arXiv step runs (API, OAI-PMH or a refreshed snapshot).
- Decide on Scopus, medRxiv and Google Scholar (run or remove from the protocol).
- Librarian PRESS review of the arXiv strings.
- Move the arXiv snapshot out of the project folder.

## 2026-12-04: tabs merged by source
- Candidate tabs are now one per source, "Candidates by source: <source>" (Elicit and Undermind, PubMed, Europe PMC, arXiv, preprint servers, MetaROR, Zotero, databases 2023+). Duplicates are rows of the same tab with Decision "duplicate"; the far-right columns are "Decision before duplicate" and "Merged from tab". Colors come from conditional formatting on Decision (include D9EAD3, maybe EFEFEF, exclude F4CCCC, duplicate 434343 with white text).
- The weekly job (daily_candidates.py package, prompts/daily-candidates-v1.md) adds new rows at the bottom of the tab of their source: sheets t1, t2, ... of one temporary xlsx are copied into the workbook and pasted below the last row (values, formats, dropdowns); the temporary sheets are deleted. Column layouts per tab: config/candidates-by-source-heads.json.
- `package` no longer fails when there are 0 new rows (it raised ValueError for the range W2:W1 in the seed-marking step); it prints an empty `appends` list.
- The dropdown of Decision and of the JP column was missing on rows appended by the weekly job; the prompt now copies it from row 2 (PASTE_DATA_VALIDATION).
- route_tab.py writes the merged layout (one sheet, duplicates inside, conditional formatting); metaror_weekly.py appends to "Candidates by source: MetaROR" (columns A to AQ).

## 2026-12-04: PIRD columns in the weekly update (pull request branch pird-weekly-2026-12-04)
- New Elicit and Undermind rows with Decision include get four columns at the right end of "Candidates by source: Elicit and Undermind" (AM to AP): P: Population, I: Index test (task type first), R: Reference test, D: Diagnosis of interest. Other rows leave them blank. The tab layout is now 42 columns (config/candidates-by-source-heads.json).
- elicit_pird.py now has the function pird(list of (id, title, abstract)) that returns {id: {P, I, R, D}} (Sonnet 5.5, batch API only, job file saved at submit, one retry batch for failures, first JSON object of the answer is parsed). `daily_candidates.py pird` runs it for the waiting rows; `package` prints pird_pending and packages nothing until it is done; daily_candidates_run.sh runs `pird` before each session attempt and logs counts, cost, start and end.
- Tested with synthetic rows (2 include rows, real batch: 92 seconds, USD 0.0022) and with 0 rows. The live sheet was not written.
- Not done: the old rows of the tab "Candidates Elicit 2026-11-24 (ranked)" (PIRD in U:X) still need to be carried into AM:AP of the merged tab.
