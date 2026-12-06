---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs assess risk of bias in environmental health research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How well can LLMs reproduce expert risk-of-bias judgments for environmental health research reports]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d55-e6e6-7f2b-b1b2-2f8b80f9be94
draftID: C-C4
title: "Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments."
summary: "Full-report retrieval produced higher exact agreement for GPT-5-mini, but little change in directional agreement. The authors did not take the secondary analysis as evidence that models could appraise reports independently."
source: "[[sysrev/dgraph/source/adamLargeLanguageModel2026|Adam et al. 2026]]"
citekey: adamLargeLanguageModel2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/clm"
  - "paper/adamLargeLanguageModel2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "7"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L4-M5-H2
tripod_llm_pct: 88pct
---

## Claim

Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/adamLargeLanguageModel2026|Adam et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "The moderate performance on this specific task suggests that LLMs may not yet be ready to perform the broader task of completing the full RoB assessment independently, which is corroborated by the lack of significant improvement when the LLM was given the entire PDF."<span class="cite" data-cite="Adam et al., 2026, p. 7, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Adam et al., 2026, p. 7, Discussion, highlighted on the page.
>
> ![[adamLargeLanguageModel2026-clm-C-C4-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Model-selected passages yielded higher exact agreement|EVD E-F23 · Model-selected passages yielded higher exact agreement]]: Exact agreement after model retrieval shows how closely full-text appraisal matched expert labels
- [[sysrev/dgraph/evidence/EVD - Directional agreement changed little after retrieval|EVD E-F24 · Directional agreement changed little after retrieval]]: Directional agreement after model retrieval shows how closely full-text appraisal matched the experts' risk direction

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs assess risk of bias in environmental health research reports]]: The claim states whether access to full research reports meaningfully improves appraisal accuracy
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - How well can LLMs reproduce expert risk-of-bias judgments for environmental health research reports]]: The claim addresses whether models match expert judgments better when they find their own evidence

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Narrow study sample|CVT V-V1 - A single systematic review of observational PFAS studies limits generalization to other topics and study designs.]]
- [[sysrev/dgraph/caveats/CVT - Few higher-risk cases|CVT V-V3 - The benchmark was dominated by low-risk ratings and included no high-risk ratings, limiting what agreement scores show about harder cases.]]
- [[sysrev/dgraph/caveats/CVT - Possible training overlap|CVT V-V4 - The study could not rule out GPT-5-mini reproducing ratings from its training data.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/64ddd65118be.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/7a9e01c6dd31.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/8d3e98463b1b.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | hash `n/a` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/48413d4272a5.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/3047b225a8ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/ffb5fdf84bf9.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/35a8d03fdbf8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/8d487ffe5a11.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/7e2b52f60610.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/fdc79a3a585e.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 10:58 | `caption-verify-v1.md` (not in a git repository) | `responses/b9bb7fb92e35.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-06_o5b-h2a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs assess risk of bias in environmental health research reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - How well can LLMs reproduce expert risk-of-bias judgments for environmental health research reports]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d55-e6e6-7f2b-b1b2-2f8b80f9be94 |
| `draftID` | C-C4 |
| `title` | Giving LLMs full research reports instead of selected passages does not substantially improve risk-of-bias judgments. |
| `summary` | Full-report retrieval produced higher exact agreement for GPT-5-mini, but little change in directional agreement. The authors did not take the secondary analysis as evidence that models could appraise reports independently. |
| `source` | [[sysrev/dgraph/source/adamLargeLanguageModel2026/Adam et al. 2026]] |
| `citekey` | adamLargeLanguageModel2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/clm; paper/adamLargeLanguageModel2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed |
| `page` | 7 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L4-M5-H2 |
| `tripod_llm_pct` | 88pct |

</details>
