---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can match average human reviewers at extracting straightforward details about research methods."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs evaluate research reports' methodological rigor]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-786c-71f9-9441-dbe32c63a44c
draftID: C-C1
title: "LLMs can match average human reviewers at extracting straightforward details about research methods."
summary: "On this benchmark, models came close to human reviewers on straightforward extraction, especially identifying whether the exposure was randomized. The comparison does not establish equal performance across methods checks."
source: "[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]"
citekey: zhangLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/clm"
  - "paper/zhangLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/not-addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "-17"
check_detail_check: "minor (partly, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 57pct
---

## Claim

LLMs can match average human reviewers at extracting straightforward details about research methods.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our study demonstrates that as of September 2025, state-of-the-art LLMs can match average human reviewers in extracting straightforward methodological information from systematic reviews." (Zhang et al. Not reported, p. -17, Conclusions)

> [!grounding]- Grounding screenshot: quote, p. -17
> **Caption:** The quote from Zhang et al. Not reported, p. -17, Conclusions, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric|EVD E-F1 · Overall scores depended on the metric]]: The overall comparison sets the human baseline for interpreting performance on simpler criteria
- [[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization|EVD E-F3 · Models came close on exposure randomization]]: The comparison on straightforward criteria supports parity with average reviewers on explicit details
- [[sysrev/dgraph/evidence/EVD - Reasoning models did better on timing|EVD E-F4 · Reasoning models did better on timing]]: The causal mediation result helps define the boundary of the claim about straightforward extraction
- [[sysrev/dgraph/evidence/EVD - Baseline adjustment was easier to identify|EVD E-F5 · Baseline adjustment was easier to identify]]: The criterion-level comparison helps show which details models can extract as well as people

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables|EVD E-F7 · Models overcalled adjustment for post-exposure variables]]: Performance on an individual criterion helps show why parity should be judged criterion by criterion
- [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests|EVD E-F8 · High accuracy hid missed linearity tests]]: Weak detection on difficult criteria limits the parity claim to straightforward extraction
- [[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer|EVD E-F9 · Interaction checks favored the top reviewer]]: Performance on harder judgments shows why parity on simple extraction does not imply parity across the appraisal
- [[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult|EVD E-F11 · Assumption and sensitivity checks remained difficult]]: Criterion-level errors help distinguish simple extraction from assessments that still challenge models

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]: The claim identifies where LLMs can reach the average human reviewer’s performance
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How accurately can LLMs evaluate research reports' methodological rigor]]: The claim limits human-level performance to straightforward details about methods

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Narrow research domain|CVT V-V1 - The benchmark covered mediation analysis in psychiatry and psychology, so the results may not generalize to other methods.]]
- [[sysrev/dgraph/caveats/CVT - Binary labels are not full appraisals|CVT V-V2 - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.]]
- [[sysrev/dgraph/caveats/CVT - Expert consensus may be hard to obtain|CVT V-V3 - The comparison required expert consensus labels, which are rarely available in routine methods reviews.]]
- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]
- [[sysrev/dgraph/caveats/CVT - Unequal repetition across models|CVT V-V5 - GPT-5 results came from single runs rather than averages across repeated runs like the other models.]]
- [[sysrev/dgraph/caveats/CVT - No human confidence rankings|CVT V-V6 - Reviewers gave no continuous confidence scores, so their judgments could not be compared with models using AUC or PR-AUC.]]
- [[sysrev/dgraph/caveats/CVT - The human comparison was not independent|CVT V-V7 - The reconciled reference labels could miss a problem if both reviewers overlooked it.]]
- [[sysrev/dgraph/caveats/CVT - Model comparisons do not isolate reasoning|CVT V-V8 - The benchmark did not isolate whether reasoning architecture itself improved methods appraisal.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/808d909f1712.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/826cd9d84914.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/5050d076e321.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/00201cbc685c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/8d8bd64a4e58.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0990fc243d1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/b19d53222d65.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/4b1ceb619209.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f59cac057ec7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/2f1054e1da10.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/0b6bdb4b65cb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/31b84b322a06.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLMs can match average human reviewers at extracting straightforward details about research methods. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs evaluate research reports' methodological rigor]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How accurately can LLMs evaluate research reports' methodological rigor]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-786c-71f9-9441-dbe32c63a44c |
| `draftID` | C-C1 |
| `title` | LLMs can match average human reviewers at extracting straightforward details about research methods. |
| `summary` | On this benchmark, models came close to human reviewers on straightforward extraction, especially identifying whether the exposure was randomized. The comparison does not establish equal performance across methods checks. |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/clm; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | -17 |
| `check_detail_check` | minor (partly, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |

</details>
