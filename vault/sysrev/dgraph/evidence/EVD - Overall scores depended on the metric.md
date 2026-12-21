---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 and GPT-o3 appraised 180 mediation research reports from psychiatry and psychology journals on 14 criteria, scoring higher on F1 but lower on accuracy than individual human reviewers (F1 score: 64.0% vs. 57.1%; accuracy: 87.5% vs. 88.8%)."
evd_tier: primary
evd_tier_reason: "Directly compares overall LLM accuracy and F1 against individual human reviewers across all 14 criteria."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-512c-7eab-a771-6496c41ff79a
draftID: E-F1
title: "Overall scores depended on the metric"
summary: "Overall scores depended on the metric. Across 14 mediation checks, GPT-5 and GPT-o3 averaged 87.5% accuracy versus 88.8% for individual reviewers before reconciliation (Results, p. 7). On those same checks, model F1 was 64.0% versus 57.1% for the reviewers, with both groups scored against expert consensus (Results, p. 7)."
source: "[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. 2026]]"
citekey: zhangLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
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
  - "task/risk-of-bias-and-critical-appraisal"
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
page: "7"
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.93
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 57pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. 2026]]

## Evidence

GPT-5 and GPT-o3 appraised 180 mediation research reports from psychiatry and psychology journals on 14 criteria, scoring higher on F1 but lower on accuracy than individual human reviewers (F1 score: 64.0% vs. 57.1%; accuracy: 87.5% vs. 88.8%).

> "Advanced reasoning LLMs (GPT-5 and GPT-o3) achieved comparable performances, which achieved 87.5% accuracy and 64.0% F1." (Zhang et al. 2026, p. 7, Results)

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Zhang et al. 2026, p. 7, Results, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Adherence to 14 binary mediation analysis methodological quality criteria..
>
> **Outcome measured:** accuracy: Accuracy (GPT-5 and GPT-o3 average) = 87.5 % (PDF page 7); accuracy: F1 score (GPT-5 and GPT-o3 average) = 64.0 % (PDF page 7); accuracy: Accuracy (individual human reviewers average) = 88.8 % (PDF page 7); accuracy: F1 score (individual human reviewers average) = 57.1 % (PDF page 7).
>
> **Index test (AI system):** Advanced reasoning LLMs (GPT-5 single run, GPT-o3 5-run average, T=1.0, chain-of-thought enabled)..

### How?

> **Reference test:** Final consensus gold-standard labels from paired human experts in Stuart et al. [7]; individual pre-reconciliation human reviewers..

### When?

> **Timeframe:** Articles published 2013–2018; LLMs evaluated as of September 2025 (exact model version dates not reported)..

### Who?

> **Population:** 180 full-text mediation analysis articles published 2013–2018 in 15 top psychiatry and psychology journals..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of methodological criteria | 14 | criteria | 7 |
| Number of full-text articles | 180 | articles | 7 |
| Average accuracy of GPT-5 and GPT-o3 | 87.5 | % | 7 |
| Average F1 of GPT-5 and GPT-o3 | 64.0 | % | 7 |
| Average accuracy of individual human reviewers | 88.8 | % | 7 |
| Average F1 of individual human reviewers | 57.1 | % | 7 |

## Caveats

> [!info] Caveats applying to this evidence

#### Scope and generalizability

- [[sysrev/dgraph/caveats/CVT - Narrow research domain|CVT V-V1 - The benchmark covered mediation analysis in psychiatry and psychology, so the results may not generalize to other methods.]]: The overall comparison does not establish performance in other methodological domains

- [[sysrev/dgraph/caveats/CVT - Binary labels are not full appraisals|CVT V-V2 - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.]]: The overall scores measure label agreement, not the quality of a written appraisal

#### Reference label issues

- [[sysrev/dgraph/caveats/CVT - Expert consensus may be hard to obtain|CVT V-V3 - The comparison required expert consensus labels, which are rarely available in routine methods reviews.]]: Repeating the overall comparison requires a reference standard that routine review may lack

- [[sysrev/dgraph/caveats/CVT - The human comparison was not independent|CVT V-V7 - The reconciled reference labels could miss a problem if both reviewers overlooked it.]]: Model and human accuracy both depend on the consensus not overlooking problems

#### Evaluation design limits

- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]: Overall accuracy can be driven by correct predictions of the common class

- [[sysrev/dgraph/caveats/CVT - Unequal repetition across models|CVT V-V5 - GPT-5 results came from single runs rather than averages across repeated runs like the other models.]]: The models’ overall scores were not based on the same amount of repetition

- [[sysrev/dgraph/caveats/CVT - Model comparisons do not isolate reasoning|CVT V-V8 - The benchmark did not isolate whether reasoning architecture itself improved methods appraisal.]]: Overall differences between models cannot be attributed to their reasoning architectures alone

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]: The overall comparison sets the human baseline for interpreting performance on simpler criteria

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]: The overall benchmark compares model performance with the human reviewer baseline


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
| `aliases` | EVD - GPT-5 and GPT-o3 appraised 180 mediation research reports from psychiatry and psychology journals on 14 criteria, scoring higher on F1 but lower on accuracy than individual human reviewers (F1 score: 64.0% vs. 57.1%; accuracy: 87.5% vs. 88.8%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares overall LLM accuracy and F1 against individual human reviewers across all 14 criteria. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods/CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods/CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-512c-7eab-a771-6496c41ff79a |
| `draftID` | E-F1 |
| `title` | Overall scores depended on the metric |
| `summary` | Overall scores depended on the metric. Across 14 mediation checks, GPT-5 and GPT-o3 averaged 87.5% accuracy versus 88.8% for individual reviewers before reconciliation (Results, p. 7). On those same checks, model F1 was 64.0% versus 57.1% for the reviewers, with both groups scored against expert consensus (Results, p. 7). |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. 2026]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 7 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
