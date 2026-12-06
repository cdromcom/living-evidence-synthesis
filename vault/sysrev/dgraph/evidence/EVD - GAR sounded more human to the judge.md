---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GAR reviewing NeurIPS and ICLR research reports scored higher for human-likeness than all four AI baselines in GPT-4o ratings (5-point scale: 3.89 for NeurIPS; 4.02 for ICLR 22; 3.99 for ICLR 23)."
evd_tier: primary
evd_tier_reason: "Directly assesses how closely GAR-generated reviews resemble human reviewer style and consistency compared with LLM baselines."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-1442-798d-b32e-2933baef440c
draftID: E-F14
title: "GAR sounded more human to the judge"
summary: "GAR sounded more human to the judge. Using GPT-4o as judge, GAR’s human-likeness ratings on a five-point scale were 3.89 at NeurIPS, 4.02 at ICLR 2022, and 3.99 at ICLR 2023 (Table 7, p. 15). GAR led every automated baseline on this style measure, which did not test whether the feedback was correct."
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
page: "15"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.89
check_writing_rules: "pass"
check_review_status: "pass"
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

GAR reviewing NeurIPS and ICLR research reports scored higher for human-likeness than all four AI baselines in GPT-4o ratings (5-point scale: 3.89 for NeurIPS; 4.02 for ICLR 22; 3.99 for ICLR 23).

> "GAR 3.89 ± 0.11* 4.02 ± 0.10* 3.99 ± 0.09*"<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 15, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 15, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F14-quote.png]]


> [!grounding]- Grounding screenshot: Table 7, p. 15
> **Caption:** Table 7 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-table7-p15.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** LLM-as-a-judge evaluation benchmark.
>
> **Outcome measured:** Human-likeness score rated by GPT-4o on a 5-point Likert scale.
>
> **Tools or models:** GAR (powered by GPT-4o-mini).

### How?

> **Comparison:** AI-Scientist, AI-Review, ReviewerGPT, OpenReviewer.

### When?

> **Timeframe:** Submissions from ICLR 2022, ICLR 2023, and NeurIPS 2023.

### Who?

> **Population:** Agent-generated reviews on NeurIPS 23, ICLR 22, and ICLR 23 papers.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Likert scale points | 5 | points | 15 |
| GAR NeurIPS human-likeness | 3.89 ± 0.11 | Likert score | 15 |
| GAR ICLR 22 human-likeness | 4.02 ± 0.10 | Likert score | 15 |
| GAR ICLR 23 human-likeness | 3.99 ± 0.09 | Likert score | 15 |
| AI-Scientist NeurIPS human-likeness | 3.34 ± 0.09 | Likert score | 15 |
| AI-Scientist ICLR 22 human-likeness | 3.39 ± 0.11 | Likert score | 15 |
| AI-Scientist ICLR 23 human-likeness | 3.38 ± 0.08 | Likert score | 15 |
| AI-Review NeurIPS human-likeness | 3.30 ± 0.09 | Likert score | 15 |
| AI-Review ICLR 22 human-likeness | 3.42 ± 0.11 | Likert score | 15 |
| AI-Review ICLR 23 human-likeness | 3.38 ± 0.08 | Likert score | 15 |
| ReviewerGPT NeurIPS human-likeness | 3.26 ± 0.13 | Likert score | 15 |
| ReviewerGPT ICLR 22 human-likeness | 3.25 ± 0.14 | Likert score | 15 |
| ReviewerGPT ICLR 23 human-likeness | 3.29 ± 0.15 | Likert score | 15 |
| OpenReviewer NeurIPS human-likeness | 2.45 ± 0.10 | Likert score | 15 |
| OpenReviewer ICLR 22 human-likeness | 2.43 ± 0.09 | Likert score | 15 |
| OpenReviewer ICLR 23 human-likeness | 2.43 ± 0.09 | Likert score | 15 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Humans still need to oversee reviews|CVT V-V6 - LLM-generated reviews can supplement human feedback but still need human oversight and should not replace reviewers.]]

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM agents can give human-like review feedback|CLM C-C1a - LLM agents can give human-like review feedback.]]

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
| `aliases` | EVD - GAR reviewing NeurIPS and ICLR research reports scored higher for human-likeness than all four AI baselines in GPT-4o ratings (5-point scale: 3.89 for NeurIPS; 4.02 for ICLR 22; 3.99 for ICLR 23). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly assesses how closely GAR-generated reviews resemble human reviewer style and consistency compared with LLM baselines. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-1442-798d-b32e-2933baef440c |
| `draftID` | E-F14 |
| `title` | GAR sounded more human to the judge |
| `summary` | GAR sounded more human to the judge. Using GPT-4o as judge, GAR’s human-likeness ratings on a five-point scale were 3.89 at NeurIPS, 4.02 at ICLR 2022, and 3.99 at ICLR 2023 (Table 7, p. 15). GAR led every automated baseline on this style measure, which did not test whether the feedback was correct. |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 15 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Review generation and recommendation |

</details>
