---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring higher overall than MultiVerS (F1 score: 0.65 overall; 0.80 accurate; 0.09 not accurate; 0.48 irrelevant)."
evd_tier: primary
evd_tier_reason: "Directly evaluates generative LLM (GPT-4) few-shot in-context learning on three-way citation accuracy classification against MultiVerS models."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q3 - How well can NLP models screen research reports for citation errors]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-aab9-737a-8253-e28ed13a2753
draftID: E-F6
title: "GPT-4 scored higher overall but missed errors"
summary: "GPT-4 scored higher overall but missed errors. (primary; Table 4, p. 6). With five retrieved sentences, GPT-4 scored 0.65 micro-F1 and 0.45 macro-F1, versus 0.59 and 0.52 for top-20 MultiVerS (Table 4, p. 6). GPT-4 beat MultiVerS for accurate and irrelevant citations, scoring 0.80 versus 0.69 and 0.48 versus 0.42 F1, respectively (Table 4, p. 6). For not accurate, GPT-4 scored 0.09 F1 versus 0.43 ..."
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
check_detail_check: "minor (supported, partly, supported; by another model)"
check_decision_model_score: 0.74
check_writing_rules: "pass"
check_review_status: "pass with notes"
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

GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring higher overall than MultiVerS (F1 score: 0.65 overall; 0.80 accurate; 0.09 not accurate; 0.48 irrelevant).

> "GPT-4 ACC 0.80 N_ACC 0.09 0.65/0.45 IRR 0.48"<span class="cite" data-cite="Sarol et al., 2024, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Sarol et al., 2024, p. 6, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F6-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 6
> **Caption:** Table 4 of Sarol et al. 2024, the table that the numbers come from.
>
> ![[sarolAssessingCitationIntegrity2024-src-table4-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** NLP benchmarking experiment on manually annotated corpus.
>
> **Outcome measured:** Class-level F1, ACCURATE recall, micro-averaged F1, macro-averaged F1, and McNemar's test significance.
>
> **Tools or models:** 4-shot in-context learning with GPT-4 (with reasoning prompt) using citance and top 5 BM25 + MonoT5 retrieved evidence sentences.

### How?

> **Comparison:** Baseline MultiVerS (title+abstract), best MultiVerS (top 20 retrieved sentences), GPT-3.5-turbo, and human-annotated three-way citation accuracy labels.

### When?

> **Timeframe:** February 2024.

### Who?

> **Population:** Test-set citation instances from the 3063-instance biomedical citation corpus (test set size not reported).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Retrieved sentences k for GPT-4 | 5 | sentences | 6 |
| GPT-4 micro-F1 | 0.65 | score | 6 |
| GPT-4 macro-F1 | 0.45 | score | 6 |
| GPT-4 ACCURATE F1 | 0.80 | score | 6 |
| GPT-4 ACCURATE recall | 0.90 | proportion | 6 |
| GPT-4 IRRELEVANT F1 | 0.48 | score | 6 |
| GPT-4 NOT_ACCURATE F1 | 0.09 | score | 6 |
| McNemar's test p-value threshold vs baseline MultiVerS | <=0.001 | p-value | 6 |
| Best MultiVerS retrieved sentences k | 20 | sentences | 6 |
| McNemar's test p-value threshold vs top-20 MultiVerS | <=0.05 | p-value | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Limited agreement on the benchmark|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]]
- [[sysrev/dgraph/caveats/CVT - Citation importance was not assessed|CVT V-V2 - The study did not distinguish citations that mattered to the citing report from those included in passing.]]
- [[sysrev/dgraph/caveats/CVT - Some evidence sources were excluded|CVT V-V3 - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.]]
- [[sysrev/dgraph/caveats/CVT - The model labels were broad|CVT V-V4 - The model evaluation used only three broad classes rather than testing whether models could distinguish specific citation errors.]]
- [[sysrev/dgraph/caveats/CVT - The prompting comparison was narrow|CVT V-V5 - GPT-3.5-turbo and GPT-4 were tested with only the top five retrieved sentences and slight variations on one hand-written prompt.]]
- [[sysrev/dgraph/caveats/CVT - The retriever missed annotated evidence|CVT V-V6 - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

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
| `aliases` | EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring higher overall than MultiVerS (F1 score: 0.65 overall; 0.80 accurate; 0.09 not accurate; 0.48 irrelevant). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates generative LLM (GPT-4) few-shot in-context learning on three-way citation accuracy classification against MultiVerS models. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q3 - How well can NLP models screen research reports for citation errors]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22514-aab9-737a-8253-e28ed13a2753 |
| `draftID` | E-F6 |
| `title` | GPT-4 scored higher overall but missed errors |
| `summary` | GPT-4 scored higher overall but missed errors. (primary; Table 4, p. 6). With five retrieved sentences, GPT-4 scored 0.65 micro-F1 and 0.45 macro-F1, versus 0.59 and 0.52 for top-20 MultiVerS (Table 4, p. 6). GPT-4 beat MultiVerS for accurate and irrelevant citations, scoring 0.80 versus 0.69 and 0.48 versus 0.42 F1, respectively (Table 4, p. 6). For not accurate, GPT-4 scored 0.09 F1 versus 0.43 ... |
| `source` | [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024/Sarol et al. 2024]] |
| `citekey` | sarolAssessingCitationIntegrity2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/sarolAssessingCitationIntegrity2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/prompt-engineering/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/partial; top/repository-check/addressed; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | minor (supported, partly, supported; by another model) |
| `check_decision_model_score` | 0.74 |
| `check_writing_rules` | pass |
| `check_review_status` | pass with notes |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M9-H2 |
| `tripod_llm_pct` | 69pct |
| `taskType` | Claim verification and conclusion judging |

</details>
