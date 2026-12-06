---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 checking 6 SPIRIT-CONSORT-ELM trial reports with automated snippets agreed less with consensus than experts did with each other (80.2% agreement and Gwet's AC1 0.684 vs. inter-annotator agreement 0.841)."
evd_tier: secondary
evd_tier_reason: "Exploratory evaluation testing whether the default automated pipeline can act as a second assessor against reconciled human annotations."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - With refinement, LLMs could help human assessors check how completely trials are reported|CLM C-C5 - With refinement, LLMs could help human assessors check how completely trials are reported.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d51-0312-7294-9fc0-fc7c59a4b3fe
draftID: E-F20
title: "Automated retrieval fell short of expert agreement"
summary: "Automated retrieval fell short of expert agreement. Secondary. Across six reports, GPT-5 with automated passages achieved 80.2% agreement with reconciled expert reporting labels and a Gwet’s AC1 of 0.684 (LLMs for element-level assessment, p. 21). The paper reports agreement of 0.841 between the experts on reporting judgments in the same subset (LLMs for element-level assessment, p. 22)."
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
page: "21"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.90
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

GPT-5 checking 6 SPIRIT-CONSORT-ELM trial reports with automated snippets agreed less with consensus than experts did with each other (80.2% agreement and Gwet's AC1 0.684 vs. inter-annotator agreement 0.841).

> "On this subset, the automated approach achieved 80.2% agreement with the reconciled annotations and a mean Gwet’s AC1 of 0.684."<span class="cite" data-cite="Jiang et al., 2026, p. 21, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 21
> **Caption:** The quote from Jiang et al., 2026, p. 21, Discussion, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F20-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Suitability of automated pipeline as a second assessor for element-level reporting.
>
> **Outcome measured:** accuracy: Percent agreement vs reconciled = 80.2 % (PDF page 21); consistency: Mean Gwet's AC1 vs reconciled = 0.684 none (PDF page 21); consistency: Inter-annotator agreement on subset = 0.841 none (PDF page 22).
>
> **Index test (AI system):** GPT-5 (gpt-5-chat-latest) with automatically identified SPIRIT-CONSORT-TM snippets.

### How?

> **Reference test:** Reconciled double-annotated human consensus (and inter-annotator agreement on the same 6 articles).

### When?

> **Timeframe:** Experiments run Feb 3–20, 2026; gpt-5-chat-latest; SPIRIT-CONSORT-TM (2025).

### Who?

> **Population:** 6 double-annotated RCT articles (3 protocol-results pairs) in the SPIRIT-CONSORT-ELM test split.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Subset articles | 6 | articles | 21 |
| Subset pairs | 3 | protocol-results pairs | 21 |
| Agreement with reconciled annotations | 80.2 | % | 21 |
| Mean Gwet's AC1 vs reconciled | 0.684 | none | 21 |
| Inter-annotator agreement on subset | 0.841 | none | 22 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Humans and the model saw different evidence|CVT V-V8 - In the second-assessor test, humans received expert-selected sentences while the automated model received retrieved snippets.]]: The unequal inputs mean the comparison reflects retrieval as well as assessment

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - With refinement, LLMs could help human assessors check how completely trials are reported|CLM C-C5 - With refinement, LLMs could help human assessors check how completely trials are reported.]]: The automated model showed agreement with consensus but fell short of independent expert agreement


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
| `aliases` | EVD - GPT-5 checking 6 SPIRIT-CONSORT-ELM trial reports with automated snippets agreed less with consensus than experts did with each other (80.2% agreement and Gwet's AC1 0.684 vs. inter-annotator agreement 0.841). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Exploratory evaluation testing whether the default automated pipeline can act as a second assessor against reconciled human annotations. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - With refinement, LLMs could help human assessors check how completely trials are reported/CLM C-C5 - With refinement, LLMs could help human assessors check how completely trials are reported.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d51-0312-7294-9fc0-fc7c59a4b3fe |
| `draftID` | E-F20 |
| `title` | Automated retrieval fell short of expert agreement |
| `summary` | Automated retrieval fell short of expert agreement. Secondary. Across six reports, GPT-5 with automated passages achieved 80.2% agreement with reconciled expert reporting labels and a Gwet’s AC1 of 0.684 (LLMs for element-level assessment, p. 21). The paper reports agreement of 0.841 between the experts on reporting judgments in the same subset (LLMs for element-level assessment, p. 22). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 21 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
