---
author: Claude Sonnet 5.5, for JP
created: 2026-11-29
updated: 2026-11-29
page_type: todo
---

# TODO for JP (written 2026-11-29, end of session)

Everything below is open. Items with a sheet link need your decisions there; I read the sheets when you say you are done. Repo: https://github.com/cdromcom/living-evidence-synthesis (the repo TODO.md has the older list).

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
