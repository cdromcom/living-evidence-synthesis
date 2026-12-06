---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke PaperAudit-Review covered more human-identified strengths and weaknesses on 50 ICLR AI submissions than Baseline or DeepReview did (strength coverage: 0.886 vs. 0.876 and 0.844; weakness coverage: 0.591 vs. 0.568 and 0.482)."
evd_tier: primary
evd_tier_reason: "Evaluates review-text content coverage alignment of PaperAudit-Review against human peer reviews."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews|CLM C-C2c - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-145c-7baa-8a09-4cb342433678
draftID: E-F11
title: "Reviews covered more human-identified weaknesses"
summary: "Reviews covered more human-identified weaknesses. Primary. Coverage is the share of human-identified strengths or weaknesses the automated review also mentions. Weakness coverage was 0.591 for PaperAudit-Review, 0.568 for Baseline, and 0.482 for DeepReview (Table 4, p. 9). Strength coverage was 0.886, 0.876, and 0.844, respectively (Table 4, p. 9)."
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
  - "task/review-generation-and-recommendation"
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
page: "9"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.90
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 74pct
taskType: "Review generation and recommendation"
---

## Source

[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]

## Evidence

Bespoke PaperAudit-Review covered more human-identified strengths and weaknesses on 50 ICLR AI submissions than Baseline or DeepReview did (strength coverage: 0.886 vs. 0.876 and 0.844; weakness coverage: 0.591 vs. 0.568 and 0.482).

> "PaperAudit 0.886 0.591 0.468 0.444"<span class="cite" data-cite="Tu et al., 2026, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Tu et al., 2026, p. 9, Results, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F11-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Coverage of human-identified strengths and weaknesses and control of extra AI-only major points.
>
> **Outcome measured:** accuracy: Strength Coverage Recall (Str-Cov) = 0.886 proportion (PDF page 9); accuracy: Strength Coverage Recall (Str-Cov) = 0.876 proportion (PDF page 9); accuracy: Strength Coverage Recall (Str-Cov) = 0.844 proportion (PDF page 9); accuracy: Weakness Coverage Recall (Weak-Cov) = 0.591 proportion (PDF page 9); accuracy: Weakness Coverage Recall (Weak-Cov) = 0.568 proportion (PDF page 9); accuracy: Weakness Coverage Recall (Weak-Cov) = 0.482 proportion (PDF page 9); accuracy: AI Extra Major Points Rate (AI-Extra) = 0.468 proportion (PDF page 9); accuracy: AI Extra Major Points Rate (AI-Extra) = 0.495 proportion (PDF page 9); accuracy: AI Extra Major Points Rate (AI-Extra) = 0.488 proportion (PDF page 9); consistency: Symmetric Coverage Similarity (Sym-Cov) = 0.444 proportion (PDF page 9); consistency: Symmetric Coverage Similarity (Sym-Cov) = 0.433 proportion (PDF page 9); consistency: Symmetric Coverage Similarity (Sym-Cov) = 0.412 proportion (PDF page 9).
>
> **Index test (AI system):** PaperAudit-Review compared with standard AI-reviewing Baseline and DeepReview.

### How?

> **Reference test:** Consolidated human peer-review summaries from ICLR 2026, judged via LLM coverage alignment prompt.

### When?

> **Timeframe:** ICLR 2026 submissions; model version and run dates Not reported.

### Who?

> **Population:** 50 randomly sampled ICLR 2026 AI/ML conference submissions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| ICLR 2026 sample size | 50 | submissions | 9 |
| PaperAudit Str-Cov | 0.886 | proportion | 9 |
| Baseline Str-Cov | 0.876 | proportion | 9 |
| DeepReview Str-Cov | 0.844 | proportion | 9 |
| PaperAudit Weak-Cov | 0.591 | proportion | 9 |
| Baseline Weak-Cov | 0.568 | proportion | 9 |
| DeepReview Weak-Cov | 0.482 | proportion | 9 |
| PaperAudit AI-Extra | 0.468 | proportion | 9 |
| Baseline AI-Extra | 0.495 | proportion | 9 |
| DeepReview AI-Extra | 0.488 | proportion | 9 |
| PaperAudit Sym-Cov | 0.444 | proportion | 9 |
| Baseline Sym-Cov | 0.433 | proportion | 9 |
| DeepReview Sym-Cov | 0.412 | proportion | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]: Comparisons with automated review baselines may not transfer beyond this corpus
- [[sysrev/dgraph/caveats/CVT - Fixed experimental settings|CVT V-V3 - The experiments used fixed prompts, model settings, and evaluation protocols.]]: Baseline comparisons may change if the review prompts or settings change
- [[sysrev/dgraph/caveats/CVT - Embedded instructions remain a risk|CVT V-V4 - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.]]: The review comparison does not establish robustness to document-level prompt injection
- [[sysrev/dgraph/caveats/CVT - Human agreement remains limited|CVT V-V7 - AI-generated reviews still align only modestly with human reviews of ICLR 2026 submissions.]]: Relative gains over other automated reviews can coexist with limited human alignment

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews|CLM C-C2c - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews.]]: The automated-review comparison tests whether the alignment gain holds against other baselines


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
| `aliases` | EVD - Bespoke PaperAudit-Review covered more human-identified strengths and weaknesses on 50 ICLR AI submissions than Baseline or DeepReview did (strength coverage: 0.886 vs. 0.876 and 0.844; weakness coverage: 0.591 vs. 0.568 and 0.482). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates review-text content coverage alignment of PaperAudit-Review against human peer reviews. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews/CLM C-C2c - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-145c-7baa-8a09-4cb342433678 |
| `draftID` | E-F11 |
| `title` | Reviews covered more human-identified weaknesses |
| `summary` | Reviews covered more human-identified weaknesses. Primary. Coverage is the share of human-identified strengths or weaknesses the automated review also mentions. Weakness coverage was 0.591 for PaperAudit-Review, 0.568 for Baseline, and 0.482 for DeepReview (Table 4, p. 9). Strength coverage was 0.886, 0.876, and 0.844, respectively (Table 4, p. 9). |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/review-generation-and-recommendation |
| `page` | 9 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.9 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Review generation and recommendation |

</details>
