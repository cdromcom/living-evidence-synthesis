---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human reviews than between human reviews (means: 3.67 vs. 3.05 points; standard deviations: 1.58 vs. 1.56)."
evd_tier: primary
evd_tier_reason: "Measures content alignment between LLM and human reviews via overlapping review summary points."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]"
supports_EVD:
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22515-fe81-7e25-a704-ff8c2c698867
draftID: E-F15
title: "GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human reviews than between human reviews (means: 3.67 vs. 3.05 points; standard deviations: 1.58 vs. 1.56)."
summary: "The model found more shared points with humans. The model matched an average of 3.67 points between model and human reviews, compared with 3.05 between human reviews (Appendix I, p. unnumbered). The same model wrote the automated reviews and judged which points matched."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/evd"
  - "paper/tyserAIDrivenReviewSystems2024"
page: "29"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.87
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

## Description

> "The average overlap between human reviewers and the LLM is 3.67, with a standard deviation of 1.58, which is higher than the human-human average, suggesting that the LLM often aligns better with multiple points raised by human reviewers." (Tyser et al., 2024, p. 29, Appendix I)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 29
> **Caption:** The quote from Tyser et al., 2024, p. 29, Appendix I, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F15-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Automated content overlap comparison. **Outcome measured:** Mean and standard deviation of overlapping review summary points. **Tools or models:** GPT-4 generated reviews summarized and compared by GPT-4.

### How?

> **Comparison:** Human-human review summary point overlap. **Timeframe:** Not reported.

### Who?

> **Population:** Academic papers with multiple human reviews and an LLM review (sample size not reported).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human-LLM mean overlapping points | 3.67 | points | 29 |
| Human-LLM overlapping points SD | 1.58 | SD | 29 |
| Human-human mean overlapping points | 3.05 | points | 29 |
| Human-human overlapping points SD | 1.56 | SD | 29 |
| Maximum human-LLM overlapping points | 6 | points | 29 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - LLM evaluators can favor the first option or a longer review regardless of quality|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]
- [[sysrev/dgraph/caveats/CVT - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons|CLM C-C1 - LLM-generated reviews aligned well with human reviews in both blind human evaluations and automated GPT-4 comparisons.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 02:44 | `picost-v7.md` (not in a git repository) | `responses/556fbb073a89.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 02:55 | `recheck-v2.md` (not in a git repository) | `responses/90be713e0665.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 02:57 | `adjudicate-v2.md` (not in a git repository) | `responses/78b8ae1d93bf.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/6ffbd0af1dce.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/e349e3011a78.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:03 | `draft-nodes-v4.md` (not in a git repository) | `responses/372c619b3558.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/7d4f7bd1036f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/146a8d9d69aa.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
