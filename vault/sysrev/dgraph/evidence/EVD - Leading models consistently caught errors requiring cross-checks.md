---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-6.1 Sol reviewed 58 clinical trial research reports, and Opus 5, Opus 5.5, and Fable 5 reviewed 3; all four detected cross-checking errors more consistently than other models (detection: 100% vs. 2-100%)."
evd_tier: primary
evd_tier_reason: "Directly answers Q1 and Q2 by detailing LLM detection accuracy on cross-checking and single-passage methodological error types."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports|CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-c974-7fb0-8398-c00129226d5a
draftID: E-F14
title: "Leading models consistently caught errors requiring cross-checks"
summary: "Leading models consistently caught errors requiring cross-checks. GPT-6.1 Sol, Opus 5, Opus 5.5, and Fable 5 caught all 4 cross-checking errors in every recent review they did (Results, p. 9). Other models scored 2% to 90% on discrepancies between text and tables (Results, p. 9). Historical human reviewers detected that error in 7% of reviews of the original reports (Results, p. 9)."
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
page: "9"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.21
check_writing_rules: "numbers not on the extraction card: -100"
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

GPT-6.1 Sol reviewed 58 clinical trial research reports, and Opus 5, Opus 5.5, and Fable 5 reviewed 3; all four detected cross-checking errors more consistently than other models (detection: 100% vs. 2-100%).

> "On the 2026 trials, Opus 5, Opus 5.5, Fable 5 and GPT-6.1 Sol detected all four cross-checking errors in every review. Among the other models, detection scores ranged from 2 to 100%, with text–table discrepancies least frequently detected (2 to 90%)."<span class="cite" data-cite="Brian et al., 2026, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Brian et al., 2026, p. 9, Results, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-evd-E-F14-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Detection of cross-checking errors (abstract-results, participant counts, text-table, reversed comparisons) and single-passage errors.
>
> **Outcome measured:** accuracy: Cross-checking error detection (top 4 models) = 100 % (PDF page 9); accuracy: Cross-checking error detection (other 11 models) = 2 to 100 % (PDF page 9); accuracy: Text-table discrepancy detection (other 11 models) = 2 to 90 % (PDF page 9); accuracy: Restricted analysis detection (all models) = 95 to 100 % (PDF page 9); accuracy: Loss to follow-up detection (all models) = 53 to 100 % (PDF page 9); accuracy: Unsupported conclusions detection (all models) = 100 % (PDF page 9).
>
> **Index test (AI system):** 15 proprietary and open-weight LLMs (notably Opus 5, Opus 5.5, Fable 5, GPT-6.1 Sol).

### How?

> **Reference test:** Individual inserted cross-checking and single-passage error types, and historical human reviewer detection rates.

### When?

> **Timeframe:** 2026 trials published Feb–Oct 2026; human comparator from 2008 report; study posted Oct 28, 2026.

### Who?

> **Population:** 58 randomized clinical trials published in 2026 (and original 2004 manuscripts for human comparator).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/brianLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of cross-checking error types | 4 | error types | 9 |
| Top 4 models detection on cross-checking errors | 100 | % | 9 |
| Other models detection range on cross-checking errors | 2 to 100 | % | 9 |
| Other models detection on text-table discrepancies | 2 to 90 | % | 9 |
| Model detection on restricted analysis | 95 to 100 | % | 9 |
| Model detection on loss to follow-up | 53 to 100 | % | 9 |
| Model detection on unsupported conclusions | 100 | % | 9 |
| Human detection on restricted analysis | 22 | % | 9 |
| Human detection on loss to follow-up | 41 | % | 9 |
| Human detection on unsupported conclusions | 41 | % | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Report text only|CVT V-V1 - Models saw only the trial reports, so they could not check underlying data, analysis code or undisclosed protocol deviations.]]: The error-type results exclude problems that require access to data or code
- [[sysrev/dgraph/caveats/CVT - A narrow benchmark|CVT V-V3 - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review.]]: The error-type breakdown covers only the predefined categories

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports|CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]: The breakdown by error type shows what models could detect from the report text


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
| `aliases` | EVD - GPT-6.1 Sol reviewed 58 clinical trial research reports, and Opus 5, Opus 5.5, and Fable 5 reviewed 3; all four detected cross-checking errors more consistently than other models (detection: 100% vs. 2-100%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers Q1 and Q2 by detailing LLM detection accuracy on cross-checking and single-passage methodological error types. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports/CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-c974-7fb0-8398-c00129226d5a |
| `draftID` | E-F14 |
| `title` | Leading models consistently caught errors requiring cross-checks |
| `summary` | Leading models consistently caught errors requiring cross-checks. GPT-6.1 Sol, Opus 5, Opus 5.5, and Fable 5 caught all 4 cross-checking errors in every recent review they did (Results, p. 9). Other models scored 2% to 90% on discrepancies between text and tables (Results, p. 9). Historical human reviewers detected that error in 7% of reviews of the original reports (Results, p. 9). |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial; task/error-detection |
| `page` | 9 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.21 |
| `check_writing_rules` | numbers not on the extraction card: -100 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Error detection |

</details>
