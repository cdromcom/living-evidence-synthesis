---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - On repeat PRECIS-2 runs for 56 PragMeta trials, GPT 3.5, Claude 2, Claude 3 Opus, and GPT-4 agreed more than humans, and Mixtral-8x22B agreed about as much (weighted Cohen's kappa: 0.62, 0.71, 0.65, 0.68, 0.40 vs. 0.29)."
evd_tier: secondary
evd_tier_reason: "Quantifies repeat-run consistency (intrarater reliability) of the five LLMs on PRECIS-2 relative to human inter-rater reliability."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism|EVD E-F3 · Models struggled most with trial pragmatism]]"
  - "[[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use|EVD E-F7 · Unanimity left few pragmatism ratings to use]]"
  - "[[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review|EVD E-F10 · Most trial pragmatism ratings still needed review]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f75-7e52-9bbe-ab99c72c3ce8
draftID: E-F15
title: "Repeatable pragmatism ratings could still miss consensus"
summary: "Repeatable pragmatism ratings could still miss consensus. On PRECIS-2 trial pragmatism, GPT-3.5 had a repeat-run weighted kappa of 0.62, versus 0.29 between humans (Table 2, p. 5). Yet its weighted kappa against PRECIS-2 consensus was 0.04, versus 0.57 for the first human rater (Table 2, p. 5)."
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
check_detail_check: "minor (partly, supported, supported; by another model)"
check_decision_model_score: 0.79
check_writing_rules: "numbers not on the extraction card: 3.5"
check_review_status: "questions linked through its parent evidence"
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

On repeat PRECIS-2 runs for 56 PragMeta trials, GPT 3.5, Claude 2, Claude 3 Opus, and GPT-4 agreed more than humans, and Mixtral-8x22B agreed about as much (weighted Cohen's kappa: 0.62, 0.71, 0.65, 0.68, 0.40 vs. 0.29).

> "For PRECIS-2, it was better than humans for Claude-3-Opus, Claude-2, GPT-4, and GPT-3.5, and similar for Mixtral-8x22B (Table 2)."<span class="cite" data-cite="Woelfle et al., 2024, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Woelfle et al., 2024, p. 8, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F15-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using duplicate API runs.
>
> **Outcome measured:** LLM intrarater reliability measured by agreement fraction and weighted Cohen's kappa.
>
> **Tools or models:** Duplicate LLM runs at temperature 0 for Claude-3-Opus, Claude-2, GPT-4, GPT-3.5, and Mixtral-8x22B.

### How?

> **Comparison:** Human inter-rater reliability between Human Rater 1 and Human Rater 2.

### When?

> **Timeframe:** LLM queries performed August 2023 to April 2024.

### Who?

> **Population:** 56 randomized controlled trials from PragMeta (14 publications [25%] for GPT-4).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| PRECIS-2 human inter-rater agreement | 57 | % | 5 |
| PRECIS-2 human inter-rater weighted kappa | 0.29 | kappa | 5 |
| GPT-3.5 PRECIS-2 intrarater agreement | 78 | % | 5 |
| GPT-3.5 PRECIS-2 intrarater weighted kappa | 0.62 | kappa | 5 |
| Claude-2 PRECIS-2 intrarater agreement | 76 | % | 5 |
| Claude-2 PRECIS-2 intrarater weighted kappa | 0.71 | kappa | 5 |
| Claude-3-Opus PRECIS-2 intrarater agreement | 72 | % | 5 |
| Claude-3-Opus PRECIS-2 intrarater weighted kappa | 0.65 | kappa | 5 |
| GPT-4 PRECIS-2 intrarater agreement | 63 | % | 5 |
| GPT-4 PRECIS-2 intrarater weighted kappa | 0.68 | kappa | 5 |
| GPT-4 reliability subsample proportion | 25 | % | 5 |
| Mixtral-8x22B PRECIS-2 intrarater agreement | 61 | % | 5 |
| Mixtral-8x22B PRECIS-2 intrarater weighted kappa | 0.40 | kappa | 5 |

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]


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
| `aliases` | EVD - On repeat PRECIS-2 runs for 56 PragMeta trials, GPT 3.5, Claude 2, Claude 3 Opus, and GPT-4 agreed more than humans, and Mixtral-8x22B agreed about as much (weighted Cohen's kappa: 0.62, 0.71, 0.65, 0.68, 0.40 vs. 0.29). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies repeat-run consistency (intrarater reliability) of the five LLMs on PRECIS-2 relative to human inter-rater reliability. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care/QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism/EVD E-F3 · Models struggled most with trial pragmatism]]; [[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use/EVD E-F7 · Unanimity left few pragmatism ratings to use]]; [[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review/EVD E-F10 · Most trial pragmatism ratings still needed review]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f75-7e52-9bbe-ab99c72c3ce8 |
| `draftID` | E-F15 |
| `title` | Repeatable pragmatism ratings could still miss consensus |
| `summary` | Repeatable pragmatism ratings could still miss consensus. On PRECIS-2 trial pragmatism, GPT-3.5 had a repeat-run weighted kappa of 0.62, versus 0.29 between humans (Table 2, p. 5). Yet its weighted kappa against PRECIS-2 consensus was 0.04, versus 0.57 for the first human rater (Table 2, p. 5). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | minor (partly, supported, supported; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | numbers not on the extraction card: 3.5 |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
