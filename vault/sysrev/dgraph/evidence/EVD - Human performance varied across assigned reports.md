---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Seven human reviewers varied in appraising mediation research reports against expert consensus, and the best reviewer did worse on linearity tests (average accuracy 97.7%; average F1 score 89.3% vs. 0.17 for linearity)."
evd_tier: secondary
evd_tier_reason: "Characterizes substantial variation among human reviewers to contextualize the average and best-human benchmarks."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-68dd-7780-b746-590a943f7319
draftID: E-F14
title: "Human performance varied across assigned reports"
summary: "Human performance varied across assigned reports. The top reviewer averaged 97.7% accuracy and 89.3% F1 across mediation checks, versus 88.8% accuracy and 57.1% F1 for individual reviewers on average (Results, p. -21). Reviewers assessed different sets and numbers of reports."
source: "[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]"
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
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.91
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

[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]

## Evidence

Seven human reviewers varied in appraising mediation research reports against expert consensus, and the best reviewer did worse on linearity tests (average accuracy 97.7%; average F1 score 89.3% vs. 0.17 for linearity).

> "Moreover, human performance also varied substantially across reviewers: the top-performing reviewer achieved near-perfect performance on almost all criteria, with an average accuracy of 97.7% and F1 of 89.3%, except for linearity tests, where the F1 fell to 0.17." (Zhang et al. Not reported, p. 7, Results)

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Zhang et al. Not reported, p. 7, Results, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-evd-E-F14-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Pre-reconciliation human accuracy, F1, precision, and recall across 14 criteria..
>
> **Outcome measured:** accuracy: Average accuracy (top-performing human reviewer) = 97.7 % (PDF page 7); accuracy: Average F1 (top-performing human reviewer) = 89.3 % (PDF page 7); accuracy: Linearity tests F1 (top-performing human reviewer) = 0.17 proportion (PDF page 7).
>
> **Index test (AI system):** Not applicable (human benchmark analysis)..

### How?

> **Reference test:** Final reconciled expert consensus labels from Stuart et al. [7]..

### When?

> **Timeframe:** Articles published 2013–2018; human evaluations originally conducted in Stuart et al. [7] (published 2021)..

### Who?

> **Population:** 180 full-text mediation analysis articles published 2013–2018 in 15 top psychiatry and psychology journals..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of human reviewers | 7 | reviewers | 22 |
| Top human reviewer average accuracy | 97.7 | % | 7 |
| Top human reviewer average F1 | 89.3 | % | 7 |
| Top human reviewer linearity F1 | 0.17 | proportion | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Expert consensus may be hard to obtain|CVT V-V3 - The comparison required expert consensus labels, which are rarely available in routine methods reviews.]]: The individual reviewer scores depend on access to the reconciled labels
- [[sysrev/dgraph/caveats/CVT - The human comparison was not independent|CVT V-V7 - The reconciled reference labels could miss a problem if both reviewers overlooked it.]]: A reviewer’s agreement with consensus cannot reveal errors that both reviewers missed

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]: The strongest reviewer’s results show how high the human benchmark was and where even that reviewer struggled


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
| `aliases` | EVD - Seven human reviewers varied in appraising mediation research reports against expert consensus, and the best reviewer did worse on linearity tests (average accuracy 97.7%; average F1 score 89.3% vs. 0.17 for linearity). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Characterizes substantial variation among human reviewers to contextualize the average and best-human benchmarks. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods/CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-68dd-7780-b746-590a943f7319 |
| `draftID` | E-F14 |
| `title` | Human performance varied across assigned reports |
| `summary` | Human performance varied across assigned reports. The top reviewer averaged 97.7% accuracy and 89.3% F1 across mediation checks, versus 88.8% accuracy and 57.1% F1 for individual reviewers on average (Results, p. -21). Reviewers assessed different sets and numbers of reports. |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.91 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
