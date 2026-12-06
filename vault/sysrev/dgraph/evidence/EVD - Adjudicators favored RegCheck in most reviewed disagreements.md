---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - gpt-5.1-2025-11-13 judged outcome misreporting in COMPare clinical trials, and adjudicators favored its calls over the original human calls more often (92 of 134 reviewed disagreements, 68.7%, vs. 42)."
evd_tier: secondary
evd_tier_reason: "Manual adjudication of RegCheck–COMPare disagreements qualifying the reference standard and pre/post-adjudication RQ3 accuracy."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers|CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-1c1b-745b-8b74-4479f6468b3e
draftID: E-F10
title: "Adjudicators favored RegCheck in most reviewed disagreements"
summary: "Adjudicators favored RegCheck in most reviewed disagreements. Secondary finding. They favored RegCheck in 92 of 134 adjudicated disagreements (68.7%) and the original COMPare judgments in 42 (Table 4, p. 308). The text reports 144 total disagreements without explaining why the adjudicated count was lower (RQ3: Misreporting Detection Accuracy, p. 273; Table 4, p. 308)."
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
page: "18"
check_detail_check: "minor (partly, supported, supported; by another model)"
check_decision_model_score: 0.89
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

gpt-5.1-2025-11-13 judged outcome misreporting in COMPare clinical trials, and adjudicators favored its calls over the original human calls more often (92 of 134 reviewed disagreements, 68.7%, vs. 42).

> "Percentage of adjudicated discrepancies favouring RegCheck 68.7%"<span class="cite" data-cite="Cummins et al., 2026, p. 18, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 18
> **Caption:** The quote from Cummins et al., 2026, p. 18, Results, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-evd-E-F10-quote.png]]


> [!grounding]- Grounding screenshot: Table 4, p. 18
> **Caption:** Table 4 of Cummins et al. 2026, the table that the numbers come from.
>
> ![[cumminsAutomatingClinicalTrial2026-src-table4-p18.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Correctness of discrepant binary outcome misreporting judgments under CONSORT 2010..
>
> **Outcome measured:** accuracy: Percentage of adjudicated discrepancies favouring RegCheck = 68.7 % (PDF page 18).
>
> **Index test (AI system):** RegCheck misreporting judgments produced by gpt-5.1-2025-11-13 (high reasoning effort)..

### How?

> **Reference test:** Consensus manual adjudication by two study authors (JC, plus HD or NJD) comparing RegCheck against original COMPare judgments..

### When?

> **Timeframe:** COMPare trials from ~10 years before 2026; gpt-5.1-2025-11-13; preprint July–August 2026; adjudication dates Not reported..

### Who?

> **Population:** 134 manually adjudicated misreporting discrepancies across 59 clinical trials (COMPare Trials dataset)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total discrepancies manually adjudicated | 134 | discrepancies | 18 |
| Discrepancies favouring RegCheck | 92 | discrepancies | 18 |
| Percentage favouring RegCheck | 68.7 | % | 18 |
| Discrepancies favouring original human judgment | 42 | discrepancies | 18 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Provisional results|CVT V-V1 - The results come from an unreviewed working paper and may change.]]: The discrepancy adjudication tally is provisional
- [[sysrev/dgraph/caveats/CVT - Only disagreements were audited|CVT V-V2 - The authors audited only disagreements, which could inflate the unregistered post-adjudication accuracy estimate.]]: The adjudication tally describes disagreements and does not establish how often both sides were right
- [[sysrev/dgraph/caveats/CVT - The developer reviewed disagreements first|CVT V-V11 - The developer of the workflow conducted the initial review of misreporting disagreements.]]: The initial review that informed the adjudication tally was not independent of the workflow developer

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers|CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]]: Manual adjudication found cases where the automated call was better than the original human call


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
| `aliases` | EVD - gpt-5.1-2025-11-13 judged outcome misreporting in COMPare clinical trials, and adjudicators favored its calls over the original human calls more often (92 of 134 reviewed disagreements, 68.7%, vs. 42). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Manual adjudication of RegCheck–COMPare disagreements qualifying the reference standard and pre/post-adjudication RQ3 accuracy. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers/CLM C-C3 - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-1c1b-745b-8b74-4479f6468b3e |
| `draftID` | E-F10 |
| `title` | Adjudicators favored RegCheck in most reviewed disagreements |
| `summary` | Adjudicators favored RegCheck in most reviewed disagreements. Secondary finding. They favored RegCheck in 92 of 134 adjudicated disagreements (68.7%) and the original COMPare judgments in 42 (Table 4, p. 308). The text reports 144 total disagreements without explaining why the adjudicated count was lower (RQ3: Misreporting Detection Accuracy, p. 273; Table 4, p. 308). |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 18 |
| `check_detail_check` | minor (partly, supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | numbers not on the extraction card: -11, -13, -2025, -5.1 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
