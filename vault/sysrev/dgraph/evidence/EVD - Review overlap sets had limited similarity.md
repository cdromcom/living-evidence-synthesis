---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model reviewer pairs had in common (weighted Jaccard similarity across all overlap-set pairs: mean 0.214, range 0.17-0.26)."
evd_tier: secondary
evd_tier_reason: "Provides weighted Jaccard similarity across overlap pairs to contextualize the summary overlap result in F15."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - The model found more shared points with humans|EVD E-F15 · The model found more shared points with humans]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22516-1899-789b-9bc0-bac9c61d4316
draftID: E-F16
title: "Review overlap sets had limited similarity"
summary: "Review overlap sets had limited similarity. Weighted Jaccard similarity, which compares shared points with all points while weighting match strength, averaged 0.214 across pairs of overlap sets (Appendix I, p. 29). These sets came from human-only and human–model comparisons."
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
page: "29"
check_detail_check: "minor (partly, partly; by another model)"
check_decision_model_score: 0.87
check_writing_rules: "numbers not on the extraction card: -0.26"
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

GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model reviewer pairs had in common (weighted Jaccard similarity across all overlap-set pairs: mean 0.214, range 0.17-0.26).

> "The average weighted Jaccard similarity across all pairs is 0.214."<span class="cite" data-cite="Tyser et al., 2024, p. 29, Appendix I">1</span>

> [!grounding]- Grounding screenshot: quote, p. 29
> **Caption:** The quote from Tyser et al., 2024, p. 29, Appendix I, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-evd-E-F16-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Automated content similarity comparison.
>
> **Outcome measured:** Weighted Jaccard similarity between review summary overlap pairs.
>
> **Tools or models:** GPT-4 review summary points.

### How?

> **Comparison:** Human review summary points.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** Academic papers with three human reviews and an LLM review (sample size not reported).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Average weighted Jaccard similarity across all pairs | 0.214 | similarity | 29 |
| Minimum pairwise weighted Jaccard similarity | 0.17 | similarity | 5 |
| Maximum pairwise weighted Jaccard similarity | 0.26 | similarity | 29 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Order and length can sway judges|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]: GPT-4 matching underlying similarity may be affected by judge biases

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]: Weighted Jaccard similarity of matched points compares human-human and human-LLM review content
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]: Similarity of LLM reviews to human reviews indicates how well LLMs cover the same issues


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
| `aliases` | EVD - GPT-4 matched review summary points to compare what human reviewer pairs had in common with what human and model reviewer pairs had in common (weighted Jaccard similarity across all overlap-set pairs: mean 0.214, range 0.17-0.26). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides weighted Jaccard similarity across overlap pairs to contextualize the summary overlap result in F15. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality/QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]; [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports/QUE Q-Q6 - How well can LLMs review research reports]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - The model found more shared points with humans/EVD E-F15 · The model found more shared points with humans]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22516-1899-789b-9bc0-bac9c61d4316 |
| `draftID` | E-F16 |
| `title` | Review overlap sets had limited similarity |
| `summary` | Review overlap sets had limited similarity. Weighted Jaccard similarity, which compares shared points with all points while weighting match strength, averaged 0.214 across pairs of overlap sets (Appendix I, p. 29). These sets came from human-only and human–model comparisons. |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/evd; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 29 |
| `check_detail_check` | minor (partly, partly; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | numbers not on the extraction card: -0.26 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `taskType` | Review generation and recommendation |

</details>
