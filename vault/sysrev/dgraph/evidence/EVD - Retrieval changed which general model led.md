---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini-2.5-flash assessed novelty in 1,684 NovBench NLP research reports with retrieval, beating GPT-4o on relevance, coverage, and clarity but losing on correctness (3.51 vs. 3.45; 0.23 vs. 0.22; 0.67 vs. 0.67; 0.59 vs. 0.70)."
evd_tier: primary
evd_tier_reason: "Directly evaluates general-purpose LLMs under RAG prompting and quantifies RAG trade-offs."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Giving LLMs retrieved material alone does not make them reliable judges of research novelty|CLM C-C1a - Giving LLMs retrieved material alone does not make them reliable judges of research novelty.]]"
  - "[[sysrev/dgraph/claims/CLM - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty|CLM C-C1b - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new|CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-4f90-7d99-9a0f-982b98438e86
draftID: E-F3
title: "Retrieval changed which general model led"
summary: "Retrieval changed which general model led. With retrieval, Gemini-2.5-flash edged GPT-4o on Relevance (3.5089 versus 3.4481) and Coverage (0.2270 versus 0.2237) (Table 2, p. 6). Gemini-2.5-flash also scored slightly higher on Clarity (0.6682 versus 0.6668) but lower on Correctness (0.5923 versus 0.6965) (Table 2, p. 6). Across models, retrieval generally improved Clarity but reduced Relevance ..."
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
check_decision_model_score: 0.80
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

Gemini-2.5-flash assessed novelty in 1,684 NovBench NLP research reports with retrieval, beating GPT-4o on relevance, coverage, and clarity but losing on correctness (3.51 vs. 3.45; 0.23 vs. 0.22; 0.67 vs. 0.67; 0.59 vs. 0.70).

> "Gemini-2.5-flash 3.4711 0.2120 0.6414 0.6011 3.4726 0.2364 0.6573 0.6590 3.5089 0.2270 0.6682 0.5923"<span class="cite" data-cite="Wu et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Wu et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 6
> **Caption:** Table 2 of Wu et al. 2026, the table that the numbers come from.
>
> ![[wuNovBenchEvaluatingLarge2026-src-table2-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Quality of free-form novelty evaluations across Relevance, Coverage, Clarity, and Correctness.
>
> **Outcome measured:** accuracy: Relevance (AvgIMS) = 3.5089 1-5 scale (PDF page 6); accuracy: Coverage = 0.2270 proportion (PDF page 6); accuracy: Clarity = 0.6682 0-1 score (PDF page 6); accuracy: Correctness (DistAcc) = 0.6965 0-1 score (PDF page 6).
>
> **Index test (AI system):** 11 general-purpose LLMs with RAG prompting (top-5 retrieved titles and abstracts from ACL/EMNLP/NAACL 2019–2022) and greedy decoding.

### How?

> **Reference test:** Introduction novelty descriptions and sentiment-structured human reviewer novelty evaluations.

### When?

> **Timeframe:** EMNLP 2023 papers; 2019–2022 ACL Anthology RAG corpus; models cited 2024–2025; exact run dates not reported.

### Who?

> **Population:** 1,684 EMNLP 2023 NLP paper–review pairs in NovBench.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of retrieved papers in RAG | 5 | papers | 16 |
| RAG corpus start year | 2019 | year | 16 |
| RAG corpus end year | 2022 | year | 16 |
| Gemini-2.5-flash RAG Relevance | 3.5089 | 1-5 scale | 6 |
| Gemini-2.5-flash RAG Coverage | 0.2270 | proportion | 6 |
| Gemini-2.5-flash RAG Clarity | 0.6682 | 0-1 score | 6 |
| GPT-4o RAG Correctness (DistAcc) | 0.6965 | 0-1 score | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Benchmark data sources

- [[sysrev/dgraph/caveats/CVT - Reviews mostly cover accepted work|CVT V-V2 - The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark.]]: The retrieval comparison does not show how retrieval performs on a representative mix of submissions

- [[sysrev/dgraph/caveats/CVT - The sample comes from NLP venues|CVT V-V3 - A benchmark drawn from a few NLP conferences may not generalize to venues with different review criteria.]]: Retrieval performance may differ where relevant literature and novelty criteria differ

#### Input and prompting scope

- [[sysrev/dgraph/caveats/CVT - Introductions omit evidence|CVT V-V1 - Using only research report introductions can leave out methods and results needed to judge novelty.]]: Retrieved material does not replace missing methods and results from the target report

- [[sysrev/dgraph/caveats/CVT - The prompts were simple|CVT V-V4 - The benchmark tests simple prompts, not advanced prompting or multi-agent review.]]: Basic retrieval does not establish what more elaborate retrieval workflows could achieve

#### Evaluation granularity

- [[sysrev/dgraph/caveats/CVT - Main scores do not weight reviewer confidence|CVT V-V5 - The benchmark uses human review comments without accounting for how confident reviewers are in their judgments.]]: Retrieval scores do not account for uncertainty in the reviewer judgments used as a reference

- [[sysrev/dgraph/caveats/CVT - Report type is not novelty type|CVT V-V6 - The analysis pools different kinds of novelty, so it cannot show how well models judge methodological novelty on its own.]]: The retrieval results do not show whether retrieval helps with some kinds of novelty more than others

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Giving LLMs retrieved material alone does not make them reliable judges of research novelty|CLM C-C1a - Giving LLMs retrieved material alone does not make them reliable judges of research novelty.]]: The retrieval results directly test whether access to related material resolves weaknesses in novelty assessment
- [[sysrev/dgraph/claims/CLM - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty|CLM C-C1b - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty.]]: The retrieval condition tests another way of changing what the model sees in the prompt
- [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]: Retrieval-based coverage tests whether related material helps models address reviewer priorities
- [[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new|CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]]: The retrieval results let clarity be compared with coverage and correctness under added context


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
| `aliases` | EVD - Gemini-2.5-flash assessed novelty in 1,684 NovBench NLP research reports with retrieval, beating GPT-4o on relevance, coverage, and clarity but losing on correctness (3.51 vs. 3.45; 0.23 vs. 0.22; 0.67 vs. 0.67; 0.59 vs. 0.70). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates general-purpose LLMs under RAG prompting and quantifies RAG trade-offs. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Giving LLMs retrieved material alone does not make them reliable judges of research novelty/CLM C-C1a - Giving LLMs retrieved material alone does not make them reliable judges of research novelty.]]; [[sysrev/dgraph/claims/CLM - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty/CLM C-C1b - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty.]]; [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do/CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]; [[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new/CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-4f90-7d99-9a0f-982b98438e86 |
| `draftID` | E-F3 |
| `title` | Retrieval changed which general model led |
| `summary` | Retrieval changed which general model led. With retrieval, Gemini-2.5-flash edged GPT-4o on Relevance (3.5089 versus 3.4481) and Coverage (0.2270 versus 0.2237) (Table 2, p. 6). Gemini-2.5-flash also scored slightly higher on Clarity (0.6682 versus 0.6668) but lower on Correctness (0.5923 versus 0.6965) (Table 2, p. 6). Across models, retrieval generally improved Clarity but reduced Relevance ... |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.8 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Novelty assessment |

</details>
