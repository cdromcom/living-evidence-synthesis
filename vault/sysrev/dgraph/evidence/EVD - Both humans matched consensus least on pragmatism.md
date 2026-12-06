---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Two human raters appraising 112 pediatric surgery systematic reviews and 56 PragMeta trials matched consensus less often on PRECIS-2 than on PRISMA or AMSTAR (accuracy: 75% and 73% vs. 89% and 90% for PRISMA and 89% each for AMSTAR)."
evd_tier: secondary
evd_tier_reason: "Provides baseline individual human rater accuracy against human consensus needed to benchmark all LLM and human–AI results."
answers_QUE:
supports_EVD:
  - "[[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]"
  - "[[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods|EVD E-F2 · Models trailed humans on review methods]]"
  - "[[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism|EVD E-F3 · Models struggled most with trial pragmatism]]"
  - "[[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back|EVD E-F6 · Stricter agreement sent most methods items back]]"
  - "[[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use|EVD E-F7 · Unanimity left few pragmatism ratings to use]]"
  - "[[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items|EVD E-F8 · Human and model agreement filtered reporting items]]"
  - "[[sysrev/dgraph/evidence/EVD - Two methods pairings illustrate the trade-off|EVD E-F9 · Two methods pairings illustrate the trade-off]]"
  - "[[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review|EVD E-F10 · Most trial pragmatism ratings still needed review]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f72-7e3f-8efd-de2121c21b0d
draftID: E-F11
title: "Both humans matched consensus least on pragmatism"
summary: "Both humans matched consensus least on pragmatism. The first and second raters matched PRISMA reporting consensus on 89% and 90% of ratings, respectively, and both reached 89% on AMSTAR methods (Section 3.1.1, p. 5). On PRECIS-2 trial pragmatism, they matched consensus on 75% and 73%, respectively (Section 3.1.1, pp. 5–6)."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/evd"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/prompt-engineering/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "5"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

## Evidence

Two human raters appraising 112 pediatric surgery systematic reviews and 56 PragMeta trials matched consensus less often on PRECIS-2 than on PRISMA or AMSTAR (accuracy: 75% and 73% vs. 89% and 90% for PRISMA and 89% each for AMSTAR).

> "Accuracies of human raters 1 and 2 were 89% and 90% for PRISMA, 89% and 89% for AMSTAR, and 75% and"<span class="cite" data-cite="Woelfle et al., 2024, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Woelfle et al., 2024, p. 5, Results, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-evd-E-F11-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Study design:** Benchmarking agreement study using existing dual-rater human consensus datasets.
>
> **Outcome measured:** Agreement with human consensus (accuracy and Cohen's kappa).
>
> **Tools or models:** Independent assessment by individual human raters (Human Rater 1 and Human Rater 2).

### How?

> **Comparison:** Human consensus agreed upon by the two raters.

### When?

> **Timeframe:** Not reported.

### Who?

> **Population:** 112 systematic reviews in pediatric surgery (PRISMA and AMSTAR) and 56 RCTs from PragMeta (PRECIS-2).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Human Rater 1 PRISMA accuracy | 89 | % | 5 |
| Human Rater 1 PRISMA kappa | 0.81 | kappa | 5 |
| Human Rater 2 PRISMA accuracy | 90 | % | 5 |
| Human Rater 1 AMSTAR accuracy | 89 | % | 5 |
| Human Rater 1 AMSTAR kappa | 0.80 | kappa | 5 |
| Human Rater 2 AMSTAR accuracy | 89 | % | 5 |
| Human Rater 1 PRECIS-2 accuracy | 75 | % | 5 |
| Human Rater 1 PRECIS-2 weighted kappa | 0.57 | kappa | 5 |
| Human Rater 2 PRECIS-2 accuracy | 73 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Consensus was not ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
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
| `aliases` | EVD - Two human raters appraising 112 pediatric surgery systematic reviews and 56 PragMeta trials matched consensus less often on PRECIS-2 than on PRISMA or AMSTAR (accuracy: 75% and 73% vs. 89% and 90% for PRISMA and 89% each for AMSTAR). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Provides baseline individual human rater accuracy against human consensus needed to benchmark all LLM and human–AI results. |
| `answers_QUE` |  |
| `supports_EVD` | [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks/EVD E-F1 · Models trailed humans on reporting checks]]; [[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods/EVD E-F2 · Models trailed humans on review methods]]; [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism/EVD E-F3 · Models struggled most with trial pragmatism]]; [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings/EVD E-F5 · Stricter model agreement improved reporting ratings]]; [[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back/EVD E-F6 · Stricter agreement sent most methods items back]]; [[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use/EVD E-F7 · Unanimity left few pragmatism ratings to use]]; [[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items/EVD E-F8 · Human and model agreement filtered reporting items]]; [[sysrev/dgraph/evidence/EVD - Two methods pairings illustrate the trade-off/EVD E-F9 · Two methods pairings illustrate the trade-off]]; [[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review/EVD E-F10 · Most trial pragmatism ratings still needed review]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f72-7e3f-8efd-de2121c21b0d |
| `draftID` | E-F11 |
| `title` | Both humans matched consensus least on pragmatism |
| `summary` | Both humans matched consensus least on pragmatism. The first and second raters matched PRISMA reporting consensus on 89% and 90% of ratings, respectively, and both reached 89% on AMSTAR methods (Section 3.1.1, p. 5). On PRECIS-2 trial pragmatism, they matched consensus on 75% and 73%, respectively (Section 3.1.1, pp. 5–6). |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/evd; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed; task/risk-of-bias-and-critical-appraisal |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
