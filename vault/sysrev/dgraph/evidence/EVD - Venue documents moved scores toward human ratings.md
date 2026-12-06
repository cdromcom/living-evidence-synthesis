---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 reviewing conference research reports scored them above humans with the first prompts, below humans after adding area chair guidelines, and closest with prior conference statistics (means: 7.21, 7.58, 7.62, 4.61, and 5.56 vs. 5.88)."
evd_tier: primary
evd_tier_reason: "Directly evaluates how augmenting GPT-4 with venue-specific reviewing documents aligns overall recommendation scores with human reviewers."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]]"
supports_EVD:
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22515-c1c8-7468-a950-21d21a6f3029
draftID: E-F5
title: "Venue documents moved scores toward human ratings"
summary: "Venue documents moved scores toward human ratings. The paper and review form yielded a model mean recommendation of 7.21, compared with 5.88 for humans (Figure 14, p. 13). Adding area chair guidelines lowered the model mean to 4.61, and adding prior conference statistics brought it to 5.56 (Figure 14, p. 13)."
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
page: "13"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.60
check_writing_rules: "pass"
check_review_status: "pass"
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

GPT-4 reviewing conference research reports scored them above humans with the first prompts, below humans after adding area chair guidelines, and closest with prior conference statistics (means: 7.21, 7.58, 7.62, 4.61, and 5.56 vs. 5.88).

> "After adding guidelines for the area chair (P4), the recommendation score decreases to 4.61, indicating that this context makes the LLM more critical or stringent in its evaluations due to the knowledge of expected outcomes."<span class="cite" data-cite="Tyser et al., 2024, p. 13, Appendix D">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Tyser et al., 2024, p. 13, Appendix D, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F5-quote.png]]


> [!grounding]- Grounding screenshot: Figure 14, p. 13
> **Caption:** Figure 14 of Tyser et al. 2024, the table that the numbers come from.
>
> ![[tyserAIDrivenReviewSystems2024-src-figure14-p13.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** In-context prompt ablation study.
>
> **Outcome measured:** Mean and standard deviation of overall recommendation score.
>
> **Tools or models:** GPT-4 prompted with cumulative venue documents: P1 (paper + review form), P2 (+ reviewer guide), P3 (+ code of ethics and conduct), P4 (+ area chair guidelines), P5 (+ previous year's conference statistics).

### How?

> **Comparison:** Human reviewers.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Academic conference papers (exact sample size and venue not explicitly stated in Appendix D).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human mean recommendation score | 5.88 | score | 13 |
| Human recommendation score SD | 1.61 | SD | 13 |
| GPT-4 P1 mean recommendation score | 7.21 | score | 13 |
| GPT-4 P1 recommendation score SD | 1.03 | SD | 13 |
| GPT-4 P2 mean recommendation score | 7.58 | score | 13 |
| GPT-4 P3 mean recommendation score | 7.62 | score | 13 |
| GPT-4 P4 mean recommendation score | 4.61 | score | 13 |
| GPT-4 P5 mean recommendation score | 5.56 | score | 13 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Venue guidance needs upkeep|CVT V-V1 - The venue documents used to bring LLM review scores closer to human scores need yearly updates.]]: Closer score match came from venue documents, which need yearly updates

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human|CLM C-C2 - When the LLM had information about past editorial decisions, its review scores broadly resembled those of human reviewers.]]: Recommendation means moving closer to human with added conference statistics supports the claim

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores|QUE Q-Q5 - How closely do LLM review scores match human review scores]]: Mean recommendation scores per prompt variant are compared with the human mean, directly measuring score closeness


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
| `aliases` | EVD - GPT-4 reviewing conference research reports scored them above humans with the first prompts, below humans after adding area chair guidelines, and closest with prior conference statistics (means: 7.21, 7.58, 7.62, 4.61, and 5.56 vs. 5.88). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates how augmenting GPT-4 with venue-specific reviewing documents aligns overall recommendation scores with human reviewers. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How closely do LLM review scores match human review scores/QUE Q-Q5 - How closely do LLM review scores match human review scores]] |
| `supports_EVD` |  |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22515-c1c8-7468-a950-21d21a6f3029 |
| `draftID` | E-F5 |
| `title` | Venue documents moved scores toward human ratings |
| `summary` | Venue documents moved scores toward human ratings. The paper and review form yielded a model mean recommendation of 7.21, compared with 5.88 for humans (Figure 14, p. 13). Adding area chair guidelines lowered the model mean to 4.61, and adding prior conference statistics brought it to 5.56 (Figure 14, p. 13). |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/score-and-decision-prediction |
| `page` | 13 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.6 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Score and decision prediction |

</details>
