---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 2 processed all 112 pediatric surgery reviews and 56 PragMeta trials, but Claude 3 Opus, GPT-4, GPT 3.5, and Mixtral-8x22B had persistent failures (1-3.6% on affected tasks; up to 13% needed repeat prompts for some models)."
evd_tier: secondary
evd_tier_reason: "Documents technical failure rates, reprompting needs, and formatting errors affecting LLM reliability and missingness in primary analyses."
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
nodeID: 01a224db-5f78-7106-a99d-0dff304170aa
draftID: E-F17
title: "Some models could not rate every report"
summary: "Some models could not rate every report. Claude-2 processed all reports, whereas GPT-4 could not process 3 lengthy reports for the combined PRISMA and AMSTAR tasks (Section 3.3, p. 8). Claude-3-Opus, GPT-3.5, and Mixtral-8x22B needed repeat prompts for up to 13% of publications (Section 3.3, p. 8)."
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
check_decision_model_score: 0.22
check_writing_rules: "numbers not on the extraction card: -3.6, 3.5"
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

Claude 2 processed all 112 pediatric surgery reviews and 56 PragMeta trials, but Claude 3 Opus, GPT-4, GPT 3.5, and Mixtral-8x22B had persistent failures (1-3.6% on affected tasks; up to 13% needed repeat prompts for some models).

> "Mixtral-8x22B could persistently not process 1/112 publications (1%) for PRISMA and AMSTAR. Claude-3-Opus, GPT-3.5, and Mixtral-8x22B had to be reprompted several times for up to 13% of publications until success."<span class="cite" data-cite="Woelfle et al., 2024, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Woelfle et al., 2024, p. 8, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F17-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study (failure and error analysis).
>
> **Outcome measured:** Rate of persistently unprocessable publications, reprompting frequency, and qualitative frequency of formatting issues.
>
> **Tools or models:** API queries to Claude-3-Opus, Claude-2, GPT-4, GPT-3.5, and Mixtral-8x22B.

### How?

> **Comparison:** Comparison across the five LLMs.

### When?

> **Timeframe:** August 2023 to April 2024.

### Who?

> **Population:** 112 systematic reviews (PRISMA and AMSTAR) and 56 RCTs (PRECIS-2).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Claude-3-Opus failed publications (PRISMA/AMSTAR) | 3 | publications | 8 |
| PRISMA/AMSTAR total publications | 112 | publications | 8 |
| Claude-3-Opus failure rate (PRISMA/AMSTAR) | 2.7 | % | 8 |
| GPT-4 failed publications (PRISMA/AMSTAR) | 3 | publications | 8 |
| GPT-4 failure rate (PRISMA/AMSTAR) | 2.7 | % | 8 |
| GPT-3.5 failed publications (PRISMA) | 3 | publications | 8 |
| GPT-3.5 failure rate (PRISMA) | 2.7 | % | 8 |
| GPT-3.5 failed publications (PRECIS-2) | 2 | publications | 8 |
| PRECIS-2 total publications | 56 | publications | 8 |
| GPT-3.5 failure rate (PRECIS-2) | 3.6 | % | 8 |
| Mixtral-8x22B failed publications (PRISMA/AMSTAR) | 1 | publication | 8 |
| Mixtral-8x22B failure rate (PRISMA/AMSTAR) | 1 | % | 8 |
| Maximum reprompting rate | 13 | % | 8 |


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
| `aliases` | EVD - Claude 2 processed all 112 pediatric surgery reviews and 56 PragMeta trials, but Claude 3 Opus, GPT-4, GPT 3.5, and Mixtral-8x22B had persistent failures (1-3.6% on affected tasks; up to 13% needed repeat prompts for some models). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Documents technical failure rates, reprompting needs, and formatting errors affecting LLM reliability and missingness in primary analyses. |
| `answers_QUE` |  |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks/EVD E-F1 · Models trailed humans on reporting checks]]; [[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods/EVD E-F2 · Models trailed humans on review methods]]; [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism/EVD E-F3 · Models struggled most with trial pragmatism]]; [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings/EVD E-F5 · Stricter model agreement improved reporting ratings]]; [[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back/EVD E-F6 · Stricter agreement sent most methods items back]]; [[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use/EVD E-F7 · Unanimity left few pragmatism ratings to use]]; [[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items/EVD E-F8 · Human and model agreement filtered reporting items]]; [[sysrev/dgraph/evidence/EVD - Two methods pairings illustrate the trade-off/EVD E-F9 · Two methods pairings illustrate the trade-off]]; [[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review/EVD E-F10 · Most trial pragmatism ratings still needed review]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f78-7106-a99d-0dff304170aa |
| `draftID` | E-F17 |
| `title` | Some models could not rate every report |
| `summary` | Some models could not rate every report. Claude-2 processed all reports, whereas GPT-4 could not process 3 lengthy reports for the combined PRISMA and AMSTAR tasks (Section 3.3, p. 8). Claude-3-Opus, GPT-3.5, and Mixtral-8x22B needed repeat prompts for up to 13% of publications (Section 3.3, p. 8). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.22 |
| `check_writing_rules` | numbers not on the extraction card: -3.6, 3.5 |
| `check_review_status` | needs JP review |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
