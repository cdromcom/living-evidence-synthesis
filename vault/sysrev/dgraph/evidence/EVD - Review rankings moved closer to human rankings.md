---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke PaperAudit-Review ranked 50 ICLR AI submissions closer to human reviewers than Baseline or DeepReview did (Spearman correlation: 0.142 vs. 0.119 and 0.075; pairwise accuracy: 0.557 vs. 0.545 and 0.529)."
evd_tier: primary
evd_tier_reason: "Evaluates score-based ranking alignment of error-aware PaperAudit-Review against real human peer reviewers."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews|CLM C-C2c - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-10cf-7119-9bd7-3b891644c131
draftID: E-F10
title: "Review rankings moved closer to human rankings"
summary: "Review rankings moved closer to human rankings. Primary. Spearman correlation measures how similarly two rankings order reports; pairwise accuracy measures agreement on which report ranks higher in comparable pairs. Against human rankings, Spearman correlation was 0.142 for PaperAudit-Review, 0.119 for Baseline, and 0.075 for DeepReview (Table 4, p. 9). Pairwise accuracy against the same rankings ..."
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
page: "9"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.84
check_writing_rules: "pass"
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

Bespoke PaperAudit-Review ranked 50 ICLR AI submissions closer to human reviewers than Baseline or DeepReview did (Spearman correlation: 0.142 vs. 0.119 and 0.075; pairwise accuracy: 0.557 vs. 0.545 and 0.529).

> "PaperAudit 0.148 0.142 0.109 0.557"<span class="cite" data-cite="Tu et al., 2026, p. 9, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Tu et al., 2026, p. 9, Results, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F10-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Relative paper quality ranking consistency with human reviewers.
>
> **Outcome measured:** accuracy: Rank-MSE = 0.148 none (PDF page 9); accuracy: Rank-MSE = 0.152 none (PDF page 9); accuracy: Rank-MSE = 0.160 none (PDF page 9); consistency: Spearman's rho = 0.142 none (PDF page 9); consistency: Spearman's rho = 0.119 none (PDF page 9); consistency: Spearman's rho = 0.075 none (PDF page 9); consistency: Kendall's tau-b = 0.109 none (PDF page 9); consistency: Kendall's tau-b = 0.085 none (PDF page 9); consistency: Kendall's tau-b = 0.057 none (PDF page 9); accuracy: Pairwise Accuracy = 0.557 proportion (PDF page 9); accuracy: Pairwise Accuracy = 0.545 proportion (PDF page 9); accuracy: Pairwise Accuracy = 0.529 proportion (PDF page 9).
>
> **Index test (AI system):** PaperAudit-Review compared with standard AI-reviewing Baseline and DeepReview.

### How?

> **Reference test:** Averaged human reviewer scores from ICLR 2026 submissions.

### When?

> **Timeframe:** ICLR 2026 submissions; model version and run dates Not reported.

### Who?

> **Population:** 50 randomly sampled ICLR 2026 AI/ML conference submissions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| ICLR 2026 sample size | 50 | submissions | 9 |
| PaperAudit R-MSE | 0.148 | none | 9 |
| Baseline R-MSE | 0.152 | none | 9 |
| DeepReview R-MSE | 0.160 | none | 9 |
| PaperAudit Spearman | 0.142 | none | 9 |
| Baseline Spearman | 0.119 | none | 9 |
| DeepReview Spearman | 0.075 | none | 9 |
| PaperAudit Kendall | 0.109 | none | 9 |
| Baseline Kendall | 0.085 | none | 9 |
| DeepReview Kendall | 0.057 | none | 9 |
| PaperAudit P-Acc | 0.557 | proportion | 9 |
| Baseline P-Acc | 0.545 | proportion | 9 |
| DeepReview P-Acc | 0.529 | proportion | 9 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]: Alignment with human reviewers may differ in other fields or languages
- [[sysrev/dgraph/caveats/CVT - Fixed experimental settings|CVT V-V3 - The experiments used fixed prompts, model settings, and evaluation protocols.]]: Human alignment was measured under a fixed review and evaluation protocol
- [[sysrev/dgraph/caveats/CVT - Embedded instructions remain a risk|CVT V-V4 - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.]]: Embedded instructions could affect the error evidence passed to the reviewer
- [[sysrev/dgraph/caveats/CVT - Human agreement remains limited|CVT V-V7 - AI-generated reviews still align only modestly with human reviews of ICLR 2026 submissions.]]: Improvement over the baseline does not imply close agreement with human reviewers

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews|CLM C-C2c - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews.]]: The comparison with human reviewers measures alignment for error-aware reviews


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
| `aliases` | EVD - Bespoke PaperAudit-Review ranked 50 ICLR AI submissions closer to human reviewers than Baseline or DeepReview did (Spearman correlation: 0.142 vs. 0.119 and 0.075; pairwise accuracy: 0.557 vs. 0.545 and 0.529). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates score-based ranking alignment of error-aware PaperAudit-Review against real human peer reviewers. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews/CLM C-C2c - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-10cf-7119-9bd7-3b891644c131 |
| `draftID` | E-F10 |
| `title` | Review rankings moved closer to human rankings |
| `summary` | Review rankings moved closer to human rankings. Primary. Spearman correlation measures how similarly two rankings order reports; pairwise accuracy measures agreement on which report ranks higher in comparable pairs. Against human rankings, Spearman correlation was 0.142 for PaperAudit-Review, 0.119 for Baseline, and 0.075 for DeepReview (Table 4, p. 9). Pairwise accuracy against the same rankings ... |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/score-and-decision-prediction |
| `page` | 9 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.84 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Score and decision prediction |

</details>
