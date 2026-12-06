---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Across repeat PRISMA runs on 112 pediatric surgery systematic reviews, GPT 3.5, GPT-4, and Claude 2 agreed about as well as humans, but Claude 3 Opus and Mixtral-8x22B agreed less (Cohen's kappa: 0.90, 0.80, 0.83, 0.68, 0.46 vs. 0.84)."
evd_tier: secondary
evd_tier_reason: "Quantifies repeat-run consistency (intrarater reliability) of the five LLMs on PRISMA relative to human inter-rater reliability."
answers_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]"
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]"
  - "[[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items|EVD E-F8 · Human and model agreement filtered reporting items]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f74-7eb2-9192-c466c2aef53e
draftID: E-F13
title: "Repeatability varied across models on reporting"
summary: "Repeatability varied across models on reporting. For PRISMA reporting, repeat-run kappa was 0.90 for GPT-3.5 and 0.46 for Mixtral-8x22B, versus 0.84 between humans (Table 2, p. 5). Claude-2 and GPT-4 were closer to human agreement than Claude-3-Opus was on PRISMA reporting (Section 3.2, p. 8)."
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
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "8"
check_detail_check: "minor (partly, supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "numbers not on the extraction card: 3.5"
check_review_status: "questions linked through its parent evidence"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

## Evidence

Across repeat PRISMA runs on 112 pediatric surgery systematic reviews, GPT 3.5, GPT-4, and Claude 2 agreed about as well as humans, but Claude 3 Opus and Mixtral-8x22B agreed less (Cohen's kappa: 0.90, 0.80, 0.83, 0.68, 0.46 vs. 0.84).

> "For PRISMA, intrarater reliability of LLMs was similar to human inter-rater-reliability for Claude-2, GPT-4, and GPT-3.5 but worse for Claude-3-Opus and Mixtral-8x22B."<span class="cite" data-cite="Woelfle et al., 2024, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Woelfle et al., 2024, p. 8, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F13-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 5
> **Caption:** Table 2 of Woelfle et al. 2024, the table that the numbers come from.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-src-table2-p5.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using duplicate API runs.
>
> **Outcome measured:** LLM intrarater reliability measured by agreement fraction and Cohen's kappa.
>
> **Tools or models:** Duplicate LLM runs at temperature 0 for Claude-3-Opus, Claude-2, GPT-4, GPT-3.5, and Mixtral-8x22B.

### How?

> **Comparison:** Human inter-rater reliability between Human Rater 1 and Human Rater 2.

### When?

> **Timeframe:** LLM queries performed August 2023 to April 2024.

### Who?

> **Population:** 112 systematic reviews in pediatric surgery (28 publications [25%] for GPT-4).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| PRISMA human inter-rater agreement | 91 | % | 5 |
| PRISMA human inter-rater kappa | 0.84 | kappa | 5 |
| GPT-3.5 PRISMA intrarater agreement | 94 | % | 5 |
| GPT-3.5 PRISMA intrarater kappa | 0.90 | kappa | 5 |
| GPT-4 PRISMA intrarater agreement | 90 | % | 5 |
| GPT-4 PRISMA intrarater kappa | 0.80 | kappa | 5 |
| GPT-4 reliability subsample proportion | 25 | % | 5 |
| Claude-2 PRISMA intrarater agreement | 89 | % | 5 |
| Claude-2 PRISMA intrarater kappa | 0.83 | kappa | 5 |
| Claude-3-Opus PRISMA intrarater agreement | 80 | % | 5 |
| Claude-3-Opus PRISMA intrarater kappa | 0.68 | kappa | 5 |
| Mixtral-8x22B PRISMA intrarater agreement | 67 | % | 5 |
| Mixtral-8x22B PRISMA intrarater kappa | 0.46 | kappa | 5 |
| API temperature setting | 0 | temperature | 5 |

## Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]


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
| `aliases` | EVD - Across repeat PRISMA runs on 112 pediatric surgery systematic reviews, GPT 3.5, GPT-4, and Claude 2 agreed about as well as humans, but Claude 3 Opus and Mixtral-8x22B agreed less (Cohen's kappa: 0.90, 0.80, 0.83, 0.68, 0.46 vs. 0.84). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies repeat-run consistency (intrarater reliability) of the five LLMs on PRISMA relative to human inter-rater reliability. |
| `answers_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]] |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks/EVD E-F1 · Models trailed humans on reporting checks]]; [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings/EVD E-F5 · Stricter model agreement improved reporting ratings]]; [[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items/EVD E-F8 · Human and model agreement filtered reporting items]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f74-7eb2-9192-c466c2aef53e |
| `draftID` | E-F13 |
| `title` | Repeatability varied across models on reporting |
| `summary` | Repeatability varied across models on reporting. For PRISMA reporting, repeat-run kappa was 0.90 for GPT-3.5 and 0.46 for Mixtral-8x22B, versus 0.84 between humans (Table 2, p. 5). Claude-2 and GPT-4 were closer to human agreement than Claude-3-Opus was on PRISMA reporting (Section 3.2, p. 8). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/reporting-guideline-adherence-and-misreporting |
| `page` | 8 |
| `check_detail_check` | minor (partly, supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | numbers not on the extraction card: 3.5 |
| `check_review_status` | questions linked through its parent evidence |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
