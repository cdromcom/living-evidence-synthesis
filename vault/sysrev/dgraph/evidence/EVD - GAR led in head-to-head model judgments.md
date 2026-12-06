---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GAR reviewing 200 OpenReview research reports beat human reviewers and four AI systems in GPT-4 pairwise judgments (win rates: 0.56 vs. humans; 0.62 vs. AI-Scientist; 0.65 vs. ReviewerGPT; 0.77 vs. AI-Review; 0.80 vs. OpenReviewer)."
evd_tier: primary
evd_tier_reason: "Reports head-to-head pairwise win rates of GAR versus human reviewers and LLM baselines under GPT-4 evaluation."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-f4d8-7a1d-a0e1-0b77d23d142a
draftID: E-F2
title: "GAR led in head-to-head model judgments"
summary: "GAR led in head-to-head model judgments. In GPT-4 review preference judgments, GAR’s reported win rate was 0.56 against human reviews and 0.62 against AI-Scientist (Figure 2, p. 10). Its reported win rates were 0.65 against ReviewerGPT, 0.77 against AI-Review, and 0.80 against OpenReviewer (Figure 2, p. 10)."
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
page: "10"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.87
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

GAR reviewing 200 OpenReview research reports beat human reviewers and four AI systems in GPT-4 pairwise judgments (win rates: 0.56 vs. humans; 0.62 vs. AI-Scientist; 0.65 vs. ReviewerGPT; 0.77 vs. AI-Review; 0.80 vs. OpenReviewer).

> "Figure 2: Win rates between six types of reviews (five LLM-generated and a human reviewer) based on GPT-4 preferences."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 10, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 10
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 10, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F2-quote.png]]


> [!grounding]- Grounding screenshot: Figure 2, p. 10
> **Caption:** Figure 2 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-figure2-p10.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Blinded randomized pairwise preference benchmark.
>
> **Outcome measured:** Head-to-head win rate in pairwise review preference judgments by GPT-4 / GPT-4o.
>
> **Tools or models:** GAR (powered by GPT-4o-mini).

### How?

> **Comparison:** Human OpenReview reviewers, AI-Scientist, ReviewerGPT, AI-Review, and OpenReviewer.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 200 research papers from OpenReview submissions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size | 200 | papers | 10 |
| GAR win rate vs Human | 0.56 | proportion | 10 |
| Human win rate vs GAR | 0.44 | proportion | 10 |
| GAR win rate vs AI-Scientist | 0.62 | proportion | 10 |
| GAR win rate vs ReviewerGPT | 0.65 | proportion | 10 |
| GAR win rate vs AI-Review | 0.77 | proportion | 10 |
| GAR win rate vs OpenReviewer | 0.80 | proportion | 10 |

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
| `aliases` | EVD - GAR reviewing 200 OpenReview research reports beat human reviewers and four AI systems in GPT-4 pairwise judgments (win rates: 0.56 vs. humans; 0.62 vs. AI-Scientist; 0.65 vs. ReviewerGPT; 0.77 vs. AI-Review; 0.80 vs. OpenReviewer). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports head-to-head pairwise win rates of GAR versus human reviewers and LLM baselines under GPT-4 evaluation. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q3 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22514-f4d8-7a1d-a0e1-0b77d23d142a |
| `draftID` | E-F2 |
| `title` | GAR led in head-to-head model judgments |
| `summary` | GAR led in head-to-head model judgments. In GPT-4 review preference judgments, GAR’s reported win rate was 0.56 against human reviews and 0.62 against AI-Scientist (Figure 2, p. 10). Its reported win rates were 0.65 against ReviewerGPT, 0.77 against AI-Review, and 0.80 against OpenReviewer (Figure 2, p. 10). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 10 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Review generation and recommendation |

</details>
