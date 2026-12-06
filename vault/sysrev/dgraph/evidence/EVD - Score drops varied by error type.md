---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 with PaperAudit-Review scored reports lower than baseline GPT-5 most strongly in association with method logic errors on synthetic ICML reports and claim distortion on real ICLR submissions (score-drop lift: 1.52 and 1.88, respectively)."
evd_tier: secondary
evd_tier_reason: "Explains which detected error types drive review score reductions in PaperAudit-Review."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs give more conservative review scores when they use evidence of errors from the report|CLM C-C2a - LLMs give more conservative review scores when they use evidence of errors from the report.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs distinguish research reports more sharply when their reviews use evidence of errors|CLM C-C2b - LLMs distinguish research reports more sharply when their reviews use evidence of errors.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-2284-7740-81d6-a2c918911da0
draftID: E-F13
title: "Score drops varied by error type"
summary: "Score drops varied by error type. Secondary. Lift compares how often an error type appeared in reviews with a score drop versus reviews without one. On synthetic ICML reports, method logic errors had a lift of 1.52 compared with 1.25 for context misalignment (Table 10, p. 18). On real ICLR submissions, claim distortion had a lift of 1.88 compared with 1.65 for method logic errors (Table 10, p. ..."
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
  - "task/error-detection"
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
page: "18"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 74pct
taskType: "Error detection"
---

## Source

[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]

## Evidence

GPT-5 with PaperAudit-Review scored reports lower than baseline GPT-5 most strongly in association with method logic errors on synthetic ICML reports and claim distortion on real ICLR submissions (score-drop lift: 1.52 and 1.88, respectively).

> "Claim Distortion 5 0.33 1.88 15"<span class="cite" data-cite="Tu et al., 2026, p. 18, Appendix B.8">1</span>

> [!grounding]- Grounding screenshot: quote, p. 18
> **Caption:** The quote from Tu et al., 2026, p. 18, Appendix B.8, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F13-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Association between detected error categories and numerical review score drops.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** GPT-5 PaperAudit-Review compared against GPT-5 baseline reviews.

### How?

> **Reference test:** Score-decreasing vs. non-decreasing reviews across error categories.

### When?

> **Timeframe:** ICML 2025 and ICLR 2026 papers; model run dates Not reported.

### Who?

> **Population:** ICML 2025 synthetic-error papers (GPT-5-synthesized) and real ICLR 2026 submissions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| ICML Method Logic Errors drop rate | 0.26 | proportion | 18 |
| ICML Method Logic Errors lift | 1.52 | ratio | 18 |
| ICML Context Misalignment drop rate | 0.22 | proportion | 18 |
| ICML Context Misalignment lift | 1.25 | ratio | 18 |
| ICLR Claim Distortion drop rate | 0.33 | proportion | 18 |
| ICLR Claim Distortion lift | 1.88 | ratio | 18 |
| ICLR Method Logic Errors drop rate | 0.31 | proportion | 18 |
| ICLR Method Logic Errors lift | 1.65 | ratio | 18 |

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs give more conservative review scores when they use evidence of errors from the report|CLM C-C2a - LLMs give more conservative review scores when they use evidence of errors from the report.]]: The score-drop analysis links lower scores to specific types of detected error
- [[sysrev/dgraph/claims/CLM - LLMs distinguish research reports more sharply when their reviews use evidence of errors|CLM C-C2b - LLMs distinguish research reports more sharply when their reviews use evidence of errors.]]: Score reductions were associated more strongly with some error categories than with others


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
| `aliases` | EVD - GPT-5 with PaperAudit-Review scored reports lower than baseline GPT-5 most strongly in association with method logic errors on synthetic ICML reports and claim distortion on real ICLR submissions (score-drop lift: 1.52 and 1.88, respectively). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Explains which detected error types drive review score reductions in PaperAudit-Review. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs give more conservative review scores when they use evidence of errors from the report/CLM C-C2a - LLMs give more conservative review scores when they use evidence of errors from the report.]]; [[sysrev/dgraph/claims/CLM - LLMs distinguish research reports more sharply when their reviews use evidence of errors/CLM C-C2b - LLMs distinguish research reports more sharply when their reviews use evidence of errors.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-2284-7740-81d6-a2c918911da0 |
| `draftID` | E-F13 |
| `title` | Score drops varied by error type |
| `summary` | Score drops varied by error type. Secondary. Lift compares how often an error type appeared in reviews with a score drop versus reviews without one. On synthetic ICML reports, method logic errors had a lift of 1.52 compared with 1.25 for context misalignment (Table 10, p. 18). On real ICLR submissions, claim distortion had a lift of 1.88 compared with 1.65 for method logic errors (Table 10, p. ... |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 18 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Error detection |

</details>
