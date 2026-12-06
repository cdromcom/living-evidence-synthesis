---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke GAR used the full rating scale when reviewing ICLR 23 research reports, while AI-Scientist clustered near a low score and ReviewerGPT and OpenReviewer skewed higher (GAR: 1-10; AI-Scientist: around 4)."
evd_tier: secondary
evd_tier_reason: "Characterizes score distribution calibration of GAR versus LLM baselines on ICLR 23, contextualizing acceptance prediction performance."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores|EVD E-F7 · The cutoff raised ICLR acceptance scores]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-21ce-7437-bcc1-46424695ca95
draftID: E-F11
title: "GAR used more of the rating scale"
summary: "GAR used more of the rating scale. GAR’s ICLR review scores spanned 1 to 10, while AI-Scientist scores clustered around 4 (Figure 3, p. 13; Section 5.6, p. 14). ReviewerGPT and OpenReviewer skewed toward higher scores than GAR (Figure 3, p. 13)."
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
  - "task/score-and-decision-prediction"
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
page: "13"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.80
check_writing_rules: "numbers not on the extraction card: -10"
check_review_status: "questions linked through its parent evidence"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
taskType: "Score and decision prediction"
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

## Evidence

Bespoke GAR used the full rating scale when reviewing ICLR 23 research reports, while AI-Scientist clustered near a low score and ReviewerGPT and OpenReviewer skewed higher (GAR: 1-10; AI-Scientist: around 4).

> "AI-Scientist exhibits a concentrated distribution around 4, indicating moderate alignment, while GAR showed greater variability."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 13, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 13, Results, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-evd-E-F11-quote.png]]


> [!grounding]- Grounding screenshot: Figure 3, p. 13
> **Caption:** Figure 3 of Bougie and Watanabe 2024, the table that the numbers come from.
>
> ![[bougieGenerativeAdversarialReviews2024a-src-figure3-p13.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Descriptive distributional comparison (violin plots).
>
> **Outcome measured:** Distribution of paper review scores on a 1 to 10 scale.
>
> **Tools or models:** GAR.

### How?

> **Comparison:** AI-Scientist, AI-Review, ReviewerGPT, OpenReviewer.

### When?

> **Timeframe:** ICLR 2023 submissions.

### Who?

> **Population:** ICLR 2023 papers (sample size not reported for Figure 3).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Rating scale minimum | 1 | score | 13 |
| Rating scale maximum | 10 | score | 13 |
| GAR high-quality accept threshold | >7 | score | 14 |
| GAR strong reject threshold | ≤3 | score | 14 |
| AI-Scientist concentrated score | 4 | score | 13 |

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports|QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]]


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
| `aliases` | EVD - Bespoke GAR used the full rating scale when reviewing ICLR 23 research reports, while AI-Scientist clustered near a low score and ReviewerGPT and OpenReviewer skewed higher (GAR: 1-10; AI-Scientist: around 4). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Characterizes score distribution calibration of GAR versus LLM baselines on ICLR 23, contextualizing acceptance prediction performance. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs predict whether conferences will accept research reports/QUE Q-Q4 - How accurately can LLMs predict whether conferences will accept research reports]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores/EVD E-F7 · The cutoff raised ICLR acceptance scores]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-21ce-7437-bcc1-46424695ca95 |
| `draftID` | E-F11 |
| `title` | GAR used more of the rating scale |
| `summary` | GAR used more of the rating scale. GAR’s ICLR review scores spanned 1 to 10, while AI-Scientist scores clustered around 4 (Figure 3, p. 13; Section 5.6, p. 14). ReviewerGPT and OpenReviewer skewed toward higher scores than GAR (Figure 3, p. 13). |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 13 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.8 |
| `check_writing_rules` | numbers not on the extraction card: -10 |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |
| `taskType` | Score and decision prediction |

</details>
