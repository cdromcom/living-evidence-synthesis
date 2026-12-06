---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores and raised the others' (GPT-4o F1 score without vs. with cutoff: 0.71-0.73 vs. 0.68-0.71)."
evd_tier: secondary
evd_tier_reason: "Sensitivity analysis evaluating GAR's acceptance prediction accuracy across five proprietary and open-weight foundation LLMs."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction|EVD E-F4 · A fixed cutoff improved acceptance prediction]]"
  - "[[sysrev/dgraph/evidence/EVD - The NeurIPS result depended on the metric|EVD E-F5 · The NeurIPS result depended on the metric]]"
  - "[[sysrev/dgraph/evidence/EVD - Cutoff GAR led on both ICLR metrics|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]"
  - "[[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores|EVD E-F7 · The cutoff raised ICLR acceptance scores]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-2f2a-7dcb-97ed-b9ec5a21b88f
draftID: E-F18
title: "The cutoff hurt the strongest backend"
summary: "The cutoff hurt the strongest backend. For acceptance prediction, GPT-4o led the tested backends and scored 0.71 to 0.73 F1 without the cutoff, versus 0.68 to 0.71 with it (Table 9, p. 17). The other tested backends improved with the cutoff (Table 9, p. 17)."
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
page: "17"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.72
check_writing_rules: "numbers not on the extraction card: -0.71, -0.73"
check_review_status: "questions linked through its parent evidence"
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

GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores and raised the others' (GPT-4o F1 score without vs. with cutoff: 0.71-0.73 vs. 0.68-0.71).

> "While GPT-4o exhibits significantly higher F1-score scores (t-test p < 0.05), GPT-4o-mini achieves similar performance but with a lower inference time."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 17, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 17
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 17, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F18-quote.png]]


> [!grounding]- Grounding screenshot: Table 9, p. 17
> **Caption:** Table 9 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table9-p17.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Model-backend sensitivity benchmark averaged over 20 independent runs.
>
> **Outcome measured:** Balanced Accuracy and F1 score for acceptance prediction.
>
> **Tools or models:** GAR and GAR> backed by GPT-4o, GPT-4o-mini, Mistral-7b Instruct, Llama-3.1 (8b), and Llama-3.1 (70b).

### How?

> **Comparison:** Cross-model comparison among the five foundation LLM backends (vanilla GAR vs threshold-based GAR>).

### When?

> **Timeframe:** Submissions from ICLR 2022, ICLR 2023, and NeurIPS 2023.

### Who?

