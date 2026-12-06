---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5-mini differed in risk direction from human consensus on 85 of 1,007 environmental health paper-domain pairs, and an unblinded expert more often matched the human rating exactly (47.0% human; 30.6% model; 22.4% between)."
evd_tier: secondary
evd_tier_reason: "Expert re-adjudication of directional disagreements tests whether LLM disagreements expose genuine human assessment errors."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient|CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d55-d9aa-7755-a4fa-93b697d813b1
draftID: E-F25
title: "Expert reconsideration sometimes favored the model"
summary: "Expert reconsideration sometimes favored the model. Secondary result: GPT-5-mini and human consensus disagreed on NavGuide risk direction in 85 of 1,007 cases (Table 5, p. 7). After reviewing both justifications, the expert exactly matched the human rating in 47.0% of those cases and the model in 30.6% (Table 5, p. 7). The expert chose a rating between the original labels in 22.4% of those ..."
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
check_decision_model_score: 0.81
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

GPT-5-mini differed in risk direction from human consensus on 85 of 1,007 environmental health paper-domain pairs, and an unblinded expert more often matched the human rating exactly (47.0% human; 30.6% model; 22.4% between).

> "Overall 85/1007 (8.4) 40/85 (47.0) 26/85 (30.6) 19/85 (22.4) 47/85 (55.3) 38/85 (44.7)"<span class="cite" data-cite="Adam et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Adam et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[adamLargeLanguageModel2026-evd-E-F25-quote.png]]


> [!grounding]- Grounding screenshot: Table 5, p. 7
> **Caption:** Table 5 of Adam et al. 2026, the table that the numbers come from.
>
> ![[adamLargeLanguageModel2026-src-table5-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Correctness of human versus GPT-5-mini RoB ratings in directional disagreement cases..
>
> **Outcome measured:** accuracy: Directional disagreement rate = 8.4 % (PDF page 7); accuracy: Post-AI adjudication exact agreement with GPT-5-mini = 30.6 % (PDF page 7); accuracy: Post-AI adjudication exact agreement with Human = 47.0 % (PDF page 7); accuracy: Post-AI adjudication directional agreement with GPT-5-mini = 44.7 % (PDF page 7); accuracy: Post-AI adjudication directional agreement with Human = 55.3 % (PDF page 7).
>
> **Index test (AI system):** GPT-5-mini (Azure OpenAI version 2025-08-07) ratings and generated justifications..

### How?

> **Reference test:** Unblinded post-AI re-adjudication by one PFAS subject-matter expert (JL) reviewing both human and LLM justifications..

### When?

> **Timeframe:** NAS SR searched March 2021 (2022 report); GPT-5-mini version 2025-08-07; exact evaluation dates not reported..

### Who?

> **Population:** 85 paper-domain pairs (of 1,007 assessed across 128 observational PFAS studies) with directional human-AI disagreement..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/adamLargeLanguageModel2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Directional disagreement count | 85 | count | 7 |
| Total assessed records | 1007 | count | 7 |
| Directional disagreement rate | 8.4 | % | 7 |
| Domain 3 disagreement count | 1 | count | 7 |
| Domain 3 denominator | 127 | count | 7 |
| Domain 3 disagreement rate | 0.8 | % | 7 |
| Domain 1 disagreement count | 31 | count | 7 |
| Domain 1 denominator | 127 | count | 7 |
| Domain 1 disagreement rate | 24.4 | % | 7 |
| Post-AI exact agreement with human count | 40 | count | 7 |
| Post-AI exact agreement with human percent | 47.0 | % | 7 |
| Post-AI exact agreement with GPT-5-mini count | 26 | count | 7 |
| Post-AI exact agreement with GPT-5-mini percent | 30.6 | % | 7 |
| Post-AI exact agreement between count | 19 | count | 7 |
| Post-AI exact agreement between percent | 22.4 | % | 7 |
| Post-AI directional agreement with human count | 47 | count | 7 |
| Post-AI directional agreement with human percent | 55.3 | % | 7 |
| Post-AI directional agreement with GPT-5-mini count | 38 | count | 7 |
| Post-AI directional agreement with GPT-5-mini percent | 44.7 | % | 7 |
| Overall rating change percent (prose) | 4 | % | 6 |
| Overall rating change count (prose) | 43 | count | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Justifications cannot establish causes|CVT V-V6 - Model-generated justifications were not validated as evidence of why the model assigned its ratings.]]: An expert could find a justification persuasive without it revealing why the model chose that rating
- [[sysrev/dgraph/caveats/CVT - Reconsideration covered only directional disagreements|CVT V-V7 - Expert re-adjudication covered only directional disagreements, so it could not produce an updated benchmark for all ratings.]]: The expert's decisions on directional disagreements cannot establish revised agreement across the full benchmark

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient|CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]]: The expert sometimes sided with the model, so some flagged disagreements merited reconsideration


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
| `aliases` | EVD - GPT-5-mini differed in risk direction from human consensus on 85 of 1,007 environmental health paper-domain pairs, and an unblinded expert more often matched the human rating exactly (47.0% human; 30.6% model; 22.4% between). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Expert re-adjudication of directional disagreements tests whether LLM disagreements expose genuine human assessment errors. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient/CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d55-d9aa-7755-a4fa-93b697d813b1 |
| `draftID` | E-F25 |
| `title` | Expert reconsideration sometimes favored the model |
| `summary` | Expert reconsideration sometimes favored the model. Secondary result: GPT-5-mini and human consensus disagreed on NavGuide risk direction in 85 of 1,007 cases (Table 5, p. 7). After reviewing both justifications, the expert exactly matched the human rating in 47.0% of those cases and the model in 30.6% (Table 5, p. 7). The expert chose a rating between the original labels in 22.4% of those ... |
| `source` | [[sysrev/dgraph/source/adamLargeLanguageModel2026/Adam et al. 2026]] |
| `citekey` | adamLargeLanguageModel2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/adamLargeLanguageModel2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.81 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M5-H2 |
| `tripod_llm_pct` | 88pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
