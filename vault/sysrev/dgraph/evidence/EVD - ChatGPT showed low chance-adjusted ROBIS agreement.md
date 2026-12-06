---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - ChatGPT (GPT-4o) rated overall risk of bias with ROBIS in 20 systematic reviews from rehabilitation journals sampled from Innocenti et al. and showed low agreement with human experts (Cohen's kappa = 0.186; Krippendorff's alpha = 0.047)."
evd_tier: primary
evd_tier_reason: "Directly reports ChatGPT's interrater reliability against human experts for overall ROBIS risk of bias."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias|CLM C-C2a - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias.]]"
  - "[[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research|CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d59-6881-7661-be47-1e1b23d5f795
draftID: E-F6
title: "ChatGPT showed low chance-adjusted ROBIS agreement"
summary: "ChatGPT showed low chance-adjusted ROBIS agreement. For overall ROBIS ratings against experts, ChatGPT’s kappa was 0.186 and its alpha was 0.047 (Table 3, p. 1473)."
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
page: "3"
check_detail_check: "minor (supported, supported, supported, supported, partly; by another model)"
check_decision_model_score: 0.86
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: -4"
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

ChatGPT (GPT-4o) rated overall risk of bias with ROBIS in 20 systematic reviews from rehabilitation journals sampled from Innocenti et al. and showed low agreement with human experts (Cohen's kappa = 0.186; Krippendorff's alpha = 0.047).

> "ChatGPT–Human experts 0.047 0.186"<span class="cite" data-cite="Forero et al., 2025, p. 3, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 3
> **Caption:** The quote from Forero et al., 2025, p. 3, Results, highlighted on the page.
>
> ![[foreroAutomatedAnalysesRisk2025-evd-E-F6-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 3
> **Caption:** Table 3 of Forero et al. 2025, the table that the numbers come from.
>
> ![[foreroAutomatedAnalysesRisk2025-src-table3-p3.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Overall risk of bias in systematic reviews using ROBIS (high, low, unclear).
>
> **Outcome measured:** consistency: Krippendorff's alpha = 0.047 none (PDF page 3); consistency: Cohen's kappa = 0.186 none (PDF page 3).
>
> **Index test (AI system):** Free web version of ChatGPT (GPT-4o) prompted with uploaded systematic review PDFs and text prompts.

### How?

> **Reference test:** Manual ROBIS assessments by human experts extracted from supplementary files of Innocenti et al. (2022).

### When?

> **Timeframe:** Evaluated in March 2025 using ChatGPT (GPT-4o); model release date not reported.

### Who?

> **Population:** 20 health sciences systematic reviews randomly selected from Innocenti et al. (2022) rehabilitation journals meta-research dataset.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size (ROBIS systematic reviews) | 20 | systematic reviews | 2 |
| ChatGPT ROBIS Krippendorff's alpha | 0.047 | none | 3 |
| ChatGPT ROBIS Cohen's kappa | 0.186 | none | 3 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Small, narrow samples|CVT V-V1 - The small sample of 20 systematic reviews per appraisal tool limits how broadly the findings apply.]]: The small sample limits how broadly the risk-of-bias agreement result applies
- [[sysrev/dgraph/caveats/CVT - No repeat-run test|CVT V-V2 - The study did not repeat prompts to test whether chatbots gave the same ratings across runs.]]: Agreement with experts on risk of bias does not measure consistency across chatbot runs
- [[sysrev/dgraph/caveats/CVT - Other review types remain untested|CVT V-V4 - The benchmark did not test whether its findings extend to other review types, such as omics reviews.]]: Expert agreement on risk of bias may differ for review types outside the benchmark

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias|CLM C-C2a - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias.]]: ChatGPT also ranks just below the leader on risk-of-bias interrater reliability
- [[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research|CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]]: The reliability comparison measures agreement with experts on overall risk of bias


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
| `aliases` | EVD - ChatGPT (GPT-4o) rated overall risk of bias with ROBIS in 20 systematic reviews from rehabilitation journals sampled from Innocenti et al. and showed low agreement with human experts (Cohen's kappa = 0.186; Krippendorff's alpha = 0.047). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly reports ChatGPT's interrater reliability against human experts for overall ROBIS risk of bias. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias/CLM C-C2a - A chatbot can rank just below the leader on both accuracy and expert agreement for review risk of bias.]]; [[sysrev/dgraph/claims/CLM - Errors in chatbot appraisals limit their broad use in health sciences research/CLM C-C6 - Errors in chatbot appraisals limit their broad use in health sciences research.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d59-6881-7661-be47-1e1b23d5f795 |
| `draftID` | E-F6 |
| `title` | ChatGPT showed low chance-adjusted ROBIS agreement |
| `summary` | ChatGPT showed low chance-adjusted ROBIS agreement. For overall ROBIS ratings against experts, ChatGPT’s kappa was 0.186 and its alpha was 0.047 (Table 3, p. 1473). |
| `source` | [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025/Forero et al. 2025]] |
| `citekey` | foreroAutomatedAnalysesRisk2025 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/foreroAutomatedAnalysesRisk2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 3 |
| `check_detail_check` | minor (supported, supported, supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.86 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -4 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
