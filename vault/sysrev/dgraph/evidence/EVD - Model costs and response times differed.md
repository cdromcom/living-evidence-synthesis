---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 cost more than Mixtral-8x22B and took longer than GPT 3.5 to appraise 112 pediatric surgery systematic reviews and 56 PragMeta trials (median API cost: $1.15 vs. $0.012 per report; response time: 2 minutes vs. about 10 seconds)."
evd_tier: secondary
evd_tier_reason: "Quantifies API costs and response times across the five LLMs to contextualize practical efficiency."
answers_QUE:
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]"
  - "[[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods|EVD E-F2 · Models trailed humans on review methods]]"
  - "[[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism|EVD E-F3 · Models struggled most with trial pragmatism]]"
  - "[[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back|EVD E-F6 · Stricter agreement sent most methods items back]]"
  - "[[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use|EVD E-F7 · Unanimity left few pragmatism ratings to use]]"
  - "[[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items|EVD E-F8 · Human and model agreement filtered reporting items]]"
  - "[[sysrev/dgraph/evidence/EVD - Two methods pairings illustrate the trade-off|EVD E-F9 · Two methods pairings illustrate the trade-off]]"
  - "[[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review|EVD E-F10 · Most trial pragmatism ratings still needed review]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f76-79d5-9aa7-8ddfe857e9fb
draftID: E-F16
title: "Model costs and response times differed"
summary: "Model costs and response times differed. Median API cost per report was $1.15 for GPT-4 versus $0.012 for Mixtral-8x22B (Table 1, p. 3). GPT-4 took about 2 minutes per report, versus about 10 seconds for GPT-3.5 (Table 1, p. 3)."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/prompt-engineering/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "8"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.89
check_writing_rules: "numbers not on the extraction card: 3.5"
check_review_status: "needs JP review"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

## Evidence

GPT-4 cost more than Mixtral-8x22B and took longer than GPT 3.5 to appraise 112 pediatric surgery systematic reviews and 56 PragMeta trials (median API cost: $1.15 vs. $0.012 per report; response time: 2 minutes vs. about 10 seconds).

> "Mixtral-8x22B was the most affordable model with a median of $1.20 per 100 papers and GPT-4 the most expensive one with a median of $115.00."<span class="cite" data-cite="Woelfle et al., 2024, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Woelfle et al., 2024, p. 8, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F16-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 3
> **Caption:** Table 1 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table1-p3.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study quantifying resource usage.
>
> **Outcome measured:** Median API cost (USD) and response time per publication.
>
> **Tools or models:** API queries to Claude-3-Opus, Claude-2, GPT-4, GPT-3.5, and Mixtral-8x22B.

### How?

> **Comparison:** Comparison across the five LLMs.

### When?

> **Timeframe:** August 2023 to April 2024.

### Who?

> **Population:** 112 systematic reviews in pediatric surgery and 56 RCTs from PragMeta.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Mixtral-8x22B median cost per publication | 0.012 | USD | 3 |
| Mixtral-8x22B median cost per 100 papers | 1.20 | USD | 8 |
| Cost scaling denominator | 100 | papers | 8 |
| GPT-3.5 median cost per publication | 0.06 | USD | 3 |
| Claude-2 median cost per publication | 0.19 | USD | 3 |
| Claude-3-Opus median cost per publication | 0.40 | USD | 3 |
| GPT-4 median cost per publication | 1.15 | USD | 3 |
| GPT-4 median cost per 100 papers | 115.00 | USD | 8 |
| GPT-3.5 response time | 10 | seconds | 3 |
| Claude-2 response time | 1 | minute | 3 |
| Claude-3-Opus and Mixtral-8x22B response time | 1-2 | minutes | 3 |
| GPT-4 response time | 2 | minutes | 3 |


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-4 cost more than Mixtral-8x22B and took longer than GPT 3.5 to appraise 112 pediatric surgery systematic reviews and 56 PragMeta trials (median API cost: $1.15 vs. $0.012 per report; response time: 2 minutes vs. about 10 seconds). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies API costs and response times across the five LLMs to contextualize practical efficiency. |
| `answers_QUE` |  |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks/EVD E-F1 · Models trailed humans on reporting checks]]; [[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods/EVD E-F2 · Models trailed humans on review methods]]; [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism/EVD E-F3 · Models struggled most with trial pragmatism]]; [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings/EVD E-F5 · Stricter model agreement improved reporting ratings]]; [[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back/EVD E-F6 · Stricter agreement sent most methods items back]]; [[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use/EVD E-F7 · Unanimity left few pragmatism ratings to use]]; [[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items/EVD E-F8 · Human and model agreement filtered reporting items]]; [[sysrev/dgraph/evidence/EVD - Two methods pairings illustrate the trade-off/EVD E-F9 · Two methods pairings illustrate the trade-off]]; [[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review/EVD E-F10 · Most trial pragmatism ratings still needed review]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f76-79d5-9aa7-8ddfe857e9fb |
| `draftID` | E-F16 |
| `title` | Model costs and response times differed |
| `summary` | Model costs and response times differed. Median API cost per report was $1.15 for GPT-4 versus $0.012 for Mixtral-8x22B (Table 1, p. 3). GPT-4 took about 2 minutes per report, versus about 10 seconds for GPT-3.5 (Table 1, p. 3). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | numbers not on the extraction card: 3.5 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
