---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - 18 LLMs comparing novelty in full computing research reports from ICLR and arXiv surveys scored lower after evidence checks (26% of raw F1 score retained on average; 5 of 54 model-dimension results retained at least half)."
evd_tier: primary
evd_tier_reason: "Directly measures how well LLMs retain novelty judgment performance after faithfulness verification across dimensions."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-7c52-7134-95f9-5f3cbe976dfe
draftID: E-F1
title: "Primary: Evidence checks sharply reduce pairwise scores"
summary: "Primary: Evidence checks sharply reduce pairwise scores. Across 18 models comparing full reports, Verified F1 retained 26% of raw F1 on average (Section 5.1, p. 6). Only 5 of 54 model and dimension results retained at least half their raw score (Figure 3, p. 6). Among correct overlap judgments with matched excerpts, judges flagged 72.5% as unsupported by those excerpts (Figure 4, p. 7)."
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
check_decision_model_score: 0.88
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

18 LLMs comparing novelty in full computing research reports from ICLR and arXiv surveys scored lower after evidence checks (26% of raw F1 score retained on average; 5 of 54 model-dimension results retained at least half).

> "The average model retains only 26% of its raw F1 after faithfulness filtering."<span class="cite" data-cite="Zhang et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Zhang et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Per-dimension novelty overlap (task, problem, method) with faithful verbatim evidence and logically supported reasoning.
>
> **Outcome measured:** accuracy: Mean Verified F1 / Raw F1 retention = 26 % (PDF page 6); accuracy: Mismatch Rate on non-hallucinated true positives = 72.5 % (PDF page 6).
>
> **Index test (AI system):** 18 LLMs (12 frontier, 4 mid-scale open-weight, 2 specialised peer-review models) with dimension-specific JSON prompts, temperature 0.6, n=3 runs.

### How?

> **Reference test:** Human-adjudicated per-dimension overlap labels, verbatim substring/4-gram matching, and external LLM mismatch judge (GPT-5.2 or Gemini-3.1-Pro).

### When?

> **Timeframe:** ICLR 2023–2026 forums, 2023–2024 arXiv surveys; model release and run dates Not reported.

### Who?

> **Population:** 619 CS/AI paper pairs (875 dimension-specific instances) from ICLR 2023–2026 reviews and 2023–2024 CS arXiv surveys.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Evaluated LLMs | 18 | models | 6 |
| Average raw F1 retention after faithfulness filtering | 26 | % | 6 |
| Model-dimension cells retaining >=50% raw F1 | 5 | cells | 6 |
| Total model-dimension cells | 54 | cells | 6 |
| Mismatch rate on non-hallucinated correct-positive predictions | 72.5 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]: The gap between raw and verified scores has not been tested in other disciplines
- [[sysrev/dgraph/caveats/CVT - Scores depend on the judge|CVT V-V2 - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.]]: A different judge could change the gap between raw and verified scores
- [[sysrev/dgraph/caveats/CVT - Few negative problem examples|CVT V-V3 - Uneven counts of negative cases make F1 estimates less stable for the problem dimension, which has only 33 negatives.]]: The small negative sample makes the problem-dimension scores less precise
- [[sysrev/dgraph/caveats/CVT - Possible model assistance in reviews|CVT V-V4 - Some ICLR 2025-2026 reviews used to identify overlap may have been drafted with LLM assistance.]]: Some overlap examples may have been sourced from reviews whose wording was model-assisted
- [[sysrev/dgraph/caveats/CVT - No search test|CVT V-V5 - NovGauge tests novelty judgments once candidate reports are supplied, not whether models can find relevant prior work.]]: The scores measure judgment after candidate prior reports have already been identified

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]: The gap between raw and verified scores shows weak performance under the evidence requirement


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
| `aliases` | EVD - 18 LLMs comparing novelty in full computing research reports from ICLR and arXiv surveys scored lower after evidence checks (26% of raw F1 score retained on average; 5 of 54 model-dimension results retained at least half). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures how well LLMs retain novelty judgment performance after faithfulness verification across dimensions. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence/CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-7c52-7134-95f9-5f3cbe976dfe |
| `draftID` | E-F1 |
| `title` | Primary: Evidence checks sharply reduce pairwise scores |
| `summary` | Primary: Evidence checks sharply reduce pairwise scores. Across 18 models comparing full reports, Verified F1 retained 26% of raw F1 on average (Section 5.1, p. 6). Only 5 of 54 model and dimension results retained at least half their raw score (Figure 3, p. 6). Among correct overlap judgments with matched excerpts, judges flagged 72.5% as unsupported by those excerpts (Figure 4, p. 7). |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |
| `taskType` | Novelty assessment |

</details>
