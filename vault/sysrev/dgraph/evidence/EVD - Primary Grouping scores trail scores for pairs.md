---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - 12 frontier LLMs scored lower when grouping computing research reports by similarity in 85 cases from arXiv surveys than when judging pairs (mean verified F1 score: 17% task, 8% problem, 7% method; 38 to 62% of the pairwise scores)."
evd_tier: primary
evd_tier_reason: "Directly evaluates frontier LLMs on the multi-paper novelty grouping task."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs|CLM C-C2 - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-8425-7633-9ca8-1c1b7401b0c9
draftID: E-F9
title: "Primary: Grouping scores trail scores for pairs"
summary: "Primary: Grouping scores trail scores for pairs. Across 85 grouping cases, mean Verified F1 was 17% for task, 8% for problem, and 7% for method (Section 5.3, p. 8). That was 38–62% of the corresponding pairwise scores (Section 5.3, p. 8)."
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
page: "8"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.82
check_writing_rules: "numbers not on the extraction card: -62"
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

12 frontier LLMs scored lower when grouping computing research reports by similarity in 85 cases from arXiv surveys than when judging pairs (mean verified F1 score: 17% task, 8% problem, 7% method; 38 to 62% of the pairwise scores).

> "Panel-mean Verified F1 drops to 17%, 8%, and 7% for task, problem, and method. These scores retain only 38–62% of the corresponding pairwise values."<span class="cite" data-cite="Zhang et al., 2026, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Zhang et al., 2026, p. 8, Results, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F9-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Multi-paper similarity partitioning on task, problem, and method with faithful collective evidence.
>
> **Outcome measured:** accuracy: Panel-mean Verified F1 (Task) = 17 % (PDF page 8); accuracy: Panel-mean Verified F1 (Problem) = 8 % (PDF page 8); accuracy: Panel-mean Verified F1 (Method) = 7 % (PDF page 8); accuracy: Verified F1 (GPT-5.5, Task) = 41.7 % (PDF page 8); accuracy: Verified F1 (GPT-5.5, Problem) = 25.2 % (PDF page 8); accuracy: Verified F1 (GPT-5.5, Method) = 16.7 % (PDF page 8).
>
> **Index test (AI system):** 12 frontier LLMs with multi-paper grouping JSON prompts, full-paper content, temperature 0.6, n=3 runs.

### How?

> **Reference test:** Human-verified survey co-citation similarity partitions, subgroup-level verbatim evidence check, and external LLM mismatch judge.

### When?

> **Timeframe:** 2023–2024 arXiv surveys; model release and run dates Not reported.

### Who?

> **Population:** 50 multi-paper sets (85 grouping instances: 44 task, 13 problem, 28 method) from 2023–2024 CS arXiv surveys.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Multi-paper grouping instances | 85 | instances | 8 |
| Evaluated frontier models | 12 | models | 8 |
| Panel-mean Verified F1 Task | 17 | % | 8 |
| Panel-mean Verified F1 Problem | 8 | % | 8 |
| Panel-mean Verified F1 Method | 7 | % | 8 |
| Retention of pairwise Verified F1 | 38–62 | % | 8 |
| GPT-5.5 Task VF1 | 41.7 | % | 8 |
| GPT-5.5 Problem VF1 | 25.2 | % | 8 |
| GPT-5.5 Method VF1 | 16.7 | % | 8 |
| GPT-5.4-mini Task VF1 | 28.9 | % | 8 |
| GPT-5.4-mini Problem VF1 | 14.6 | % | 8 |
| Gemini 3.1 Flash-Lite Method VF1 | 10.1 | % | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]: The grouping results do not establish performance on literature from other fields
- [[sysrev/dgraph/caveats/CVT - Scores depend on the judge|CVT V-V2 - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.]]: A different evidence judge could alter the comparison between grouping and pairwise scores
- [[sysrev/dgraph/caveats/CVT - No search test|CVT V-V5 - NovGauge tests novelty judgments once candidate reports are supplied, not whether models can find relevant prior work.]]: Grouping scores apply to supplied sets, not to candidate sets a model finds itself
- [[sysrev/dgraph/caveats/CVT - Survey sources are concentrated|CVT V-V6 - The ten most-used surveys supply more than half of the verified survey sentences.]]: The survey sentences used to build grouping examples are concentrated in a few sources

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs|CLM C-C2 - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs.]]: The pairwise and grouping comparison shows a larger drop in verified performance for grouping
- [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]: The grouping results extend the reliability concern beyond pairwise comparisons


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
| `aliases` | EVD - 12 frontier LLMs scored lower when grouping computing research reports by similarity in 85 cases from arXiv surveys than when judging pairs (mean verified F1 score: 17% task, 8% problem, 7% method; 38 to 62% of the pairwise scores). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates frontier LLMs on the multi-paper novelty grouping task. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs/CLM C-C2 - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs.]]; [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence/CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-8425-7633-9ca8-1c1b7401b0c9 |
| `draftID` | E-F9 |
| `title` | Primary: Grouping scores trail scores for pairs |
| `summary` | Primary: Grouping scores trail scores for pairs. Across 85 grouping cases, mean Verified F1 was 17% for task, 8% for problem, and 7% for method (Section 5.3, p. 8). That was 38–62% of the corresponding pairwise scores (Section 5.3, p. 8). |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | numbers not on the extraction card: -62 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |
| `taskType` | Novelty assessment |

</details>
