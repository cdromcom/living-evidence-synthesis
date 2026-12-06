# Timing report for 2026-12-05_o1a-e3

3 paper(s). Minutes unless stated.

## Extract and rate (pipeline stages, whole batch)

| Stage | Mode | Minutes | Papers in the stage | Share per paper |
| --- | --- | --- | --- | --- |
| picost | batch | 19.5 | 3 | 6.5 |
| picost_cut1 | batch | 7.7 | 3 | 2.6 |
| quote_check | standard | 0.9 | 3 | 0.3 |
| recheck | batch | 4.5 | 3 | 1.5 |
| adjudicate | batch | 1.9 | 3 | 0.7 |
| checks_vision | standard | 0.4 | 3 | 0.1 |
| checks_opus | standard | 0.3 | 3 | 0.1 |
| draft_r0 | batch | 4.5 | 3 | 1.5 |
| draft_check | batch | 4.5 | 3 | 1.5 |
| draft_rework | standard | 0.7 | 3 | 0.2 |
| question_tier | batch | 1.4 | 3 | 0.5 |
| link_reasons | batch | 1.0 | 3 | 0.3 |
| qs | two raters and an adjudicator | 10.6 | 3 | 3.5 |
| qs_adjudicate | batch | 5.7 | 3 | 1.9 |
| verify_sonnet | standard | 1.8 | 3 | 0.6 |
| **Total of stage times** |  | **65.6** |  | **21.9** |

A batch stage covers all its papers at once, so the share per paper is the stage time divided by the papers in that stage. A stage log that was merged from a resumed run lists stages of several sessions.

## Publish (SRC page, review sheet, screenshots)

### Per paper

| Paper | Step | Started (UTC) | Minutes |
| --- | --- | --- | --- |
| Brian-et-al-2026-Large-language-models-detect-me | src_write | 2026-12-06 20:45 | 2.8 |
| Brian-et-al-2026-Large-language-models-detect-me | src_judge | 2026-12-06 20:45 | 3.4 |
| Brian-et-al-2026-Large-language-models-detect-me | src_local | 2026-12-06 20:48 | 0.1 |
| Brian-et-al-2026-Large-language-models-detect-me | src_paper | 2026-12-06 20:42 | 6.3 |
| Tu-et-al-2026-PaperAudit-Bench-Benchmarking-Erro | src_write | 2026-12-06 20:45 | 2.8 |
| Tu-et-al-2026-PaperAudit-Bench-Benchmarking-Erro | src_judge | 2026-12-06 20:45 | 3.4 |
| Tu-et-al-2026-PaperAudit-Bench-Benchmarking-Erro | src_local | 2026-12-06 20:48 | 0.4 |
| Tu-et-al-2026-PaperAudit-Bench-Benchmarking-Erro | src_paper | 2026-12-06 20:42 | 6.5 |
| Xi-et-al-2025-FLAWS-A-Benchmark-for-Error-Identi | src_write | 2026-12-06 20:46 | 2.8 |
| Xi-et-al-2025-FLAWS-A-Benchmark-for-Error-Identi | src_judge | 2026-12-06 20:45 | 3.4 |
| Xi-et-al-2025-FLAWS-A-Benchmark-for-Error-Identi | src_local | 2026-12-06 20:48 | 0.3 |
| Xi-et-al-2025-FLAWS-A-Benchmark-for-Error-Identi | src_paper | 2026-12-06 20:42 | 6.5 |

### Per batch (the whole run)

| Step | Minutes |
| --- | --- |
| src_write | 2.8 |
| src_tools | 5.1 |
| src_sample | 5.1 |
| src_pirdot | 5.4 |
| src_judge | 3.4 |
| src_batch | 22.7 |

Publish total (SRC batch, sheet and screenshot steps, whole run): 22.7 minutes. Per-paper rows for src_write and src_judge show the same shared wait for every paper in the batch, so they are not added up.
