---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke PURE with PubMedBERT improved on baseline PURE at extracting checklist terms in PubMed Central trial protocols and results reports when scored only on sentences with expert-marked terms (F1 score: 0.613 exact; 0.746 allowing overlap)."
evd_tier: primary
evd_tier_reason: "Directly evaluates the enhanced term extraction model's upper-bound accuracy on sentences containing term annotations."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors|CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]"
  - "[[sysrev/dgraph/claims/CLM - Term extraction models struggle to find the exact boundaries of text that reports checklist items|CLM C-C4a - Term extraction models struggle to find the exact boundaries of text that reports checklist items.]]"
  - "[[sysrev/dgraph/claims/CLM - Section headings and sentence positions help models extract checklist terms from trial publications|CLM C-C4b - Section headings and sentence positions help models extract checklist terms from trial publications.]]"
  - "[[sysrev/dgraph/claims/CLM - Screening sentences for checklist items before extracting terms may improve term extraction|CLM C-C4c - Screening sentences for checklist items before extracting terms may improve term extraction.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4f-0d26-75d4-8b58-44f6e083ef5a
draftID: E-F10
title: "Enhanced extraction improved on known positive sentences"
summary: "Enhanced extraction improved on known positive sentences. On sentences with expert-marked terms, enhanced PURE reached exact-match F1 of 0.613 and overlap F1 of 0.746, both above baseline (Table 4, p. 13). Experts identified the positive sentences, so this comparison did not test an automated screening step."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]"
citekey: jiangSPIRITCONSORTTMCorpusAssessing2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
  - "paper/jiangSPIRITCONSORTTMCorpusAssessing2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/high"
page: "13"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.76
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 76pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]

## Evidence

Bespoke PURE with PubMedBERT improved on baseline PURE at extracting checklist terms in PubMed Central trial protocols and results reports when scored only on sentences with expert-marked terms (F1 score: 0.613 exact; 0.746 allowing overlap).

