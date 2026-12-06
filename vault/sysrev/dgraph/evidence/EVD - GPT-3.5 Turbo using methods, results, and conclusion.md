---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-3.5 Turbo judged from abstract methods, results, and conclusions whether 250 randomized oncology trials met their primary endpoints and scored against human consensus (F1 score 0.91, 95% CI 0.88-0.95; accuracy 0.90)."
evd_tier: primary
evd_tier_reason: "Directly evaluates GPT-3.5 Turbo's primary-endpoint classification accuracy using methods, results, and conclusion for Q1."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text|CLM C-C1 - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3e-e8cc-7985-802c-cb05879cc2cb
draftID: E-F7
title: "GPT-3.5 Turbo using methods, results, and conclusion"
summary: "GPT-3.5 Turbo using methods, results, and conclusion. Primary result: against human endpoint labels, accuracy was 0.90 and F1 was 0.91 (Table 1, p. 11). Precision was 0.91 and recall was 0.91 for the same task (Table 1, p. 11). The underlying counts of correct and incorrect labels are not yet confirmed by a human."
source: "[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]"
citekey: koechliLargeLanguageModels2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/koechliLargeLanguageModels2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "11"
check_detail_check: "pass (supported, supported, supported, supported, supported, supported; by another model)"
check_decision_model_score: 0.94
check_writing_rules: "numbers not on the extraction card: -0.95"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]

## Evidence

GPT-3.5 Turbo judged from abstract methods, results, and conclusions whether 250 randomized oncology trials met their primary endpoints and scored against human consensus (F1 score 0.91, 95% CI 0.88-0.95; accuracy 0.90).

> "GPT-3.5 Turbo 0.90 (0.86 - 0.93) 0.91 (0.88 - 0.95) 0.91 (0.88 - 0.95) 0.91 (0.88 - 0.95)"<span class="cite" data-cite="Koechli et al., 2025, p. 11, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 11
> **Caption:** The quote from Koechli et al., 2025, p. 11, Results, highlighted on the page.
>
> ![[koechliLargeLanguageModels2025-evd-E-F7-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Whether the oncology RCT met its primary endpoint (positive vs negative).
>
> **Outcome measured:** accuracy: Accuracy = 0.90 proportion (PDF page 11); accuracy: Precision = 0.91 proportion (PDF page 11); accuracy: Recall = 0.91 proportion (PDF page 11); accuracy: F1-Score = 0.91 proportion (PDF page 11).
>
> **Index test (AI system):** OpenAI GPT-3.5 Turbo (gpt-3.5-turbo-0125, temperature 1) prompted to output POSITIVE or NEGATIVE from methods, results, and conclusion.

### How?

> **Reference test:** Consensus manual classification by two human annotators using abstracts and, when needed, full publications or protocols.

### When?

> **Timeframe:** Trials published 2005–2023; model snapshot gpt-3.5-turbo-0125; API evaluation dates not reported.

### Who?

> **Population:** 250 randomly sampled two-arm, single-primary-endpoint oncology RCTs from seven major medical journals (2005–2023).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/koechliLargeLanguageModels2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Sample size | 250 | trials | 7 |
| Confidence interval level | 95 | % | 11 |
| Accuracy | 0.90 | proportion | 11 |
| Accuracy 95% CI lower | 0.86 | proportion | 11 |
| Accuracy 95% CI upper | 0.93 | proportion | 11 |
| Precision | 0.91 | proportion | 11 |
| Precision 95% CI lower | 0.88 | proportion | 11 |
| Precision 95% CI upper | 0.95 | proportion | 11 |
| Recall | 0.91 | proportion | 11 |
| Recall 95% CI lower | 0.88 | proportion | 11 |
| Recall 95% CI upper | 0.95 | proportion | 11 |
| F1-Score | 0.91 | proportion | 11 |
| F1-Score 95% CI lower | 0.88 | proportion | 11 |
| F1-Score 95% CI upper | 0.95 | proportion | 11 |
| True positives | 133 | trials | 16 |
| True positives percentage | 53.2 | % | 10 |
| True negatives | 91 | trials | 10 |
| True negatives percentage | 36.4 | % | 10 |
| False positives | 13 | trials | 10 |
| False positives percentage | 5.2 | % | 10 |
| False negatives | 13 | trials | 10 |
| False negatives percentage | 5.2 | % | 10 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The benchmark excluded more complex trials|CVT V-V4 - The benchmark included only two-arm cancer trials with a single primary endpoint.]]: The classification benchmark does not show how the models handle more arms or multiple primary endpoints
- [[sysrev/dgraph/caveats/CVT - The benchmark used standard hypothesis testing|CVT V-V5 - The benchmark excluded trials that used approaches other than standard hypothesis testing, such as Bayesian designs.]]: The classification result does not establish performance on trials that use Bayesian designs

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text|CLM C-C1 - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text.]]: The benchmark checks model judgments of primary endpoint achievement against human labels


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/736cc0fc8469.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/b13a33db785d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/b768a344d1a3.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/be98a72cc3d3.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/d25eb596daa3.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/610a733c7891.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/fd5008fcd3c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/26ad3a4692e9.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/c4af43c902fe.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/857d99d728c6.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - GPT-3.5 Turbo judged from abstract methods, results, and conclusions whether 250 randomized oncology trials met their primary endpoints and scored against human consensus (F1 score 0.91, 95% CI 0.88-0.95; accuracy 0.90). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates GPT-3.5 Turbo's primary-endpoint classification accuracy using methods, results, and conclusion for Q1. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text/CLM C-C1 - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3e-e8cc-7985-802c-cb05879cc2cb |
| `draftID` | E-F7 |
| `title` | GPT-3.5 Turbo using methods, results, and conclusion |
| `summary` | GPT-3.5 Turbo using methods, results, and conclusion. Primary result: against human endpoint labels, accuracy was 0.90 and F1 was 0.91 (Table 1, p. 11). Precision was 0.91 and recall was 0.91 for the same task (Table 1, p. 11). The underlying counts of correct and incorrect labels are not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/koechliLargeLanguageModels2025/Koechli et al. 2025]] |
| `citekey` | koechliLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/koechliLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 11 |
| `check_detail_check` | pass (supported, supported, supported, supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.94 |
| `check_writing_rules` | numbers not on the extraction card: -0.95 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Claim verification and conclusion judging |

</details>
