---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - gpt-5.1-2025-11-13 in bespoke RegCheck's misreporting checks on 999 correctly classified trial outcomes scored higher against COMPare judgments revised after review of disagreements only (accuracy: 94.8%; sensitivity: 97.3%; specificity: 91.7%)."
evd_tier: primary
evd_tier_reason: "Directly answers the post-adjudication component of RQ3 on misreporting detection accuracy."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers|CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-1b6e-788b-88d8-6a00a10d5e79
draftID: E-F11
title: "Revising the benchmark raised misreporting scores"
summary: "Revising the benchmark raised misreporting scores. Exploratory finding outside the registered plan. Against the revised benchmark, RegCheck’s misreporting accuracy was 94.8% (947 of 999; 95% CI, 92.5% to 96.8%) (Table 1, p. 257). Misreporting sensitivity rose to 97.3% (538 of 553; 95% CI, 94.7% to 99.3%) (Table 1, p. 257). Specificity for accurate reporting rose to 91.7% (409 of 446; 95% CI, ..."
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
check_decision_model_score: 0.65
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

gpt-5.1-2025-11-13 in bespoke RegCheck's misreporting checks on 999 correctly classified trial outcomes scored higher against COMPare judgments revised after review of disagreements only (accuracy: 94.8%; sensitivity: 97.3%; specificity: 91.7%).

> "RQ3 overall revised misreporting accuracy 94.8% 92.5 to 96.8 947/999"<span class="cite" data-cite="Cummins et al., 2026, p. 14, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Cummins et al., 2026, p. 14, Results, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-evd-E-F11-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary detection of outcome misreporting versus accurate reporting under CONSORT 2010..
>
> **Outcome measured:** accuracy: Overall revised misreporting accuracy = 94.8 % (PDF page 14); accuracy: Revised sensitivity for misreporting = 97.3 % (PDF page 14); accuracy: Revised specificity for accurate reporting = 91.7 % (PDF page 14).
>
> **Index test (AI system):** RegCheck workflow using gpt-5.1-2025-11-13 (high reasoning effort) evaluating outcome reporting against CONSORT 2010 items 6a and 6b..

### How?

> **Reference test:** Revised reference standard updating COMPare judgments with author manual adjudication of RegCheck–COMPare discrepancies..

### When?

> **Timeframe:** COMPare trials from ~10 years before 2026; gpt-5.1-2025-11-13; preprint July–August 2026; exact run dates Not reported..

### Who?

> **Population:** 999 correctly extracted and classified outcomes across 59 clinical trials (COMPare Trials dataset)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Evaluated outcomes | 999 | outcomes | 14 |
| Overall revised misreporting accuracy | 94.8 | % | 14 |
| Revised accuracy 95% CI lower bound | 92.5 | % | 14 |
| Revised accuracy 95% CI upper bound | 96.8 | % | 14 |
| Revised correctly judged outcomes | 947 | outcomes | 14 |
| Revised sensitivity for misreporting | 97.3 | % | 14 |
| Revised sensitivity 95% CI lower bound | 94.7 | % | 14 |
| Revised sensitivity 95% CI upper bound | 99.3 | % | 14 |
| Revised true positives | 538 | outcomes | 14 |
| Revised total misreported outcomes | 553 | outcomes | 14 |
| Revised specificity for accurate reporting | 91.7 | % | 14 |
| Revised specificity 95% CI lower bound | 88.0 | % | 14 |
| Revised specificity 95% CI upper bound | 95.1 | % | 14 |
| Revised true negatives | 409 | outcomes | 14 |
| Revised total accurately reported outcomes | 446 | outcomes | 14 |

## Caveats

> [!info] Caveats applying to this evidence

#### Publication and independence

- [[sysrev/dgraph/caveats/CVT - Provisional results|CVT V-V1 - The results come from an unreviewed working paper and may change.]]: The post-adjudication accuracy estimate is provisional

- [[sysrev/dgraph/caveats/CVT - The developer reviewed disagreements first|CVT V-V11 - The developer of the workflow conducted the initial review of misreporting disagreements.]]: The revised accuracy estimate relies on adjudication in which the workflow developer took part

#### Evaluation method

- [[sysrev/dgraph/caveats/CVT - Only disagreements were audited|CVT V-V2 - The authors audited only disagreements, which could inflate the unregistered post-adjudication accuracy estimate.]]: The revised accuracy estimate could be too high because agreements were not checked

- [[sysrev/dgraph/caveats/CVT - Not an end-to-end accuracy score|CVT V-V3 - Downstream accuracy benchmarks excluded outcomes that had already failed an earlier workflow step.]]: Adjudication does not restore outcomes excluded for extraction or classification errors

#### Benchmark sample

- [[sysrev/dgraph/caveats/CVT - Older trials|CVT V-V5 - The benchmark used decade-old trials that may not reflect current reporting practices.]]: Adjudication does not address whether the benchmark reflects current reporting practices

- [[sysrev/dgraph/caveats/CVT - Earlier reporting guidance|CVT V-V6 - The benchmark used CONSORT 2010 rather than the current reporting guidance.]]: The revised detection estimate still applies to judgments under the older guidance

- [[sysrev/dgraph/caveats/CVT - Narrow journal sample|CVT V-V7 - Trials from a small set of high-impact general medical journals may not represent the wider trial literature.]]: The adjudicated estimate remains limited to the sampled journals

#### Generalizability of use

- [[sysrev/dgraph/caveats/CVT - Specific model setup|CVT V-V8 - The findings apply to the tested GPT-5.1 workflow at high reasoning effort, not to other setups.]]: The adjusted accuracy estimate does not establish performance for other workflow settings

- [[sysrev/dgraph/caveats/CVT - Human review remains necessary|CVT V-V10 - The benchmark does not establish that automated outcome checks can replace human judgment in editorial review.]]: The adjudicated estimate does not test what happens when users rely on the workflow without checking its calls

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]: The adjudicated estimate offers a second, exploratory view of screening accuracy
- [[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers|CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]: The exploratory post-adjudication estimate reflects changes to which judgments counted as correct
- [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]: The exploratory adjudicated estimate suggests what detection accuracy could be after correcting some reference labels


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
| `aliases` | EVD - gpt-5.1-2025-11-13 in bespoke RegCheck's misreporting checks on 999 correctly classified trial outcomes scored higher against COMPare judgments revised after review of disagreements only (accuracy: 94.8%; sensitivity: 97.3%; specificity: 91.7%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers the post-adjudication component of RQ3 on misreporting detection accuracy. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered/CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]; [[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers/CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]; [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review/CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-1b6e-788b-88d8-6a00a10d5e79 |
| `draftID` | E-F11 |
| `title` | Revising the benchmark raised misreporting scores |
| `summary` | Revising the benchmark raised misreporting scores. Exploratory finding outside the registered plan. Against the revised benchmark, RegCheck’s misreporting accuracy was 94.8% (947 of 999; 95% CI, 92.5% to 96.8%) (Table 1, p. 257). Misreporting sensitivity rose to 97.3% (538 of 553; 95% CI, 94.7% to 99.3%) (Table 1, p. 257). Specificity for accurate reporting rose to 91.7% (409 of 446; 95% CI, ... |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 14 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.65 |
| `check_writing_rules` | numbers not on the extraction card: -11, -13, -2025, -5.1 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
