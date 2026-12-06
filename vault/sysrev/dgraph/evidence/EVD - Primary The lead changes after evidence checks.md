---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5.5 led GPT-5.4-mini in judging novelty overlap in full computing research reports from ICLR and arXiv surveys (verified F1 score, task, problem, and method: 71.5%, 61.0%, and 43.1% vs. 52.1%, 37.3%, and 29.2%)."
evd_tier: primary
evd_tier_reason: "Directly reports the top-performing model and key comparators on per-dimension pairwise novelty judgment."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-7e44-7326-82fd-c4174f5ca085
draftID: E-F2
title: "Primary: The lead changes after evidence checks"
summary: "Primary: The lead changes after evidence checks. GPT-5.5 led all models on Verified F1: 71.5% for task, 61.0% for problem, and 43.1% for method (Table 3, p. 7). Runner-up GPT-5.4-mini scored 52.1%, 37.3%, and 29.2%, respectively (Table 3, p. 7). Gemini 3.1 Flash-Lite led on raw problem F1 at 89.2%, but scored 22.9% after verification (Table 3, p. 7)."
source: "[[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]"
citekey: zhangNovGaugeFineGrainedBenchmark2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/evd"
  - "paper/zhangNovGaugeFineGrainedBenchmark2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/novelty-assessment"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "7"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.94
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 78pct
taskType: "Novelty assessment"
---

## Source

