---
type: spec
title: Review sheets for runs and quality signals
status: built for the run review sheet (all tabs below except the benchmark and JP-label tabs of section 3); the benchmark scoring is specified
written: 2026-11-25
updated: 2026-12-04
---

# Review sheets (JP, 2026-11-25)

Goal: a human can follow every step of a run, see each model's work, and add ground-truth labels later, so accuracy and cost per model can be scored. Sheets are Google Sheets made from workbooks the scripts build. Yellow-headed columns are the human's.

## 1. Run review sheet (built: `pipeline/scripts/run_to_gsheet.py RUN_ID`; every tab below is produced from the run folder; tab names are the names in the code, checked 2026-12-04)
| Tab | Content | JP columns |
|---|---|---|
| ABOUT | the run, the steps in order, how to review, the flags | none |
| Papers | one row per paper: status, pages, findings per tier, flagged, disagreements, cost | none |
| Findings (EVD candidates) | one row per extracted finding: tier and why, supports, statement, the PIRD-OT slots (Population, Index test, Reference test, Diagnosis of interest, Timeframe, one value each) and a repeated group of columns per metric (outcome, measure, value, unit, page; JP, 2026-12-04, Outcome back later that day; `run_to_gsheet.py` line 178 still has the PICOST columns Population, Intervention, Comparator, Outcome, Study design, Timeframe until the PIRD-OT switch is built), numbers with locators, confidence, flags, recheck result, adjudication verdict (Sonnet 5.5; Opus 5.5 before 2026-11-27) | tier right?, correct tier, statement and numbers right?, missed finding, notes |
| Quote checks (EVD spans) | one row per quoted span: found in the PDF text, pages, word boxes | quote correct?, notes |
| Rechecks (EVD findings) | Neon numbers against Sol numbers and the adjudicator's verdict (Sonnet 5.5; Opus 5.5 before 2026-11-27) | who is right?, notes |
| Calls and cost | every model call: step, model, effort, tokens, cost | none |

### Added tabs (built 2026-11-25; renamed as in the code)
| Tab | Content | JP columns |
|---|---|---|
| Decision-model checks (EVD) | per finding: mean probability for relevancy, fidelity, numbers-in-source and table-cell match, the score (lowest mean), the spread between the three models, why Sol looked, Sol's vision verdict and reason, Opus on disputes, result | is the finding right?, notes |
| Drafts (EVD, QUE, CLM, CVT) | per node (EVD, QUE, CLM, CVT): the three columns Question tier, On LIVES and Content check (JP) (2026-11-30: the last is JP's decision at the content verification stop; a question's own tier, or the best tier among the questions the node connects to, and whether the node is shown on LIVES under the primary-only rule, with the reason when it is not); winner and how it was decided (for runs before 2026-11-27: Sol and Sonnet agree, or Neon tie-break; since then Sol drafts alone, with no debate), text, characters, writing-rules check, node-detail check and suggested fix, decision-model score, status, the three first drafts | best text or your own, fidelity, style, notes |
| Links (review) | per link of a kept node (2026-11-30): run, paper, from and to node with their text, the one-line reason, the doubt Sonnet 5.5 flagged, and the yellow JP columns (decision keep / remove / change, new target id, corrected reason, note); flagged links first; applied with link_review.py | JP: link decision, JP: new target id, JP: corrected reason, JP: note |
| Quality signals (raw ratings) | one row per paper, signal and rater: rating, verbatim quote, locator, quote found in the PDF; Neon and Opus 5.5 rate (both Medium, JP 2026-11-28); Sol (Medium) adjudicates only where they disagreed | none |
| Metrics | time, cost, accuracy according to the checkers, per stage and overall (a plain list, no labels) | none |
| Question groups (QUE) | unified, nested questions proposed from the papers' own questions (`consolidate_questions.py`) | group right, better wording |
| Quality signals (votes) | per paper and signal: votes, majority, agreement, quotes not found | correct rating, notes |

