---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - o3-mini zero-shot checked 20 SPIRIT-CONSORT-TM trial reports for CONSORT, trailing o1 but beating GPT-4o, GPT-4o-mini and PubMedBERT overall (F1 score: 87.3% vs. 89.3%, 79.2%, 74.4%, 85.8%; pooled items vs. PubMedBERT: 90.1% vs. 92.1%)."
evd_tier: primary
evd_tier_reason: "Directly measures LLM classification accuracy against human ratings and state-of-the-art PubMedBERT on CONSORT guideline adherence."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence|CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d49-0eef-7e88-b341-d89352eae56c
draftID: E-F4
title: "Primary: CONSORT results depended on the metric"
summary: "Primary: CONSORT results depended on the metric. On CONSORT checks against human ratings, o3-mini reached 90.090% accuracy, below o1 at 91.650% (Table 1, p. 12). Its macro F1, which balances precision and recall with equal weight per class, was 87.342% versus PubMedBERT’s 85.8% on CONSORT (Table 1, p. 12). For CONSORT, o3-mini’s micro F1, which pools decisions, was lower than PubMedBERT’s: ..."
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
page: "12"
check_detail_check: "minor (supported, partly, supported; by another model)"
check_decision_model_score: 0.75
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: 74.4, 79.2, 87.3, 89.3, 90.1"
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

o3-mini zero-shot checked 20 SPIRIT-CONSORT-TM trial reports for CONSORT, trailing o1 but beating GPT-4o, GPT-4o-mini and PubMedBERT overall (F1 score: 87.3% vs. 89.3%, 79.2%, 74.4%, 85.8%; pooled items vs. PubMedBERT: 90.1% vs. 92.1%).

> "Macro F1 79.237 (75.533 - 82.940) 74.430 (71.627 - 77.233) 89.305 (85.331 - 93.280) 87.342 (84.434 - 90.251) 85.8"<span class="cite" data-cite="Chen et al., 2025, p. 12, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Chen et al., 2025, p. 12, Results, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-evd-E-F4-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 12
> **Caption:** Table 1 of Chen et al. 2025, the table that the numbers come from.
>
> ![[chenAutoReporterDevelopmentArtificial2025-src-table1-p12.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level adherence to CONSORT reporting guideline items.
>
> **Outcome measured:** accuracy: Accuracy = 90.090 % (PDF page 12); accuracy: Macro Precision = 91.211 % (PDF page 12); accuracy: Macro Recall = 86.156 % (PDF page 12); accuracy: Macro F1 = 87.342 % (PDF page 12); accuracy: Micro F1 = 90.090 % (PDF page 12); accuracy: Accuracy = 91.650 % (PDF page 12); accuracy: Macro Precision = 92.742 % (PDF page 12); accuracy: Macro Recall = 88.119 % (PDF page 12); accuracy: Macro F1 = 89.305 % (PDF page 12); accuracy: Accuracy = 84.630 % (PDF page 12); accuracy: Macro F1 = 79.237 % (PDF page 12); accuracy: Accuracy = 80.535 % (PDF page 12); accuracy: Macro F1 = 74.430 % (PDF page 12); accuracy: Macro Precision = 87.5 % (PDF page 12); accuracy: Macro Recall = 85.9 % (PDF page 12); accuracy: Macro F1 = 85.8 % (PDF page 12); accuracy: Micro F1 = 92.1 % (PDF page 12).
>
> **Index test (AI system):** Zero-shot, no-retrieval prompt with o3-mini, o1, GPT-4o, and GPT-4o-mini via OpenAI API.

### How?

> **Reference test:** Human reporting adherence ratings in SPIRIT-CONSORT-TM and fine-tuned SOTA PubMedBERT.

### When?

> **Timeframe:** Study dates and API snapshot versions not reported; preprint posted April 2025.

### Who?

> **Population:** 20 English RCT reports from SPIRIT-CONSORT-TM CONSORT Test split.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| CONSORT Test sample size | 20 | articles | 3 |
| o3-mini CONSORT Accuracy | 90.090 | % | 12 |
| o3-mini CONSORT Macro Precision | 91.211 | % | 12 |
| o3-mini CONSORT Macro Recall | 86.156 | % | 12 |
| o3-mini CONSORT Macro F1 | 87.342 | % | 12 |
| o3-mini CONSORT Micro F1 | 90.090 | % | 12 |
| o1 CONSORT Accuracy | 91.650 | % | 12 |
| o1 CONSORT Macro Precision | 92.742 | % | 12 |
| o1 CONSORT Macro Recall | 88.119 | % | 12 |
| o1 CONSORT Macro F1 | 89.305 | % | 12 |
| GPT-4o CONSORT Accuracy | 84.630 | % | 12 |
| GPT-4o CONSORT Macro F1 | 79.237 | % | 12 |
| GPT-4o-mini CONSORT Accuracy | 80.535 | % | 12 |
| GPT-4o-mini CONSORT Macro F1 | 74.430 | % | 12 |
| PubMedBERT CONSORT Macro Precision | 87.5 | % | 12 |
| PubMedBERT CONSORT Macro Recall | 85.9 | % | 12 |
| PubMedBERT CONSORT Macro F1 | 85.8 | % | 12 |
| PubMedBERT CONSORT Micro F1 | 92.1 | % | 12 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - English text only|CVT V-V1 - The evaluations used only English text, so they do not establish performance in other languages.]]: The CONSORT results do not establish performance on trial reports in other languages
- [[sysrev/dgraph/caveats/CVT - Specialized fields may need different methods|CVT V-V2 - Zero-shot checks rely on the model's biomedical language knowledge, so retrieval or fine-tuning may still help in specialized fields.]]: The trial report benchmark does not show whether specialized fields benefit from extra training or retrieval
- [[sysrev/dgraph/caveats/CVT - A quote does not verify a judgment|CVT V-V3 - Quoting supporting text does not verify the reasoning behind each reporting judgment.]]: The CONSORT scores do not show whether the reasoning behind individual judgments was sound

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence|CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]: The CONSORT comparison tests the LLM against fine-tuned PubMedBERT on trial reports
- [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]: The CONSORT benchmark tests reporting completeness checks on trial reports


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
| `aliases` | EVD - o3-mini zero-shot checked 20 SPIRIT-CONSORT-TM trial reports for CONSORT, trailing o1 but beating GPT-4o, GPT-4o-mini and PubMedBERT overall (F1 score: 87.3% vs. 89.3%, 79.2%, 74.4%, 85.8%; pooled items vs. PubMedBERT: 90.1% vs. 92.1%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures LLM classification accuracy against human ratings and state-of-the-art PubMedBERT on CONSORT guideline adherence. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence/CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]; [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval/CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d49-0eef-7e88-b341-d89352eae56c |
| `draftID` | E-F4 |
| `title` | Primary: CONSORT results depended on the metric |
| `summary` | Primary: CONSORT results depended on the metric. On CONSORT checks against human ratings, o3-mini reached 90.090% accuracy, below o1 at 91.650% (Table 1, p. 12). Its macro F1, which balances precision and recall with equal weight per class, was 87.342% versus PubMedBERT’s 85.8% on CONSORT (Table 1, p. 12). For CONSORT, o3-mini’s micro F1, which pools decisions, was lower than PubMedBERT’s: ... |
| `source` | [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025/Chen et al. 2025]] |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/chenAutoReporterDevelopmentArtificial2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 12 |
| `check_detail_check` | minor (supported, partly, supported; by another model) |
| `check_decision_model_score` | 0.75 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: 74.4, 79.2, 87.3, 89.3, 90.1 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 60pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
