---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Even a clear conclusion can trigger a false flag when the model mistakes the better-performing control arm for the intervention."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]]"
  - "[[sysrev/dgraph/evidence/EVD - Conclusion-only errors had several possible explanations|EVD E-F13 · Conclusion-only errors had several possible explanations]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3e-f10a-7f3e-ae74-4026798bafe3
draftID: V-V2
title: "Control-arm confusion can trigger a flag"
summary: "Control-arm confusion can trigger a flag. The model could mistake a clearly named winning treatment for the intervention when it was actually the control."
source: "[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]"
citekey: koechliLargeLanguageModels2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/cvt"
  - "paper/koechliLargeLanguageModels2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "14"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
---

## Source

[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]

### Caveat

Even a clear conclusion can trigger a false flag when the model mistakes the better-performing control arm for the intervention.

### Supporting Quote

> [!info] Quotes
>
> "Our findings also highlight that the LLM-based approach is not perfectly specific: Two of the ten studies’ conclusions clearly mentioned which arm had better outcomes. However, the LLM did not know which arm was the intervention and which arm was the control, so it assumed that the superior arm was the intervention arm."<span class="cite" data-cite="Koechli et al., 2025, p. 14, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Koechli et al., 2025, p. 14, Discussion, highlighted on the page.
>
> ![[koechliLargeLanguageModels2025-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]]: A conclusion-only error can come from misidentifying the control arm rather than from misleading wording
- [[sysrev/dgraph/evidence/EVD - Conclusion-only errors had several possible explanations|EVD E-F13 · Conclusion-only errors had several possible explanations]]: A flag can reflect confusion about the trial arms even when the conclusion clearly names the better treatment


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/736cc0fc8469.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/b13a33db785d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/b768a344d1a3.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/be98a72cc3d3.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/d25eb596daa3.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/610a733c7891.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/fd5008fcd3c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/26ad3a4692e9.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/c4af43c902fe.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/857d99d728c6.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - Even a clear conclusion can trigger a false flag when the model mistakes the better-performing control arm for the intervention. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone/EVD E-F3 · o1 led with the conclusion alone]]; [[sysrev/dgraph/evidence/EVD - Conclusion-only errors had several possible explanations/EVD E-F13 · Conclusion-only errors had several possible explanations]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3e-f10a-7f3e-ae74-4026798bafe3 |
| `draftID` | V-V2 |
| `title` | Control-arm confusion can trigger a flag |
| `summary` | Control-arm confusion can trigger a flag. The model could mistake a clearly named winning treatment for the intervention when it was actually the control. |
| `source` | [[sysrev/dgraph/source/koechliLargeLanguageModels2025/Koechli et al. 2025]] |
| `citekey` | koechliLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/cvt; paper/koechliLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 14 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |

</details>
