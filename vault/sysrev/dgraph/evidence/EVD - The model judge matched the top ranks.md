---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro (Bard), and Command R+ (Bradley-Terry scores: 0.179, 0.119, 0.000, -0.819, and -1.267)."
evd_tier: primary
evd_tier_reason: "Directly evaluates automatic LLM-based pairwise ranking of peer reviews against human rankings."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22515-b8fd-7478-ad8d-39800539f608
draftID: E-F3
title: "The model judge matched the top ranks"
summary: "The model judge matched the top ranks. GPT-4 Turbo and humans ranked first and second with both judges, but Command R+ moved from third with experts to last with the model (Tables 1 and 2, p. 5)."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/evd"
  - "paper/tyserAIDrivenReviewSystems2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/review-generation-and-recommendation"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "5"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.80
check_writing_rules: "pass"
check_review_status: "pass (reworked by gemini-4-neon)"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
taskType: "Review generation and recommendation"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

## Evidence

GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro (Bard), and Command R+ (Bradley-Terry scores: 0.179, 0.119, 0.000, -0.819, and -1.267).

> "Inspired by autoevaluation we repeat our evaluation using GPT-4 for providing preferences. Figure 5 and in Table 2."<span class="cite" data-cite="Tyser et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Tyser et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 5
> **Caption:** Table 1 of Tyser et al. 2024, the table that the numbers come from.
>
> ![[tyserAIDrivenReviewSystems2024-src-table1-p5.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Tyser et al. 2024, the table that the numbers come from.
>
> ![[tyserAIDrivenReviewSystems2024-src-table2-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Automated pairwise comparison (Reviewer Arena).
>
> **Outcome measured:** Bradley-Terry preference score and ranking from GPT-4 Turbo evaluations.
>
> **Tools or models:** GPT-4 Turbo as automatic pairwise review evaluator judging GPT-4 Turbo (April 9, 2024), Claude 3 Opus, Gemini Pro (Bard), Command R+, and Human reviews.

### How?

> **Comparison:** Human evaluator Bradley-Terry rankings (Table 1, p. 5) and Human peer reviews.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 150 OpenReview submissions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of papers | 150 | papers | 4 |
| GPT-4 Turbo Bradley-Terry score (LLM judge) | 0.179 | BT coefficient | 5 |
| Human Bradley-Terry score (LLM judge) | 0.119 | BT coefficient | 5 |
| Claude 3 Opus Bradley-Terry score (LLM judge) | 0.000 | BT coefficient | 5 |
| Gemini Pro (Bard) Bradley-Terry score (LLM judge) | -0.819 | BT coefficient | 5 |
| Command R+ Bradley-Terry score (LLM judge) | -1.267 | BT coefficient | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Preferences depend on the judge|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]]: GPT-4 predicting preferences may not carry to other people
- [[sysrev/dgraph/caveats/CVT - Order and length can sway judges|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]: GPT-4 as judge may favor first position or longer reviews
- [[sysrev/dgraph/caveats/CVT - Model-only review introduces further risks|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]]: An LLM judging itself illustrates favoritism toward similar models

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in automated LLM comparison|CLM C-C1b - LLM reviews align well with human reviews in automated LLM comparison.]]: GPT-4 Turbo's ranking of reviews underlies the automated comparison claim

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]: GPT-4 Turbo's ranking of reviews can be compared with the human ranking from the blind comparison, showing LLM-human agreement
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]: GPT-4 judging its own reviews top gives some information about LLM review ability, though it is self-assessment


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 to 2026-11-30 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 02:44 | `picost-v7.md` (not in a git repository) | `responses/556fbb073a89.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 02:55 | `recheck-v2.md` (not in a git repository) | `responses/90be713e0665.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 02:57 | `adjudicate-v2.md` (not in a git repository) | `responses/78b8ae1d93bf.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/6ffbd0af1dce.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/e349e3011a78.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:03 | `draft-nodes-v4.md` (not in a git repository) | `responses/372c619b3558.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/7d4f7bd1036f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/146a8d9d69aa.txt` |
> | qt_eval_a1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:08 | `que-tier-v1.md` (not in a git repository) | `responses/a19040180781.txt` |
> | qt_eval_a2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:12 | `que-tier-v1.md` (not in a git repository) | `responses/f513345780cc.txt` |
> | qt_eval_b1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:17 | `que-tier-v2.md` (not in a git repository) | `responses/319957c1f4df.txt` |
> | qt_eval_b2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:21 | `que-tier-v2.md` (not in a git repository) | `responses/314823546f21.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-30 08:54 | `link-reasons-v1.md` (not in a git repository) | `responses/0827b278d870.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports ranked itself above humans, Claude 3 Opus, Gemini Pro (Bard), and Command R+ (Bradley-Terry scores: 0.179, 0.119, 0.000, -0.819, and -1.267). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates automatic LLM-based pairwise ranking of peer reviews against human rankings. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews/QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]; [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports/QUE Q-Q6 - How well can LLMs review research reports]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22515-b8fd-7478-ad8d-39800539f608 |
| `draftID` | E-F3 |
| `title` | The model judge matched the top ranks |
| `summary` | The model judge matched the top ranks. GPT-4 Turbo and humans ranked first and second with both judges, but Command R+ moved from third with experts to last with the model (Tables 1 and 2, p. 5). |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.8 |
| `check_writing_rules` | pass |
| `check_review_status` | pass (reworked by gemini-4-neon) |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Review generation and recommendation |

</details>
