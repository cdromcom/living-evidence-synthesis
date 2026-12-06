---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - A majority-class baseline drawn from 80 non-test pairs checked reporting in 40 SPIRIT-CONSORT-TM trial reports and trailed GPT-5 and Qwen-2.5 (F1 score 0.712; accuracy 0.780; Gwet's AC1 0.693; negligible time)."
evd_tier: secondary
evd_tier_reason: "Provides the majority class baseline benchmark needed to interpret whether LLM performance exceeds trivial class-imbalance prediction."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d50-fc84-7b26-8b7f-fdbf9bbd8ce5
draftID: E-F3
title: "Most frequent answers scored below both models"
summary: "Most frequent answers scored below both models. Secondary. Against expert reporting labels, the majority-class baseline scored 0.712 F1, 0.780 accuracy, and 0.693 Gwet’s AC1, below both LLMs (Table 3, pp. 15–16). Its processing time was negligible compared with either model (Table 3, pp. 15–16)."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]"
citekey: jiangSPIRITCONSORTELMElementLevelAnnotated2026
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
  - "paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "16"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.83
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L6-M4-H1
tripod_llm_pct: 77pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]

## Evidence

A majority-class baseline drawn from 80 non-test pairs checked reporting in 40 SPIRIT-CONSORT-TM trial reports and trailed GPT-5 and Qwen-2.5 (F1 score 0.712; accuracy 0.780; Gwet's AC1 0.693; negligible time).

> "Majority class 0.712 (0.670–0.754) 0.780 (0.742–0.816) 0.693 (0.631–0.751) Negligible"<span class="cite" data-cite="Jiang et al., 2026, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Jiang et al., 2026, p. 16, Results, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Element-level RCT reporting completeness across SPIRIT 2013 and CONSORT 2010 checklist items.
>
> **Outcome measured:** accuracy: F1 = 0.712 proportion (PDF page 16); accuracy: Accuracy = 0.780 proportion (PDF page 16); consistency: Gwet's AC1 = 0.693 none (PDF page 16); time: Processing time = Negligible minutes per article (PDF page 16).
>
> **Index test (AI system):** Majority class baseline assigning the most frequent option from the 80 training/non-test pairs.

### How?

> **Reference test:** Expert element-level annotations in SPIRIT-CONSORT-ELM.

### When?

> **Timeframe:** Experiments run Feb 3–20, 2026; SPIRIT-CONSORT-TM (2025).

### Who?

> **Population:** Test split of 40 RCT articles (20 protocol-results pairs) from SPIRIT-CONSORT-TM across 119 element-level questions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Non-test pairs for majority class | 80 | article pairs | 13 |
| Majority class F1 | 0.712 | proportion | 16 |
| Confidence level | 95 | % | 15 |
| Majority class F1 95% CI | 0.670–0.754 | proportion | 16 |
| Majority class Accuracy | 0.780 | proportion | 16 |
| Majority class Accuracy 95% CI | 0.742–0.816 | proportion | 16 |
| Majority class Gwet's AC1 | 0.693 | none | 16 |
| Majority class Gwet's AC1 95% CI | 0.631–0.751 | none | 16 |
| Majority class Time | Negligible | minutes per article | 16 |
| Number of questions | 119 | questions | 16 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]: The majority-class baseline shows that always choosing the common response scored lower


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/331781596bc2.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/8049440dd411.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:04 | `adjudicate-v2.md` (not in a git repository) | `responses/1ec8190877dd.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/6e56c6e50ebc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/a7dfe536a8e0.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/c30ccf86dced.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/57bb974fd581.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/e9145a834617.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/7684eed556b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/93dfc5c02ac1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/ed64c9f62428.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/35f772a8b06f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/27c5559fb3bb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/6f7d2462d488.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/d347a0420194.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/ce6c7e600827.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/48e4da0f9e5d.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/4b2ff321ddeb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o4-h1b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - A majority-class baseline drawn from 80 non-test pairs checked reporting in 40 SPIRIT-CONSORT-TM trial reports and trailed GPT-5 and Qwen-2.5 (F1 score 0.712; accuracy 0.780; Gwet's AC1 0.693; negligible time). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides the majority class baseline benchmark needed to interpret whether LLM performance exceeds trivial class-imbalance prediction. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example/CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d50-fc84-7b26-8b7f-fdbf9bbd8ce5 |
| `draftID` | E-F3 |
| `title` | Most frequent answers scored below both models |
| `summary` | Most frequent answers scored below both models. Secondary. Against expert reporting labels, the majority-class baseline scored 0.712 F1, 0.780 accuracy, and 0.693 Gwet’s AC1, below both LLMs (Table 3, pp. 15–16). Its processing time was negligible compared with either model (Table 3, pp. 15–16). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.83 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
