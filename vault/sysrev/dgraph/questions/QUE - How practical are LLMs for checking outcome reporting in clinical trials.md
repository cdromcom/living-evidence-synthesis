---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How practical are LLMs for checking outcome reporting in clinical trials?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-1cc3-76e4-9175-1c36a7d90a66
draftID: Q-Q1
title: "How practical are LLMs for checking outcome reporting in clinical trials?"
source: "[[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]"
citekey: cumminsAutomatingClinicalTrial2026
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/que"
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
page: "23"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 81pct
summary: "How practical are LLMs for checking outcome reporting in clinical trials?"
que_tier: primary
que_tier_reason: "Asks broadly how practical LLMs are for checking outcome reporting in clinical trial reports. That covers accuracy, cost and feasibility of an AI judging reporting quality in research outputs, so an answer fills P, I, D and O of the overarching question."
answers_RQ: "P, I, D, O"
taskType: "Reporting-guideline adherence and misreporting"
---

## Question

How practical are LLMs for checking outcome reporting in clinical trials?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "To evaluate the accuracy and cost of RegCheck, an automated large language model 25 (LLM)-based workflow, for identifying clinical trial outcomes and detecting outcome 26 misreporting by comparing its outputs with manual assessments from the COMPare Trials 27 project."<span class="cite" data-cite="Cummins et al., 2026, p. 23, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 23
> **Caption:** The quote from Cummins et al., 2026, p. 23, Abstract, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-que-Q-Q1-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM workflows can help screen whether published trial outcomes match what was registered|CLM C-C1 - LLM workflows can help screen whether published trial outcomes match what was registered.]]: The claim identifies screening as a practical use for automated outcome checks
    - [[sysrev/dgraph/evidence/EVD - RegCheck found most COMPare trial outcomes|EVD E-F1 · RegCheck found most COMPare trial outcomes]] (supports): Outcome extraction supplies the information needed to compare registrations and reports
    - [[sysrev/dgraph/evidence/EVD - Outcome classification was less reliable than extraction|EVD E-F2 · Outcome classification was less reliable than extraction]] (supports): Outcome classification distinguishes what trials planned from what they did not
    - [[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments|EVD E-F9 · Misreporting checks matched most original judgments]] (supports): Agreement with the original human checks benchmarks how well automated screening flags misreporting
    - [[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores|EVD E-F11 · Revising the benchmark raised misreporting scores]] (supports): The adjudicated estimate offers a second, exploratory view of screening accuracy
    - [[sysrev/dgraph/evidence/EVD - The automated workflow had modest running costs|EVD E-F12 · The automated workflow had modest running costs]] (supports): The average running cost helps assess whether the screen is practical

- [[sysrev/dgraph/claims/CLM - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review|CLM C-C4 - LLM workflows could detect clinical trial outcome misreporting accurately enough to support review.]]: The claim identifies review support as a possible practical use
    - [[sysrev/dgraph/evidence/EVD - RegCheck found most COMPare trial outcomes|EVD E-F1 · RegCheck found most COMPare trial outcomes]] (supports): Finding outcomes is a prerequisite for detecting misreporting
    - [[sysrev/dgraph/evidence/EVD - Outcome classification was less reliable than extraction|EVD E-F2 · Outcome classification was less reliable than extraction]] (supports): Classifying outcomes is a prerequisite for deciding which reporting differences matter
    - [[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments|EVD E-F9 · Misreporting checks matched most original judgments]] (supports): The original human judgments provide the prespecified benchmark for detection accuracy
    - [[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores|EVD E-F11 · Revising the benchmark raised misreporting scores]] (supports): The exploratory adjudicated estimate suggests what detection accuracy could be after correcting some reference labels

- [[sysrev/dgraph/claims/CLM - LLM workflows may cost little enough per report to support trial outcome checks at scale|CLM C-C5 - LLM workflows may cost little enough per report to support trial outcome checks at scale.]]: The claim addresses whether running costs make automated outcome checks practical at scale
    - [[sysrev/dgraph/evidence/EVD - The automated workflow had modest running costs|EVD E-F12 · The automated workflow had modest running costs]] (supports): The measured average cost per report is the basis for the scalability claim

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded. No claim of this paper refutes this question.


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
| `aliases` | QUE - How practical are LLMs for checking outcome reporting in clinical trials? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-1cc3-76e4-9175-1c36a7d90a66 |
| `draftID` | Q-Q1 |
| `title` | How practical are LLMs for checking outcome reporting in clinical trials? |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/que; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 23 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |
| `summary` | How practical are LLMs for checking outcome reporting in clinical trials? |
| `que_tier` | primary |
| `que_tier_reason` | Asks broadly how practical LLMs are for checking outcome reporting in clinical trial reports. That covers accuracy, cost and feasibility of an AI judging reporting quality in research outputs, so an answer fills P, I, D and O of the overarching question. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