### Other tabs built by `run_to_gsheet.py` (checked 2026-12-04; each was missing from this spec)
| Tab | Content |
|---|---|
| Low decision-model scores (EVD) | EVD findings whose decision-model score is below the threshold (these go to the rework and fix steps) |
| Writing-rules fails (all nodes) | nodes that fail the writing-rules check |
| Verification (all nodes) | one row per verification item and the model that judged it |
| Verification summary | counts of the verification results |
| Verification by node type | the same counts for EVD, QUE, CLM and CVT |
| Quality signals run summary | per run: signals rated, agreement, rows sent to Sol |
| Numbers check (EVD findings) | every number in a finding statement against its entry in `numbers` and the PDF page |
| Revisions to note (sampled) and Revision kinds (sampled) | a sample of the edits made after the first draft and their kinds |
| Time per stage | start and end time and duration of each stage |

(The one-line contents above are inferred from the tab names, not read from the code; UNVERIFIED. Only the names were checked.)

## 2. Screening workbook tabs (added 2026-12-04; not built by `run_to_gsheet.py`)
Tabs described in `docs/LOG-Screening.md`: "Candidates by source: <source>" (Elicit and Undermind, PubMed, Europe PMC, arXiv, preprint servers, MetaROR, NBER (added 2026-12-04, weekly from 2026-12-08), Zotero, databases 2023+, Citation chasing); every candidate tab has the column `Perplexity Decider 1.3 relevance (0-3)` (from 2026-12-04 the Decision came from it: 2 or 3 include, 1 maybe, 0 exclude, ERROR after one retry, with Sonnet 5.5 columns as the second opinion; since 2026-12-21 the Decision comes from the column "Sonnet 5.6 relevance (0-3)" and the "Opus 5.6" columns are the second opinion, see `Skill.md`, "Screening candidate papers: current process"); Decision values include, maybe, exclude, ERROR and duplicate, with the far-right columns "Decision before duplicate" and "Merged from tab"; column layouts in `config/candidates-by-source-heads.json`. Other tabs: Search log, Update log, Analysis (sections A to G), Seed papers, Precision sample, Duplicates. The rules for the screening sheet are in `screening/README.md`.

## 3. Quality Signals benchmark sheet (specified; raw and vote tabs exist per run, the cross-paper benchmark is to build)
| Tab | Content |
|---|---|
| Raw ratings | the raw tab above, stacked over all runs. Raters: Neon and Opus 5.5 (both Medium), with Sol (Medium) only for disagreements |
| Aggregate | the vote tab stacked over all runs |
| Benchmark | per model and for the majority: accuracy against JP's labels, Cohen's kappa, false-positive and false-negative rate, cost per correct rating, time; updated as soon as JP fills the label column |
| JP labels | JP's ground-truth rating per paper and signal, with a note |
| Costs | cost per model and per paper |

