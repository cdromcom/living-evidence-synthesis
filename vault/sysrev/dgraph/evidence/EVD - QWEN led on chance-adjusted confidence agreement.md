---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - QWEN 2.5 Max rated overall confidence with AMSTAR 2 in 20 health sciences systematic reviews from Minozzi, Matthias and Bojcic and showed the most agreement with human experts (Cohen's kappa = 0.605; Krippendorff's alpha = 0.597)."
evd_tier: primary
evd_tier_reason: "Directly reports QWEN's interrater reliability against human experts for overall AMSTAR 2 confidence."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings|CLM C-C1b - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings.]]"
  - "[[sysrev/dgraph/claims/CLM - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings|CLM C-C2b - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d59-6e99-7379-b070-eb0df031e300
draftID: E-F14
title: "QWEN led on chance-adjusted confidence agreement"
summary: "QWEN led on chance-adjusted confidence agreement. For overall AMSTAR 2 confidence ratings against experts, QWEN’s kappa was 0.605 and its alpha was 0.597 (Table 4, p. 1474)."
source: "[[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]"
citekey: foreroAutomatedAnalysesRisk2025
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/evd"
  - "paper/foreroAutomatedAnalysesRisk2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/partial"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "4"
check_detail_check: "minor (supported, supported, supported, supported, partly; by another model)"
check_decision_model_score: 0.70
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: 2.5"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 64pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]

## Evidence

QWEN 2.5 Max rated overall confidence with AMSTAR 2 in 20 health sciences systematic reviews from Minozzi, Matthias and Bojcic and showed the most agreement with human experts (Cohen's kappa = 0.605; Krippendorff's alpha = 0.597).

> "QWEN–Human experts 0.597 0.605"<span class="cite" data-cite="Forero et al., 2025, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Forero et al., 2025, p. 4, Results, highlighted on the page.
>
> ![[foreroAutomatedAnalysesRisk2025-evd-E-F14-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 4
> **Caption:** Table 4 of Forero et al. 2025, the table that the numbers come from.
>
> ![[foreroAutomatedAnalysesRisk2025-src-table4-p4.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall confidence in systematic review results using AMSTAR 2 (high, moderate, low, critically low).
>
> **Outcome measured:** consistency: Krippendorff's alpha = 0.597 none (PDF page 4); consistency: Cohen's kappa = 0.605 none (PDF page 4).
>
> **Index test (AI system):** Free web version of QWEN (2.5 Max) prompted with uploaded systematic review PDFs and text prompts.

### How?

> **Reference test:** Manual AMSTAR 2 assessments by human experts extracted from supplementary files of Minozzi et al., Matthias et al., and Bojcic et al..

### When?

> **Timeframe:** Evaluated in March 2025 using QWEN (2.5 Max); model release date not reported.

### Who?

> **Population:** 20 health sciences systematic reviews randomly selected from Minozzi et al. (2022), Matthias et al. (2020), and Bojcic et al. (2024).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size (AMSTAR 2 systematic reviews) | 20 | systematic reviews | 2 |
| QWEN AMSTAR 2 Krippendorff's alpha | 0.597 | none | 4 |
| QWEN AMSTAR 2 Cohen's kappa | 0.605 | none | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Small, narrow samples|CVT V-V1 - The small sample of 20 systematic reviews per appraisal tool limits how broadly the findings apply.]]: The small sample limits how broadly the review confidence agreement result applies
- [[sysrev/dgraph/caveats/CVT - No repeat-run test|CVT V-V2 - The study did not repeat prompts to test whether chatbots gave the same ratings across runs.]]: Agreement with experts on review confidence does not measure consistency across chatbot runs
- [[sysrev/dgraph/caveats/CVT - Other review types remain untested|CVT V-V4 - The benchmark did not test whether its findings extend to other review types, such as omics reviews.]]: Expert agreement on confidence may differ for review types outside the benchmark

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings|CLM C-C1b - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings.]]: QWEN exceeds Gemini on interrater reliability for review confidence
- [[sysrev/dgraph/claims/CLM - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings|CLM C-C2b - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings.]]: QWEN has higher interrater reliability despite the accuracy tie


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/4f0b91e47766.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/35e21b30e832.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/4d10ff9c9ad8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/cde559cd220c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/fdfe5b71a4fe.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/10e14b20349d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/21f2de71cc4c.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/68209e928b04.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/5c75ce051e19.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/911929dfd04b.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/096379d4294e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/c97008213f6c.txt` |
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
| `aliases` | EVD - QWEN 2.5 Max rated overall confidence with AMSTAR 2 in 20 health sciences systematic reviews from Minozzi, Matthias and Bojcic and showed the most agreement with human experts (Cohen's kappa = 0.605; Krippendorff's alpha = 0.597). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly reports QWEN's interrater reliability against human experts for overall AMSTAR 2 confidence. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings/CLM C-C1b - A chatbot can tie for best accuracy without leading in reliability on review confidence ratings.]]; [[sysrev/dgraph/claims/CLM - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings/CLM C-C2b - Interrater reliability can distinguish chatbots with equal accuracy on review confidence ratings.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d59-6e99-7379-b070-eb0df031e300 |
| `draftID` | E-F14 |
| `title` | QWEN led on chance-adjusted confidence agreement |
| `summary` | QWEN led on chance-adjusted confidence agreement. For overall AMSTAR 2 confidence ratings against experts, QWEN’s kappa was 0.605 and its alpha was 0.597 (Table 4, p. 1474). |
| `source` | [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025/Forero et al. 2025]] |
| `citekey` | foreroAutomatedAnalysesRisk2025 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/foreroAutomatedAnalysesRisk2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 4 |
| `check_detail_check` | minor (supported, supported, supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.7 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: 2.5 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
