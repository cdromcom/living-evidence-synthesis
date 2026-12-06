---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Training-data bias can skew GAR evaluations against some research fields or authors."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - The model judge ranked GAR first|EVD E-F1 · The model judge ranked GAR first]]"
  - "[[sysrev/dgraph/evidence/EVD - Human judges gave GAR a narrow lead|EVD E-F3 · Human judges gave GAR a narrow lead]]"
  - "[[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction|EVD E-F4 · A fixed cutoff improved acceptance prediction]]"
  - "[[sysrev/dgraph/evidence/EVD - The NeurIPS result depended on the metric|EVD E-F5 · The NeurIPS result depended on the metric]]"
  - "[[sysrev/dgraph/evidence/EVD - Cutoff GAR led on both ICLR metrics|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]"
  - "[[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores|EVD E-F7 · The cutoff raised ICLR acceptance scores]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22515-64ae-78c3-9714-5fa3a7937585
draftID: V-V2
title: "Fairness was not tested directly"
summary: "Fairness was not tested directly. Training data could skew how GAR treats fields or authors."
source: "[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]"
citekey: bougieGenerativeAdversarialReviews2024a
run_id: 2026-11-27_batch02
tags:
  - "dg/cvt"
  - "paper/bougieGenerativeAdversarialReviews2024a"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/high-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/not-addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "18"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M5-H5
tripod_llm_pct: 47pct
---

## Source

[[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a|Bougie and Watanabe 2024]]

### Caveat

Training-data bias can skew GAR evaluations against some research fields or authors.

### Supporting Quote

> [!info] Quotes
>
> "Despite efforts to reduce bias, AI models like GAR are not immune to inherent biases present in training data, which can impact the evaluation process and potentially disadvantage certain research fields or authors Gallegos et al. (2024)."<span class="cite" data-cite="Bougie and Watanabe, 2024, p. 18, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 18
> **Caption:** The quote from Bougie and Watanabe, 2024, p. 18, Discussion, highlighted on the page.
>
> ![[bougieGenerativeAdversarialReviews2024a-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - The model judge ranked GAR first|EVD E-F1 · The model judge ranked GAR first]]
- [[sysrev/dgraph/evidence/EVD - Human judges gave GAR a narrow lead|EVD E-F3 · Human judges gave GAR a narrow lead]]
- [[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction|EVD E-F4 · A fixed cutoff improved acceptance prediction]]
- [[sysrev/dgraph/evidence/EVD - The NeurIPS result depended on the metric|EVD E-F5 · The NeurIPS result depended on the metric]]
- [[sysrev/dgraph/evidence/EVD - Cutoff GAR led on both ICLR metrics|EVD E-F6 · Cutoff GAR led on both ICLR metrics]]
- [[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores|EVD E-F7 · The cutoff raised ICLR acceptance scores]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/6465968d0d6e.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 07:20 | `picost-v7.md` (not in a git repository) | `responses/153bc194ee7b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 07:37 | `recheck-v2.md` (not in a git repository) | `responses/0aa7be47c55d.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 07:40 | `adjudicate-v2.md` (not in a git repository) | `responses/3da311431d50.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/6a98dafeff13.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 07:43 | `draft-nodes-v4.md` (not in a git repository) | `responses/25b24ce2a09f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 07:46 | `draft-nodes-v4.md` (not in a git repository) | `responses/917527a7eea5.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-11-28 07:49 | `draft-nodes-v4.md` (not in a git repository) | `responses/c77c3721d187.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - Training-data bias can skew GAR evaluations against some research fields or authors. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - The model judge ranked GAR first/EVD E-F1 · The model judge ranked GAR first]]; [[sysrev/dgraph/evidence/EVD - Human judges gave GAR a narrow lead/EVD E-F3 · Human judges gave GAR a narrow lead]]; [[sysrev/dgraph/evidence/EVD - A fixed cutoff improved acceptance prediction/EVD E-F4 · A fixed cutoff improved acceptance prediction]]; [[sysrev/dgraph/evidence/EVD - The NeurIPS result depended on the metric/EVD E-F5 · The NeurIPS result depended on the metric]]; [[sysrev/dgraph/evidence/EVD - Cutoff GAR led on both ICLR metrics/EVD E-F6 · Cutoff GAR led on both ICLR metrics]]; [[sysrev/dgraph/evidence/EVD - The cutoff raised ICLR acceptance scores/EVD E-F7 · The cutoff raised ICLR acceptance scores]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22515-64ae-78c3-9714-5fa3a7937585 |
| `draftID` | V-V2 |
| `title` | Fairness was not tested directly |
| `summary` | Fairness was not tested directly. Training data could skew how GAR treats fields or authors. |
| `source` | [[sysrev/dgraph/source/bougieGenerativeAdversarialReviews2024a/Bougie and Watanabe 2024]] |
| `citekey` | bougieGenerativeAdversarialReviews2024a |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/cvt; paper/bougieGenerativeAdversarialReviews2024a; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/high-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed |
| `page` | 18 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M5-H5 |
| `tripod_llm_pct` | 47pct |

</details>
