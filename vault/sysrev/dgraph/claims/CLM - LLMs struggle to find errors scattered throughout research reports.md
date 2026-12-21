---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs struggle to find errors scattered throughout research reports."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q1 - How well can LLMs identify errors in research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q3 - How well can LLMs review research reports]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2c-2d0e-7212-b184-0f08c97f0403
draftID: C-C1a
title: "LLMs struggle to find errors scattered throughout research reports."
summary: "LLMs miss many scattered scientific errors in full reports, especially in a single pass."
source: "[[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]"
citekey: tuPaperAuditBenchBenchmarkingError2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/clm"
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
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 74pct
---

## Claim

LLMs struggle to find errors scattered throughout research reports.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "sparse, distributed errors remain challenging"<span class="cite" data-cite="Tu et al., 2026, p. 9, Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Tu et al., 2026, p. 9, Conclusion, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-clm-C-C1a-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Fast scans missed many planted errors|EVD E-F1 · Fast scans missed many planted errors]]: Fast-mode results show the difficulty of finding injected errors across full reports
- [[sysrev/dgraph/evidence/EVD - Standard coverage varied by detector and generator|EVD E-F3 · Standard coverage varied by detector and generator]]: Standard-mode results show how much of the injected error set remains undetected

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors|EVD E-F4 · Deeper audits found more planted errors]]: Deep-mode results show that more intensive checking still misses some errors

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports|QUE Q-Q1 - How well can LLMs identify errors in research reports]]: The claim identifies a kind of error that LLMs struggle to detect
- [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports|QUE Q-Q3 - How well can LLMs review research reports]]: Missing scattered errors limits the technical scrutiny an LLM review can provide

### Caveats

> [!info] Caveats that apply to the evidence under this claim

#### Scope and setup

- [[sysrev/dgraph/caveats/CVT - Narrow field and language scope|CVT V-V1 - The benchmark covers only English-language AI and machine learning research reports.]]

- [[sysrev/dgraph/caveats/CVT - Fixed experimental settings|CVT V-V3 - The experiments used fixed prompts, model settings, and evaluation protocols.]]

#### Incomplete ground truth

- [[sysrev/dgraph/caveats/CVT - Incomplete error labels|CVT V-V2 - Neither the injected labels nor the PubPeer annotations cover all naturally occurring scientific errors.]]

- [[sysrev/dgraph/caveats/CVT - Unmatched does not mean wrong|CVT V-V5 - A detector finding that does not match an injected error may still identify a real problem.]]

#### Contamination and bias risks

- [[sysrev/dgraph/caveats/CVT - Embedded instructions remain a risk|CVT V-V4 - Documents can still inject instructions into the audit workflow despite structured outputs and evidence anchors.]]

- [[sysrev/dgraph/caveats/CVT - Generator effects may influence detection|CVT V-V6 - Error detectability may depend on whether the same model injected and checked the errors.]]

- [[sysrev/dgraph/caveats/CVT - Retrieval may expose source information|CVT V-V8 - Scholarly retrieval in Deep mode may have indirectly exposed detectors to information from the original reports.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLMs struggle to find errors scattered throughout research reports. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How well can LLMs identify errors in research reports/QUE Q-Q1 - How well can LLMs identify errors in research reports]]; [[sysrev/dgraph/questions/QUE - How well can LLMs review research reports/QUE Q-Q3 - How well can LLMs review research reports]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2c-2d0e-7212-b184-0f08c97f0403 |
| `draftID` | C-C1a |
| `title` | LLMs struggle to find errors scattered throughout research reports. |
| `summary` | LLMs miss many scattered scientific errors in full reports, especially in a single pass. |
| `source` | [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026/Tu et al. 2026]] |
| `citekey` | tuPaperAuditBenchBenchmarkingError2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/clm; paper/tuPaperAuditBenchBenchmarkingError2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 9 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 74pct |

</details>
