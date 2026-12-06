---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude 3.5 Sonnet took less time than Gemini-Exp_1114 to extract and link claims and evidence in 100 CLAIM-BENCH research reports in artificial intelligence and machine learning (Single-Pass: 31 vs. 682 seconds; Three-Pass: 46 vs. 303 seconds)."
evd_tier: secondary
evd_tier_reason: "Quantifies execution-time overhead across models and prompting strategies to contextualize the recall-vs-cost trade-off."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence|CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-e346-7d0f-9ff5-0365b3c5214d
draftID: E-F11
title: "Single-Pass usually took less time"
summary: "Single-Pass usually took less time. Secondary result. Figure 7 labels Claude’s end-to-end time at 31 seconds versus Gemini’s 682 for Single-Pass, and 46 versus 303 for Three-Pass (Figure 7, p. 2378). The highest One-by-One times are not yet confirmed by a human."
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
page: "24"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.87
check_writing_rules: "flagged: caps_ok"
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

Claude 3.5 Sonnet took less time than Gemini-Exp_1114 to extract and link claims and evidence in 100 CLAIM-BENCH research reports in artificial intelligence and machine learning (Single-Pass: 31 vs. 682 seconds; Three-Pass: 46 vs. 303 seconds).

> "Figure 7: Execution time comparison (box plots): Single-Pass (■) is fastest, One-by-One (■) is slowest. Models vary greatly in speed (e.g., Claude consistently fast; LLaMA/Phi often requiring >1000s)."<span class="cite" data-cite="Javaji et al., 2025, p. 24, Appendix">1</span>

> [!grounding]- Grounding screenshot: quote, p. 24
> **Caption:** The quote from Javaji et al., 2025, p. 24, Appendix, highlighted on the page.
>
> ![[javajiCanAIValidate2025-evd-E-F11-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Runtime / computational latency to generate structured claim–evidence outputs..
>
> **Outcome measured:** time: Overall mean execution time = 548.5 seconds (PDF page 24); time: Execution time = 163 seconds (PDF page 24); time: Execution time = 60 seconds (PDF page 24); time: Execution time = 814 seconds (PDF page 24); time: Execution time = 303 seconds (PDF page 24); time: Execution time = 682 seconds (PDF page 24); time: Execution time = 2036 seconds (PDF page 24); time: Execution time = 46 seconds (PDF page 24); time: Execution time = 31 seconds (PDF page 24); time: Execution time = 613 seconds (PDF page 24); time: Execution time = 307 seconds (PDF page 24); time: Execution time = 161 seconds (PDF page 24); time: Execution time = 1395 seconds (PDF page 24); time: Execution time = 333 seconds (PDF page 24); time: Execution time = 111 seconds (PDF page 24); time: Execution time = 300 seconds (PDF page 24); time: Execution time = 615 seconds (PDF page 24); time: Execution time = 296 seconds (PDF page 24); time: Execution time = 2642 seconds (PDF page 24).
>
> **Index test (AI system):** Six LLMs (GPT-4-Turbo, Gemini-Exp_1114, Claude 3.5 Sonnet, LLaMA-70B, Ministral-8B, Phi-3.5-MoE) under Three-Pass, Single-Pass, and One-by-One prompting..

### How?

> **Reference test:** Cross-model and cross-strategy execution time comparisons..

### When?

> **Timeframe:** 2024 papers; model releases 2024–2025; exact run dates Not reported..

### Who?

> **Population:** 100 full-length 2024 AI/ML research papers in CLAIM-BENCH..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/javajiCanAIValidate2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Overall mean execution time | 548.5 | seconds | 24 |
| Filtered extreme outliers | 117 | runs | 24 |
| Plot y-axis cap | 1600 | seconds | 24 |
| GPT 3-pass execution time | 163 | seconds | 24 |
| GPT 1-pass execution time | 60 | seconds | 24 |
| GPT 1-by-1 execution time | 814 | seconds | 24 |
| Gemini 3-pass execution time | 303 | seconds | 24 |
| Gemini 1-pass execution time | 682 | seconds | 24 |
| Gemini 1-by-1 execution time | 2036 | seconds | 24 |
| Claude 3-pass execution time | 46 | seconds | 24 |
| Claude 1-pass execution time | 31 | seconds | 24 |
| Claude 1-by-1 execution time | 613 | seconds | 24 |
| LLaMA 3-pass execution time | 307 | seconds | 24 |
| LLaMA 1-pass execution time | 161 | seconds | 24 |
| LLaMA 1-by-1 execution time | 1395 | seconds | 24 |
| Ministral 3-pass execution time | 333 | seconds | 24 |
| Ministral 1-pass execution time | 111 | seconds | 24 |
| Ministral 1-by-1 execution time | 300 | seconds | 24 |
| Phi 3-pass execution time | 615 | seconds | 24 |
| Phi 1-pass execution time | 296 | seconds | 24 |
| Phi 1-by-1 execution time | 2642 | seconds | 24 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]: The timing comparison does not cover architectures designed for long reports
- [[sysrev/dgraph/caveats/CVT - Timing includes service delays|CVT V-V5 - Gemini's measured runtime included delays from the API and rate limiting.]]: The measured time difference includes service delays as well as model processing time
- [[sysrev/dgraph/caveats/CVT - Incomplete sentence-distance comparison|CVT V-V6 - The sentence distance analysis omitted One-by-One prompting for Gemini and Ministral.]]: The missing distance results prevent matching those One-by-One timing entries to distance results

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence|CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]]: The runtime comparison shows the speed differences behind the trade-off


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
| `aliases` | EVD - Claude 3.5 Sonnet took less time than Gemini-Exp_1114 to extract and link claims and evidence in 100 CLAIM-BENCH research reports in artificial intelligence and machine learning (Single-Pass: 31 vs. 682 seconds; Three-Pass: 46 vs. 303 seconds). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Quantifies execution-time overhead across models and prompting strategies to contextualize the recall-vs-cost trade-off. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Prompting strategies trade speed for output quality when LLMs trace claims to evidence/CLM C-C3a - Prompting strategies trade speed for output quality when LLMs trace claims to evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-e346-7d0f-9ff5-0365b3c5214d |
| `draftID` | E-F11 |
| `title` | Single-Pass usually took less time |
| `summary` | Single-Pass usually took less time. Secondary result. Figure 7 labels Claude’s end-to-end time at 31 seconds versus Gemini’s 682 for Single-Pass, and 46 versus 303 for Three-Pass (Figure 7, p. 2378). The highest One-by-One times are not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 24 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.87 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `taskType` | Claim verification and conclusion judging |

</details>
