---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 assessing bias in Cochrane health trials with RoB 2.0 still showed slight to fair agreement with reviewers in subgroups such as drug trials and trials with objective or dichotomous outcomes."
evd_tier: secondary
evd_tier_reason: "Prespecified stratified subgroup analyses testing whether agreement improves when fewer subjective judgments are required."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess|CLM C-C3 - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5e-3d18-700c-9cfb-21130649c33a
draftID: E-F22
title: "Expected easier cases showed no clear gain"
summary: "Expected easier cases showed no clear gain. Secondary result. Agreement with Cochrane reviewers stayed slight to fair in subsets such as drug trials, assessments of assignment effects, and objective or yes-or-no outcomes."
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
page: "9"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.57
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

ChatGPT-4 assessing bias in Cochrane health trials with RoB 2.0 still showed slight to fair agreement with reviewers in subgroups such as drug trials and trials with objective or dichotomous outcomes.

> "ChatGPT showed “slight” to “fair” agreement for these subgroups."<span class="cite" data-cite="Pitre et al., 2023, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Pitre et al., 2023, p. 9, Results, highlighted on the page.
>
> ![[pitreChatGPTAssessingRisk2023-evd-E-F22-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall and domain-level risk of bias ratings using Cochrane RoB 2.0..
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** ChatGPT-4 (paid web interface) with AskYourPDF plugin across the three prompts (minimal, maximal, optimized)..

### How?

> **Reference test:** Consensus-based RoB 2.0 judgments by Cochrane systematic reviewers..

### When?

> **Timeframe:** Reviews published 2022–2023 (up to August 2023; Abstract states October 2023); ChatGPT-4 run over two weeks in September–October 2023 (model snapshot date not reported)..

### Who?

> **Population:** Subgroups of the 157 English-language parallel randomized trials from 34 Cochrane systematic reviews..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess|CLM C-C3 - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess.]]: Agreement stayed slight to fair in the subgroups the authors expected to be easier to assess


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
| `aliases` | EVD - ChatGPT-4 assessing bias in Cochrane health trials with RoB 2.0 still showed slight to fair agreement with reviewers in subgroups such as drug trials and trials with objective or dichotomous outcomes. |
| `evd_tier` | secondary |
| `evd_tier_reason` | Prespecified stratified subgroup analyses testing whether agreement improves when fewer subjective judgments are required. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess/CLM C-C3 - LLMs agree no better with reviewers in trial and outcome subgroups expected to be easier to assess.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5e-3d18-700c-9cfb-21130649c33a |
| `draftID` | E-F22 |
| `title` | Expected easier cases showed no clear gain |
| `summary` | Expected easier cases showed no clear gain. Secondary result. Agreement with Cochrane reviewers stayed slight to fair in subsets such as drug trials, assessments of assignment effects, and objective or yes-or-no outcomes. |
| `source` | [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023/Pitre et al. 2023]] |
| `citekey` | pitreChatGPTAssessingRisk2023 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/pitreChatGPTAssessingRisk2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/low-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 9 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.57 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
