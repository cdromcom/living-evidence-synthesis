---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Grok-4 Fast and GPT-4o checked 10 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence; Grok-4 Fast scored highest and GPT-4o lowest among 12 models (accuracy 83.0% vs. 68.5%)."
evd_tier: primary
evd_tier_reason: "Evaluates generalizability of twelve LLMs across a second clinical domain (rehabilitation) in the independent validation cohort."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields|CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them|CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d53-013a-7025-9f6a-7a8b2cf3c088
draftID: E-F5
title: "Primary: Model differences persisted in rehabilitation reviews"
summary: "Primary: Model differences persisted in rehabilitation reviews. Against human PRISMA ratings, Grok-4 Fast led with 83.0% accuracy, while GPT-4o ranked lowest at 68.5% (Section Validation with rehabilitation dataset, p. 8). GPT-4o had higher sensitivity than Qwen3-Max (97.0% versus 96.0%) but lower specificity (32.2% versus 55.0%) on the same PRISMA items (Section Validation with rehabilitation ..."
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
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.78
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

Grok-4 Fast and GPT-4o checked 10 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence; Grok-4 Fast scored highest and GPT-4o lowest among 12 models (accuracy 83.0% vs. 68.5%).

> "Accuracy ranged from 68.5% (95% CI 64.4–72.3%) for GPT-4o to 83.0% for Grok-4 Fast."<span class="cite" data-cite="Kataoka et al., 2025, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Kataoka et al., 2025, p. 8, Results, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-evd-E-F5-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level PRISMA 2020 checklist adherence (Yes/No).
>
> **Outcome measured:** accuracy: mean accuracy (Grok-4 Fast) = 83.0 % (PDF page 8); accuracy: mean accuracy (Gemini 3 Pro) = 81.3 % (PDF page 8); accuracy: mean accuracy (Grok-4) = 81.1 % (PDF page 8); accuracy: mean accuracy (GPT-OSS-120B) = 80.9 % (PDF page 8); accuracy: mean accuracy (GPT-5.1) = 80.2 % (PDF page 8); accuracy: mean accuracy (GPT-4o) = 68.5 % (PDF page 8); accuracy: mean sensitivity (GPT-4o) = 97.0 % (PDF page 8); accuracy: mean specificity (GPT-4o) = 32.2 % (PDF page 8); accuracy: mean sensitivity (Qwen3-Max) = 96.0 % (PDF page 8); accuracy: mean specificity (Qwen3-Max) = 55.0 % (PDF page 8).
>
> **Index test (AI system):** 12 LLMs (10 development models plus GPT-5.1 and Gemini 3 Pro) using Markdown PRISMA 2020 checklist and locked parameters.

### How?

> **Reference test:** PRISMA 2020 checklist adherence rated by two independent human investigators with third-reviewer adjudication.

### When?

> **Timeframe:** Evaluated September–November 2025; Tsuge et al. (2025); model versions dated Jul–Nov 2025 (including gpt-5.1-2025-11-13).

### Who?

