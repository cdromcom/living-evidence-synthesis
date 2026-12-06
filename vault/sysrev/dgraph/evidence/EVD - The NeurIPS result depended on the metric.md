---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GAR> led GAR and a historical human benchmark in predicting acceptance for 1,000 NeurIPS 2023 research reports, but GAR trailed humans on balanced accuracy (balanced accuracy: 0.68 vs. 0.64 vs. 0.66; F1 score: 0.62 vs. 0.61 vs. 0.49)."
evd_tier: primary
evd_tier_reason: "Reports acceptance prediction performance on the NeurIPS benchmark against human and LLM comparators."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-0241-7bc8-9e36-bc93d033a443
draftID: E-F5
title: "The NeurIPS result depended on the metric"
summary: "The NeurIPS result depended on the metric. For NeurIPS acceptance, balanced accuracy, which weights accepted and rejected classes equally, was 0.68 with the cutoff, 0.64 without it, and 0.66 historically for humans (Table 3, p. 12). Acceptance F1 was 0.62 with the cutoff, 0.61 without it, and 0.49 for that human benchmark (Table 3, p. 12)."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/bougieGenerativeAdversarialReviews2024a"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/high-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/score-and-decision-prediction"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "12"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.82
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
taskType: "Score and decision prediction"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Evidence

GAR> led GAR and a historical human benchmark in predicting acceptance for 1,000 NeurIPS 2023 research reports, but GAR trailed humans on balanced accuracy (balanced accuracy: 0.68 vs. 0.64 vs. 0.66; F1 score: 0.62 vs. 0.61 vs. 0.49).

> "GAR> 0.68±0.05 0.62±0.05 0.71±0.04 0.67±0.06 0.70±0.05 0.69±0.05"<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 12, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 12, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F5-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 12
> **Caption:** Table 3 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table3-p12.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Retrospective acceptance prediction benchmark averaged over 20 independent runs.
>
> **Outcome measured:** Balanced Accuracy and F1 score for acceptance prediction.
>
> **Tools or models:** GAR and GAR> (powered by GPT-4o-mini).

### How?

> **Comparison:** Human* (NeurIPS 2021 consistency benchmark), Random Decision, Always Reject, AI-Scientist, OpenReviewer, ReviewerGPT, AI-Review.

### When?

> **Timeframe:** NeurIPS 2023 submissions (human comparator from 2021).

### Who?

> **Population:** 1,000 NeurIPS 2023 papers.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size | 1,000 | papers | 12 |
| GAR> Balanced Acc | 0.68±0.05 | Balanced Accuracy | 12 |
| GAR> F1 Score | 0.62±0.05 | F1 score | 12 |
| GAR Balanced Acc | 0.64±0.05 | Balanced Accuracy | 12 |
| GAR F1 Score | 0.61±0.04 | F1 score | 12 |
| Human* Balanced Acc | 0.66 | Balanced Accuracy | 12 |
| Human* F1 Score | 0.49 | F1 score | 12 |
| AI-Review Balanced Acc | 0.59±0.04 | Balanced Accuracy | 12 |
| AI-Review F1 Score | 0.49±0.05 | F1 score | 12 |
| AI-Scientist Balanced Acc | 0.58±0.04 | Balanced Accuracy | 12 |
| AI-Scientist F1 Score | 0.51±0.06 | F1 score | 12 |
| ReviewerGPT Balanced Acc | 0.41±0.06 | Balanced Accuracy | 12 |
| ReviewerGPT F1 Score | 0.40±0.05 | F1 score | 12 |
| OpenReviewer Balanced Acc | 0.39±0.05 | Balanced Accuracy | 12 |
| OpenReviewer F1 Score | 0.39±0.04 | F1 score | 12 |
| Random Decision Balanced Acc | 0.50 | Balanced Accuracy | 12 |
| Random Decision F1 Score | 0.33 | F1 score | 12 |
| Always Reject Balanced Acc | 0.50 | Balanced Accuracy | 12 |
| Always Reject F1 Score | 0.00 | F1 score | 12 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Fairness was not tested directly|CVT V-V2 - Training-data bias can skew GAR evaluations against some research fields or authors.]]
- [[sysrev/dgraph/caveats/CVT - Prior exposure could affect the results|CVT V-V3 - The LLMs may have seen the benchmark papers during training, which could skew their evaluations.]]
- [[sysrev/dgraph/caveats/CVT - Memory covers a limited set of reports|CVT V-V4 - GAR starts with a limited set of papers in memory, which may restrict the range and depth of references its reviewers can draw on.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/6465968d0d6e.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 07:20 | `picost-v7.md` (not in a git repository) | `responses/153bc194ee7b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 07:37 | `recheck-v2.md` (not in a git repository) | `responses/0aa7be47c55d.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 07:40 | `adjudicate-v2.md` (not in a git repository) | `responses/3da311431d50.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/6a98dafeff13.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/25b24ce2a09f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 07:46 | `draft-nodes-v4.md` (not in a git repository) | `responses/917527a7eea5.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-11-28 07:49 | `draft-nodes-v4.md` (not in a git repository) | `responses/c77c3721d187.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GAR> led GAR and a historical human benchmark in predicting acceptance for 1,000 NeurIPS 2023 research reports, but GAR trailed humans on balanced accuracy (balanced accuracy: 0.68 vs. 0.64 vs. 0.66; F1 score: 0.62 vs. 0.61 vs. 0.49). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports acceptance prediction performance on the NeurIPS benchmark against human and LLM comparators. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports/QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-0241-7bc8-9e36-bc93d033a443 |
| `draftID` | E-F5 |
| `title` | The NeurIPS result depended on the metric |
| `summary` | The NeurIPS result depended on the metric. For NeurIPS acceptance, balanced accuracy, which weights accepted and rejected classes equally, was 0.68 with the cutoff, 0.64 without it, and 0.66 historically for humans (Table 3, p. 12). Acceptance F1 was 0.62 with the cutoff, 0.61 without it, and 0.49 for that human benchmark (Table 3, p. 12). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 12 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Score and decision prediction |

</details>
