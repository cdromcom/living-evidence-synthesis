---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 reviewing conference research reports with all venue documents scored correctness lower and novelty higher than humans (mean correctness: 2.81 vs. 3.22; technical novelty: 2.83 vs. 2.64; empirical novelty: 2.86 vs. 2.67)."
evd_tier: secondary
evd_tier_reason: "Reports sub-dimension score distribution means complementing the overall score distribution comparison in F7."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Model recommendations were lower, but confidence higher|EVD E-F7 · Model recommendations were lower, but confidence higher]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22516-1883-76e4-bdbd-c469e3fc9664
draftID: E-F8
title: "The fully prompted model rated novelty higher"
summary: "The fully prompted model rated novelty higher. Technical novelty and significance averaged 2.83 for the model versus 2.64 for humans, and empirical novelty averaged 2.86 versus 2.67 (Figure 30, p. 36). Correctness went the other way, at 2.81 versus 3.22 (Figure 30, p. 36)."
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
page: "36"
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.91
check_writing_rules: "pass"
check_review_status: "pass with notes"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
taskType: "Score and decision prediction"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

## Evidence

GPT-4 reviewing conference research reports with all venue documents scored correctness lower and novelty higher than humans (mean correctness: 2.81 vs. 3.22; technical novelty: 2.83 vs. 2.64; empirical novelty: 2.86 vs. 2.67).

> "Figure 30: Comparison of score distributions of human reviews and GPT-4 with all documents (P5) for correctness, technical and empirical novelty, and significance."<span class="cite" data-cite="Tyser et al., 2024, p. 36, Appendix L">1</span>

> [!grounding]- Grounding screenshot: quote, p. 36
> **Caption:** The quote from Tyser et al., 2024, p. 36, Appendix L, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F8-quote.png]]


> [!grounding]- Grounding screenshot: Figure 30, p. 36
> **Caption:** Figure 30 of Tyser et al. 2024, the table that the numbers come from.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure30-p36.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Observational score distribution comparison.
>
> **Outcome measured:** Score distributions and means for correctness, technical novelty and significance, and empirical novelty and significance.
>
> **Tools or models:** GPT-4 with all venue context documents (P5).

### How?

> **Comparison:** Human reviewers.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Academic conference papers (sample size not reported).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| GPT-4 P5 mean correctness | 2.81 | score | 36 |
| Human mean correctness | 3.22 | score | 36 |
| GPT-4 P5 mean technical novelty and significance | 2.83 | score | 36 |
| Human mean technical novelty and significance | 2.64 | score | 36 |
| GPT-4 P5 mean empirical novelty and significance | 2.86 | score | 36 |
| Human mean empirical novelty and significance | 2.67 | score | 36 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Venue guidance needs upkeep|CVT V-V1 - The venue documents used to bring LLM review scores closer to human scores need yearly updates.]]: All-document dimension scores depend on documents needing updates
- [[sysrev/dgraph/caveats/CVT - Calibration did not fix confidence|CVT V-V5 - Even with all venue documents, GPT-4 gave higher confidence ratings more often than human reviewers did.]]: Score distributions with all documents show similarity except for confidence

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human|CLM C-C2 - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers.]]: Correctness and novelty with all documents are near human values

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]]: Correctness and novelty means with all venue documents are compared with human means, measuring score match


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
| `aliases` | EVD - GPT-4 reviewing conference research reports with all venue documents scored correctness lower and novelty higher than humans (mean correctness: 2.81 vs. 3.22; technical novelty: 2.83 vs. 2.64; empirical novelty: 2.86 vs. 2.67). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Reports sub-dimension score distribution means complementing the overall score distribution comparison in F7. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores/QUE Q-Q5 - How closely do LLM review scores match human review scores]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Model recommendations were lower, but confidence higher/EVD E-F7 · Model recommendations were lower, but confidence higher]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22516-1883-76e4-bdbd-c469e3fc9664 |
| `draftID` | E-F8 |
| `title` | The fully prompted model rated novelty higher |
| `summary` | The fully prompted model rated novelty higher. Technical novelty and significance averaged 2.83 for the model versus 2.64 for humans, and empirical novelty averaged 2.86 versus 2.67 (Figure 30, p. 36). Correctness went the other way, at 2.81 versus 3.22 (Figure 30, p. 36). |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 36 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.91 |
| `check_writing_rules` | pass |
| `check_review_status` | pass with notes |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Score and decision prediction |

</details>
