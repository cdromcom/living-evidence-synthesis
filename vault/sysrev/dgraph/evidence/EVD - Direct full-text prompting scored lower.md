---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - An unnamed model checking reporting in 5 trial-report pairs from SPIRIT-CONSORT-TM scored lower and cost more with full text than with task-specific retrieval (F1 score 0.476 across 10 questions)."
evd_tier: secondary
evd_tier_reason: "Tests an alternative end-to-end full-text LLM prompting strategy without specialized retrieval to justify the two-step pipeline."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence|CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d51-04ab-7f08-a2ac-850efbae32b7
draftID: E-F22
title: "Direct full-text prompting scored lower"
summary: "Direct full-text prompting scored lower. Secondary. An LLM answering 10 reporting questions from full text across five pairs scored 0.476 F1 against expert labels (Evidence retrieval, p. 22). The authors report that it scored lower and cost more than the specialized retrieval approach (Evidence retrieval, p. 22)."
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
page: "22"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.27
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

An unnamed model checking reporting in 5 trial-report pairs from SPIRIT-CONSORT-TM scored lower and cost more with full text than with task-specific retrieval (F1 score 0.476 across 10 questions).

> "These experiments were conducted on a small subset (5 article pairs and 10 questions). Both approaches performed markedly worse than the default retrieval method: the full-text approach achieved an F1 score of 0.476, while prompting the LLM to identify relevant text first improved the F1 score to 0.591."<span class="cite" data-cite="Jiang et al., 2026, p. 22, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 22
> **Caption:** The quote from Jiang et al., 2026, p. 22, Discussion, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F22-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Element-level RCT reporting completeness from full text.
>
> **Outcome measured:** accuracy: F1 = 0.476 proportion (PDF page 22).
>
> **Index test (AI system):** LLM prompted to directly process full article text without separate retrieval.

### How?

> **Reference test:** Expert element-level annotations in SPIRIT-CONSORT-ELM.

### When?

> **Timeframe:** Experiments run Feb 3–20, 2026; exact LLM version for subset Not reported.

### Who?

> **Population:** Subset of 5 RCT article pairs (10 articles) and 10 element-level questions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Subset pairs | 5 | article pairs | 22 |
| Subset questions | 10 | questions | 22 |
| Full-text F1 | 0.476 | proportion | 22 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence|CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]: Direct full-text prompting scored lower than task-specific retrieval in the pilot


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
| `aliases` | EVD - An unnamed model checking reporting in 5 trial-report pairs from SPIRIT-CONSORT-TM scored lower and cost more with full text than with task-specific retrieval (F1 score 0.476 across 10 questions). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Tests an alternative end-to-end full-text LLM prompting strategy without specialized retrieval to justify the two-step pipeline. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence/CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d51-04ab-7f08-a2ac-850efbae32b7 |
| `draftID` | E-F22 |
| `title` | Direct full-text prompting scored lower |
| `summary` | Direct full-text prompting scored lower. Secondary. An LLM answering 10 reporting questions from full text across five pairs scored 0.476 F1 against expert labels (Evidence retrieval, p. 22). The authors report that it scored lower and cost more than the specialized retrieval approach (Evidence retrieval, p. 22). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 22 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.27 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
