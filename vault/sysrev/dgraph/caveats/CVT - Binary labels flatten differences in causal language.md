---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Binary reference labels forced graded scientific claims into causal or non-causal categories."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Gemini led with the basic prompt|EVD E-F1 · Gemini led with the basic prompt]]"
  - "[[sysrev/dgraph/evidence/EVD - Models scored higher on causal conclusions|EVD E-F6 · Models scored higher on causal conclusions]]"
  - "[[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]]"
  - "[[sysrev/dgraph/evidence/EVD - SciBERT led when given human-written conclusions|EVD E-F15 · SciBERT led when given human-written conclusions]]"
  - "[[sysrev/dgraph/evidence/EVD - Human annotators did not always agree|EVD E-F22 · Human annotators did not always agree]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-fe87-7fe3-afd1-833567620f3e
draftID: V-V2
title: "Binary labels flatten differences in causal language"
summary: "Binary labels flatten differences in causal language. Agreement with the reference does not show that the model can judge how strongly authors imply causation."
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/cvt"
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

## Source

[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

### Caveat

Binary reference labels forced graded scientific claims into causal or non-causal categories.

### Supporting Quote

> [!info] Quotes
>
> "Our binary causal/non-causal scheme, which aims to support consistent evaluation across disciplines, does not capture the graded nature of scientific causal claims (Yu et al., 2019), representing an important direction for future work."<span class="cite" data-cite="Ko et al., 2026, p. 12600, Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12600
> **Caption:** The quote from Ko et al., 2026, p. 12600, Limitations, highlighted on the page.
>
> ![[koCanLLMsReliably2026-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Gemini led with the basic prompt|EVD E-F1 · Gemini led with the basic prompt]]: Overall scores measure agreement with binary labels, not judgment of how strongly a conclusion implies causation
- [[sysrev/dgraph/evidence/EVD - Models scored higher on causal conclusions|EVD E-F6 · Models scored higher on causal conclusions]]: A counted error can reflect a borderline claim that the labels force into one class
- [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]]: A false positive can be a claim that suggests causation but does not meet the binary standard
- [[sysrev/dgraph/evidence/EVD - SciBERT led when given human-written conclusions|EVD E-F15 · SciBERT led when given human-written conclusions]]: The classifier comparison does not test whether systems can distinguish degrees of causal meaning
- [[sysrev/dgraph/evidence/EVD - Human annotators did not always agree|EVD E-F22 · Human annotators did not always agree]]: Human agreement reflects choices between binary labels, not agreement on degrees of causal meaning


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
| `aliases` | CVT - Binary reference labels forced graded scientific claims into causal or non-causal categories. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Gemini led with the basic prompt/EVD E-F1 · Gemini led with the basic prompt]]; [[sysrev/dgraph/evidence/EVD - Models scored higher on causal conclusions/EVD E-F6 · Models scored higher on causal conclusions]]; [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates/EVD E-F7 · False alarms occurred at higher rates]]; [[sysrev/dgraph/evidence/EVD - SciBERT led when given human-written conclusions/EVD E-F15 · SciBERT led when given human-written conclusions]]; [[sysrev/dgraph/evidence/EVD - Human annotators did not always agree/EVD E-F22 · Human annotators did not always agree]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-fe87-7fe3-afd1-833567620f3e |
| `draftID` | V-V2 |
| `title` | Binary labels flatten differences in causal language |
| `summary` | Binary labels flatten differences in causal language. Agreement with the reference does not show that the model can judge how strongly authors imply causation. |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/cvt; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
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
