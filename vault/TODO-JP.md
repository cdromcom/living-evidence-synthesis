---
author: Claude Sonnet 5.5, for JP
created: 2026-11-29
updated: 2026-11-29
page_type: todo
---

# TODO for JP (written 2026-11-29, end of session)

Everything below is open. Items with a sheet link need your decisions there; I read the sheets when you say you are done. Repo: https://github.com/cdromcom/living-evidence-synthesis (the repo TODO.md has the older list).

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
- Steps: (1) three-model embedding with the 27 SRC-page seeds (TL;DR, question, methods; run with LIVES_SEED_MODE=src), no text caps; 13,204 of 38,328 older texts were cut at 2,000 characters before, estimated 6 to 9 hours of re-embedding; (2) Haiku 5.5 batch screen on the full title and abstract (llm_abstract_screen.py, about $2.12 for all 38,328, estimate); (3) rerank, replace each tab only after checking your labels in S:T, update Search log, Analysis and ABOUT.
- The arXiv tab is the template. The weekly job on 2026-12-08 still defaults to title-only seeds unless LIVES_SEED_MODE=src is set.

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
- Drive: "SysRev LLMApp (LIVES)" with subfolders 01 to 06 and 99 Archive; claim quote screenshots in `06 Screenshots/<run>/<paper>/claims/`.

## Screening sheet rules (2026-12-02)
- Open items are listed in `pipeline/docs/screening/LOG-sheet-rules-2026-12-02.md` (533 vs 529 rows, Search log counts, Seed papers 28/27/29, Analysis section D vs G headline, weekly job and AI-tells script not yet run with the new code).

## Daily pipeline-flow reminder (set 2026-12-02)
- [ ] End of each day: Claude reminds JP to think about the flow of data across the pipeline (sources, screening tabs, Analysis, vault, repo) and lists that day's manual edits that are not scripted yet.
- [ ] Start of each day: Claude lists unscripted manual steps from this file and proposes scripting them so the pipeline runs end to end.
- [ ] Later: run the weekly job end to end with the new steps (2026-12-08 14:00) and check that dropdowns, seed labels and fills survive the Drive upload and sheet copy.
- [ ] Compare `ai_tells_screen.py` output with the AI-tells scores already in columns S and T of the Elicit tab (same 140 rows), then run a control on abstracts from before November 2022.
- [ ] Decide whether Analysis section D should show the section G (year gate, Option A) values.
