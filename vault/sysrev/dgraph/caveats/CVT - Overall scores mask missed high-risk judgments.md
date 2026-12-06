---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Both models struggled to distinguish some concern from high risk, even with post-hoc prompt refinement."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings|EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks|EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]]"
  - "[[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]]"
  - "[[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]]"
  - "[[sysrev/dgraph/evidence/EVD - Models matched human low-risk ratings most often|EVD E-F18 · Models matched human low-risk ratings most often]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d57-c4ec-70b5-9714-7aacb4ea3222
draftID: V-V1
title: "Overall scores mask missed high-risk judgments"
summary: "Overall scores mask missed high-risk judgments. Combining the elevated categories does not test whether models can tell them apart."
source: "[[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]"
citekey: chengHeadToHeadEvaluationLarge2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/cvt"
  - "paper/chengHeadToHeadEvaluationLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "1"
check_detail_check: "minor (supported, partly; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 80pct
---

## Source

[[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026|Cheng et al. 2026]]

### Caveat

Both models struggled to distinguish some concern from high risk, even with post-hoc prompt refinement.

### Supporting Quote

> [!info] Quotes
>
> "However, both models showed limited ability to reliably distinguish “Some concerns” from “High risk” judgments, and performance depended on post-hoc chain-of-thought prompt optimization."<span class="cite" data-cite="Cheng et al., 2026, p. 1, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Cheng et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[chengHeadToHeadEvaluationLarge2026-cvt-V-V1-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings|EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]]: DeepSeek-R1's binary accuracy does not test whether it can separate some concern from high risk
- [[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks|EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]]: ChatGPT-5's binary accuracy does not test whether it can separate some concern from high risk
- [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale|EVD E-F7 · DeepSeek-R1 improved across the full rating scale]]: DeepSeek-R1's overall ternary accuracy hides difficulty distinguishing the two elevated risk categories
- [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale|EVD E-F8 · ChatGPT-5 improved across the full rating scale]]: ChatGPT-5's overall ternary accuracy hides difficulty distinguishing the two elevated risk categories
- [[sysrev/dgraph/evidence/EVD - Models matched human low-risk ratings most often|EVD E-F18 · Models matched human low-risk ratings most often]]: The uneven class scores show that strong low-risk performance does not extend to high risk


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/95b0715a9c85.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/dae59d2c3d10.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/d880cc98e93d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/855a928f9adc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/76c0e609db65.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/c8fdeb748bdb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/314a02fed8b6.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/57f56a957955.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d62f11671efc.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/ff6bd1041228.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/aefb668b1103.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:28 | `caption-verify-v1.md` (not in a git repository) | `responses/b7d7d58879fd.txt` |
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
| `aliases` | CVT - Both models struggled to distinguish some concern from high risk, even with post-hoc prompt refinement. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 matched more binary domain ratings/EVD E-F3 · DeepSeek-R1 matched more binary domain ratings]]; [[sysrev/dgraph/evidence/EVD - ChatGPT-5 matched more ratings but missed more risks/EVD E-F4 · ChatGPT-5 matched more ratings but missed more risks]]; [[sysrev/dgraph/evidence/EVD - DeepSeek-R1 improved across the full rating scale/EVD E-F7 · DeepSeek-R1 improved across the full rating scale]]; [[sysrev/dgraph/evidence/EVD - ChatGPT-5 improved across the full rating scale/EVD E-F8 · ChatGPT-5 improved across the full rating scale]]; [[sysrev/dgraph/evidence/EVD - Models matched human low-risk ratings most often/EVD E-F18 · Models matched human low-risk ratings most often]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d57-c4ec-70b5-9714-7aacb4ea3222 |
| `draftID` | V-V1 |
| `title` | Overall scores mask missed high-risk judgments |
| `summary` | Overall scores mask missed high-risk judgments. Combining the elevated categories does not test whether models can tell them apart. |
| `source` | [[sysrev/dgraph/source/chengHeadToHeadEvaluationLarge2026/Cheng et al. 2026]] |
| `citekey` | chengHeadToHeadEvaluationLarge2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/cvt; paper/chengHeadToHeadEvaluationLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 1 |
| `check_detail_check` | minor (supported, partly; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 80pct |

</details>
