---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 and GPT-o3 checked psychiatry and psychology research reports for mediator-outcome linearity tests, nearly matching the best human reviewer on accuracy but not F1 (accuracy: 0.91-0.92 vs. 0.93; F1 score: 0.00-0.03 vs. 0.17)."
evd_tier: primary
evd_tier_reason: "Reports model and human performance on mediator-outcome linearity assessment under severe class imbalance."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]"
  - "[[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods|CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-6100-79c2-8a7e-1ae0e64b453b
draftID: E-F8
title: "High accuracy hid missed linearity tests"
summary: "High accuracy hid missed linearity tests. , with the exact figure-derived F1 range not yet confirmed by a human. On mediator–outcome linearity checks, GPT-5 and GPT-o3 reached 0.91–0.92 accuracy versus 0.93 for the top reviewer (Figure 3, p. -16). Their F1 was 0.00–0.03 versus 0.17 for that reviewer, so both struggled to detect the rare tests (Figure 4, p. -15)."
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
check_decision_model_score: 0.84
check_writing_rules: "numbers not on the extraction card: -0.03, -0.92"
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

GPT-5 and GPT-o3 checked psychiatry and psychology research reports for mediator-outcome linearity tests, nearly matching the best human reviewer on accuracy but not F1 (accuracy: 0.91-0.92 vs. 0.93; F1 score: 0.00-0.03 vs. 0.17).

> "Severe class imbalance, characterized by the rarity of explicit linearity and interaction assessments in original studies, led to extremely low F1 scores (<0.10 for LLMs, 0.17 for humans) despite high accuracy (0.91–0.92)." (Zhang et al. Not reported, p. 8, Results)

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Zhang et al. Not reported, p. 8, Results, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-evd-E-F8-quote.png]]


> [!grounding]- Grounding screenshot: Figure 3, p. 12
> **Caption:** Figure 3 of Zhang et al. Not reported, the table that the numbers come from.
>
> ![[zhangLargeLanguageModels2026-src-figure3-p12.png]]


> [!grounding]- Grounding screenshot: Figure 4, p. 13
> **Caption:** Figure 4 of Zhang et al. Not reported, the table that the numbers come from.
>
> ![[zhangLargeLanguageModels2026-src-figure4-p13.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Whether studies using Baron & Kenny assessed linearity for the mediator-outcome path..
>
> **Outcome measured:** accuracy: F1 range (all GPT models) = 0.00–0.16 proportion (PDF page 13); accuracy: F1 range (GPT-5 and GPT-o3) = 0.00–0.03 proportion (PDF page 13); accuracy: F1 (best human reviewer) = 0.17 proportion (PDF page 8); accuracy: PR-AUC range (all GPT models) = 0.07–0.16 proportion (PDF page 18); accuracy: Accuracy range (GPT-5 and GPT-o3) = 0.91–0.92 proportion (PDF page 8); accuracy: Accuracy (best human reviewer) = 0.93 proportion (PDF page 12).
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
| LLM F1 range | 0.00–0.16 | proportion | 18 |
| GPT-5 and GPT-o3 F1 range | 0.00–0.03 | proportion | 18 |
| Best human reviewer F1 | 0.17 | proportion | 8 |
| LLM PR-AUC range | 0.07–0.16 | proportion | 18 |
| GPT-5 and GPT-o3 accuracy range | 0.91–0.92 | proportion | 8 |
| Best human reviewer accuracy | 0.93 | proportion | 12 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow research domain|CVT V-V1 - The benchmark covered mediation analysis in psychiatry and psychology, so the results may not generalize to other methods.]]: The result does not establish how models judge analogous checks outside mediation analysis
- [[sysrev/dgraph/caveats/CVT - Binary labels are not full appraisals|CVT V-V2 - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.]]: A binary label does not capture partial or qualified judgments about the criterion
- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]: Rare positive labels can make weak detection look better when only accuracy is reported
- [[sysrev/dgraph/caveats/CVT - Unequal repetition across models|CVT V-V5 - GPT-5 results came from single runs rather than averages across repeated runs like the other models.]]: The evaluation cannot show whether GPT-5’s performance on this criterion repeats
- [[sysrev/dgraph/caveats/CVT - No human confidence rankings|CVT V-V6 - Reviewers gave no continuous confidence scores, so their judgments could not be compared with models using AUC or PR-AUC.]]: The model’s ranking of cases cannot be judged against a human confidence ranking

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]: Poor detection on some criteria helps explain why high overall accuracy does not establish expert-level appraisal
- [[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods|CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]]: Weak detection of positive cases illustrates what an aggregate score can hide

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]: Weak detection on difficult criteria limits the parity claim to straightforward extraction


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
| `aliases` | EVD - GPT-5 and GPT-o3 checked psychiatry and psychology research reports for mediator-outcome linearity tests, nearly matching the best human reviewer on accuracy but not F1 (accuracy: 0.91-0.92 vs. 0.93; F1 score: 0.00-0.03 vs. 0.17). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports model and human performance on mediator-outcome linearity assessment under severe class imbalance. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods/CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]; [[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods/CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods/CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-6100-79c2-8a7e-1ae0e64b453b |
| `draftID` | E-F8 |
| `title` | High accuracy hid missed linearity tests |
| `summary` | High accuracy hid missed linearity tests. , with the exact figure-derived F1 range not yet confirmed by a human. On mediator–outcome linearity checks, GPT-5 and GPT-o3 reached 0.91–0.92 accuracy versus 0.93 for the top reviewer (Figure 3, p. -16). Their F1 was 0.00–0.03 versus 0.17 for that reviewer, so both struggled to detect the rare tests (Figure 4, p. -15). |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.84 |
| `check_writing_rules` | numbers not on the extraction card: -0.03, -0.92 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
