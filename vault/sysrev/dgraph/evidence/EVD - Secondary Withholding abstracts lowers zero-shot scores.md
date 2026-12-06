---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 zero-shot classified biomedical SCitance citation sentences as supported or contradicted against the reference labels and scored lower without the cited abstracts (F1 score = 69.7)."
evd_tier: secondary
evd_tier_reason: "Ablation without evidence abstracts assessing whether zero-shot GPT-4 exploits artifacts from automatic negation generation."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]"
  - "[[sysrev/dgraph/claims/CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences|CLM C-C5 - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-df8a-7155-9c19-b9526a2d4ce1
draftID: E-F15
title: "Secondary: Withholding abstracts lowers zero-shot scores"
summary: "Secondary: Withholding abstracts lowers zero-shot scores. On binary SCitance verification, zero-shot GPT-4 scored 69.7 micro-F1 and 68.4 macro-F1 without the abstracts, below its scores with them (Table 2, p. 271). The drop flagged in the automated check is not yet confirmed by a human."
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
check_detail_check: "minor (supported, supported, supported, partly; by another model)"
check_decision_model_score: 0.63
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

GPT-4 zero-shot classified biomedical SCitance citation sentences as supported or contradicted against the reference labels and scored lower without the cited abstracts (F1 score = 69.7).

> "No Citance-only Zero-shot GPT-4 69.7 68.4"<span class="cite" data-cite="Alvarez et al., 2024, p. 3, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 3
> **Caption:** The quote from Alvarez et al., 2024, p. 3, Results, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-evd-E-F15-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary citance veracity classification without evidence abstracts (bias ablation).
>
> **Outcome measured:** accuracy: Micro-F1 = 69.7 points (0-100) (PDF page 3); accuracy: Macro-F1 = 68.4 points (0-100) (PDF page 3).
>
> **Index test (AI system):** GPT-4 (gpt-4-0613), temperature 0.2, zero-shot citance-only prompt estimating whether literature SUPPORTS or CONTRADICTS.

### How?

> **Reference test:** SCitance gold labels (SciFact Support labels and GPT-3.5-generated Refute negations verified by GPT-4).

### When?

> **Timeframe:** Experiment dates not reported; gpt-4-0613 (OpenAI, 2023), SciFact (2020), published August 2024.

### Who?

> **Population:** SCitance test set Support and Refute citances only (35 Support, 39 Refute; no evidence abstracts, NEI excluded).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Zero-shot GPT-4 Micro-F1 on SCitance (no NEI, citance-only) | 69.7 | points (0-100) | 3 |
| Zero-shot GPT-4 Macro-F1 on SCitance (no NEI, citance-only) | 68.4 | points (0-100) | 3 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]: The zero-shot score drop without abstracts shows that verification benefited from the evidence text
- [[sysrev/dgraph/claims/CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences|CLM C-C5 - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.]]: The zero-shot score fell when only the citation sentence was available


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
| `aliases` | EVD - GPT-4 zero-shot classified biomedical SCitance citation sentences as supported or contradicted against the reference labels and scored lower without the cited abstracts (F1 score = 69.7). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Ablation without evidence abstracts assessing whether zero-shot GPT-4 exploits artifacts from automatic negation generation. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data/CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]; [[sysrev/dgraph/claims/CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences/CLM C-C5 - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-df8a-7155-9c19-b9526a2d4ce1 |
| `draftID` | E-F15 |
| `title` | Secondary: Withholding abstracts lowers zero-shot scores |
| `summary` | Secondary: Withholding abstracts lowers zero-shot scores. On binary SCitance verification, zero-shot GPT-4 scored 69.7 micro-F1 and 68.4 macro-F1 without the abstracts, below its scores with them (Table 2, p. 271). The drop flagged in the automated check is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 3 |
| `check_detail_check` | minor (supported, supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.63 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Claim verification and conclusion judging |

</details>
