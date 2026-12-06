---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any tested open-weight model's (5-point ratings: 3.91-4.11 vs. 3.89-4.02 vs. 3.33-3.73)."
evd_tier: secondary
evd_tier_reason: "Sensitivity analysis evaluating how GAR's review human-likeness varies across five proprietary and open-weight foundation LLMs."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - GAR sounded more human to the judge|EVD E-F14 · GAR sounded more human to the judge]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-2aba-7323-8b74-8153207ed428
draftID: E-F17
title: "The judge favored its own model family"
summary: "The judge favored its own model family. As a judge of human-likeness, GPT-4o rated its own GAR reviews 4.11 at ICLR 2023, versus 3.99 for GPT-4o-mini and 3.73 for Llama-3.1 (70b) (Table 8, p. 16). Using the same model as generator and judge creates a risk of self-preference."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/bougieGenerativeAdversarialReviews2024a"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/high-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/review-generation-and-recommendation"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "16"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.84
check_writing_rules: "numbers not on the extraction card: -3.73, -4.02, -4.11"
check_review_status: "questions linked through its parent evidence"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
taskType: "Review generation and recommendation"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Evidence

GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any tested open-weight model's (5-point ratings: 3.91-4.11 vs. 3.89-4.02 vs. 3.33-3.73).

> "GPT-4o 3.91 ± 0.10 4.08 ± 0.10 4.11 ± 0.10"<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 16, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F17-quote.png]]


> [!grounding]- Grounding screenshot: Table 8, p. 16
> **Caption:** Table 8 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table8-p16.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Model-backend sensitivity benchmark.
>
> **Outcome measured:** Human-likeness score rated by GPT-4o on a 5-point Likert scale.
>
> **Tools or models:** GAR backed by GPT-4o, GPT-4o-mini, Mistral-7b Instruct, Llama-3.1 (8b), or Llama-3.1 (70b).

### How?

> **Comparison:** Cross-model comparison among the five foundation LLM backends.

### When?

> **Timeframe:** Submissions from ICLR 2022, ICLR 2023, and NeurIPS 2023.

### Who?

> **Population:** GAR-generated reviews on NeurIPS 23, ICLR 22, and ICLR 23 papers.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| GPT-4o NeurIPS human-likeness | 3.91 ± 0.10 | Likert score | 16 |
| GPT-4o ICLR 22 human-likeness | 4.08 ± 0.10 | Likert score | 16 |
| GPT-4o ICLR 23 human-likeness | 4.11 ± 0.10 | Likert score | 16 |
| GPT-4o-mini NeurIPS human-likeness | 3.89 ± 0.11 | Likert score | 16 |
| GPT-4o-mini ICLR 22 human-likeness | 4.02 ± 0.10 | Likert score | 16 |
| GPT-4o-mini ICLR 23 human-likeness | 3.99 ± 0.09 | Likert score | 16 |
| Llama-3.1 (70b) NeurIPS human-likeness | 3.66 ± 0.09 | Likert score | 16 |
| Llama-3.1 (70b) ICLR 22 human-likeness | 3.63 ± 0.10 | Likert score | 16 |
| Llama-3.1 (70b) ICLR 23 human-likeness | 3.73 ± 0.07 | Likert score | 16 |
| Mistral-7b Instruct NeurIPS human-likeness | 3.59 ± 0.08 | Likert score | 16 |
| Mistral-7b Instruct ICLR 22 human-likeness | 3.67 ± 0.10 | Likert score | 16 |
| Mistral-7b Instruct ICLR 23 human-likeness | 3.68 ± 0.11 | Likert score | 16 |
| Llama-3.1 (8b) NeurIPS human-likeness | 3.33 ± 0.08 | Likert score | 16 |
| Llama-3.1 (8b) ICLR 22 human-likeness | 3.64 ± 0.11 | Likert score | 16 |
| Llama-3.1 (8b) ICLR 23 human-likeness | 3.64 ± 0.12 | Likert score | 16 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Backend choice affects performance|CVT V-V7 - The tested open-weight models produced slightly lower-quality reviews than proprietary models such as GPT-4o.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews can approach human review quality|CLM C-C2 - LLM-generated reviews can approach human review quality.]]
- [[sysrev/dgraph/claims/CLM - LLM review agents work with both proprietary and open-weight models|CLM C-C3 - LLM review agents work with both proprietary and open-weight models.]]

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/6465968d0d6e.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 07:20 | `picost-v7.md` (not in a git repository) | `responses/153bc194ee7b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 07:37 | `recheck-v2.md` (not in a git repository) | `responses/0aa7be47c55d.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 07:40 | `adjudicate-v2.md` (not in a git repository) | `responses/3da311431d50.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/6a98dafeff13.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/25b24ce2a09f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 07:46 | `draft-nodes-v4.md` (not in a git repository) | `responses/917527a7eea5.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-11-28 07:49 | `draft-nodes-v4.md` (not in a git repository) | `responses/c77c3721d187.txt` |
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
| `aliases` | EVD - GPT-4o rated its own GAR reviews of NeurIPS and ICLR research reports as more human-like than GPT-4o-mini's or any tested open-weight model's (5-point ratings: 3.91-4.11 vs. 3.89-4.02 vs. 3.33-3.73). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Sensitivity analysis evaluating how GAR's review human-likeness varies across five proprietary and open-weight foundation LLMs. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - GAR sounded more human to the judge/EVD E-F14 · GAR sounded more human to the judge]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-2aba-7323-8b74-8153207ed428 |
| `draftID` | E-F17 |
| `title` | The judge favored its own model family |
| `summary` | The judge favored its own model family. As a judge of human-likeness, GPT-4o rated its own GAR reviews 4.11 at ICLR 2023, versus 3.99 for GPT-4o-mini and 3.73 for Llama-3.1 (70b) (Table 8, p. 16). Using the same model as generator and judge creates a risk of self-preference. |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.84 |
| `check_writing_rules` | numbers not on the extraction card: -3.73, -4.02, -4.11 |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Review generation and recommendation |

</details>
