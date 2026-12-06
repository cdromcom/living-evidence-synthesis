---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5-mini zero-shot appraised 1,003 environmental health paper-domain pairs with NavGuide and more often rated bias above than below human consensus (32.6% higher; 64.5% same; 2.9% lower)."
evd_tier: secondary
evd_tier_reason: "Quantifies systematic stringency bias explaining the large gap between GPT-5-mini exact-match and partial-match concordance."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient|CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d55-cb5a-73be-98bc-db733e327c1d
draftID: E-F14
title: "GPT-5-mini usually rated mismatches more strictly"
summary: "GPT-5-mini usually rated mismatches more strictly. Secondary result: GPT-5-mini rated NavGuide risk higher than human consensus in 32.6% of cases and lower in 2.9% (Overall Performance, p. 5). A higher rating does not by itself show that the reviewers missed a bias."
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
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.86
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

GPT-5-mini zero-shot appraised 1,003 environmental health paper-domain pairs with NavGuide and more often rated bias above than below human consensus (32.6% higher; 64.5% same; 2.9% lower).

> "In only 2.9% (29/1003) of assessments, GPT-5-mini assigned a less stringent rating; it was more stringent 32.6% (327/1003) of the time and the same 64.5% (647/1003) of the time."<span class="cite" data-cite="Adam et al., 2026, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Adam et al., 2026, p. 5, Results, highlighted on the page.
>
> ![[adamLargeLanguageModel2026-evd-E-F14-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Direction of RoB rating discrepancy (more stringent, equal, or less stringent than human consensus)..
>
> **Outcome measured:** accuracy: More stringent rating rate = 32.6 % (PDF page 5); accuracy: Less stringent rating rate = 2.9 % (PDF page 5); consistency: Same rating rate = 64.5 % (PDF page 5).
>
> **Index test (AI system):** GPT-5-mini (Azure OpenAI version 2025-08-07), zero-shot API, generic prompt, NAS NavGuide guidance, human-extracted passages..

### How?

> **Reference test:** Human consensus RoB ratings adjudicated from two independent experienced reviewers..

### When?

> **Timeframe:** NAS SR searched March 2021 (2022 report); GPT-5-mini version 2025-08-07; exact evaluation dates not reported..

### Who?

> **Population:** 128 open-access observational PFAS studies (1,003 paper-domain pairs across 8 NavGuide domains) from the 2022 NAS systematic review..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/adamLargeLanguageModel2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Less stringent rate | 2.9 | % | 5 |
| Less stringent count | 29 | count | 5 |
| More stringent rate | 32.6 | % | 5 |
| More stringent count | 327 | count | 5 |
| Same rating rate | 64.5 | % | 5 |
| Same rating count | 647 | count | 5 |
| Total assessed pairs | 1003 | count | 5 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient|CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]]: The model rated risk higher than human consensus far more often than it rated it lower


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
| `aliases` | EVD - GPT-5-mini zero-shot appraised 1,003 environmental health paper-domain pairs with NavGuide and more often rated bias above than below human consensus (32.6% higher; 64.5% same; 2.9% lower). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies systematic stringency bias explaining the large gap between GPT-5-mini exact-match and partial-match concordance. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Stricter LLM ratings can flag cases where human reviewers may have been too lenient/CLM C-C2 - Stricter LLM ratings can flag cases where human reviewers may have been too lenient.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d55-cb5a-73be-98bc-db733e327c1d |
| `draftID` | E-F14 |
| `title` | GPT-5-mini usually rated mismatches more strictly |
| `summary` | GPT-5-mini usually rated mismatches more strictly. Secondary result: GPT-5-mini rated NavGuide risk higher than human consensus in 32.6% of cases and lower in 2.9% (Overall Performance, p. 5). A higher rating does not by itself show that the reviewers missed a bias. |
| `source` | [[sysrev/dgraph/source/adamLargeLanguageModel2026/Adam et al. 2026]] |
| `citekey` | adamLargeLanguageModel2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/evd; paper/adamLargeLanguageModel2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.86 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M5-H2 |
| `tripod_llm_pct` | 88pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
