---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The study did not report precision or F1 scores for the appraisal scales with multiple rating categories."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Gemini led on overall ROBIS accuracy|EVD E-F1 · Gemini led on overall ROBIS accuracy]]"
  - "[[sysrev/dgraph/evidence/EVD - ChatGPT ranked second on overall ROBIS accuracy|EVD E-F2 · ChatGPT ranked second on overall ROBIS accuracy]]"
  - "[[sysrev/dgraph/evidence/EVD - DeepSeek tied Gemini on two ROBIS domains|EVD E-F3 · DeepSeek tied Gemini on two ROBIS domains]]"
  - "[[sysrev/dgraph/evidence/EVD - QWEN matched no overall ROBIS ratings|EVD E-F4 · QWEN matched no overall ROBIS ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Gemini tied for highest confidence-rating accuracy|EVD E-F9 · Gemini tied for highest confidence-rating accuracy]]"
  - "[[sysrev/dgraph/evidence/EVD - QWEN shared the highest confidence-rating accuracy|EVD E-F10 · QWEN shared the highest confidence-rating accuracy]]"
  - "[[sysrev/dgraph/evidence/EVD - ChatGPT trailed both leaders on confidence|EVD E-F11 · ChatGPT trailed both leaders on confidence]]"
  - "[[sysrev/dgraph/evidence/EVD - DeepSeek scored better on individual items|EVD E-F12 · DeepSeek scored better on individual items]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d59-763b-7767-a01e-f982383c24b0
draftID: V-V5
title: "Limited accuracy measures"
summary: "Limited accuracy measures. The paper did not report precision or F1, a measure that combines precision and recall (Methods, p. 1472)."
source: "[[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]"
citekey: foreroAutomatedAnalysesRisk2025
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/cvt"
  - "paper/foreroAutomatedAnalysesRisk2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/partial"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/moderate"
page: "1472"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 64pct
---

## Source

[[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025|Forero et al. 2025]]

### Caveat

The study did not report precision or F1 scores for the appraisal scales with multiple rating categories.

### Supporting Quote

> [!info] Quotes
>
> "As the results for ROBIS and AMSTAR 2 involve several categories, we did not use analyses traditionally based on dichotomic responses, such as precision or F1 scores.29"<span class="cite" data-cite="Forero et al., 2025, p. 1472, Methods">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1472
> **Caption:** The quote from Forero et al., 2025, p. 1472, Methods, highlighted on the page.
>
> ![[foreroAutomatedAnalysesRisk2025-cvt-V-V5-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Gemini led on overall ROBIS accuracy|EVD E-F1 · Gemini led on overall ROBIS accuracy]]: The ROBIS accuracy result has no accompanying precision or F1 score
- [[sysrev/dgraph/evidence/EVD - ChatGPT ranked second on overall ROBIS accuracy|EVD E-F2 · ChatGPT ranked second on overall ROBIS accuracy]]: The ROBIS accuracy result has no accompanying precision or F1 score
- [[sysrev/dgraph/evidence/EVD - DeepSeek tied Gemini on two ROBIS domains|EVD E-F3 · DeepSeek tied Gemini on two ROBIS domains]]: The ROBIS accuracy result has no accompanying precision or F1 score
- [[sysrev/dgraph/evidence/EVD - QWEN matched no overall ROBIS ratings|EVD E-F4 · QWEN matched no overall ROBIS ratings]]: The ROBIS accuracy result has no accompanying precision or F1 score
- [[sysrev/dgraph/evidence/EVD - Gemini tied for highest confidence-rating accuracy|EVD E-F9 · Gemini tied for highest confidence-rating accuracy]]: The AMSTAR 2 accuracy result has no accompanying precision or F1 score
- [[sysrev/dgraph/evidence/EVD - QWEN shared the highest confidence-rating accuracy|EVD E-F10 · QWEN shared the highest confidence-rating accuracy]]: The AMSTAR 2 accuracy result has no accompanying precision or F1 score
- [[sysrev/dgraph/evidence/EVD - ChatGPT trailed both leaders on confidence|EVD E-F11 · ChatGPT trailed both leaders on confidence]]: The AMSTAR 2 accuracy result has no accompanying precision or F1 score
- [[sysrev/dgraph/evidence/EVD - DeepSeek scored better on individual items|EVD E-F12 · DeepSeek scored better on individual items]]: The AMSTAR 2 accuracy result has no accompanying precision or F1 score


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/4f0b91e47766.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/35e21b30e832.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/4d10ff9c9ad8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/cde559cd220c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/fdfe5b71a4fe.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/10e14b20349d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/21f2de71cc4c.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/68209e928b04.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/5c75ce051e19.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/911929dfd04b.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/096379d4294e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/c97008213f6c.txt` |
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
| `aliases` | CVT - The study did not report precision or F1 scores for the appraisal scales with multiple rating categories. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Gemini led on overall ROBIS accuracy/EVD E-F1 · Gemini led on overall ROBIS accuracy]]; [[sysrev/dgraph/evidence/EVD - ChatGPT ranked second on overall ROBIS accuracy/EVD E-F2 · ChatGPT ranked second on overall ROBIS accuracy]]; [[sysrev/dgraph/evidence/EVD - DeepSeek tied Gemini on two ROBIS domains/EVD E-F3 · DeepSeek tied Gemini on two ROBIS domains]]; [[sysrev/dgraph/evidence/EVD - QWEN matched no overall ROBIS ratings/EVD E-F4 · QWEN matched no overall ROBIS ratings]]; [[sysrev/dgraph/evidence/EVD - Gemini tied for highest confidence-rating accuracy/EVD E-F9 · Gemini tied for highest confidence-rating accuracy]]; [[sysrev/dgraph/evidence/EVD - QWEN shared the highest confidence-rating accuracy/EVD E-F10 · QWEN shared the highest confidence-rating accuracy]]; [[sysrev/dgraph/evidence/EVD - ChatGPT trailed both leaders on confidence/EVD E-F11 · ChatGPT trailed both leaders on confidence]]; [[sysrev/dgraph/evidence/EVD - DeepSeek scored better on individual items/EVD E-F12 · DeepSeek scored better on individual items]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d59-763b-7767-a01e-f982383c24b0 |
| `draftID` | V-V5 |
| `title` | Limited accuracy measures |
| `summary` | Limited accuracy measures. The paper did not report precision or F1, a measure that combines precision and recall (Methods, p. 1472). |
| `source` | [[sysrev/dgraph/source/foreroAutomatedAnalysesRisk2025/Forero et al. 2025]] |
| `citekey` | foreroAutomatedAnalysesRisk2025 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/cvt; paper/foreroAutomatedAnalysesRisk2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 1472 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 64pct |

</details>
