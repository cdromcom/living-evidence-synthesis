---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini-2.5-Pro and GPT-5 used bespoke PaperAudit-Review to score ICML AI research reports lower after GPT-5 or O4-Mini injected errors than before (mean scores out of 10: 6.31 and 6.07 vs. 6.81; 6.45 and 6.28 vs. 6.93)."
evd_tier: primary
evd_tier_reason: "Shows how explicit error detection shifts AI review scores on original vs. corrupted ICML papers."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs give more conservative review scores when they use evidence of errors from the report|CLM C-C2a - LLMs give more conservative review scores when they use evidence of errors from the report.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs distinguish research reports more sharply when their reviews use evidence of errors|CLM C-C2b - LLMs distinguish research reports more sharply when their reviews use evidence of errors.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-17e4-7899-9d17-5d6defe179cc
draftID: E-F12
title: "Corrupted reports received lower review scores"
summary: "Corrupted reports received lower review scores. Primary. With PaperAudit-Review, Gemini-2.5-Pro scored originals 6.81, GPT-5-edited reports 6.31, and O4-Mini-edited reports 6.07 (Table 9, p. 17). With the same workflow, GPT-5 scored those groups 6.93, 6.45, and 6.28, respectively (Table 9, p. 17). Baseline-Review and DeepReview also scored edited reports below originals, so that pattern was not ..."
source: "[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]"
citekey: tuPaperAuditBenchBenchmarkingError2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/evd"
  - "paper/tuPaperAuditBenchBenchmarkingError2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/score-and-decision-prediction"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.86
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 74pct
taskType: "Score and decision prediction"
---

## Source

[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]

## Evidence

Gemini-2.5-Pro and GPT-5 used bespoke PaperAudit-Review to score ICML AI research reports lower after GPT-5 or O4-Mini injected errors than before (mean scores out of 10: 6.31 and 6.07 vs. 6.81; 6.45 and 6.28 vs. 6.93).

> "Using 10-point review scores, corrupted papers receive lower ratings than originals, especially in technical quality and clarity (Appendix B.7; Table 9)."<span class="cite" data-cite="Tu et al., 2026, p. 8, Appendix B.7">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Tu et al., 2026, p. 8, Appendix B.7, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F12-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Criticality and discriminativeness of 10-point peer review scores.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** PaperAudit-Review, Baseline-Review, and DeepReview using Gemini-2.5-Pro and GPT-5 as reviewers.

### How?

> **Reference test:** Original vs. synthetically corrupted manuscripts and baseline review methods.

### When?

> **Timeframe:** ICML 2025 papers; model release and run dates Not reported.

### Who?

> **Population:** ICML 2025 branch of PaperAudit-Dataset (67 oral papers: original, GPT-5-corrupted, O4-Mini-corrupted).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Scale max | 10 | points | 8 |
| PaperAudit Gemini-2.5-Pro Origin Overall | 6.81 | score | 17 |
| PaperAudit Gemini-2.5-Pro GPT-5 Overall | 6.31 | score | 17 |
| PaperAudit Gemini-2.5-Pro O4-Mini Overall | 6.07 | score | 17 |
| Baseline Gemini-2.5-Pro Origin Overall | 8.20 | score | 17 |
| Baseline Gemini-2.5-Pro GPT-5 Overall | 7.78 | score | 17 |
| Baseline Gemini-2.5-Pro O4-Mini Overall | 7.48 | score | 17 |
| DeepReview Gemini-2.5-Pro Origin Overall | 7.53 | score | 17 |
| DeepReview Gemini-2.5-Pro GPT-5 Overall | 6.82 | score | 17 |
| DeepReview Gemini-2.5-Pro O4-Mini Overall | 6.57 | score | 17 |
| PaperAudit GPT-5 Origin Overall | 6.93 | score | 17 |
| PaperAudit GPT-5 GPT-5 Overall | 6.45 | score | 17 |
| PaperAudit GPT-5 O4-Mini Overall | 6.28 | score | 17 |
| Baseline GPT-5 Origin Overall | 7.27 | score | 17 |
| Baseline GPT-5 GPT-5 Overall | 6.63 | score | 17 |
| Baseline GPT-5 O4-Mini Overall | 6.41 | score | 17 |
| DeepReview GPT-5 Origin Overall | 7.35 | score | 17 |
| DeepReview GPT-5 GPT-5 Overall | 6.65 | score | 17 |
| DeepReview GPT-5 O4-Mini Overall | 6.54 | score | 17 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]: Review responses to errors may differ in other fields or languages

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs give more conservative review scores when they use evidence of errors from the report|CLM C-C2a - LLMs give more conservative review scores when they use evidence of errors from the report.]]: The review experiment compares scores with and without explicit error evidence
- [[sysrev/dgraph/claims/CLM - LLMs distinguish research reports more sharply when their reviews use evidence of errors|CLM C-C2b - LLMs distinguish research reports more sharply when their reviews use evidence of errors.]]: The synthetic-error comparison tests whether evidence of errors makes reviews more discriminating


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/83c43de3572c.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/a916e5e1f1b1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/dcfa0c28061c.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/4e86140d7f29.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/f266a32bc23d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/28679011e22c.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/bf7c40738c32.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/fbd8da1ac359.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/2e3aa487a5c9.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/c6cf76ae9010.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/87680de96883.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/062f4dfde0dd.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:39 | `caption-verify-v1.md` (not in a git repository) | `responses/f6eab2a02c29.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1a-e3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Gemini-2.5-Pro and GPT-5 used bespoke PaperAudit-Review to score ICML AI research reports lower after GPT-5 or O4-Mini injected errors than before (mean scores out of 10: 6.31 and 6.07 vs. 6.81; 6.45 and 6.28 vs. 6.93). |
| `evd_tier` | primary |
| `evd_tier_reason` | Shows how explicit error detection shifts AI review scores on original vs. corrupted ICML papers. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs give more conservative review scores when they use evidence of errors from the report/CLM C-C2a - LLMs give more conservative review scores when they use evidence of errors from the report.]]; [[sysrev/dgraph/claims/CLM - LLMs distinguish research reports more sharply when their reviews use evidence of errors/CLM C-C2b - LLMs distinguish research reports more sharply when their reviews use evidence of errors.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-17e4-7899-9d17-5d6defe179cc |
| `draftID` | E-F12 |
| `title` | Corrupted reports received lower review scores |
| `summary` | Corrupted reports received lower review scores. Primary. With PaperAudit-Review, Gemini-2.5-Pro scored originals 6.81, GPT-5-edited reports 6.31, and O4-Mini-edited reports 6.07 (Table 9, p. 17). With the same workflow, GPT-5 scored those groups 6.93, 6.45, and 6.28, respectively (Table 9, p. 17). Baseline-Review and DeepReview also scored edited reports below originals, so that pattern was not ... |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/score-and-decision-prediction |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.86 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Score and decision prediction |

</details>
