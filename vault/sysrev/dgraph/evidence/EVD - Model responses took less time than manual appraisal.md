---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - DeepSeek-R1 and ChatGPT-5 assessed bias with RoB-2 in 56 clinical trials from systematic reviews and typically finished faster than human raters (most runs within 60 seconds; mean savings 954.4 vs. 956.1 seconds per trial, respectively)."
evd_tier: primary
evd_tier_reason: "Directly evaluates time efficiency of LLM-based RoB-2 assessment against manual expert evaluators."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers|CLM C-C3 - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-960f-74d1-a38e-d8d1e940771e
draftID: E-F10
title: "Model responses took less time than manual appraisal"
summary: "Model responses took less time than manual appraisal. Primary finding. Most model RoB-2 assessments finished within 60 seconds, about 16 minutes faster per trial on average than manual appraisal (Section 3.6, p. 9). The timing comparison did not measure the full workflow with human verification."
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
page: "9"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.87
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

DeepSeek-R1 and ChatGPT-5 assessed bias with RoB-2 in 56 clinical trials from systematic reviews and typically finished faster than human raters (most runs within 60 seconds; mean savings 954.4 vs. 956.1 seconds per trial, respectively).

> "As shown in Figure 4(A), the vast majority of LLMs’ processing times fell within 60 seconds, saving approximately 16 minutes on average compared to manual assessment (Figure 4(B))."<span class="cite" data-cite="Cheng et al., 2026, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Cheng et al., 2026, p. 9, Results, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-evd-E-F10-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Evaluation processing time for complete five-domain Cochrane RoB-2 assessment per RCT.
>
> **Outcome measured:** time: Mean time saved per RCT (DeepSeek-R1) = 954.4 seconds (PDF page 10); time: Mean time saved per RCT (ChatGPT-5) = 956.1 seconds (PDF page 10); time: Approximate mean time saved per RCT (both LLMs) = 16 minutes (PDF page 9).
>
> **Index test (AI system):** DeepSeek-R1 (LLM-1) and ChatGPT-5 (LLM-2) timed from prompt submission to complete formatted output table.

### How?

> **Reference test:** Two medically trained human evaluators (WXY and PL) timed from initial review to completed RoB-2 assessment.

### When?

> **Timeframe:** Study Oct 2025–Jan 2026; LLM runs completed Dec 2025, human timing Jan 2026.

### Who?

> **Population:** 56 RCTs from five systematic reviews across five clinical fields (published 2022–2025).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size (RCTs) | 56 | RCTs | 9 |
| LLM processing time threshold for vast majority of trials | 60 | seconds | 9 |
| LLM-1 mean time saved per RCT | 954.4 | seconds | 10 |
| LLM-2 mean time saved per RCT | 956.1 | seconds | 10 |
| Approximate mean time saved per RCT | 16 | minutes | 9 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers|CLM C-C3 - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers.]]: The average time per trial was shorter for model processing than for manual evaluation
- [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]: Shorter processing times make the models practical as appraisal aids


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
| `aliases` | EVD - DeepSeek-R1 and ChatGPT-5 assessed bias with RoB-2 in 56 clinical trials from systematic reviews and typically finished faster than human raters (most runs within 60 seconds; mean savings 954.4 vs. 956.1 seconds per trial, respectively). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates time efficiency of LLM-based RoB-2 assessment against manual expert evaluators. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers/CLM C-C3 - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers.]]; [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers/CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-960f-74d1-a38e-d8d1e940771e |
| `draftID` | E-F10 |
| `title` | Model responses took less time than manual appraisal |
| `summary` | Model responses took less time than manual appraisal. Primary finding. Most model RoB-2 assessments finished within 60 seconds, about 16 minutes faster per trial on average than manual appraisal (Section 3.6, p. 9). The timing comparison did not measure the full workflow with human verification. |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 9 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
