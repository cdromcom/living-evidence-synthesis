---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-5 used a post-hoc RoB-2 prompt on 56 clinical trials from systematic reviews and matched human binary ratings more often, but missed more at-risk ratings (F1 score 0.737; accuracy 0.893; sensitivity 0.724)."
evd_tier: primary
evd_tier_reason: "Directly evaluates LLM-2 diagnostic accuracy on Cochrane RoB-2 binary classification after post-hoc chain-of-thought prompt optimization."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns|CLM C-C1a - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-8548-77bc-a5fe-3add880d0ba6
draftID: E-F4
title: "ChatGPT-5 matched more ratings but missed more risks"
summary: "ChatGPT-5 matched more ratings but missed more risks. Primary finding. Against published human RoB-2 domain ratings, low-risk versus at-risk accuracy rose from 0.857 to 0.893 (Table 1, p. 7; Table 2, p. 8). Sensitivity for human at-risk ratings fell from 0.776 to 0.724 (Table 1, p. 7; Table 2, p. 8)."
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
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.77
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

ChatGPT-5 used a post-hoc RoB-2 prompt on 56 clinical trials from systematic reviews and matched human binary ratings more often, but missed more at-risk ratings (F1 score 0.737; accuracy 0.893; sensitivity 0.724).

> "Overall 0.893 (0.851-0.924) 0.724 0.937 0.750 0.929 0.737 0.670"<span class="cite" data-cite="Cheng et al., 2026, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Cheng et al., 2026, p. 8, Results, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-evd-E-F4-quote.png]]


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

> **Diagnosis of interest:** Binary Cochrane RoB-2 risk of bias (Low risk vs At-risk: Some concern or High risk) across five domains.
>
> **Outcome measured:** accuracy: Accuracy = 0.893 proportion (PDF page 8); accuracy: Sensitivity = 0.724 proportion (PDF page 8); accuracy: Specificity = 0.937 proportion (PDF page 8); accuracy: PPV = 0.750 proportion (PDF page 8); accuracy: NPV = 0.929 proportion (PDF page 8); accuracy: F1 score = 0.737 none (PDF page 8); accuracy: MCC = 0.670 none (PDF page 8).
>
> **Index test (AI system):** ChatGPT-5 (LLM-2), temperature 0, post-hoc chain-of-thought RoB-2 prompt with Domain 2 sub-questions.

### How?

> **Reference test:** Original human RoB-2 domain assessments from the five published systematic reviews.

### When?

> **Timeframe:** Study Oct 2025–Jan 2026; LLM runs completed Dec 2025; ChatGPT-5 released 2025.08.08.

### Who?

> **Population:** 56 RCTs from five systematic reviews across five clinical fields (published 2022–2025).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size (RCTs) | 56 | RCTs | 5 |
| LLM-2 post-hoc binary accuracy | 0.893 | proportion | 8 |
| LLM-2 post-hoc binary accuracy 95% CI lower | 0.851 | proportion | 8 |
| LLM-2 post-hoc binary accuracy 95% CI upper | 0.924 | proportion | 8 |
| LLM-2 post-hoc binary sensitivity | 0.724 | proportion | 8 |
| LLM-2 post-hoc binary specificity | 0.937 | proportion | 8 |
| LLM-2 post-hoc binary PPV | 0.750 | proportion | 8 |
| LLM-2 post-hoc binary NPV | 0.929 | proportion | 8 |
| LLM-2 post-hoc binary F1 score | 0.737 | none | 8 |
| LLM-2 post-hoc binary MCC | 0.670 | none | 8 |

## Caveats

> [!info] Caveats applying to this evidence

#### Model judgment limits

- [[sysrev/dgraph/caveats/CVT - Overall scores mask missed high-risk judgments|CVT V-V1 - Both models struggled to distinguish some concern from high risk, even with post-hoc prompt refinement.]]: ChatGPT-5's binary accuracy does not test whether it can separate some concern from high risk

- [[sysrev/dgraph/caveats/CVT - Complex layouts can hide relevant information|CVT V-V5 - Complex trial report layouts can cause models to miss information needed for risk-of-bias judgments.]]: Revised prompts do not rule out binary errors caused by incomplete parsing

- [[sysrev/dgraph/caveats/CVT - Clinical judgment remains necessary|CVT V-V7 - Models lack the clinical judgment to tell when inadequate controls or protocol deviations matter.]]: Strong binary accuracy does not establish that ChatGPT-5 can judge clinically complex cases

#### Generalizability and reproducibility

- [[sysrev/dgraph/caveats/CVT - Other appraisal tools remain untested|CVT V-V2 - The study used only Cochrane RoB-2, so performance with other appraisal tools remains untested.]]: The revised binary result does not establish accuracy with other appraisal tools

- [[sysrev/dgraph/caveats/CVT - Model updates may change the results|CVT V-V3 - Rapid model updates make it uncertain whether later versions will reproduce the observed ratings.]]: A later ChatGPT-5 version may not reproduce the revised binary result

#### Reference validity concerns

- [[sysrev/dgraph/caveats/CVT - Published human ratings are an imperfect reference|CVT V-V4 - Possible misreporting in trial reports means the human reference ratings may be imperfect.]]: The revised binary score still depends on the quality of the reference ratings

- [[sysrev/dgraph/caveats/CVT - Prior exposure may inflate agreement|CVT V-V6 - Training exposure to the published trials or reviews may have inflated agreement with human ratings.]]: The revised binary accuracy may partly reflect prior exposure rather than fresh appraisal

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns|CLM C-C1a - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns.]]: ChatGPT-5 often matched the human binary ratings with the revised prompts
- [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers|CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]]: ChatGPT-5's binary performance shows that it can carry out an initial risk appraisal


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
| `aliases` | EVD - ChatGPT-5 used a post-hoc RoB-2 prompt on 56 clinical trials from systematic reviews and matched human binary ratings more often, but missed more at-risk ratings (F1 score 0.737; accuracy 0.893; sensitivity 0.724). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates LLM-2 diagnostic accuracy on Cochrane RoB-2 binary classification after post-hoc chain-of-thought prompt optimization. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns/CLM C-C1a - LLMs with reasoning prompts can accurately distinguish low-risk trial domains from those with bias concerns.]]; [[sysrev/dgraph/claims/CLM - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers/CLM C-C5 - LLMs can assist with trial risk-of-bias appraisal but should not replace human reviewers.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-8548-77bc-a5fe-3add880d0ba6 |
| `draftID` | E-F4 |
| `title` | ChatGPT-5 matched more ratings but missed more risks |
| `summary` | ChatGPT-5 matched more ratings but missed more risks. Primary finding. Against published human RoB-2 domain ratings, low-risk versus at-risk accuracy rose from 0.857 to 0.893 (Table 1, p. 7; Table 2, p. 8). Sensitivity for human at-risk ratings fell from 0.776 to 0.724 (Table 1, p. 7; Table 2, p. 8). |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.77 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
