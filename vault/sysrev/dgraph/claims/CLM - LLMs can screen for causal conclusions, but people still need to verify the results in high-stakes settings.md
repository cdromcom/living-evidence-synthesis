---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How reliably can LLMs identify causal conclusions in research reports|QUE Q-Q2 - How reliably can LLMs identify causal conclusions in research reports]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-fb8e-72b9-bbdb-dab7766d4283
draftID: C-C5
title: "LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings."
summary: "The authors recommend using LLMs to screen for causal conclusions, not to replace expert verification in systematic reviews or policy analysis."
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
page: "12601"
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

LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "LLM-based causal extraction should therefore be treated as a screening tool requiring human verification, rather than as a replacement for expert judgment, particularly in high-stakes settings such as systematic reviews and policy analysis."<span class="cite" data-cite="Ko et al., 2026, p. 12601, Ethical Considerations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12601
> **Caption:** The quote from Ko et al., 2026, p. 12601, Ethical Considerations, highlighted on the page.
>
> ![[koCanLLMsReliably2026-clm-C-C5-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]]: False causal labels across models explain why screening results need verification
- [[sysrev/dgraph/evidence/EVD - Self-refinement changed performance in opposite directions|EVD E-F10 · Self-refinement changed performance in opposite directions]]: The trade-off between missed and false causal labels limits what a screening setup can establish
- [[sysrev/dgraph/evidence/EVD - Few-shot prompting corrected some persistent false positives|EVD E-F18 · Few-shot prompting corrected some persistent false positives]]: Persistent false positives show that changing the prompt does not eliminate the need for verification
- [[sysrev/dgraph/evidence/EVD - Removing extraction did not remove false alarms|EVD E-F19 · Removing extraction did not remove false alarms]]: Direct classification still produced false positives, so removing extraction did not remove the need for verification

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How reliably can LLMs identify causal conclusions in research reports|QUE Q-Q2 - How reliably can LLMs identify causal conclusions in research reports]]: The claim distinguishes first-pass screening from reliable standalone judgment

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
| `aliases` | CLM - LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How reliably can LLMs identify causal conclusions in research reports/QUE Q-Q2 - How reliably can LLMs identify causal conclusions in research reports]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-fb8e-72b9-bbdb-dab7766d4283 |
| `draftID` | C-C5 |
| `title` | LLMs can screen for causal conclusions, but people still need to verify the results in high-stakes settings. |
| `summary` | The authors recommend using LLMs to screen for causal conclusions, not to replace expert verification in systematic reviews or policy analysis. |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 12601 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |

</details>
