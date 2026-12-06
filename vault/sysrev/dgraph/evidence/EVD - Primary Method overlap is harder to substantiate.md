---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5.5 and GLM-5.1 showed weaker grounding for method than task overlap in full computing research reports from ICLR and arXiv surveys (GPT-5.5 retained 55% vs. 84% of raw F1 score; GLM-5.1 hallucination rate: 27.2% vs. 0.0%)."
evd_tier: primary
evd_tier_reason: "Directly compares LLM faithfulness across novelty dimensions, showing method is the hardest to ground."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs have the hardest time backing up judgments about whether a research method is new|CLM C-C3a - LLMs have the hardest time backing up judgments about whether a research method is new.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-8040-7d81-88f1-084e6bd3c20a
draftID: E-F4
title: "Primary: Method overlap is harder to substantiate"
summary: "Primary: Method overlap is harder to substantiate. GPT-5.5 retained 55% of raw F1 for method overlap versus 84% for task overlap (Section 5.1, p. 6). GLM-5.1 cited unmatched excerpts in 27.2% of correct method-overlap judgments versus 0.0% of correct task-overlap judgments (Table 3, p. 7)."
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
check_decision_model_score: 0.93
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

GPT-5.5 and GLM-5.1 showed weaker grounding for method than task overlap in full computing research reports from ICLR and arXiv surveys (GPT-5.5 retained 55% vs. 84% of raw F1 score; GLM-5.1 hallucination rate: 27.2% vs. 0.0%).

> "Even GPT-5.5, the strongest model overall, retains 84% of its raw F1 on task but only 55% on method, confirming that method-level novelty is the most fragile setting for LLM-based review support."<span class="cite" data-cite="Zhang et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Zhang et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F4-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 7
> **Caption:** Table 3 of Zhang et al. 2026, the table that the numbers come from.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-src-table3-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Method-level versus task-level novelty overlap grounding.
>
> **Outcome measured:** accuracy: Hallucination Rate (GLM-5.1, Method) = 27.2 % (PDF page 6); accuracy: Hallucination Rate (GLM-5.1, Task) = 0.0 % (PDF page 6); accuracy: Verified F1 / Raw F1 retention (GPT-5.5, Task) = 84 % (PDF page 6); accuracy: Verified F1 / Raw F1 retention (GPT-5.5, Method) = 55 % (PDF page 6).
>
> **Index test (AI system):** 18 LLMs, specifically highlighting GLM-5.1 and GPT-5.5, full-paper pairwise prompt.

### How?

> **Reference test:** Human-adjudicated per-dimension overlap labels, verbatim evidence check, and LLM mismatch judge.

### When?

> **Timeframe:** ICLR 2023–2026 forums, 2023–2024 arXiv surveys; model release and run dates Not reported.

### Who?

> **Population:** 619 CS/AI paper pairs (875 dimension-specific instances) from ICLR 2023–2026 reviews and 2023–2024 CS arXiv surveys.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| GLM-5.1 method hallucination rate | 27.2 | % | 6 |
| GLM-5.1 task hallucination rate | 0.0 | % | 6 |
| GPT-5.5 raw F1 retention on task | 84 | % | 6 |
| GPT-5.5 raw F1 retention on method | 55 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]: The relative difficulty of the novelty dimensions may differ in other fields
- [[sysrev/dgraph/caveats/CVT - Scores depend on the judge|CVT V-V2 - Verified novelty scores depend on GPT-5.2 and Gemini-3.1-Pro, so scores from a substitute judge may not be comparable.]]: A different judge may assess evidence for individual novelty dimensions differently

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs have the hardest time backing up judgments about whether a research method is new|CLM C-C3a - LLMs have the hardest time backing up judgments about whether a research method is new.]]: The comparison across dimensions identifies method judgments as especially hard to substantiate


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
| `aliases` | EVD - GPT-5.5 and GLM-5.1 showed weaker grounding for method than task overlap in full computing research reports from ICLR and arXiv surveys (GPT-5.5 retained 55% vs. 84% of raw F1 score; GLM-5.1 hallucination rate: 27.2% vs. 0.0%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly compares LLM faithfulness across novelty dimensions, showing method is the hardest to ground. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs have the hardest time backing up judgments about whether a research method is new/CLM C-C3a - LLMs have the hardest time backing up judgments about whether a research method is new.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-8040-7d81-88f1-084e6bd3c20a |
| `draftID` | E-F4 |
| `title` | Primary: Method overlap is harder to substantiate |
| `summary` | Primary: Method overlap is harder to substantiate. GPT-5.5 retained 55% of raw F1 for method overlap versus 84% for task overlap (Section 5.1, p. 6). GLM-5.1 cited unmatched excerpts in 27.2% of correct method-overlap judgments versus 0.0% of correct task-overlap judgments (Table 3, p. 7). |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.93 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 78pct |
| `taskType` | Novelty assessment |

</details>
