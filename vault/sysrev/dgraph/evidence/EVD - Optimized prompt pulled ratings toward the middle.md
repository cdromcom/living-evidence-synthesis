---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT-4 with the optimized prompt rated many Cochrane health trials as having some concerns overall on RoB 2.0 when reviewers rated them low or high risk (41 low and 33 high; exact matches: 4 low, 71 some concerns, 4 high)."
evd_tier: secondary
evd_tier_reason: "Confusion matrix showing exact rating distributions and error patterns that explain the low weighted kappa for the optimized prompt."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias|CLM C-C6 - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5e-3723-71bc-b6ae-5fb120cc1dc4
draftID: E-F19
title: "Optimized prompt pulled ratings toward the middle"
summary: "Optimized prompt pulled ratings toward the middle. Secondary result for overall risk of bias. ChatGPT chose “some concerns” for 41 trials Cochrane reviewers rated low risk and 33 they rated high risk (Table 2, p. 15)."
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
page: "15"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.94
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

ChatGPT-4 with the optimized prompt rated many Cochrane health trials as having some concerns overall on RoB 2.0 when reviewers rated them low or high risk (41 low and 33 high; exact matches: 4 low, 71 some concerns, 4 high).

> "Some concerns 41 (26.11%) 71 (45.22%) 33 (21.02%)"<span class="cite" data-cite="Pitre et al., 2023, p. 15, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Pitre et al., 2023, p. 15, Results, highlighted on the page.
>
> ![[pitreChatGPTAssessingRisk2023-evd-E-F19-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 15
> **Caption:** Table 2 of Pitre et al. 2023, the table that the numbers come from.
>
> ![[pitreChatGPTAssessingRisk2023-src-table2-p15.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall risk of bias rating (low, some concerns, high) using Cochrane RoB 2.0..
>
> **Outcome measured:** Not reported.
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
| Optimized Low vs Cochrane Low (n) | 4 | trials | 15 |
| Optimized Low vs Cochrane Low (%) | 2.55 | % | 15 |
| Optimized Low vs Cochrane Some concerns (n) | 2 | trials | 15 |
| Optimized Low vs Cochrane Some concerns (%) | 1.27 | % | 15 |
| Optimized Low vs Cochrane High (n) | 0 | trials | 15 |
| Optimized Low vs Cochrane High (%) | 0 | % | 15 |
| Optimized Some concerns vs Cochrane Low (n) | 41 | trials | 15 |
| Optimized Some concerns vs Cochrane Low (%) | 26.11 | % | 15 |
| Optimized Some concerns vs Cochrane Some concerns (n) | 71 | trials | 15 |
| Optimized Some concerns vs Cochrane Some concerns (%) | 45.22 | % | 15 |
| Optimized Some concerns vs Cochrane High (n) | 33 | trials | 15 |
| Optimized Some concerns vs Cochrane High (%) | 21.02 | % | 15 |
| Optimized High vs Cochrane Low (n) | 0 | trials | 15 |
| Optimized High vs Cochrane Low (%) | 0 | % | 15 |
| Optimized High vs Cochrane Some concerns (n) | 2 | trials | 15 |
| Optimized High vs Cochrane Some concerns (%) | 1.27 | % | 15 |
| Optimized High vs Cochrane High (n) | 4 | trials | 15 |
| Optimized High vs Cochrane High (%) | 2.55 | % | 15 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Downstream effects remain unknown|CVT V-V3 - The study did not test whether rating disagreements would change systematic review conclusions or judgments about the certainty of evidence.]]: The rating shifts show how judgments differed but not whether those differences would change a review

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias|CLM C-C6 - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias.]]: The optimized prompt often moved reviewers' low- and high-risk ratings to the middle category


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
| `aliases` | EVD - ChatGPT-4 with the optimized prompt rated many Cochrane health trials as having some concerns overall on RoB 2.0 when reviewers rated them low or high risk (41 low and 33 high; exact matches: 4 low, 71 some concerns, 4 high). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Confusion matrix showing exact rating distributions and error patterns that explain the low weighted kappa for the optimized prompt. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias/CLM C-C6 - General-purpose LLMs should not replace human reviewers when assessing trial risk of bias.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5e-3723-71bc-b6ae-5fb120cc1dc4 |
| `draftID` | E-F19 |
| `title` | Optimized prompt pulled ratings toward the middle |
| `summary` | Optimized prompt pulled ratings toward the middle. Secondary result for overall risk of bias. ChatGPT chose “some concerns” for 41 trials Cochrane reviewers rated low risk and 33 they rated high risk (Table 2, p. 15). |
| `source` | [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023/Pitre et al. 2023]] |
| `citekey` | pitreChatGPTAssessingRisk2023 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/pitreChatGPTAssessingRisk2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/low-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 15 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.94 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 75pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
