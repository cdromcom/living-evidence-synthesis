---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Qwen-2.5 zero-shot checked reporting in 20 randomized trial protocol-results pairs from SPIRIT-CONSORT-TM against expert ratings (F1 score 0.803; accuracy 0.835; Gwet's AC1 0.773; 5.33 minutes per report; negligible direct API cost)."
evd_tier: primary
evd_tier_reason: "Directly measures the performance, speed, and cost of the open-weight Qwen-2.5 pipeline on element-level reporting assessment and compares it to GPT-5."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]"
  - "[[sysrev/dgraph/claims/CLM - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting|CLM C-C2b - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d50-f966-79fd-9b89-4e802211c194
draftID: E-F2
title: "Local Qwen-2.5 scored close to GPT-5"
summary: "Local Qwen-2.5 scored close to GPT-5. Primary. Against expert reporting labels, Qwen-2.5 scored 0.803 F1, 0.835 accuracy, and 0.773 Gwet’s AC1, slightly below GPT-5 on all three measures (Table 3, pp. 15–16). The reported confidence intervals overlapped (Table 3, pp. 15–16). Local Qwen-2.5 took 5.33 minutes per report versus 2.35 for GPT-5, with negligible direct API costs (Table 3, pp. 15–16)."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]"
citekey: jiangSPIRITCONSORTELMElementLevelAnnotated2026
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
  - "paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "16"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.88
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L6-M4-H1
tripod_llm_pct: 77pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]

## Evidence

Qwen-2.5 zero-shot checked reporting in 20 randomized trial protocol-results pairs from SPIRIT-CONSORT-TM against expert ratings (F1 score 0.803; accuracy 0.835; Gwet's AC1 0.773; 5.33 minutes per report; negligible direct API cost).

> "Qwen-2.5 (qwen2.5-72b-instruct) 0.803 (0.773–0.830) 0.835 (0.807–0.861) 0.773 (0.731–0.811) 5.33 Negligible†"<span class="cite" data-cite="Jiang et al., 2026, p. 16, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Jiang et al., 2026, p. 16, Results, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F2-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Element-level RCT reporting completeness across SPIRIT 2013 and CONSORT 2010 checklist items.
>
> **Outcome measured:** accuracy: F1 = 0.803 proportion (PDF page 16); accuracy: Accuracy = 0.835 proportion (PDF page 16); consistency: Gwet's AC1 = 0.773 none (PDF page 16); time: Processing time = 5.33 minutes per article (PDF page 16); cost: Direct API cost = Negligible USD per article (PDF page 16).
>
> **Index test (AI system):** Qwen-2.5 (qwen2.5-72b-instruct, 8-bit quantized via llama.cpp) with SPIRIT-CONSORT-TM retrieval, hand-crafted CoT prompt, zero-shot.

### How?

> **Reference test:** Expert element-level annotations in SPIRIT-CONSORT-ELM (also compared with GPT-5).

### When?

> **Timeframe:** Experiments run Feb 3–20, 2026; qwen2.5-72b-instruct (2024); SPIRIT-CONSORT-TM (2025).

### Who?

> **Population:** Test split of 40 RCT articles (20 protocol-results pairs) from SPIRIT-CONSORT-TM across 119 element-level questions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of questions | 119 | questions | 16 |
| Test pairs | 20 | protocol-results pairs | 12 |
| Qwen-2.5 F1 | 0.803 | proportion | 16 |
| Confidence level | 95 | % | 15 |
| Qwen-2.5 F1 95% CI | 0.773–0.830 | proportion | 16 |
| Qwen-2.5 Accuracy | 0.835 | proportion | 16 |
| Qwen-2.5 Accuracy 95% CI | 0.807–0.861 | proportion | 16 |
| Qwen-2.5 Gwet's AC1 | 0.773 | none | 16 |
| Qwen-2.5 Gwet's AC1 95% CI | 0.731–0.811 | none | 16 |
| Qwen-2.5 Time | 5.33 | minutes per article | 16 |
| Additional inference time vs GPT-5 | 2.98 | minutes per article | 15 |
| Qwen-2.5 Direct API cost | Negligible | USD per article | 16 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Few distinct reports|CVT V-V1 - The corpus drew many judgments from relatively few trial reports, which may limit the variety of reporting patterns it represents.]]: Qwen-2.5's scores come from a narrow set of trial reports despite the many judgments
- [[sysrev/dgraph/caveats/CVT - Routine use remains untested|CVT V-V2 - The benchmark does not establish that the automated reporting checks are reliable enough for routine use.]]: Comparable benchmark performance does not establish that Qwen-2.5 is ready for routine use
- [[sysrev/dgraph/caveats/CVT - Computing demands|CVT V-V3 - Checking each report through many separate questions can make inference computationally demanding.]]: The question workload makes local Qwen-2.5 inference demanding when computing resources are limited
- [[sysrev/dgraph/caveats/CVT - Older checklist versions|CVT V-V4 - The benchmark uses older reporting guidelines and does not fully cover the updated checklists.]]: Qwen-2.5 was scored against reporting requirements drawn from the older checklists
- [[sysrev/dgraph/caveats/CVT - Direct charges omit infrastructure|CVT V-V9 - The reported cost comparison does not include indirect infrastructure expenses such as server hosting.]]: The direct cost figure does not account for the infrastructure needed to run Qwen-2.5 locally

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]: Qwen-2.5 provides another zero-shot comparison against expert labels
- [[sysrev/dgraph/claims/CLM - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting|CLM C-C2b - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting.]]: Qwen-2.5 provides the smaller open-weight comparator on the same benchmark
- [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]: Qwen-2.5 shows that the task is also feasible for a smaller open-weight model


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/331781596bc2.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/8049440dd411.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:04 | `adjudicate-v2.md` (not in a git repository) | `responses/1ec8190877dd.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/6e56c6e50ebc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/a7dfe536a8e0.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/c30ccf86dced.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/57bb974fd581.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/e9145a834617.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/7684eed556b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/93dfc5c02ac1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/ed64c9f62428.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/35f772a8b06f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/27c5559fb3bb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/6f7d2462d488.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/d347a0420194.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/ce6c7e600827.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/48e4da0f9e5d.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/4b2ff321ddeb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o4-h1b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Qwen-2.5 zero-shot checked reporting in 20 randomized trial protocol-results pairs from SPIRIT-CONSORT-TM against expert ratings (F1 score 0.803; accuracy 0.835; Gwet's AC1 0.773; 5.33 minutes per report; negligible direct API cost). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures the performance, speed, and cost of the open-weight Qwen-2.5 pipeline on element-level reporting assessment and compares it to GPT-5. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example/CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]; [[sysrev/dgraph/claims/CLM - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting/CLM C-C2b - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting.]]; [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use/CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d50-f966-79fd-9b89-4e802211c194 |
| `draftID` | E-F2 |
| `title` | Local Qwen-2.5 scored close to GPT-5 |
| `summary` | Local Qwen-2.5 scored close to GPT-5. Primary. Against expert reporting labels, Qwen-2.5 scored 0.803 F1, 0.835 accuracy, and 0.773 Gwet’s AC1, slightly below GPT-5 on all three measures (Table 3, pp. 15–16). The reported confidence intervals overlapped (Table 3, pp. 15–16). Local Qwen-2.5 took 5.33 minutes per report versus 2.35 for GPT-5, with negligible direct API costs (Table 3, pp. 15–16). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.88 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
