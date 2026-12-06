---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - DeepSeek-R1 and ChatGPT-5 appraised 56 clinical trials with revised RoB-2 prompts and matched humans best for low risk (F1 score: low risk 0.916 vs. 0.933; some concern 0.648 vs. 0.667; high risk 0.571 vs. 0.500)."
evd_tier: secondary
evd_tier_reason: "Quantifies the per-class failure mode showing high accuracy on Low-risk domains but low recall on High-risk and moderate performance on Some-concern ratings."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-9d51-77f9-a884-cd2663f1dbaa
draftID: E-F18
title: "Models matched human low-risk ratings most often"
summary: "Models matched human low-risk ratings most often. Secondary finding. Against human RoB-2 domain ratings, F1, which balances precision and recall, was higher for low risk than for some concerns or high risk (Table 2, p. 8). High-risk recall, the share of human high-risk ratings detected, was 0.444 for DeepSeek-R1 and 0.333 for ChatGPT-5 (Table 2, p. 8)."
source: "[[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]"
citekey: chengHeadToHeadEvaluationLarge2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/evd"
  - "paper/chengHeadToHeadEvaluationLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "8"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.68
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 80pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]

## Evidence

DeepSeek-R1 and ChatGPT-5 appraised 56 clinical trials with revised RoB-2 prompts and matched humans best for low risk (F1 score: low risk 0.916 vs. 0.933; some concern 0.648 vs. 0.667; high risk 0.571 vs. 0.500).

> "High risk 0.800 0.444 0.571"<span class="cite" data-cite="Cheng et al., 2026, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Cheng et al., 2026, p. 8, Results, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-evd-E-F18-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 8
> **Caption:** Table 2 of Cheng et al. 2026, the table that the numbers come from.
>
> ![[chengHeadToHeadEvaluationLarge2026-src-table2-p8.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Class-specific Cochrane RoB-2 risk ratings (Low risk, Some concern, High risk).
>
> **Outcome measured:** accuracy: Low risk F1 score (LLM-1) = 0.916 none (PDF page 8); accuracy: Some concern F1 score (LLM-1) = 0.648 none (PDF page 8); accuracy: High risk Precision (LLM-1) = 0.800 proportion (PDF page 8); accuracy: High risk Recall (LLM-1) = 0.444 proportion (PDF page 8); accuracy: High risk F1 score (LLM-1) = 0.571 none (PDF page 8); accuracy: Low risk F1 score (LLM-2) = 0.933 none (PDF page 8); accuracy: Some concern F1 score (LLM-2) = 0.667 none (PDF page 8); accuracy: High risk Precision (LLM-2) = 1.000 proportion (PDF page 8); accuracy: High risk Recall (LLM-2) = 0.333 proportion (PDF page 8); accuracy: High risk F1 score (LLM-2) = 0.500 none (PDF page 8).
>
> **Index test (AI system):** DeepSeek-R1 (LLM-1) and ChatGPT-5 (LLM-2) with post-hoc chain-of-thought RoB-2 prompts.

### How?

> **Reference test:** Original human RoB-2 ternary domain assessments from the five systematic reviews.

### When?

> **Timeframe:** Study Oct 2025–Jan 2026; LLM runs completed Dec 2025; DeepSeek-R1 2025.05.28, ChatGPT-5 2025.08.08.

### Who?

> **Population:** 56 RCTs from five systematic reviews across five clinical fields (published 2022–2025).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| LLM-1 Low risk precision | 0.922 | proportion | 8 |
| LLM-1 Low risk recall | 0.910 | proportion | 8 |
| LLM-1 Low risk F1 | 0.916 | none | 8 |
| LLM-2 Low risk precision | 0.929 | proportion | 8 |
| LLM-2 Low risk recall | 0.937 | proportion | 8 |
| LLM-2 Low risk F1 | 0.933 | none | 8 |
| LLM-1 Some concern F1 | 0.648 | none | 8 |
| LLM-2 Some concern F1 | 0.667 | none | 8 |
| LLM-1 High risk precision | 0.800 | proportion | 8 |
| LLM-1 High risk recall | 0.444 | proportion | 8 |
| LLM-1 High risk F1 | 0.571 | none | 8 |
| LLM-2 High risk precision | 1.000 | proportion | 8 |
| LLM-2 High risk recall | 0.333 | proportion | 8 |
| LLM-2 High risk F1 | 0.500 | none | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Overall scores mask missed high-risk judgments|CVT V-V1 - Both models struggled to distinguish some concern from high risk, even with post-hoc prompt refinement.]]: The uneven class scores show that strong low-risk performance does not extend to high risk
- [[sysrev/dgraph/caveats/CVT - Clinical judgment remains necessary|CVT V-V7 - Models lack the clinical judgment to tell when inadequate controls or protocol deviations matter.]]: Low-risk classification scores do not establish that the models can judge nuanced high-risk cases

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]: Weak performance on high-risk ratings shows why human oversight remains necessary


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/95b0715a9c85.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/dae59d2c3d10.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/d880cc98e93d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/855a928f9adc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/76c0e609db65.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/c8fdeb748bdb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/314a02fed8b6.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/57f56a957955.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d62f11671efc.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/ff6bd1041228.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/aefb668b1103.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:28 | `caption-verify-v1.md` (not in a git repository) | `responses/b7d7d58879fd.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-06_o5b-h2a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - DeepSeek-R1 and ChatGPT-5 appraised 56 clinical trials with revised RoB-2 prompts and matched humans best for low risk (F1 score: low risk 0.916 vs. 0.933; some concern 0.648 vs. 0.667; high risk 0.571 vs. 0.500). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies the per-class failure mode showing high accuracy on Low-risk domains but low recall on High-risk and moderate performance on Some-concern ratings. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers/CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-9d51-77f9-a884-cd2663f1dbaa |
| `draftID` | E-F18 |
| `title` | Models matched human low-risk ratings most often |
| `summary` | Models matched human low-risk ratings most often. Secondary finding. Against human RoB-2 domain ratings, F1, which balances precision and recall, was higher for low risk than for some concerns or high risk (Table 2, p. 8). High-risk recall, the share of human high-risk ratings detected, was 0.444 for DeepSeek-R1 and 0.333 for ChatGPT-5 (Table 2, p. 8). |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.68 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