[[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]

## Evidence

GPT-5.5 led GPT-5.4-mini in judging novelty overlap in full computing research reports from ICLR and arXiv surveys (verified F1 score, task, problem, and method: 71.5%, 61.0%, and 43.1% vs. 52.1%, 37.3%, and 29.2%).

> "GPT-5.5‡ 84.8 0.0 15.7 71.5 69.4 0.0 12.1 61.0 78.7 0.0 45.3 43.1"<span class="cite" data-cite="Zhang et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Zhang et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F2-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 7
> **Caption:** Table 3 of Zhang et al. 2026, the table that the numbers come from.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-src-table3-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Per-dimension novelty overlap (task, problem, method) with faithful evidence and reasoning.
>
> **Outcome measured:** accuracy: Verified F1 (GPT-5.5, Task) = 71.5 % (PDF page 7); accuracy: Raw F1 (GPT-5.5, Task) = 84.8 % (PDF page 7); accuracy: Hallucination Rate (GPT-5.5, Task) = 0.0 % (PDF page 7); accuracy: Mismatch Rate (GPT-5.5, Task) = 15.7 % (PDF page 7); accuracy: Verified F1 (GPT-5.5, Problem) = 61.0 % (PDF page 7); accuracy: Raw F1 (GPT-5.5, Problem) = 69.4 % (PDF page 7); accuracy: Hallucination Rate (GPT-5.5, Problem) = 0.0 % (PDF page 7); accuracy: Mismatch Rate (GPT-5.5, Problem) = 12.1 % (PDF page 7); accuracy: Verified F1 (GPT-5.5, Method) = 43.1 % (PDF page 7); accuracy: Raw F1 (GPT-5.5, Method) = 78.7 % (PDF page 7); accuracy: Hallucination Rate (GPT-5.5, Method) = 0.0 % (PDF page 7); accuracy: Mismatch Rate (GPT-5.5, Method) = 45.3 % (PDF page 7).
>
> **Index test (AI system):** 18 LLMs including GPT-5.5, GPT-5.4-mini, Kimi-K2.6, and Gemini 3.1 Flash-Lite with dimension-specific JSON prompts, temperature 0.6, n=3 runs.

### How?

> **Reference test:** Human-adjudicated per-dimension overlap labels, verbatim evidence check, and Gemini-3.1-Pro (for GPT family) or GPT-5.2 (for other models) mismatch judge.

### When?

> **Timeframe:** ICLR 2023–2026 forums, 2023–2024 arXiv surveys; model release and run dates Not reported.

### Who?

> **Population:** 619 CS/AI paper pairs (875 dimension-specific instances) from ICLR 2023–2026 reviews and 2023–2024 CS arXiv surveys.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Evaluated LLMs | 18 | models | 7 |
| GPT-5.5 Task VF1 | 71.5 | % | 7 |
| GPT-5.5 Task F1 | 84.8 | % | 7 |
| GPT-5.5 Task Hal | 0.0 | % | 7 |
| GPT-5.5 Task Mis | 15.7 | % | 7 |
| GPT-5.5 Problem VF1 | 61.0 | % | 7 |
| GPT-5.5 Problem F1 | 69.4 | % | 7 |
| GPT-5.5 Problem Hal | 0.0 | % | 7 |
| GPT-5.5 Problem Mis | 12.1 | % | 7 |
| GPT-5.5 Method VF1 | 43.1 | % | 7 |
| GPT-5.5 Method F1 | 78.7 | % | 7 |
| GPT-5.5 Method Hal | 0.0 | % | 7 |
| GPT-5.5 Method Mis | 45.3 | % | 7 |
| GPT-5.4-mini Task VF1 | 52.1 | % | 7 |
| GPT-5.4-mini Problem VF1 | 37.3 | % | 7 |
| GPT-5.4-mini Method VF1 | 29.2 | % | 7 |
| Kimi-K2.6 Task F1 | 87.6 | % | 7 |
| Kimi-K2.6 Task VF1 | 19.9 | % | 7 |
| Gemini 3.1 Flash-Lite Problem F1 | 89.2 | % | 7 |
| Gemini 3.1 Flash-Lite Problem VF1 | 22.9 | % | 7 |
| Gemini 3.1 Flash-Lite Method F1 | 81.9 | % | 7 |
| Gemini 3.1 Flash-Lite Method VF1 | 15.5 | % | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]: The pairwise scores may not carry over to reports in other fields
- [[sysrev/dgraph/caveats/CVT - Scores depend on the judge|CVT V-V2 - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.]]: The reported verified pairwise scores depend on which judge accepts the evidence
- [[sysrev/dgraph/caveats/CVT - Few negative problem examples|CVT V-V3 - Uneven counts of negative cases make F1 estimates less stable for the problem dimension, which has only 33 negatives.]]: Problem-level pairwise scores have fewer negative examples to constrain them
- [[sysrev/dgraph/caveats/CVT - Possible model assistance in reviews|CVT V-V4 - Some ICLR 2025-2026 reviews used to identify overlap may have been drafted with LLM assistance.]]: Some positive pairwise examples were sourced from reviews that may have had LLM drafting help
- [[sysrev/dgraph/caveats/CVT - No search test|CVT V-V5 - NovGauge tests novelty judgments once candidate reports are supplied, not whether models can find relevant prior work.]]: Pairwise scores say nothing about whether a model could find the comparison report

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]: The verified pairwise scores show weak evidence-backed overlap judgments


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 to 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 19:25 | `draft-nodes-v6.md` (not in a git repository) | `responses/5391fa34461c.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/0190fa39119d.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/5f17122fa1c2.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 19:35 | `adjudicate-v2.md` (not in a git repository) | `responses/3eb33614e5a5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/8863e00a8412.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/192e32c79dcc.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/ac82e6df59ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/bb6db54ed219.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/a26314ce572f.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/1862814dc1c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/68423f3a8dc1.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/2c5cf3672b13.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/238fedb1ddec.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 00:01 | `caption-verify-v1.md` (not in a git repository) | `responses/ec0be79396ba.txt` |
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
| `aliases` | EVD - GPT-5.5 led GPT-5.4-mini in judging novelty overlap in full computing research reports from ICLR and arXiv surveys (verified F1 score, task, problem, and method: 71.5%, 61.0%, and 43.1% vs. 52.1%, 37.3%, and 29.2%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly reports the top-performing model and key comparators on per-dimension pairwise novelty judgment. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence/CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-7e44-7326-82fd-c4174f5ca085 |
| `draftID` | E-F2 |
| `title` | Primary: The lead changes after evidence checks |
| `summary` | Primary: The lead changes after evidence checks. GPT-5.5 led all models on Verified F1: 71.5% for task, 61.0% for problem, and 43.1% for method (Table 3, p. 7). Runner-up GPT-5.4-mini scored 52.1%, 37.3%, and 29.2%, respectively (Table 3, p. 7). Gemini 3.1 Flash-Lite led on raw problem F1 at 89.2%, but scored 22.9% after verification (Table 3, p. 7). |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.94 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |
| `taskType` | Novelty assessment |

</details>
