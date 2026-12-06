---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Haiku 4.5 and Fable 5 reviewed 3 original clinical trial research reports for inserted minor errors and scored higher than historical human reviewers (mean score out of 5: 1.40 and 4.17 vs. 0.89)."
evd_tier: primary
evd_tier_reason: "Directly answers Q1 and Q2 by comparing LLM minor-error and total-error detection with human reviewers on the original manuscripts."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-c32d-7a97-ba97-c244cfe50425
draftID: E-F5
title: "Models also outscored humans on minor errors"
summary: "Models also outscored humans on minor errors. Model means ranged from 1.40 for Haiku 4.5 to 4.17 for Fable 5 out of 5 points, compared with 0.89 for humans (Results, p. 4). All 180 model reviews scored above the historical human mean of 3.29 out of 14 points (Results, p. 4)."
source: "[[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]"
citekey: brianLargeLanguageModels2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/evd"
  - "paper/brianLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/addressed"
  - "integrity/spin/partial"
  - "task/error-detection"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/3"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "4"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.88
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M9-H1
tripod_llm_pct: 77pct
taskType: "Error detection"
---

## Source

[[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]

## Evidence

Haiku 4.5 and Fable 5 reviewed 3 original clinical trial research reports for inserted minor errors and scored higher than historical human reviewers (mean score out of 5: 1.40 and 4.17 vs. 0.89).

> "Minor-error scores ranged from 1.40 (Haiku 4.5) to 4.17 (Fable 5) out of 5 points, against 0.89."<span class="cite" data-cite="Brian et al., 2026, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Brian et al., 2026, p. 4, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F5-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Detection of minor and total inserted methodological errors.
>
> **Outcome measured:** accuracy: Mean minor-error score (lowest model, Haiku 4.5) = 1.40 points out of 5 (PDF page 4); accuracy: Mean minor-error score (highest model, Fable 5) = 4.17 points out of 5 (PDF page 4); accuracy: Mean minor-error score (human reviewers) = 0.89 points out of 5 (PDF page 4); accuracy: Proportion of model reviews above human total mean = 180/180 proportion (PDF page 4).
>
> **Index test (AI system):** 15 proprietary and open-weight LLMs (Haiku 4.5 to Fable 5).

### How?

> **Reference test:** 5 inserted minor errors and 14 total inserted errors, and historical human reviewer mean.

### When?

> **Timeframe:** Original manuscripts public since 2004; study posted Oct 28, 2026.

### Who?

> **Population:** 3 original randomized clinical trial manuscripts (180 total model reviews; 491 human reviews).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Lowest mean minor-error score (Haiku 4.5) | 1.40 | points out of 5 | 4 |
| Highest mean minor-error score (Fable 5) | 4.17 | points out of 5 | 4 |
| Maximum minor-error points | 5 | points | 4 |
| Human mean minor-error score | 0.89 | points out of 5 | 4 |
| Total model reviews on original manuscripts | 180 | reviews | 4 |
| Human mean total score | 3.29 | points out of 14 | 4 |
| Maximum total points | 14 | points | 4 |
| Lowest individual model review score (Haiku) | 3.5 | points out of 14 | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - A narrow benchmark|CVT V-V3 - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review.]]: The human comparison covers a narrow detection task, not overall peer review quality
- [[sysrev/dgraph/caveats/CVT - Historical comparison, no independent human validation|CVT V-V4 - Human reviews were historical, with no independent human check of the modified reports or model scores.]]: The study used historical human reviews rather than recruiting a new comparison group

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]: The historical comparison tested model detection against what human reviewers found


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/89aad2a73875.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/36434d310602.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/4558130b66de.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/a6d35b3c050d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/f20aed302aa8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/65531ae9f82e.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/b5cc96ef1b0f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/1d3bf15761f8.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/5665d6d0f4d5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/93e6265632c4.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/9032515e9cfb.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/a9d83bb14b91.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/9f851189992f.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/30f17f329238.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/093e44675bbf.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1a-e3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Haiku 4.5 and Fable 5 reviewed 3 original clinical trial research reports for inserted minor errors and scored higher than historical human reviewers (mean score out of 5: 1.40 and 4.17 vs. 0.89). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers Q1 and Q2 by comparing LLM minor-error and total-error detection with human reviewers on the original manuscripts. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss/CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-c32d-7a97-ba97-c244cfe50425 |
| `draftID` | E-F5 |
| `title` | Models also outscored humans on minor errors |
| `summary` | Models also outscored humans on minor errors. Model means ranged from 1.40 for Haiku 4.5 to 4.17 for Fable 5 out of 5 points, compared with 0.89 for humans (Results, p. 4). All 180 model reviews scored above the historical human mean of 3.29 out of 14 points (Results, p. 4). |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial; task/error-detection |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Error detection |

</details>
