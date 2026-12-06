---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 checked psychiatry and psychology research reports for post-exposure controls and trailed the best human reviewer (F1 score: 0.23-0.37 vs. 0.89; accuracy: 0.74-0.93 vs. 0.99)."
evd_tier: primary
evd_tier_reason: "Reports model performance versus human benchmark on post-exposure confounding controls."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]"
  - "[[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods|CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-5d1b-7540-b50b-d87e856e553f
draftID: E-F7
title: "Models overcalled adjustment for post-exposure variables"
summary: "Models overcalled adjustment for post-exposure variables. , with figure-derived ranges not yet confirmed by a human. The extracted figures put the main models at 0.74–0.93 accuracy versus 0.99 for the top reviewer on this check (Figure 3, p. -16). Model F1 was 0.23–0.37 versus 0.89 for the top reviewer (Figure 4, p. -15). The results text gives a narrower account of model accuracy on this check ..."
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
check_decision_model_score: 0.69
check_writing_rules: "numbers not on the extraction card: -0.37, -0.93"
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

GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 checked psychiatry and psychology research reports for post-exposure controls and trailed the best human reviewer (F1 score: 0.23-0.37 vs. 0.89; accuracy: 0.74-0.93 vs. 0.99).

> "Identifying whether the model included post-exposure controls proved particularly challenging: despite high accuracy (>0.86), F1 scores were low (<0.37) due to poor precision (LLMs: 0.15–0.30 vs. the best human reviewer: 0.89)." (Zhang et al. Not reported, p. 8, Results)

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Zhang et al. Not reported, p. 8, Results, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-evd-E-F7-quote.png]]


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

> **Diagnosis of interest:** Whether the model controlled for other post-exposure variables..
>
> **Outcome measured:** accuracy: F1 range (all GPT models) = 0.23–0.37 proportion (PDF page 13); accuracy: F1 (best human reviewer) = 0.89 proportion (PDF page 13); accuracy: Precision range (all GPT models) = 0.15–0.37 proportion (PDF page 18); accuracy: Precision (best human reviewer) = 0.89 proportion (PDF page 8); accuracy: PR-AUC range (all GPT models) = 0.06–0.29 proportion (PDF page 18); accuracy: Accuracy range (all GPT models) = 0.74–0.93 proportion (PDF page 12); accuracy: Accuracy (best human reviewer) = 0.99 proportion (PDF page 12).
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
| LLM F1 range | 0.23–0.37 | proportion | 13 |
| Best human reviewer F1 | 0.89 | proportion | 13 |
| LLM precision range | 0.15–0.37 | proportion | 18 |
| Best human reviewer precision | 0.89 | proportion | 8 |
| LLM PR-AUC range | 0.06–0.29 | proportion | 18 |
| LLM accuracy range | 0.74–0.93 | proportion | 17 |
| Best human reviewer accuracy | 0.99 | proportion | 17 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow research domain|CVT V-V1 - The benchmark covered mediation analysis in psychiatry and psychology, so the results may not generalize to other methods.]]: The prevalence and difficulty of the criterion may differ in other domains
- [[sysrev/dgraph/caveats/CVT - Binary labels are not full appraisals|CVT V-V2 - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.]]: The evaluation measures binary decisions rather than the quality of the model’s reasoning
- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]: A strong accuracy score can mask poor detection of a rare feature
- [[sysrev/dgraph/caveats/CVT - Unequal repetition across models|CVT V-V5 - GPT-5 results came from single runs rather than averages across repeated runs like the other models.]]: The GPT-5 estimate for this criterion was not averaged over repeated runs
- [[sysrev/dgraph/caveats/CVT - No human confidence rankings|CVT V-V6 - Reviewers gave no continuous confidence scores, so their judgments could not be compared with models using AUC or PR-AUC.]]: The confidence-based metrics have no equivalent human benchmark for this result

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods|CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]: Criterion-level performance adds context to the overall gap with the strongest reviewers
- [[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods|CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]]: The criterion-level results show why accuracy can be misleading when positive cases are uncommon

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods|CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]]: Performance on an individual criterion helps show why parity should be judged criterion by criterion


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
| `aliases` | EVD - GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 checked psychiatry and psychology research reports for post-exposure controls and trailed the best human reviewer (F1 score: 0.23-0.37 vs. 0.89; accuracy: 0.74-0.93 vs. 0.99). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reports model performance versus human benchmark on post-exposure confounding controls. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Even advanced LLMs fall short of the best human reviewers at appraising research methods/CLM C-C2 - Even advanced LLMs fall short of the best human reviewers at appraising research methods.]]; [[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods/CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can match average human reviewers at extracting straightforward details about research methods/CLM C-C1 - LLMs can match average human reviewers at extracting straightforward details about research methods.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-5d1b-7540-b50b-d87e856e553f |
| `draftID` | E-F7 |
| `title` | Models overcalled adjustment for post-exposure variables |
| `summary` | Models overcalled adjustment for post-exposure variables. , with figure-derived ranges not yet confirmed by a human. The extracted figures put the main models at 0.74–0.93 accuracy versus 0.99 for the top reviewer on this check (Figure 3, p. -16). Model F1 was 0.23–0.37 versus 0.89 for the top reviewer (Figure 4, p. -15). The results text gives a narrower account of model accuracy on this check ... |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.69 |
| `check_writing_rules` | numbers not on the extraction card: -0.37, -0.93 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
