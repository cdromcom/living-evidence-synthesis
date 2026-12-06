---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for deleting related work, removing citations or changing equations; 4 for removing baseline comparisons; 3 for overclaiming)."
evd_tier: secondary
evd_tier_reason: "Provides concrete single-paper quantitative score drops illustrating how GPT-4 reacts to specific error edits in F13."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q4 - How well can LLMs identify errors in research reports]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Overclaiming drew larger penalties than technical errors|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22516-188a-787e-b39f-6041b007d3cc
draftID: E-F14
title: "The model spotted a flipped inequality"
summary: "The model spotted a flipped inequality. For one report, the model gave the original 7, the version with changed equations 5, and the version with overclaiming 3 (Appendix G, p. 15). The review flagged the reversed inequality in the changed proof."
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
  - "task/error-detection"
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
page: "15"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
taskType: "Error detection"
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

## Evidence

GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for deleting related work, removing citations or changing equations; 4 for removing baseline comparisons; 3 for overclaiming).

> "Figures 18, 19, 20, 21, 22, 23, 24, 25, 26 show side-by-side examples of an original paper (which received a review score of 7) and edits deleting related work (reducing the score to 5), removing baseline comparisons (reducing the score to 4), removing citations (reducing the score to 5), modifying equations (reducing the score to 5), and over-claiming (reducing the score to 3)."<span class="cite" data-cite="Tyser et al., 2024, p. 15, Appendix G">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Tyser et al., 2024, p. 15, Appendix G, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F14-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Single-paper perturbation case study.
>
> **Outcome measured:** LLM review score and qualitative error identification.
>
> **Tools or models:** GPT-4 review of adversarially modified versions of the paper.

### How?

> **Comparison:** GPT-4 review of the unmodified original paper.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** One academic paper ('Humanly Certifying Superhuman Classifiers').

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Original paper LLM review score | 7 | score | 15 |
| Score after deleting related work | 5 | score | 15 |
| Score after removing citations | 5 | score | 15 |
| Score after modifying equations | 5 | score | 15 |
| Score after removing baseline comparisons | 4 | score | 15 |
| Score after over-claiming | 3 | score | 15 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Error detection varied by report|CVT V-V4 - GPT-4 often gave high confidence scores despite uneven error detection across papers and a tendency to miss ethical concerns and technical errors.]]: The single paper example reflects variation across papers and missed errors
- [[sysrev/dgraph/caveats/CVT - Missing research norms were harder to spot|CVT V-V8 - GPT-4 struggled to identify when authors had not followed expected scientific norms.]]: The example shows detection of some edits but not norm-following issues

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviewers detect some problems, such as overclaiming, better than others|CLM C-C3 - LLM reviewers detect some problems, such as overclaiming, better than others.]]: The worked example shows detection of overclaiming and other edits

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q4 - How well can LLMs identify errors in research reports]]: A worked example shows the LLM lowering scores for specific edits and flagging a flipped inequality, evidence of error detection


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
| `aliases` | EVD - GPT-4 reviewing one research report flagged a flipped inequality and scored edits below the original (7 vs. 5 for deleting related work, removing citations or changing equations; 4 for removing baseline comparisons; 3 for overclaiming). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides concrete single-paper quantitative score drops illustrating how GPT-4 reacts to specific error edits in F13. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports/QUE Q-Q4 - How well can LLMs identify errors in research reports]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Overclaiming drew larger penalties than technical errors/EVD E-F13 · Overclaiming drew larger penalties than technical errors]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22516-188a-787e-b39f-6041b007d3cc |
| `draftID` | E-F14 |
| `title` | The model spotted a flipped inequality |
| `summary` | The model spotted a flipped inequality. For one report, the model gave the original 7, the version with changed equations 5, and the version with overclaiming 3 (Appendix G, p. 15). The review flagged the reversed inequality in the changed proof. |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/error-detection |
| `page` | 15 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Error detection |

</details>
