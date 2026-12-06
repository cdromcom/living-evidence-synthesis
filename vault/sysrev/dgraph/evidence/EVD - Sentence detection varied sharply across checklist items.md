---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - PubMedBERT checked CONSORT-TM biomedical trial sentences against human labels (F1 score above 0.8 for 8 of 34 reporting items; below 0.5 for 9 items; 0.00 for changes to trial design and changes to outcomes)."
evd_tier: primary
evd_tier_reason: "Reports fine-grained item-level sentence performance of the best PubMedBERT model across all 34 checklist items."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports|CLM C-C1 - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-60ea-7178-982e-7d8b708de0d2
draftID: E-F12
title: "Sentence detection varied sharply across checklist items"
summary: "Sentence detection varied sharply across checklist items. Against human labels, PubMedBERT scored above 0.8 F1 on 8 of 34 items and below 0.5 on 9 items (Item-level results, p. 14). Eligibility criteria scored 0.88 F1, versus 0.00 for both trial design changes and outcome changes (Table S2, p. 33). This finding is not yet confirmed by a human."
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
check_decision_model_score: 0.92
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

PubMedBERT checked CONSORT-TM biomedical trial sentences against human labels (F1 score above 0.8 for 8 of 34 reporting items; below 0.5 for 9 items; 0.00 for changes to trial design and changes to outcomes).

> "The best-performing PubMedBERT model yields over 0.8 F1 score for 8 items at the sentence level (out of 34), all of which contain more than 100 instances in the dataset (Supplementary File Table S2)."<span class="cite" data-cite="Jiang et al., 2024, p. 14, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Jiang et al., 2024, p. 14, Results, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-evd-E-F12-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Individual sentence-level recognition of each of 34 fine-grained CONSORT checklist items.
>
> **Outcome measured:** accuracy: Sentence-level F1 (3b) = 0.00 proportion (PDF page 33); accuracy: Sentence-level F1 (6b) = 0.00 proportion (PDF page 33).
>
> **Index test (AI system):** Best-performing fine-tuned PubMedBERT (all section headers plus surrounding sentence context).

### How?

> **Reference test:** Human sentence-level annotations for 34 CONSORT checklist items (2b-25) in CONSORT-TM.

### When?

> **Timeframe:** Preprint posted April 1, 2024; PubMedBERT released 2021; CONSORT-TM published 2021.

### Who?

> **Population:** 50 RCT publications from CONSORT-TM (10,709 sentences), biomedical domain, publication years not reported.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangTextClassificationModels2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total sentence-level items | 34 | items | 14 |
| High-performance F1 threshold | 0.8 | proportion | 14 |
| Items with F1 > 0.8 | 8 | items | 14 |
| Instance threshold for high-performing items | 100 | instances | 14 |
| Low-performance F1 threshold | 0.5 | proportion | 14 |
| Items with F1 < 0.5 | 9 | items | 14 |
| Sentence-level F1 for 3b | 0.00 | proportion | 33 |
| Sentence-level F1 for 6b | 0.00 | proportion | 33 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Few examples of rare items|CVT V-V1 - The small training set contained few examples of infrequently reported checklist items.]]: Rare items had little training coverage, which limits how well the model could learn them
- [[sysrev/dgraph/caveats/CVT - Detection is not an adherence check|CVT V-V3 - The models detected whether reports mentioned checklist items, not whether the reporting or methods were adequate.]]: Recognizing an individual item does not establish that it was reported adequately
- [[sysrev/dgraph/caveats/CVT - Some human labels were harder to distinguish|CVT V-V7 - Human annotators agreed less on closely related checklist items, making those labels a less certain reference.]]: Scores for closely related items rely on labels with lower human agreement

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports|CLM C-C1 - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports.]]: The item-level scores show which common checklist items the classifier recognized well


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
| `aliases` | EVD - PubMedBERT checked CONSORT-TM biomedical trial sentences against human labels (F1 score above 0.8 for 8 of 34 reporting items; below 0.5 for 9 items; 0.00 for changes to trial design and changes to outcomes). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports fine-grained item-level sentence performance of the best PubMedBERT model across all 34 checklist items. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports/CLM C-C1 - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-60ea-7178-982e-7d8b708de0d2 |
| `draftID` | E-F12 |
| `title` | Sentence detection varied sharply across checklist items |
| `summary` | Sentence detection varied sharply across checklist items. Against human labels, PubMedBERT scored above 0.8 F1 on 8 of 34 items and below 0.5 on 9 items (Item-level results, p. 14). Eligibility criteria scored 0.88 F1, versus 0.00 for both trial design changes and outcome changes (Table S2, p. 33). This finding is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 14 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
