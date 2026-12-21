---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini-2.5-Pro and GPT-5 led Grok-4 at detecting injected errors in 46 NeurIPS AI research reports in Fast mode (F1 score: 41.4% and 40.6% vs. 36.1%)."
evd_tier: primary
evd_tier_reason: "Directly evaluates LLM paper-level error detection accuracy across ten models in Fast mode."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-0610-7fee-af39-53c32f47d140
draftID: E-F1
title: "Fast scans missed many planted errors"
summary: "Fast scans missed many planted errors. Primary. Error coverage (EC) is the share of planted errors found; finding precision (FP) is the share of findings that match planted errors. Macro-F1 averages the balance of coverage and precision across reports. Gemini-2.5-Pro led GPT-5 and Grok-4 on Fast detection Macro-F1: 41.4%, 40.6%, and 36.1%, respectively (Figure 5, p. 6). GPT-5 had the highest ..."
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
page: "7"
check_detail_check: "minor (supported, supported, partly; by another model)"
check_decision_model_score: 0.77
check_writing_rules: "pass"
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

Gemini-2.5-Pro and GPT-5 led Grok-4 at detecting injected errors in 46 NeurIPS AI research reports in Fast mode (F1 score: 41.4% and 40.6% vs. 36.1%).

> "Gemini-2.5-Pro and GPT-5 obtain the highest Macro-F1 scores (41.4% and 40.6%); GPT-5 reaches the highest EC (51.4%) by reporting more findings, while Gemini-2.5-Pro is more balanced in FP."<span class="cite" data-cite="Tu et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Tu et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F1-quote.png]]


> [!grounding]- Grounding screenshot: Figure 5, p. 6
> **Caption:** Figure 5 of Tu et al. 2026, the table that the numbers come from.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-src-figure5-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Paper-level scientific errors across eight risk categories.
>
> **Outcome measured:** accuracy: Macro-F1 = 41.4 % (PDF page 6); accuracy: Macro-F1 = 40.6 % (PDF page 6); accuracy: Error Coverage (EC) = 51.4 % (PDF page 7); accuracy: Macro-F1 = 36.1 % (PDF page 6); accuracy: Macro-F1 = 35.1 % (PDF page 6); accuracy: Macro-F1 = 33.9 % (PDF page 6); accuracy: Macro-F1 = 32.4 % (PDF page 6); accuracy: Macro-F1 = 31.7 % (PDF page 6); accuracy: Macro-F1 = 27.6 % (PDF page 6); accuracy: Macro-F1 = 23.6 % (PDF page 6); accuracy: Macro-F1 = 18.7 % (PDF page 6).
>
> **Index test (AI system):** 10 LLMs (7 multimodal, 3 text-only) running Fast single-pass global error detection.

### How?

> **Reference test:** Injected synthetic ground-truth errors adjudicated via LLM-as-a-judge with GPT-5.1.

### When?

> **Timeframe:** NeurIPS 2025 papers; model release and run dates Not reported.

### Who?

> **Population:** 46 NeurIPS 2025 oral AI/ML papers corrupted by 8 synthesis LLMs.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| NeurIPS subset size | 46 | papers | 6 |
| Synthesis models count | 8 | models | 6 |
| Gemini-2.5-Pro Macro-F1 | 41.4 | % | 6 |
| GPT-5 Macro-F1 | 40.6 | % | 6 |
| GPT-5 Error Coverage | 51.4 | % | 7 |
| Grok-4 Macro-F1 | 36.1 | % | 6 |
| Claude-Sonnet-4.5 Macro-F1 | 35.1 | % | 6 |
| Qwen3* Macro-F1 | 33.9 | % | 6 |
| O4-Mini Macro-F1 | 32.4 | % | 6 |
| GLM-4.6 Macro-F1 | 31.7 | % | 6 |
| Doubao-1.6 Macro-F1 | 27.6 | % | 6 |
| DeepSeek-V3.1* Macro-F1 | 23.6 | % | 6 |
| Kimi-K2* Macro-F1 | 18.7 | % | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Data coverage

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]: Fast-mode performance may not transfer to reports in other fields or languages

- [[sysrev/dgraph/caveats/CVT - Incomplete error labels|CVT V-V2 - Neither the injected labels nor the PubPeer annotations cover all naturally occurring scientific errors.]]: Performance on injected errors does not establish coverage of naturally occurring errors

#### Experimental design

- [[sysrev/dgraph/caveats/CVT - Fixed experimental settings|CVT V-V3 - The experiments used fixed prompts, model settings, and evaluation protocols.]]: Fast-mode results may change with different prompts or settings

- [[sysrev/dgraph/caveats/CVT - Generator effects may influence detection|CVT V-V6 - Error detectability may depend on whether the same model injected and checked the errors.]]: Fast-mode results may partly reflect the pairing of synthesis and detector models

#### Audit validity risks

- [[sysrev/dgraph/caveats/CVT - Embedded instructions remain a risk|CVT V-V4 - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.]]: Fast-mode benchmark performance does not show that reports cannot steer the detector

- [[sysrev/dgraph/caveats/CVT - Unmatched does not mean wrong|CVT V-V5 - A detector finding that does not match an injected error may still identify a real problem.]]: An unmatched Fast-mode finding is not necessarily a detector mistake

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]: Fast-mode results show the difficulty of finding injected errors across full reports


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
| `aliases` | EVD - Gemini-2.5-Pro and GPT-5 led Grok-4 at detecting injected errors in 46 NeurIPS AI research reports in Fast mode (F1 score: 41.4% and 40.6% vs. 36.1%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates LLM paper-level error detection accuracy across ten models in Fast mode. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports/CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-0610-7fee-af39-53c32f47d140 |
| `draftID` | E-F1 |
| `title` | Fast scans missed many planted errors |
| `summary` | Fast scans missed many planted errors. Primary. Error coverage (EC) is the share of planted errors found; finding precision (FP) is the share of findings that match planted errors. Macro-F1 averages the balance of coverage and precision across reports. Gemini-2.5-Pro led GPT-5 and Grok-4 on Fast detection Macro-F1: 41.4%, 40.6%, and 36.1%, respectively (Figure 5, p. 6). GPT-5 had the highest ... |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 7 |
| `check_detail_check` | minor (supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.77 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Error detection |

</details>
