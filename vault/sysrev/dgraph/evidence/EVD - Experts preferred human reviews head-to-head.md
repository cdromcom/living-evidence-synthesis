---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 Turbo reviews ranked first overall but lost to human reviews when experts compared the two head-to-head (win rates: 27% vs. 73%)."
evd_tier: primary
evd_tier_reason: "Reports the underlying head-to-head human preference win rates among LLM and human reviewers."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Experts ranked GPT-4 Turbo first overall|EVD E-F1 · Experts ranked GPT-4 Turbo first overall]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22515-b8ec-767f-b258-4cf0296d9d49
draftID: E-F2
title: "Experts preferred human reviews head-to-head"
summary: "Experts preferred human reviews head-to-head. In direct comparisons, experts chose human reviews 73% of the time and GPT-4 Turbo reviews 27% (Figure 4, p. 4)."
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
page: "4"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.63
check_writing_rules: "numbers not on the extraction card: 73"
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

GPT-4 Turbo reviews ranked first overall but lost to human reviews when experts compared the two head-to-head (win rates: 27% vs. 73%).

> "Figure 4: Win rates between five reviewers (three closed LLMs, an open LLM, and a human reviewer) based on human preferences."<span class="cite" data-cite="Tyser et al., 2024, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Tyser et al., 2024, p. 4, Results, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F2-quote.png]]


> [!grounding]- Grounding screenshot: Figure 4, p. 4
> **Caption:** Figure 4 of Tyser et al. 2024, the table that the numbers come from.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure4-p4.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Randomized pairwise comparison (Reviewer Arena).
>
> **Outcome measured:** Pairwise win rate based on human evaluator preferences.
>
> **Tools or models:** LLM-generated peer reviews (GPT-4 Turbo, Claude 3 Opus, Command R+, Gemini Pro).

### How?

> **Comparison:** Human peer reviews from OpenReview submissions and other LLMs.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 150 OpenReview submissions evaluated by 5 expert evaluators.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human vs GPT-4 Turbo win rate | 0.73 | proportion | 4 |
| GPT-4 Turbo vs Human win rate | 0.27 | proportion | 5 |
| Human vs Command R+ win rate | 0.53 | proportion | 4 |
| Human vs Gemini Pro win rate | 0.80 | proportion | 4 |
| Human vs Claude 3 Opus win rate | 0.33 | proportion | 4 |
| GPT-4 Turbo vs Claude 3 Opus win rate | 0.73 | proportion | 4 |
| GPT-4 Turbo vs Command R+ win rate | 0.67 | proportion | 4 |
| GPT-4 Turbo vs Gemini Pro win rate | 0.80 | proportion | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Preferences depend on the judge|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]]: Head-to-head win rates reflect specific experts' preferences that may not generalize

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]: Head-to-head expert preference shows humans beating GPT-4 Turbo, a direct LLM versus human quality comparison
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]: The 27% vs 73% loss to humans qualifies how well the LLM reviews papers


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
| `aliases` | EVD - GPT-4 Turbo reviews ranked first overall but lost to human reviews when experts compared the two head-to-head (win rates: 27% vs. 73%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports the underlying head-to-head human preference win rates among LLM and human reviewers. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]; [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports/QUE Q-Q6 - How well can LLMs review research reports]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Experts ranked GPT-4 Turbo first overall/EVD E-F1 · Experts ranked GPT-4 Turbo first overall]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22515-b8ec-767f-b258-4cf0296d9d49 |
| `draftID` | E-F2 |
| `title` | Experts preferred human reviews head-to-head |
| `summary` | Experts preferred human reviews head-to-head. In direct comparisons, experts chose human reviews 73% of the time and GPT-4 Turbo reviews 27% (Figure 4, p. 4). |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.63 |
| `check_writing_rules` | numbers not on the extraction card: 73 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Review generation and recommendation |

</details>
