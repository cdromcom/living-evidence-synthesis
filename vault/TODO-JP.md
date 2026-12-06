---
author: Claude Sonnet 5.5, for JP
created: 2026-11-29
updated: 2026-11-29
page_type: todo
---

# TODO for JP (written 2026-11-29, end of session)

Everything below is open. Items with a sheet link need your decisions there; I read the sheets when you say you are done. Repo: https://github.com/cdromcom/living-evidence-synthesis (the repo TODO.md has the older list).

## 0-A. From Wednesday 2026-12-09 onward (added 2026-12-05): metacheck versus LIVES Quality Signals
1. **Contrast the metacheck checks with the LIVES Quality Signals checks.** The comparison table is at the top of pipeline/docs/session-answers-2026-12-05-night.md (section 000000000000). The nine metacheck modules are code_check, data_check, coi_check, ethics_check, stat_check, repo_check, reproducibility_check, codebook_check and open_practices.
   - Skip, LIVES already checks it: coi_check, ethics_check, open_practices.
   - Partial overlap: stat_check (stat_checks.py has a STATCHECK kind).
   - No LIVES equal: code_check, data_check, repo_check, codebook_check, reproducibility_check (static mode only, never execute = TRUE).
2. **Decide first:** is the seed set 25 papers (the folder has 25 main PDFs) or 27? Which two are missing?
3. **Then run locally** (on your go): install metacheck in R, run GROBID in Docker so manuscripts stay on this Mac, try 3 papers first (one GitHub repo, one OSF, one with no repository), then the five non-duplicate modules on the rest. Results stay in ~/.cache/lives-bench/metacheck/seed25/ and optionally one Google Sheet tab; nothing goes into LIVES or the vault. Estimate: $0 API cost, 1 to 3 hours wall time (not measured).

## 0-B. Ying 2026 (H1 reporting guidelines): find an updated version, then run it alone (added 2026-12-06)
- The PDF in `open-data/H1-reporting-guidelines-and-misreporting/` is an article in press with a watermark (JP, 2026-12-06). Find the final published version, put the article-in-press copy in `Archive - superseded versions`, and run the final version.
- Why it was left out: in run `2026-12-05_o5-h1c-h2a`, 21 of 44 quotes were not found in the PDF text (48%; the limit is 25%), so the run stopped. The first examples are chart labels on PDF page 38 ("Overall (Incomplete: 87.2%)", "Specific Metric (Not Defined: 15.1%)"). I think they are text inside images; not verified.
- Decision (JP, 2026-12-06): leave the 25% rule as it is. Run Ying alone, after the updated version is found. Adam, Cheng, Forero and Lettner were re-run without it as `2026-12-06_o5b-h2a`.
- The stopped run `2026-12-05_o5-h1c-h2a` cost $2.95 and has no usable output. Mark it superseded when you review the batches.

