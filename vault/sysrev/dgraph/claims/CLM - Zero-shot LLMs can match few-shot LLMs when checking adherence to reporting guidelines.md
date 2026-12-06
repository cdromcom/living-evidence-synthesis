---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q1 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d49-19cb-7cc4-87ee-e4a49b8dcba1
draftID: C-C1a
title: "Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines."
summary: "Prompts without examples can match prompts with examples on reporting checks. The authors observed this on CONSORT and SPIRIT."
source: "[[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|Chen et al. 2025]]"
citekey: chenAutoReporterDevelopmentArtificial2025
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/clm"
  - "paper/chenAutoReporterDevelopmentArtificial2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "6"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 60pct
---

## Claim

Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025|Chen et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "a zero-shot, no RAG retrieval strategy paired with the reasoning gpt-o3-mini LLM delivers the optimal balance of classification performance, cost, and runtime."<span class="cite" data-cite="Chen et al., 2025, p. 6, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Chen et al., 2025, p. 6, Discussion, highlighted on the page.
>
> ![[chenAutoReporterDevelopmentArtificial2025-clm-C-C1a-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Secondary Retrieval did not improve CONSORT validation|EVD E-F1 · Secondary: Retrieval did not improve CONSORT validation]]: Zero-shot prompting was non-inferior to few-shot prompting on the CONSORT validation set
- [[sysrev/dgraph/evidence/EVD - Secondary The paper compares models, not splits|EVD E-F3 · Secondary: The paper compares models, not splits]]: The zero-shot comparison also held on the CONSORT and SPIRIT test sets

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q1 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]: The claim says that examples in the prompt need not improve the accuracy of reporting checks
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]: The claim says that LLMs can assess manuscript reporting just as well without examples in the prompt

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Specialized fields may need different methods|CVT V-V2 - Zero-shot checks rely on the model's biomedical language knowledge, so retrieval or fine-tuning may still help in specialized fields.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/a4f8c7e2ae18.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/5cac9bf73890.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/6675711c9fe6.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/00f683a4372c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/40ca4a8c3449.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/b6a5f2dba9a8.txt` |
> | draft_check_cut1 | Gemini 4 Neon (`gemini-4-neon`) | low | 2026-12-06 07:52 | `draft-nodes-v6.md` (not in a git repository) | `responses/14922d1d56d9.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/d2d84554f866.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/dcab4bae45db.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/46d9385d6e98.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/400e64ca1b2b.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/8ed9d27ec0a8.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q1 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d49-19cb-7cc4-87ee-e4a49b8dcba1 |
| `draftID` | C-C1a |
| `title` | Zero-shot LLMs can match few-shot LLMs when checking adherence to reporting guidelines. |
| `summary` | Prompts without examples can match prompts with examples on reporting checks. The authors observed this on CONSORT and SPIRIT. |
| `source` | [[sysrev/dgraph/source/chenAutoReporterDevelopmentArtificial2025/Chen et al. 2025]] |
| `citekey` | chenAutoReporterDevelopmentArtificial2025 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/clm; paper/chenAutoReporterDevelopmentArtificial2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 6 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 60pct |

</details>
