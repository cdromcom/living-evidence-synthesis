---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - gpt-4o-mini and gpt-o3-mini scored similarly when checking CONSORT on two sets of 20 SPIRIT-CONSORT-TM trial reports, and zero-shot was non-inferior to few-shot for CONSORT reports and SPIRIT protocols."
evd_tier: secondary
evd_tier_reason: "Hold-out generalizability check between validation and test splits and confirmation of zero-shot non-inferiority on test data."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines|CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d49-162a-70eb-a595-e1e5dfb7a770
draftID: E-F3
title: "Secondary: The paper compares models, not splits"
summary: "Secondary: The paper compares models, not splits. The paper reports no differences in CONSORT accuracy, precision, or recall between the general-purpose and reasoning models in this analysis. It also reports that prompts without examples were not worse than those with examples on the CONSORT and SPIRIT tests. The extracted split-to-split comparison differs from the paper’s wording."
source: "[[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|Chen et al. 2025]]"
citekey: chenAutoReporterDevelopmentArtificial2025
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
  - "paper/chenAutoReporterDevelopmentArtificial2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "4"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.69
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 60pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|Chen et al. 2025]]

## Evidence

gpt-4o-mini and gpt-o3-mini scored similarly when checking CONSORT on two sets of 20 SPIRIT-CONSORT-TM trial reports, and zero-shot was non-inferior to few-shot for CONSORT reports and SPIRIT protocols.

> "Evaluation of AutoReporter on the CONSORT Validate (n=20) and Test (n=20) datasets showed no differences in accuracy, precision, or recall between the generalist and reasoning LLMs, confirming generalizability on hold-out data (Supplementary Figure 3)."<span class="cite" data-cite="Chen et al., 2025, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Chen et al., 2025, p. 4, Results, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level adherence to CONSORT and SPIRIT reporting guidelines.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** Generalist (gpt-4o-mini) and reasoning (gpt-o3-mini) LLMs with zero-shot vs few-shot prompting.

### How?

> **Reference test:** Human reporting adherence ratings in SPIRIT-CONSORT-TM.

### When?

> **Timeframe:** Study dates and API snapshot versions not reported; preprint posted April 2025.

### Who?

> **Population:** 20 CONSORT Validate, 20 CONSORT Test RCT reports, and 20 SPIRIT Test RCT protocols.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| CONSORT Validate sample size | 20 | articles | 4 |
| CONSORT Test sample size | 20 | articles | 4 |
| SPIRIT Test sample size | 20 | articles | 3 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines|CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]]: The zero-shot comparison also held on the CONSORT and SPIRIT test sets


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/a4f8c7e2ae18.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/5cac9bf73890.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/6675711c9fe6.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/00f683a4372c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/40ca4a8c3449.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/b6a5f2dba9a8.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-12-06 07:52 | `draft-nodes-v6.md` (not in a git repository) | `responses/14922d1d56d9.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/d2d84554f866.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/dcab4bae45db.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/46d9385d6e98.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/400e64ca1b2b.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/8ed9d27ec0a8.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - gpt-4o-mini and gpt-o3-mini scored similarly when checking CONSORT on two sets of 20 SPIRIT-CONSORT-TM trial reports, and zero-shot was non-inferior to few-shot for CONSORT reports and SPIRIT protocols. |
| `evd_tier` | secondary |
| `evd_tier_reason` | Hold-out generalizability check between validation and test splits and confirmation of zero-shot non-inferiority on test data. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines/CLM C-C1a - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d49-162a-70eb-a595-e1e5dfb7a770 |
| `draftID` | E-F3 |
| `title` | Secondary: The paper compares models, not splits |
| `summary` | Secondary: The paper compares models, not splits. The paper reports no differences in CONSORT accuracy, precision, or recall between the general-purpose and reasoning models in this analysis. It also reports that prompts without examples were not worse than those with examples on the CONSORT and SPIRIT tests. The extracted split-to-split comparison differs from the paper’s wording. |
| `source` | [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025/Chen et al. 2025]] |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/chenAutoReporterDevelopmentArtificial2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.69 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 60pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
