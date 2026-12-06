---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 detected more injected errors in NeurIPS AI research reports in Standard mode than Gemini-2.5-Pro, Claude-Sonnet-4.5, O4-Mini, or Grok-4 (mean error coverage: 0.62 vs. 0.52, 0.47, 0.44, and 0.44; overall: 0.50)."
evd_tier: primary
evd_tier_reason: "Evaluates Standard-mode error coverage across detection and synthesis models."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-09b0-79a2-8a2f-82211329f1c8
draftID: E-F3
title: "Standard coverage varied by detector and generator"
summary: "Standard coverage varied by detector and generator. Primary. GPT-5 led Gemini-2.5-Pro and Claude-Sonnet-4.5 on mean coverage of planted errors: 0.62, 0.52, and 0.47, respectively (Figure 6, p. 7). Errors planted by GPT-5 averaged 0.62 coverage across detectors, compared with 0.43 for errors planted by either Gemini-2.5-Pro or Grok-4 (Figure 6, p. 7)."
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
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.83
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

GPT-5 detected more injected errors in NeurIPS AI research reports in Standard mode than Gemini-2.5-Pro, Claude-Sonnet-4.5, O4-Mini, or Grok-4 (mean error coverage: 0.62 vs. 0.52, 0.47, 0.44, and 0.44; overall: 0.50).

> "Figure 6 shows that detectability also depends on the synthesis model: GPT-5 errors are most detectable on average, while Grok-4 errors are more concealed."<span class="cite" data-cite="Tu et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Tu et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Paper-level scientific errors across eight risk categories.
>
> **Outcome measured:** accuracy: Error Coverage (EC) = 0.62 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.52 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.47 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.44 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.44 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.50 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.62 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.57 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.43 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.45 proportion (PDF page 7); accuracy: Error Coverage (EC) = 0.43 proportion (PDF page 7).
>
> **Index test (AI system):** 5 detector LLMs (GPT-5, O4-Mini, Gemini-2.5-Pro, Claude-Sonnet-4.5, Grok-4) in Standard mode with global memory.

### How?

> **Reference test:** Injected synthetic ground-truth errors adjudicated by GPT-5.1.

### When?

> **Timeframe:** NeurIPS 2025 papers; model release and run dates Not reported.

### Who?

> **Population:** 46 NeurIPS 2025 papers corrupted by 5 synthesis LLMs.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| GPT-5 detect avg EC | 0.62 | proportion | 7 |
| Gemini-2.5-Pro detect avg EC | 0.52 | proportion | 7 |
| Claude-Sonnet-4.5 detect avg EC | 0.47 | proportion | 7 |
| O4-Mini detect avg EC | 0.44 | proportion | 7 |
| Grok-4 detect avg EC | 0.44 | proportion | 7 |
| Overall avg EC | 0.50 | proportion | 7 |
| GPT-5 synth avg EC | 0.62 | proportion | 7 |
| O4-Mini synth avg EC | 0.57 | proportion | 7 |
| Gemini-2.5-Pro synth avg EC | 0.43 | proportion | 7 |
| Claude-Sonnet-4.5 synth avg EC | 0.45 | proportion | 7 |
| Grok-4 synth avg EC | 0.43 | proportion | 7 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]: Standard-mode performance was tested within a narrow field and language scope
- [[sysrev/dgraph/caveats/CVT - Incomplete error labels|CVT V-V2 - Neither the injected labels nor the PubPeer annotations cover all naturally occurring scientific errors.]]: Standard-mode coverage reflects the errors represented in the synthetic labels
- [[sysrev/dgraph/caveats/CVT - Fixed experimental settings|CVT V-V3 - The experiments used fixed prompts, model settings, and evaluation protocols.]]: Standard-mode results describe the tested setup rather than every implementation
- [[sysrev/dgraph/caveats/CVT - Embedded instructions remain a risk|CVT V-V4 - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.]]: Section-wise checking does not eliminate instructions embedded in documents
- [[sysrev/dgraph/caveats/CVT - Generator effects may influence detection|CVT V-V6 - Error detectability may depend on whether the same model injected and checked the errors.]]: Standard-mode comparisons may depend on which model injected the errors

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]: Standard-mode results show how much of the injected error set remains undetected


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
| `aliases` | EVD - GPT-5 detected more injected errors in NeurIPS AI research reports in Standard mode than Gemini-2.5-Pro, Claude-Sonnet-4.5, O4-Mini, or Grok-4 (mean error coverage: 0.62 vs. 0.52, 0.47, 0.44, and 0.44; overall: 0.50). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates Standard-mode error coverage across detection and synthesis models. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports/CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-09b0-79a2-8a2f-82211329f1c8 |
| `draftID` | E-F3 |
| `title` | Standard coverage varied by detector and generator |
| `summary` | Standard coverage varied by detector and generator. Primary. GPT-5 led Gemini-2.5-Pro and Claude-Sonnet-4.5 on mean coverage of planted errors: 0.62, 0.52, and 0.47, respectively (Figure 6, p. 7). Errors planted by GPT-5 averaged 0.62 coverage across detectors, compared with 0.43 for errors planted by either Gemini-2.5-Pro or Grok-4 (Figure 6, p. 7). |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.83 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Error detection |

</details>
