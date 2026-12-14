---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How closely do LLM review scores match human review scores?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22516-3b99-76a8-8bb7-3e15890be42c
draftID: Q-Q5
title: "How closely do LLM review scores match human review scores?"
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/que"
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
  - "task/score-and-decision-prediction"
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
page: "1"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How closely do LLM review scores match human review scores?"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
que_tier: primary
que_tier_reason: "agreement of review scores"
answers_RQ: "P, I, O"
taskType: "Score and decision prediction"
---

## Question

How closely do LLM review scores match human review scores?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We mitigate the risks of misuse, inflated review scores, overconfident ratings, and skewed score distributions by augmenting the LLM with multiple documents, including the review form, reviewer guide, code of ethics and conduct, area chair guidelines, and previous year statistics, by finding which errors and shortcomings of the paper may be detected by automated reviews, and evaluating pairwise reviewer preferences."<span class="cite" data-cite="Tyser et al., 2024, p. 1, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Tyser et al., 2024, p. 1, Abstract, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-que-Q-Q5-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human|CLM C-C2 - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers.]]: The claim concludes that scores resembled human scores once the LLM had editorial decision information
    - [[sysrev/dgraph/evidence/EVD - Venue documents moved scores toward human ratings|EVD E-F5 · Venue documents moved scores toward human ratings]]: Recommendation means moving closer to human with added conference statistics supports the claim
    - [[sysrev/dgraph/evidence/EVD - Prompt changes did not remove higher model confidence|EVD E-F6 · Prompt changes did not remove higher model confidence]]: Dimension scores across prompts show how well they match human scores
    - [[sysrev/dgraph/evidence/EVD - Model recommendations were lower, but confidence higher|EVD E-F7 · Model recommendations were lower, but confidence higher]]: Recommendation and confidence with all documents are close to human values
    - [[sysrev/dgraph/evidence/EVD - The fully prompted model rated novelty higher|EVD E-F8 · The fully prompted model rated novelty higher]]: Correctness and novelty with all documents are near human values

- [[sysrev/dgraph/evidence/EVD - Model scores disagreed more often toward rejection|EVD E-F12 · Model scores disagreed more often toward rejection]]: Counting accept and reject disagreements against mean human scores measures how closely scores match

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.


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
| `aliases` | QUE - How closely do LLM review scores match human review scores? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22516-3b99-76a8-8bb7-3e15890be42c |
| `draftID` | Q-Q5 |
| `title` | How closely do LLM review scores match human review scores? |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/que; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 1 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How closely do LLM review scores match human review scores? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `que_tier` | primary |
| `que_tier_reason` | agreement of review scores |
| `answers_RQ` | P, I, O |
| `taskType` | Score and decision prediction |

</details>
