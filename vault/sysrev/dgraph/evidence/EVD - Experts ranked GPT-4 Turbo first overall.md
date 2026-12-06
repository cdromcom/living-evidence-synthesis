---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command R+, Claude 3 Opus, and Gemini Pro (Bard) (Bradley-Terry scores: 0.558 vs. 0.501, 0.277, 0.000, and -0.522)."
evd_tier: primary
evd_tier_reason: "Directly compares LLM and human peer review quality via human preference Bradley-Terry rankings."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22515-b000-75c4-b291-48b9760350fc
draftID: E-F1
title: "Experts ranked GPT-4 Turbo first overall"
summary: "Experts ranked GPT-4 Turbo first overall. Bradley-Terry scores from expert preferences were 0.558 for GPT-4 Turbo, 0.501 for humans, and 0.277 for Command R+ (Table 1, p. 5). Claude 3 Opus was the reference at 0.000, and Gemini Pro scored -0.522 (Table 1, p. 5)."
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
check_decision_model_score: 0.96
check_writing_rules: "pass"
check_review_status: "pass"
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

In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command R+, Claude 3 Opus, and Gemini Pro (Bard) (Bradley-Terry scores: 0.558 vs. 0.501, 0.277, 0.000, and -0.522).

> "1 GPT-4 Turbo (April 9, 2024) 0.558"<span class="cite" data-cite="Tyser et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Tyser et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F1-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 5
> **Caption:** Table 1 of Tyser et al. 2024, the table that the numbers come from.
>
> ![[tyserAIDrivenReviewSystems2024-src-table1-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Randomized pairwise comparison (Reviewer Arena).
>
> **Outcome measured:** Bradley-Terry preference score and ranking from blind pairwise human evaluations.
>
> **Tools or models:** LLM-generated peer reviews from GPT-4 Turbo (April 9, 2024), Command R+, Claude 3 Opus, and Gemini Pro (Bard).

### How?

> **Comparison:** Human peer reviews from OpenReview submissions.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 150 OpenReview submissions evaluated by 5 expert evaluators.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of papers | 150 | papers | 4 |
| Number of human expert evaluators | 5 | evaluators | 4 |
| GPT-4 Turbo Bradley-Terry score | 0.558 | BT coefficient | 5 |
| Human Bradley-Terry score | 0.501 | BT coefficient | 5 |
| Command R+ Bradley-Terry score | 0.277 | BT coefficient | 5 |
| Claude 3 Opus Bradley-Terry score | 0.000 | BT coefficient | 5 |
| Gemini Pro (Bard) Bradley-Terry score | -0.522 | BT coefficient | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Preferences depend on the judge|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]]: Human rankings may reflect experts' preferences that others might not share
- [[sysrev/dgraph/caveats/CVT - Model-only review introduces further risks|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]]: LLM review ranking could hide evaluation bias or hallucinations

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in blind human evaluation|CLM C-C1a - LLM reviews align well with human reviews in blind human evaluation.]]: Experts ranking GPT-4 Turbo above humans in blind comparisons supports the alignment claim

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]: Expert blind rankings place GPT-4 Turbo reviews above human ones, a direct quality comparison of LLM and human reviews
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]: Ranking GPT-4 Turbo first among reviewers shows how well an LLM can write reviews of research reports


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
| `aliases` | EVD - In blind review comparisons for 150 OpenReview research reports, experts ranked GPT-4 Turbo ahead of humans, Command R+, Claude 3 Opus, and Gemini Pro (Bard) (Bradley-Terry scores: 0.558 vs. 0.501, 0.277, 0.000, and -0.522). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares LLM and human peer review quality via human preference Bradley-Terry rankings. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]; [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports/QUE Q-Q6 - How well can LLMs review research reports]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22515-b000-75c4-b291-48b9760350fc |
| `draftID` | E-F1 |
| `title` | Experts ranked GPT-4 Turbo first overall |
| `summary` | Experts ranked GPT-4 Turbo first overall. Bradley-Terry scores from expert preferences were 0.558 for GPT-4 Turbo, 0.501 for humans, and 0.277 for Command R+ (Table 1, p. 5). Claude 3 Opus was the reference at 0.000, and Gemini Pro scored -0.522 (Table 1, p. 5). |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.96 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Review generation and recommendation |

</details>
