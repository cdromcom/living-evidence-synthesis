---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of annotated context and citance alone (recall at 20: 0.55 vs. 0.54 vs. 0.53; mean reciprocal rank: 0.33 vs. 0.31 vs. 0.32)."
evd_tier: primary
evd_tier_reason: "Directly evaluates NLP evidence sentence retrieval performance on the second subtask of the citation integrity pipeline."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q3 - How well can NLP models screen research reports for citation errors]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-a933-7237-a0f4-32d5dc0ed6a7
draftID: E-F3
title: "Longer queries retrieved slightly more evidence"
summary: "Longer queries retrieved slightly more evidence. (primary). At 20 results, BM25 with MonoT5 reached 0.55 recall with full context, versus 0.54 with annotated context and 0.53 with the citance (Table 3, p. 6). Mean reciprocal rank rewards placing the first relevant result higher; scores were 0.33, 0.31, and 0.32, respectively (Table 3, p. 6). The automatic check lacked the column headers; the ..."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/sarolAssessingCitationIntegrity2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/prompt-engineering/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "task/claim-verification-and-conclusion-judging"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "6"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.84
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L0-M9-H2
tripod_llm_pct: 69pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

## Evidence

BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of annotated context and citance alone (recall at 20: 0.55 vs. 0.54 vs. 0.53; mean reciprocal rank: 0.33 vs. 0.31 vs. 0.32).

> "Recall@20 0.54 0.53 0.55"<span class="cite" data-cite="Sarol et al., 2024, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Sarol et al., 2024, p. 6, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 6
> **Caption:** Table 3 of Sarol et al. 2024, the table that the numbers come from.
>
> ![[sarolAssessingCitationIntegrity2024-src-table3-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** NLP benchmarking experiment on manually annotated corpus.
>
> **Outcome measured:** Recall@1, Recall@5, Recall@10, Recall@20, and mean reciprocal rank (MRR) over top 20 retrieved sentences.
>
> **Tools or models:** BM25 retrieval (top 60 sentences) followed by MonoT5 reranker using three query types: ground truth context, citance only, or full context (ground truth context plus intervening sentences).

### How?

> **Comparison:** Human-annotated evidence sentences in reference articles.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Annotated citation instances and full-text biomedical reference articles from the PMC-OA corpus.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Full context Recall@1 | 0.10 | proportion | 6 |
| Full context Recall@5 | 0.31 | proportion | 6 |
| Full context Recall@10 | 0.44 | proportion | 6 |
| Full context Recall@20 | 0.55 | proportion | 6 |
| Full context MRR | 0.33 | score | 6 |
| Ground truth context Recall@1 | 0.09 | proportion | 6 |
| Ground truth context Recall@5 | 0.29 | proportion | 6 |
| Ground truth context Recall@10 | 0.41 | proportion | 6 |
| Ground truth context Recall@20 | 0.54 | proportion | 6 |
| Ground truth context MRR | 0.31 | score | 6 |
| Citance Recall@1 | 0.09 | proportion | 6 |
| Citance Recall@5 | 0.28 | proportion | 6 |
| Citance Recall@10 | 0.40 | proportion | 6 |
| Citance Recall@20 | 0.53 | proportion | 6 |
| Citance MRR | 0.32 | score | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Limited agreement on the benchmark|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]]
- [[sysrev/dgraph/caveats/CVT - Some evidence sources were excluded|CVT V-V3 - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.]]
- [[sysrev/dgraph/caveats/CVT - The retriever missed annotated evidence|CVT V-V6 - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Giving NLP models precisely selected citation context improves citation accuracy classification|CLM C-C3 - Giving NLP models precisely selected citation context improves citation accuracy classification.]]
- [[sysrev/dgraph/claims/CLM - Current NLP models are not accurate enough for routine citation screening|CLM C-C4 - Current NLP models are not accurate enough for routine citation screening.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]
- [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]
- [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q3 - How well can NLP models screen research reports for citation errors]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/ccf2be129ce6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/30a0dc43520e.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/2140b3b5c47e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/7472264289f4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/9df63cddb38a.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/9e3fa528f742.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of annotated context and citance alone (recall at 20: 0.55 vs. 0.54 vs. 0.53; mean reciprocal rank: 0.33 vs. 0.31 vs. 0.32). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates NLP evidence sentence retrieval performance on the second subtask of the citation integrity pipeline. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q3 - How well can NLP models screen research reports for citation errors]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22514-a933-7237-a0f4-32d5dc0ed6a7 |
| `draftID` | E-F3 |
| `title` | Longer queries retrieved slightly more evidence |
| `summary` | Longer queries retrieved slightly more evidence. (primary). At 20 results, BM25 with MonoT5 reached 0.55 recall with full context, versus 0.54 with annotated context and 0.53 with the citance (Table 3, p. 6). Mean reciprocal rank rewards placing the first relevant result higher; scores were 0.33, 0.31, and 0.32, respectively (Table 3, p. 6). The automatic check lacked the column headers; the ... |
| `source` | [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024/Sarol et al. 2024]] |
| `citekey` | sarolAssessingCitationIntegrity2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/sarolAssessingCitationIntegrity2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/prompt-engineering/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/partial; top/repository-check/addressed; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.84 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M9-H2 |
| `tripod_llm_pct` | 69pct |
| `taskType` | Claim verification and conclusion judging |

</details>
