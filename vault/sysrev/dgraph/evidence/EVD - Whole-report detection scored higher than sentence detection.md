---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - PubMedBERT plus rules checked whether CONSORT-TM biomedical trial reports mentioned reporting items anywhere, against human labels (overall F1 score: 0.95; mean across items: 0.79; at least 0.8 for 26 of 36 items)."
evd_tier: primary
evd_tier_reason: "Reports overall article-level CONSORT checklist completeness detection across all 36 evaluated items."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Text classifiers can help screen trial reports for whether they report specific checklist items|CLM C-C2 - Text classifiers can help screen trial reports for whether they report specific checklist items.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-6238-7f0d-a523-cb5cc6f57ce0
draftID: E-F14
title: "Whole-report detection scored higher than sentence detection"
summary: "Whole-report detection scored higher than sentence detection. Against human labels, PubMedBERT plus rules scored 0.95 micro-F1 and 0.79 macro-F1 for report-level detection, versus 0.71 and 0.64 for sentence detection (Table S2, p. 34). At the report level, 26 of 36 items reached at least 0.8 F1 (Item-level results, p. 14)."
source: "[[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]"
citekey: jiangTextClassificationModels2024
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
  - "paper/jiangTextClassificationModels2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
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
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "14"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.81
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M6-H2
tripod_llm_pct: 64pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]

## Evidence

PubMedBERT plus rules checked whether CONSORT-TM biomedical trial reports mentioned reporting items anywhere, against human labels (overall F1 score: 0.95; mean across items: 0.79; at least 0.8 for 26 of 36 items).

> "The article-level classification results combine both the best-performing PubMedBERT model (2b to 25) and the rule-based method (1a and 1b), reaching high micro-F1 score of 0.95 (Supplementary File Table S2)."<span class="cite" data-cite="Jiang et al., 2024, p. 14, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Jiang et al., 2024, p. 14, Results, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-evd-E-F14-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Article-level presence of at least one sentence reporting each of 36 CONSORT items.
>
> **Outcome measured:** accuracy: Article-level Micro-F1 = 0.95 proportion (PDF page 34); accuracy: Article-level Macro-F1 = 0.79 proportion (PDF page 34).
>
> **Index test (AI system):** Best-performing fine-tuned PubMedBERT (2b-25) combined with rule-based classifier (1a, 1b).

### How?

> **Reference test:** Human article-level presence annotations for 36 CONSORT checklist items (1a-25 excluding 2a).

### When?

> **Timeframe:** Preprint posted April 1, 2024; PubMedBERT released 2021; CONSORT-TM published 2021.

### Who?

> **Population:** 50 RCT publications from CONSORT-TM, biomedical domain, publication years not reported.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangTextClassificationModels2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Article-level Micro-F1 | 0.95 | proportion | 34 |
| Article-level Micro-F1 SD | 0.01 | proportion | 34 |
| Article-level Macro-F1 | 0.79 | proportion | 34 |
| Article-level Macro-F1 SD | 0.03 | proportion | 34 |
| Total evaluated items | 36 | items | 14 |
| Items with article-level F1 >= 0.8 | 26 | items | 14 |
| Article-level F1 threshold | 0.8 | proportion | 14 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Detection is not an adherence check|CVT V-V3 - The models detected whether reports mentioned checklist items, not whether the reporting or methods were adequate.]]: Flagging an item in a report does not show that the report meets the guideline for that item

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Text classifiers can help screen trial reports for whether they report specific checklist items|CLM C-C2 - Text classifiers can help screen trial reports for whether they report specific checklist items.]]: Whole-report recognition scores show how well the classifier flags reported items


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/7cec598cb66c.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/d8f3c25ddef5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/a2c947d60def.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f4040f9ff6e5.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/94bdc48ae3d8.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/c7f2f82c88ee.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/cab2c9fdf9d2.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/d0eea0e2aa22.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2158050ac9a8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f1a5d18031ef.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/6d5a734f5f4f.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/c4d4084fbf99.txt` |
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
| `aliases` | EVD - PubMedBERT plus rules checked whether CONSORT-TM biomedical trial reports mentioned reporting items anywhere, against human labels (overall F1 score: 0.95; mean across items: 0.79; at least 0.8 for 26 of 36 items). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports overall article-level CONSORT checklist completeness detection across all 36 evaluated items. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Text classifiers can help screen trial reports for whether they report specific checklist items/CLM C-C2 - Text classifiers can help screen trial reports for whether they report specific checklist items.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-6238-7f0d-a523-cb5cc6f57ce0 |
| `draftID` | E-F14 |
| `title` | Whole-report detection scored higher than sentence detection |
| `summary` | Whole-report detection scored higher than sentence detection. Against human labels, PubMedBERT plus rules scored 0.95 micro-F1 and 0.79 macro-F1 for report-level detection, versus 0.71 and 0.64 for sentence detection (Table S2, p. 34). At the report level, 26 of 36 items reached at least 0.8 F1 (Item-level results, p. 14). |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 14 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
