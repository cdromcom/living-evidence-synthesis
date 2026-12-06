---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Human raters, the screening benchmark, agreed more on citation context than on evidence or accuracy for 30 biomedical research reports (Cohen's kappa: context 0.96; evidence 0.20 to 0.37; accuracy 0.18 to 0.31 from phase one to two)."
evd_tier: secondary
evd_tier_reason: "Inter-annotator agreement quantifies human reference-standard reliability underlying all NLP model evaluations."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]"
  - "[[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q3 - How well can NLP models screen research reports for citation errors]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - The citation sentence beat the trained selector|EVD E-F1 · The citation sentence beat the trained selector]]"
  - "[[sysrev/dgraph/evidence/EVD - Prompting did not improve context selection|EVD E-F2 · Prompting did not improve context selection]]"
  - "[[sysrev/dgraph/evidence/EVD - Longer queries retrieved slightly more evidence|EVD E-F3 · Longer queries retrieved slightly more evidence]]"
  - "[[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]"
  - "[[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS|EVD E-F5 · Other evidence setups did not improve MultiVerS]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors|EVD E-F6 · GPT-4 scored higher overall but missed errors]]"
  - "[[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors|EVD E-F7 · The smaller prompted model rarely detected errors]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-acfa-7d8e-aa90-cdf36db2231f
draftID: E-F10
title: "Annotators agreed more on context than accuracy"
summary: "Annotators agreed more on context than accuracy. (secondary). For citation context, average pairwise Cohen’s kappa, which measures agreement beyond chance, was 0.96 across the first two phases (Section 3.2, p. 5). From phase one to phase two, kappa rose from 0.20 to 0.37 for evidence selection and from 0.18 to 0.31 for accuracy labels (Section 3.2, p. 5)."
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
check_decision_model_score: 0.83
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

Human raters, the screening benchmark, agreed more on citation context than on evidence or accuracy for 30 biomedical research reports (Cohen's kappa: context 0.96; evidence 0.20 to 0.37; accuracy 0.18 to 0.31 from phase one to two).

> "Agreement was lower on evidence sentence and accuracy label annotations, although the agreement improved in the second phase to fair agreement levels (evidence sentence: 0.20 in the first phase to 0.37 in the second; accuracy labels: 0.18–0.31)."<span class="cite" data-cite="Sarol et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Sarol et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-evd-E-F10-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Inter-annotator reliability analysis.
>
> **Outcome measured:** Average pairwise Cohen's kappa for citation context, evidence sentences, and citation accuracy labels.
>
> **Tools or models:** Independent manual annotation across phase one (10 articles) and phase two (20 articles).

### How?

> **Comparison:** Pairwise comparison among human annotators.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Citations to the first 30 biomedical reference articles annotated in phases one and two by 5 life sciences student annotators.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Reference articles included in IAA calculation | 30 | articles | 5 |
| Citation context Cohen's kappa | 0.96 | kappa | 5 |
| Evidence sentence Cohen's kappa (phase 1) | 0.20 | kappa | 5 |
| Evidence sentence Cohen's kappa (phase 2) | 0.37 | kappa | 5 |
| Citation accuracy labels Cohen's kappa (phase 1) | 0.18 | kappa | 5 |
| Citation accuracy labels Cohen's kappa (phase 2) | 0.31 | kappa | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Limited agreement on the benchmark|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]]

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
| `aliases` | EVD - Human raters, the screening benchmark, agreed more on citation context than on evidence or accuracy for 30 biomedical research reports (Cohen's kappa: context 0.96; evidence 0.20 to 0.37; accuracy 0.18 to 0.31 from phase one to two). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Inter-annotator agreement quantifies human reference-standard reliability underlying all NLP model evaluations. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]; [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale/QUE Q-Q3 - How well can NLP models screen research reports for citation errors]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - The citation sentence beat the trained selector/EVD E-F1 · The citation sentence beat the trained selector]]; [[sysrev/dgraph/evidence/EVD - Prompting did not improve context selection/EVD E-F2 · Prompting did not improve context selection]]; [[sysrev/dgraph/evidence/EVD - Longer queries retrieved slightly more evidence/EVD E-F3 · Longer queries retrieved slightly more evidence]]; [[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically/EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]; [[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS/EVD E-F5 · Other evidence setups did not improve MultiVerS]]; [[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors/EVD E-F6 · GPT-4 scored higher overall but missed errors]]; [[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors/EVD E-F7 · The smaller prompted model rarely detected errors]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22514-acfa-7d8e-aa90-cdf36db2231f |
| `draftID` | E-F10 |
| `title` | Annotators agreed more on context than accuracy |
| `summary` | Annotators agreed more on context than accuracy. (secondary). For citation context, average pairwise Cohen’s kappa, which measures agreement beyond chance, was 0.96 across the first two phases (Section 3.2, p. 5). From phase one to phase two, kappa rose from 0.20 to 0.37 for evidence selection and from 0.18 to 0.31 for accuracy labels (Section 3.2, p. 5). |
| `source` | [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024/Sarol et al. 2024]] |
| `citekey` | sarolAssessingCitationIntegrity2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/sarolAssessingCitationIntegrity2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/prompt-engineering/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/partial; top/repository-check/addressed; task/claim-verification-and-conclusion-judging |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.83 |
| `check_writing_rules` | pass |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M9-H2 |
| `tripod_llm_pct` | 69pct |
| `taskType` | Claim verification and conclusion judging |

</details>
