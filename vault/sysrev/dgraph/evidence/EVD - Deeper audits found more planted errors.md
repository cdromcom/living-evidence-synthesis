---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Claude-Sonnet-4.5, Gemini-2.5-Pro, and GPT-5 found more injected errors in NeurIPS AI research reports in Deep than Standard or Fast mode (error coverage: 57.3% vs. 48.4% vs. 35.1%; 70.3% vs. 60.7% vs. 53.8%; 80.6% vs. 69.6% vs. 67.7%)."
evd_tier: primary
evd_tier_reason: "Evaluates how detection depth (Fast, Standard, Deep) affects paper-level error coverage."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Structured error checks help LLMs find scientific errors in research reports|CLM C-C1b - Structured error checks help LLMs find scientific errors in research reports.]]"
refutes_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-09c5-7c05-9a47-1390ae086753
draftID: E-F4
title: "Deeper audits found more planted errors"
summary: "Deeper audits found more planted errors. Primary. From Fast to Standard to Deep, Claude-Sonnet-4.5 covered 35.1%, 48.4%, and 57.3% of O4-Mini’s planted errors (Table 8, p. 16). Gemini-2.5-Pro covered 53.8%, 60.7%, and 70.3% of GPT-5’s planted errors (Table 8, p. 16). GPT-5 covered 67.7%, 69.6%, and 80.6% of its own planted errors (Table 8, p. 16). The full comparison is not yet confirmed by a ..."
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
page: "14"
check_detail_check: "minor (partly, supported; by another model)"
check_decision_model_score: 0.91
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

Claude-Sonnet-4.5, Gemini-2.5-Pro, and GPT-5 found more injected errors in NeurIPS AI research reports in Deep than Standard or Fast mode (error coverage: 57.3% vs. 48.4% vs. 35.1%; 70.3% vs. 60.7% vs. 53.8%; 80.6% vs. 69.6% vs. 67.7%).

> "Across all model combinations, increasing analytical depth consistently improves coverage for most error categories."<span class="cite" data-cite="Tu et al., 2026, p. 14, Appendix B.4">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Tu et al., 2026, p. 14, Appendix B.4, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F4-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Paper-level scientific errors across eight categories and cross-section consistency errors.
>
> **Outcome measured:** accuracy: Error Coverage (EC) = 35.1 % (PDF page 16); accuracy: Error Coverage (EC) = 48.4 % (PDF page 16); accuracy: Error Coverage (EC) = 57.3 % (PDF page 16); accuracy: Error Coverage (EC) = 53.8 % (PDF page 16); accuracy: Error Coverage (EC) = 60.7 % (PDF page 16); accuracy: Error Coverage (EC) = 70.3 % (PDF page 16); accuracy: Error Coverage (EC) = 67.7 % (PDF page 16); accuracy: Error Coverage (EC) = 69.6 % (PDF page 16); accuracy: Error Coverage (EC) = 80.6 % (PDF page 16).
>
> **Index test (AI system):** Claude-Sonnet-4.5, Gemini-2.5-Pro, and GPT-5 under Fast, Standard, and Deep detection modes.

### How?

> **Reference test:** Injected synthetic ground-truth errors adjudicated by GPT-5.1.

### When?

> **Timeframe:** NeurIPS 2025 papers; model release and run dates Not reported.

### Who?

> **Population:** NeurIPS 2025 subset papers corrupted by O4-Mini or GPT-5.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Claude-Sonnet-4.5 Fast Overall EC | 35.1 | % | 16 |
| Claude-Sonnet-4.5 Standard Overall EC | 48.4 | % | 16 |
| Claude-Sonnet-4.5 Deep Overall EC | 57.3 | % | 16 |
| Gemini-2.5-Pro Fast Overall EC | 53.8 | % | 16 |
| Gemini-2.5-Pro Standard Overall EC | 60.7 | % | 16 |
| Gemini-2.5-Pro Deep Overall EC | 70.3 | % | 16 |
| GPT-5 Fast Overall EC | 67.7 | % | 16 |
| GPT-5 Standard Overall EC | 69.6 | % | 16 |
| GPT-5 Deep Overall EC | 80.6 | % | 16 |

## Caveats

> [!info] Caveats applying to this evidence

#### Coverage limits

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]: Deep-mode performance does not establish accuracy in other fields or languages

- [[sysrev/dgraph/caveats/CVT - Incomplete error labels|CVT V-V2 - Neither the injected labels nor the PubPeer annotations cover all naturally occurring scientific errors.]]: Deep-mode coverage can miss kinds of real errors absent from the benchmark

#### Experimental design

- [[sysrev/dgraph/caveats/CVT - Fixed experimental settings|CVT V-V3 - The experiments used fixed prompts, model settings, and evaluation protocols.]]: Deep-mode results depend on the evaluation setup used in the benchmark

- [[sysrev/dgraph/caveats/CVT - Generator effects may influence detection|CVT V-V6 - Error detectability may depend on whether the same model injected and checked the errors.]]: Deep-mode coverage may partly reflect effects of using the same model for injection and detection

#### Leakage and injection

- [[sysrev/dgraph/caveats/CVT - Embedded instructions remain a risk|CVT V-V4 - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.]]: A more intensive audit workflow can still encounter document-level prompt injection

- [[sysrev/dgraph/caveats/CVT - Retrieval may expose source information|CVT V-V8 - Scholarly retrieval in Deep mode may have indirectly exposed detectors to information from the original reports.]]: Deep-mode coverage may partly reflect retrieved information about the original reports

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Structured error checks help LLMs find scientific errors in research reports|CLM C-C1b - Structured error checks help LLMs find scientific errors in research reports.]]: Deep mode tests a more intensive structured approach to error detection

## Refutes Claim(s)

> [!info] Claims this evidence refutes (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]: Deep-mode results show that more intensive checking still misses some errors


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
| `aliases` | EVD - Claude-Sonnet-4.5, Gemini-2.5-Pro, and GPT-5 found more injected errors in NeurIPS AI research reports in Deep than Standard or Fast mode (error coverage: 57.3% vs. 48.4% vs. 35.1%; 70.3% vs. 60.7% vs. 53.8%; 80.6% vs. 69.6% vs. 67.7%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates how detection depth (Fast, Standard, Deep) affects paper-level error coverage. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Structured error checks help LLMs find scientific errors in research reports/CLM C-C1b - Structured error checks help LLMs find scientific errors in research reports.]] |
| `refutes_CLM` | [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports/CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-09c5-7c05-9a47-1390ae086753 |
| `draftID` | E-F4 |
| `title` | Deeper audits found more planted errors |
| `summary` | Deeper audits found more planted errors. Primary. From Fast to Standard to Deep, Claude-Sonnet-4.5 covered 35.1%, 48.4%, and 57.3% of O4-Mini’s planted errors (Table 8, p. 16). Gemini-2.5-Pro covered 53.8%, 60.7%, and 70.3% of GPT-5’s planted errors (Table 8, p. 16). GPT-5 covered 67.7%, 69.6%, and 80.6% of its own planted errors (Table 8, p. 16). The full comparison is not yet confirmed by a ... |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 14 |
| `check_detail_check` | minor (partly, supported; by another model) |
| `check_decision_model_score` | 0.91 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |
| `taskType` | Error detection |

</details>
