# Timing report for 2026-12-05_o1b-m3

2 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 22.9 | 2 | 11.4 |
| quote_check | standard | 0.9 | 2 | 0.4 |
| recheck | batch | 8.0 | 2 | 4.0 |
| adjudicate | batch | 2.0 | 2 | 1.0 |
| checks_vision | standard | 0.7 | 2 | 0.3 |
| checks_opus | standard | 0.7 | 2 | 0.3 |
| draft_r0 | batch | 7.9 | 2 | 4.0 |
| draft_check | batch | 4.5 | 2 | 2.2 |
| draft_rework | standard | 0.5 | 2 | 0.2 |
| question_tier | batch | 1.0 | 2 | 0.5 |
| link_reasons | batch | 2.0 | 2 | 1.0 |
| qs | two raters and an adjudicator | 9.2 | 2 | 4.6 |
| qs_adjudicate | batch | 4.7 | 2 | 2.4 |
| verify_sonnet | standard | 2.2 | 2 | 1.1 |
| **Total of stage times** |  | **67.2** |  | **33.6** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Abdalla-et-al-2023-A-Benchmark-Dataset-to-Distin | src_write | 2026-12-06 20:33 | 2.1 |
| Abdalla-et-al-2023-A-Benchmark-Dataset-to-Distin | src_judge | 2026-12-06 20:32 | 3.4 |
| Abdalla-et-al-2023-A-Benchmark-Dataset-to-Distin | src_local | 2026-12-06 20:35 | 0.3 |
| Abdalla-et-al-2023-A-Benchmark-Dataset-to-Distin | src_paper | 2026-12-06 20:30 | 5.8 |
| Wahle-et-al-2022-How-Large-Language-Models-are-T | src_write | 2026-12-06 20:33 | 2.1 |
| Wahle-et-al-2022-How-Large-Language-Models-are-T | src_judge | 2026-12-06 20:35 | 0.0 |
| Wahle-et-al-2022-How-Large-Language-Models-are-T | src_local | 2026-12-06 20:35 | 0.2 |
| Wahle-et-al-2022-How-Large-Language-Models-are-T | src_paper | 2026-12-06 20:33 | 2.3 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 2.1 |
| src_tools | 4.7 |
| src_sample | 5.1 |
| src_pirdot | 5.1 |
| src_judge | 3.4 |
| src_batch | 21.0 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 21.0 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
