---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - BioGPT checked CONSORT-TM biomedical trial sentences for reporting items and beat sentence-only PubMedBERT overall but scored lower across items and trailed PubMedBERT with more context (F1 score: 0.68 overall; 0.55 across items)."
evd_tier: primary
evd_tier_reason: "Directly compares fine-tuned BioGPT against fine-tuned BERT-based models."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items|CLM C-C4a - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-5e60-79f8-a4cd-8c119d77cb41
draftID: E-F8
title: "BioGPT trailed PubMedBERT with nearby sentences"
summary: "BioGPT trailed PubMedBERT with nearby sentences. Against human sentence labels, BioGPT scored 0.68 micro-F1 and 0.55 macro-F1, versus 0.71 and 0.64 for PubMedBERT with context (Table 2, p. 13). BioGPT beat sentence-only PubMedBERT on micro-F1 but trailed it on macro-F1; this finding is not yet confirmed by a human."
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
check_decision_model_score: 0.89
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

BioGPT checked CONSORT-TM biomedical trial sentences for reporting items and beat sentence-only PubMedBERT overall but scored lower across items and trailed PubMedBERT with more context (F1 score: 0.68 overall; 0.55 across items).

> "BioGPT * 0.68 0.68 0.68 0.55 -"<span class="cite" data-cite="Jiang et al., 2024, p. 13, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Jiang et al., 2024, p. 13, Results, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-evd-E-F8-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 13
> **Caption:** Table 2 of Jiang et al. 2024, the table that the numbers come from.
>
> ![[jiangTextClassificationModels2024-src-table2-p13.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence of 34 fine-grained CONSORT 2010 reporting checklist items per sentence.
>
> **Outcome measured:** accuracy: Precision = 0.68 proportion (PDF page 13); accuracy: Recall = 0.68 proportion (PDF page 13); accuracy: Micro-F1 = 0.68 proportion (PDF page 13); accuracy: Macro-F1 = 0.55 proportion (PDF page 13).
>
> **Index test (AI system):** Fine-tuned BioGPT (GPT-2 architecture pre-trained on PubMed) with section header, target sentence, and virtual token.

### How?

> **Reference test:** Human sentence-level CONSORT annotations (34 items) and fine-tuned PubMedBERT models.

### When?

> **Timeframe:** Preprint posted April 1, 2024; BioGPT published 2022; CONSORT-TM published 2021.

### Who?

> **Population:** 50 RCT publications from CONSORT-TM (10,709 sentences), biomedical domain, publication years not reported.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangTextClassificationModels2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| McNemar's test p-value vs baseline | < 0.0001 | p-value | 13 |
| Precision | 0.68 | proportion | 13 |
| Recall | 0.68 | proportion | 13 |
| Micro-F1 | 0.68 | proportion | 13 |
| Macro-F1 | 0.55 | proportion | 13 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - BioGPT had less sentence context|CVT V-V5 - BioGPT saw only the target sentence during fine-tuning, without the surrounding text that could help it classify the sentence.]]: The BioGPT result does not show how the model performs with surrounding sentences

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items|CLM C-C4a - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items.]]: The fine-tuned BioGPT result tests whether a generative model improves recognition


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
| `aliases` | EVD - BioGPT checked CONSORT-TM biomedical trial sentences for reporting items and beat sentence-only PubMedBERT overall but scored lower across items and trailed PubMedBERT with more context (F1 score: 0.68 overall; 0.55 across items). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares fine-tuned BioGPT against fine-tuned BERT-based models. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items/CLM C-C4a - Fine-tuned generative models show no clear advantage over fine-tuned text classifiers at recognizing checklist items.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-5e60-79f8-a4cd-8c119d77cb41 |
| `draftID` | E-F8 |
| `title` | BioGPT trailed PubMedBERT with nearby sentences |
| `summary` | BioGPT trailed PubMedBERT with nearby sentences. Against human sentence labels, BioGPT scored 0.68 micro-F1 and 0.55 macro-F1, versus 0.71 and 0.64 for PubMedBERT with context (Table 2, p. 13). BioGPT beat sentence-only PubMedBERT on micro-F1 but trailed it on macro-F1; this finding is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 13 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
