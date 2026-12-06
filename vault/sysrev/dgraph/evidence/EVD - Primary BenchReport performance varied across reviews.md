---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - AutoReporter used o3-mini zero-shot to check reporting in 506 clinical research reports from BenchReport, with agreement against human ratings varying by review (Cohen's kappa: 0.590-0.957; F1 score: 0.791-0.978)."
evd_tier: primary
evd_tier_reason: "Reports the per-review range of AutoReporter's classification accuracy, macro F1, and inter-rater agreement across the 10 BenchReport reviews."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types|CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d49-1453-7ac2-b78d-be009b953a7b
draftID: E-F9
title: "Primary: BenchReport performance varied across reviews"
summary: "Primary: BenchReport performance varied across reviews. Against human guideline ratings, AutoReporter’s accuracy was 0.821 in McCord compared with 0.979 in Sucha (Table 2, p. 14). Kappa for the same checks ranged from 0.590 in McCord to 0.957 in Sucha (Table 2, p. 14)."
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
page: "14"
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.79
check_writing_rules: "numbers not on the extraction card: -0.957, -0.978"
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

AutoReporter used o3-mini zero-shot to check reporting in 506 clinical research reports from BenchReport, with agreement against human ratings varying by review (Cohen's kappa: 0.590-0.957; F1 score: 0.791-0.978).

> "Cohen's Kappa 0.878 (0.819 - 0.936) 0.626 (0.401 - 0.852) 0.741 (0.706 - 0.775) 0.812 (0.756 - 0.868) 0.731 (0.684 - 0.779) 0.861 (0.842 - 0.880) 0.883 (0.813 - 0.953) 0.590 (0.546 - 0.633) 0.957 (0.930 - 0.984) 0.773 (0.702 - 0.843)"<span class="cite" data-cite="Chen et al., 2025, p. 14, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Chen et al., 2025, p. 14, Results, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-evd-E-F9-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 14
> **Caption:** Table 2 of Chen et al. 2025, the table that the numbers come from.
>
> ![[chenAutoReporterDevelopmentArtificial2025-src-table2-p14.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level reporting guideline adherence per systematic review.
>
> **Outcome measured:** accuracy: Accuracy (min, McCord 2021) = 0.821 proportion (PDF page 14); accuracy: Accuracy (Kim 2022) = 0.878 proportion (PDF page 14); accuracy: Accuracy (max, Sucha 2020) = 0.979 proportion (PDF page 14); accuracy: Macro F1 (min, McCord 2021) = 0.791 proportion (PDF page 14); accuracy: Macro F1 (max, Sucha 2020) = 0.978 proportion (PDF page 14); consistency: Cohen's Kappa (min, McCord 2021) = 0.590 none (PDF page 14); consistency: Cohen's Kappa (max, Sucha 2020) = 0.957 none (PDF page 14).
>
> **Index test (AI system):** AutoReporter (o3-mini with zero-shot, no-retrieval prompt).

### How?

> **Reference test:** Human reporting guideline adherence ratings per systematic review in BenchReport.

### When?

> **Timeframe:** Study dates and API snapshot versions not reported; preprint posted April 2025.

### Who?

> **Population:** 506 English articles across 10 systematic reviews in BenchReport.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of BenchReport reviews | 10 | reviews | 14 |
| McCord 2021 Accuracy | 0.821 | proportion | 14 |
| Kim 2022 Accuracy | 0.878 | proportion | 14 |
| Sucha 2020 Accuracy | 0.979 | proportion | 14 |
| McCord 2021 Macro F1 | 0.791 | proportion | 14 |
| Sucha 2020 Macro F1 | 0.978 | proportion | 14 |
| McCord 2021 Cohen's Kappa | 0.590 | none | 14 |
| Sucha 2020 Cohen's Kappa | 0.957 | none | 14 |
| Accuracy threshold | 0.90 | proportion | 14 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - English text only|CVT V-V1 - The evaluations used only English text, so they do not establish performance in other languages.]]: The BenchReport evaluation cannot show whether the results transfer to non-English articles

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types|CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]]: The BenchReport results add evidence about reporting assessment across biomedical research settings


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
| `aliases` | EVD - AutoReporter used o3-mini zero-shot to check reporting in 506 clinical research reports from BenchReport, with agreement against human ratings varying by review (Cohen's kappa: 0.590-0.957; F1 score: 0.791-0.978). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports the per-review range of AutoReporter's classification accuracy, macro F1, and inter-rater agreement across the 10 BenchReport reviews. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types/CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d49-1453-7ac2-b78d-be009b953a7b |
| `draftID` | E-F9 |
| `title` | Primary: BenchReport performance varied across reviews |
| `summary` | Primary: BenchReport performance varied across reviews. Against human guideline ratings, AutoReporter’s accuracy was 0.821 in McCord compared with 0.979 in Sucha (Table 2, p. 14). Kappa for the same checks ranged from 0.590 in McCord to 0.957 in Sucha (Table 2, p. 14). |
| `source` | [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025/Chen et al. 2025]] |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/chenAutoReporterDevelopmentArtificial2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 14 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | numbers not on the extraction card: -0.957, -0.978 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 60pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
