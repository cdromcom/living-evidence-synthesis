---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Haiku 4.5 and GPT-6.1 Sol reviewed 58 clinical trial research reports for inserted major errors and outscored historical human reviewers on different reports (mean score out of 9: 5.19 and 8.50 vs. 2.40)."
evd_tier: primary
evd_tier_reason: "Directly answers Q1, Q2, and Q3 by measuring major-error detection on 58 newly published 2026 clinical trials."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]"
  - "[[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks|CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]"
  - "[[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports|CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]"
  - "[[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-c339-70c8-9965-6b46d2dede2e
draftID: E-F10
title: "Major-error scores stayed high on recent reports"
summary: "Major-error scores stayed high on recent reports. Across the 58 recent reports, mean scores ranged from 5.19 for Haiku 4.5 to 8.50 for GPT-6.1 Sol out of 9 (Results, p. 7). The historical human mean was 2.40 on different reports with the same error types (Results, p. 7). On just 3 recent reports, Opus 5, Fable 5, and Opus 5.5 scored from 8.69 to 8.92 out of 9 (Results, p. 7)."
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
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.76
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

Haiku 4.5 and GPT-6.1 Sol reviewed 58 clinical trial research reports for inserted major errors and outscored historical human reviewers on different reports (mean score out of 9: 5.19 and 8.50 vs. 2.40).

> "Across the 58 trials, mean major-error scores ranged from 5.19 (95% CI 4.93 to 5.45; Haiku 4.5) to 8.50 (8.38 to 8.61; GPT-6.1 Sol) out of 9 points, and Opus 5, Fable 5 and Opus 5.5 scored 8.69 to 8.92 on the subset of three trials, against 2.40 for the human reviewers in the original inserted-error study on different manuscripts with the same error types (Fig. 2a, Supplementary Table 2)."<span class="cite" data-cite="Brian et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Brian et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F10-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Detection of 9 major inserted methodological errors.
>
> **Outcome measured:** accuracy: Mean major-error score (lowest across 58 trials, Haiku 4.5) = 5.19 points out of 9 (PDF page 7); accuracy: Mean major-error score (highest across 58 trials, GPT-6.1 Sol) = 8.50 points out of 9 (PDF page 7); accuracy: Mean major-error score (Opus 5, Fable 5, Opus 5.5 on 3 trials) = 8.69 to 8.92 points out of 9 (PDF page 7); accuracy: Major-error detection score range (all models) = 58 to 99 % (PDF page 1); accuracy: Major-error detection score range (open-weight models) = 66 to 89 % (PDF page 1).
>
> **Index test (AI system):** 15 proprietary and open-weight LLMs reviewing error-seeded 2026 clinical trial manuscripts without tools.

### How?

> **Reference test:** 9 inserted major methodological errors scored against fixed answer key, and historical human reviewer mean (2.40).

### When?

> **Timeframe:** 2026 trials published Feb–Oct 2026 (55 trials Jul–Oct 2026 after reported cutoffs); study posted Oct 28, 2026.

### Who?

> **Population:** 58 randomized clinical trials published in 2026 (12 models on all 58; Opus 5, Fable 5, Opus 5.5 on subset of 3 trials).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total 2026 randomized trials | 58 | trials | 7 |
| Subset of 2026 trials for Opus 5, Fable 5, Opus 5.5 | 3 | trials | 7 |
| Lowest mean major-error score across 58 trials (Haiku 4.5) | 5.19 | points out of 9 | 7 |
| 95% CI for Haiku 4.5 major-error score | 4.93 to 5.45 | points out of 9 | 7 |
| Highest mean major-error score across 58 trials (GPT-6.1 Sol) | 8.50 | points out of 9 | 7 |
| 95% CI for GPT-6.1 Sol major-error score | 8.38 to 8.61 | points out of 9 | 7 |
| Maximum major-error points | 9 | points | 7 |
| Opus 5, Fable 5, Opus 5.5 major-error score range (3 trials) | 8.69 to 8.92 | points out of 9 | 7 |
| Major-error detection range on 2026 trials (all models) | 58 to 99 | % | 1 |
| Major-error detection range on 2026 trials (open-weight models) | 66 to 89 | % | 1 |
| Human reviewer mean major-error score (original manuscripts) | 2.40 | points out of 9 | 7 |

## Caveats

> [!info] Caveats applying to this evidence

#### Task scope limits

- [[sysrev/dgraph/caveats/CVT - Report text only|CVT V-V1 - Models saw only the trial reports, so they could not check underlying data, analysis code or undisclosed protocol deviations.]]: Performance on the recent subset does not establish that models can audit data or code

- [[sysrev/dgraph/caveats/CVT - A narrow benchmark|CVT V-V3 - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review.]]: The recent subset does not show whether detection carries over to other study designs

#### Scoring validity

- [[sysrev/dgraph/caveats/CVT - Historical comparison, no independent human validation|CVT V-V4 - Human reviews were historical, with no independent human check of the modified reports or model scores.]]: No human reviewers independently assessed the recent modified reports or model scores

- [[sysrev/dgraph/caveats/CVT - Agreement does not rule out shared bias|CVT V-V6 - Model judges can agree while sharing biases, such as favoring reviews that resemble their own.]]: Shared scoring preferences could affect which detections received credit on the recent subset

#### Data and contamination

- [[sysrev/dgraph/caveats/CVT - Uneven model coverage|CVT V-V5 - The additional trial reports were prepared and checked by language-model agents, and only a subset of models reviewed them, once each.]]: The additional reports do not independently replicate the subset results for models that reviewed only the subset

- [[sysrev/dgraph/caveats/CVT - Prior exposure remains possible|CVT V-V7 - Earlier summaries could expose models to trial findings even when the full reports appeared after their stated training cutoffs.]]: Recent publication dates do not guarantee that models had no prior knowledge of the trials

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]: The recent trial subset shows that models also detected inserted errors outside the historical benchmark
- [[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks|CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]: Detection on newly published trials shows that performance was not confined to the original reports
- [[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports|CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]: The recent subset measured how many of the inserted errors the leading models could find
- [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]: Detection on the recent trial subset shows that a model check can find errors in newer reports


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
| `aliases` | EVD - Haiku 4.5 and GPT-6.1 Sol reviewed 58 clinical trial research reports for inserted major errors and outscored historical human reviewers on different reports (mean score out of 9: 5.19 and 8.50 vs. 2.40). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers Q1, Q2, and Q3 by measuring major-error detection on 58 newly published 2026 clinical trials. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss/CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]; [[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks/CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]; [[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports/CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]; [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports/CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-c339-70c8-9965-6b46d2dede2e |
| `draftID` | E-F10 |
| `title` | Major-error scores stayed high on recent reports |
| `summary` | Major-error scores stayed high on recent reports. Across the 58 recent reports, mean scores ranged from 5.19 for Haiku 4.5 to 8.50 for GPT-6.1 Sol out of 9 (Results, p. 7). The historical human mean was 2.40 on different reports with the same error types (Results, p. 7). On just 3 recent reports, Opus 5, Fable 5, and Opus 5.5 scored from 8.69 to 8.92 out of 9 (Results, p. 7). |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial; task/error-detection |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.76 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Error detection |

</details>