## 0-C. Question merging notes from the 2026-12-06 overnight runs (added 2026-12-06)
- ~~QM-08: kept separate; reword the Jiang "language models" question to "NLP models"~~ Done (JP, 2026-12-06: "I think I completed the rewording in the last turn"). Not checked by Claude: the registry holds only your note for QM-08, so look at the Jiang question at the node-names stop. The other questions of QM-08 are merged through QM-05 and QM-10.
- Cummins Q-Q3 and Q-Q8 (merged as QM-22) are not relevant to the overarching question (JP's note): set them to not primary at the question-tiers stop.
- Concurrent runs overwrote each other's proposals in `pipeline/provenance/question-merges.json`. Start later batches' merge proposals one run after another, not at the same time. Backups of the file from 2026-12-06 sit next to it (`.pre-decisions-2026-12-06`, `.pre-supersede-2026-12-06`).

## 0-D. Phone call when a batch set is ready (added 2026-12-06)
- Set up a real phone call to your phone when all runs of a set reach a review stop. The alarm today is a laptop siren, iMessage and ntfy push (tested, works).
- Option 1: ntfy `Call` header (paid plan, number verification; not checked by Claude whether current terms allow it). Option 2: Twilio voice call (account, number, a few cents per call). The Mac cannot call your own number.
- You create the account; then Claude adds the call to `~/.config/run-alerts/alarm.sh`, stores the credentials in the keys .env file, and tests with one call. Check that Do Not Disturb allows the call.

## 0-E. Test the general-QUE fixes on the Stage III batch (added 2026-12-06; Stage III batch is about a week out)
- The QUE title rules were rewritten in the extraction, drafting and question-merge prompts (backups end in `.pre-quegeneral`). They have not been run on any paper yet (only the selftest, 240 passed).
- On the first Stage III paper or batch, compare the proposed QUE titles with the canonical phrasings and check `que_title_check.txt` (made at the merge stop) for flagged titles; show JP before and after examples. Also check the unified wording of merge groups (no method or sample detail; no mix of "LLMs" with "NLP models").
- Question merging and Question tiers tabs: confirm the quote and screenshot lines show. Screenshot links need the Drive upload of `quote_crops/*_q.png` (not automated yet; without it the tab shows a Copy path button).

## 0-H. Pangram for 27 of the 29 overnight papers (added 2026-12-06; do it in the week of 2026-12-07)
- On 2026-12-06 the AI-writing check (Pangram) ran for only 2 of the 29 papers (Wahle 2022 and Chen 2025, both 0% AI, 100% human, References excluded). The other 27 stopped with `[402] Insufficient credits` (examples: Abdalla 2023, Brian 2026). JP decided to deal with it next week.
- To do: add Pangram credits, back up `pipeline/provenance/provenance-quality-signals.json`, then run `python3 pipeline/scripts/qs_export.py RUN --checks-only` for each of the seven runs (the 2 finished papers reuse their stored result by PDF hash), rebuild the combined workbook and the Quality signals tabs, and check the credit use against `config/pangram_priority.csv`.

## 0-G. Row-by-row content check with volunteers (added 2026-12-06; do it in the week of 2026-12-07)
- On 2026-12-06 you spot-checked the content verification stop and approved all 708 nodes of the seven overnight runs (o1a 70, o1b 27, o2 131, o3 86, o4 125, o5b 107, o6 162). Claude recorded every row as "yes" with the note "JP spot-checked and approved 2026-12-06"; the approved files are `pipeline/runs/RUN/content_verification.jp-approved.tsv`.
- Next week: have a team of volunteers check each row against the paper (statement, numbers, quote, page, links) using each run's `content_verification.html` crops. This needs a Google Sheet (none exists yet; the TSV is local) and the 708 screenshots uploaded to Drive. Corrections go back through `content_verify.py apply RUN FILE`, then the quality signals and SRC pages of any changed node need a rerun.

## 0-I. Checks not done on the per-run quality-signal workbooks (added 2026-12-06; do it in the week of 2026-12-07)
- Context: on 2026-12-06 the 2,655 quality-signal JPG screenshots were uploaded to Drive (folder 1cZqtvlytlgJPJYI1-6wYu11_LjgqGLmu) and the seven per-run workbooks were rebuilt with those links and uploaded to the Appraisals folder (1x45EN3CQp8LSe1vAbZKFgUOuE2EBrEX1). Of the 2,655 recorded ids, 65 were compared with Drive (title, folder, size, not trashed) and all matched. JP spot-checked rows and found the o1a e3 sheet (Batch 03) good.
- [ ] Look up the other 2,590 recorded ids on Drive (title, folder, size). One-character id slips happened during the shard uploads, and a slip that stays at 33 characters is accepted by the record script.
- [ ] Open the images or compare hashes: many files are byte-identical pairs under different names (a quote cited for two signals, or a screenshot-generation fault), and some are under 6 KB (Lettner `tripod-14b__neon.jpg` 4,273 bytes; Koechli `tripod-14a__opus.jpg` 5,389 bytes). Find out whether any are blank captures.
- [ ] Find out what rewrote some screenshots at 13:41 on 2026-12-06 (for example Nyrhi `tripod-13__opus.jpg`, Spiero `tripod-4__opus.jpg`); hashes matched the shard plan when checked. If the files were regenerated, the Drive copies may differ from local.
- [ ] Read back the tabs of the other five per-run workbooks (Batches 04, 05, 06, 07 and 2026-12-06 Batch 01); only Batch 03 and Batch 09 were read back, and JP spot-checked Batch 03 rows.
- [ ] Fix the upload tooling: first call of a parallel create_file batch often fails with "changed after it was checked"; `record` aborts the whole call when one id is rejected; `merge` reports a one-character-different history id as two ids (Javaji `human-baseline__neon.jpg`, correct id ends `...69ej0Sihb3gORFu29Lor`).
- [ ] Mark `2026-12-05_o5-h1c-h2a` (old stopped run, $2.95) as superseded and end the batch set `overnight-2026-12-06` (`batch_set.py end`) when you say so.

## 0-J. Pangram for the other 19 papers by hand, and plagiarism checks (added 2026-12-06; do it in the week of 2026-12-07)
- On 2026-12-06 the Pangram API balance ($26.12) paid for 8 of the 27 overnight papers in `config/pangram_priority.csv` order (Alvarez 2024, Adam 2026, Cheng 2026, Lettner 2026, Okeke 2026, Shereefdeen 2025, Abdalla 2023, Brian 2026). The other 19 have no result: Tu 2026, Xi 2025, Koechli 2026, Lal 2025, Wadden 2020, Wadden 2022, Cummins 2026, Goldberg 2024, Jiang 2024, Jiang 2025, Jiang 2026, Kataoka 2025, Pitre 2023, Zhang 2025, Javaji 2025, Ko 2026, Spiero 2026, Forero 2025, Nyrhi 2026. They total about 152,500 words (References excluded), which is under the 300,000 words a month that search results list for the $20 Individual plan (not confirmed on Pangram's own pages).
- To do, by hand in the Pangram web app (Individual plan): paste or upload each paper's text without its References section, record the percentage AI, AI-assisted and human, the model version the dashboard shows (the pipeline pins `pangram-4`; the dashboard may differ, so keep a model-version column), and the flagged passages. Write the results to the 'Pangram results' tab of each per-run sheet and check whether PDF upload works on the plan.
- Also run the plagiarism check (listed with the Individual plan) on all 27 papers and add the result to the 'Pangram results' tab, or a new 'Plagiarism' column, with the same model-version note. Decide whether it becomes a Quality Signals row.
- Rerun Tu 2026 (o1a): its 2026-12-06 Pangram result (63% AI) was computed with the reference list included, because the References heading sat at 29% of the text before a long appendix and the old rule missed it (rule fixed the same day; it now removes 15,239 of 134,455 characters). To rerun: delete the stored 'ai-writing' item of `tuPaperAuditBenchBenchmarkingError2026` in `provenance-quality-signals.json` (backup first), run `pangram_plan.py`, then `qs_export.py 2026-12-05_o1a-e3 --checks-only`; bulk cost about $7.76 at the reported rate.
- Bulk rate confirmed on 2026-12-06: Tu took the balance from $10.52 to $2.76 ($7.76, as predicted at $0.04 per 100 words).
- Options to look at: apply for Pangram's research allowance (search results say 200,000 credits, about 20 million words, free for academic labs; not checked on Pangram's site); the bulk API at a reported 20% lower price (the pipeline uses the standard route); once credits exist, `pangram_plan.py --balance USD --runs RUN... --write` followed by `qs_export.py RUN --checks-only` covers any remaining papers.
- The 'Quality signals' tabs of the eight papers checked on 2026-12-06 still show the old AI-writing row in the uploaded sheets unless refreshed; only the Pangram tabs were updated.

## 0-F. Deeper review of the overnight nodes (added 2026-12-06; do it in the week of 2026-12-07)
- On 2026-12-06 you spot-checked the Node names tab and approved all 1,157 names of the seven overnight runs (29 papers: 118 QUEs, 192 CLMs, 636 EVDs, 211 CVTs). Claude marked every row approved from your word, so the spot check is the only review so far.
- Next week: read a larger sample against the paper, flagged names first (456 had a check reason), using the quote and screenshot links on each card. Look especially at EVD numbers, QUE titles that still carry sample detail, and the 65 flagged rows with no screenshot.
- Two Shereefdeen crops (F17, F7) are only 2,623 bytes each; check whether they are blank.
- If you find a wrong name, say which run and node; Claude revises it in `drafts.json` (backup `drafts.before-human-review.json` exists).

## 0. Tuesday 2026-12-01 and Wednesday 2026-12-02 (reminder at 16:45 on 12-02) and the next days
1. **Label the screening sheet** (within 24 hours): tab "Candidates 2026-11-30 2pm" in the workbook "LIVES - Screening - 2026-11-30 ..." in Drive folder 01 Screening. Fill the yellow column "JP: relevant? (yes/no)": the green rows from the top, a sample of gray rows, and all 7 red rows. Add known irrelevant papers to the tab Negatives.
2. **Small classifier on the three similarity scores**: it runs only when you tell Claude to start it (the 16:45 reminder does not start anything; labeling comes first). Plan and good practice: (a) inputs are the three similarities to the nearest seed, the mean of the top 3 seeds for each model, and the margin; (b) logistic regression first (few inputs, readable, calibrated); gradient boosting only if it clearly helps; (c) your yes/no labels are the outcome; the 28 seeds count as yes, but they are not used to set the threshold; (d) 5-fold cross-validation repeated, stratified by yes/no; report recall, specificity, precision, F1 with 95% confidence intervals (Wilson); (e) choose the threshold on held-out data so that recall is at least 0.99, then report how many papers you would still have to read; (f) check calibration; (g) never tune on the rows you evaluate on; (h) rows labeled "no" that were green are the most useful training rows; (i) re-fit and re-check after every new batch of labels, and keep the 3-model vote as the fallback.
3. **Citation chasing** (human-AI together): planned only, not run. The plan is in pipeline/skills/Spec - citation chasing.md; it starts when you say so, after step 1.
4. **API keys** in a `.env` file (never in git; `.env` is in .gitignore): OPENALEX_API_KEY, LENS_API_KEY (The Lens), optional NCBI_API_KEY, SCOPUS_API_KEY, UNPAYWALL_EMAIL (your own email, only if you want Unpaywall used). Put it in pipeline/.env or ~/.env. Do not paste keys into chat.
5. **PDFs**: export the labeled tab as CSV and run `python3 pipeline/scripts/fetch_pdfs.py get <file.csv>`; open pdfs_to_get_by_hand.html for the papers without an open copy; then `fetch_pdfs.py adopt ~/Downloads` (asks y/n for each match). The PDFs end up in ~/Documents/sysrevMA/pdfs-staging for import into the vault folder pdfs.
6. **Boolean database searches**: approve or change the strings (proposal from 2026-11-30); then they go into the weekly job (PubMed, Europe PMC, arXiv, ACL Anthology, OpenAlex, The Lens) and Scopus, Web of Science and Dimensions are exported by hand.

## 0b. Reminders set for 2026-12-01 (Tuesday) (added 2026-12-01)
- 00:05: **test the recall** of the Boolean strings against the 27 seed papers (v4 strings; ask Claude to run it; the agent's test of 2026-11-30 found 24 of 27 with the five automatic sources and v3 strings).
- 12:00: **label more** of the screening sheet (tabs Candidates 2026-11-30 2pm and Precision sample 2026-12-01) and **run the precision calculation with Claude** (the tab computes precision with a 95% interval once you label the sample).
- 12:00: **ScholarData.io API**: try it to get FUJI and FAIR scores for each dataset in the final deduplicated corpus (check its documentation and your access first; I have not verified that the API exists or what it covers).
- 12:00: **citation chasing**: planned only (pipeline/skills/Spec - citation chasing.md); you said we can use OpenAlex tomorrow and that you expect the Semantic Scholar key by then.

## 0c. Added 2026-12-01 late
- 08:30 tomorrow: write LOG-Screening.md (searches, dedup numbers, AI screening vs human screening, failures); redo arXiv as one short PICOST query at a time (not implemented yet).
- The queue screen resumes by itself at 23:30 and 03:00 if the Mac is awake and plugged in (screen_resume.sh).

## 0d. Apply the arXiv process to the older runs and tabs (added 2026-12-02; daily reminder at 09:00 until you ask Claude to remove it)
Reminder job: ~/Library/LaunchAgents/edu.lives.reminder-daily-apply-arxiv-process.plist (it does not remove itself).
- Tabs to redo: Candidates Elicit 11-24, Candidates Elicit and Undermind 11-30 2pm, Candidates Europe PMC, Candidates Zotero pool, and the DB tabs.
- Steps (UPDATED 2026-12-04: steps 1 and 2 are retired because screening is decided by Perplexity Decider 1.3 (Sonnet 5.5 is a second opinion) with no embedding vote and no Haiku; only step 3 remains, using the Perplexity and Sonnet 5.5 answers): (1) RETIRED: three-model embedding with the 27 SRC-page seeds (TL;DR, question, methods; run with LIVES_SEED_MODE=src), no text caps; 13,204 of 38,328 older texts were cut at 2,000 characters before, estimated 6 to 9 hours of re-embedding; (2) RETIRED: Haiku 5.5 batch screen on the full title and abstract (llm_abstract_screen.py, about $2.12 for all 38,328, estimate); (3) rerank, replace each tab only after checking your labels in S:T, update Search log, Analysis and ABOUT.
- The arXiv tab is the template. The weekly job on 2026-12-08 still defaults to title-only seeds unless LIVES_SEED_MODE=src is set.

## 0e. Trash these Drive files (added 2026-12-03; reminder 2026-12-04 09:00)
The Drive connector cannot trash files it did not create, so you have to:
- rerun_helper_2026-12-03.xlsx (id 1Jxwi3P0CefzV1lD5DFMcI8ooHXSRS6I-) and its Google Sheets copy (id 1xvsfR4OtmBXbPbQypP5_L-u2wAP_K3l71xFr63ou--Y), both in 01 Screening
- sonnet_helper.xlsx (id 1c5kBMtA527QfEmwAlIB-BOmRUpRvedC0) and its Google Sheets copy (id 1QR5rR2JzBLa-2gom77y6v3iwsCnIr-rXg-zsIn0c7bg)
- dbinc_helper_2026-12-03.xlsx (id 1eDAx5A9yCqMOw0rMj8uFxBr3gDbEoheS) and its Google Sheets copy (id 1X-hcwkc4E5lNMdp2l2GJ3j5P7KiKnyp2UE1DE_1z2Xg), both in 01 Screening
- venues_records_helper_2026-12-03.xlsx (id 1mBh18_plTtfYZkYMq0tKdj6oOGRoPatQ) and its Google Sheets copy (id 1qr6YUgwxM8aCbCJasLnY7WInhE5FxXmRmEdtRQYIS1c), both in 01 Screening
- the three PDF folders named 'PDFs arXiv include rows...', 'PDFs preprint servers include rows...', 'PDFs Elicit include rows...' once the renamed PDFs are uploaded (the first upload used vague 'Unknown et al.' names)

## 1. Decisions waiting for you (Google Sheets, folder "02 Pipeline review sheets")

- [ ] **Claims review** (Tyser C-C2 and C-C4 are marked "Discuss"; everything else is applied). https://docs.google.com/spreadsheets/d/1OxkHASokdtQjYXg5mQV3jGec-bWcw8IqtjZWRBPRN5g/edit
- [ ] **Orphan evidence review** (12 evidence items with no question; dropdown in column I of tab Orphans). https://docs.google.com/spreadsheets/d/1xsIHE6fZ7Y0czIvZQnkBJWyaY9K9628btnU5lhwU71s/edit . Note: this older sheet has the proposal column but no "Proposed question ids" column; the new `link_orphans.py` sheet has both.
- [ ] **Question tiers and links** (proposed tier per question, orange = orphans, blue = links a script made and you should check, new proposed Woelfle Q-Q9 on cost and speed). https://docs.google.com/spreadsheets/d/1-iCgIpu-qFsxnj0EAKBDoZg7Q3GEozTHbY8G_1iewWc/edit
- [ ] After you decide: tell Claude; it applies the claim decisions with `apply_claim_rewrites.py`, the orphan links with `link_orphans.py RUN --decisions FILE.tsv`, then you check `orphan_links_applied.tsv` (write `undo` to reject a link).

## 2. Open pull request

- [ ] **PR #60** "Overarching research question; Bougie Q-Q1 and Q-Q5 deleted" (also holds the question-map script, orphan workflow, QUE tier prototype, Welcome note). Not merged. Check its Vercel build, then merge. https://github.com/cdromcom/living-evidence-synthesis/pull/60

## 3. Questions (QUE): problems and ideas

- [ ] **QUE snippets that are not questions.** About 14 of 24 snippets are method sentences ("we introduce GAR…"), 2 are weak (Tyser Q-Q5, Q-Q7). Plan: extraction prompt must quote a sentence where the authors state a question, objective, hypothesis or aim, otherwise mark the question "implied"; add a check; send the flagged ones to a review sheet. Not built.
- [ ] **QUE tier schema** (primary, secondary, tertiary). Prototype in `pipeline/skills/Spec - QUE tiers.md` and `T - Question`. Proposal: 13 primary, 6 secondary, 0 tertiary. `write_nodes.py` does not write the tier properties yet; wait for your confirmation. Open points: are Tyser Q-Q2 and Q-Q3 (LLM as judge of reviews) primary or secondary; a cost-and-speed primary question seems to be missing.
- [ ] **Tyser Q-Q5** (review scores match human scores) with the merged Bougie Q-Q3 / Tyser Q-Q1 quality question: merge or keep separate (I lean separate).
- [ ] **Tyser Q-Q6** is now its own page with a weak snippet (a list of four evaluation methods).
- [ ] **Older 23 questions** (not rebuilt) appear only in the sub-question list of the overarching RQ page; add the upward link to them too?
- [ ] Remind JP: question grouping review (standing item) after the other issues are fixed.

## 4. Evidence, claims, caveats

- [ ] **Quotes under each Methods Context subsection** (What? How? When? Who?) are still missing. The extraction stores quotes as one flat list per finding, not tagged by PICOST element. Needs a prompt change that tags each quote with its element.
- [ ] **Orphan evidence** (12 left, see sheet). Includes Woelfle E-F16 and Bougie E-F19 (cost and run time) that fit no current question. Nine Bougie evidence items (E-F8 to E-F11, E-F16 to E-F20) had no question before today; secondary ones were linked through their parents.
- [ ] **Bottom-up claims** (propose a claim only when 2+ EVDs support it, keep a grounding quote): in the repo `TODO.md`; not started. JP prefers top-down for now.
- [ ] **Caveat versus secondary question:** keep a CVT when the paper only notes a limit; make it a secondary QUE when the paper tests it (rule of thumb, not written into the Skill yet).
- [ ] Tyser Q-Q4 snippet, CLM wording for Tyser C-C2 and C-C4 depend on the claims sheet.

## 5. Ideas from the human-AI teaming literature (from memory, check the authors before citing)

Add as primary or secondary questions in the next extraction prompt, in this order:
1. Complementarity: does the human-AI team beat the better of the two alone (Bansal et al., 2021).
2. Appropriate reliance: over-reliance and under-reliance, automation bias (Buçinca et al.; Parasuraman and Riley).
3. Deferral and triage: when the AI hands a case to a human (learning to defer).
4. Order effects: human sees the AI answer first or second (anchoring).
5. Workload and time (for example NASA-TLX), not only run time and cost.
6. Trust calibration: does AI confidence match its accuracy.
7. Accountability and deskilling (probably tertiary).
8. Fairness and bias: does the AI copy or amplify reviewer bias (Bougie covers the human side only).

## 6. Pipeline and process

- [ ] **Reflection prompt (not yet discussed, do not execute it as a task):** "I've been prodding this pipeline along in small steps lately and wonder if for the Sun/Mon batch of more pilot papers whether I can prompt once and the skills and py programs things move along on their own accord. … Even pushing to LIVES web app! Gimme a sense of how possible that is." Waiting for you to start that discussion.
- [ ] The two stops for review (`question_merges`, `node_review`) are written but only tested offline; no real run has used them yet.
- [ ] Question merging uses Claude Sonnet 5.5 (medium); tested only on the pilot papers.
- [ ] Cost estimate of $2.42 and $2.68 per paper is not measured.
- [ ] Unknown meaning: `crossNodeChecked` and `crossNodeCorroborated` in the quality-signal data.
- [ ] Pangram segments are not stored for the pilot papers.
- [x] Older nodes: 152 older QUE, CLM, EVD and CVT pages and the 23 older SRC pages were archived on 2026-11-29 (`sysrev/dgraph/archive/2026-11-29-older-nodes` and `2026-11-29-older-src-pages`, with a manifest).
- [x] `pipeline/runs` JSON, text and call logs (about 36 MB) are in the repo under `vault/pipeline/runs`; images, PDF slices and spreadsheets stay local only.
- [ ] The new overarching RQ page is in `sysrev/indexes/`; the app may not treat it as a graph node (links to it may not show as edges). Not tested.
- [ ] **VALIDATE TYSER: two different extractions exist; decide which one you validate.** Both are in `pipeline/runs`, folder `2026-11-27_batch02/Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua` and `2026-11-27_batch04/Tyser-et-al-2024-AI-Driven-Review-Systems-Evalua`. They differ: batch02 has 17 findings and 36 nodes, batch04 has 18 findings and 38 nodes.
  - **Most recent extraction: batch02.** Its `picost.json` was written 2026-11-28 07:31 UTC; batch04's was written 2026-11-28 02:51 UTC. (The batch04 run folder was created later, 02:36 UTC against 01:12 UTC for batch02, but batch02's Tyser extraction was rewritten after that.) This is read from file times, not from a log of which was meant to replace which.
  - **What is live now: batch04.** The Tyser SRC page, node pages, claim decisions, question tiers and orphan sheets were all built from batch04 (page property `run_id: 2026-11-27_batch04`).
  - **Drive sheets:** "Pipeline review - 2026-11-27 - batch02 - Woelfle, Sarol, Bougie, Tyser (completed 2026-11-28)" shows the batch02 Tyser extraction; "Pipeline review - 2026-11-27 - batch04 - Bougie and Tyser rerun" shows batch04.
  - **Then:** tell Claude which one; Claude rebuilds the Tyser pages from it if it is batch02 (the claim wording and orphan decisions would need redoing for the changed findings) and archives the other folder. Bougie: the live pages use batch02 (extraction written 2026-11-28 07:31 UTC; batch04's 02:51 UTC), the more recent one.
- [ ] Disk cleanups deferred until the LIVES project ends (worktrees, caches), see memory `disk-cleanup-todos-after-project`.
- [ ] The Welcome diagram text, the Skill and the templates were updated today; the DGRAPH-TABLE index is regenerated by `build_dgraph_table.py`.

## 7. Where things are

- Vault: `/Users/ppatel/Documents/living-synthesis` (pipeline in `pipeline/`, nodes in `sysrev/dgraph/`, overarching RQ in `sysrev/indexes/`).
- Log of today's work: `pipeline/misc/evd-validation/LOG.md` (sections dated 2026-11-29).
- Specs and templates: `pipeline/skills/Skill.md`, `Skill-templates.md`, `Spec - EVD tiers.md`, `Spec - QUE tiers.md`; templates in `pipeline/templates/`.
- Run folders (not in the repo): `pipeline/runs/2026-11-27_batch02` (Woelfle, Sarol, Bougie) and `2026-11-27_batch04` (Tyser). Backups of drafts: `drafts.before-*.json` in each paper folder.
- Drive: "SysRev LLMApp (LIVES)" with subfolders 01 - Search and Screening, 02 - Extraction review sheets, 03 - Appraisal ratings, 04 - AI-assisted Appraisal benchmarking, 05 - Screenshots by run, and Z - Archive (reorganized 2026-12-04); claim quote screenshots in `05 - Screenshots by run/<run>/<paper>/claims/`.

## Screening sheet rules (2026-12-02)
- Open items are listed in `pipeline/docs/screening/LOG-sheet-rules-2026-12-02.md` (533 vs 529 rows, Search log counts, Seed papers 28/27/29, Analysis section D vs G headline, weekly job and AI-tells script not yet run with the new code).

## Daily pipeline-flow reminder (set 2026-12-02)
- [ ] End of each day: Claude reminds JP to think about the flow of data across the pipeline (sources, screening tabs, Analysis, vault, repo) and lists that day's manual edits that are not scripted yet.
- [ ] Start of each day: Claude lists unscripted manual steps from this file and proposes scripting them so the pipeline runs end to end.
- [ ] Later: run the weekly job end to end with the new steps (2026-12-08 14:00) and check that dropdowns, seed labels and fills survive the Drive upload and sheet copy.
- [ ] Compare `ai_tells_screen.py` output with the AI-tells scores already in columns S and T of the Elicit tab (same 140 rows), then run a control on abstracts from before November 2022.
- [ ] Decide whether Analysis section D should show the section G (year gate, Option A) values.

## 0f. Drive reorganization of 2026-12-04 (done by Claude; check and tell me what to change)
- New layout under "SysRev LLMApp (LIVES)": 01 - Search and Screening (workbook, Search strategies, Search exports, Candidate PDFs), 02 - Extraction review sheets, 03 - Appraisal ratings, 04 - AI-assisted Appraisal benchmarking, 05 - Screenshots by run, Z - Archive (vault review, older runs and raters, superseded screening sheets, three old PDF folders marked "To trash").
- Duplicate files you can trash in 01: route_tab_routes (sheet id 1qMIioY3SeYPZMA6hw3M8rD1hbffZL2wWoK29NjnMflA) and route_tab_routes.xlsx (id 1lqnszhSDiTTDRW4JSZa7O6HtRbxeL_su); both match the preprint-servers tab in the workbook (same headers, first row and 4,248 data rows; JP columns empty in both). The connector cannot move or trash them.
- Not changed: SysRevLLM-App (Human-AI Workflow) is in a Shared Drive (id 0ANLBTTRgIxhnUk9PVA) and the connector has no edit or move rights there.

## 2026-12-04: tab merge by source, items for JP
- Trash these helper files in Drive (SysRev LLMApp folder; the connector cannot trash them): lives-helper-candidates-by-source-rest-2026-12-04 (xlsx id 1joraf8rqVgwlHQtjvlu8XeKDpTcmcL1Z, sheet 1mvRuPDpAWYjlTp_RocUFP8oSm4PyqpYmPwrSP6-QgnE), lives-helper-candidates-by-source-databases-2026-12-04 (xlsx 12xR3mJnmxjD-1NuGqmsC_bcpV7mhHXMa, sheet 15uYSdlCvxkSbxllp7gQfVIVzoCZu4oNG0SgJSfZxaS4), lives-helper-candidates-by-source-databases-v2-2026-12-04 (xlsx 1Rt337LMBRYYmFnPezZU78-DrI72XsZvj, sheet 137tS4Fb0CN8yZHJHLkql_WtRM1j2SkLDojj6RSHocxI).
- Review and merge PR 88 (weekly update appends to the merged tabs). The append steps have not run against the live sheet yet.
- Backups of the 15 deleted tabs: ~/.cache/lives-bench/screening/merge_backup_2026-12-04/

## 2026-12-04: items added in the evening
- Cost of extracting and rating the 183 off-shoot papers: Claude's estimate from medians is about $146; JP's estimate is $549, from the $3 per paper figure in the LIVES-DP artifact. On 2026-12-05, prefilter the papers and run small batches to see which is closer.
- Archive: the 97 database 2023+ papers that JP labelled no (10) or left blank (87) were moved with their supplement folders to `sysrev/dgraph/source/pdfs/archived-db2023/` (log: `~/.cache/lives-bench/screening/supp_mat/archive_db2023_log.json`). The 3 JP-yes papers (Du 2024, Mostafa 2026, Pataranutaporn 2025) stay in `off-shoot-papers/`.
- Google file ids are written into 4 scripts and the weekly prompt. Discuss with Claude how to move them into one config file (see `pipeline/SETUP.md`, section 4).
- Question grouping is still to do.

### Lagging tasks as of 2026-12-04 night (added by Claude)
- Yes-labelled papers (14 missing at the start): 11 obtained (4 by script, 7 through the browser step, including the two MetaROR preprints as Word files converted to PDF). 3 could not be obtained and are dropped (JP, 2026-12-04): Ebadulla 2025, Sarol 2025, RefereeSim 2025. Not a lagging task.
- Supplementary materials, 4 Dec: scan and fetch done for all new papers; nothing waits for JP. Javaji 2025 (186): JP cloned the GitHub repository CLAIM_BENCH (218 MB zip, 4,021 files after unzipping; the zip is in the Trash). PaperEval 2025 (191): JP's download was the main PDF again, so it was marked none-found. Marked none-found: Liu (187, the only OSF link is a cited paper) and Rajtmajer (194, supplement embedded in the manuscript).
- MetaROR yes rows to consider when `metaror_weekly.py` runs: JP wants this source watched closely.
- Database yes papers: 15 in total; 3 were in the folder, 4 downloaded by script (Javaji, Liu, Alvarez, Collins). The rest are covered in the line about the yes-labelled papers above.
- Task types of 29 reports were assigned by Claude from titles; JP to check. Task-type folders (symlinks) not created yet.
- 6 `names` flags from the supplementary rename check (a program file, and possible duplicate archives for Wadden 2020, Wadden 2022 and Zubeldia 2026), nothing deleted.
- 23 seed papers never scanned for supplementary files.
- Google file ids written into 4 scripts: discuss one config file.
- Repo: all 39 sheets are in the repo as CSV (160 MB, pull request 90 merged 2026-12-04). The ABOUT tab of the screening sheet is newer than its CSV backup. The screening sheet could not be re-exported after JP's edit at 00:38 (Drive: File too large for export), so its CSV copy may lack that edit (the databases 2023+ tab has a yes in its last row 17942 that was blank in the CSV).

- Reminders for 2026-12-04 09:15 and 12:15 fired: read the titles and abstracts of the PDFs before Friday's extraction and quality signals (a select batch of 30 to 40 new papers, then the older seed papers).
- Friday 2026-12-04, before the extraction run (reminder 09:15 updated): JP prefers PIRD (population, index test, reference test, diagnosis of interest) over PICOST for extraction, or a hybrid that starts with the papers that passed the Dataset check (33 of 111 reports link open data: 5 in a data repository, 28 on GitHub, the list is `~/.cache/lives-bench/screening/seed_dataset/by_report.csv`). Note from Claude: PIRD exists today only as a title-and-abstract step (`scripts/elicit_pird.py`, 95 Elicit rows); the full-text extraction pipeline (`lives_run.py`) uses PICOST (picost-v7), so PIRD full-text extraction needs a new prompt and schema first.
- 2026-12-04 decisions (JP): extraction in LIVES-DP uses PIRD instead of PICOST (the full-text prompt and schema still need to be built); title-and-abstract screening used Sonnet 5.5 alone (changed later the same day: Perplexity Decider 1.3 decides, see the last section; Haiku dropped from the skills); skill files are audited by three subagents against Log.md first (reports in the session scratchpad: audit_A_skill_md.md, audit_B_tools_controls_templates.md, audit_C_quality_and_pird.md); no fixes, repo mirror or Explorer change until JP approves. Idea to test: Claude in Brave downloads the Kaggle arXiv snapshot (needs JP signed in to Kaggle), moves it to ~/.cache/lives-bench/screening/ and unzips it.
- 2026-12-04 (later), PIRD-OT: the extraction frame is now PIRD-OT (Outcome is back; metrics list per finding; prompt `prompts/pird-ot-v1.md`, script `scripts/pird_extract.py`, dry run only). Please review `skills/PROPOSAL - overarching RQ in PIRD-OT (for JP review).md` (unapplied). Batch size is 5 (`pipeline.json`). Open for you: (1) the two-model caption check needs a rule for a split vote (one model says match, one says flag) before the code changes; (2) `d1.3-ultra` replaces `d1.2-ultra` in the docs only after the ensemble test; (3) the runner (`lives_run.py`) and the review sheet still use PICOST records, so the PIRD-OT extraction is not connected to them yet.

## 2026-12-04 (night): screening decision, shared prompt and NBER, items for JP

- **Re-measure with the current prompt.** The numbers for Perplexity (precision 0.75, recall 0.98, F1 0.85, kappa 0.15, drops 3 of 23 no papers) and Sonnet 5.5 (precision 0.80, recall 0.93, F1 0.86, kappa 0.38, drops 9 of 23) on your 84 labelled Elicit records were measured with your 2026-12-03 prompt text, not with `config/screen_prompt_2026-12-04.txt`. Decide whether to run the 84 records again with the shared prompt (a few cents; nothing was run).
- **Check the code change before Tuesday 2026-12-08.** Another agent was writing `scripts/screen_core.py`, `config/screen_prompt_approved.json` (sha8 `843ec70a`) and the wiring in `nber_weekly.py`, `daily_candidates.py`, `metaror_weekly.py` and the extra column `Perplexity Decider 1.3 relevance (0-3)` in every candidate tab. When the docs were written (2026-12-04) the first two files did not exist, and `metaror_weekly.py` and `nber_weekly.py` still named Sonnet 5.5 and the 2026-12-03 prompt. Ask Claude to run each weekly script with `--dry` and to report what each calls.
- **NBER first run (before Tuesday 2026-12-08).** Choose: the keyword first run (80 phrase queries plus one listing pass) or `--backfill-all` (every NBER working paper from 2023-01-01 on, with an estimate first and `--yes` to start). The smoketest of 2026-12-04 found 264 candidates and screened 40 of them for $0.067 (3 include, 2 maybe, 35 exclude; Sonnet 5.5 screened then).
- **NBER robots.txt and terms of use.** Not checked by any file; you approved one request per second on Tuesdays from 2026-12-08. Please read NBER's terms of use or ask Claude to read `https://www.nber.org/robots.txt` before the first real run.
- **Predictions to compare with the first weeks.** About 30 new NBER papers a week, about $0.05 and about 5 minutes a week. These are predictions; the first Tuesday runs will show the real numbers.
- **Skim the Perplexity includes and look at ERROR rows.** The tab `Candidates by source: NBER` and every other candidate tab show include (relevance 2 or 3), maybe (1), exclude (0) and ERROR (no answer after one retry). Mark yes or no in the JP columns, also for exclude rows, so recall can be measured on each source.
- **Six archived reports.** Ding 2025, Fukataki 2025, Mike 2026, Sandstrom and Thelwall 2026, Tran and Nguyen 2025 and Williams 2026 are in `sysrev/dgraph/source/pdfs/archived-excluded-2026-12-04/`; `off-shoot-papers/` has 97 PDFs and `seed-papers/` has 25. The Dataset check of 2026-12-04 covered 111 reports; it was not re-run for the 122 now in the two folders.

## 2026-12-04 (late): preprint servers weekly, arXiv weekly removed
- **Zenodo backfill.** The one-time Zenodo download (12,379 records, 8,017 matching the 11 queries, `~/.cache/lives-bench/screening/routes/hits_zenodo.json`) was never put in a tab (`route_embed.py` left Zenodo out). The weekly step treats those as already seen. Decide: screen them once (peer reviews, patents and datasets included), or leave them out. The first weekly Zenodo volume looks high (about 180 new matches in a 3-day smoke test).
- **First weekly run.** `preprint_weekly.py` has only had a fetch-only smoke test; check `~/.cache/lives-bench/screening/daily/log.txt` after Tuesday 2026-12-08 for the lines `<route> boolean v4: ...` and `... fetch: ...`, and that the rows reach `Candidates by source: preprint servers`.
- **arXiv.** `boolean_search.py` no longer searches arXiv weekly (OpenAlex covers it). Say if you want the arXiv tab to get weekly rows by another route.

## 2026-12-05: Zenodo tab
- **Validate the new tab** `Candidates by source: Zenodo` (gid 930356069): 88 include, 1,274 maybe, 4,707 exclude, 7 ERROR, 1,941 duplicate rows. Start with Sonnet relevance 2 or 3 (43 papers; list in the scratchpad file `zenodo_includes_and_sonnet2plus.csv`).
- The Analysis tab tables count whole tabs by name; the new Zenodo tab is not added there yet (not checked what Analysis needs).
- Weekly Zenodo volume is about 230 to 320 matches a week by publication date (November 2026 download); the first weekly run will show the real number.

## 2026-12-05: recall sample
- **Label the tab** 'Recall sample (blind) 2026-12-04' (gid 468494592): 446 records, column I (yes/no/unsure) and J (note); a second rater uses K and L later. Then export the tab as CSV and run `python3 pipeline/scripts/recall_estimate.py FILE.csv`.
- After the NBER (all 2023+) backfill finishes: run `python3 pipeline/scripts/recall_sample.py sample` to add wave 2 for the new NBER records (it keeps your wave 1 sample). Other tabs have no Perplexity values, so they are not in the sample yet.

## 2026-12-05: Zenodo subtype filter, overlap
- **Zenodo tab rows of dropped subtypes.** 2,965 of the 8,017 backfill records (2,093 of the 6,076 screened rows: 1,472 exclude, 592 maybe, 26 include, 3 ERROR) have a subtype the weekly route now drops (report, no subtype, workingpaper, peerreview, journal, book, other, ...). I did not change the sheet. Decide whether to delete or mark them. 26 of them are includes, for example "One reviewer plus a large language model compared with two reviewers for selecting reviews" (no subtype in Zenodo) and the report "Benchmark Report: Artificial Intelligence Screening Accuracy and Ranking Performance of the Research Gold Screening Tool".
- **Quarterly full re-run.** First Tuesday of January, April, July and October (first one 2027-01-05). It will run for hours (bioRxiv and medRxiv most); check the `full re-run ... unseen` lines in `daily/log.txt`.

## 0e. New weekly sources, your decision (added 2026-12-05)
Semantic Scholar, DBLP (titles only), IEEE Xplore and SSRN are wired in `preprint_weekly.py` and OFF (`config/boolean_searches.json`, key `weekly_new_sources`). Counts, costs and overlap are in `pipeline/logs/Log.md` (2026-12-05, new sources). Open: (1) add `IEEE_XPLORE_API_KEY` to `~/.config/lives-ai-raters/.env` or use OpenAlex as the IEEE stand-in; (2) DBLP is blocked by a bot challenge from this computer, so decide whether to download the DBLP XML dump in your browser; (3) say which flags to set to true and whether a one-time backfill should run (costs in the Log); ACM is skipped.

## 0f. Screening prompt and rating system (added 2026-12-04, late evening)
- **Next year (2027): try re-screening older records with the PIRD-OT prompt** (about $0.0045 per paper; the 38,000 older rows in the eight older tabs now have Perplexity 1.3 values (old prompt, added 2026-12-04, Decision unchanged) but no PIRD-OT values).
- **Open item: recompute the Cost per paper constant from the first real run.** `screen_core.COST_PER_PAPER` is 0.0045 (measured on 2026-12-05 from Zenodo and NBER batches; refresh after the first real weekly run); the 30-record test measured 0.00303 per record (USD 0.0908 for 30). Replace it with the value in `sonnet_usage.json` of the first real weekly batch.

- **Decide whether to redraw the blind recall sample from the full pool** now that the eight older tabs have Perplexity values (the tab 'Recall sample (blind) 2026-12-04' is unchanged; `recall_sample.py sample` not run). Also review the 10,094 databases rows and 5,000 other rows where Perplexity disagrees with the old Decision (Log.md 2026-12-04).

## 2026-12-05: theses and dissertations, ProQuest, next steps
- [ ] Decide: build the thesis routes in order (1: count theses already returned by OpenAlex and HAL; 2: OpenAlex `type:dissertation`; 3: DataCite and HAL THESE; then theses.fr, CORE, BASE). New tab would be 'Candidates by source: Theses'. Plan with probe results is in the Claude artifact tab 'Theses and dissertations plan'.
- [ ] Register the CORE free key (add to `/Users/ppatel/.config/lives-ai-raters/.env`) and ask BASE to register our IP address (or ask Claude to draft both requests).
- [ ] Ask the UMD library whether UMD has ProQuest TDM Studio. Each Tuesday after the weekly job, a Human Expert checks ProQuest Dissertations and Theses by hand (reminder is written to the job log and shown as a macOS notification).
- [ ] Label the recall sample: wave 1 (446 records) and wave 2 (450 records); second rater later; then run `recall_estimate.py`.
- [ ] Check the 522 OpenAlex dissertations against the ingested tabs (the count run was stopped).
- [ ] Open: the live Zenodo check of the working-paper and no-subtype filter (HTTP 429 collision); 23 unexplained Zenodo backfill records; IEEE Xplore key in the `.env`; DBLP blocked.


## 2026-12-05: small open items for later
- [ ] Live check of the Zenodo working-paper and no-subtype filter (the test on 2026-12-05 stopped at HTTP 429 while another job ran); 23 Zenodo backfill records of kept subtypes are unexplained (5,052 expected, 5,029 skipped as backfill).
- [ ] IEEE Xplore key into `/Users/ppatel/.config/lives-ai-raters/.env`; DBLP is blocked (download the dump or drop it); Semantic Scholar, DBLP and IEEE routes stay off.
- [ ] Decide whether the Zenodo tab gets the six PIRD-OT columns (its head in `config/candidates-by-source-heads.json` has 39 columns and none; only the new Semantic Scholar, DBLP, IEEE and SSRN tabs get them).
- [ ] Header hover notes (added 2026-12-05 on 12 tabs): check the wording of "Why it is a duplicate", "First seen", "Seen before?" and "Peer reviews on MetaROR" (written without seeing a data row); check header fonts and colors after the copy; save the note text in the repo (it exists only in the sheet) so new tabs get the same notes.
- [ ] Search log tab: row heights are all 20 px, so long notes are clipped; set widths and heights by the design rules. The SSRN row has no Without-abstract count. Formatting of rows 2 to 20 was made uniform on 2026-12-05 (Google Sans 11, top, wrap, numbers centered).
- [ ] Two NBER ids still marked 'listed'; Search log row for the first weekly NBER run after 2026-12-08.
- [ ] `screen_core_test.py` was edited but not run; the Perplexity fallback has never been sent live; `recall_estimate.py` has never run on real labels.
- [ ] PICOST code is still used in several `lives_*` scripts (PIRD replaces PICOST for extraction).
- [ ] Check the 522 OpenAlex dissertations (existing combined query, 2023 on) against the ingested tabs; the count run was stopped.
- [ ] 171 files under `pipeline/runs` and `sysrev/dgraph/source/pdfs` could not be read (cloud-evicted, read failed); list them and fetch again.
- [ ] Site checkout `~/Documents/living-synthesis-site`: repaired on 2026-12-05 (broken packs moved to `.git/objects/pack-broken-2026-12-05/`, objects refetched, local `main` fast-forwarded). The local branch `cleanup-read-through` was removed because GitHub no longer serves its commit (closed PR #2). Delete `pack-broken-2026-12-05` once nothing is missing.
- [ ] Artifact tab 'Zenodo and preprint servers', section 2: the note still says the working-paper decision is pending; JP decided to keep both.

## Next week (set 2026-12-05): inferred claims vs. EVDs linking to QUEs directly
Decide how EVDs reach QUEs. Option A: every EVD must sit under a CLM (infer a claim when the paper states none). Option B: allow an EVD to link to a QUE directly. Current model (JP, 2026-12-05): QUE central, CLM supports or refutes QUE, EVD supports or refutes CLM, same-type nodes never link. Until decided, no code changes.
Places that depend on the answer:
- `que_scope.py` lines 52-60 and 68-79 keep EVDs through `answers_QUE` and `supports_EVD` (E1: 12 Mostafa EVDs would show with no CLM; 29 across the three papers have no CLM).
- `que_tier.py` lines 38 and 85 count evidence per question through EVD `answers_QUE`.
- `lives_stages.py` line 238 requires `links_to_question` on primary EVDs.
- `link_orphans.py` repairs EVDs through `answers_QUE`.
- `write_nodes.py` lines 133, 168, 173 write `answers_QUE` and `supports_EVD` on EVD pages.
- `content_verify.py` lines 53-56 and `que_map_to_gsheet.py` lines 57-78 list links by those fields.
- `draft-nodes-v6.md` output format and the extraction prompts (`picost`, `pird-ot`) still emit EVD-to-QUE answers.
- Open: where caveats (CVT) attach; merged QUEs (claims must point to the canonical QUE); 18 E1 EVDs that no claim covers (dataset descriptions, runtime cost, judge checks).
