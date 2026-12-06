# Timing report for 2026-12-05_e1-novelty

3 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 17.0 | 3 | 5.7 |
| picost_cut1 | batch | 5.9 | 3 | 2.0 |
| quote_check | standard | 1.1 | 3 | 0.4 |
| recheck | batch | 4.8 | 3 | 1.6 |
| adjudicate | batch | 2.1 | 2 | 1.1 |
| checks_vision | standard | 0.6 | 3 | 0.2 |
| checks_opus | standard | 0.3 | 3 | 0.1 |
| draft_r0 | batch | 4.8 | 3 | 1.6 |
| draft_check | batch | 6.5 | 3 | 2.2 |
| draft_rework | standard | 1.7 | 3 | 0.6 |
| question_tier | batch | 2.1 | 3 | 0.7 |
| link_reasons | batch | 0.0 | 3 | 0.0 |
| qs | two raters and an adjudicator | 5.2 | 3 | 1.7 |
| qs_adjudicate | batch | 2.2 | 3 | 0.8 |
| verify_sonnet | standard | 1.4 | 3 | 0.5 |
| **Total of stage times** |  | **55.7** |  | **18.9** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Mostafa-et-al-2026-Novelty-Reviewer-A-Large-Scal | src_write | 2026-12-06 01:26 | 2.7 |
| Mostafa-et-al-2026-Novelty-Reviewer-A-Large-Scal | src_judge | 2026-12-06 01:26 | 3.1 |
| Mostafa-et-al-2026-Novelty-Reviewer-A-Large-Scal | src_local | 2026-12-06 01:29 | 0.3 |
| Mostafa-et-al-2026-Novelty-Reviewer-A-Large-Scal | src_paper | 2026-12-06 01:23 | 6.1 |
| Wu-et-al-2026-NovBench-Evaluating-Large-Language | src_write | 2026-12-06 01:26 | 2.7 |
| Wu-et-al-2026-NovBench-Evaluating-Large-Language | src_judge | 2026-12-06 01:26 | 3.1 |
| Wu-et-al-2026-NovBench-Evaluating-Large-Language | src_local | 2026-12-06 01:29 | 0.2 |
| Wu-et-al-2026-NovBench-Evaluating-Large-Language | src_paper | 2026-12-06 01:23 | 6.1 |
| Zhang-et-al-2026-NovGauge-A-Fine-Grained-Benchma | src_write | 2026-12-06 01:26 | 2.7 |
| Zhang-et-al-2026-NovGauge-A-Fine-Grained-Benchma | src_judge | 2026-12-06 01:26 | 3.1 |
| Zhang-et-al-2026-NovGauge-A-Fine-Grained-Benchma | src_local | 2026-12-06 01:29 | 0.3 |
| Zhang-et-al-2026-NovGauge-A-Fine-Grained-Benchma | src_paper | 2026-12-06 01:23 | 6.2 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 2.7 |
| src_tools | 2.0 |
| src_judge | 3.1 |
| src_batch | 8.7 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 8.7 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
