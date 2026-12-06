---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - gpt-5.1-2025-11-13 in bespoke RegCheck checked 59 COMPare clinical trial reports, with no cost comparator reported (reported mean: 5.94 USD per report; total: 351.55 USD; model-related: 187.59 USD; protocol parsing: 163.96 USD)."
evd_tier: primary
evd_tier_reason: "Directly answers RQ4 on the average per-paper cost of running the RegCheck workflow."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]"
  - "[[sysrev/dgraph/claims/CLM - LLM workflows may cost little enough per report to support trial outcome checks at scale|CLM C-C5 - LLM workflows may cost little enough per report to support trial outcome checks at scale.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-1b78-76b9-95de-3a173c31d6b1
draftID: E-F12
title: "The automated workflow had modest running costs"
summary: "The automated workflow had modest running costs. Primary finding. The authors reported a mean of $5.94 per research report across 59 reports (Table 1, p. 257). They reported $351.55 in total costs, with $187.59 for model-related costs and $163.96 for protocol parsing (RQ4: Cost, p. 287). The stated total and sample size do not reproduce the reported mean. The paper did not report a manual cost ..."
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
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.69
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

gpt-5.1-2025-11-13 in bespoke RegCheck checked 59 COMPare clinical trial reports, with no cost comparator reported (reported mean: 5.94 USD per report; total: 351.55 USD; model-related: 187.59 USD; protocol parsing: 163.96 USD).

> "RQ4 mean cost per paper $5.94 NA N=59 papers"<span class="cite" data-cite="Cummins et al., 2026, p. 14, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Cummins et al., 2026, p. 14, Results, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-evd-E-F12-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Monetary cost of automated outcome extraction, classification, and misreporting detection..
>
> **Outcome measured:** cost: Mean cost per paper = 5.94 USD (PDF page 14); cost: Total workflow cost = 351.55 USD (PDF page 17); cost: Total LLM-related cost = 187.59 USD (PDF page 17); cost: Total document-parsing cost = 163.96 USD (PDF page 17).
>
> **Index test (AI system):** Full RegCheck workflow (LandingAI DPT-2 parsing, OpenAI text-embedding-3-large, and gpt-5.1-2025-11-13 on high reasoning effort)..

### How?

> **Reference test:** Not reported.

### When?

> **Timeframe:** gpt-5.1-2025-11-13; preprint July–August 2026; exact API pricing and run dates Not reported..

### Who?

> **Population:** 59 analysed clinical trials (40 registration-based and 19 protocol-based; COMPare Trials dataset), excluding 5 pilot trials..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Analysed papers | 59 | papers | 14 |
| Total workflow cost | 351.55 | USD | 17 |
| Total LLM-related cost | 187.59 | USD | 17 |
| Total document-parsing cost | 163.96 | USD | 17 |
| Mean cost per paper | 5.94 | USD | 14 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Provisional results|CVT V-V1 - The results come from an unreviewed working paper and may change.]]: The reported running cost is provisional
- [[sysrev/dgraph/caveats/CVT - Narrow journal sample|CVT V-V7 - Trials from a small set of high-impact general medical journals may not represent the wider trial literature.]]: The average cost reflects the mix of reports and source documents in this journal sample
- [[sysrev/dgraph/caveats/CVT - Specific model setup|CVT V-V8 - The findings apply to the tested GPT-5.1 workflow at high reasoning effort, not to other setups.]]: The running cost reflects the tested setup and may differ under other settings
- [[sysrev/dgraph/caveats/CVT - Pooled running cost|CVT V-V9 - Without a per-report cost breakdown, the average obscures the higher cost of checking trials against protocols.]]: The pooled average cannot show how much more protocol-based checks cost than registration-based checks

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]: The average running cost helps assess whether the screen is practical
- [[sysrev/dgraph/claims/CLM - LLM workflows may cost little enough per report to support trial outcome checks at scale|CLM C-C5 - LLM workflows may cost little enough per report to support trial outcome checks at scale.]]: The measured average cost per report is the basis for the scalability claim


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
| `aliases` | EVD - gpt-5.1-2025-11-13 in bespoke RegCheck checked 59 COMPare clinical trial reports, with no cost comparator reported (reported mean: 5.94 USD per report; total: 351.55 USD; model-related: 187.59 USD; protocol parsing: 163.96 USD). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly answers RQ4 on the average per-paper cost of running the RegCheck workflow. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered/CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]; [[sysrev/dgraph/claims/CLM - LLM workflows may cost little enough per report to support trial outcome checks at scale/CLM C-C5 - LLM workflows may cost little enough per report to support trial outcome checks at scale.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-1b78-76b9-95de-3a173c31d6b1 |
| `draftID` | E-F12 |
| `title` | The automated workflow had modest running costs |
| `summary` | The automated workflow had modest running costs. Primary finding. The authors reported a mean of $5.94 per research report across 59 reports (Table 1, p. 257). They reported $351.55 in total costs, with $187.59 for model-related costs and $163.96 for protocol parsing (RQ4: Cost, p. 287). The stated total and sample size do not reproduce the reported mean. The paper did not report a manual cost ... |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 14 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.69 |
| `check_writing_rules` | numbers not on the extraction card: -11, -13, -2025, -5.1 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
