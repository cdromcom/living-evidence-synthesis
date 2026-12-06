# Timing report for 2026-12-05_o6-h2b

5 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 15.3 | 5 | 3.1 |
| quote_check | standard | 1.8 | 5 | 0.4 |
| recheck | batch | 7.0 | 5 | 1.4 |
| adjudicate | batch | 2.2 | 4 | 0.6 |
| checks_vision | standard | 1.1 | 5 | 0.2 |
| checks_opus | standard | 0.5 | 5 | 0.1 |
| draft_r0 | batch | 11.7 | 5 | 2.3 |
| draft_check | batch | 25.0 | 5 | 5.0 |
| draft_rework | standard | 1.2 | 5 | 0.2 |
| question_tier | batch | 0.0 | 5 | 0.0 |
| link_reasons | batch | 1.7 | 5 | 0.3 |
| qs | two raters and an adjudicator | 12.1 | 5 | 2.4 |
| qs_adjudicate | batch | 3.7 | 5 | 0.7 |
| verify_sonnet | batch | 6.4 | 5 | 1.3 |
| **Total of stage times** |  | **89.7** |  | **18.1** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Nyrhi-et-al-2026-Large-language-models-for-risk- | src_judge | 2026-12-06 21:17 | 3.4 |
| Nyrhi-et-al-2026-Large-language-models-for-risk- | src_local | 2026-12-06 21:20 | 0.1 |
| Nyrhi-et-al-2026-Large-language-models-for-risk- | src_paper | 2026-12-06 21:17 | 3.5 |
| Okeke-et-al-2026-Comparative-performance-of-larg | src_judge | 2026-12-06 21:17 | 3.4 |
| Okeke-et-al-2026-Comparative-performance-of-larg | src_local | 2026-12-06 21:20 | 0.2 |
| Okeke-et-al-2026-Comparative-performance-of-larg | src_paper | 2026-12-06 21:17 | 3.6 |
| Pitre-et-al-2023-ChatGPT-for-assessing-risk-of-b | src_judge | 2026-12-06 21:17 | 3.4 |
| Pitre-et-al-2023-ChatGPT-for-assessing-risk-of-b | src_local | 2026-12-06 21:21 | 0.1 |
| Pitre-et-al-2023-ChatGPT-for-assessing-risk-of-b | src_paper | 2026-12-06 21:17 | 3.5 |
| Shereefdeen-et-al-2025-A-Pilot-Study-on-Generati | src_judge | 2026-12-06 21:17 | 3.4 |
| Shereefdeen-et-al-2025-A-Pilot-Study-on-Generati | src_local | 2026-12-06 21:20 | 0.2 |
| Shereefdeen-et-al-2025-A-Pilot-Study-on-Generati | src_paper | 2026-12-06 21:17 | 3.6 |
| Zhang-et-al-2025-Large-Language-Models-for-Full- | src_judge | 2026-12-06 21:17 | 3.4 |
| Zhang-et-al-2025-Large-Language-Models-for-Full- | src_local | 2026-12-06 21:21 | 0.1 |
| Zhang-et-al-2025-Large-Language-Models-for-Full- | src_paper | 2026-12-06 21:17 | 3.5 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 11.9 |
| src_tools | 5.1 |
| src_sample | 5.8 |
| src_pirdot | 5.4 |
| src_judge | 3.4 |
| src_batch | 15.3 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 15.3 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
