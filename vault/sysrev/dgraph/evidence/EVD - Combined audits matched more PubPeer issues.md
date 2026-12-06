---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5-2025-08-07 zero-shot checked 50 PubPeer research reports and matched more issues in Standard mode than with a global scan or section audit alone (soft issue coverage: 34.21% vs. 24.34% and 21.71%)."
evd_tier: primary
evd_tier_reason: "Evaluates zero-shot error detection on real-world PubPeer-discussed papers."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLM error checks can help authors audit their research reports before submission|CLM C-C4 - LLM error checks can help authors audit their research reports before submission.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-0d4f-7b0c-bfac-9dcc63af783b
draftID: E-F9
title: "Combined audits matched more PubPeer issues"
summary: "Combined audits matched more PubPeer issues. Primary. Soft issue coverage gives partial matches less credit than full matches. The combined audit reached 34.21% soft coverage, compared with 24.34% for the global scan and 21.71% for the section audit alone (Table 3, p. 7). The combined audit matched at least one issue on 46.00% of reports, compared with 36.00% and 34.00%, respectively (Table 3, p. ..."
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
check_detail_check: "pass (supported, supported, supported; by another model)"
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

GPT-5-2025-08-07 zero-shot checked 50 PubPeer research reports and matched more issues in Standard mode than with a global scan or section audit alone (soft issue coverage: 34.21% vs. 24.34% and 21.71%).

> "Standard (global scan + memory-guided section audit) 19 full + 14 partial 34.21 46.00"<span class="cite" data-cite="Tu et al., 2026, p. 7, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Tu et al., 2026, p. 7, Results, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-evd-E-F9-quote.png]]


> [!grounding]- Grounding screenshot: Table 3, p. 7
> **Caption:** Table 3 of Tu et al. 2026, the table that the numbers come from.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-src-table3-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Real-world scientific issues discussed on PubPeer.
>
> **Outcome measured:** accuracy: Soft Issue Coverage = 34.21 % (PDF page 7); accuracy: Paper Hit Rate = 46.00 % (PDF page 7); accuracy: Soft Issue Coverage = 24.34 % (PDF page 7); accuracy: Paper Hit Rate = 36.00 % (PDF page 7); accuracy: Soft Issue Coverage = 21.71 % (PDF page 7); accuracy: Paper Hit Rate = 34.00 % (PDF page 7); accuracy: Soft Issue Coverage (text-checkable subset) = 42.86 % (PDF page 8).
>
> **Index test (AI system):** GPT-5-2025-08-07 in Fast, Standard w/o global scan, and combined Standard modes.

### How?

> **Reference test:** 76 PubPeer-derived silver issue labels (42 checkable from manuscript text alone).

### When?

> **Timeframe:** Recent PubPeer-discussed papers (exact dates Not reported); detector GPT-5-2025-08-07.

### Who?

> **Population:** 50 recent PubPeer-discussed papers with accessible PDFs and 76 PubPeer-derived silver issue labels.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| PubPeer papers | 50 | papers | 7 |
| PubPeer silver labels | 76 | labels | 7 |
| Standard full matches | 19 | issues | 7 |
| Standard partial matches | 14 | issues | 7 |
| Standard soft issue coverage | 34.21 | % | 7 |
| Standard paper hit rate | 46.00 | % | 7 |
| Fast full matches | 13 | issues | 7 |
| Fast partial matches | 11 | issues | 7 |
| Fast soft issue coverage | 24.34 | % | 7 |
| Fast paper hit rate | 36.00 | % | 7 |
| Standard w/o global scan full matches | 10 | issues | 7 |
| Standard w/o global scan partial matches | 13 | issues | 7 |
| Standard w/o global scan soft issue coverage | 21.71 | % | 7 |
| Standard w/o global scan paper hit rate | 34.00 | % | 7 |
| Text-checkable labels | 42 | labels | 8 |
| Text-checkable soft coverage | 42.86 | % | 8 |
| Text-checkable full matches | 14 | issues | 8 |
| Text-checkable partial matches | 8 | issues | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Incomplete error labels|CVT V-V2 - Neither the injected labels nor the PubPeer annotations cover all naturally occurring scientific errors.]]: PubPeer annotations do not list every real issue in the reports
- [[sysrev/dgraph/caveats/CVT - Embedded instructions remain a risk|CVT V-V4 - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.]]: Transfer to real reports does not establish robustness to embedded instructions

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM error checks can help authors audit their research reports before submission|CLM C-C4 - LLM error checks can help authors audit their research reports before submission.]]: Transfer to reports discussed on PubPeer tests detection against naturally occurring issues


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
| `aliases` | EVD - GPT-5-2025-08-07 zero-shot checked 50 PubPeer research reports and matched more issues in Standard mode than with a global scan or section audit alone (soft issue coverage: 34.21% vs. 24.34% and 21.71%). |
| `evd_tier` | primary |
| `evd_tier_reason` | Evaluates zero-shot error detection on real-world PubPeer-discussed papers. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLM error checks can help authors audit their research reports before submission/CLM C-C4 - LLM error checks can help authors audit their research reports before submission.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-0d4f-7b0c-bfac-9dcc63af783b |
| `draftID` | E-F9 |
| `title` | Combined audits matched more PubPeer issues |
| `summary` | Combined audits matched more PubPeer issues. Primary. Soft issue coverage gives partial matches less credit than full matches. The combined audit reached 34.21% soft coverage, compared with 24.34% for the global scan and 21.71% for the section audit alone (Table 3, p. 7). The combined audit matched at least one issue on 46.00% of reports, compared with 36.00% and 34.00%, respectively (Table 3, p. ... |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/evd; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/error-detection |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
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
