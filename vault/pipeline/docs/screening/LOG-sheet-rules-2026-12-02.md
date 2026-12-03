# LOG: sheet rules set 2026-11-30 to 2026-12-02 (JP, Claude Sonnet 5.5)

Tab: Candidates Elicit 2026-11-24 (ranked), 140 data rows (rows 2 to 141), screening workbook 1-HYOPTTPEb67lKQMMCco2hplE_DNNLs4_XGpRq1JChs.

## What happened, in order
1. AI-writing tells scored in column R abstracts (written to columns S and T of the tab). 8 tell types, each counted once per abstract; categories None (0), Low (1-2), Medium (3-4), High (5+). These are pattern counts, not authorship evidence: a 2020 abstract scored Medium. Rubric: `prompts/ai-tells-v1.md`.
2. Remove duplicates in Google Sheets reported 469 removed, 530 remain. Cause: blank rows. New tabs keep a 1000-row grid, so 469 blank rows below 530 filled rows were identical. No real duplicate rows were found among the 529 filled rows. Rule: delete the blank rows (weekly prompt step 8, c2).
3. Agreement between the three-model ensemble and JP's yes/no ratings. Records with Year before 2023 were removed first (30 of 140: 29 rated no, 1 rated yes, rank 27). Four rows without a Year (ranks 63, 80, 127, 137) are kept. Option A (JP chose it): include counts as yes, maybe and exclude count as no.
4. Seed papers: 5 of 27 seeds appear in this tab (ranks 1, 2, 3, 4, 6). They were set to "Not Applicable - seed paper" in Decision and JP columns, with a dropdown and an amber fill.
5. Analysis tab section G (rows 64 to 95): live-formula counts and metrics with the year gate; the same table as table C. Result on the 105 labeled rows kept (75 yes, 30 no): see the sheet; Majority (2 of 3) is the headline row.

## Code that now applies the rules at ingest
- `scripts/screen_rules.py`: year_ok, seed_titles, seed_matches, finish_tab (seed rows, dropdowns, fill), requests (Sheets API form), build_section_g, `check` and `section-g` commands.
- `scripts/candidate_tab_ranked.py` and `scripts/daily_candidates.py package` call finish_tab; both print `seed_rows` and `before_2023`.
- `prompts/daily-candidates-v1.md` step 7 (check output) and step 8 c2 (blank-row trim); `scripts/daily_candidates_run.sh` allows `screen_rules.py`.
- `scripts/ai_tells_screen.py` (optional).
- Tests: `scripts/tests/test_screen_rules.py` (22 checks, includes a cell-for-cell comparison of section G with the block JP validated in the sheet, `tests/golden_g_block_2026-12-02.json`) and `scripts/tests/test_ai_tells_screen.py` (30 checks). Both pass offline.

## Open items
- The Update log shows 533 rows for the Elicit/Undermind tab; the tab has 529 filled rows (4 unexplained).
- Search log new-record counts differ from the per-source counts in the tab.
- Seed papers tab has 28 rows, the set is 27, and Seed leave-one-out has 29 rows.
- Analysis section D still shows table C values (F1 0.80, macro 0.73, micro 0.748); section G is separate. Decide which one is the headline.
- Not tested: the weekly job end to end with the new steps (next run 2026-12-08 14:00), whether openpyxl dropdowns and fills survive the Drive conversion and copy_sheet step, and `ai_tells_screen.py` against the API.

## Lessons and loose ends added 2026-12-03
- Count rows from the key column, not from memory: the first AI-tells pass assumed 139 data rows in the Elicit tab (the tab has 140, rows 2 to 141), so row 141 was scored late. `screen_rules.py check` prints `data_rows`; use it before any range is written.
- Report the count the sheet shows: JP said 79 yes; the sheet had 81 (73 include, 6 maybe, 2 exclude among the yes-rated rows at that time). Read the column again before quoting a number.
- Section G ranges are fixed to the last data row (141 for this tab). When rows are added, regenerate with `section-g` instead of editing formulas by hand.
- The seed match uses file names of the 27 seed PDFs, which are cut at about 100 characters; a title shorter than 40 normalized characters would need an exact match.
- The AI-tells scores in columns S and T of the Elicit tab came from four subagents and one shared rubric before `ai_tells_screen.py` existed; the script has not been compared with those scores.
- A request on 2026-12-02 to "update Analysis tab with this newest analysis" stayed unanswered (the clarifying question was interrupted); section G was already written, section D was not changed.
- Scratch files from this work (key tables that matched seeds by title, per-shard AI-tells outputs) were in a temporary folder and are not kept; the golden block is kept in `scripts/tests/golden_g_block_2026-12-02.json`.

## Analysis tab fixes, 2026-12-03 (JP asked; done in the live sheet)
- Section A (rows 6 to 9): the seed count was 28 because the Seed leave-one-out tab has a row "Supp Mat - Wrightson et al 2025" (a supplement, not a seed). B6:B9 now subtract rows that start with "Supp Mat" and C6:C9 skip them: 27 seeds; given back 25 (EmbeddingGemma 2), 24 (harrier), 24 (DNA-VL-STEER-2B), 25 (Majority); sensitivity 0.93, 0.89, 0.89, 0.93. The raw row stays in the tab.
- Section D (B29:B31): the formulas pointed at row 23 (DNA-VL-STEER-2B) while the title says majority rule. They now read row 24 (Majority): F1 0.795, macro-F1 0.721, micro-F1 0.74.
- Section E (B43:I44, Majority and Lenient totals): the sums were SUM(B48:B300) and also added the numbers of sections F and G below the per-tab rows, which gave 1100.5 true positives and the like; the decimal format (0.0) only showed it. The sums now end at row 56 (B48:B56) and the format is 0: Majority 14, 1, 74, 0 (89 labeled), Lenient 15, 0, 74, 0.
- Weekly prompt step 8e used to count the non-empty cells of A48:A300 to find the next row, which would have written the new row into section G. It now finds the "F. Haiku" row, inserts one row just above it (the sums grow with the insert; tested by inserting and deleting a row on 2026-12-03) and writes the row with update_formulas. `daily_candidates_run.sh` allows update_formulas. Not run end to end yet.
- The Analysis tab title was a single space and is renamed Analysis (2026-12-03).
