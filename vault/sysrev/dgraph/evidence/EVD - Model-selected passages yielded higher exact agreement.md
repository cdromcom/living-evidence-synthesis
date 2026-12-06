---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5-mini retrieved passages and zero-shot rated risk of bias for 1,006 environmental health paper-domain pairs against human consensus (74.4% exact agreement; Cohen's kappa 0.204; Gwet AC2 0.917; F1 score 0.497)."
evd_tier: secondary
evd_tier_reason: "Secondary end-to-end full-text analysis comparing GPT-5-mini exact-match RoB performance when using its own retrieved passages versus human-extracted passages."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments|CLM C-C4 - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d55-d3ec-7470-aba2-24aacfaa1ee1
draftID: E-F23
title: "Model-selected passages yielded higher exact agreement"
summary: "Model-selected passages yielded higher exact agreement. Secondary result: With its own extracted passages, GPT-5-mini exactly matched human NavGuide consensus on 74.4% of ratings across 1,006 pairs (Secondary Analysis: Full-Text Assessment, p. 6). With human-selected passages, its exact agreement with NavGuide consensus was 64.5% (Table 2, p. 4)."
source: "[[sysrev/dgraph/source/adamLargeLanguageModel2026|Adam et al. 2026]]"
citekey: adamLargeLanguageModel2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/evd"
  - "paper/adamLargeLanguageModel2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "6"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.80
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L4-M5-H2
tripod_llm_pct: 88pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/adamLargeLanguageModel2026|Adam et al. 2026]]

## Evidence

GPT-5-mini retrieved passages and zero-shot rated risk of bias for 1,006 environmental health paper-domain pairs against human consensus (74.4% exact agreement; Cohen's kappa 0.204; Gwet AC2 0.917; F1 score 0.497).

> "When the LLMs assessed the RoB based on the passages they selected, the results were similar, with GPT-5-mini having a concordance of 74.4% (748/1006) for exact matches (κ=0.204, Gwet AC2=0.917, F1-score=0.497) and 92.4% (930/1006) for partial matches (κ=0.083, Gwet AC2=0.918, F1-score=0.961)."<span class="cite" data-cite="Adam et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Adam et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[adamLargeLanguageModel2026-evd-E-F23-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 4
> **Caption:** Table 2 of Adam et al. 2026, the table that the numbers come from.
>
> ![[adamLargeLanguageModel2026-src-table2-p4.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Domain-level risk of bias (5-level NavGuide scale) across 8 domains..
>
> **Outcome measured:** consistency: Percent concordance (exact match) = 74.4 % (PDF page 6); consistency: Quadratic-weighted Cohen κ = 0.204 none (PDF page 6); consistency: Gwet AC2 = 0.917 none (PDF page 6); accuracy: Macro F1-score = 0.497 none (PDF page 6).
>
> **Index test (AI system):** GPT-5-mini (Azure OpenAI version 2025-08-07) performing automated passage extraction from full-text PDFs followed by zero-shot RoB rating..

### How?

> **Reference test:** Human consensus RoB ratings adjudicated from two independent experienced reviewers..

### When?

> **Timeframe:** NAS SR searched March 2021 (2022 report); GPT-5-mini version 2025-08-07; exact evaluation dates not reported..

### Who?

> **Population:** 128 open-access observational PFAS full-text PDFs (1,006 paper-domain pairs across 8 NavGuide domains) from the 2022 NAS systematic review..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/adamLargeLanguageModel2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Assessed paper-domain pairs (n) | 1006 | count | 6 |
| Exact match count | 748 | count | 6 |
| Exact match percent concordance | 74.4 | % | 6 |
| Cohen κ | 0.204 | none | 6 |
| Gwet AC2 | 0.917 | none | 6 |
| F1-score | 0.497 | none | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow study sample|CVT V-V1 - A single systematic review of observational PFAS studies limits generalization to other topics and study designs.]]: Exact agreement after full-text retrieval may not transfer to other topics or study designs
- [[sysrev/dgraph/caveats/CVT - Few higher-risk cases|CVT V-V3 - The benchmark was dominated by low-risk ratings and included no high-risk ratings, limiting what agreement scores show about harder cases.]]: Full-text exact agreement still came from a benchmark dominated by low-risk ratings
- [[sysrev/dgraph/caveats/CVT - Possible training overlap|CVT V-V4 - The study could not rule out GPT-5-mini reproducing ratings from its training data.]]: Providing full text does not rule out training-data overlap as a source of exact matches

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments|CLM C-C4 - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments.]]: Exact agreement after model retrieval shows how closely full-text appraisal matched expert labels


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/64ddd65118be.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/7a9e01c6dd31.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/8d3e98463b1b.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | hash `n/a` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/48413d4272a5.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/3047b225a8ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/ffb5fdf84bf9.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/35a8d03fdbf8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/8d487ffe5a11.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/7e2b52f60610.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/fdc79a3a585e.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 10:58 | `caption-verify-v1.md` (not in a git repository) | `responses/b9bb7fb92e35.txt` |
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
| `aliases` | EVD - GPT-5-mini retrieved passages and zero-shot rated risk of bias for 1,006 environmental health paper-domain pairs against human consensus (74.4% exact agreement; Cohen's kappa 0.204; Gwet AC2 0.917; F1 score 0.497). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Secondary end-to-end full-text analysis comparing GPT-5-mini exact-match RoB performance when using its own retrieved passages versus human-extracted passages. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments/CLM C-C4 - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d55-d3ec-7470-aba2-24aacfaa1ee1 |
| `draftID` | E-F23 |
| `title` | Model-selected passages yielded higher exact agreement |
| `summary` | Model-selected passages yielded higher exact agreement. Secondary result: With its own extracted passages, GPT-5-mini exactly matched human NavGuide consensus on 74.4% of ratings across 1,006 pairs (Secondary Analysis: Full-Text Assessment, p. 6). With human-selected passages, its exact agreement with NavGuide consensus was 64.5% (Table 2, p. 4). |
| `source` | [[sysrev/dgraph/source/adamLargeLanguageModel2026/Adam et al. 2026]] |
| `citekey` | adamLargeLanguageModel2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/adamLargeLanguageModel2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.8 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M5-H2 |
| `tripod_llm_pct` | 88pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
