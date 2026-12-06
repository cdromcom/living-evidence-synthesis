---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - All 40 models appraised 10 pharmacoepidemiology research reports with APPRAISE faster than human reviewers (mean time per report: 0.80-17.22 vs. 61.05 minutes; median across models: 5.0 minutes)."
evd_tier: primary
evd_tier_reason: "Directly benchmarks assessment efficiency (time per study) of all 40 LLMs against human reviewers."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal|CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-5de6-784f-81ce-27f55e852189
draftID: E-F10
title: "Primary: Model appraisals took less time"
summary: "Primary: Model appraisals took less time. Models averaged 0.80 to 17.22 minutes per APPRAISE appraisal, compared with 61.05 minutes for human reviewers (Assessment Times, p. 1066). The median across models was 5.0 minutes (Figure 4, p. 1070). The study did not measure how long experts would take to check or correct model ratings."
source: "[[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]"
citekey: okekeComparativePerformanceLarge2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/okekeComparativePerformanceLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/moderate"
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.89
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: -17.22"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 71pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]

## Evidence

All 40 models appraised 10 pharmacoepidemiology research reports with APPRAISE faster than human reviewers (mean time per report: 0.80-17.22 vs. 61.05 minutes; median across models: 5.0 minutes).

> "Human reviewers required an average of 61.05 minutes to assess each study. All evaluated LLMs were significantly faster, with average time ranging from 0.80 to 17.22 minutes relative to the human benchmark."<span class="cite" data-cite="Okeke et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Okeke et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-evd-E-F10-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Time required to complete a full 28-item APPRAISE bias assessment per RWE study..
>
> **Outcome measured:** time: Mean assessment time per study (human reviewers) = 61.05 minutes (PDF page 5); time: Mean assessment time per study (fastest LLM) = 0.80 minutes (PDF page 5); time: Mean assessment time per study (slowest LLM) = 17.22 minutes (PDF page 5); time: Median assessment time per study (all 40 LLMs) = 5.0 minutes (PDF page 9).
>
> **Index test (AI system):** 40 LLMs from OpenAI, Anthropic, Google, xAI, Meta, and DeepSeek automated via an R Shiny API pipeline..

### How?

> **Reference test:** Average full-evaluation time of 2 independent human reviewers with pharmacoepidemiology training (61.05 minutes per study)..

### When?

> **Timeframe:** Study execution dates not reported; RWE studies published 2016–2025; model versions available early 2026 (API docs accessed Feb–Apr 2026)..

### Who?

> **Population:** 10 published RWE pharmacoepidemiology studies (2016–2025) appraised on 28 APPRAISE items each..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human reviewer mean assessment time | 61.05 | minutes | 5 |
| Included RWE studies | 10 | studies | 5 |
| Total LLMs evaluated | 40 | models | 9 |
| Minimum LLM mean assessment time | 0.80 | minutes | 5 |
| Maximum LLM mean assessment time | 17.22 | minutes | 5 |
| Overall median LLM assessment time | 5.0 | minutes | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Small, selected sample|CVT V-V1 - The 10 handpicked studies may not represent the range of pharmacoepidemiology research.]]: The time savings may differ on reports of other lengths or designs
- [[sysrev/dgraph/caveats/CVT - Model versions change|CVT V-V4 - The benchmark applies to the model versions tested, which developers may update or replace.]]: Later versions may take more or less time to complete an appraisal
- [[sysrev/dgraph/caveats/CVT - Repeatability is unknown|CVT V-V6 - The benchmark did not test whether models gave the same answers when run again with identical prompts.]]: The time comparison does not show what a workflow that checks for stable answers would take
- [[sysrev/dgraph/caveats/CVT - Prompt effects were not isolated|CVT V-V8 - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.]]: A different prompt structure could change the time saved over manual appraisal

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal|CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]]: Faster appraisals give models a practical role even when experts retain the final judgment


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/ef9147d5900e.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/8d4fdf2a9b57.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/eb13ac1c7712.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/d58f024f1e94.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/425bf185635f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/e77810825d20.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/15b8408e1a37.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2a6cf75a4b73.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/90e9739b396d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/945f832db5bb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/9f4b81a142c7.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - All 40 models appraised 10 pharmacoepidemiology research reports with APPRAISE faster than human reviewers (mean time per report: 0.80-17.22 vs. 61.05 minutes; median across models: 5.0 minutes). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly benchmarks assessment efficiency (time per study) of all 40 LLMs against human reviewers. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal/CLM C-C5 - LLMs are better suited to assisting experts than replacing them in risk-of-bias appraisal.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-5de6-784f-81ce-27f55e852189 |
| `draftID` | E-F10 |
| `title` | Primary: Model appraisals took less time |
| `summary` | Primary: Model appraisals took less time. Models averaged 0.80 to 17.22 minutes per APPRAISE appraisal, compared with 61.05 minutes for human reviewers (Assessment Times, p. 1066). The median across models was 5.0 minutes (Figure 4, p. 1070). The study did not measure how long experts would take to check or correct model ratings. |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -17.22 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