> **Population:** 3,000 papers (1,000 each from NeurIPS 23, ICLR 22, and ICLR 23).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size per dataset | 1,000 | papers | 17 |
| GPT-4o t-test p-value for F1 | < 0.05 | p-value | 17 |
| GPT-4o NeurIPS Balanced Acc | 0.73 ± 0.03 | Balanced Accuracy | 17 |
| GPT-4o NeurIPS F1 | 0.71 ± 0.03 | F1 score | 17 |
| GPT-4o ICLR 22 Balanced Acc | 0.75 ± 0.03 | Balanced Accuracy | 17 |
| GPT-4o ICLR 22 F1 | 0.72 ± 0.03 | F1 score | 17 |
| GPT-4o ICLR 23 Balanced Acc | 0.74 ± 0.03 | Balanced Accuracy | 17 |
| GPT-4o ICLR 23 F1 | 0.73 ± 0.03 | F1 score | 17 |
| GPT-4o> NeurIPS Balanced Acc | 0.70 ± 0.03 | Balanced Accuracy | 17 |
| GPT-4o> NeurIPS F1 | 0.68 ± 0.03 | F1 score | 17 |
| GPT-4o> ICLR 22 Balanced Acc | 0.73 ± 0.03 | Balanced Accuracy | 17 |
| GPT-4o> ICLR 22 F1 | 0.70 ± 0.03 | F1 score | 17 |
| GPT-4o> ICLR 23 Balanced Acc | 0.72 ± 0.03 | Balanced Accuracy | 17 |
| GPT-4o> ICLR 23 F1 | 0.71 ± 0.03 | F1 score | 17 |
| GPT-4o-mini> NeurIPS Balanced Acc | 0.68±0.05 | Balanced Accuracy | 17 |
| GPT-4o-mini> NeurIPS F1 | 0.62±0.05 | F1 score | 17 |
| GPT-4o-mini> ICLR 22 Balanced Acc | 0.71±0.04 | Balanced Accuracy | 17 |
| GPT-4o-mini> ICLR 22 F1 | 0.67±0.06 | F1 score | 17 |
| GPT-4o-mini> ICLR 23 Balanced Acc | 0.70±0.05 | Balanced Accuracy | 17 |
| GPT-4o-mini> ICLR 23 F1 | 0.69±0.05 | F1 score | 17 |
| Llama-3.1 (70b)> NeurIPS Balanced Acc | 0.67 ± 0.04 | Balanced Accuracy | 17 |
| Llama-3.1 (70b)> NeurIPS F1 | 0.65 ± 0.04 | F1 score | 17 |
| Llama-3.1 (70b)> ICLR 22 Balanced Acc | 0.69 ± 0.04 | Balanced Accuracy | 17 |
| Llama-3.1 (70b)> ICLR 22 F1 | 0.67 ± 0.03 | F1 score | 17 |
| Llama-3.1 (70b)> ICLR 23 Balanced Acc | 0.70 ± 0.05 | Balanced Accuracy | 17 |
| Llama-3.1 (70b)> ICLR 23 F1 | 0.68 ± 0.06 | F1 score | 17 |
| Mistral-7b Instruct> NeurIPS Balanced Acc | 0.66 ± 0.05 | Balanced Accuracy | 17 |
| Mistral-7b Instruct> NeurIPS F1 | 0.64 ± 0.04 | F1 score | 17 |
| Mistral-7b Instruct> ICLR 22 Balanced Acc | 0.68 ± 0.04 | Balanced Accuracy | 17 |
| Mistral-7b Instruct> ICLR 22 F1 | 0.66 ± 0.04 | F1 score | 17 |
| Mistral-7b Instruct> ICLR 23 Balanced Acc | 0.69 ± 0.05 | Balanced Accuracy | 17 |
| Mistral-7b Instruct> ICLR 23 F1 | 0.67 ± 0.05 | F1 score | 17 |
| Llama-3.1 (8b)> NeurIPS Balanced Acc | 0.61 ± 0.04 | Balanced Accuracy | 17 |
| Llama-3.1 (8b)> NeurIPS F1 | 0.59 ± 0.05 | F1 score | 17 |
| Llama-3.1 (8b)> ICLR 22 Balanced Acc | 0.63 ± 0.05 | Balanced Accuracy | 17 |
| Llama-3.1 (8b)> ICLR 22 F1 | 0.61 ± 0.05 | F1 score | 17 |
| Llama-3.1 (8b)> ICLR 23 Balanced Acc | 0.64 ± 0.04 | Balanced Accuracy | 17 |
| Llama-3.1 (8b)> ICLR 23 F1 | 0.62 ± 0.05 | F1 score | 17 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Prior exposure could affect the results|CVT V-V3 - The LLMs may have seen the benchmark papers during training, which could skew their evaluations.]]
- [[sysrev/dgraph/caveats/CVT - Backend choice affects performance|CVT V-V7 - The tested open-weight models produced slightly lower-quality reviews than proprietary models such as GPT-4o.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM agents can predict conference acceptance decisions|CLM C-C1b - LLM agents can predict conference acceptance decisions.]]
- [[sysrev/dgraph/claims/CLM - LLM-generated reviews can approach human review quality|CLM C-C2 - LLM-generated reviews can approach human review quality.]]
- [[sysrev/dgraph/claims/CLM - LLM review agents work with both proprietary and open-weight models|CLM C-C3 - LLM review agents work with both proprietary and open-weight models.]]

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
| `aliases` | EVD - GPT-4o led all tested GAR models in predicting acceptance at NeurIPS and ICLR, but a fixed cutoff lowered its scores and raised the others' (GPT-4o F1 score without vs. with cutoff: 0.71-0.73 vs. 0.68-0.71). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Sensitivity analysis evaluating GAR's acceptance prediction accuracy across five proprietary and open-weight foundation LLMs. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports/QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction/EVD E-F4 · A fixed cutoff improved acceptance prediction]]; [[sysrev/dgraph/evidence/EVD - The NeurIPS result depended on the metric/EVD E-F5 · The NeurIPS result depended on the metric]]; [[sysrev/dgraph/evidence/EVD - Cutoff GAR led on both ICLR metrics/EVD E-F6 · Cutoff GAR led on both ICLR metrics]]; [[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores/EVD E-F7 · The cutoff raised ICLR acceptance scores]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-2f2a-7dcb-97ed-b9ec5a21b88f |
| `draftID` | E-F18 |
| `title` | The cutoff hurt the strongest backend |
| `summary` | The cutoff hurt the strongest backend. For acceptance prediction, GPT-4o led the tested backends and scored 0.71 to 0.73 F1 without the cutoff, versus 0.68 to 0.71 with it (Table 9, p. 17). The other tested backends improved with the cutoff (Table 9, p. 17). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 17 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.72 |
| `check_writing_rules` | numbers not on the extraction card: -0.71, -0.73 |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Score and decision prediction |

</details>
