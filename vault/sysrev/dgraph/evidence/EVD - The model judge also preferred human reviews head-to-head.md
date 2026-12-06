---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its own to Claude 3 Opus, Command R+, and Gemini Pro (Bard) (own win rates: 40% vs. humans; 67%, 73%, and 80% vs. the models)."
evd_tier: primary
evd_tier_reason: "Reports the pairwise win rates from GPT-4 Turbo automatic evaluation of reviews."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks|EVD E-F3 · The model judge matched the top ranks]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22515-c1b8-7d37-8883-bc486ee19569
draftID: E-F4
title: "The model judge also preferred human reviews head-to-head"
summary: "The model judge also preferred human reviews head-to-head. In direct comparisons, GPT-4 Turbo chose human reviews 60% of the time and its own reviews 40% (Figure 5, p. 5)."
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
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "numbers not on the extraction card: 40, 67, 73, 80"
check_review_status: "needs JP review"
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

GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its own to Claude 3 Opus, Command R+, and Gemini Pro (Bard) (own win rates: 40% vs. humans; 67%, 73%, and 80% vs. the models).

> "Figure 5: Win rates between five reviewers (three closed LLMs, an open LLM, and a human reviewer) based on GPT 4 Turbo preferences."<span class="cite" data-cite="Tyser et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Tyser et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F4-quote.png]]


> [!grounding]- Grounding screenshot: Figure 5, p. 5
> **Caption:** Figure 5 of Tyser et al. 2024, the table that the numbers come from.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure5-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Automated pairwise comparison (Reviewer Arena).
>
> **Outcome measured:** Pairwise win rate based on GPT-4 Turbo preferences.
>
> **Tools or models:** GPT-4 Turbo as automatic pairwise review evaluator.

### How?

> **Comparison:** Human evaluator pairwise win rates (Figure 4) and pairwise competing reviewers.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 150 OpenReview submissions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human vs GPT-4 Turbo win rate (LLM judge) | 0.60 | proportion | 5 |
| GPT-4 Turbo vs Human win rate (LLM judge) | 0.40 | proportion | 5 |
| Human vs Claude 3 Opus win rate (LLM judge) | 0.53 | proportion | 5 |
| Human vs Command R+ win rate (LLM judge) | 0.60 | proportion | 5 |
| Human vs Gemini Pro win rate (LLM judge) | 0.80 | proportion | 5 |
| GPT-4 Turbo vs Claude 3 Opus win rate (LLM judge) | 0.67 | proportion | 5 |
| GPT-4 Turbo vs Command R+ win rate (LLM judge) | 0.73 | proportion | 5 |
| GPT-4 Turbo vs Gemini Pro win rate (LLM judge) | 0.80 | proportion | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Preferences depend on the judge|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]]: Win rates from GPT-4 predicted preferences may not generalize across people
- [[sysrev/dgraph/caveats/CVT - Order and length can sway judges|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]: Pairwise GPT-4 preferences may reflect position or length bias

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]: Pairwise win rates from GPT-4 Turbo can be compared with human win rates, showing partial agreement and partial divergence
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]: GPT-4 Turbo preferring human reviews over its own bears on how good LLM reviews are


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
| `aliases` | EVD - GPT-4 Turbo judging reviews of 150 OpenReview research reports preferred human reviews to its own, but preferred its own to Claude 3 Opus, Command R+, and Gemini Pro (Bard) (own win rates: 40% vs. humans; 67%, 73%, and 80% vs. the models). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports the pairwise win rates from GPT-4 Turbo automatic evaluation of reviews. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews/QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]; [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports/QUE Q-Q6 - How well can LLMs review research reports]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks/EVD E-F3 · The model judge matched the top ranks]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22515-c1b8-7d37-8883-bc486ee19569 |
| `draftID` | E-F4 |
| `title` | The model judge also preferred human reviews head-to-head |
| `summary` | The model judge also preferred human reviews head-to-head. In direct comparisons, GPT-4 Turbo chose human reviews 60% of the time and its own reviews 40% (Figure 5, p. 5). |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | numbers not on the extraction card: 40, 67, 73, 80 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Review generation and recommendation |

</details>
