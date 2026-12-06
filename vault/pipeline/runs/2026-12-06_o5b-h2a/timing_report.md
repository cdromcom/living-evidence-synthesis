# Timing report for 2026-12-06_o5b-h2a

4 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 10.4 | 4 | 2.6 |
| quote_check | standard | 1.4 | 4 | 0.3 |
| recheck | batch | 3.7 | 4 | 0.9 |
| adjudicate | batch | 1.2 | 4 | 0.3 |
| checks_vision | standard | 0.7 | 4 | 0.2 |
| checks_opus | standard | 0.3 | 4 | 0.1 |
| draft_r0 | batch | 19.1 | 4 | 4.8 |
| draft_check | batch | 7.2 | 4 | 1.8 |
| draft_rework | standard | 0.8 | 4 | 0.2 |
| question_tier | batch | 2.1 | 4 | 0.5 |
| link_reasons | batch | 1.7 | 4 | 0.4 |
| qs | two raters and an adjudicator | 20.2 | 4 | 5.0 |
| qs_adjudicate | batch | 2.3 | 4 | 0.6 |
| verify_sonnet | batch | 5.0 | 4 | 1.3 |
| **Total of stage times** |  | **76.0** |  | **19.0** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Adam-et-al-2026-Large-Language-Model-Risk-of-Bia | src_write | 2026-12-06 20:46 | 2.1 |
| Adam-et-al-2026-Large-Language-Model-Risk-of-Bia | src_judge | 2026-12-06 20:45 | 3.4 |
| Adam-et-al-2026-Large-Language-Model-Risk-of-Bia | src_local | 2026-12-06 20:48 | 0.3 |
| Adam-et-al-2026-Large-Language-Model-Risk-of-Bia | src_paper | 2026-12-06 20:42 | 5.8 |
| Cheng-et-al-2026-Head-to-head-evaluation-of-larg | src_write | 2026-12-06 20:46 | 2.1 |
| Cheng-et-al-2026-Head-to-head-evaluation-of-larg | src_judge | 2026-12-06 20:45 | 3.4 |
| Cheng-et-al-2026-Head-to-head-evaluation-of-larg | src_local | 2026-12-06 20:48 | 0.2 |
| Cheng-et-al-2026-Head-to-head-evaluation-of-larg | src_paper | 2026-12-06 20:43 | 5.7 |
| Forero-et-al-2025-Automated-analyses-of-risk-of- | src_write | 2026-12-06 20:46 | 2.1 |
| Forero-et-al-2025-Automated-analyses-of-risk-of- | src_judge | 2026-12-06 20:45 | 3.4 |
| Forero-et-al-2025-Automated-analyses-of-risk-of- | src_local | 2026-12-06 20:48 | 0.1 |
| Forero-et-al-2025-Automated-analyses-of-risk-of- | src_paper | 2026-12-06 20:43 | 5.6 |
| Lettner-et-al-2026-A-new-peer-reviewer-Comparing | src_write | 2026-12-06 20:46 | 2.1 |
| Lettner-et-al-2026-A-new-peer-reviewer-Comparing | src_judge | 2026-12-06 20:45 | 3.4 |
| Lettner-et-al-2026-A-new-peer-reviewer-Comparing | src_local | 2026-12-06 20:48 | 0.2 |
| Lettner-et-al-2026-A-new-peer-reviewer-Comparing | src_paper | 2026-12-06 20:43 | 5.7 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 2.1 |
| src_tools | 5.8 |
| src_sample | 5.4 |
| src_pirdot | 5.1 |
| src_judge | 3.4 |
| src_batch | 22.6 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 22.6 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
