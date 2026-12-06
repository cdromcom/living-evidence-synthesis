---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini-3 zero-shot appraised 1,021 environmental health paper-domain pairs with NavGuide and agreed with itself more in direction than on exact labels across 5 runs (95% partial; 59% exact)."
evd_tier: secondary
evd_tier_reason: "Evaluates run-to-run reproducibility of Gemini-3 across 5 independent runs, qualifying reliability of sensitivity results."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs are not reliable enough to act as independent second reviewers for risk of bias|CLM C-C1b - LLMs are not reliable enough to act as independent second reviewers for risk of bias.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d55-ce38-706c-9aba-f9856a78c98f
draftID: E-F19
title: "Gemini-3 also varied across repeated assessments"
summary: "Gemini-3 also varied across repeated assessments. Secondary result: Across five runs, Gemini-3 matched its own NavGuide labels exactly in 59% of cases and matched its own risk direction in 95% (Table 4, p. 6)."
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
page: "6"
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

Gemini-3 zero-shot appraised 1,021 environmental health paper-domain pairs with NavGuide and agreed with itself more in direction than on exact labels across 5 runs (95% partial; 59% exact).

> "Overall 632/1019 (62) 602/1021 (59) 917/1019 (90) 971/1021 (95)"<span class="cite" data-cite="Adam et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Adam et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[adamLargeLanguageModel2026-evd-E-F19-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 6
> **Caption:** Table 4 of Adam et al. 2026, the table that the numbers come from.
>
> ![[adamLargeLanguageModel2026-src-table4-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Reproducibility of domain-level RoB ratings across repeated runs..
>
> **Outcome measured:** consistency: 5-run exact agreement (overall) = 59 % (PDF page 6); consistency: 5-run partial agreement (overall) = 95 % (PDF page 6).
>
> **Index test (AI system):** Google Gemini-3 (OpenAI compatibility layer, January 2026), 5 independent zero-shot API runs with default settings on human-extracted passages..

### How?

> **Reference test:** Self-consistency across 5 independent runs of Gemini-3..

### When?

> **Timeframe:** NAS SR searched March 2021 (2022 report); Gemini-3 January 2026; exact evaluation dates not reported..

### Who?

> **Population:** 128 open-access observational PFAS studies (1,021 paper-domain pairs across 8 NavGuide domains) from the 2022 NAS systematic review..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/adamLargeLanguageModel2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Independent runs per pair | 5 | count | 5 |
| Assessed pairs (N) | 1021 | count | 6 |
| Overall exact agreement count | 602 | count | 6 |
| Overall exact agreement percent | 59 | % | 6 |
| Overall partial agreement count | 971 | count | 6 |
| Overall partial agreement percent | 95 | % | 6 |
| Domain 1 exact agreement count | 53 | count | 6 |
| Domain 1 denominator | 127 | count | 6 |
| Domain 1 exact agreement percent | 42 | % | 6 |
| Domain 8 exact agreement count | 122 | count | 6 |
| Domain 8 denominator | 127 | count | 6 |
| Domain 8 exact agreement percent | 96 | % | 6 |
| Domain 1 partial agreement count | 109 | count | 6 |
| Domain 1 partial agreement percent | 86 | % | 6 |
| Domains 2, 4, 7 partial agreement count | 128 | count | 6 |
| Domains 2, 4, 7 denominator | 128 | count | 6 |
| Domains 2, 4, 7 partial agreement percent | 100 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Not a model ranking|CVT V-V5 - Gemini-3 served as a sensitivity check rather than as a model in a formal head-to-head comparison.]]: The repeatability result describes Gemini-3 without establishing its superiority to the other model

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs are not reliable enough to act as independent second reviewers for risk of bias|CLM C-C1b - LLMs are not reliable enough to act as independent second reviewers for risk of bias.]]: Exact labels varied across repeated runs, limiting their reliability without oversight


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
| `aliases` | EVD - Gemini-3 zero-shot appraised 1,021 environmental health paper-domain pairs with NavGuide and agreed with itself more in direction than on exact labels across 5 runs (95% partial; 59% exact). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Evaluates run-to-run reproducibility of Gemini-3 across 5 independent runs, qualifying reliability of sensitivity results. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs are not reliable enough to act as independent second reviewers for risk of bias/CLM C-C1b - LLMs are not reliable enough to act as independent second reviewers for risk of bias.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d55-ce38-706c-9aba-f9856a78c98f |
| `draftID` | E-F19 |
| `title` | Gemini-3 also varied across repeated assessments |
| `summary` | Gemini-3 also varied across repeated assessments. Secondary result: Across five runs, Gemini-3 matched its own NavGuide labels exactly in 59% of cases and matched its own risk direction in 95% (Table 4, p. 6). |
| `source` | [[sysrev/dgraph/source/adamLargeLanguageModel2026/Adam et al. 2026]] |
| `citekey` | adamLargeLanguageModel2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/adamLargeLanguageModel2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 6 |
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
