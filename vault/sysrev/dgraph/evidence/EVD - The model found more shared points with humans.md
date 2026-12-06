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
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22515-fe81-7e25-a704-ff8c2c698867
draftID: E-F15
title: "The model found more shared points with humans"
summary: "The model found more shared points with humans. The model matched an average of 3.67 points between model and human reviews, compared with 3.05 between human reviews (Appendix I, p. 29). The same model wrote the automated reviews and judged which points matched."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/evd"
  - "paper/tyserAIDrivenReviewSystems2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/review-generation-and-recommendation"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "29"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.87
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
taskType: "Review generation and recommendation"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

## Evidence

GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human reviews than between human reviews (means: 3.67 vs. 3.05 points; standard deviations: 1.58 vs. 1.56).

> "The average overlap between human reviewers and the LLM is 3.67, with a standard deviation of 1.58, which is higher than the human-human average, suggesting that the LLM often aligns better with multiple points raised by human reviewers."<span class="cite" data-cite="Tyser et al., 2024, p. 29, Appendix I">1</span>

> [!grounding]- Grounding screenshot: quote, p. 29
> **Caption:** The quote from Tyser et al., 2024, p. 29, Appendix I, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F15-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Automated content overlap comparison.
>
> **Outcome measured:** Mean and standard deviation of overlapping review summary points.
>
> **Tools or models:** GPT-4 generated reviews summarized and compared by GPT-4.

### How?

> **Comparison:** Human-human review summary point overlap.

### When?

> **Timeframe:** Not reported.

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

- [[sysrev/dgraph/caveats/CVT - Order and length can sway judges|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]: GPT-4 matching of summary points may be affected by judge biases
- [[sysrev/dgraph/caveats/CVT - Model-only review introduces further risks|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]]: LLM-based matching of review points is subject to bias risks

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in automated LLM comparison|CLM C-C1b - LLM reviews align well with human reviews in automated LLM comparison.]]: Higher overlap with human reviewers supports alignment claim

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]: Overlap in review summary points compares LLM-human with human-human content similarity, a quality comparison
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]: Higher overlap with human reviewers suggests the LLM raises similar points as humans


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 to 2026-11-30 · not yet human-checked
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
> | qt_eval_a1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:08 | `que-tier-v1.md` (not in a git repository) | `responses/a19040180781.txt` |
> | qt_eval_a2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:12 | `que-tier-v1.md` (not in a git repository) | `responses/f513345780cc.txt` |
> | qt_eval_b1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:17 | `que-tier-v2.md` (not in a git repository) | `responses/319957c1f4df.txt` |
> | qt_eval_b2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:21 | `que-tier-v2.md` (not in a git repository) | `responses/314823546f21.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-30 08:54 | `link-reasons-v1.md` (not in a git repository) | `responses/0827b278d870.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-4 matching summary points in reviews of research reports found more overlap between its own reviews and human reviews than between human reviews (means: 3.67 vs. 3.05 points; standard deviations: 1.58 vs. 1.56). |
| `evd_tier` | primary |
| `evd_tier_reason` | Measures content alignment between LLM and human reviews via overlapping review summary points. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]; [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports/QUE Q-Q6 - How well can LLMs review research reports]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22515-fe81-7e25-a704-ff8c2c698867 |
| `draftID` | E-F15 |
| `title` | The model found more shared points with humans |
| `summary` | The model found more shared points with humans. The model matched an average of 3.67 points between model and human reviews, compared with 3.05 between human reviews (Appendix I, p. 29). The same model wrote the automated reviews and judged which points matched. |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 29 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Review generation and recommendation |

</details>
