# Timing report for 2026-12-05_o2-e4a

5 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 12.2 | 5 | 2.4 |
| quote_check | standard | 1.6 | 5 | 0.3 |
| recheck | batch | 3.8 | 5 | 0.8 |
| adjudicate | batch | 1.7 | 2 | 0.9 |
| checks_vision | standard | 0.8 | 5 | 0.2 |
| checks_opus | standard | 0.3 | 5 | 0.1 |
| draft_r0 | batch | 2.5 | 5 | 0.5 |
| draft_check | batch | 4.1 | 5 | 0.8 |
| draft_rework | standard | 1.2 | 5 | 0.2 |
| question_tier | batch | 1.7 | 5 | 0.3 |
| link_reasons | batch | 1.7 | 5 | 0.3 |
| qs | two raters and an adjudicator | 17.5 | 5 | 3.5 |
| qs_adjudicate | batch | 3.4 | 5 | 0.7 |
| verify_sonnet | batch | 8.8 | 5 | 1.8 |
| **Total of stage times** |  | **61.4** |  | **12.8** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Alvarez-et-al-2024-Zero-shot-Scientific-Claim-Ve | src_judge | 2026-12-06 21:13 | 3.4 |
| Alvarez-et-al-2024-Zero-shot-Scientific-Claim-Ve | src_local | 2026-12-06 21:16 | 0.0 |
| Alvarez-et-al-2024-Zero-shot-Scientific-Claim-Ve | src_paper | 2026-12-06 21:13 | 3.5 |
| Javaji-et-al-2025-Can-AI-Validate-Science-Benchm | src_judge | 2026-12-06 21:13 | 3.4 |
| Javaji-et-al-2025-Can-AI-Validate-Science-Benchm | src_local | 2026-12-06 21:16 | 0.1 |
| Javaji-et-al-2025-Can-AI-Validate-Science-Benchm | src_paper | 2026-12-06 21:13 | 3.5 |
| Ko-et-al-2026-Can-LLMs-Reliably-Identify-Causal- | src_judge | 2026-12-06 21:13 | 3.4 |
| Ko-et-al-2026-Can-LLMs-Reliably-Identify-Causal- | src_local | 2026-12-06 21:16 | 0.1 |
| Ko-et-al-2026-Can-LLMs-Reliably-Identify-Causal- | src_paper | 2026-12-06 21:13 | 3.5 |
| Koechli-et-al-2026-Large-Language-Models-for-Sup | src_judge | 2026-12-06 21:13 | 3.4 |
| Koechli-et-al-2026-Large-Language-Models-for-Sup | src_local | 2026-12-06 21:16 | 0.0 |
| Koechli-et-al-2026-Large-Language-Models-for-Sup | src_paper | 2026-12-06 21:13 | 3.5 |
| Lal-et-al-2025-MuSciClaims-Multimodal-Scientific | src_judge | 2026-12-06 21:13 | 3.4 |
| Lal-et-al-2025-MuSciClaims-Multimodal-Scientific | src_local | 2026-12-06 21:15 | 1.4 |
| Lal-et-al-2025-MuSciClaims-Multimodal-Scientific | src_paper | 2026-12-06 21:12 | 4.8 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 3.4 |
| src_tools | 5.1 |
| src_sample | 5.4 |
| src_pirdot | 5.1 |
| src_judge | 3.4 |
| src_batch | 11.5 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 11.5 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
