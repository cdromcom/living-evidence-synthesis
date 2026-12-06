---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Haiku 4.5 and Opus 5.5 reviewed 3 original clinical trial research reports for inserted major errors and scored higher than historical human reviewers (mean score out of 9: 4.73 and 8.65 vs. 2.40)."
evd_tier: primary
evd_tier_reason: "Directly answers Q1 and Q2 by measuring LLM major-error detection versus human reviewers on the original inserted-error manuscripts."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]"
  - "[[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-c006-7e69-b9f3-fb5b14a4b8ba
draftID: E-F4
title: "Models outscored humans on original major errors"
summary: "Models outscored humans on original major errors. On the 3 original reports, 491 historical human reviews averaged 2.40 out of 9 points, or 27% (Abstract, p. 1; Results, p. 4). Model means ranged from 4.73 for Haiku 4.5 to 8.65 for Opus 5.5 on the same reports (Results, p. 4)."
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
check_decision_model_score: 0.85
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

Haiku 4.5 and Opus 5.5 reviewed 3 original clinical trial research reports for inserted major errors and scored higher than historical human reviewers (mean score out of 9: 4.73 and 8.65 vs. 2.40).

> "mean major-error scores ranged from 4.73 (95% CI 3.75 to 5.62; Haiku 4.5) to 8.65 (8.15 to 9.00; Opus 5.5) out of 9 points, and ten of the 15 models scored between 6 and 8."<span class="cite" data-cite="Brian et al., 2026, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Brian et al., 2026, p. 4, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Detection of 9 major inserted methodological errors.
>
> **Outcome measured:** accuracy: Mean major-error score (lowest model, Haiku 4.5) = 4.73 points out of 9 (PDF page 4); accuracy: Mean major-error score (highest model, Opus 5.5) = 8.65 points out of 9 (PDF page 4); accuracy: Major-error detection score range (models) = 53 to 96 % (PDF page 1); accuracy: Mean major-error score (human reviewers) = 2.40 points out of 9 (PDF page 4).
>
> **Index test (AI system):** 15 proprietary and open-weight LLMs (including Haiku 4.5 to Opus 5.5) reviewing without tools under original reviewer guidance.

### How?

> **Reference test:** 9 inserted major methodological errors scored against fixed answer key, and 491 historical untrained human reviews.

### When?

> **Timeframe:** Original manuscripts public since 2004; study posted Oct 28, 2026.

### Who?

> **Population:** 3 original randomized clinical trial manuscripts from the 2004/2008 inserted-error study (12 reviews per model; 491 human reviews).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of LLMs tested | 15 | models | 4 |
| Lowest mean major-error score (Haiku 4.5) | 4.73 | points out of 9 | 4 |
| 95% CI for Haiku 4.5 major-error score | 3.75 to 5.62 | points out of 9 | 4 |
| Highest mean major-error score (Opus 5.5) | 8.65 | points out of 9 | 4 |
| 95% CI for Opus 5.5 major-error score | 8.15 to 9.00 | points out of 9 | 4 |
| Maximum major-error points | 9 | points | 4 |
| Model major-error detection range (%) | 53 to 96 | % | 1 |
| Models scoring between 6 and 8 | 10 | models | 4 |
| Score range for 10 models | 6 to 8 | points out of 9 | 4 |
| Human reviewer mean major-error score | 2.40 | points out of 9 | 4 |
| Human reviewer major-error detection (%) | 27 | % | 1 |
| Number of human reviews | 491 | reviews | 4 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Report text only|CVT V-V1 - Models saw only the trial reports, so they could not check underlying data, analysis code or undisclosed protocol deviations.]]: The original benchmark measured detection only of errors visible in the reports
- [[sysrev/dgraph/caveats/CVT - A narrow benchmark|CVT V-V3 - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review.]]: The original benchmark does not establish detection performance beyond the tested trial errors
- [[sysrev/dgraph/caveats/CVT - Historical comparison, no independent human validation|CVT V-V4 - Human reviews were historical, with no independent human check of the modified reports or model scores.]]: The original benchmark model scores were not independently checked by human assessors
- [[sysrev/dgraph/caveats/CVT - Agreement does not rule out shared bias|CVT V-V6 - Model judges can agree while sharing biases, such as favoring reviews that resemble their own.]]: Shared scoring preferences could affect detection scores on the original benchmark

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]: The original inserted-error benchmark measured model detection on reports used in the historical experiment
- [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]: Detection on the original benchmark shows what a model check could add to human review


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
| `aliases` | EVD - Haiku 4.5 and Opus 5.5 reviewed 3 original clinical trial research reports for inserted major errors and scored higher than historical human reviewers (mean score out of 9: 4.73 and 8.65 vs. 2.40). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers Q1 and Q2 by measuring LLM major-error detection versus human reviewers on the original inserted-error manuscripts. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss/CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]; [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports/CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-c006-7e69-b9f3-fb5b14a4b8ba |
| `draftID` | E-F4 |
| `title` | Models outscored humans on original major errors |
| `summary` | Models outscored humans on original major errors. On the 3 original reports, 491 historical human reviews averaged 2.40 out of 9 points, or 27% (Abstract, p. 1; Results, p. 4). Model means ranged from 4.73 for Haiku 4.5 to 8.65 for Opus 5.5 on the same reports (Results, p. 4). |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial; task/error-detection |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Error detection |

</details>
