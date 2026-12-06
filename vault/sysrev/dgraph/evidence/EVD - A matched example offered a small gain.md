---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 checking 40 SPIRIT-CONSORT-TM trial reports scored slightly higher with a Qwen-8B-Embedding-matched example than zero-shot (F1 score 0.830, up 0.8 percentage points; Gwet's AC1 0.801; 6.49 minutes and $1.86 per report)."
evd_tier: secondary
evd_tier_reason: "Evaluates sensitivity of the primary GPT-5 pipeline to one-shot in-context examples selected via Qwen-8B-Embedding."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d50-ffd4-71a1-9600-c5cc29983868
draftID: E-F13
title: "A matched example offered a small gain"
summary: "A matched example offered a small gain. Secondary. Against expert reporting labels, GPT-5 scored 0.830 F1 with one Qwen-8B-Embedding-matched example, versus 0.822 without an example (Table 7, p. 18). Time rose from 2.35 to 6.49 minutes per report, and API charges rose from $1.45 to $1.86 (Table 7, p. 18)."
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
page: "18"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.85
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

GPT-5 checking 40 SPIRIT-CONSORT-TM trial reports scored slightly higher with a Qwen-8B-Embedding-matched example than zero-shot (F1 score 0.830, up 0.8 percentage points; Gwet's AC1 0.801; 6.49 minutes and $1.86 per report).

> "semantic similarity (Qwen-8B-Embedding) 0.830 (0.804–0.854) 0.858 (0.834–0.881) 0.801 (0.765–0.834) 6.49 1.86"<span class="cite" data-cite="Jiang et al., 2026, p. 18, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 18
> **Caption:** The quote from Jiang et al., 2026, p. 18, Results, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F13-quote.png]]


> [!grounding]- Grounding screenshot: Table 7, p. 18
> **Caption:** Table 7 of Jiang et al. 2026, the table that the numbers come from.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-src-table7-p18.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Element-level RCT reporting completeness across SPIRIT 2013 and CONSORT 2010 checklist items.
>
> **Outcome measured:** accuracy: F1 = 0.830 proportion (PDF page 18); accuracy: Accuracy = 0.858 proportion (PDF page 18); consistency: Gwet's AC1 = 0.801 none (PDF page 18); time: Processing time = 6.49 minutes per article (PDF page 18); cost: API cost = 1.86 USD per article (PDF page 18).
>
> **Index test (AI system):** GPT-5 (gpt-5-chat-latest) with SPIRIT-CONSORT-TM snippets, hand-crafted CoT prompt, one-shot Qwen-8B-Embedding semantic similarity examples.

### How?

> **Reference test:** Expert element-level annotations in SPIRIT-CONSORT-ELM.

### When?

> **Timeframe:** Experiments run Feb 3–20, 2026; gpt-5-chat-latest; Qwen-8B-Embedding (June 2025); SPIRIT-CONSORT-TM (2025).

### Who?

> **Population:** Test split of 40 RCT articles (20 protocol-results pairs) from SPIRIT-CONSORT-TM across 119 element-level questions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of questions | 119 | questions | 18 |
| Confidence level | 95 | % | 18 |
| F1 | 0.830 | proportion | 18 |
| F1 95% CI | 0.804–0.854 | proportion | 18 |
| F1 gain vs zero-shot | +0.8 | percentage points | 17 |
| Accuracy | 0.858 | proportion | 18 |
| Accuracy 95% CI | 0.834–0.881 | proportion | 18 |
| Accuracy gain vs zero-shot | +0.6 | percentage points | 17 |
| Gwet's AC1 | 0.801 | none | 18 |
| Gwet's AC1 95% CI | 0.765–0.834 | none | 18 |
| Time | 6.49 | minutes per article | 18 |
| Cost | 1.86 | USD per article | 18 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Computing demands|CVT V-V3 - Checking each report through many separate questions can make inference computationally demanding.]]: The per-report workload makes the time spent selecting a similar example relevant to deployment
- [[sysrev/dgraph/caveats/CVT - Small gains from extra prompting|CVT V-V7 - Chain-of-thought prompting adds time and cost for little improvement in reporting judgments.]]: The Qwen-matched example setup also retained the chain-of-thought prompt

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]: A single semantically matched example slightly improved the default F1 score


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
| `aliases` | EVD - GPT-5 checking 40 SPIRIT-CONSORT-TM trial reports scored slightly higher with a Qwen-8B-Embedding-matched example than zero-shot (F1 score 0.830, up 0.8 percentage points; Gwet's AC1 0.801; 6.49 minutes and $1.86 per report). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Evaluates sensitivity of the primary GPT-5 pipeline to one-shot in-context examples selected via Qwen-8B-Embedding. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example/CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d50-ffd4-71a1-9600-c5cc29983868 |
| `draftID` | E-F13 |
| `title` | A matched example offered a small gain |
| `summary` | A matched example offered a small gain. Secondary. Against expert reporting labels, GPT-5 scored 0.830 F1 with one Qwen-8B-Embedding-matched example, versus 0.822 without an example (Table 7, p. 18). Time rose from 2.35 to 6.49 minutes per report, and API charges rose from $1.45 to $1.86 (Table 7, p. 18). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 18 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
