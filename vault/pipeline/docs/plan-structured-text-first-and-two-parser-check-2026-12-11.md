| AI disclosure | |
|---|---|
| Model | Claude Opus 5.5 (`claude-opus-5-5`); no finer version string is exposed |
| Interface | Claude Code (CLI), local session on JP's Mac |
| Date | 2026-12-11 |
| What I read or did | Read `docs/workflow-extraction-ratings-verification-2026-12-05.md`, the docstrings of `find_pdfs.py`, `fetch_pdfs.py`, `fetch_pdfs_more.py`, `pdf_pages.py`, `src_pirdot.py`; counted the flags in the 59 `runs/2026-*/*/picost.json` files. No model was called and no pipeline stage was run to write this plan. |
| How the output is used | A plan for JP to approve, change or reject. Nothing in it is built yet. |
| Limits | A fresh-context subagent checked this plan against the code on 2026-12-11; its corrections (paper count, stage of one flag, function and file names, existing table and screenshot checks) are applied. Time and cost figures are estimates, not measurements. The share of papers that have XML or HTML is unknown until step 1.1 measures it. I did not check whether the 118 `number_not_in_pdf_text` flags are parsing errors or extraction errors; the examples below only suggest it. |
| Change 2026-12-12 | Claude Opus 5.5 (Claude Code) added the section "Status on 2026-12-12" below, on JP's approval of 2026-12-12 ("use Gemini 4 Neon through the Batch API as the reader for tables and figures in the stage 9 number check, replacing Liquid there; then redo the number checks for last week's Stage II pass; then update the docs"). The rest of the plan is unchanged. |
| User prompt | "yes, write the plan for 1 and 4! remind me of 2-3 and 5-9 after that and we'll expand if needed. Rank the 2-3 and 5-9 by their value and feasibility." |

# Plan: structured text first (idea 1) and a two-parser number check (idea 4)

**Outcome sought.** Fewer false flags in stage 2 (spans) and fewer table and symbol repairs, by checking quotes and numbers against the authors' own text (JATS XML or arXiv HTML) where it exists, and against two PDF parsers where it does not. Extraction itself (stage 1, Gemini 4 Neon reading the whole PDF) does not change in the first phase.

**Why these two.** Stage 2 (`stage_spans` in `lives_run.py`) checks every quote and number against the PyMuPDF text layer. The 59 run folders of November and December (41 distinct papers; 8 papers, Bougie and Sarol among them, were run more than once, so counts below include repeats) carry 118 `number_not_in_pdf_text` and 50 `span_not_found` flags from stage 2, plus 509 `multi_page` and 221 `number_not_in_numbers_list`; 62 `quote_differs_from_print` come from stage 3 (quote check), not stage 2. `number_not_in_pdf_text` tests each numbers-list value against the whole PDF's text, so the statements below are context for the flag, not the tested string. Examples from 2026-11-25_batch01:
- Bougie et al. 2024 (arXiv): "GAR ranked first with a Bradley-Terry score of 0.684 (win rates of 0.56 vs Human and 0.62 to 0.80 …)", flagged although the paper is born-digital; table cells and number ranges are where PyMuPDF text and the extractor's wording part ways.
- Sarol et al. 2024: "few-shot GPT-4 … micro-F1 (0.65), ACCURATE F1 (0.80 …)", flagged the same way.
Some flags are real extraction errors and must stay; the point of the plan is to tell the two kinds apart, so JP reads only the real ones.

**What already exists (so the plan does not rebuild it).** PyMuPDF 2.2 with pymupdf-layout found all 463 verified table values in the 2026-11-27 test (`requirements.txt` line 3); `pdf_pages.py` has `find_quote`, `crop_quote`, `table_cells` and `table_numbers`; stage 9 `numbers_on_pages` already sends numbers missing from the cited pages' text to Liquid for a screenshot lookup and the rest to JP (`RUN/numbers_check.json`). So parsing tables is not the known weak point; the open question is which flags survive those existing checks, and why.

## Status on 2026-12-12