> "Our model 0.714 [0.699-0.728] 0.537 [0.531-0.542] 0.613 [0.604-0.622] 0.886 [0.881-0.889] 0.644 [0.637-0.650] 0.746 [0.741-0.750]"<span class="cite" data-cite="Jiang et al., 2025, p. 13, Technical Validation">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Jiang et al., 2025, p. 13, Technical Validation, highlighted on the page.
>
> ![[jiangSPIRITCONSORTTMCorpusAssessing2025-evd-E-F10-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Exact and overlapping word/phrase spans describing 22 specific RCT checklist characteristics..
>
> **Outcome measured:** accuracy: Strict precision = 0.714 proportion (PDF page 13); accuracy: Strict recall = 0.537 proportion (PDF page 13); accuracy: Strict F1 = 0.613 proportion (PDF page 13); accuracy: Lenient precision = 0.886 proportion (PDF page 13); accuracy: Lenient recall = 0.644 proportion (PDF page 13); accuracy: Lenient F1 = 0.746 proportion (PDF page 13).
>
> **Index test (AI system):** Enhanced PURE span-prediction NER model with PubMedBERT encoder, prepended top-level section header, and relative sentence position embedding..

### How?

> **Reference test:** Expert-annotated ground-truth term-level spans across 22 SPIRIT/CONSORT checklist items and baseline PURE..

### When?

> **Timeframe:** Protocols Jan 2011-Aug 2022 (searched Aug-Sep 2022); PubMedBERT (2021); PURE (2021); preprint Jan 15, 2025..

### Who?

> **Population:** Test sentences containing positive term annotations from 20 RCT protocol-results pairs (40 articles), excluding disjoint spans..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Strict precision (Our model, positive sentences) | 0.714 | proportion | 13 |
| Strict precision 95% CI | 0.699-0.728 | proportion | 13 |
| Strict recall (Our model, positive sentences) | 0.537 | proportion | 13 |
| Strict recall 95% CI | 0.531-0.542 | proportion | 13 |
| Strict F1 (Our model, positive sentences) | 0.613 | proportion | 13 |
| Strict F1 95% CI | 0.604-0.622 | proportion | 13 |
| Lenient precision (Our model, positive sentences) | 0.886 | proportion | 13 |
| Lenient precision 95% CI | 0.881-0.889 | proportion | 13 |
| Lenient recall (Our model, positive sentences) | 0.644 | proportion | 13 |
| Lenient recall 95% CI | 0.637-0.650 | proportion | 13 |
| Lenient F1 (Our model, positive sentences) | 0.746 | proportion | 13 |
| Lenient F1 95% CI | 0.741-0.750 | proportion | 13 |
| Confidence interval level | 95 | % | 13 |

## Caveats

> [!info] Caveats applying to this evidence

#### Corpus scope

- [[sysrev/dgraph/caveats/CVT - Source coverage|CVT V-V1 - PubMed Central trial publications may not represent all randomized trial publications.]]: The term extraction benchmark may not generalize to trial publications outside PubMed Central

- [[sysrev/dgraph/caveats/CVT - Trial design|CVT V-V4 - The corpus covers parallel-group intervention effectiveness trials, not trial designs that need reporting guideline extensions.]]: The term benchmark does not establish performance on trial designs that need guideline extensions

#### Annotation limits

- [[sysrev/dgraph/caveats/CVT - Presence, not adherence|CVT V-V3 - The corpus marks text related to reporting checklist items but does not judge whether reports follow the recommendations.]]: Extracting a text span does not establish that the checklist item was reported adequately

- [[sysrev/dgraph/caveats/CVT - Single annotation after reconciliation|CVT V-V7 - After the initial double annotation, only one expert labeled each remaining protocol and results pair.]]: Some reference term spans came from a single expert without a duplicate check

#### Evaluation limits

- [[sysrev/dgraph/caveats/CVT - No external validation|CVT V-V5 - The authors tested the models only on their own curated test set, without external validation.]]: The term extraction result has not been checked on an external test set

- [[sysrev/dgraph/caveats/CVT - Discontinuous terms|CVT V-V6 - The term extraction benchmark excluded annotations whose words did not form a continuous span.]]: The term extraction score does not show how well the model handles spans split across the text

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors|CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]: The term extraction result shows how well a tested model finds specific mentions of checklist items
- [[sysrev/dgraph/claims/CLM - Term extraction models struggle to find the exact boundaries of text that reports checklist items|CLM C-C4a - Term extraction models struggle to find the exact boundaries of text that reports checklist items.]]: The comparison of exact and overlapping matches shows the effect of boundary errors
- [[sysrev/dgraph/claims/CLM - Section headings and sentence positions help models extract checklist terms from trial publications|CLM C-C4b - Section headings and sentence positions help models extract checklist terms from trial publications.]]: The extraction benchmark provides a comparison for testing the benefit of section context
- [[sysrev/dgraph/claims/CLM - Screening sentences for checklist items before extracting terms may improve term extraction|CLM C-C4c - Screening sentences for checklist items before extracting terms may improve term extraction.]]: Evaluation on all or only positive sentences informs whether screening sentences first might help


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/a432a8510dd6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/bc2ac86f48e8.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:04 | `adjudicate-v2.md` (not in a git repository) | `responses/38167dc5d3cb.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/354f27c69573.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/1a6eb30d6a28.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/31d13e2bca9c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/b4618fafa91f.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/af2af1d5a7f5.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/330fc182d41e.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/72c257b1693a.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/2e74c9176f6e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/2b0251798217.txt` |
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
| `aliases` | EVD - Bespoke PURE with PubMedBERT improved on baseline PURE at extracting checklist terms in PubMed Central trial protocols and results reports when scored only on sentences with expert-marked terms (F1 score: 0.613 exact; 0.746 allowing overlap). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates the enhanced term extraction model's upper-bound accuracy on sentences containing term annotations. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors/CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]; [[sysrev/dgraph/claims/CLM - Term extraction models struggle to find the exact boundaries of text that reports checklist items/CLM C-C4a - Term extraction models struggle to find the exact boundaries of text that reports checklist items.]]; [[sysrev/dgraph/claims/CLM - Section headings and sentence positions help models extract checklist terms from trial publications/CLM C-C4b - Section headings and sentence positions help models extract checklist terms from trial publications.]]; [[sysrev/dgraph/claims/CLM - Screening sentences for checklist items before extracting terms may improve term extraction/CLM C-C4c - Screening sentences for checklist items before extracting terms may improve term extraction.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4f-0d26-75d4-8b58-44f6e083ef5a |
| `draftID` | E-F10 |
| `title` | Enhanced extraction improved on known positive sentences |
| `summary` | Enhanced extraction improved on known positive sentences. On sentences with expert-marked terms, enhanced PURE reached exact-match F1 of 0.613 and overlap F1 of 0.746, both above baseline (Table 4, p. 13). Experts identified the positive sentences, so this comparison did not test an automated screening step. |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025/Jiang et al. 2025]] |
| `citekey` | jiangSPIRITCONSORTTMCorpusAssessing2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTTMCorpusAssessing2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/reporting-guideline-adherence-and-misreporting |
| `page` | 13 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.76 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
