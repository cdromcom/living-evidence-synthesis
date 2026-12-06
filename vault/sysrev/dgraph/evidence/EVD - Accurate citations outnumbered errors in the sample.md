---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in PubMed Central Open Access (1200 errors, 39.18% vs. 1863 accurate, 60.82%; 552 major, 18.02%; 648 minor, 21.16%)."
evd_tier: secondary
evd_tier_reason: "Reports the class distribution and overall error prevalence of the benchmark dataset, contextualizing model micro- and macro-F1 scores."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q3 - How well can NLP models screen research reports for citation errors]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]"
  - "[[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS|EVD E-F5 · Other evidence setups did not improve MultiVerS]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors|EVD E-F6 · GPT-4 scored higher overall but missed errors]]"
  - "[[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors|EVD E-F7 · The smaller prompted model rarely detected errors]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-adb1-7c1a-8497-92ac8ee19380
draftID: E-F11
title: "Accurate citations outnumbered errors in the sample"
summary: "Accurate citations outnumbered errors in the sample. (secondary). Annotators judged 1,863 citations accurate, or 60.82%, versus 1,200 with errors, or 39.18% (Table 1, p. 5). Minor errors outnumbered major errors: 648 versus 552 (Table 1, p. 5)."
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.91
check_writing_rules: "pass"
check_review_status: "questions linked through its parent evidence"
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

Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in PubMed Central Open Access (1200 errors, 39.18% vs. 1863 accurate, 60.82%; 552 major, 18.02%; 648 minor, 21.16%).

> "Total errors 1200 39.18"<span class="cite" data-cite="Sarol et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Sarol et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F11-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 5
> **Caption:** Table 1 of Sarol et al. 2024, the table that the numbers come from.
>
> ![[sarolAssessingCitationIntegrity2024-src-table1-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Manual corpus annotation study.
>
> **Outcome measured:** Counts and percentages of ACCURATE, MAJOR error, MINOR error, and total error labels.
>
> **Tools or models:** Manual citation accuracy annotation by 5 life sciences student annotators.

### How?

> **Comparison:** Not reported.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 3063 citation instances to 100 highly-cited biomedical reference articles from PMC-OA.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total annotated citation instances | 3063 | citations | 5 |
| ACCURATE count | 1863 | citations | 5 |
| ACCURATE percentage | 60.82 | percent | 5 |
| Total errors count | 1200 | citations | 5 |
| Total errors percentage | 39.18 | percent | 5 |
| MAJOR errors count | 552 | citations | 5 |
| MAJOR errors percentage | 18.02 | percent | 5 |
| MINOR errors count | 648 | citations | 5 |
| MINOR errors percentage | 21.16 | percent | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Limited agreement on the benchmark|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]]
- [[sysrev/dgraph/caveats/CVT - Citation importance was not assessed|CVT V-V2 - The study did not distinguish citations that mattered to the citing report from those included in passing.]]
- [[sysrev/dgraph/caveats/CVT - Some evidence sources were excluded|CVT V-V3 - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.]]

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
| `aliases` | EVD - Human raters, the screening benchmark, found fewer errors than accurate citations among 3063 biomedical citations in PubMed Central Open Access (1200 errors, 39.18% vs. 1863 accurate, 60.82%; 552 major, 18.02%; 648 minor, 21.16%). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Reports the class distribution and overall error prevalence of the benchmark dataset, contextualizing model micro- and macro-F1 scores. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q3 - How well can NLP models screen research reports for citation errors]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically/EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]; [[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS/EVD E-F5 · Other evidence setups did not improve MultiVerS]]; [[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors/EVD E-F6 · GPT-4 scored higher overall but missed errors]]; [[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors/EVD E-F7 · The smaller prompted model rarely detected errors]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22514-adb1-7c1a-8497-92ac8ee19380 |
| `draftID` | E-F11 |
| `title` | Accurate citations outnumbered errors in the sample |
| `summary` | Accurate citations outnumbered errors in the sample. (secondary). Annotators judged 1,863 citations accurate, or 60.82%, versus 1,200 with errors, or 39.18% (Table 1, p. 5). Minor errors outnumbered major errors: 648 versus 552 (Table 1, p. 5). |
| `source` | [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024/Sarol et al. 2024]] |
| `citekey` | sarolAssessingCitationIntegrity2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/sarolAssessingCitationIntegrity2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/prompt-engineering/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/partial; top/repository-check/addressed; task/claim-verification-and-conclusion-judging |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.91 |
| `check_writing_rules` | pass |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M9-H2 |
| `tripod_llm_pct` | 69pct |
| `taskType` | Claim verification and conclusion judging |

</details>
