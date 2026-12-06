---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GAR> used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset, beating AI-Scientist and a historical human benchmark (mean F1 score: 0.66 vs. 0.54 vs. 0.49)."
evd_tier: primary
evd_tier_reason: "Directly answers acceptance prediction accuracy overall across the three conference benchmarks against human and LLM baselines."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-fdc9-7eed-a64e-f97dd5216320
draftID: E-F4
title: "A fixed cutoff improved acceptance prediction"
summary: "A fixed cutoff improved acceptance prediction. The authors tested a score cutoff of 6 against an agent that synthesized the reviews (Section 5.3, p. 12). For acceptance prediction, mean F1, which balances precision and recall, was 0.66 for cutoff GAR, 0.54 for AI-Scientist, and 0.49 for the historical human benchmark (Section 5.3, p. 11)."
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
page: "11"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.73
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

GAR> used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset, beating AI-Scientist and a historical human benchmark (mean F1 score: 0.66 vs. 0.54 vs. 0.49).

> "Our method outperforms previous state-of-the-art methods, including AI-Scientist (0.54) with an average f1 score of 0.66."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 11, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 11
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 11, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Retrospective multi-conference acceptance prediction benchmark averaged over 20 independent runs.
>
> **Outcome measured:** Average F1 score and statistical significance for manuscript acceptance prediction.
>
> **Tools or models:** GAR and threshold-based GAR> (powered by GPT-4o-mini, decision threshold at score 6).

### How?

> **Comparison:** Human consistency benchmark (Beygelzimer et al., 2021), AI-Scientist, OpenReviewer, ReviewerGPT, AI-Review, Random Decision, Always Reject.

### When?

> **Timeframe:** Submissions from ICLR 2022, ICLR 2023, and NeurIPS 2023.

### Who?

> **Population:** 3,000 research papers (1,000 each from NeurIPS 23, ICLR 22, and ICLR 23 submissions).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Test set size per dataset | 1,000 | papers | 11 |
| GAR> decision threshold score | 6 | score (1-10 scale) | 12 |
| GAR> average F1 score | 0.66 | F1 score | 11 |
| AI-Scientist average F1 score | 0.54 | F1 score | 11 |
| Human benchmark F1 score | 0.49 | F1 score | 11 |
| Confidence level for paired t-test | 95 | % | 11 |
| Paired t-test p-value vs human F1 | < 0.002 | p-value | 12 |
| Student's t-test p-value vs baselines | < 0.05 | p-value | 12 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Fairness was not tested directly|CVT V-V2 - Training-data bias can skew GAR evaluations against some research fields or authors.]]
- [[sysrev/dgraph/caveats/CVT - Prior exposure could affect the results|CVT V-V3 - The LLMs may have seen the benchmark papers during training, which could skew their evaluations.]]
- [[sysrev/dgraph/caveats/CVT - Memory covers a limited set of reports|CVT V-V4 - GAR starts with a limited set of papers in memory, which may restrict the range and depth of references its reviewers can draw on.]]
- [[sysrev/dgraph/caveats/CVT - Humans still need to oversee reviews|CVT V-V6 - LLM-generated reviews can supplement human feedback but still need human oversight and should not replace reviewers.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM agents can predict conference acceptance decisions|CLM C-C1b - LLM agents can predict conference acceptance decisions.]]
- [[sysrev/dgraph/claims/CLM - LLM-generated reviews can approach human review quality|CLM C-C2 - LLM-generated reviews can approach human review quality.]]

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
| `aliases` | EVD - GAR> used a score threshold of 6 to predict acceptance for 1,000 research reports per NeurIPS and ICLR dataset, beating AI-Scientist and a historical human benchmark (mean F1 score: 0.66 vs. 0.54 vs. 0.49). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers acceptance prediction accuracy overall across the three conference benchmarks against human and LLM baselines. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports/QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22514-fdc9-7eed-a64e-f97dd5216320 |
| `draftID` | E-F4 |
| `title` | A fixed cutoff improved acceptance prediction |
| `summary` | A fixed cutoff improved acceptance prediction. The authors tested a score cutoff of 6 against an agent that synthesized the reviews (Section 5.3, p. 12). For acceptance prediction, mean F1, which balances precision and recall, was 0.66 for cutoff GAR, 0.54 for AI-Scientist, and 0.49 for the historical human benchmark (Section 5.3, p. 11). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 11 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.73 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Score and decision prediction |

</details>
