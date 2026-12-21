---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - DeepSeek-R1 used a post-hoc RoB-2 prompt on 56 clinical trials from systematic reviews and matched human bias ratings on three levels more often (Cohen's kappa 0.585; low-risk F1 score 0.916; accuracy 0.857)."
evd_tier: primary
evd_tier_reason: "Directly evaluates LLM-1 ternary RoB-2 classification accuracy and agreement with human ratings after post-hoc chain-of-thought prompt optimization."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories|CLM C-C1b - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias|CLM C-C2b - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-88fa-79da-9012-dab424f0421e
draftID: E-F7
title: "DeepSeek-R1 improved across the full rating scale"
summary: "DeepSeek-R1 improved across the full rating scale. Primary finding. Accuracy against published human ratings on the three-category RoB-2 domain task rose from 0.829 to 0.857 (Table 1, p. 7; Table 2, p. 8). Cohen’s kappa, which accounts for chance agreement, rose from 0.531 to 0.585 on that task (Table 1, p. 7; Table 2, p. 8)."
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
check_decision_model_score: 0.75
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

DeepSeek-R1 used a post-hoc RoB-2 prompt on 56 clinical trials from systematic reviews and matched human bias ratings on three levels more often (Cohen's kappa 0.585; low-risk F1 score 0.916; accuracy 0.857).

> "LLM-1 0.857 Low risk 0.922 0.910 0.916 0.585 0.586 0.622 (0.545-0.689)"<span class="cite" data-cite="Cheng et al., 2026, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Cheng et al., 2026, p. 8, Results, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 7
> **Caption:** Table 1 of Cheng et al. 2026, the table that the numbers come from.
>
> ![[chengHeadToHeadEvaluationLarge2026-src-table1-p7.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 8
> **Caption:** Table 2 of Cheng et al. 2026, the table that the numbers come from.
>
> ![[chengHeadToHeadEvaluationLarge2026-src-table2-p8.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Ternary Cochrane RoB-2 risk of bias (Low risk, Some concern, High risk) across five domains.
>
> **Outcome measured:** accuracy: Accuracy = 0.857 proportion (PDF page 8); accuracy: MCC = 0.586 none (PDF page 8); consistency: Cohen's kappa = 0.585 none (PDF page 8); consistency: ICC (3,1) = 0.622 none (PDF page 8).
>
> **Index test (AI system):** DeepSeek-R1 (LLM-1), temperature 0, post-hoc chain-of-thought RoB-2 prompt with Domain 2 sub-questions.

### How?

> **Reference test:** Original human RoB-2 domain assessments from the five published systematic reviews.

### When?

> **Timeframe:** Study Oct 2025–Jan 2026; LLM runs completed Dec 2025; DeepSeek-R1 released 2025.05.28.

### Who?

> **Population:** 56 RCTs from five systematic reviews across five clinical fields (published 2022–2025).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size (RCTs) | 56 | RCTs | 5 |
| LLM-1 post-hoc ternary accuracy | 0.857 | proportion | 8 |
| LLM-1 post-hoc ternary MCC | 0.586 | none | 8 |
| LLM-1 post-hoc ternary Cohen's kappa | 0.585 | none | 8 |
| LLM-1 post-hoc ternary ICC | 0.622 | none | 8 |
| LLM-1 post-hoc ternary ICC 95% CI lower | 0.545 | none | 8 |
| LLM-1 post-hoc ternary ICC 95% CI upper | 0.689 | none | 8 |

## Caveats

> [!info] Caveats applying to this evidence

#### Model judgment limits

- [[sysrev/dgraph/caveats/CVT - Overall scores mask missed high-risk judgments|CVT V-V1 - Both models struggled to distinguish some concern from high risk, even with post-hoc prompt refinement.]]: DeepSeek-R1's overall ternary accuracy hides difficulty distinguishing the two elevated risk categories

- [[sysrev/dgraph/caveats/CVT - Complex layouts can hide relevant information|CVT V-V5 - Complex trial report layouts can cause models to miss information needed for risk-of-bias judgments.]]: Revised prompts do not rule out ternary errors caused by incomplete parsing

- [[sysrev/dgraph/caveats/CVT - Clinical judgment remains necessary|CVT V-V7 - Models lack the clinical judgment to tell when inadequate controls or protocol deviations matter.]]: DeepSeek-R1's ternary ratings cannot replace clinical judgment in difficult cases

#### Generalizability of findings

- [[sysrev/dgraph/caveats/CVT - Other appraisal tools remain untested|CVT V-V2 - The study used only Cochrane RoB-2, so performance with other appraisal tools remains untested.]]: The revised ternary result does not establish accuracy with other appraisal tools

- [[sysrev/dgraph/caveats/CVT - Model updates may change the results|CVT V-V3 - Rapid model updates make it uncertain whether later versions will reproduce the observed ratings.]]: A later DeepSeek-R1 version may not reproduce the revised ternary result

#### Reference and validity concerns

- [[sysrev/dgraph/caveats/CVT - Published human ratings are an imperfect reference|CVT V-V4 - Possible misreporting in trial reports means the human reference ratings may be imperfect.]]: The revised ternary score still depends on the quality of the reference ratings

- [[sysrev/dgraph/caveats/CVT - Prior exposure may inflate agreement|CVT V-V6 - Training exposure to the published trials or reviews may have inflated agreement with human ratings.]]: The revised ternary accuracy may partly reflect prior exposure rather than fresh appraisal

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories|CLM C-C1b - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories.]]: DeepSeek-R1 often matched the human ternary ratings with the revised prompts
- [[sysrev/dgraph/claims/CLM - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias|CLM C-C2b - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias.]]: DeepSeek-R1's ternary ratings show agreement with the human reference
- [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]: DeepSeek-R1's ternary results show useful but imperfect agreement with human ratings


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
| `aliases` | EVD - DeepSeek-R1 used a post-hoc RoB-2 prompt on 56 clinical trials from systematic reviews and matched human bias ratings on three levels more often (Cohen's kappa 0.585; low-risk F1 score 0.916; accuracy 0.857). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates LLM-1 ternary RoB-2 classification accuracy and agreement with human ratings after post-hoc chain-of-thought prompt optimization. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories/CLM C-C1b - LLMs with reasoning prompts can achieve high overall accuracy across trial risk-of-bias categories.]]; [[sysrev/dgraph/claims/CLM - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias/CLM C-C2b - LLMs can reach moderate to high agreement with human reviewers on trial risk of bias.]]; [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers/CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-88fa-79da-9012-dab424f0421e |
| `draftID` | E-F7 |
| `title` | DeepSeek-R1 improved across the full rating scale |
| `summary` | DeepSeek-R1 improved across the full rating scale. Primary finding. Accuracy against published human ratings on the three-category RoB-2 domain task rose from 0.829 to 0.857 (Table 1, p. 7; Table 2, p. 8). Cohen’s kappa, which accounts for chance agreement, rose from 0.531 to 0.585 on that task (Table 1, p. 7; Table 2, p. 8). |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.75 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
