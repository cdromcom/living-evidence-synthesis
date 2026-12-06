---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o, Grok-4-fast, and GPT-5 checked 10 Suda et al. emergency medicine systematic reviews for PRISMA adherence; GPT-4o was less accurate than Grok-4-fast and less specific than GPT-5 (accuracy 70.6% vs. 82.8%; specificity 33.9% vs. 85.7%)."
evd_tier: primary
evd_tier_reason: "Directly compares PRISMA 2020 adherence diagnostic accuracy, sensitivity, and specificity across ten LLMs in the development cohort."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields|CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them|CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d52-fb2a-7631-bba7-d8d045cdf3f9
draftID: E-F3
title: "Primary: Models differed in what they detected"
summary: "Primary: Models differed in what they detected. Against human PRISMA ratings in emergency medicine, accuracy ranged from 70.6% for GPT-4o to 82.8% for Grok-4-fast (Section Model comparison, p. 5). GPT-4o had higher sensitivity than GPT-5 (97.3% versus 77.2%) but lower specificity (33.9% versus 85.7%) on those items (Section Model comparison, p. 5)."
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
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.88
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

GPT-4o, Grok-4-fast, and GPT-5 checked 10 Suda et al. emergency medicine systematic reviews for PRISMA adherence; GPT-4o was less accurate than Grok-4-fast and less specific than GPT-5 (accuracy 70.6% vs. 82.8%; specificity 33.9% vs. 85.7%).

> "Accuracy varied across models, ranging from 70.6% (GPT-4o) to 82.8% (Grok-4-fast) (Figure 3)."<span class="cite" data-cite="Kataoka et al., 2025, p. 5, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 5
> **Caption:** The quote from Kataoka et al., 2025, p. 5, Results, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Binary item-level PRISMA 2020 checklist adherence (Yes/No).
>
> **Outcome measured:** accuracy: mean accuracy (GPT-4o, minimum) = 70.6 % (PDF page 5); accuracy: mean accuracy (Grok-4-fast, maximum) = 82.8 % (PDF page 5); accuracy: mean sensitivity (GPT-5, minimum) = 77.2 % (PDF page 5); accuracy: mean sensitivity (GPT-4o, maximum) = 97.3 % (PDF page 5); accuracy: mean sensitivity (Qwen3-235B) = 94.9 % (PDF page 5); accuracy: mean sensitivity (Qwen3-Max) = 94.6 % (PDF page 5); accuracy: mean sensitivity (Grok-4-fast) = 90.3 % (PDF page 5); accuracy: mean specificity (GPT-4o, minimum) = 33.9 % (PDF page 5); accuracy: mean specificity (GPT-5, maximum) = 85.7 % (PDF page 5).
>
> **Index test (AI system):** 10 LLMs (GPT-5, GPT-4o, Gemini 2.5 Pro, Claude Opus 4.1, Sonnet 4.5, GPT-OSS-120B, Qwen3-235B, Qwen3-Max, Grok-4, Grok-4-fast) with Markdown checklist and JSON structured output.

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
| sample size (SRs) | 10 | count | 5 |
| number of LLMs | 10 | count | 5 |
| GPT-4o accuracy | 70.6 | % | 5 |
| Grok-4-fast accuracy | 82.8 | % | 5 |
| GPT-5 sensitivity | 77.2 | % | 5 |
| GPT-4o sensitivity | 97.3 | % | 5 |
| GPT-4o specificity | 33.9 | % | 5 |
| GPT-5 specificity | 85.7 | % | 5 |
| Qwen3-235B sensitivity | 94.9 | % | 5 |
| Qwen3-Max sensitivity | 94.6 | % | 5 |
| Grok-4-fast sensitivity | 90.3 | % | 5 |
| high-sensitivity models specificity upper threshold | <71 | % | 5 |
| balanced models (GPT-5, Grok-4) sensitivity and specificity lower threshold | >75 | % | 5 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Only two specialties|CVT V-V1 - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties.]]: The development model rankings may not transfer to other specialties
- [[sysrev/dgraph/caveats/CVT - Human ratings can be inconsistent|CVT V-V2 - Human reference labels may still contain inconsistencies that affect measured model performance.]]: Development performance was measured against human labels that may contain inconsistencies
- [[sysrev/dgraph/caveats/CVT - Not reliable as a standalone check|CVT V-V3 - Model performance is not reliable enough to check PRISMA adherence without human oversight.]]: Development benchmark performance does not justify standalone use
- [[sysrev/dgraph/caveats/CVT - Wrongly credited items can hide omissions|CVT V-V4 - False positives make expert verification necessary before model judgments inform editorial or review decisions.]]: False positives in the development benchmark limit use without expert verification
- [[sysrev/dgraph/caveats/CVT - The full workflow requires technical skills|CVT V-V6 - Running the benchmark workflow can be difficult for users without API or coding experience.]]: Replicating the development workflow can require API or coding skills

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields|CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]: The development benchmark shows that models differ in their sensitivity and specificity
- [[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them|CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]]: Development results show that detecting reported items well does not guarantee reliable detection of omissions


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
| `aliases` | EVD - GPT-4o, Grok-4-fast, and GPT-5 checked 10 Suda et al. emergency medicine systematic reviews for PRISMA adherence; GPT-4o was less accurate than Grok-4-fast and less specific than GPT-5 (accuracy 70.6% vs. 82.8%; specificity 33.9% vs. 85.7%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares PRISMA 2020 adherence diagnostic accuracy, sensitivity, and specificity across ten LLMs in the development cohort. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields/CLM C-C2 - LLMs differ in how well they detect reported and missing checklist items, even across clinical fields.]]; [[sysrev/dgraph/claims/CLM - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them/CLM C-C4 - LLMs can assist human reviewers with reporting checklist assessments but cannot replace them.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d52-fb2a-7631-bba7-d8d045cdf3f9 |
| `draftID` | E-F3 |
| `title` | Primary: Models differed in what they detected |
| `summary` | Primary: Models differed in what they detected. Against human PRISMA ratings in emergency medicine, accuracy ranged from 70.6% for GPT-4o to 82.8% for Grok-4-fast (Section Model comparison, p. 5). GPT-4o had higher sensitivity than GPT-5 (97.3% versus 77.2%) but lower specificity (33.9% versus 85.7%) on those items (Section Model comparison, p. 5). |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 5 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
