---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5-mini's ratings on 1,007 environmental health paper-domain pairs showed acceptable agreement with humans in some nonexact cases, and missing information often explained conflicts (27% acceptable agreement; 40% of conflicts on average)."
evd_tier: secondary
evd_tier_reason: "Qualitative failure analysis identifying the primary drivers of human-LLM discrepancies across domains."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient|CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d55-dc52-701a-a4da-fbf0201f8c87
draftID: E-F26
title: "Missing details often prompted higher ratings"
summary: "Missing details often prompted higher ratings. Secondary result: The qualitative review linked GPT-5-mini’s stricter NavGuide ratings to missing information in an average of 40% of conflicts with human reviewers (Qualitative Assessment of GPT-5-Mini Justifications, p. 7). For selective outcome reporting, the model rated 52 of 54 same-direction cases more strictly because it found no explicit ..."
source: "[[sysrev/dgraph/source/adamLargeLanguageModel2026|Adam et al. 2026]]"
citekey: adamLargeLanguageModel2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/evd"
  - "paper/adamLargeLanguageModel2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L4-M5-H2
tripod_llm_pct: 88pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/adamLargeLanguageModel2026|Adam et al. 2026]]

## Evidence

GPT-5-mini's ratings on 1,007 environmental health paper-domain pairs showed acceptable agreement with humans in some nonexact cases, and missing information often explained conflicts (27% acceptable agreement; 40% of conflicts on average).

> "Additionally, approximately 27% (272/1007) of cases were classified as acceptable agreement, ranging from 8% (10/127) in domain 4 to 48% (61/127) in domain 1."<span class="cite" data-cite="Adam et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Adam et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[adamLargeLanguageModel2026-evd-E-F26-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Sources and thematic causes of human-LLM RoB discrepancies..
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** GPT-5-mini (Azure OpenAI version 2025-08-07) ratings and generated justifications..

### How?

> **Reference test:** Human reviewer rationales and qualitative discrepancy tagging by four team members..

### When?

> **Timeframe:** NAS SR searched March 2021 (2022 report); GPT-5-mini version 2025-08-07; exact evaluation dates not reported..

### Who?

> **Population:** 1,007 paper-domain assessments (including 272 acceptable-agreement cases) from 128 observational PFAS studies..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/adamLargeLanguageModel2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Acceptable agreement percent | 27 | % | 7 |
| Acceptable agreement count | 272 | count | 7 |
| Total assessed cases | 1007 | count | 7 |
| Domain 4 acceptable agreement percent | 8 | % | 7 |
| Domain 4 acceptable agreement count | 10 | count | 7 |
| Domain 4 denominator (prose) | 127 | count | 7 |
| Domain 1 acceptable agreement percent | 48 | % | 7 |
| Domain 1 acceptable agreement count | 61 | count | 7 |
| Domain 1 denominator | 127 | count | 7 |
| Domain 7 downgrades due to no explicit prespecified protocol | 52 | count | 7 |
| Domain 7 acceptable agreement citations | 54 | count | 7 |
| Average share of conflicts due to downgrading for missing information | 40 | % | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Justifications cannot establish causes|CVT V-V6 - Model-generated justifications were not validated as evidence of why the model assigned its ratings.]]: The tags identify possible explanations for rating differences, not verified causes

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient|CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]]: The analysis shows that missing information often prompted stricter judgments than human reviewers made


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/64ddd65118be.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/7a9e01c6dd31.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/8d3e98463b1b.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | hash `n/a` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/48413d4272a5.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/3047b225a8ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/ffb5fdf84bf9.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/35a8d03fdbf8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/8d487ffe5a11.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/7e2b52f60610.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/fdc79a3a585e.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 10:58 | `caption-verify-v1.md` (not in a git repository) | `responses/b9bb7fb92e35.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-06_o5b-h2a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-5-mini's ratings on 1,007 environmental health paper-domain pairs showed acceptable agreement with humans in some nonexact cases, and missing information often explained conflicts (27% acceptable agreement; 40% of conflicts on average). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Qualitative failure analysis identifying the primary drivers of human-LLM discrepancies across domains. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient/CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d55-dc52-701a-a4da-fbf0201f8c87 |
| `draftID` | E-F26 |
| `title` | Missing details often prompted higher ratings |
| `summary` | Missing details often prompted higher ratings. Secondary result: The qualitative review linked GPT-5-mini’s stricter NavGuide ratings to missing information in an average of 40% of conflicts with human reviewers (Qualitative Assessment of GPT-5-Mini Justifications, p. 7). For selective outcome reporting, the model rated 52 of 54 same-direction cases more strictly because it found no explicit ... |
| `source` | [[sysrev/dgraph/source/adamLargeLanguageModel2026/Adam et al. 2026]] |
| `citekey` | adamLargeLanguageModel2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/adamLargeLanguageModel2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M5-H2 |
| `tripod_llm_pct` | 88pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
