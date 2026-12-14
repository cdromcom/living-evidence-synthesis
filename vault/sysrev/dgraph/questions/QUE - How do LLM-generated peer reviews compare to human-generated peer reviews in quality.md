---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22517-e963-77a2-a34f-90afb2536fd4
draftID: Q-Q3
title: "How do LLM-generated peer reviews compare to human-generated peer reviews in quality?"
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/tyserAIDrivenReviewSystems2024"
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
page: "2"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How do LLM-generated peer reviews compare to human-generated peer reviews in quality?"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
que_tier: primary
que_tier_reason: "quality of AI review against human review"
answers_RQ: "P, I, O"
taskType: "Review generation and recommendation"
---

## Question

How do LLM-generated peer reviews compare to human-generated peer reviews in quality?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "GAR is designed to address two key challenges in the peer review process: (1) providing researchers with early-stage, high-quality feedback across several aspects, such as novelty, significance, technical soundness, and clarity, and (2) predicting acceptance likelihood at major conferences."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 2, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 2, Introduction, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-que-Q-Q3-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM agents can give human-like review feedback|CLM C-C1a - LLM agents can give human-like review feedback.]]
    - [[sysrev/dgraph/evidence/EVD - The model judge ranked GAR first|EVD E-F1 · The model judge ranked GAR first]]
    - [[sysrev/dgraph/evidence/EVD - GAR led in head-to-head model judgments|EVD E-F2 · GAR led in head-to-head model judgments]]
    - [[sysrev/dgraph/evidence/EVD - Human judges gave GAR a narrow lead|EVD E-F3 · Human judges gave GAR a narrow lead]]
    - [[sysrev/dgraph/evidence/EVD - GAR matched presentation scores most closely|EVD E-F13 · GAR matched presentation scores most closely]]
    - [[sysrev/dgraph/evidence/EVD - GAR sounded more human to the judge|EVD E-F14 · GAR sounded more human to the judge]]

- [[sysrev/dgraph/claims/CLM - LLM agents can predict conference acceptance decisions|CLM C-C1b - LLM agents can predict conference acceptance decisions.]]
    - [[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
    - [[sysrev/dgraph/evidence/EVD - The cutoff hurt the strongest backend|EVD E-F18 · The cutoff hurt the strongest backend]]

- [[sysrev/dgraph/claims/CLM - LLM-generated reviews can approach human review quality|CLM C-C2 - LLM-generated reviews can approach human review quality.]]
    - [[sysrev/dgraph/evidence/EVD - The model judge ranked GAR first|EVD E-F1 · The model judge ranked GAR first]]
    - [[sysrev/dgraph/evidence/EVD - Human judges gave GAR a narrow lead|EVD E-F3 · Human judges gave GAR a narrow lead]]
    - [[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
    - [[sysrev/dgraph/evidence/EVD - The judge favored its own model family|EVD E-F17 · The judge favored its own model family]]
    - [[sysrev/dgraph/evidence/EVD - The cutoff hurt the strongest backend|EVD E-F18 · The cutoff hurt the strongest backend]]

- [[sysrev/dgraph/evidence/EVD - GAR discussed novelty less than humans did|EVD E-F15 · GAR discussed novelty less than humans did]]
- [[sysrev/dgraph/evidence/EVD - Other automated reviewers also underplayed novelty|EVD E-F16 · Other automated reviewers also underplayed novelty]]

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.

### Also asked in Tyser et al. 2024

> [!info] Quotes
>
> "We evaluate the alignment of automatic paper reviews with human reviews using an arena of human preferences by pairwise comparisons."<span class="cite" data-cite="Tyser et al., 2024, p. 1, Abstract">2</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Tyser et al., 2024, p. 1, Abstract, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-que-Q-Q1-quote.png]]

#### Supported By (Tyser et al. 2024)

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in blind human evaluation|CLM C-C1a - LLM reviews align well with human reviews in blind human evaluation.]]
    - [[sysrev/dgraph/evidence/EVD - Experts ranked GPT-4 Turbo first overall|EVD E-F1 · Experts ranked GPT-4 Turbo first overall]]

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in automated LLM comparison|CLM C-C1b - LLM reviews align well with human reviews in automated LLM comparison.]]
    - [[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks|EVD E-F3 · The model judge matched the top ranks]]
    - [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews explained scores better|EVD E-F9 · Judges differed on which reviews explained scores better]]
    - [[sysrev/dgraph/evidence/EVD - Both judges rated model revision guidance higher|EVD E-F10 · Both judges rated model revision guidance higher]]
    - [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews were more specific|EVD E-F11 · Judges differed on which reviews were more specific]]
    - [[sysrev/dgraph/evidence/EVD - The model found more shared points with humans|EVD E-F15 · The model found more shared points with humans]]

- [[sysrev/dgraph/evidence/EVD - Experts preferred human reviews head-to-head|EVD E-F2 · Experts preferred human reviews head-to-head]]
- [[sysrev/dgraph/evidence/EVD - Model scores disagreed more often toward rejection|EVD E-F12 · Model scores disagreed more often toward rejection]]
- [[sysrev/dgraph/evidence/EVD - Review overlap sets had limited similarity|EVD E-F16 · Review overlap sets had limited similarity]]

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
| `aliases` | QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22517-e963-77a2-a34f-90afb2536fd4 |
| `draftID` | Q-Q3 |
| `title` | How do LLM-generated peer reviews compare to human-generated peer reviews in quality? |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/que; paper/tyserAIDrivenReviewSystems2024; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How do LLM-generated peer reviews compare to human-generated peer reviews in quality? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `que_tier` | primary |
| `que_tier_reason` | quality of AI review against human review |
| `answers_RQ` | P, I, O |
| `taskType` | Review generation and recommendation |

</details>
