---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Reviewer2 assessed novelty in 1,684 NovBench NLP research reports and scored worse with retrieval than with zero-shot prompting (relevance 0.16 vs. 1.84; coverage 0.00 vs. 0.04; correctness 0.07 vs. 0.45)."
evd_tier: primary
evd_tier_reason: "Reveals severe performance degradation and instruction-following failures in five fine-tuned peer-review models."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]"
  - "[[sysrev/dgraph/claims/CLM - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions|CLM C-C5 - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-54b1-72d8-9e83-1959763218ff
draftID: E-F5
title: "Some review-tuned models struggled with instructions"
summary: "Some review-tuned models struggled with instructions. Reviewer2’s Relevance fell from 1.8377 without examples to 0.1556 with retrieval, and Coverage fell from 0.0408 to 0.0000 (Table 2, p. 6). The paper shows repeated characters from Reviewer2 and empty assessments from DeepReviewer, rather than the requested novelty comments (Figure 3, p. 8; Appendix F, p. 17)."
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
check_decision_model_score: 0.88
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

Reviewer2 assessed novelty in 1,684 NovBench NLP research reports and scored worse with retrieval than with zero-shot prompting (relevance 0.16 vs. 1.84; coverage 0.00 vs. 0.04; correctness 0.07 vs. 0.45).

> "Reviewer2 1.8377 0.0408 0.4496 0.4517 0.9993 0.0013 0.3402 0.4083 0.1556 0.0000 0.0184 0.0709"<span class="cite" data-cite="Wu et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Wu et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-evd-E-F5-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 6
> **Caption:** Table 2 of Wu et al. 2026, the table that the numbers come from.
>
> ![[wuNovBenchEvaluatingLarge2026-src-table2-p6.png]]


> [!grounding]- Grounding screenshot: Figure 3, p. 8
> **Caption:** Figure 3 of Wu et al. 2026, the table that the numbers come from.
>
> ![[wuNovBenchEvaluatingLarge2026-src-figure3-p8.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Quality of novelty evaluations and instruction-following failures (repetitive characters, empty/null outputs, prompt leakage).
>
> **Outcome measured:** accuracy: Relevance (AvgIMS) = 1.8377 1-5 scale (PDF page 6); accuracy: Correctness (DistAcc) = 0.4517 0-1 score (PDF page 6); accuracy: Relevance (AvgIMS) = 0.1556 1-5 scale (PDF page 6); accuracy: Coverage = 0.0000 proportion (PDF page 6); accuracy: Clarity = 0.0184 0-1 score (PDF page 6); accuracy: Correctness (DistAcc) = 0.0709 0-1 score (PDF page 6); accuracy: Relevance (AvgIMS) = 2.1293 1-5 scale (PDF page 6); accuracy: Correctness (DistAcc) = 0.2216 0-1 score (PDF page 6); accuracy: Relevance (AvgIMS) = 1.2235 1-5 scale (PDF page 6); accuracy: Correctness (DistAcc) = 0.1031 0-1 score (PDF page 6).
>
> **Index test (AI system):** Peer-review-specialized LLMs (Reviewer2, Llama-OpenReviewer-8B, DeepReviewer-7B, DeepReviewer-14B, CycleReviewer-8B) under zero-shot, few-shot, and RAG prompting.

### How?

> **Reference test:** 11 general-purpose LLMs, introduction novelty descriptions, and human reviewer novelty evaluations.

### When?

> **Timeframe:** EMNLP 2023 papers; models cited 2024–2025; exact run dates not reported.

### Who?

> **Population:** 1,684 EMNLP 2023 NLP paper–review pairs in NovBench.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of underperforming specialized LLMs | 5 | models | 6 |
| Reviewer2 zero-shot Relevance | 1.8377 | 1-5 scale | 6 |
| Reviewer2 zero-shot Correctness (DistAcc) | 0.4517 | 0-1 score | 6 |
| Reviewer2 RAG Relevance | 0.1556 | 1-5 scale | 6 |
| Reviewer2 RAG Coverage | 0.0000 | proportion | 6 |
| Reviewer2 RAG Clarity | 0.0184 | 0-1 score | 6 |
| Reviewer2 RAG Correctness (DistAcc) | 0.0709 | 0-1 score | 6 |
| Llama-OpenReviewer-8B zero-shot Relevance | 2.1293 | 1-5 scale | 6 |
| Llama-OpenReviewer-8B zero-shot Correctness (DistAcc) | 0.2216 | 0-1 score | 6 |
| Llama-OpenReviewer-8B RAG Relevance | 1.2235 | 1-5 scale | 6 |
| Llama-OpenReviewer-8B RAG Correctness (DistAcc) | 0.1031 | 0-1 score | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Introductions omit evidence|CVT V-V1 - Using only research report introductions can leave out methods and results needed to judge novelty.]]: Specialized reviewers were not tested here on the full source text
- [[sysrev/dgraph/caveats/CVT - Reviews mostly cover accepted work|CVT V-V2 - The available COLING and EMNLP peer reviews mostly cover accepted research reports, which can skew the benchmark.]]: The specialized reviewers were tested on a corpus dominated by accepted reports
- [[sysrev/dgraph/caveats/CVT - The sample comes from NLP venues|CVT V-V3 - A benchmark drawn from a few NLP conferences may not generalize to venues with different review criteria.]]: Specialized reviewers may perform differently under other venues' review criteria
- [[sysrev/dgraph/caveats/CVT - The prompts were simple|CVT V-V4 - The benchmark tests simple prompts, not advanced prompting or multi-agent review.]]: The specialized model results do not establish how those models would perform in a multi-agent workflow

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]: The specialized reviewer comparison shows whether peer-review training resolves the coverage gap
- [[sysrev/dgraph/claims/CLM - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions|CLM C-C5 - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions.]]: The specialized model results tie some performance losses to failures to follow task instructions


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
| `aliases` | EVD - Reviewer2 assessed novelty in 1,684 NovBench NLP research reports and scored worse with retrieval than with zero-shot prompting (relevance 0.16 vs. 1.84; coverage 0.00 vs. 0.04; correctness 0.07 vs. 0.45). |
| `evd_tier` | primary |
| `evd_tier_reason` | Reveals severe performance degradation and instruction-following failures in five fine-tuned peer-review models. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do/CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]; [[sysrev/dgraph/claims/CLM - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions/CLM C-C5 - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-54b1-72d8-9e83-1959763218ff |
| `draftID` | E-F5 |
| `title` | Some review-tuned models struggled with instructions |
| `summary` | Some review-tuned models struggled with instructions. Reviewer2’s Relevance fell from 1.8377 without examples to 0.1556 with retrieval, and Coverage fell from 0.0408 to 0.0000 (Table 2, p. 6). The paper shows repeated characters from Reviewer2 and empty assessments from DeepReviewer, rather than the requested novelty comments (Figure 3, p. 8; Appendix F, p. 17). |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Novelty assessment |

</details>
