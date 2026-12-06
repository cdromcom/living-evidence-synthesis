---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 checked psychiatry and psychology research reports and trailed the best human reviewer (F1 score for assumption discussion: 0.44-0.54 vs. 0.98; for sensitivity analysis: 0.08-0.41 vs. 0.89)."
evd_tier: primary
evd_tier_reason: "Reports model versus human performance on assumption discussion and sensitivity analysis criteria."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-6500-70ba-a8dc-dc278bb297bc
draftID: E-F11
title: "Assumption and sensitivity checks remained difficult"
summary: "Assumption and sensitivity checks remained difficult. For detecting discussion of mediation assumptions, the main models scored 0.44–0.54 in F1 versus 0.98 for the top reviewer (Figure 4, p. -15). For sensitivity analyses that addressed mediation assumptions, model F1 was 0.08–0.41 versus 0.89 for the top reviewer (Figure 4, p. -15). Detailed prompting generally did little to close these gaps."
source: "[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]"
citekey: zhangLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/evd"
  - "paper/zhangLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "task/risk-of-bias-and-critical-appraisal"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/not-addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.71
check_writing_rules: "numbers not on the extraction card: -0.41, -0.54"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 57pct
taskType: "Risk-of-bias and critical appraisal"
---

## Source

[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]

## Evidence

GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 checked psychiatry and psychology research reports and trailed the best human reviewer (F1 score for assumption discussion: 0.44-0.54 vs. 0.98; for sensitivity analysis: 0.08-0.41 vs. 0.89).

> "However, detailed prompts had minimal impact on whether studies discussed underlying assumptions or performed sensitivity analyses, with only GPT-o3 showing modest improvement (+0.10 F1)." (Zhang et al. Not reported, p. 8, Results)

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Zhang et al. Not reported, p. 8, Results, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-evd-E-F11-quote.png]]


> [!grounding]- Grounding screenshot: Figure 4, p. 13
> **Caption:** Figure 4 of Zhang et al. Not reported, the table that the numbers come from.
>
> ![[zhangLargeLanguageModels2026-src-figure4-p13.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Whether mediation assumptions were discussed and whether sensitivity analysis to assumptions was performed..
>
> **Outcome measured:** accuracy: F1 range on Assumption Discussion (all GPT models) = 0.44–0.54 proportion (PDF page 13); accuracy: F1 on Assumption Discussion (best human reviewer) = 0.98 proportion (PDF page 13); accuracy: Accuracy range on Assumption Discussion (all GPT models) = 0.37–0.71 proportion (PDF page 12); accuracy: Accuracy on Assumption Discussion (best human reviewer) = 0.99 proportion (PDF page 12); accuracy: F1 range on Sensitivity Analysis (all GPT models) = 0.08–0.41 proportion (PDF page 13); accuracy: F1 on Sensitivity Analysis (best human reviewer) = 0.89 proportion (PDF page 13); accuracy: Precision range on Sensitivity Analysis (all GPT models) = 0.04–0.33 proportion (PDF page 18); accuracy: Precision on Sensitivity Analysis (best human reviewer) = 0.80 proportion (PDF page 18).
>
> **Index test (AI system):** GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 with BASIC and DETAILED prompts..

### How?

> **Reference test:** Expert consensus gold-standard labels; benchmarked against best-performing human reviewer..

### When?

> **Timeframe:** Articles published 2013–2018; LLMs evaluated as of September 2025 (exact model version dates not reported)..

### Who?

> **Population:** 180 full-text mediation analysis articles published 2013–2018 in 15 top psychiatry and psychology journals..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| LLM F1 range on Assumption Discussion | 0.44–0.54 | proportion | 18 |
| Best human reviewer F1 on Assumption Discussion | 0.98 | proportion | 18 |
| LLM accuracy range on Assumption Discussion | 0.37–0.71 | proportion | 12 |
| Best human reviewer accuracy on Assumption Discussion | 0.99 | proportion | 17 |
| LLM F1 range on Sensitivity Analysis | 0.08–0.41 | proportion | 13 |
| Best human reviewer F1 on Sensitivity Analysis | 0.89 | proportion | 13 |
| LLM precision range on Sensitivity Analysis | 0.04–0.33 | proportion | 18 |
| Best human reviewer precision on Sensitivity Analysis | 0.80 | proportion | 18 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow research domain|CVT V-V1 - The benchmark covered mediation analysis in psychiatry and psychology, so the results may not generalize to other methods.]]: The error patterns may not recur when the models appraise different methods
- [[sysrev/dgraph/caveats/CVT - Binary labels are not full appraisals|CVT V-V2 - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.]]: The error analysis concerns incorrect labels rather than errors in written critiques
- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]: The balance of positive and negative cases affects how much each error type contributes to accuracy
- [[sysrev/dgraph/caveats/CVT - Unequal repetition across models|CVT V-V5 - GPT-5 results came from single runs rather than averages across repeated runs like the other models.]]: GPT-5’s observed errors cannot be separated from run-to-run variation

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]: Criterion-level errors help explain why strong models can still trail the best reviewers overall

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]: Criterion-level errors help distinguish simple extraction from assessments that still challenge models


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/808d909f1712.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/826cd9d84914.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/5050d076e321.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/00201cbc685c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/8d8bd64a4e58.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0990fc243d1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/b19d53222d65.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/4b1ceb619209.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f59cac057ec7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/2f1054e1da10.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/0b6bdb4b65cb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/31b84b322a06.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 checked psychiatry and psychology research reports and trailed the best human reviewer (F1 score for assumption discussion: 0.44-0.54 vs. 0.98; for sensitivity analysis: 0.08-0.41 vs. 0.89). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports model versus human performance on assumption discussion and sensitivity analysis criteria. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods/CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods/CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-6500-70ba-a8dc-dc278bb297bc |
| `draftID` | E-F11 |
| `title` | Assumption and sensitivity checks remained difficult |
| `summary` | Assumption and sensitivity checks remained difficult. For detecting discussion of mediation assumptions, the main models scored 0.44–0.54 in F1 versus 0.98 for the top reviewer (Figure 4, p. -15). For sensitivity analyses that addressed mediation assumptions, model F1 was 0.08–0.41 versus 0.89 for the top reviewer (Figure 4, p. -15). Detailed prompting generally did little to close these gaps. |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.71 |
| `check_writing_rules` | numbers not on the extraction card: -0.41, -0.54 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
