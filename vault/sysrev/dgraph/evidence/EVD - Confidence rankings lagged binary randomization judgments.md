---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 appraising mediation research reports showed weak confidence-score discrimination for randomization with both basic and detailed prompts (AUC: 0.22-0.62 vs. 0.33-0.49; PR-AUC: 0.19-0.40)."
evd_tier: secondary
evd_tier_reason: "Reveals score-calibration and class-imbalance effects in model confidence scores (AUC and PR-AUC vs operating-point recall/precision)."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods|CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-6cbf-7744-a905-5acb567e529f
draftID: E-F18
title: "Confidence rankings lagged binary randomization judgments"
summary: "Confidence rankings lagged binary randomization judgments. AUC measures how well scores rank positives above negatives; PR-AUC summarizes the trade-off between precision and recall across score thresholds. On randomized-exposure checks, model AUC ranged from 0.22–0.62 with basic prompts and 0.33–0.49 with detailed prompts (Appendix A1, p. -11). PR-AUC was 0.19–0.40, while the binary judgments ..."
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
page: "17"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.78
check_writing_rules: "numbers not on the extraction card: -0.40, -0.49, -0.62"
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

GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 appraising mediation research reports showed weak confidence-score discrimination for randomization with both basic and detailed prompts (AUC: 0.22-0.62 vs. 0.33-0.49; PR-AUC: 0.19-0.40).

> "PR-AUC values were modest across models (0.19–0.40), consistent with <20% prevalence for this criterion and score-calibration differences; despite this, operating-point precision and recall remained high." (Zhang et al. Not reported, p. 17, Appendix A1)

> [!grounding]- Grounding screenshot: quote, p. 17
> **Caption:** The quote from Zhang et al. Not reported, p. 17, Appendix A1, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-evd-E-F18-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Discrimination (AUC, PR-AUC) and calibration relative to binary classification on randomization and sensitivity analysis..
>
> **Outcome measured:** accuracy: Randomization recall range (all GPT models) = 0.89–0.99 proportion (PDF page 17); accuracy: Randomization precision range (all GPT models) = 0.84–0.98 proportion (PDF page 17); accuracy: Randomization AUC range (basic prompts) = 0.22–0.62 proportion (PDF page 17); accuracy: Randomization AUC range (detailed prompts) = 0.33–0.49 proportion (PDF page 17); accuracy: Randomization PR-AUC range (all GPT models) = 0.19–0.40 proportion (PDF page 17); accuracy: Sensitivity analysis AUC (GPT-4o) = 0.90–0.93 proportion (PDF page 18); accuracy: Sensitivity analysis PR-AUC (GPT-4o) = 0.13–0.20 proportion (PDF page 18).
>
> **Index test (AI system):** GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 confidence scores [0,1] under BASIC and DETAILED prompts..

### How?

> **Reference test:** Expert consensus gold-standard labels..

### When?

> **Timeframe:** Articles published 2013–2018; LLMs evaluated as of September 2025 (exact model version dates not reported)..

### Who?

> **Population:** 180 full-text mediation analysis articles published 2013–2018 in 15 top psychiatry and psychology journals..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangLargeLanguageModels2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Randomization positive prevalence | <20 | % | 17 |
| Randomization recall range | 0.89–0.99 | proportion | 17 |
| Randomization precision range | 0.84–0.98 | proportion | 17 |
| Randomization basic AUC range | 0.22–0.62 | proportion | 17 |
| Randomization detailed AUC range | 0.33–0.49 | proportion | 17 |
| Randomization PR-AUC range | 0.19–0.40 | proportion | 17 |
| Sensitivity analysis AUC (GPT-4o) | 0.90–0.93 | proportion | 18 |
| Sensitivity analysis PR-AUC (GPT-4o) | 0.13–0.20 | proportion | 18 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Rare positives can inflate accuracy|CVT V-V4 - Rare positive cases can make accuracy look high even when models miss most of them.]]: Rare positive cases matter when interpreting precision-recall performance from confidence scores
- [[sysrev/dgraph/caveats/CVT - No human confidence rankings|CVT V-V6 - Reviewers gave no continuous confidence scores, so their judgments could not be compared with models using AUC or PR-AUC.]]: The randomization and sensitivity-analysis AUC results apply only to models

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods|CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]]: The confidence-score results show why precision-recall measures matter when positive cases are rare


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
| `aliases` | EVD - GPT-4o-mini, GPT-4o, GPT-o3, and GPT-5 appraising mediation research reports showed weak confidence-score discrimination for randomization with both basic and detailed prompts (AUC: 0.22-0.62 vs. 0.33-0.49; PR-AUC: 0.19-0.40). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Reveals score-calibration and class-imbalance effects in model confidence scores (AUC and PR-AUC vs operating-point recall/precision). |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods/CLM C-C4 - Accuracy alone can hide how poorly LLMs detect rare features when appraising research methods.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-6cbf-7744-a905-5acb567e529f |
| `draftID` | E-F18 |
| `title` | Confidence rankings lagged binary randomization judgments |
| `summary` | Confidence rankings lagged binary randomization judgments. AUC measures how well scores rank positives above negatives; PR-AUC summarizes the trade-off between precision and recall across score thresholds. On randomized-exposure checks, model AUC ranged from 0.22–0.62 with basic prompts and 0.33–0.49 with detailed prompts (Appendix A1, p. -11). PR-AUC was 0.19–0.40, while the binary judgments ... |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/evd; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/risk-of-bias-and-critical-appraisal |
| `page` | 17 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.78 |
| `check_writing_rules` | numbers not on the extraction card: -0.40, -0.49, -0.62 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Risk-of-bias and critical appraisal |

</details>