> **Population:** 10 randomly sampled Creative Commons-licensed rehabilitation systematic reviews (Tsuge et al.).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/kataokaLargeLanguageModels2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| validation sample size (SRs) | 10 | count | 8 |
| number of LLMs evaluated | 12 | count | 8 |
| number of models exceeding 80% accuracy | 5 | count | 8 |
| accuracy threshold | 80 | % | 8 |
| Grok-4 Fast accuracy | 83.0 | % | 8 |
| Grok-4 Fast accuracy 95% CI lower | 79.6 | % | 8 |
| Grok-4 Fast accuracy 95% CI upper | 86.0 | % | 8 |
| Grok-4 accuracy | 81.1 | % | 8 |
| Grok-4 accuracy 95% CI lower | 77.6 | % | 8 |
| Grok-4 accuracy 95% CI upper | 84.2 | % | 8 |
| Gemini 3 Pro accuracy | 81.3 | % | 8 |
| Gemini 3 Pro accuracy 95% CI lower | 77.8 | % | 8 |
| Gemini 3 Pro accuracy 95% CI upper | 84.4 | % | 8 |
| GPT-OSS-120B accuracy | 80.9 | % | 8 |
| GPT-OSS-120B accuracy 95% CI lower | 77.4 | % | 8 |
| GPT-OSS-120B accuracy 95% CI upper | 84.1 | % | 8 |
| GPT-5.1 accuracy | 80.2 | % | 8 |
| GPT-5.1 accuracy 95% CI lower | 76.6 | % | 8 |
| GPT-5.1 accuracy 95% CI upper | 83.4 | % | 8 |
| GPT-4o accuracy | 68.5 | % | 8 |
| GPT-4o accuracy 95% CI lower | 64.4 | % | 8 |
| GPT-4o accuracy 95% CI upper | 72.3 | % | 8 |
| GPT-4o sensitivity | 97.0 | % | 8 |
| GPT-4o sensitivity 95% CI lower | 94.3 | % | 8 |
| GPT-4o sensitivity 95% CI upper | 98.4 | % | 8 |
| GPT-4o specificity | 32.2 | % | 8 |
| GPT-4o specificity 95% CI lower | 26.5 | % | 8 |
| GPT-4o specificity 95% CI upper | 38.4 | % | 8 |
| Qwen3-Max sensitivity | 96.0 | % | 8 |
| Qwen3-Max sensitivity 95% CI lower | 93.1 | % | 8 |
| Qwen3-Max sensitivity 95% CI upper | 97.7 | % | 8 |
| Qwen3-Max specificity | 55.0 | % | 8 |
| Qwen3-Max specificity 95% CI lower | 48.5 | % | 8 |
| Qwen3-Max specificity 95% CI upper | 61.2 | % | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Only two specialties|CVT V-V1 - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties.]]: Validation in rehabilitation does not establish performance in other specialties
- [[sysrev/dgraph/caveats/CVT - Human ratings can be inconsistent|CVT V-V2 - Human reference labels may still contain inconsistencies that affect measured model performance.]]: Validation performance was measured against human labels that may contain inconsistencies
- [[sysrev/dgraph/caveats/CVT - Not reliable as a standalone check|CVT V-V3 - Model performance is not reliable enough to check PRISMA adherence without human oversight.]]: Validation benchmark performance does not justify standalone use
- [[sysrev/dgraph/caveats/CVT - Wrongly credited items can hide omissions|CVT V-V4 - False positives make expert verification necessary before model judgments inform editorial or review decisions.]]: False positives in the validation benchmark limit use without expert verification
- [[sysrev/dgraph/caveats/CVT - The full workflow requires technical skills|CVT V-V6 - Running the benchmark workflow can be difficult for users without API or coding experience.]]: Replicating the validation workflow can require API or coding skills

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields|CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]: The rehabilitation benchmark checks whether the model trade-offs persist in another clinical field
- [[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them|CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]]: Validation results show that the same trade-off persists in another clinical field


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
| `aliases` | EVD - Grok-4 Fast and GPT-4o checked 10 Tsuge et al. rehabilitation systematic reviews for PRISMA adherence; Grok-4 Fast scored highest and GPT-4o lowest among 12 models (accuracy 83.0% vs. 68.5%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates generalizability of twelve LLMs across a second clinical domain (rehabilitation) in the independent validation cohort. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields/CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]; [[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them/CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d53-013a-7025-9f6a-7a8b2cf3c088 |
| `draftID` | E-F5 |
| `title` | Primary: Model differences persisted in rehabilitation reviews |
| `summary` | Primary: Model differences persisted in rehabilitation reviews. Against human PRISMA ratings, Grok-4 Fast led with 83.0% accuracy, while GPT-4o ranked lowest at 68.5% (Section Validation with rehabilitation dataset, p. 8). GPT-4o had higher sensitivity than Qwen3-Max (97.0% versus 96.0%) but lower specificity (32.2% versus 55.0%) on the same PRISMA items (Section Validation with rehabilitation ... |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.78 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
