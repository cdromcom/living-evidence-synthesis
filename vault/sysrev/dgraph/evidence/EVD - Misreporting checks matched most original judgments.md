---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - gpt-5.1-2025-11-13 in bespoke RegCheck checked 999 correctly classified clinical trial outcomes for misreporting against original COMPare judgments (accuracy: 85.6%; sensitivity: 90.6%; specificity: 79.9%; 94 false positives; 50 false negatives)."
evd_tier: primary
evd_tier_reason: "Directly answers the registered primary outcome for RQ3 on misreporting detection against COMPare."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers|CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-1ac8-7fc6-bda2-ecb3583e3189
draftID: E-F9
title: "Misreporting checks matched most original judgments"
summary: "Misreporting checks matched most original judgments. Primary finding. RegCheck agreed with original COMPare reporting judgments on 85.6% of correctly identified and classified outcomes (855 of 999; 95% CI, 81.6% to 89.2%) (Table 1, p. 257). Sensitivity, the share of COMPare misreporting cases RegCheck flagged, was 90.6% (481 of 531; 95% CI, 85.3% to 94.7%) (Table 1, p. 257). Specificity, the ..."
source: "[[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]"
citekey: cumminsAutomatingClinicalTrial2026
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
  - "paper/cumminsAutomatingClinicalTrial2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "14"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.87
check_writing_rules: "numbers not on the extraction card: -11, -13, -2025, -5.1"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 81pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]

## Evidence

gpt-5.1-2025-11-13 in bespoke RegCheck checked 999 correctly classified clinical trial outcomes for misreporting against original COMPare judgments (accuracy: 85.6%; sensitivity: 90.6%; specificity: 79.9%; 94 false positives; 50 false negatives).

> "RQ3 overall misreporting accuracy 85.6% 81.6 to 89.2 855/999"<span class="cite" data-cite="Cummins et al., 2026, p. 14, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Cummins et al., 2026, p. 14, Results, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-evd-E-F9-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 18
> **Caption:** Table 4 of Cummins et al. 2026, the table that the numbers come from.
>
> ![[cumminsAutomatingClinicalTrial2026-src-table4-p18.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary detection of outcome misreporting versus accurate reporting under CONSORT 2010..
>
> **Outcome measured:** accuracy: Overall misreporting accuracy = 85.6 % (PDF page 14); accuracy: Sensitivity for misreporting = 90.6 % (PDF page 14); accuracy: Specificity for accurate reporting = 79.9 % (PDF page 14).
>
> **Index test (AI system):** RegCheck workflow using gpt-5.1-2025-11-13 (high reasoning effort) evaluating outcome reporting against CONSORT 2010 items 6a and 6b..

### How?

> **Reference test:** Original manual binary misreporting judgments from COMPare Trials reports (pre-adjudication alloyed gold standard)..

### When?

> **Timeframe:** COMPare trials from ~10 years before 2026; gpt-5.1-2025-11-13; preprint July–August 2026; exact run dates Not reported..

### Who?

> **Population:** 999 correctly extracted and classified outcomes across 59 clinical trials (COMPare Trials dataset)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Evaluated outcomes | 999 | outcomes | 14 |
| Overall misreporting accuracy | 85.6 | % | 14 |
| Accuracy 95% CI lower bound | 81.6 | % | 14 |
| Accuracy 95% CI upper bound | 89.2 | % | 14 |
| Correctly judged outcomes | 855 | outcomes | 14 |
| Sensitivity for misreporting | 90.6 | % | 14 |
| Sensitivity 95% CI lower bound | 85.3 | % | 14 |
| Sensitivity 95% CI upper bound | 94.7 | % | 14 |
| True positives | 481 | outcomes | 18 |
| Total COMPare misreported outcomes | 531 | outcomes | 14 |
| Specificity for accurate reporting | 79.9 | % | 14 |
| Specificity 95% CI lower bound | 73.7 | % | 14 |
| Specificity 95% CI upper bound | 85.5 | % | 14 |
| True negatives | 374 | outcomes | 18 |
| Total COMPare accurately reported outcomes | 468 | outcomes | 14 |
| False positives | 94 | outcomes | 18 |
| False negatives | 50 | outcomes | 18 |

## Caveats

> [!info] Caveats applying to this evidence

#### Study status and method

- [[sysrev/dgraph/caveats/CVT - Provisional results|CVT V-V1 - The results come from an unreviewed working paper and may change.]]: The original misreporting accuracy estimate is provisional

- [[sysrev/dgraph/caveats/CVT - Not an end-to-end accuracy score|CVT V-V3 - Downstream accuracy benchmarks excluded outcomes that had already failed an earlier workflow step.]]: The detection benchmark excludes outcomes that failed extraction or classification

#### Benchmark representativeness

- [[sysrev/dgraph/caveats/CVT - Older trials|CVT V-V5 - The benchmark used decade-old trials that may not reflect current reporting practices.]]: Detection accuracy on older reports may not carry over to current reports

- [[sysrev/dgraph/caveats/CVT - Earlier reporting guidance|CVT V-V6 - The benchmark used CONSORT 2010 rather than the current reporting guidance.]]: The original detection benchmark does not establish accuracy under current guidance

- [[sysrev/dgraph/caveats/CVT - Narrow journal sample|CVT V-V7 - Trials from a small set of high-impact general medical journals may not represent the wider trial literature.]]: The original detection estimate may not generalize beyond the sampled journals

#### Limits of applicability

- [[sysrev/dgraph/caveats/CVT - Specific model setup|CVT V-V8 - The findings apply to the tested GPT-5.1 workflow at high reasoning effort, not to other setups.]]: The original detection benchmark applies to the tested workflow settings

- [[sysrev/dgraph/caveats/CVT - Human review remains necessary|CVT V-V10 - The benchmark does not establish that automated outcome checks can replace human judgment in editorial review.]]: Agreement with human judgments is not evidence that editorial review can be automated without oversight

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]: Agreement with the original human checks benchmarks how well automated screening flags misreporting
- [[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers|CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]: The comparison with original human judgments establishes the disagreements that prompted adjudication
- [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]: The original human judgments provide the prespecified benchmark for detection accuracy


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/5181c4fbd116.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/51f4c925510f.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b333a7a2f407.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/96ccc18dfb06.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/e755be6917e2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:53 | `evd-fix-v1.md` (not in a git repository) | `responses/ec093023505f.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/b29951bfeb97.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2cda144849d8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/e8b5d3a05325.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/003b90918470.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/5e35eed8a7e0.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - gpt-5.1-2025-11-13 in bespoke RegCheck checked 999 correctly classified clinical trial outcomes for misreporting against original COMPare judgments (accuracy: 85.6%; sensitivity: 90.6%; specificity: 79.9%; 94 false positives; 50 false negatives). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers the registered primary outcome for RQ3 on misreporting detection against COMPare. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered/CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]; [[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers/CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]; [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review/CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-1ac8-7fc6-bda2-ecb3583e3189 |
| `draftID` | E-F9 |
| `title` | Misreporting checks matched most original judgments |
| `summary` | Misreporting checks matched most original judgments. Primary finding. RegCheck agreed with original COMPare reporting judgments on 85.6% of correctly identified and classified outcomes (855 of 999; 95% CI, 81.6% to 89.2%) (Table 1, p. 257). Sensitivity, the share of COMPare misreporting cases RegCheck flagged, was 90.6% (481 of 531; 95% CI, 85.3% to 94.7%) (Table 1, p. 257). Specificity, the ... |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 14 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | numbers not on the extraction card: -11, -13, -2025, -5.1 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
