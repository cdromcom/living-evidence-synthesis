---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs trace claims to their supporting evidence in research reports|QUE Q-Q1 - How well can LLMs trace claims to their supporting evidence in research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs find support for claims when the evidence is scattered across a research report|QUE Q-Q4 - How well can LLMs find support for claims when the evidence is scattered across a research report]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-ee8c-7616-93c7-e50cc5690d13
draftID: C-C3b
title: "Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence."
summary: "The authors describe proprietary models as generally more consistent. That pattern was not uniform: both proprietary Claude and open-source LLaMA produced sharply different pair counts across prompting strategies."
source: "[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]"
citekey: javajiCanAIValidate2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/clm"
  - "paper/javajiCanAIValidate2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "2363"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 67pct
---

## Claim

Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Closed-source models generally displayed more stable performances, while open-source models offered broad yet inconsistent coverage."<span class="cite" data-cite="Javaji et al., 2025, p. 2363, Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2363
> **Caption:** The quote from Javaji et al., 2025, p. 2363, Conclusion, highlighted on the page.
>
> ![[javajiCanAIValidate2025-clm-C-C3b-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Higher recall often came with lower precision|EVD E-F3 · Higher recall often came with lower precision]]: The link reasoning comparison helps show how performance varies across models
- [[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths|EVD E-F6 · One-by-One kept recall steadier across lengths]]: The cross-model results support the comparison of performance stability

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]]: The strategy comparison bears on whether retrieval performance holds up across prompting methods

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs trace claims to their supporting evidence in research reports|QUE Q-Q1 - How well can LLMs trace claims to their supporting evidence in research reports]]: The claim distinguishes model groups by the stability of their claim tracing performance
- [[sysrev/dgraph/questions/QUE - How well can LLMs find support for claims when the evidence is scattered across a research report|QUE Q-Q4 - How well can LLMs find support for claims when the evidence is scattered across a research report]]: Uneven coverage makes retrieval of scattered evidence less dependable

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Narrow selection of reports|CVT V-V1 - The benchmark mainly used recent, short reports in artificial intelligence and machine learning that were not math-intensive, limiting generalizability.]]
- [[sysrev/dgraph/caveats/CVT - No specialized reasoning architectures|CVT V-V2 - The study did not test architectures designed specifically for reasoning across long research reports.]]
- [[sysrev/dgraph/caveats/CVT - Human evidence labels varied|CVT V-V3 - Human raters often marked different supporting sentences, making the evidence reference less reliable.]]
- [[sysrev/dgraph/caveats/CVT - Incomplete sentence-distance comparison|CVT V-V6 - The sentence distance analysis omitted One-by-One prompting for Gemini and Ministral.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/9ce43f403ef1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/a07d083d6d94.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/c7a5d5059ed5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f03a6dc1af14.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/9de2c272e245.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/adc82e67262f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/95688a947f58.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/254cbd7c7d0e.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f0d0c6b3f4d1.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/cdad42839ed4.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/a729973bae22.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/21411dd23e17.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How well can LLMs trace claims to their supporting evidence in research reports/QUE Q-Q1 - How well can LLMs trace claims to their supporting evidence in research reports]]; [[sysrev/dgraph/questions/QUE - How well can LLMs find support for claims when the evidence is scattered across a research report/QUE Q-Q4 - How well can LLMs find support for claims when the evidence is scattered across a research report]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-ee8c-7616-93c7-e50cc5690d13 |
| `draftID` | C-C3b |
| `title` | Proprietary LLMs are generally more consistent than open-source LLMs at tracing claims to evidence. |
| `summary` | The authors describe proprietary models as generally more consistent. That pattern was not uniform: both proprietary Claude and open-source LLaMA produced sharply different pair counts across prompting strategies. |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 2363 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |

</details>
