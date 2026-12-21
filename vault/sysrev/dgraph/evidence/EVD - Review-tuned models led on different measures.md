---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - SEA-S and SEA-E assessed novelty in 1,684 NovBench NLP research reports, with SEA-S beating SEA-E on zero-shot correctness but trailing it on coverage (correctness 0.72 vs. 0.68; coverage 0.26 vs. 0.26)."
evd_tier: primary
evd_tier_reason: "Directly compares top peer-review-specialized LLMs against general-purpose LLMs on novelty evaluation."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new|CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-521b-7621-b9d6-873d57277b9f
draftID: E-F4
title: "Review-tuned models led on different measures"
summary: "Review-tuned models led on different measures. Without examples, SEA-S had higher Correctness than SEA-E (0.7162 versus 0.6834), but lower Coverage (0.2576 versus 0.2610) (Table 2, p. 6). SEA-E reached Coverage of 0.2712 with retrieval, the highest in the main comparison (Table 2, p. 6)."
source: "[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]"
citekey: wuNovBenchEvaluatingLarge2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/evd"
  - "paper/wuNovBenchEvaluatingLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/novelty-assessment"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "6"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.91
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 77pct
taskType: "Novelty assessment"
---

## Source

[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]

## Evidence

SEA-S and SEA-E assessed novelty in 1,684 NovBench NLP research reports, with SEA-S beating SEA-E on zero-shot correctness but trailing it on coverage (correctness 0.72 vs. 0.68; coverage 0.26 vs. 0.26).

