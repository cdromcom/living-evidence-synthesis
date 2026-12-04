# Ingest checklist for a candidate tab (2026-12-02)

The code applies these rules; this list says what to look at when a new tab appears. The rules are in `scripts/screen_rules.py`.

1. Year gate. Records with a Year before 2023 stay in the tab but are left out of Analysis section G. A blank Year is kept. Check: `screen_rules.py check FILE.xlsx` prints `year_before_2023` with 3 example titles.
2. Seed papers. A record whose title starts like one of the 27 seed papers gets "Not Applicable - seed paper" in Decision and in JP: relevant?, plus an amber row fill. Check: `seed_rows` in the output of `candidate_tab_ranked.py` and of `daily_candidates.py package` (sheet row and title). Seed titles come from the PDF names in `config/seed_abstracts.json` with the "Author - Year - " prefix removed. On the Elicit tab of 2026-11-24 this finds rows 2, 3, 4, 5 and 7 (ranks 1, 2, 3, 4, 6), the same five JP marked by hand.
3. Dropdowns. Decision: include, maybe, exclude, Not Applicable - seed paper. JP: relevant?: yes, no, Not Applicable - seed paper.
4. Blank rows. The tab must have only its data rows. Google Sheets "Remove duplicates" treats identical blank rows as duplicates (469 "duplicates" on 2026-12-02 were blank rows of a 1000-row grid). The weekly prompt (step 8, c2) deletes rows below the data after the copy. `check` prints `blank_rows`; it must be 0.
5. Option A metrics. Agreement with JP uses only JP = yes and JP = no. include counts as yes; maybe and exclude count as no. Blank and seed rows are left out automatically because the formulas count exact "yes" and "no". Section G of the Analysis tab holds the table with the year gate; write it for a new tab with `screen_rules.py section-g "<tab title>" <last data row> <first row>` (JSON rows for update_values, USER_ENTERED, columns A to L).
6. Static values. G3 (correlations, area under the curve) and the note row are static numbers; recompute them after JP changes ratings.
7. Optional: AI-writing tells. `ai_tells_screen.py` counts patterns in abstracts (prompt `prompts/ai-tells-v1.md`). It was not run against the API when written (2026-12-02), and a control on abstracts from before November 2022 is still needed before any label is read as authorship.

8. New files: `tidy_new_papers.py` (Word to PDF, standard names, duplicates). Then supplementary materials. After new report PDFs are in the vault: `find_supp_mat.py start` and follow the `NEXT:` lines (questions, fetch, browser automation for the rest, approve, unzip, rename, names). Details: `skills/Skill.md`, Inputs, item 4.

Not wired yet (decide with JP): the headline slots in Analysis section D still show the older table C values; section G is separate.
