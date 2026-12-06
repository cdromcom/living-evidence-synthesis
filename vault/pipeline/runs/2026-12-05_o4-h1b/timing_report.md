# Timing report for 2026-12-05_o4-h1b

5 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 11.3 | 5 | 2.3 |
| quote_check | standard | 1.8 | 5 | 0.3 |
| recheck | batch | 6.3 | 5 | 1.3 |
| adjudicate | batch | 1.4 | 2 | 0.7 |
| checks_vision | standard | 1.0 | 5 | 0.2 |
| checks_opus | standard | 0.8 | 5 | 0.2 |
| draft_r0 | batch | 2.9 | 5 | 0.6 |
| draft_check | batch | 5.8 | 5 | 1.2 |
| draft_rework | standard | 1.6 | 5 | 0.3 |
| question_tier | batch | 1.1 | 5 | 0.2 |
| link_reasons | batch | 1.7 | 5 | 0.3 |
| qs | two raters and an adjudicator | 18.0 | 5 | 3.6 |
| qs_adjudicate | batch | 3.9 | 5 | 0.8 |
| verify_sonnet | batch | 4.4 | 5 | 0.9 |
| **Total of stage times** |  | **62.0** |  | **12.8** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Jiang-et-al-2024-CONSORT-TM-Text-classification- | src_judge | 2026-12-06 21:17 | 3.1 |
| Jiang-et-al-2024-CONSORT-TM-Text-classification- | src_local | 2026-12-06 21:20 | 0.1 |
| Jiang-et-al-2024-CONSORT-TM-Text-classification- | src_paper | 2026-12-06 21:17 | 3.2 |
| Jiang-et-al-2025-SPIRIT-CONSORT-TM-a-corpus-for- | src_judge | 2026-12-06 21:17 | 3.1 |
| Jiang-et-al-2025-SPIRIT-CONSORT-TM-a-corpus-for- | src_local | 2026-12-06 21:20 | 0.1 |
| Jiang-et-al-2025-SPIRIT-CONSORT-TM-a-corpus-for- | src_paper | 2026-12-06 21:17 | 3.1 |
| Jiang-et-al-2026-SPIRIT-CONSORT-ELM-Element-Leve | src_judge | 2026-12-06 21:17 | 3.1 |
| Jiang-et-al-2026-SPIRIT-CONSORT-ELM-Element-Leve | src_local | 2026-12-06 21:20 | 0.1 |
| Jiang-et-al-2026-SPIRIT-CONSORT-ELM-Element-Leve | src_paper | 2026-12-06 21:17 | 3.2 |
| Kataoka-et-al-2025-Large-language-models-for-aut | src_judge | 2026-12-06 21:17 | 3.1 |
| Kataoka-et-al-2025-Large-language-models-for-aut | src_local | 2026-12-06 21:20 | 0.1 |
| Kataoka-et-al-2025-Large-language-models-for-aut | src_paper | 2026-12-06 21:17 | 3.1 |
| Spiero-et-al-2026-Using-large-language-models-fo | src_judge | 2026-12-06 21:17 | 3.1 |
| Spiero-et-al-2026-Using-large-language-models-fo | src_local | 2026-12-06 21:20 | 0.1 |
| Spiero-et-al-2026-Using-large-language-models-fo | src_paper | 2026-12-06 21:17 | 3.2 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 13.6 |
| src_tools | 5.8 |
| src_sample | 5.1 |
| src_pirdot | 6.1 |
| src_judge | 3.1 |
| src_batch | 14.8 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 14.8 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
