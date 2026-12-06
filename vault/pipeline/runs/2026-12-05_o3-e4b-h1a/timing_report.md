# Timing report for 2026-12-05_o3-e4b-h1a

5 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 20.0 | 5 | 4.0 |
| picost_cut1 | batch | 4.5 | 5 | 0.9 |
| quote_check | standard | 1.9 | 5 | 0.4 |
| recheck | batch | 4.0 | 5 | 0.8 |
| adjudicate | batch | 2.2 | 3 | 0.8 |
| checks_vision | standard | 0.7 | 5 | 0.1 |
| checks_opus | standard | 0.6 | 5 | 0.1 |
| draft_r0 | batch | 26.9 | 5 | 5.4 |
| draft_check | batch | 24.9 | 5 | 5.0 |
| draft_check_cut1 | batch | 4.2 | 5 | 0.8 |
| draft_rework | standard | 0.8 | 5 | 0.2 |
| question_tier | batch | 2.4 | 5 | 0.5 |
| link_reasons | batch | 1.7 | 5 | 0.3 |
| qs | two raters and an adjudicator | 9.5 | 5 | 1.9 |
| qs_adjudicate | batch | 2.3 | 5 | 0.5 |
| verify_sonnet | batch | 13.9 | 5 | 2.8 |
| **Total of stage times** |  | **120.5** |  | **24.4** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Wadden-et-al-2020-Fact-or-Fiction-Verifying-Scie | src_write | 2026-12-06 20:46 | 2.5 |
| Wadden-et-al-2020-Fact-or-Fiction-Verifying-Scie | src_judge | 2026-12-06 20:45 | 2.8 |
| Wadden-et-al-2020-Fact-or-Fiction-Verifying-Scie | src_local | 2026-12-06 20:48 | 0.3 |
| Wadden-et-al-2020-Fact-or-Fiction-Verifying-Scie | src_paper | 2026-12-06 20:43 | 5.5 |
| Wadden-et-al-2022-SciFact-Open-Towards-open-doma | src_write | 2026-12-06 20:46 | 2.5 |
| Wadden-et-al-2022-SciFact-Open-Towards-open-doma | src_judge | 2026-12-06 20:45 | 2.8 |
| Wadden-et-al-2022-SciFact-Open-Towards-open-doma | src_local | 2026-12-06 20:48 | 0.2 |
| Wadden-et-al-2022-SciFact-Open-Towards-open-doma | src_paper | 2026-12-06 20:43 | 5.4 |
| Chen-et-al-2025-AutoReporter-Development-and-val | src_write | 2026-12-06 20:46 | 2.5 |
| Chen-et-al-2025-AutoReporter-Development-and-val | src_judge | 2026-12-06 20:45 | 2.8 |
| Chen-et-al-2025-AutoReporter-Development-and-val | src_local | 2026-12-06 20:48 | 0.1 |
| Chen-et-al-2025-AutoReporter-Development-and-val | src_paper | 2026-12-06 20:43 | 5.4 |
| Cummins-et-al-2026-Automating-clinical-trial-out | src_write | 2026-12-06 20:46 | 2.5 |
| Cummins-et-al-2026-Automating-clinical-trial-out | src_judge | 2026-12-06 20:45 | 2.8 |
| Cummins-et-al-2026-Automating-clinical-trial-out | src_local | 2026-12-06 20:48 | 0.1 |
| Cummins-et-al-2026-Automating-clinical-trial-out | src_paper | 2026-12-06 20:43 | 5.3 |
| Goldberg-et-al-2024-Usefulness-of-LLMs-as-an-Aut | src_write | 2026-12-06 20:46 | 2.5 |
| Goldberg-et-al-2024-Usefulness-of-LLMs-as-an-Aut | src_judge | 2026-12-06 20:46 | 2.8 |
| Goldberg-et-al-2024-Usefulness-of-LLMs-as-an-Aut | src_local | 2026-12-06 20:48 | 0.2 |
| Goldberg-et-al-2024-Usefulness-of-LLMs-as-an-Aut | src_paper | 2026-12-06 20:43 | 5.4 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 2.5 |
| src_tools | 5.1 |
| src_sample | 5.4 |
| src_pirdot | 5.8 |
| src_judge | 2.8 |
| src_batch | 22.7 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 22.7 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
