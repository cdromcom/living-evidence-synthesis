---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - DeepSeek-R1 and ChatGPT-5 appraised 56 clinical trials with RoB-2 faster than manual reviewers (time per trial: 14.8-112.9 seconds and 8.6-99.3 seconds vs. 5-30 minutes)."
evd_tier: secondary
evd_tier_reason: "Provides per-trial timing ranges across the 56 RCTs to contextualize the average 16-minute time savings."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers|CLM C-C3 - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-9d8b-7f78-b74d-c5bc9fa2b82f
draftID: E-F21
title: "Even the slowest model response was faster"
summary: "Even the slowest model response was faster. Secondary finding. The slowest RoB-2 assessment took 112.9 seconds for DeepSeek-R1 and 99.3 seconds for ChatGPT-5 (Table S10, p. 38; Table S10, p. 25). The fastest manual RoB-2 assessment took 5 minutes (Table S10, p. 59)."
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
page: "62"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "numbers not on the extraction card: -112.9, -30, -99.3"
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

DeepSeek-R1 and ChatGPT-5 appraised 56 clinical trials with RoB-2 faster than manual reviewers (time per trial: 14.8-112.9 seconds and 8.6-99.3 seconds vs. 5-30 minutes).

> "42 ThailandDPP 2019 112.9s 22.8s 23min"<span class="cite" data-cite="Cheng et al., 2026, p. 62, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 62
> **Caption:** The quote from Cheng et al., 2026, p. 62, Results, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-evd-E-F21-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Minimum and maximum per-RCT RoB-2 assessment durations.
>
> **Outcome measured:** time: Minimum manual time per RCT = 5 minutes (PDF page 59); time: Maximum manual time per RCT = 30 minutes (PDF page 60); time: Minimum LLM-1 time per RCT = 14.8 seconds (PDF page 60); time: Maximum LLM-1 time per RCT = 112.9 seconds (PDF page 62); time: Minimum LLM-2 time per RCT = 8.6 seconds (PDF page 63); time: Maximum LLM-2 time per RCT = 99.3 seconds (PDF page 61).
>
> **Index test (AI system):** DeepSeek-R1 (LLM-1) and ChatGPT-5 (LLM-2) per-RCT processing times.

### How?

> **Reference test:** Two medically trained human investigators' averaged manual RoB-2 evaluation time per RCT.

### When?

> **Timeframe:** Study Oct 2025–Jan 2026; LLM runs completed Dec 2025, human timing Jan 2026.

### Who?

> **Population:** 56 individual RCTs from five systematic reviews (Supplement, Table S10).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size (RCTs) | 56 | RCTs | 63 |
| Minimum manual evaluation time | 5 | minutes | 59 |
| Maximum manual evaluation time | 30 | minutes | 60 |
| Minimum LLM-1 time | 14.8 | seconds | 60 |
| Maximum LLM-1 time | 112.9 | seconds | 62 |
| Minimum LLM-2 time | 8.6 | seconds | 63 |
| Maximum LLM-2 time | 99.3 | seconds | 61 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers|CLM C-C3 - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers.]]: The per-trial ranges show a clear separation between model and manual assessment times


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
| `aliases` | EVD - DeepSeek-R1 and ChatGPT-5 appraised 56 clinical trials with RoB-2 faster than manual reviewers (time per trial: 14.8-112.9 seconds and 8.6-99.3 seconds vs. 5-30 minutes). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides per-trial timing ranges across the 56 RCTs to contextualize the average 16-minute time savings. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers/CLM C-C3 - LLMs can complete trial risk-of-bias assessments substantially faster than manual reviewers.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-9d8b-7f78-b74d-c5bc9fa2b82f |
| `draftID` | E-F21 |
| `title` | Even the slowest model response was faster |
| `summary` | Even the slowest model response was faster. Secondary finding. The slowest RoB-2 assessment took 112.9 seconds for DeepSeek-R1 and 99.3 seconds for ChatGPT-5 (Table S10, p. 38; Table S10, p. 25). The fastest manual RoB-2 assessment took 5 minutes (Table S10, p. 59). |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 62 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | numbers not on the extraction card: -112.9, -30, -99.3 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
