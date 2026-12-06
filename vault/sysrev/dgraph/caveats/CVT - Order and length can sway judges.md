---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - LLM evaluators can favor the first option or a longer review regardless of quality."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks|EVD E-F3 · The model judge matched the top ranks]]"
  - "[[sysrev/dgraph/evidence/EVD - The model judge also preferred human reviews head-to-head|EVD E-F4 · The model judge also preferred human reviews head-to-head]]"
  - "[[sysrev/dgraph/evidence/EVD - Judges differed on which reviews explained scores better|EVD E-F9 · Judges differed on which reviews explained scores better]]"
  - "[[sysrev/dgraph/evidence/EVD - Both judges rated model revision guidance higher|EVD E-F10 · Both judges rated model revision guidance higher]]"
  - "[[sysrev/dgraph/evidence/EVD - Judges differed on which reviews were more specific|EVD E-F11 · Judges differed on which reviews were more specific]]"
  - "[[sysrev/dgraph/evidence/EVD - The model found more shared points with humans|EVD E-F15 · The model found more shared points with humans]]"
  - "[[sysrev/dgraph/evidence/EVD - Review overlap sets had limited similarity|EVD E-F16 · Review overlap sets had limited similarity]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22516-7060-71f9-9879-f653d3a0267d
draftID: V-V3
title: "Order and length can sway judges"
summary: "Order and length can sway judges. A model judge can favor a review for how it is presented rather than what it says."
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/cvt"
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
page: "5"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
---

## Source

[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]

### Caveat

LLM evaluators can favor the first option or a longer review regardless of quality.

### Supporting Quote

> [!info] Quotes
>
> "LLMs exhibit various biases that can affect their judgment. For instance, models may exhibit position bias, favoring the first option presented, or verbosity bias, where longer, more detailed responses are preferred irrespective of quality (Liu et al. 2024); (Saito et al. 2023)."<span class="cite" data-cite="Tyser et al., 2024, p. 5, Section 3">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Tyser et al., 2024, p. 5, Section 3, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks|EVD E-F3 · The model judge matched the top ranks]]: GPT-4 as judge may favor first position or longer reviews
- [[sysrev/dgraph/evidence/EVD - The model judge also preferred human reviews head-to-head|EVD E-F4 · The model judge also preferred human reviews head-to-head]]: Pairwise GPT-4 preferences may reflect position or length bias
- [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews explained scores better|EVD E-F9 · Judges differed on which reviews explained scores better]]: GPT-4 ratings of explanation quality could reflect verbosity bias
- [[sysrev/dgraph/evidence/EVD - Both judges rated model revision guidance higher|EVD E-F10 · Both judges rated model revision guidance higher]]: GPT-4 ratings of guidance could reflect verbosity or position bias
- [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews were more specific|EVD E-F11 · Judges differed on which reviews were more specific]]: GPT-4 specificity ratings could be influenced by length
- [[sysrev/dgraph/evidence/EVD - The model found more shared points with humans|EVD E-F15 · The model found more shared points with humans]]: GPT-4 matching of summary points may be affected by judge biases
- [[sysrev/dgraph/evidence/EVD - Review overlap sets had limited similarity|EVD E-F16 · Review overlap sets had limited similarity]]: GPT-4 matching underlying similarity may be affected by judge biases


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
| `aliases` | CVT - LLM evaluators can favor the first option or a longer review regardless of quality. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks/EVD E-F3 · The model judge matched the top ranks]]; [[sysrev/dgraph/evidence/EVD - The model judge also preferred human reviews head-to-head/EVD E-F4 · The model judge also preferred human reviews head-to-head]]; [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews explained scores better/EVD E-F9 · Judges differed on which reviews explained scores better]]; [[sysrev/dgraph/evidence/EVD - Both judges rated model revision guidance higher/EVD E-F10 · Both judges rated model revision guidance higher]]; [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews were more specific/EVD E-F11 · Judges differed on which reviews were more specific]]; [[sysrev/dgraph/evidence/EVD - The model found more shared points with humans/EVD E-F15 · The model found more shared points with humans]]; [[sysrev/dgraph/evidence/EVD - Review overlap sets had limited similarity/EVD E-F16 · Review overlap sets had limited similarity]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22516-7060-71f9-9879-f653d3a0267d |
| `draftID` | V-V3 |
| `title` | Order and length can sway judges |
| `summary` | Order and length can sway judges. A model judge can favor a review for how it is presented rather than what it says. |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/cvt; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed |
| `page` | 5 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |

</details>
