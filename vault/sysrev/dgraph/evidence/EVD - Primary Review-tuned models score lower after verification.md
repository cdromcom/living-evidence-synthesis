---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - DeepReviewer-14B beat CycleReviewer-8B at judging novelty overlap in full computing research reports from ICLR and arXiv surveys (verified F1 score, task, problem, and method: 15.9%, 15.7%, and 9.7% vs. 2.4%, 2.9%, and 0.5%)."
evd_tier: primary
evd_tier_reason: "Directly evaluates specialised peer-review fine-tuned LLMs on per-dimension novelty assessment."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-7e53-7091-879f-1d17a3fdde7a
draftID: E-F3
title: "Primary: Review-tuned models score lower after verification"
summary: "Primary: Review-tuned models score lower after verification. DeepReviewer-14B scored 15.9%, 15.7%, and 9.7% Verified F1 for task, problem, and method, below the leaders on each dimension (Table 3, p. 7). CycleReviewer-8B scored 2.4%, 2.9%, and 0.5%, respectively, below DeepReviewer-14B throughout (Table 3, p. 7). This finding is not yet confirmed by a human."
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
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.89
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

DeepReviewer-14B beat CycleReviewer-8B at judging novelty overlap in full computing research reports from ICLR and arXiv surveys (verified F1 score, task, problem, and method: 15.9%, 15.7%, and 9.7% vs. 2.4%, 2.9%, and 0.5%).

> "Notably, CycleReviewer-8B and DeepReviewer-14B reach at most 15.9% Verified F1, suggesting that review-oriented fine-tuning does not necessarily transfer to fine-grained, evidence-grounded novelty judgment."<span class="cite" data-cite="Zhang et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Zhang et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F3-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 7
> **Caption:** Table 3 of Zhang et al. 2026, the table that the numbers come from.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-src-table3-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Per-dimension novelty overlap (task, problem, method) with faithful evidence and reasoning.
>
> **Outcome measured:** accuracy: Verified F1 (DeepReviewer-14B, Task) = 15.9 % (PDF page 7); accuracy: Verified F1 (DeepReviewer-14B, Problem) = 15.7 % (PDF page 7); accuracy: Verified F1 (DeepReviewer-14B, Method) = 9.7 % (PDF page 7); accuracy: Verified F1 (CycleReviewer-8B, Task) = 2.4 % (PDF page 7); accuracy: Verified F1 (CycleReviewer-8B, Problem) = 2.9 % (PDF page 7); accuracy: Verified F1 (CycleReviewer-8B, Method) = 0.5 % (PDF page 7); accuracy: Hallucination Rate (CycleReviewer-8B, Method) = 39.0 % (PDF page 7).
>
> **Index test (AI system):** DeepReviewer-14B and CycleReviewer-8B with dimension-specific JSON prompts, temperature 0.6, n=3 runs.

### How?

> **Reference test:** Human-adjudicated per-dimension overlap labels, verbatim evidence check, and GPT-5.2 mismatch judge.

### When?

> **Timeframe:** ICLR 2023–2026 forums, 2023–2024 arXiv surveys; model release and run dates Not reported.

### Who?

> **Population:** 619 CS/AI paper pairs (875 dimension-specific instances) from ICLR 2023–2026 reviews and 2023–2024 CS arXiv surveys.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| DeepReviewer-14B Task VF1 | 15.9 | % | 7 |
| DeepReviewer-14B Problem VF1 | 15.7 | % | 7 |
| DeepReviewer-14B Method VF1 | 9.7 | % | 7 |
| CycleReviewer-8B Task VF1 | 2.4 | % | 7 |
| CycleReviewer-8B Problem VF1 | 2.9 | % | 7 |
| CycleReviewer-8B Method VF1 | 0.5 | % | 7 |
| CycleReviewer-8B Method Hal | 39.0 | % | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]: The comparison does not establish how the models rank outside this corpus
- [[sysrev/dgraph/caveats/CVT - Scores depend on the judge|CVT V-V2 - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.]]: Comparisons based on verified model scores may shift with a substitute judge
- [[sysrev/dgraph/caveats/CVT - Few negative problem examples|CVT V-V3 - Uneven counts of negative cases make F1 estimates less stable for the problem dimension, which has only 33 negatives.]]: Model comparisons on problem-level novelty are less precise because negatives are scarce

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]: The model comparison shows that evidence grounding remains a problem across systems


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
| `aliases` | EVD - DeepReviewer-14B beat CycleReviewer-8B at judging novelty overlap in full computing research reports from ICLR and arXiv surveys (verified F1 score, task, problem, and method: 15.9%, 15.7%, and 9.7% vs. 2.4%, 2.9%, and 0.5%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates specialised peer-review fine-tuned LLMs on per-dimension novelty assessment. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence/CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-7e53-7091-879f-1d17a3fdde7a |
| `draftID` | E-F3 |
| `title` | Primary: Review-tuned models score lower after verification |
| `summary` | Primary: Review-tuned models score lower after verification. DeepReviewer-14B scored 15.9%, 15.7%, and 9.7% Verified F1 for task, problem, and method, below the leaders on each dimension (Table 3, p. 7). CycleReviewer-8B scored 2.4%, 2.9%, and 0.5%, respectively, below DeepReviewer-14B throughout (Table 3, p. 7). This finding is not yet confirmed by a human. |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.89 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |
| `taskType` | Novelty assessment |

</details>
