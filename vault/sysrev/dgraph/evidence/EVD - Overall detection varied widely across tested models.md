---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-6.1 Sol and Haiku 4.5 reviewed 58 clinical trial research reports for inserted major and minor errors, and GPT-6.1 Sol detected a larger share (sensitivity: 90.2% vs. 45.8%)."
evd_tier: primary
evd_tier_reason: "Directly answers Q3 by reporting overall sensitivity across all 14 inserted error types on the 2026 trials."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]"
  - "[[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks|CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]"
  - "[[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports|CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]"
  - "[[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-c651-7839-b28a-59f720f3d4cd
draftID: E-F11
title: "Overall detection varied widely across tested models"
summary: "Overall detection varied widely across tested models. Sensitivity, the share of inserted errors detected, was 90.2% for GPT-6.1 Sol and 45.8% for Haiku 4.5 across all 58 recent reports (Results, p. 7). Opus 5.5 reached 92.9% on the smaller set of 3 reports (Results, p. 7). Open-weight models ranged from 55.2% for gpt-oss-120b to 81.0% for Kimi K3 (Results, p. 7)."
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

GPT-6.1 Sol and Haiku 4.5 reviewed 58 clinical trial research reports for inserted major and minor errors, and GPT-6.1 Sol detected a larger share (sensitivity: 90.2% vs. 45.8%).

> "The percentage of inserted errors detected (sensitivity) ranged from 45.8% (41.5 to 50.0) for Haiku 4.5 to 90.2% (87.8 to 92.4) for GPT-6.1 Sol and 92.9% for Opus 5.5, against about 27% for the human reviewers on the original trial manuscripts (Supplementary Methods); the open-weight models reached 55.2% (gpt-oss-120b) to 81.0% (Kimi K3)."<span class="cite" data-cite="Brian et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Brian et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F11-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Sensitivity (proportion of all 14 inserted methodological errors detected).
>
> **Outcome measured:** accuracy: Sensitivity (lowest model, Haiku 4.5) = 45.8 % (PDF page 7); accuracy: Sensitivity (highest 58-trial model, GPT-6.1 Sol) = 90.2 % (PDF page 7); accuracy: Sensitivity (highest 3-trial model, Opus 5.5) = 92.9 % (PDF page 7); accuracy: Sensitivity (open-weight range, gpt-oss-120b to Kimi K3) = 55.2 to 81.0 % (PDF page 7); accuracy: Sensitivity (human reviewers on original manuscripts) = 27 % (PDF page 7).
>
> **Index test (AI system):** 15 proprietary and open-weight LLMs (Haiku 4.5, gpt-oss-120b, Kimi K3, GPT-6.1 Sol, Opus 5, Fable 5, Opus 5.5, etc.).

### How?

> **Reference test:** 14 inserted methodological errors (9 major, 5 minor) and historical human reviewer detection rate (~27%, mean 3.29/14).

### When?

> **Timeframe:** 2026 trials published Feb–Oct 2026; study posted Oct 28, 2026.

### Who?

> **Population:** 840 LLM reviews of 58 error-seeded randomized clinical trials published in 2026 (12 reviews each for Opus 5, Fable 5, Opus 5.5 on 3-trial subset).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total inserted errors | 14 | errors | 7 |
| Haiku 4.5 sensitivity | 45.8 | % | 7 |
| Haiku 4.5 sensitivity 95% CI | 41.5 to 50.0 | % | 7 |
| GPT-6.1 Sol sensitivity | 90.2 | % | 7 |
| GPT-6.1 Sol sensitivity 95% CI | 87.8 to 92.4 | % | 7 |
| Opus 5.5 sensitivity (3-trial subset) | 92.9 | % | 7 |
| Human reviewer approximate sensitivity | 27 | % | 7 |
| gpt-oss-120b sensitivity | 55.2 | % | 7 |
| Kimi K3 sensitivity | 81.0 | % | 7 |
| Total model reviews on 2026 error-seeded trials | 840 | reviews | 7 |
| Model reviews scoring above human mean | 838 | reviews | 19 |
| Human mean total score | 3.29 | points out of 14 | 7 |
| Two Haiku reviews below human mean | 2.75 and 3.0 | points out of 14 | 7 |
| Opus 5.5 reviews scoring >=13/14 | 11 | reviews out of 12 | 7 |
| Fable reviews scoring >=13/14 | 8 | reviews out of 12 | 7 |
| Opus 5 reviews scoring >=13/14 | 6 | reviews out of 12 | 7 |
| Reviews per model on 3-trial subset | 12 | reviews | 7 |
| High-score threshold | 13 | points out of 14 | 7 |

## Caveats

> [!info] Caveats applying to this evidence

#### Limited evaluation scope

- [[sysrev/dgraph/caveats/CVT - Report text only|CVT V-V1 - Models saw only the trial reports, so they could not check underlying data, analysis code or undisclosed protocol deviations.]]: Measured sensitivity applies only to errors that can be identified from the report text

- [[sysrev/dgraph/caveats/CVT - A narrow benchmark|CVT V-V3 - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review.]]: The sensitivity estimates apply to predefined errors in randomized trial reports

#### Scoring validation gaps

- [[sysrev/dgraph/caveats/CVT - Historical comparison, no independent human validation|CVT V-V4 - Human reviews were historical, with no independent human check of the modified reports or model scores.]]: Sensitivity on the recent trials was not measured against newly recruited human reviewers

- [[sysrev/dgraph/caveats/CVT - Agreement does not rule out shared bias|CVT V-V6 - Model judges can agree while sharing biases, such as favoring reviews that resemble their own.]]: Sensitivity estimates depend on model judges that may share scoring biases

#### Test data concerns

- [[sysrev/dgraph/caveats/CVT - Uneven model coverage|CVT V-V5 - The additional trial reports were prepared and checked by language-model agents, and only a subset of models reviewed them, once each.]]: Sensitivity on the additional reports rests on one review per participating model

- [[sysrev/dgraph/caveats/CVT - Prior exposure remains possible|CVT V-V7 - Earlier summaries could expose models to trial findings even when the full reports appeared after their stated training cutoffs.]]: The expanded recent set may still include trials whose findings circulated before publication

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]: The expanded trial set tested model detection on a broader sample of recent reports
- [[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks|CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]: Detection across the expanded recent set makes recall of the original reports less plausible as an explanation
- [[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports|CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]: The expanded benchmark measured sensitivity to predefined errors visible in trial reports
- [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]: Sensitivity on the expanded trial set shows the potential reach of a supplementary check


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
| `aliases` | EVD - GPT-6.1 Sol and Haiku 4.5 reviewed 58 clinical trial research reports for inserted major and minor errors, and GPT-6.1 Sol detected a larger share (sensitivity: 90.2% vs. 45.8%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers Q3 by reporting overall sensitivity across all 14 inserted error types on the 2026 trials. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss/CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]; [[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks/CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]; [[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports/CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]; [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports/CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-c651-7839-b28a-59f720f3d4cd |
| `draftID` | E-F11 |
| `title` | Overall detection varied widely across tested models |
| `summary` | Overall detection varied widely across tested models. Sensitivity, the share of inserted errors detected, was 90.2% for GPT-6.1 Sol and 45.8% for Haiku 4.5 across all 58 recent reports (Results, p. 7). Opus 5.5 reached 92.9% on the smaller set of 3 reports (Results, p. 7). Open-weight models ranged from 55.2% for gpt-oss-120b to 81.0% for Kimi K3 (Results, p. 7). |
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
