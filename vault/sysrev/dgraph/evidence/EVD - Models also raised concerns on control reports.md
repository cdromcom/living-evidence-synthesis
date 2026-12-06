---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-6.1 Sol and Sonnet 5 checked 58 unmodified clinical trial research reports for the benchmark's error types, and GPT-6.1 Sol had lower specificity than Sonnet 5 (specificity: 74.8% vs. 86.2%; overall: 82.4%)."
evd_tier: primary
evd_tier_reason: "Directly answers Q3 by measuring model specificity on unmodified 2026 control manuscripts."
supports_CLM:
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-cc9c-7f25-87dc-ecec501a34e7
draftID: E-F16
title: "Models also raised concerns on control reports"
summary: "Models also raised concerns on control reports. Specificity, the share of benchmark error types left unflagged on controls, was 82.4% overall across 704 reviews (Results, p. 10). Across all 58 reports, specificity was 74.8% for GPT-6.1 Sol versus 86.2% for Sonnet 5 (Results, p. 10). The historical study had no controls, so it could not provide a human specificity estimate."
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
page: "10"
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.72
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

GPT-6.1 Sol and Sonnet 5 checked 58 unmodified clinical trial research reports for the benchmark's error types, and GPT-6.1 Sol had lower specificity than Sonnet 5 (specificity: 74.8% vs. 86.2%; overall: 82.4%).

> "Across the 58 trials, specificity ranged from 74.8% (95% CI 70.9 to 78.3) for GPT-6.1 Sol to 86.2% (83.2 to 89.0) for Sonnet 5, and it was 71.4 to 78.6% for Opus 5.5, Fable 5 and Opus 5 on the subset of three trials (Fig. 2d, Supplementary Table 2)."<span class="cite" data-cite="Brian et al., 2026, p. 10, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 10
> **Caption:** The quote from Brian et al., 2026, p. 10, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F16-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Specificity (proportion of 14 error types not flagged on unmodified manuscripts).
>
> **Outcome measured:** accuracy: Overall specificity = 82.4 % (PDF page 10); accuracy: Specificity (lowest across 58 trials, GPT-6.1 Sol) = 74.8 % (PDF page 10); accuracy: Specificity (highest across 58 trials, Sonnet 5) = 86.2 % (PDF page 10); accuracy: Specificity (Opus 5.5, Fable 5, Opus 5 on 3 trials) = 71.4 to 78.6 % (PDF page 10); accuracy: Flagged error types on control reports (range across models) = 14 to 29 % (PDF page 1).
>
> **Index test (AI system):** 15 proprietary and open-weight LLMs reviewing unmodified control manuscripts once per trial.

### How?

> **Reference test:** Absence of the 14 inserted error types in unmodified control manuscripts.

### When?

> **Timeframe:** 2026 trials published Feb–Oct 2026; study posted Oct 28, 2026.

### Who?

> **Population:** 704 LLM reviews of 58 unmodified (de-identified control) randomized clinical trials published in 2026.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Control manuscript reviews scored | 704 | reviews | 10 |
| Overall specificity on control manuscripts | 82.4 | % | 10 |
| Items flagged on control manuscripts | 1,737 | items | 10 |
| Total items evaluated on control manuscripts | 9,856 | items | 10 |
| Flagged error types on control reports (range) | 14 to 29 | % | 1 |
| Number of 2026 trials | 58 | trials | 10 |
| GPT-6.1 Sol specificity | 74.8 | % | 10 |
| GPT-6.1 Sol specificity 95% CI | 70.9 to 78.3 | % | 10 |
| Sonnet 5 specificity | 86.2 | % | 10 |
| Sonnet 5 specificity 95% CI | 83.2 to 89.0 | % | 10 |
| Specificity for Opus 5.5, Fable 5, Opus 5 (3 trials) | 71.4 to 78.6 | % | 10 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Control flags are not necessarily false alarms|CVT V-V2 - Flags on unmodified reports could identify real limitations, so treating all flags as false positives can understate specificity.]]: The specificity estimate can count genuine limitations as false alarms
- [[sysrev/dgraph/caveats/CVT - Historical comparison, no independent human validation|CVT V-V4 - Human reviews were historical, with no independent human check of the modified reports or model scores.]]: Human assessors did not independently check the scoring behind specificity
- [[sysrev/dgraph/caveats/CVT - Uneven model coverage|CVT V-V5 - The additional trial reports were prepared and checked by language-model agents, and only a subset of models reviewed them, once each.]]: Specificity comparisons span different numbers of reports for models with and without full coverage

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]: Flags on unmodified reports show why model comments may still need human judgment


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
| `aliases` | EVD - GPT-6.1 Sol and Sonnet 5 checked 58 unmodified clinical trial research reports for the benchmark's error types, and GPT-6.1 Sol had lower specificity than Sonnet 5 (specificity: 74.8% vs. 86.2%; overall: 82.4%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers Q3 by measuring model specificity on unmodified 2026 control manuscripts. |
| `supports_CLM` |  |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports/CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-cc9c-7f25-87dc-ecec501a34e7 |
| `draftID` | E-F16 |
| `title` | Models also raised concerns on control reports |
| `summary` | Models also raised concerns on control reports. Specificity, the share of benchmark error types left unflagged on controls, was 82.4% overall across 704 reviews (Results, p. 10). Across all 58 reports, specificity was 74.8% for GPT-6.1 Sol versus 86.2% for Sonnet 5 (Results, p. 10). The historical study had no controls, so it could not provide a human specificity estimate. |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial; task/error-detection |
| `page` | 10 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.72 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Error detection |

</details>
