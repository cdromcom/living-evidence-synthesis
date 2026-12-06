---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 zero-shot checked trial reporting in SPIRIT-CONSORT-TM using expert snippets for 119 questions and scored higher than with default retrieval (F1 score 0.893; accuracy 0.912; Gwet's AC1 0.877; 1.89 minutes and 1.09 USD per report)."
evd_tier: primary
evd_tier_reason: "Directly evaluates GPT-5 using expert-annotated relevant text snippets as stated in Q4, establishing an upper bound isolating retrieval errors."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence|CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d50-faf1-7a5a-a62a-6be30e2ae0fd
draftID: E-F4
title: "Expert-selected passages improved all reporting scores"
summary: "Expert-selected passages improved all reporting scores. Primary. With expert-selected passages, GPT-5 scored 0.893 F1, 0.912 accuracy, and 0.877 Gwet’s AC1 against expert reporting labels, all above automated retrieval (Table 5, p. 17). Processing took 1.89 minutes and cost $1.09 per report, versus 2.35 minutes and $1.45 with automated retrieval (Table 5, p. 17)."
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
page: "17"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.92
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

GPT-5 zero-shot checked trial reporting in SPIRIT-CONSORT-TM using expert snippets for 119 questions and scored higher than with default retrieval (F1 score 0.893; accuracy 0.912; Gwet's AC1 0.877; 1.89 minutes and 1.09 USD per report).

> "Expert-annotated snippets 0.893 (0.872–0.913) 0.912 (0.893–0.930) 0.877 (0.849–0.902) 1.89 1.09"<span class="cite" data-cite="Jiang et al., 2026, p. 17, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 17
> **Caption:** The quote from Jiang et al., 2026, p. 17, Results, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Element-level RCT reporting completeness across SPIRIT 2013 and CONSORT 2010 checklist items.
>
> **Outcome measured:** accuracy: F1 = 0.893 proportion (PDF page 17); accuracy: Accuracy = 0.912 proportion (PDF page 17); consistency: Gwet's AC1 = 0.877 none (PDF page 17); time: Processing time = 1.89 minutes per article (PDF page 17); cost: API cost = 1.09 USD per article (PDF page 17).
>
> **Index test (AI system):** GPT-5 (gpt-5-chat-latest) with expert-annotated snippets from SPIRIT-CONSORT-TM, hand-crafted CoT prompt, zero-shot.

### How?

> **Reference test:** Expert element-level annotations in SPIRIT-CONSORT-ELM (compared against default SPIRIT-CONSORT-TM retrieval).

### When?

> **Timeframe:** Experiments run Feb 3–20, 2026; gpt-5-chat-latest; SPIRIT-CONSORT-TM (2025).

### Who?

> **Population:** Test split of 40 RCT articles (20 protocol-results pairs) from SPIRIT-CONSORT-TM across 119 element-level questions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of questions | 119 | questions | 15 |
| Expert-snippets F1 | 0.893 | proportion | 17 |
| Confidence level | 95 | % | 17 |
| Expert-snippets F1 95% CI | 0.872–0.913 | proportion | 17 |
| Expert-snippets Accuracy | 0.912 | proportion | 17 |
| Expert-snippets Accuracy 95% CI | 0.893–0.930 | proportion | 17 |
| Expert-snippets Gwet's AC1 | 0.877 | none | 17 |
| Expert-snippets Gwet's AC1 95% CI | 0.849–0.902 | none | 17 |
| Expert-snippets Time | 1.89 | minutes per article | 17 |
| Expert-snippets Cost | 1.09 | USD per article | 17 |
| F1 gain over default retrieval | +7.1 | percentage points | 16 |
| Accuracy gain over default retrieval | +6.0 | percentage points | 16 |
| Gwet's AC1 gain over default retrieval | +8.1 | percentage points | 16 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Few distinct reports|CVT V-V1 - The corpus drew many judgments from relatively few trial reports, which may limit the variety of reporting patterns it represents.]]: The advantage from expert snippets was measured on a limited set of trial reports

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence|CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]: Higher scores with expert-selected snippets show how strongly judgments depend on the evidence supplied
- [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]: Expert-selected snippets improved model performance, showing room to improve retrieval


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
| `aliases` | EVD - GPT-5 zero-shot checked trial reporting in SPIRIT-CONSORT-TM using expert snippets for 119 questions and scored higher than with default retrieval (F1 score 0.893; accuracy 0.912; Gwet's AC1 0.877; 1.89 minutes and 1.09 USD per report). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates GPT-5 using expert-annotated relevant text snippets as stated in Q4, establishing an upper bound isolating retrieval errors. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence/CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]; [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use/CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d50-faf1-7a5a-a62a-6be30e2ae0fd |
| `draftID` | E-F4 |
| `title` | Expert-selected passages improved all reporting scores |
| `summary` | Expert-selected passages improved all reporting scores. Primary. With expert-selected passages, GPT-5 scored 0.893 F1, 0.912 accuracy, and 0.877 Gwet’s AC1 against expert reporting labels, all above automated retrieval (Table 5, p. 17). Processing took 1.89 minutes and cost $1.09 per report, versus 2.35 minutes and $1.45 with automated retrieval (Table 5, p. 17). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 17 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
