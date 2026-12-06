---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs detect misreporting or deviations in research reports|QUE Q-Q4 - How accurately can LLMs detect outcome misreporting in clinical trial reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs detect misreporting or deviations in research reports|QUE Q-Q9 - How accurately can LLMs detect outcome misreporting in clinical trial reports]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-2005-7785-8930-279f85bd8c69
draftID: C-C3
title: "LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers."
summary: "Adjudicators sometimes judged RegCheck’s call more accurate than the original COMPare call. This does not establish that RegCheck outperforms human reviewers overall."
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
page: "331"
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

LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "This implies, overall, that RegCheck may function well 348 in the role of an outcome reporting evaluator, at times rendering judgements which are 349 more accurate than those rendered by human evaluators."<span class="cite" data-cite="Cummins et al., 2026, p. 331, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 331
> **Caption:** The quote from Cummins et al., 2026, p. 331, Discussion, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-clm-C-C3-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments|EVD E-F9 · Misreporting checks matched most original judgments]]: The comparison with original human judgments establishes the disagreements that prompted adjudication
- [[sysrev/dgraph/evidence/EVD - Adjudicators favored RegCheck in most reviewed disagreements|EVD E-F10 · Adjudicators favored RegCheck in most reviewed disagreements]]: Manual adjudication found cases where the automated call was better than the original human call
- [[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores|EVD E-F11 · Revising the benchmark raised misreporting scores]]: The exploratory post-adjudication estimate reflects changes to which judgments counted as correct

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs detect misreporting or deviations in research reports|QUE Q-Q4 - How accurately can LLMs detect outcome misreporting in clinical trial reports]]: The claim compares automated and human judgments about trial outcome misreporting
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs detect misreporting or deviations in research reports|QUE Q-Q9 - How accurately can LLMs detect outcome misreporting in clinical trial reports]]: The claim says automated judgments can be more accurate in individual cases

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Provisional results|CVT V-V1 - The results come from an unreviewed working paper and may change.]]
- [[sysrev/dgraph/caveats/CVT - Human review remains necessary|CVT V-V10 - The benchmark does not establish that automated outcome checks can replace human judgment in editorial review.]]
- [[sysrev/dgraph/caveats/CVT - The developer reviewed disagreements first|CVT V-V11 - The developer of the workflow conducted the initial review of misreporting disagreements.]]
- [[sysrev/dgraph/caveats/CVT - Only disagreements were audited|CVT V-V2 - The authors audited only disagreements, which could inflate the unregistered post-adjudication accuracy estimate.]]
- [[sysrev/dgraph/caveats/CVT - Not an end-to-end accuracy score|CVT V-V3 - Downstream accuracy benchmarks excluded outcomes that had already failed an earlier workflow step.]]
- [[sysrev/dgraph/caveats/CVT - Older trials|CVT V-V5 - The benchmark used decade-old trials that may not reflect current reporting practices.]]
- [[sysrev/dgraph/caveats/CVT - Earlier reporting guidance|CVT V-V6 - The benchmark used CONSORT 2010 rather than the current reporting guidance.]]
- [[sysrev/dgraph/caveats/CVT - Narrow journal sample|CVT V-V7 - Trials from a small set of high-impact general medical journals may not represent the wider trial literature.]]
- [[sysrev/dgraph/caveats/CVT - Specific model setup|CVT V-V8 - The findings apply to the tested GPT-5.1 workflow at high reasoning effort, not to other setups.]]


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
| `aliases` | CLM - LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs detect misreporting or deviations in research reports/QUE Q-Q4 - How accurately can LLMs detect outcome misreporting in clinical trial reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs detect misreporting or deviations in research reports/QUE Q-Q9 - How accurately can LLMs detect outcome misreporting in clinical trial reports]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-2005-7785-8930-279f85bd8c69 |
| `draftID` | C-C3 |
| `title` | LLM workflows can sometimes judge trial outcome misreporting more accurately than human reviewers. |
| `summary` | Adjudicators sometimes judged RegCheck’s call more accurate than the original COMPare call. This does not establish that RegCheck outperforms human reviewers overall. |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/clm; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 331 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |

</details>
