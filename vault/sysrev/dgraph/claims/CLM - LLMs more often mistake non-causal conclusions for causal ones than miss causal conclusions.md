---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal|QUE Q-Q1 - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal]]"
  - "[[sysrev/dgraph/questions/QUE - How reliably can LLMs identify causal conclusions in research reports|QUE Q-Q2 - How reliably can LLMs identify causal conclusions in research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How do proprietary and open-weight LLMs compare at identifying causal conclusions|QUE Q-Q3 - How do proprietary and open-weight LLMs compare at identifying causal conclusions]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f6ca-7117-b4e5-b477fb45e4e2
draftID: C-C1
title: "LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions."
summary: "With Basic prompting, every tested model mislabeled non-causal conclusions at a higher rate than it missed causal conclusions. This pattern occurred in both proprietary and open-weight models."
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/clm"
  - "paper/koCanLLMsReliably2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "12600"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
---

## Claim

LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "All eight models systematically produce false-positive causal predictions, misclassifying non-causal conclusions more frequently than missing true causal ones."<span class="cite" data-cite="Ko et al., 2026, p. 12600, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12600
> **Caption:** The quote from Ko et al., 2026, p. 12600, Discussion, highlighted on the page.
>
> ![[koCanLLMsReliably2026-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Models scored higher on causal conclusions|EVD E-F6 · Models scored higher on causal conclusions]]: Comparing errors on causal and non-causal conclusions shows which kind of mistake is more common
- [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]]: False-positive rates across models show that overcalling causality is not confined to one model

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal|QUE Q-Q1 - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal]]: The claim explains which kind of error is more common when models label abstract conclusions
- [[sysrev/dgraph/questions/QUE - How reliably can LLMs identify causal conclusions in research reports|QUE Q-Q2 - How reliably can LLMs identify causal conclusions in research reports]]: The tendency to overcall causality limits how reliably models can identify causal conclusions
- [[sysrev/dgraph/questions/QUE - How do proprietary and open-weight LLMs compare at identifying causal conclusions|QUE Q-Q3 - How do proprietary and open-weight LLMs compare at identifying causal conclusions]]: The same direction of error occurs across the tested proprietary and open-weight models

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - The study tested abstracts, not full reports|CVT V-V1 - Testing only abstracts left causal reasoning elsewhere in full research reports unevaluated.]]
- [[sysrev/dgraph/caveats/CVT - Binary labels flatten differences in causal language|CVT V-V2 - Binary reference labels forced graded scientific claims into causal or non-causal categories.]]
- [[sysrev/dgraph/caveats/CVT - Hosted models can change|CVT V-V3 - Uncontrolled updates to hosted models limited reproducibility across API versions.]]
- [[sysrev/dgraph/caveats/CVT - Scoring left out refused biomedical abstracts|CVT V-V4 - Excluding biomedical abstracts that Claude Opus 4.6 refused made its scores conditional on API coverage.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/b71f3ae0700b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/d08cc772d965.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/ed6752137920.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/0d631c6a5f6d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2db67a1b23c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/835944e736f7.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/074b8c7b8e70.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/c849d7d73a58.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f55c53a26127.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/e73a8de6c924.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal/QUE Q-Q1 - How accurately can LLMs tell whether the main conclusion of a scientific abstract is causal]]; [[sysrev/dgraph/questions/QUE - How reliably can LLMs identify causal conclusions in research reports/QUE Q-Q2 - How reliably can LLMs identify causal conclusions in research reports]]; [[sysrev/dgraph/questions/QUE - How do proprietary and open-weight LLMs compare at identifying causal conclusions/QUE Q-Q3 - How do proprietary and open-weight LLMs compare at identifying causal conclusions]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f6ca-7117-b4e5-b477fb45e4e2 |
| `draftID` | C-C1 |
| `title` | LLMs more often mistake non-causal conclusions for causal ones than miss causal conclusions. |
| `summary` | With Basic prompting, every tested model mislabeled non-causal conclusions at a higher rate than it missed causal conclusions. This pattern occurred in both proprietary and open-weight models. |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 12600 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |

</details>
