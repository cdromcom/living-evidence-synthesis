---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - o3-mini zero-shot checked 20 SPIRIT-CONSORT-TM trial protocols for SPIRIT adherence, beating o1, GPT-4o, GPT-4o-mini and PubMedBERT (F1 score: 91.1% vs. 89.2%, 85.1%, 81.1% and 81.0%, respectively)."
evd_tier: primary
evd_tier_reason: "Directly measures LLM classification accuracy against human ratings and state-of-the-art PubMedBERT on SPIRIT guideline adherence."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence|CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d49-10c2-772f-b3c4-b9e48d45a8e0
draftID: E-F6
title: "Primary: o3-mini led on SPIRIT protocol checks"
summary: "Primary: o3-mini led on SPIRIT protocol checks. Against human SPIRIT ratings, o3-mini had 92.071% accuracy versus 90.336% for o1, 86.978% for GPT-4o, and 83.451% for GPT-4o-mini (Table 1, p. 12). Its SPIRIT macro F1 was 91.077% versus 81.0% for fine-tuned PubMedBERT (Table 1, p. 13)."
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
page: "13"
check_detail_check: "minor (supported, partly; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: 81.1, 85.1, 89.2, 91.1"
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

o3-mini zero-shot checked 20 SPIRIT-CONSORT-TM trial protocols for SPIRIT adherence, beating o1, GPT-4o, GPT-4o-mini and PubMedBERT (F1 score: 91.1% vs. 89.2%, 85.1%, 81.1% and 81.0%, respectively).

> "Macro F1 85.124 (83.263 - 86.985) 81.117 (78.690 - 83.544) 89.155 (86.648 - 91.662) 91.077 (89.033 - 93.121) 81.0"<span class="cite" data-cite="Chen et al., 2025, p. 13, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Chen et al., 2025, p. 13, Results, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-evd-E-F6-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 12
> **Caption:** Table 1 of Chen et al. 2025, the table that the numbers come from.
>
> ![[chenAutoReporterDevelopmentArtificial2025-src-table1-p12.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level adherence to SPIRIT reporting guideline items.
>
> **Outcome measured:** accuracy: Accuracy = 92.071 % (PDF page 12); accuracy: Macro Precision = 92.853 % (PDF page 12); accuracy: Macro Recall = 90.839 % (PDF page 12); accuracy: Macro F1 = 91.077 % (PDF page 13); accuracy: Accuracy = 90.336 % (PDF page 12); accuracy: Macro F1 = 89.155 % (PDF page 13); accuracy: Accuracy = 86.978 % (PDF page 12); accuracy: Macro F1 = 85.124 % (PDF page 13); accuracy: Accuracy = 83.451 % (PDF page 12); accuracy: Macro F1 = 81.117 % (PDF page 13); accuracy: Macro Precision = 84.6 % (PDF page 12); accuracy: Macro Recall = 79.3 % (PDF page 12); accuracy: Macro F1 = 81.0 % (PDF page 13); accuracy: Micro F1 = 89.4 % (PDF page 13).
>
> **Index test (AI system):** Zero-shot, no-retrieval prompt with o3-mini, o1, GPT-4o, and GPT-4o-mini via OpenAI API.

### How?

> **Reference test:** Human reporting adherence ratings in SPIRIT-CONSORT-TM and fine-tuned SOTA PubMedBERT.

### When?

> **Timeframe:** Study dates and API snapshot versions not reported; preprint posted April 2025.

### Who?

> **Population:** 20 English RCT protocols from SPIRIT-CONSORT-TM SPIRIT Test split.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| SPIRIT Test sample size | 20 | articles | 3 |
| o3-mini SPIRIT Accuracy | 92.071 | % | 12 |
| o3-mini SPIRIT Macro Precision | 92.853 | % | 12 |
| o3-mini SPIRIT Macro Recall | 90.839 | % | 12 |
| o3-mini SPIRIT Macro F1 | 91.077 | % | 13 |
| o1 SPIRIT Accuracy | 90.336 | % | 12 |
| o1 SPIRIT Macro F1 | 89.155 | % | 13 |
| GPT-4o SPIRIT Accuracy | 86.978 | % | 12 |
| GPT-4o SPIRIT Macro F1 | 85.124 | % | 13 |
| GPT-4o-mini SPIRIT Accuracy | 83.451 | % | 12 |
| GPT-4o-mini SPIRIT Macro F1 | 81.117 | % | 13 |
| PubMedBERT SPIRIT Macro Precision | 84.6 | % | 12 |
| PubMedBERT SPIRIT Macro Recall | 79.3 | % | 12 |
| PubMedBERT SPIRIT Macro F1 | 81.0 | % | 13 |
| PubMedBERT SPIRIT Micro F1 | 89.4 | % | 13 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - English text only|CVT V-V1 - The evaluations used only English text, so they do not establish performance in other languages.]]: The SPIRIT results do not establish performance on trial protocols in other languages
- [[sysrev/dgraph/caveats/CVT - Specialized fields may need different methods|CVT V-V2 - Zero-shot checks rely on the model's biomedical language knowledge, so retrieval or fine-tuning may still help in specialized fields.]]: The trial protocol benchmark does not show whether specialized fields benefit from extra training or retrieval
- [[sysrev/dgraph/caveats/CVT - A quote does not verify a judgment|CVT V-V3 - Quoting supporting text does not verify the reasoning behind each reporting judgment.]]: The SPIRIT scores do not show whether the reasoning behind individual judgments was sound

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence|CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]: The SPIRIT comparison tests the LLM against fine-tuned PubMedBERT on trial protocols
- [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval|CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]]: The SPIRIT benchmark tests reporting completeness checks on trial protocols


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
| `aliases` | EVD - o3-mini zero-shot checked 20 SPIRIT-CONSORT-TM trial protocols for SPIRIT adherence, beating o1, GPT-4o, GPT-4o-mini and PubMedBERT (F1 score: 91.1% vs. 89.2%, 85.1%, 81.1% and 81.0%, respectively). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures LLM classification accuracy against human ratings and state-of-the-art PubMedBERT on SPIRIT guideline adherence. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence/CLM C-C2 - LLMs without fine-tuning can match fine-tuned models at checking reporting adherence.]]; [[sysrev/dgraph/claims/CLM - LLMs can automate checks of reporting completeness without fine-tuning or retrieval/CLM C-C4 - LLMs can automate checks of reporting completeness without fine-tuning or retrieval.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d49-10c2-772f-b3c4-b9e48d45a8e0 |
| `draftID` | E-F6 |
| `title` | Primary: o3-mini led on SPIRIT protocol checks |
| `summary` | Primary: o3-mini led on SPIRIT protocol checks. Against human SPIRIT ratings, o3-mini had 92.071% accuracy versus 90.336% for o1, 86.978% for GPT-4o, and 83.451% for GPT-4o-mini (Table 1, p. 12). Its SPIRIT macro F1 was 91.077% versus 81.0% for fine-tuned PubMedBERT (Table 1, p. 13). |
| `source` | [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025/Chen et al. 2025]] |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/chenAutoReporterDevelopmentArtificial2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 13 |
| `check_detail_check` | minor (supported, partly; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: 81.1, 85.1, 89.2, 91.1 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 60pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
