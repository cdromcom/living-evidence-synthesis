---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o checked 10 Suda et al. emergency medicine systematic reviews for PRISMA adherence and had lower accuracy, higher sensitivity, and lower specificity than GPT-5 (adjusted p=0.018, p<0.05, and p at most 0.001, respectively)."
evd_tier: primary
evd_tier_reason: "Tests statistical significance of performance differences across the ten LLMs in the development cohort."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields|CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d52-fe3e-7c88-a0a7-7aa4e8b7b048
draftID: E-F4
title: "Primary: Follow-up tests confirmed a model trade-off"
summary: "Primary: Follow-up tests confirmed a model trade-off. Against human PRISMA ratings, GPT-4o had lower accuracy, higher sensitivity, and lower specificity than GPT-5 (adjusted p=0.018, p<0.05, and p≤0.001, respectively; Section Model comparison, p. 5)."
source: "[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]"
citekey: kataokaLargeLanguageModels2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
  - "paper/kataokaLargeLanguageModels2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/3"
  - "tripod-llm/compliance/high"
page: "5"
check_detail_check: "pass (supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M6-H0
tripod_llm_pct: 80pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]

## Evidence

GPT-4o checked 10 Suda et al. emergency medicine systematic reviews for PRISMA adherence and had lower accuracy, higher sensitivity, and lower specificity than GPT-5 (adjusted p=0.018, p<0.05, and p at most 0.001, respectively).

> "Post-hoc testing identified GPT-4o as having significantly lower accuracy versus GPT-5 (adjusted p=0.018), higher sensitivity than GPT-5 (adjusted p<0.05), and lower specificity than GPT-5 (adjusted p≤0.001)."<span class="cite" data-cite="Kataoka et al., 2025, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Kataoka et al., 2025, p. 5, Results, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level PRISMA 2020 checklist adherence (Yes/No).
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** 10 LLMs with Markdown PRISMA 2020 checklist and locked parameters.

### How?

> **Reference test:** PRISMA 2020 checklist adherence rated by two independent human investigators with third-reviewer adjudication.

### When?

> **Timeframe:** Evaluated September–November 2025; Suda et al. (2025); dated model versions Jul–Sep 2025.

### Who?

> **Population:** 10 randomly sampled Creative Commons-licensed emergency medicine systematic reviews (Suda et al.).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/kataokaLargeLanguageModels2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| number of LLMs | 10 | count | 5 |
| ANOVA accuracy p-value | 0.0147 | p-value | 5 |
| ANOVA sensitivity p-value | <0.0001 | p-value | 5 |
| ANOVA specificity p-value | <0.0001 | p-value | 5 |
| post-hoc GPT-4o vs GPT-5 accuracy adjusted p-value | 0.018 | p-value | 5 |
| post-hoc GPT-4o vs GPT-5 sensitivity adjusted p-value | <0.05 | p-value | 5 |
| post-hoc GPT-4o vs GPT-5 specificity adjusted p-value | ≤0.001 | p-value | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Only two specialties|CVT V-V1 - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties.]]: Model trade-offs may differ in other specialties
- [[sysrev/dgraph/caveats/CVT - Human ratings can be inconsistent|CVT V-V2 - Human reference labels may still contain inconsistencies that affect measured model performance.]]: Reference label inconsistencies may affect comparisons between models

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields|CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]: The model comparison shows that models balance sensitivity and specificity differently


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/122632007b50.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/e1c2d365ae40.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/bac6703cffa2.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/cdb88ab767ee.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/2ee08eb6e813.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/84f920ffb856.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/5e866da654ce.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/1aa9c51e794f.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/497fe5f9dd97.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/6b06ae0374b8.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:09 | `caption-verify-v1.md` (not in a git repository) | `responses/29b636750b00.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o4-h1b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-4o checked 10 Suda et al. emergency medicine systematic reviews for PRISMA adherence and had lower accuracy, higher sensitivity, and lower specificity than GPT-5 (adjusted p=0.018, p<0.05, and p at most 0.001, respectively). |
| `evd_tier` | primary |
| `evd_tier_reason` | Tests statistical significance of performance differences across the ten LLMs in the development cohort. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields/CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d52-fe3e-7c88-a0a7-7aa4e8b7b048 |
| `draftID` | E-F4 |
| `title` | Primary: Follow-up tests confirmed a model trade-off |
| `summary` | Primary: Follow-up tests confirmed a model trade-off. Against human PRISMA ratings, GPT-4o had lower accuracy, higher sensitivity, and lower specificity than GPT-5 (adjusted p=0.018, p<0.05, and p≤0.001, respectively; Section Model comparison, p. 5). |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
