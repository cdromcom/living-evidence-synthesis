---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - AutoReporter used o3-mini zero-shot to check reporting in 506 clinical research reports from BenchReport and largely agreed with human raters (weighted accuracy: 91.8%; Cohen's kappa above 0.6 in 9 of 10 reviews)."
evd_tier: primary
evd_tier_reason: "Directly evaluates AutoReporter's overall accuracy and human agreement across 10 diverse reporting guidelines in BenchReport."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types|CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d49-1285-7f20-ac94-03be0b57ede5
draftID: E-F8
title: "Primary: BenchReport ratings largely matched human judgments"
summary: "Primary: BenchReport ratings largely matched human judgments. On BenchReport guideline checks, AutoReporter had 91.8% weighted mean accuracy against 10,710 human ratings for 506 research reports (Section Results, p. 5). For those checks, Cohen’s kappa, which measures agreement beyond chance, exceeded 0.6 in 9 of 10 reviews (Section Results, p. 5)."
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "pass"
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

AutoReporter used o3-mini zero-shot to check reporting in 506 clinical research reports from BenchReport and largely agreed with human raters (weighted accuracy: 91.8%; Cohen's kappa above 0.6 in 9 of 10 reviews).

> "AutoReporter achieved over 90% accuracy in 8 of 10 reviews and substantial agreement with human raters (Cohen’s κ>0.6) in 9 of 10 reviews (Table 2), with an overall weighted mean accuracy of 91.8%, macro precision of 90.0%, and macro recall of 91.9% (Figure 3)."<span class="cite" data-cite="Chen et al., 2025, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Chen et al., 2025, p. 5, Results, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-evd-E-F8-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level reporting guideline adherence across 10 guidelines.
>
> **Outcome measured:** accuracy: Weighted mean accuracy = 91.8 % (PDF page 5); accuracy: Macro precision = 90.0 % (PDF page 5); accuracy: Macro recall = 91.9 % (PDF page 5).
>
> **Index test (AI system):** AutoReporter (o3-mini with zero-shot, no-retrieval prompt).

### How?

> **Reference test:** Published human reporting guideline adherence ratings aggregated in BenchReport.

### When?

> **Timeframe:** Study dates and API snapshot versions not reported; preprint posted April 2025.

### Who?

> **Population:** 506 English articles in 10 systematic reviews (10,710 human ratings) across 10 guidelines, 7 clinical domains, and 6 article types.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| BenchReport systematic reviews | 10 | reviews | 5 |
| BenchReport articles | 506 | articles | 5 |
| BenchReport human ratings | 10710 | ratings | 5 |
| BenchReport reporting guidelines | 10 | guidelines | 5 |
| Weighted mean accuracy | 91.8 | % | 5 |
| Macro precision | 90.0 | % | 5 |
| Macro recall | 91.9 | % | 5 |
| Reviews with >90% accuracy | 8 | reviews | 5 |
| Accuracy threshold | 90 | % | 5 |
| Reviews with Cohen's kappa >0.6 | 9 | reviews | 5 |
| Cohen's kappa threshold | 0.6 | none | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - English text only|CVT V-V1 - The evaluations used only English text, so they do not establish performance in other languages.]]: Coverage across reporting guidelines does not establish coverage across languages
- [[sysrev/dgraph/caveats/CVT - Specialized fields may need different methods|CVT V-V2 - Zero-shot checks rely on the model's biomedical language knowledge, so retrieval or fine-tuning may still help in specialized fields.]]: Performance across BenchReport guidelines does not rule out gains from specialized training or retrieval
- [[sysrev/dgraph/caveats/CVT - A quote does not verify a judgment|CVT V-V3 - Quoting supporting text does not verify the reasoning behind each reporting judgment.]]: The BenchReport scores do not show whether quoted passages justify each judgment

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types|CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]]: The BenchReport classification results test performance across reporting guidelines and article types
- [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]: The BenchReport benchmark tests automated reporting assessment across multiple guidelines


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
| `aliases` | EVD - AutoReporter used o3-mini zero-shot to check reporting in 506 clinical research reports from BenchReport and largely agreed with human raters (weighted accuracy: 91.8%; Cohen's kappa above 0.6 in 9 of 10 reviews). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates AutoReporter's overall accuracy and human agreement across 10 diverse reporting guidelines in BenchReport. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types/CLM C-C3 - LLMs can assess reporting adherence accurately across biomedical guidelines, fields, and article types.]]; [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval/CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d49-1285-7f20-ac94-03be0b57ede5 |
| `draftID` | E-F8 |
| `title` | Primary: BenchReport ratings largely matched human judgments |
| `summary` | Primary: BenchReport ratings largely matched human judgments. On BenchReport guideline checks, AutoReporter had 91.8% weighted mean accuracy against 10,710 human ratings for 506 research reports (Section Results, p. 5). For those checks, Cohen’s kappa, which measures agreement beyond chance, exceeded 0.6 in 9 of 10 reviews (Section Results, p. 5). |
| `source` | [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025/Chen et al. 2025]] |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/chenAutoReporterDevelopmentArtificial2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 60pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
