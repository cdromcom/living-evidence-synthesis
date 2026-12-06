---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLM workflows may cost little enough per report to support trial outcome checks at scale."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How practical are LLMs for checking outcome reporting in clinical trials|QUE Q-Q1 - How practical are LLMs for checking outcome reporting in clinical trials]]"
  - "[[sysrev/dgraph/questions/QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research|QUE Q-Q5 - How much does it cost per research report to check clinical trial outcomes with LLMs]]"
  - "[[sysrev/dgraph/questions/QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research|QUE Q-Q10 - How much does it cost per research report to check clinical trial outcomes with LLMs]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-20c0-724a-8aee-195f8b834fbd
draftID: C-C5
title: "LLM workflows may cost little enough per report to support trial outcome checks at scale."
summary: "The authors suggest that the measured running cost could make screening feasible at scale. The study did not measure the cost of a combined automated and human review."
source: "[[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]"
citekey: cumminsAutomatingClinicalTrial2026
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/clm"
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
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "396"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 81pct
---

## Claim

LLM workflows may cost little enough per report to support trial outcome checks at scale.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "At an average 414 cost of about 6 USD per paper, RegCheck may offer a scalable and practical tool to 415 support more transparent and reliable clinical trial reporting."<span class="cite" data-cite="Cummins et al., 2026, p. 396, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 396
> **Caption:** The quote from Cummins et al., 2026, p. 396, Discussion, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-clm-C-C5-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - The automated workflow had modest running costs|EVD E-F12 · The automated workflow had modest running costs]]: The measured average cost per report is the basis for the scalability claim

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How practical are LLMs for checking outcome reporting in clinical trials|QUE Q-Q1 - How practical are LLMs for checking outcome reporting in clinical trials]]: The claim addresses whether running costs make automated outcome checks practical at scale
- [[sysrev/dgraph/questions/QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research|QUE Q-Q5 - How much does it cost per research report to check clinical trial outcomes with LLMs]]: The claim interprets the measured per-report cost in terms of scalability
- [[sysrev/dgraph/questions/QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research|QUE Q-Q10 - How much does it cost per research report to check clinical trial outcomes with LLMs]]: The claim addresses whether per-report running costs might allow wider use

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Provisional results|CVT V-V1 - The results come from an unreviewed working paper and may change.]]
- [[sysrev/dgraph/caveats/CVT - Narrow journal sample|CVT V-V7 - Trials from a small set of high-impact general medical journals may not represent the wider trial literature.]]
- [[sysrev/dgraph/caveats/CVT - Specific model setup|CVT V-V8 - The findings apply to the tested GPT-5.1 workflow at high reasoning effort, not to other setups.]]
- [[sysrev/dgraph/caveats/CVT - Pooled running cost|CVT V-V9 - Without a per-report cost breakdown, the average obscures the higher cost of checking trials against protocols.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLM workflows may cost little enough per report to support trial outcome checks at scale. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How practical are LLMs for checking outcome reporting in clinical trials/QUE Q-Q1 - How practical are LLMs for checking outcome reporting in clinical trials]]; [[sysrev/dgraph/questions/QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research/QUE Q-Q5 - How much does it cost per research report to check clinical trial outcomes with LLMs]]; [[sysrev/dgraph/questions/QUE - How much does it cost per paper to run an LLM-based workflow that checks for misreporting or deviations in research/QUE Q-Q10 - How much does it cost per research report to check clinical trial outcomes with LLMs]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-20c0-724a-8aee-195f8b834fbd |
| `draftID` | C-C5 |
| `title` | LLM workflows may cost little enough per report to support trial outcome checks at scale. |
| `summary` | The authors suggest that the measured running cost could make screening feasible at scale. The study did not measure the cost of a combined automated and human review. |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/clm; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 396 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |

</details>
