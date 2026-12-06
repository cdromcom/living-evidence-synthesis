---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 zero-shot checked 91 biomedical citation sentences against their paired SCitance abstracts for support, contradiction, or insufficient evidence and outperformed all tested models (F1 score = 80.1)."
evd_tier: primary
evd_tier_reason: "Directly measures zero-shot GPT-4 accuracy on scientific claim verification using citation-abstract pairs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can check citation sentences against evidence without rewriting them as single claims|CLM C-C3 - LLMs can check citation sentences against evidence without rewriting them as single claims.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-dc85-7c29-9c49-d782c2040d4f
draftID: E-F1
title: "Primary: Zero-shot leads three-way citation verification"
summary: "Primary: Zero-shot leads three-way citation verification. F1 combines precision and recall; micro-F1 pools decisions across labels, while macro-F1 weights labels equally. With reference abstracts, zero-shot GPT-4 led the three-way SCitance test with 80.1 micro-F1 and 79.1 macro-F1 (Table 2, p. 271)."
source: "[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]"
citekey: alvarezZeroShotScientificClaim2024
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/alvarezZeroShotScientificClaim2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "3"
check_detail_check: "minor (supported, supported, supported, supported, partly; by another model)"
check_decision_model_score: 0.84
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M5-H4
tripod_llm_pct: 57pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

## Evidence

GPT-4 zero-shot checked 91 biomedical citation sentences against their paired SCitance abstracts for support, contradiction, or insufficient evidence and outperformed all tested models (F1 score = 80.1).

> "Yes Citance-abstract pairs Zero-shot GPT-4 80.1 79.1"<span class="cite" data-cite="Alvarez et al., 2024, p. 3, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 3
> **Caption:** The quote from Alvarez et al., 2024, p. 3, Results, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Three-way abstract-level citance veracity classification (SUPPORTS, CONTRADICTS, NOT_ENOUGH_INFO).
>
> **Outcome measured:** accuracy: Micro-F1 = 80.1 points (0-100) (PDF page 3); accuracy: Macro-F1 = 79.1 points (0-100) (PDF page 3).
>
> **Index test (AI system):** GPT-4 (gpt-4-0613) via OpenAI API, temperature 0.2, zero-shot prompt predicting veracity token and rationale.

### How?

> **Reference test:** SCitance gold labels (SciFact annotator Support/NEI labels and GPT-3.5-generated Refute negations verified by GPT-4).

### When?

> **Timeframe:** Experiment dates not reported; gpt-4-0613 (OpenAI, 2023), SciFact (2020), published August 2024.

### Who?

> **Population:** SCitance test set of 91 biomedical citance-abstract pairs derived from SciFact (35 Support, 39 Refute, 17 NEI).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| SCitance test set size | 91 | instances | 2 |
| Zero-shot GPT-4 Micro-F1 on SCitance (with NEI) | 80.1 | points (0-100) | 3 |
| Zero-shot GPT-4 Macro-F1 on SCitance (with NEI) | 79.1 | points (0-100) | 3 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Prompt wording matters|CVT V-V1 - Small changes to prompt wording could substantially change verification performance.]]: The zero-shot citation score may not hold under different prompt wording
- [[sysrev/dgraph/caveats/CVT - Complex sentences remain difficult|CVT V-V2 - Even the best prompts did not prevent errors on some naturally occurring citation sentences with complex structure.]]: The zero-shot score does not mean the model reliably handles complex citation sentences
- [[sysrev/dgraph/caveats/CVT - Explanations went unevaluated|CVT V-V4 - The study did not assess whether models could explain their claim verification decisions.]]: The zero-shot score measures labels rather than the quality of explanations
- [[sysrev/dgraph/caveats/CVT - One biomedical data source|CVT V-V5 - The study tested verification only on biomedical material from SciFact and its derived citation dataset.]]: The zero-shot citation result does not establish performance outside the tested biomedical domain

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]: Zero-shot verification shows that the resulting citation pairs support a workable benchmark
- [[sysrev/dgraph/claims/CLM - LLMs can check citation sentences against evidence without rewriting them as single claims|CLM C-C3 - LLMs can check citation sentences against evidence without rewriting them as single claims.]]: The zero-shot test checks citation sentences against abstracts without rewriting them


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/1c8b37375963.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/82809238afca.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/a2a0bbe1a2e1.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/af907dd66ffb.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/98f91d8f63b8.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/40885b5af212.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/636af01a4e4c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/2f5dbce1313c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d618c2db6155.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/2f705800d799.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/31df69b4c123.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/e25f5c2d778d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/2fa056a43b4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/03d8783b4632.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-4 zero-shot checked 91 biomedical citation sentences against their paired SCitance abstracts for support, contradiction, or insufficient evidence and outperformed all tested models (F1 score = 80.1). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures zero-shot GPT-4 accuracy on scientific claim verification using citation-abstract pairs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data/CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]; [[sysrev/dgraph/claims/CLM - LLMs can check citation sentences against evidence without rewriting them as single claims/CLM C-C3 - LLMs can check citation sentences against evidence without rewriting them as single claims.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-dc85-7c29-9c49-d782c2040d4f |
| `draftID` | E-F1 |
| `title` | Primary: Zero-shot leads three-way citation verification |
| `summary` | Primary: Zero-shot leads three-way citation verification. F1 combines precision and recall; micro-F1 pools decisions across labels, while macro-F1 weights labels equally. With reference abstracts, zero-shot GPT-4 led the three-way SCitance test with 80.1 micro-F1 and 79.1 macro-F1 (Table 2, p. 271). |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 3 |
| `check_detail_check` | minor (supported, supported, supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.84 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Claim verification and conclusion judging |

</details>
