# AI disclosure

| Item | Detail |
| --- | --- |
| Model name | Claude Sonnet 5.5 (Anthropic) |
| Model ID | `claude-sonnet-5-5` |
| Version | Sonnet 5.5, as served by the Anthropic API on the date of access; no finer version string is exposed |
| Interface | Claude Code (command-line tool), session `018V3GVoeJtxS7ohnR3WQZHq` |
| Date of access | 2026-12-08 |
| What the AI did | Called the Figshare API, ran the weekly v4 Boolean matcher on the results, screened the new matches with Sonnet 5.5 (batch), wrote the Google Sheet tab, and wrote this note. |
| Use of the output | JP reads this note to record that Figshare added little. The screening decisions in the sheet tab have not been validated by JP. |
| Limits | Abstracts were not read by the AI. 382 of 5,013 candidate records could not be downloaded and are not counted. The Figshare search was by AI terms only (concept 1), so papers worded differently were not found. Cost figures are estimates from token counts, not invoices. |

User prompts, in order:

> does figshare include many preprints? smoke test its API then check for the number of file types (counts per contribution type)

> let's focus on preprints, theses, and conference contributions in Figshare. We'll want to check to see how many benchmarking experiment on AI-assisted research evaluation we can find (use the boolean search strings used in the preprint searches in the weekly runs workflow)

> screen with Sonnet 5.5 of just he matches and create a tab for the gsheet for me to examine and validate

> nevermind, I don't need figshare in the LIVES pipeline, as it doesn't have what I'm loooking for. But make a note somewhere in an .md of these results (separate file) so I can later note how useless it was.

---

# Figshare test results (2026-12-08)

Decision: Figshare is not part of the LIVES-DP pipeline (JP, 2026-12-08). The route I had started to add (`preprint_weekly.py`, the email table and the tab mapping) was removed again; the selftest passes without it (240 passed, 0 failed).

## What was tested

1. API smoke test: `api.figshare.com/v2` needs no key. `item_types` returns 12 types, and `articles/search` returns records. The search stops after 10,000 results per query.
2. Items published 2026-11-08 to 2026-12-08, by contribution type: preprint 2,439; thesis 3,528; online resource 3,456; media 1,575; conference contribution 1,020; software 610; presentation 449; book 295; poster 169. Figure, dataset and journal contribution each went over the 10,000 cap, so they were not counted exactly.
3. One-time download of preprints, theses and conference contributions published from 2023-01-01 to 2026-12-08. I searched each of the 22 AI terms of concept 1 of the v4 Boolean strings (no wildcards), per type, then read each record's description and ran the weekly local matcher (the 11 v4 queries, title and abstract).

| Type | Candidates found by AI-term search | Downloaded | Matched the v4 queries |
| --- | --- | --- | --- |
| preprint | 1,268 | 1,208 | 124 |
| thesis | 1,828 | 1,628 | 71 |
| conference contribution | 1,917 | 1,795 | 49 |
| Total | 5,013 | 4,631 | 244 |

Of the 244 matches, 59 mention a research-evaluation phrase (peer review, research assessment, manuscript, systematic review and similar). Most of those are still off topic, such as reviews of AI in education or healthcare, and security papers. The on-topic ones were few: SafeReview and "Justice in Judgment" (CISPA, LLM-assisted peer review, listed as both preprint and conference paper), PeerCheck (conference contribution), "AI and Reviewer Matching in Research Funding", "Artisan: Agentic Artifact Evaluation", and two papers on scientific verification and reproducibility.

## Sonnet 5.5 screening

- 95 of the 244 matches were already in the sheet from other sources (duplicates, not written again).
- The other 149 were screened in one batch (23:32:56 to 23:36:32, about 3.5 minutes; cost estimate USD 0.67): 1 include, 7 maybe, 141 exclude.
- Include: "Artisan: Agentic Artifact Evaluation". Maybes: "An Investigation of Large Language Models in Japanese Academic Report Writing", "Behavioral Success Without Internalization", "A General Inductive Proof of Hadwiger's Conjecture Using Boundary Constraints with Deep Verification Report By ChatGPT", "Meaning in the Reader: How Language Models Assemble Scientific Assessments", "Multimodal AI Code Assistants for the Next Generation of Software Development", "AI Methods for Science: Neural Modeling and Language Model Agents", "ATIBA Replication Package".
- Sheet tab (rows 2 to 150): https://docs.google.com/spreadsheets/d/1-HYOPTTPEb67lKQMMCco2hplE_DNNLs4_XGpRq1JChs/edit?gid=944335622 ("Candidates by source: Figshare"). It was left in the sheet for JP to examine; nothing in the pipeline writes to it any more.

## Weekly window check

A dry run of the route for one week (2026-12-01 to 2026-12-08, 230 requests, 161 seconds) fetched 164 candidates. 10 matched the Boolean queries, and all 10 were already seen from other sources, so a weekly Figshare route would have added 0 new records that week.

## Files

- Local only (not in the repository): `~/.claude/jobs/3bfd9c9d/tmp/fig/` holds `hits.json` (all 244 matches) and `core_hits.json` (the 59 with a research-evaluation phrase).
- Changed files were restored from their `.pre-figshare` backups; the backups remain next to the scripts.
