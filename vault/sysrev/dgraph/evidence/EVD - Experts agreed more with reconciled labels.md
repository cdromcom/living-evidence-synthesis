---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Two experts checking reporting in 50 SPIRIT-CONSORT-ELM trial reports agreed less with each other than with the reconciled labels used to judge the models (Gwet's AC1 0.782 vs. 0.893 and 0.891)."
evd_tier: secondary
evd_tier_reason: "Quantifies reliability of the human reference standard used to train and evaluate the automated pipeline."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d50-fe25-736c-83af-fcc39b378575
draftID: E-F6
title: "Experts agreed more with reconciled labels"
summary: "Experts agreed more with reconciled labels. Secondary. On reporting judgments for 50 double-annotated reports, the experts agreed on 86.5% of answers, with mean Gwet’s AC1 of 0.782 (Inter-annotator agreement, p. 15). Against labels they reconciled together, their individual reporting agreement rose to 0.893 and 0.891 on Gwet’s AC1 (Inter-annotator agreement, p. 15)."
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
page: "15"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.89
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

Two experts checking reporting in 50 SPIRIT-CONSORT-ELM trial reports agreed less with each other than with the reconciled labels used to judge the models (Gwet's AC1 0.782 vs. 0.893 and 0.891).

> "Inter-annotator agreement was assessed using 50 double-annotated articles (25 pairs). The overall percentage agreement was 86.5%, with a mean Gwet’s AC1 of 0.782 (SD=0.219) and a median of 0.821 (IQR=0.251)."<span class="cite" data-cite="Jiang et al., 2026, p. 15, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Jiang et al., 2026, p. 15, Results, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F6-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Inter-rater reliability of element-level SPIRIT/CONSORT reporting annotations.
>
> **Outcome measured:** consistency: Overall percentage agreement = 86.5 % (PDF page 15); consistency: Mean Gwet's AC1 (inter-annotator) = 0.782 none (PDF page 15); consistency: Median Gwet's AC1 (inter-annotator) = 0.821 none (PDF page 15); consistency: Mean Gwet's AC1 vs reconciled (annotator 1) = 0.893 none (PDF page 15); consistency: Mean Gwet's AC1 vs reconciled (annotator 2) = 0.891 none (PDF page 15).
>
> **Index test (AI system):** Not reported.

### How?

> **Reference test:** Independent double annotation by two experts (XY and AWB) and reconciled consensus annotations.

### When?

> **Timeframe:** SPIRIT-CONSORT-TM (2025); human annotation dates Not reported.

### Who?

> **Population:** 50 double-annotated RCT articles (25 protocol-results pairs) from SPIRIT-CONSORT-ELM across 119 questions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Double-annotated articles | 50 | articles | 15 |
| Double-annotated pairs | 25 | protocol-results pairs | 15 |
| Overall percentage agreement | 86.5 | % | 15 |
| Mean Gwet's AC1 | 0.782 | none | 15 |
| Gwet's AC1 SD | 0.219 | none | 15 |
| Median Gwet's AC1 | 0.821 | none | 15 |
| Gwet's AC1 IQR | 0.251 | none | 15 |
| Highest question agreement | 1.00 | proportion | 15 |
| Lowest question agreement | 0.33 | proportion | 15 |
| Annotator 1 Gwet's AC1 vs reconciled | 0.893 | none | 15 |
| Annotator 2 Gwet's AC1 vs reconciled | 0.891 | none | 15 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Snippets sometimes lacked context|CVT V-V5 - Some pre-extracted snippets lacked enough context for expert annotators to judge reporting without reading the full text.]]: The experts sometimes needed to inspect full reports rather than rely on the supplied snippets

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]: Disagreement between experts puts the reliability of model judgments in context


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
| `aliases` | EVD - Two experts checking reporting in 50 SPIRIT-CONSORT-ELM trial reports agreed less with each other than with the reconciled labels used to judge the models (Gwet's AC1 0.782 vs. 0.893 and 0.891). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies reliability of the human reference standard used to train and evaluate the automated pipeline. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use/CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d50-fe25-736c-83af-fcc39b378575 |
| `draftID` | E-F6 |
| `title` | Experts agreed more with reconciled labels |
| `summary` | Experts agreed more with reconciled labels. Secondary. On reporting judgments for 50 double-annotated reports, the experts agreed on 86.5% of answers, with mean Gwet’s AC1 of 0.782 (Inter-annotator agreement, p. 15). Against labels they reconciled together, their individual reporting agreement rose to 0.893 and 0.891 on Gwet’s AC1 (Inter-annotator agreement, p. 15). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 15 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
