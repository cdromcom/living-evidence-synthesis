---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - gpt-5.1-2025-11-13 in bespoke RegCheck extracted outcomes from 59 clinical trial reports and matched records against manual COMPare extractions (recall: 91.2%; 95% confidence interval: 86.8-94.9%; 1,195 of 1,311 found; 116 missed)."
evd_tier: primary
evd_tier_reason: "Directly answers RQ1 on RegCheck's outcome extraction recall relative to COMPare."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-1978-715f-a9f2-f63d598bebc8
draftID: E-F1
title: "RegCheck found most COMPare trial outcomes"
summary: "RegCheck found most COMPare trial outcomes. Primary finding. Extraction recall, the share of COMPare outcomes RegCheck found, was 91.2% (1,195 of 1,311; 95% confidence interval [CI], 86.8% to 94.9%) (Table 1, p. 257). RegCheck missed 116 COMPare outcomes (RQ1: Outcome Extraction Accuracy, p. 236). The paper did not report extraction precision, the share of RegCheck extractions that were correct."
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
check_detail_check: "pass (supported, supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.79
check_writing_rules: "numbers not on the extraction card: -11, -13, -2025, -5.1, -94.9"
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

gpt-5.1-2025-11-13 in bespoke RegCheck extracted outcomes from 59 clinical trial reports and matched records against manual COMPare extractions (recall: 91.2%; 95% confidence interval: 86.8-94.9%; 1,195 of 1,311 found; 116 missed).

> "RQ1 outcome extraction accuracy 91.2% 86.8 to 94.9 1195/1311"<span class="cite" data-cite="Cummins et al., 2026, p. 14, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Cummins et al., 2026, p. 14, Results, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Extraction (identification) of prespecified and reported clinical trial outcomes..
>
> **Outcome measured:** accuracy: Outcome extraction recall (accuracy) = 91.2 % (PDF page 14).
>
> **Index test (AI system):** RegCheck 7-stage LLM workflow using ClinicalTrials.gov API, LandingAI DPT-2, GROBID, OpenAI text-embedding-3-large RAG, and gpt-5.1-2025-11-13 (high reasoning effort)..

### How?

> **Reference test:** Manual outcome extractions from the original COMPare Trials reports (alloyed gold standard)..

### When?

> **Timeframe:** COMPare trials from ~10 years before 2026; gpt-5.1-2025-11-13; preprint July–August 2026; exact run dates Not reported..

### Who?

> **Population:** 59 published clinical trials and matched registrations or protocols from five high-impact medical journals (COMPare Trials dataset)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Outcome extraction recall | 91.2 | % | 14 |
| 95% CI lower bound | 86.8 | % | 14 |
| 95% CI upper bound | 94.9 | % | 14 |
| Outcomes identified by RegCheck | 1195 | outcomes | 14 |
| Total COMPare outcomes | 1311 | outcomes | 14 |
| Outcomes missed by RegCheck | 116 | outcomes | 13 |
| Analysed clinical trials | 59 | trials | 13 |

## Caveats

> [!info] Caveats applying to this evidence

#### Benchmark sample limits

- [[sysrev/dgraph/caveats/CVT - Older trials|CVT V-V5 - The benchmark used decade-old trials that may not reflect current reporting practices.]]: Current trial documents may present outcomes differently, limiting transfer of the extraction result

- [[sysrev/dgraph/caveats/CVT - Earlier reporting guidance|CVT V-V6 - The benchmark used CONSORT 2010 rather than the current reporting guidance.]]: The extracted outcome set reflects a benchmark built for the older guidance

- [[sysrev/dgraph/caveats/CVT - Narrow journal sample|CVT V-V7 - Trials from a small set of high-impact general medical journals may not represent the wider trial literature.]]: Outcome extraction was not benchmarked across the wider range of trial reports

#### Status and scope

- [[sysrev/dgraph/caveats/CVT - Provisional results|CVT V-V1 - The results come from an unreviewed working paper and may change.]]: The extraction benchmark is provisional

- [[sysrev/dgraph/caveats/CVT - Specific model setup|CVT V-V8 - The findings apply to the tested GPT-5.1 workflow at high reasoning effort, not to other setups.]]: Other models or settings may extract a different share of outcomes

- [[sysrev/dgraph/caveats/CVT - Human review remains necessary|CVT V-V10 - The benchmark does not establish that automated outcome checks can replace human judgment in editorial review.]]: Finding trial outcomes does not establish that editorial judgment can be delegated

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]: Outcome extraction supplies the information needed to compare registrations and reports
- [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]: Finding outcomes is a prerequisite for detecting misreporting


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
| `aliases` | EVD - gpt-5.1-2025-11-13 in bespoke RegCheck extracted outcomes from 59 clinical trial reports and matched records against manual COMPare extractions (recall: 91.2%; 95% confidence interval: 86.8-94.9%; 1,195 of 1,311 found; 116 missed). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers RQ1 on RegCheck's outcome extraction recall relative to COMPare. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered/CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]; [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review/CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-1978-715f-a9f2-f63d598bebc8 |
| `draftID` | E-F1 |
| `title` | RegCheck found most COMPare trial outcomes |
| `summary` | RegCheck found most COMPare trial outcomes. Primary finding. Extraction recall, the share of COMPare outcomes RegCheck found, was 91.2% (1,195 of 1,311; 95% confidence interval [CI], 86.8% to 94.9%) (Table 1, p. 257). RegCheck missed 116 COMPare outcomes (RQ1: Outcome Extraction Accuracy, p. 236). The paper did not report extraction precision, the share of RegCheck extractions that were correct. |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 14 |
| `check_detail_check` | pass (supported, supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.79 |
| `check_writing_rules` | numbers not on the extraction card: -11, -13, -2025, -5.1, -94.9 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
