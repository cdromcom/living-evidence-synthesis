---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - 18 LLMs comparing full computing research reports from ICLR and arXiv surveys were better at ruling out overlap than detecting it (accuracy, task: 92% vs. 59%; problem: 97% vs. 51%; method: 90% vs. 47%)."
evd_tier: primary
evd_tier_reason: "Directly characterizes LLM accuracy asymmetry between detecting overlap and rejecting non-overlap."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there|CLM C-C4 - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there.]]"
refutes_CLM:
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-8055-75d5-a170-44ed59531528
draftID: E-F5
title: "Primary: Models miss overlap more than they overcall it"
summary: "Primary: Models miss overlap more than they overcall it. Models correctly ruled out overlap 92% of the time for task, 97% for problem, and 90% for method (Figure 5, p. 7). They correctly detected overlap only 59%, 51%, and 47% of the time, respectively (Figure 5, p. 7)."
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
check_detail_check: "pass (supported, supported; by another model)"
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

18 LLMs comparing full computing research reports from ICLR and arXiv surveys were better at ruling out overlap than detecting it (accuracy, task: 92% vs. 59%; problem: 97% vs. 51%; method: 90% vs. 47%).

> "Models achieve 90–97% negative accuracy but only 47–59% positive accuracy, as shown in Figure 5."<span class="cite" data-cite="Zhang et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Zhang et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-evd-E-F5-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Positive similarity detection versus negative non-similarity rejection.
>
> **Outcome measured:** accuracy: Negative Accuracy (Task) = 92 % (PDF page 7); accuracy: Negative Accuracy (Problem) = 97 % (PDF page 7); accuracy: Negative Accuracy (Method) = 90 % (PDF page 7); accuracy: Positive Accuracy (Task) = 59 % (PDF page 7); accuracy: Positive Accuracy (Problem) = 51 % (PDF page 7); accuracy: Positive Accuracy (Method) = 47 % (PDF page 7).
>
> **Index test (AI system):** 18 LLMs with dimension-specific JSON prompts, temperature 0.6, n=3 runs.

### How?

> **Reference test:** Human-adjudicated per-dimension binary overlap labels.

### When?

> **Timeframe:** ICLR 2023–2026 forums, 2023–2024 arXiv surveys; model release and run dates Not reported.

### Who?

> **Population:** 619 CS/AI paper pairs (875 dimension-specific instances) from ICLR 2023–2026 reviews and 2023–2024 CS arXiv surveys.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Evaluated LLMs | 18 | models | 7 |
| Negative accuracy range | 90–97 | % | 6 |
| Task negative accuracy | 92 | % | 7 |
| Problem negative accuracy | 97 | % | 7 |
| Method negative accuracy | 90 | % | 7 |
| Positive accuracy range | 47–59 | % | 6 |
| Task positive accuracy | 59 | % | 7 |
| Problem positive accuracy | 51 | % | 7 |
| Method positive accuracy | 47 | % | 7 |
| Survey positive accuracy range | 44–59 | % | 7 |
| Survey negative accuracy range | 90–97 | % | 7 |
| Pairs missed by all 18 LLMs (all false negatives) | 61 | pairs | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing only|CVT V-V1 - NovGauge draws only on ICLR and computer science arXiv surveys, leaving performance in other disciplines untested.]]: The study does not establish whether other fields show the same tendency to miss overlap
- [[sysrev/dgraph/caveats/CVT - Few negative problem examples|CVT V-V3 - Uneven counts of negative cases make F1 estimates less stable for the problem dimension, which has only 33 negatives.]]: Few negative cases limit how precisely false alarms can be estimated for the problem dimension
- [[sysrev/dgraph/caveats/CVT - Survey sources are concentrated|CVT V-V6 - The ten most-used surveys supply more than half of the verified survey sentences.]]: The mix of missed and spurious overlap may reflect examples from a small group of surveys

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there|CLM C-C4 - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there.]]: The error analysis shows more missed overlaps than false alarms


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
| `aliases` | EVD - 18 LLMs comparing full computing research reports from ICLR and arXiv surveys were better at ruling out overlap than detecting it (accuracy, task: 92% vs. 59%; problem: 97% vs. 51%; method: 90% vs. 47%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly characterizes LLM accuracy asymmetry between detecting overlap and rejecting non-overlap. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there/CLM C-C4 - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-8055-75d5-a170-44ed59531528 |
| `draftID` | E-F5 |
| `title` | Primary: Models miss overlap more than they overcall it |
| `summary` | Primary: Models miss overlap more than they overcall it. Models correctly ruled out overlap 92% of the time for task, 97% for problem, and 90% for method (Figure 5, p. 7). They correctly detected overlap only 59%, 51%, and 47% of the time, respectively (Figure 5, p. 7). |
| `source` | [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026/Zhang et al. 2026]] |
| `citekey` | zhangNovGaugeFineGrainedBenchmark2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/evd; paper/zhangNovGaugeFineGrainedBenchmark2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported; by another model) |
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
