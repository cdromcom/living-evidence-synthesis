---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLM reviews align well with human reviews in automated LLM comparison."
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22597-e0b7-7041-b6c1-287cbc7f6982
draftID: C-C1b
title: "LLM reviews align well with human reviews in automated LLM comparison."
summary: "LLM reviews align well with human reviews in automated LLM comparison."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/clm"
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
page: "7"
check_writing_rules: "pass"
check_review_status: "rewritten, approved by JP"
drafted_by: "sol (rewritten by Claude Sonnet 5.5 at JP's request)"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
---

## Claim

LLM reviews align well with human reviews in automated LLM comparison.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "LLM-generated reviews align well with human reviewers when evaluated by blind human evaluation and an automatic GPT-4 comparison."<span class="cite" data-cite="Tyser et al., 2024, p. 7, Section 6">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Tyser et al., 2024, p. 7, Section 6, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-clm-C-C1b-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks|EVD E-F3 · The model judge matched the top ranks]]: GPT-4 Turbo's ranking of reviews underlies the automated comparison claim
- [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews explained scores better|EVD E-F9 · Judges differed on which reviews explained scores better]]: Explanation ratings from GPT-4 show favorable LLM review quality
- [[sysrev/dgraph/evidence/EVD - Both judges rated model revision guidance higher|EVD E-F10 · Both judges rated model revision guidance higher]]: Guidance ratings show LLM reviews rated higher by both judges
- [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews were more specific|EVD E-F11 · Judges differed on which reviews were more specific]]: Paper-specificity ratings provide a further quality comparison
- [[sysrev/dgraph/evidence/EVD - The model found more shared points with humans|EVD E-F15 · The model found more shared points with humans]]: Higher overlap with human reviewers supports alignment claim

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How do LLM-generated peer reviews compare to human-generated peer reviews in quality|QUE Q-Q1 - How do LLM-generated peer reviews compare to human-generated peer reviews in quality]]: Concludes LLM reviews match human reviews in quality under automated comparison
- [[sysrev/dgraph/questions/QUE - How closely do LLMs agree with human evaluators when ranking peer reviews|QUE Q-Q2 - How closely do LLMs agree with human evaluators when ranking peer reviews]]: Concludes GPT-4 judging agrees with human evaluators
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q6 - How well can LLMs review research reports]]: Concludes LLMs can review research reports well per automated evaluation

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Preferences depend on the judge|CVT V-V2 - Predictions of which review people will prefer may not generalize because different people can prefer different reviews.]]
- [[sysrev/dgraph/caveats/CVT - Order and length can sway judges|CVT V-V3 - LLM evaluators can favor the first option or a longer review regardless of quality.]]
- [[sysrev/dgraph/caveats/CVT - Model-only review introduces further risks|CVT V-V7 - Relying on LLMs alone for peer review risks bias against some user groups, favoritism toward outputs from similar models, and false or fabricated information.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLM reviews align well with human reviews in automated LLM comparison. |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22597-e0b7-7041-b6c1-287cbc7f6982 |
| `draftID` | C-C1b |
| `title` | LLM reviews align well with human reviews in automated LLM comparison. |
| `summary` | LLM reviews align well with human reviews in automated LLM comparison. |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/clm; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed |
| `page` | 7 |
| `check_writing_rules` | pass |
| `check_review_status` | rewritten, approved by JP |
| `drafted_by` | sol (rewritten by Claude Sonnet 5.5 at JP's request) |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |

</details>
