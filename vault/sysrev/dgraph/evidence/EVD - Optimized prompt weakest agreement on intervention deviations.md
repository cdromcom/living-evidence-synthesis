---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 appraised health intervention trials with RoB 2.0 and an optimized prompt, agreeing least with Cochrane reviewers on bias from deviations from intended treatment (weighted kappa = 0.11; 95% CI: -0.11 to 0.33)."
evd_tier: primary
evd_tier_reason: "Directly measures ChatGPT-4 agreement with Cochrane reviewers on deviations from intended intervention using the optimized prompt."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment|CLM C-C1 - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail|CLM C-C2 - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5e-291a-7cdf-9199-ae65dcb4e4f7
draftID: E-F7
title: "Optimized prompt: weakest agreement on intervention deviations"
summary: "Optimized prompt: weakest agreement on intervention deviations. Primary result. Against Cochrane ratings, weighted kappa for bias from intervention deviations was 0.11, with a 95% CI of −0.11 to 0.33 (Table 3, p. 16)."
source: "[[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]"
citekey: pitreChatGPTAssessingRisk2023
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/pitreChatGPTAssessingRisk2023"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/low-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "16"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 75pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]

## Evidence

ChatGPT-4 appraised health intervention trials with RoB 2.0 and an optimized prompt, agreeing least with Cochrane reviewers on bias from deviations from intended treatment (weighted kappa = 0.11; 95% CI: -0.11 to 0.33).

> "Risk of bias due to deviations from the intended intervention 0.11 (-0.11, 0.33) 0.12 (-0.12, 0.37) 0.12 (-0.13, 0.36)"<span class="cite" data-cite="Pitre et al., 2023, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Pitre et al., 2023, p. 16, Results, highlighted on the page.
>
> ![[pitreChatGPTAssessingRisk2023-evd-E-F7-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Risk of bias due to deviations from intended intervention (low, some concerns, high) using Cochrane RoB 2.0..
>
> **Outcome measured:** consistency: Weighted kappa = 0.11 none (PDF page 16).
>
> **Index test (AI system):** ChatGPT-4 (paid web interface) with AskYourPDF plugin, RoB 2.0 guidance PDF, trial PDF, protocol/registration PDF (if available), and optimized prompt in unique chats..

### How?

> **Reference test:** Consensus-based RoB 2.0 judgments (low, some concerns, high) by two Cochrane systematic reviewers..

### When?

> **Timeframe:** Reviews published 2022–2023 (up to August 2023; Abstract states October 2023); ChatGPT-4 run over two weeks in September–October 2023 (model snapshot date not reported)..

### Who?

> **Population:** 157 English-language parallel randomized trials (first reported outcome each) from 34 Cochrane systematic reviews of health interventions..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Weighted kappa (deviations from intended intervention, optimized prompt) | 0.11 | none | 16 |
| 95% CI lower bound | -0.11 | none | 16 |
| 95% CI upper bound | 0.33 | none | 16 |

## Caveats

> [!info] Caveats applying to this evidence

#### Reference standard reliability

- [[sysrev/dgraph/caveats/CVT - Agreement is not accuracy|CVT V-V1 - Even experienced human reviewers can disagree when applying RoB 2.0, so agreement with the reference is not a pure measure of model accuracy.]]: Human disagreement limits what the model's agreement with the reference tells us about accuracy

- [[sysrev/dgraph/caveats/CVT - The reference ratings can be wrong|CVT V-V5 - Cochrane reviewers can misapply RoB 2.0 guidance, so a disagreement does not necessarily mean the model was wrong.]]: Some mismatches may reflect errors in the reviewer ratings rather than errors by the model

#### Model and prompting

- [[sysrev/dgraph/caveats/CVT - The guidance may have exceeded the model’s memory|CVT V-V2 - The model's limited memory may have prevented it from processing the full RoB 2.0 guidance.]]: The observed agreement may partly reflect incomplete access to the tool's guidance in the tested setup

- [[sysrev/dgraph/caveats/CVT - Model updates and repeated runs may change results|CVT V-V6 - Model updates and variation between responses may make the observed performance hard to reproduce.]]: The agreement estimate may differ on reruns or with later model versions

- [[sysrev/dgraph/caveats/CVT - Other prompts may behave differently|CVT V-V7 - The study tested only the minimal, maximal, and optimized prompts, so other ways of prompting may produce different agreement.]]: The estimate does not establish how well prompting methods outside those tested would work

#### Sample and analysis

- [[sysrev/dgraph/caveats/CVT - The sample covered one trial design and language|CVT V-V4 - The study included only English-language parallel randomized trials, so its results may not generalize to other languages or trial designs.]]: The agreement estimate comes from English-language parallel trials only

- [[sysrev/dgraph/caveats/CVT - The authors changed the clustering analysis|CVT V-V11 - Too few trials per review prevented the planned meta-analysis of agreement, so the authors instead adjusted the variance for clustering.]]: The uncertainty around agreement uses a clustering adjustment rather than the planned review-level meta-analysis

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment|CLM C-C1 - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.]]: Agreement on this bias domain contributes to the evidence of poor alignment with reviewers
- [[sysrev/dgraph/claims/CLM - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail|CLM C-C2 - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail.]]: This domain estimate contributes to the comparison of agreement across prompts


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/77613dafa1ae.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/3833af0de773.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/a0f8eb5c997b.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/4f3820f16c38.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/5f03c935744b.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/9e59e1bbafab.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/c8f7a1ceda87.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/858dc19bce68.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/55838495534f.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/4858373692b9.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/d29ad43f6d4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/6e8ec75a450d.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - ChatGPT-4 appraised health intervention trials with RoB 2.0 and an optimized prompt, agreeing least with Cochrane reviewers on bias from deviations from intended treatment (weighted kappa = 0.11; 95% CI: -0.11 to 0.33). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures ChatGPT-4 agreement with Cochrane reviewers on deviations from intended intervention using the optimized prompt. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment/CLM C-C1 - General-purpose LLMs do not yet agree well enough with reviewers to assist with trial bias assessment.]]; [[sysrev/dgraph/claims/CLM - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail/CLM C-C2 - LLM trial bias ratings agree similarly poorly with reviewers across levels of prompt detail.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5e-291a-7cdf-9199-ae65dcb4e4f7 |
| `draftID` | E-F7 |
| `title` | Optimized prompt: weakest agreement on intervention deviations |
| `summary` | Optimized prompt: weakest agreement on intervention deviations. Primary result. Against Cochrane ratings, weighted kappa for bias from intervention deviations was 0.11, with a 95% CI of −0.11 to 0.33 (Table 3, p. 16). |
| `source` | [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023/Pitre et al. 2023]] |
| `citekey` | pitreChatGPTAssessingRisk2023 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/pitreChatGPTAssessingRisk2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/low-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
