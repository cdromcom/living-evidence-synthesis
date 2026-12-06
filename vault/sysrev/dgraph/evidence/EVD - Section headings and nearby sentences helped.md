---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - PubMedBERT checked CONSORT-TM biomedical trial sentences for reporting items and beat the sentence-only baseline with all section headers and nearby sentences (overall F1 score: 0.71; mean across items: 0.64; AUC: 0.96)."
evd_tier: primary
evd_tier_reason: "Reports the best-performing PubMedBERT model incorporating surrounding sentence context and nested section headers."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports|CLM C-C1 - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports.]]"
  - "[[sysrev/dgraph/claims/CLM - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items|CLM C-C4a - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items.]]"
  - "[[sysrev/dgraph/claims/CLM - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items|CLM C-C4b - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-5d1f-7745-880f-09f7d98d26a5
draftID: E-F7
title: "Section headings and nearby sentences helped"
summary: "Section headings and nearby sentences helped. Against human sentence labels, PubMedBERT with headings and context reached 0.71 micro-F1 versus 0.65 for the sentence-only baseline (Table 2, p. 13). F1 balances precision and recall; micro-F1 pools predictions, while macro-F1 gives each item equal weight. Macro-F1 rose from 0.59 to 0.64, and AUC, the area under the receiver operating characteristic ..."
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
page: "13"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.88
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

PubMedBERT checked CONSORT-TM biomedical trial sentences for reporting items and beat the sentence-only baseline with all section headers and nearby sentences (overall F1 score: 0.71; mean across items: 0.64; AUC: 0.96).

> "(B) + contextual information * 0.72 (0.02) 0.71 (0.03) 0.71 (0.02) 0.64 (0.02) 0.96 (0.01)"<span class="cite" data-cite="Jiang et al., 2024, p. 13, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Jiang et al., 2024, p. 13, Results, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 13
> **Caption:** Table 2 of Jiang et al. 2024, the table that the numbers come from.
>
> ![[jiangTextClassificationModels2024-src-table2-p13.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence of 34 fine-grained CONSORT 2010 reporting checklist items per sentence.
>
> **Outcome measured:** accuracy: Precision = 0.72 proportion (PDF page 13); accuracy: Recall = 0.71 proportion (PDF page 13); accuracy: Micro-F1 = 0.71 proportion (PDF page 13); accuracy: Macro-F1 = 0.64 proportion (PDF page 13); accuracy: AUC = 0.96 proportion (PDF page 13).
>
> **Index test (AI system):** Fine-tuned PubMedBERT with all section headers [B] plus preceding and trailing sentences ([CLS] classification).

### How?

> **Reference test:** Human sentence-level CONSORT annotations (34 items) and baseline PubMedBERT [A].

### When?

> **Timeframe:** Preprint posted April 1, 2024; PubMedBERT released 2021; CONSORT-TM published 2021.

### Who?

> **Population:** 50 RCT publications from CONSORT-TM (10,709 sentences), biomedical domain, publication years not reported.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangTextClassificationModels2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| McNemar's test p-value vs baseline | < 0.0001 | p-value | 13 |
| Precision | 0.72 | proportion | 13 |
| Precision SD | 0.02 | proportion | 13 |
| Recall | 0.71 | proportion | 13 |
| Recall SD | 0.03 | proportion | 13 |
| Micro-F1 | 0.71 | proportion | 13 |
| Micro-F1 SD | 0.02 | proportion | 13 |
| Macro-F1 | 0.64 | proportion | 13 |
| Macro-F1 SD | 0.02 | proportion | 13 |
| AUC | 0.96 | proportion | 13 |
| AUC SD | 0.01 | proportion | 13 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Few examples of rare items|CVT V-V1 - The small training set contained few examples of infrequently reported checklist items.]]: The best model still trained on few examples of rare items
- [[sysrev/dgraph/caveats/CVT - Detection is not an adherence check|CVT V-V3 - The models detected whether reports mentioned checklist items, not whether the reporting or methods were adequate.]]: The best sentence classifier was not tested on whether trial methods were appropriate
- [[sysrev/dgraph/caveats/CVT - Some human labels were harder to distinguish|CVT V-V7 - Human annotators agreed less on closely related checklist items, making those labels a less certain reference.]]: Some model disagreements were against labels that humans also found hard to distinguish

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports|CLM C-C1 - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports.]]: The best sentence classifier establishes overall performance against human labels
- [[sysrev/dgraph/claims/CLM - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items|CLM C-C4a - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items.]]: The fine-tuned text classifier provides the comparison point
- [[sysrev/dgraph/claims/CLM - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items|CLM C-C4b - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items.]]: The fine-tuned classifier provides a benchmark for prompted recognition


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
| `aliases` | EVD - PubMedBERT checked CONSORT-TM biomedical trial sentences for reporting items and beat the sentence-only baseline with all section headers and nearby sentences (overall F1 score: 0.71; mean across items: 0.64; AUC: 0.96). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports the best-performing PubMedBERT model incorporating surrounding sentence context and nested section headers. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports/CLM C-C1 - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports.]]; [[sysrev/dgraph/claims/CLM - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items/CLM C-C4a - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items.]]; [[sysrev/dgraph/claims/CLM - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items/CLM C-C4b - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-5d1f-7745-880f-09f7d98d26a5 |
| `draftID` | E-F7 |
| `title` | Section headings and nearby sentences helped |
| `summary` | Section headings and nearby sentences helped. Against human sentence labels, PubMedBERT with headings and context reached 0.71 micro-F1 versus 0.65 for the sentence-only baseline (Table 2, p. 13). F1 balances precision and recall; micro-F1 pools predictions, while macro-F1 gives each item equal weight. Macro-F1 rose from 0.59 to 0.64, and AUC, the area under the receiver operating characteristic ... |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 13 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