## 4. Rules for all review sheets
- **Header notes are mandatory and automatic (JP, 2026-12-05).** Every column header carries a cell comment with a plain-language description of the variable and its values (units, allowed values, what a blank means, who fills it). `sheet_style.polish` adds them from `pipeline/config/column_notes.json` (or `polish(..., notes={header: text})`), prints `NO HEADER NOTE: <sheet> / <header>` to stderr and records the header in `sheet_style.MISSING_NOTES` when a description is missing; `selftest.py` fails then. Add the entry to `column_notes.json` whenever a sheet or column is added.
- Data comes from the run folder (`pipeline/runs/<run>/`), never typed by hand; the sheet is rebuilt, not edited, except in JP's columns.
- Local file paths stay out of the public repository. Abstracts and labels may be in the repository; PDFs never (JP's standing rule, 2026-12-04; for example the whole-library screening table `pipeline/screening/2026-11-25_Zotero-all-libraries/data/papers_categories-and-model-votes.tsv` is in the repository with its abstracts). Sheets are private Google Sheets.
- Every row has a stable id (paper, node, finding, rater) so JP's labels can be merged into a rebuilt sheet.


## Where the sheets live and how they look (JP, 2026-11-26)

**Drive folder** (private; shared only with JP's collaborator): `SysRev LLMApp (LIVES)`, reorganized 2026-12-04 into `01 - Search and Screening`, `02 - Extraction review sheets`, `03 - Appraisal ratings`, `04 - AI-assisted Appraisal benchmarking`, `05 - Screenshots by run` (full-size screenshots in `05 - Screenshots by run/<run>/<paper>/<kind>/`) and `Z - Archive`. Name new files in hyphenated snake case, general to specific (JP, 2026-12-03), for example `lives-extraction-review-2026-11-27-batch02-woelfle-sarol-bougie-tyser`.

**File names** follow the one rule above (hyphenated snake case, general to specific, JP, 2026-12-03). The older pattern `LIVES - <Area> - <YYYY-MM-DD> - <what it is>` is retired; the areas it used (Screening, Pipeline review with the batch id, Quality signals, AI rater, Vault review, Archive) still work as the first words of a snake-case name.

**Look** (`pipeline/scripts/sheet_style.py`, used by every sheet builder; Butterick's Practical Typography for the text and Stephen Few's Show Me the Numbers, chapter 8, for the table):
1. Spectral 11 bold for column names and headings, Google Sans 11 for the data (JP, 2026-11-26; default text size is 11); never a default font; no italics, underlines or capitals for emphasis.
2. No gridlines. One dark rule under the header. Fills are limited to a faint grey zebra stripe, the yellow JP input columns and the light green screening rows.
3. Numbers and brief words or phrases (up to 22 characters) are centered. Longer text is left aligned and wraps with a small indent. Each header is aligned like its data.
4. Every column is sized to its data; wrapped text stops at a comfortable line length (about 45 to 75 characters).
5. One number format per column (same decimals, dollars with a sign).
6. ABOUT tabs: bold key column and one text column about 85 characters wide; steps are listed one per row.
A new builder calls `polish(ws, jp_from=..., image_cols=...)` after the rows are in; an existing Google Sheet can be styled in place with `sheets_requests`, which leaves labels alone.

**Macros for any Google Sheet:** `pipeline/apps-script/LivesStyle.gs` applies the same look inside Google Sheets (Extensions > Apps Script, paste, save, reload; a LIVES style menu appears, and Extensions > Macros > Import macro makes them macros). Functions: `applyLivesStyle` (everything on the active sheet), `applyLivesStyleAllSheets`, `styleFontsAndHeader`, `alignByContent`, `fitColumnWidths`, `fitRowHeights`, `addZebraStripes`, `markJpColumns`. Not yet run inside Google Sheets (written without a way to execute it), so test it on a copy first.

**Screenshots are linked, not embedded (JP, 2026-11-27).** Upload the full-size screenshots to nested folders in the Drive folder `SysRev LLMApp (LIVES)` (one subfolder per run, paper and kind) and link each cell to its file ('open screenshot'). Do not embed, auto-shrink or compress them; the 6.5 MB step-down in `run_to_gsheet.py` applies only to the old embed mode. Build with `--link-images DIR --link-map JSON`, upload DIR, then replace the placeholder URL with each file's Drive URL.

**Quote screenshots:** highlight only, no outline box (JP, 2026-11-26). Open mismatch (found 2026-12-04): `run_to_gsheet.py` still labels the raw-ratings image column "Quote highlighted and boxed in the PDF (image)"; either the header or the rule is wrong, and I have not checked which one the pictures follow. Crops are cut to the quote's column. In the quality-signal tab the quote comes from the PDF itself (anchors), and its screenshot is column I of "Quality signals (raw ratings)".

**Header notes (JP, 2026-11-26).** Every column header of every table tab carries a hover note that explains the column in plain sentences for a reader outside the project. The notes are written in `pipeline/scripts/column_notes.py` (one place; `note_for(tab, header)`); `run_to_gsheet.py` writes them as cell comments (they appear as notes in Google Sheets) and `apply_notes_requests()` builds the Sheets API requests that add them to an existing sheet without regenerating it. A new column needs a note there.

## Update 2026-11-27 (lean model plan, local aim, tables, verification)

Drive layout (reorganized 2026-12-04): see the Drive folder paragraph above. Decision models (JP, 2026-11-27, `config/models.json` `decision_models`): Perplexity, Liquid and Baseten bison-1, three voting models; `qs_export.VERIFIERS` lists bison-1 with the others, so it is no longer a shadow score outside the vote. (The 2026-11-27 sentence that called it a shadow score is superseded.) Regenerated sheets lose the LIVES style menu; paste `apps-script/LivesStyle.gs` into the new sheet.
