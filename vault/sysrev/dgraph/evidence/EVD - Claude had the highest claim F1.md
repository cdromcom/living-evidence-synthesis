---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 3.5 and Ministral-8B extracted claims from 100 AI and machine learning research reports, with Claude 3.5 matching human annotations better (best F1 score: 0.59 vs. 0.48)."
evd_tier: primary
evd_tier_reason: "Directly evaluates LLM accuracy on scientific claim extraction, one of the core capabilities targeted by Q1–Q3."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence|CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-daff-7f9d-88d3-ed42501264d0
draftID: E-F1
title: "Claude had the highest claim F1"
summary: "Claude had the highest claim F1. Primary result. Against human claim annotations, Claude 3.5 scored 0.59, LLaMA-70B scored 0.58, and Ministral-8B scored 0.48 in the best-performance table (Table 2, p. 2361). In that table, GPT-4-Turbo had the highest claim precision at 0.66, while Phi-3.5-MoE had the highest claim recall at 0.72 (Table 2, p. 2361)."
source: "[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]"
citekey: javajiCanAIValidate2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
  - "paper/javajiCanAIValidate2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.86
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 67pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]

## Evidence

Claude 3.5 and Ministral-8B extracted claims from 100 AI and machine learning research reports, with Claude 3.5 matching human annotations better (best F1 score: 0.59 vs. 0.48).

> "Claude 3.5 0.59 0.62 0.60 0.42 0.33 0.66"<span class="cite" data-cite="Javaji et al., 2025, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Javaji et al., 2025, p. 7, Results, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Identification of core scientific claims in full-length papers..
>
> **Outcome measured:** accuracy: F1 = 0.56 proportion (PDF page 7); accuracy: Precision = 0.66 proportion (PDF page 7); accuracy: Recall = 0.57 proportion (PDF page 7); accuracy: F1 = 0.59 proportion (PDF page 7); accuracy: Precision = 0.62 proportion (PDF page 7); accuracy: Recall = 0.60 proportion (PDF page 7); accuracy: F1 = 0.54 proportion (PDF page 7); accuracy: Precision = 0.48 proportion (PDF page 7); accuracy: Recall = 0.64 proportion (PDF page 7); accuracy: F1 = 0.58 proportion (PDF page 7); accuracy: Precision = 0.60 proportion (PDF page 7); accuracy: Recall = 0.56 proportion (PDF page 7); accuracy: F1 = 0.48 proportion (PDF page 7); accuracy: Precision = 0.39 proportion (PDF page 7); accuracy: Recall = 0.61 proportion (PDF page 7); accuracy: F1 = 0.50 proportion (PDF page 7); accuracy: Precision = 0.40 proportion (PDF page 7); accuracy: Recall = 0.72 proportion (PDF page 7).
>
> **Index test (AI system):** Six LLMs (GPT-4-Turbo, Claude-3-5-sonnet-20241022, Gemini-Exp_1114, Llama-3.1-Nemotron-70B-Instruct-HF, Ministral-8B-Instruct-2410, Phi-3.5-MoE-instruct) with deterministic decoding and three prompting strategies..

### How?

> **Reference test:** Human expert annotations by four PhD students using Intersection over Union span matching..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025 (Claude 20241022, Ministral 2410, Gemini-Exp_1114); exact evaluation dates Not reported..

### Who?

> **Population:** 100 full-length, non-math-intensive AI/ML research papers under 20 pages from 2024 (331 unique claims)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Unique papers evaluated | 100 | papers | 3 |
| GPT-4-Turbo Best Claim F1 | 0.56 | proportion | 7 |
| GPT-4-Turbo Best Claim Precision | 0.66 | proportion | 7 |
| GPT-4-Turbo Best Claim Recall | 0.57 | proportion | 7 |
| Claude 3.5 Best Claim F1 | 0.59 | proportion | 7 |
| Claude 3.5 Best Claim Precision | 0.62 | proportion | 7 |
| Claude 3.5 Best Claim Recall | 0.60 | proportion | 7 |
| Gemini-Exp_1114 Best Claim F1 | 0.54 | proportion | 7 |
| Gemini-Exp_1114 Best Claim Precision | 0.48 | proportion | 7 |
| Gemini-Exp_1114 Best Claim Recall | 0.64 | proportion | 7 |
| LLaMA-70B Best Claim F1 | 0.58 | proportion | 7 |
| LLaMA-70B Best Claim Precision | 0.60 | proportion | 7 |
| LLaMA-70B Best Claim Recall | 0.56 | proportion | 7 |
| Ministral-8B Best Claim F1 | 0.48 | proportion | 7 |
| Ministral-8B Best Claim Precision | 0.39 | proportion | 7 |
| Ministral-8B Best Claim Recall | 0.61 | proportion | 7 |
| Phi-3.5-MoE Best Claim F1 | 0.50 | proportion | 7 |
| Phi-3.5-MoE Best Claim Precision | 0.40 | proportion | 7 |
| Phi-3.5-MoE Best Claim Recall | 0.72 | proportion | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]: Claim extraction may differ in reports from other fields or with denser mathematics
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: The claim extraction results cover only the architectures tested

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence|CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]]: The claim extraction results show how precisely models identify explicit claims


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/9ce43f403ef1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/a07d083d6d94.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/c7a5d5059ed5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f03a6dc1af14.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/9de2c272e245.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/adc82e67262f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/95688a947f58.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/254cbd7c7d0e.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f0d0c6b3f4d1.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/cdad42839ed4.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/a729973bae22.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/21411dd23e17.txt` |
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
| `aliases` | EVD - Claude 3.5 and Ministral-8B extracted claims from 100 AI and machine learning research reports, with Claude 3.5 matching human annotations better (best F1 score: 0.59 vs. 0.48). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates LLM accuracy on scientific claim extraction, one of the core capabilities targeted by Q1–Q3. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence/CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-daff-7f9d-88d3-ed42501264d0 |
| `draftID` | E-F1 |
| `title` | Claude had the highest claim F1 |
| `summary` | Claude had the highest claim F1. Primary result. Against human claim annotations, Claude 3.5 scored 0.59, LLaMA-70B scored 0.58, and Ministral-8B scored 0.48 in the best-performance table (Table 2, p. 2361). In that table, GPT-4-Turbo had the highest claim precision at 0.66, while Phi-3.5-MoE had the highest claim recall at 0.72 (Table 2, p. 2361). |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.86 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