> "SEA-S 3.6304 0.2576 0.6630 0.7162 3.4091 0.2454 0.6519 0.7149 3.5170 0.2474 0.6662 0.6740"<span class="cite" data-cite="Wu et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Wu et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-evd-E-F4-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 6
> **Caption:** Table 2 of Wu et al. 2026, the table that the numbers come from.
>
> ![[wuNovBenchEvaluatingLarge2026-src-table2-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Quality of free-form novelty evaluations across Relevance, Coverage, Clarity, and Correctness.
>
> **Outcome measured:** accuracy: Relevance (AvgIMS) = 3.6304 1-5 scale (PDF page 6); accuracy: Relevance (AvgIMS) = 3.4091 1-5 scale (PDF page 6); accuracy: Relevance (AvgIMS) = 3.5170 1-5 scale (PDF page 6); accuracy: Clarity = 0.6630 0-1 score (PDF page 6); accuracy: Clarity = 0.6519 0-1 score (PDF page 6); accuracy: Clarity = 0.6662 0-1 score (PDF page 6); accuracy: Correctness (DistAcc) = 0.7162 0-1 score (PDF page 6); accuracy: Correctness (DistAcc) = 0.7149 0-1 score (PDF page 6); accuracy: Correctness (DistAcc) = 0.6740 0-1 score (PDF page 6); accuracy: Coverage = 0.2610 proportion (PDF page 6); accuracy: Coverage = 0.2483 proportion (PDF page 6); accuracy: Coverage = 0.2712 proportion (PDF page 6); accuracy: Relevance (AvgIMS) = 3.4632 1-5 scale (PDF page 6); accuracy: Correctness (DistAcc) = 0.6326 0-1 score (PDF page 6).
>
> **Index test (AI system):** Top-performing peer-review-specialized LLMs (SEA-S, SEA-E, CycleReviewer-70B) under zero-shot, few-shot, and RAG prompting.

### How?

> **Reference test:** 11 general-purpose LLMs, introduction novelty descriptions, and human reviewer novelty evaluations.

### When?

> **Timeframe:** EMNLP 2023 papers; SEA-E/SEA-S (2024) and CycleReviewer-70B (2025); exact run dates not reported.

### Who?

> **Population:** 1,684 EMNLP 2023 NLP paper–review pairs in NovBench.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of specialized LLMs | 8 | models | 6 |
| SEA-S zero-shot Relevance | 3.6304 | 1-5 scale | 6 |
| SEA-S few-shot Relevance | 3.4091 | 1-5 scale | 6 |
| SEA-S RAG Relevance | 3.5170 | 1-5 scale | 6 |
| SEA-S zero-shot Clarity | 0.6630 | 0-1 score | 6 |
| SEA-S few-shot Clarity | 0.6519 | 0-1 score | 6 |
| SEA-S RAG Clarity | 0.6662 | 0-1 score | 6 |
| SEA-S zero-shot Correctness (DistAcc) | 0.7162 | 0-1 score | 6 |
| SEA-S few-shot Correctness (DistAcc) | 0.7149 | 0-1 score | 6 |
| SEA-S RAG Correctness (DistAcc) | 0.6740 | 0-1 score | 6 |
| SEA-E zero-shot Coverage | 0.2610 | proportion | 6 |
| SEA-E few-shot Coverage | 0.2483 | proportion | 6 |
| SEA-E RAG Coverage | 0.2712 | proportion | 6 |
| CycleReviewer-70B zero-shot Relevance | 3.4632 | 1-5 scale | 6 |
| CycleReviewer-70B zero-shot Correctness (DistAcc) | 0.6326 | 0-1 score | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Model input and prompting

- [[sysrev/dgraph/caveats/CVT - Introductions omit evidence|CVT V-V1 - Using only research report introductions can leave out methods and results needed to judge novelty.]]: The model comparison does not show how the same systems would perform with full reports

- [[sysrev/dgraph/caveats/CVT - The prompts were simple|CVT V-V4 - The benchmark tests simple prompts, not advanced prompting or multi-agent review.]]: The model comparison does not extend to advanced prompting or multi-agent setups

#### Dataset coverage

- [[sysrev/dgraph/caveats/CVT - Reviews mostly cover accepted work|CVT V-V2 - The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark.]]: Relative model performance may change when rejected submissions are better represented

- [[sysrev/dgraph/caveats/CVT - The sample comes from NLP venues|CVT V-V3 - A benchmark drawn from a few NLP conferences may not generalize to venues with different review criteria.]]: Model rankings on NLP reports need not hold in other research fields

#### Evaluation granularity

- [[sysrev/dgraph/caveats/CVT - Main scores do not weight reviewer confidence|CVT V-V5 - The benchmark uses human review comments without accounting for how confident reviewers are in their judgments.]]: The benchmark comparison does not weight human review comments by reviewer confidence

- [[sysrev/dgraph/caveats/CVT - Report type is not novelty type|CVT V-V6 - The analysis pools different kinds of novelty, so it cannot show how well models judge methodological novelty on its own.]]: The overall comparison may hide differences between models on specific kinds of novelty

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]: The model comparison shows whether the coverage gap extends beyond a single model or setup
- [[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new|CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]]: The broader model comparison helps distinguish clear writing from substantive novelty assessment


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/d02feab49763.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/0778c1503845.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/6afb83e00c6e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/5d4f12017abb.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/3aa4ff4e928c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/98d5de220de9.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/387c77714a6e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/f40aef5da2ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/dbc69868893b.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/809b5573d701.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/219a31590396.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/fc3d6149a147.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/33e6d14b4578.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/243801ed10b4.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-05 23:59 | `caption-verify-v1.md` (not in a git repository) | `responses/ad4058b85e89.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_e1-novelty (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - SEA-S and SEA-E assessed novelty in 1,684 NovBench NLP research reports, with SEA-S beating SEA-E on zero-shot correctness but trailing it on coverage (correctness 0.72 vs. 0.68; coverage 0.26 vs. 0.26). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares top peer-review-specialized LLMs against general-purpose LLMs on novelty evaluation. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do/CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]; [[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new/CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-521b-7621-b9d6-873d57277b9f |
| `draftID` | E-F4 |
| `title` | Review-tuned models led on different measures |
| `summary` | Review-tuned models led on different measures. Without examples, SEA-S had higher Correctness than SEA-E (0.7162 versus 0.6834), but lower Coverage (0.2576 versus 0.2610) (Table 2, p. 6). SEA-E reached Coverage of 0.2712 with retrieval, the highest in the main comparison (Table 2, p. 6). |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.91 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Novelty assessment |

</details>