- **A1 to A4 done** (2026-12-11): transformed copies fetched and normalized (`transformed_copy.py`, `runs/_transformed_copy/`); stage 2 counts a quote or number as found when only the copy has it (flag `found_in_transformed_copy_only`). A5 not started (JP decides).
- **B0 done** (2026-12-11): `flag_outcomes.py`, `provenance/flag-outcomes.json`; results in `docs/number-checks-and-plan-a1-b0-results-2026-12-11.md`.
- **B1 and B2 replaced** by the table cell check (2026-12-11 and 12): stage 2 looks each table number up in its named cell (`table_cells_check.py`: PyMuPDF ruled cells, word positions, then the transformed copy's table with the same label). New flags: number_not_in_named_cell, table_cell_not_located (2026-12-12), figure_value. pdfplumber and docling were not added.
- **B3 replaced** by the Neon reader (2026-12-12, JP's approval): numbers that the cell check does not confirm, and figure values, are read in stage 9 by Gemini 4 Neon through the Batch API (one read per table or figure, transcription into rows and columns, strict lookup by code; `numbers_on_pages.py`, `config/pipeline.json` `numbers_check`). Liquid stays available behind `numbers_check.image_reader`. Redo on the 39 papers with PDFs: run folder `runs/2026-12-12_numbers-redo/` (results and comparison in `comparison.json` and `numbers_for_jp.tsv` there). Result on 2026-12-12: of 2,363 table and figure numbers that stage 2 could not confirm in their named cell, Neon confirmed 1,817 (tables 1,671 of 2,164, figures 146 of 199) and 546 go to JP; Liquid on the same numbers (2026-12-11) saw 1,005. Of the 64 numbers that last week's stage 9 verification failed or split, Neon confirmed 59. Neon cost $4.78 (two rounds, Batch API). 486 of the 546 numbers for JP are new: last week they passed because the number was somewhere in the page text, and the cell check now asks whether it is in the named cell.
- **B4 done** (2026-12-12): `run_to_gsheet.py` builds a tab "Numbers for JP (EVD)" from `numbers_check.json` (image-checked numbers not confirmed, statement numbers Liquid did not see), with the crop link (`--link-images`, `--link-map`) and JP's dropdown "JP: number correct?" and "JP: note". Tested by a local xlsx build only; not uploaded.
- **Numbers redo 2 done** (2026-12-12, JP's approval; run folder `runs/2026-12-12_numbers-redo2/`, `comparison.json` and `numbers_for_jp.tsv` there; redo 1 untouched). Three changes: (1) stage 2 sends numbers tied to a caption, header, footnote, total, 'all rows' or 'not reported' label, or to no row and no column, to the statement check instead of the cell and image checks (`table_cells_check.non_cell_label`); (2) the recheck (prompt recheck-v4) gets each finding's statement and numbers list as well as its metrics; (3) the sheet tab above. Results: numbers for JP 695 to 463 (image check 546 to 314; statement check 149 to 149, 5 of them now numbers that are not table cells); findings for JP 297 to 159. 313 numbers went to the statement check; 306 were in the text of the cited pages, Liquid saw 2 and did not see 5 (Kataoka 2025 EVD F5, F14, F15: 12; Xi 2025 EVD F13: 361). Recheck: 115 findings (the newly flagged ones and the 36 with metrics 'Not reported' in redo 1); 'not found' answers 22 to 0 on the same 115 findings (Shereefdeen 2025 EVD F24 and Woelfle 2024 EVD F1 now found); disagreements 10 (redo 1: 32 on 134 findings). Cost $1.05 (recheck, Batch API; 0 cached tokens reported) plus $0.0002 Liquid; all 132 Neon reads were reused from redo 1 because their crops were byte for byte the same, so Neon cost $0.
- **Recheck rerun with full lists (redo 3)** (2026-12-12, JP's approval, cap $2; run folder `runs/2026-12-12_numbers-redo3/`). Redo 2's recheck lines had cut each numbers list at 1,200 characters and each statement at 400 (47 of 115 findings sent with a cut list, e.g. Javaji 2025 EVD F7, 11 of 19 numbers); the cut is removed in `lives_run.recheck_line`. Same 115 findings, GPT-6.2 Sol, Batch API, 21:29 to 21:42 UTC, $1.03, 0 cached tokens (prompt is under OpenAI's 1,024-token cache minimum). Disagreements 10 to 4 (Javaji 2025 EVD F8 and F9, Xi 2025 EVD F12, Zhang 2026 EVD F12); 'not found' stays 0. Results for JP: tab 'Recheck (EVD findings)' of the sheet 'LIVES - Pipeline review - 2026-12-12 - EVD numbers Neon did not confirm (546)'.
- **Proposed next, not built:** tie text-confirmed numbers to their quote span (plus one line) and to their measure or model label in the same sentence or row; replace Liquid with Neon (batch) for the remaining screenshot checks; a 30-number Sol sample to measure how often a confirmed number has the wrong meaning.

## Part A. Structured text first (idea 1)

| Step | What | Files | Done when |
|---|---|---|---|
| A1 | **Measure coverage.** For the JP include list and the 121 seed papers, look up which papers have: arXiv HTML (ar5iv or arxiv.org/html), Europe PMC or PMC JATS XML, bioRxiv/medRxiv JATS, publisher HTML through the Crossref `link` field. Free APIs only. | new `scripts/fulltext_sources.py` (report mode) | a table: papers by source, with 3 examples each; if under about 30% have structured text, Part A stops here and only Part B goes ahead |
| A2 | **Fetch and store** the structured text next to the PDF: `<paper>/fulltext.xml` or `fulltext.html`, plus `fulltext.json` (source URL, date, licence, version). Same DOI cache and "no pirate sources" rule as `find_pdfs.py`. | `fulltext_sources.py fetch` | the files exist for the A1 papers; rerun skips papers already fetched |
| A3 | **Normalize** XML and HTML to one plain form: paragraphs with section names, and tables as rows and cells with their caption and label. Keep a map from each paragraph to its PDF page by matching its first and last sentences with `pdf_pages.find_quote`. | `fulltext_normalize.py` | for 5 test papers, every table in the PDF has a table in the normalized file with the same number of rows |
| A4 | **Use it in stage 2.** A quote or number is "found" if it is in the PDF text layer **or** in the structured text (then the page comes from the A3 map). New flag value `found_in_transformed_copy_only` so JP can see when the PDF text layer alone would have failed. | `lives_run.py` (`stage_spans`), `pdf_pages.py` | rerun stage 2 offline on the 41 old papers (no model call): count flags before and after, with 3 examples of each flag that disappeared |
| A5 | **Later, optional:** give the extractor (stage 1) the structured text as a second input alongside the PDF. Only after A4 shows the text is reliable, and only as an A/B test on one batch, because it changes extraction cost and output. | `prompts/pirdot-v1.md`, `lives_run.py` | JP decides from the A4 numbers |

## Part B. Two-parser number check (idea 4), only if B0 shows a gap

| Step | What | Files | Done when |
|---|---|---|---|
| B0 | **Measure first, no new code paths.** For every `number_not_in_pdf_text` and `span_not_found` flag in the 41 papers, record what the existing chain did with it: found by `table_numbers`, resolved by Liquid in `numbers_check.json`, confirmed or rejected by the stage 9 judge, or left for JP. | read-only report script | a table of outcomes with 2 to 4 examples each; Part B goes ahead only if a real share of flags reaches JP that a second text parser could have settled |

If B0 shows such a gap:

| Step | What | Files | Done when |
|---|---|---|---|
| B1 | **Second parser.** Add pdfplumber (light, pure Python) as parser two, for the flag types B0 picks out; docling only if pdfplumber fails on them (docling is large and slow on CPU). Neither is installed in the pipeline's Python now. | `requirements.txt`, new `scripts/parse_compare.py` | both parsers run on the 41 PDFs; time per paper recorded |
| B2 | **Compare per page.** For each number the extractor cites, look for it in PyMuPDF text and `pdf_pages.table_numbers`, pdfplumber text and pdfplumber table cells (with unicode minus, en dash ranges, thin spaces and ligatures normalized the same way). Outcomes: both find it (accept), one finds it (parser disagreement), neither finds it (keep the flag). | `parse_compare.py` | a table of the three outcomes for all 118 + 50 flagged items, with examples |
| B3 | **Feed disagreements into the existing screenshot check.** Numbers that only one parser finds go to stage 9 `numbers_on_pages` (Liquid on the screenshot) with the parser result attached, instead of a new vision call; nothing new is added to the model chain. | `parse_compare.py`, `lives_run.py` | no new model calls; fewer numbers reach JP on the 41 papers |
| B4 | **Report.** Each flag carries which parser saw the number and the crop link, so JP's review tab shows the evidence, not just the flag name. | `run_to_gsheet.py` | the review tab of one new batch shows the parser columns, with header notes |

## Order, time and checks

1. A1 first (half a day, free): it decides whether Part A is worth building.
2. B0 next (half a day, free); B1 and B2 only if B0 shows a gap (one to two days, free, no model call).
3. A2 to A4 (two to three days) if A1 found enough structured text.
4. B3 and B4 (one day, no new model calls).
5. A5 only on JP's decision.

Success is measured on the 41 old papers, offline: fewer `number_not_in_pdf_text` and `span_not_found` flags **without** losing any flag that JP or the verification stage confirmed as a real extraction error. A fresh-context subagent checks the before-and-after counts and examples against this plan before anything is called done. Batch mode and the per-batch cost cap (USD 24, `config/pipeline.json` `cap_usd`) apply to A5.

## Not in this plan

Ideas 2, 3 and 5 to 9 (see the chat of 2026-12-11), the screening stage, and SRC or node page writing.
