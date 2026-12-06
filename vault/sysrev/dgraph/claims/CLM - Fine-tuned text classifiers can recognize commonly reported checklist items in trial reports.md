---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can language models tell whether trial reports include items required by reporting guidelines|QUE Q-Q1 - How accurately can language models tell whether trial reports include items required by reporting guidelines]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines|QUE Q-Q4 - How accurately can language models evaluate research reports' alignment with reporting guidelines]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-69e9-7dd5-9502-a6055bfc9ec9
draftID: C-C1
title: "Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports."
summary: "Fine-tuned classifiers can recognize common checklist items, including eligibility criteria, outcomes, sample size determination, and registration. The results were weaker for infrequently reported items."
source: "[[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]"
citekey: jiangTextClassificationModels2024
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/clm"
  - "paper/jiangTextClassificationModels2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "16"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M6-H2
tripod_llm_pct: 64pct
---

## Claim

Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "For common items such as Eligibility Criteria (4a), Outcomes (6a), Sample Size Determination (7a), and Registration (23), its performance is over 0.8 F1 score, indicating that the model could be used for recognizing such items in practice."<span class="cite" data-cite="Jiang et al., 2024, p. 16, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Jiang et al., 2024, p. 16, Discussion, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Section headings and nearby sentences helped|EVD E-F7 · Section headings and nearby sentences helped]]: The best sentence classifier establishes overall performance against human labels
- [[sysrev/dgraph/evidence/EVD - Sentence detection varied sharply across checklist items|EVD E-F12 · Sentence detection varied sharply across checklist items]]: The item-level scores show which common checklist items the classifier recognized well

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can language models tell whether trial reports include items required by reporting guidelines|QUE Q-Q1 - How accurately can language models tell whether trial reports include items required by reporting guidelines]]: The claim identifies commonly reported items as a practical use for text classifiers
- [[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines|QUE Q-Q4 - How accurately can language models evaluate research reports' alignment with reporting guidelines]]: The claim addresses recognition of individual checklist items that appear often

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Few examples of rare items|CVT V-V1 - The small training set contained few examples of infrequently reported checklist items.]]
- [[sysrev/dgraph/caveats/CVT - Detection is not an adherence check|CVT V-V3 - The models detected whether reports mentioned checklist items, not whether the reporting or methods were adequate.]]
- [[sysrev/dgraph/caveats/CVT - Some human labels were harder to distinguish|CVT V-V7 - Human annotators agreed less on closely related checklist items, making those labels a less certain reference.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/7cec598cb66c.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/d8f3c25ddef5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/a2c947d60def.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f4040f9ff6e5.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/94bdc48ae3d8.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/c7f2f82c88ee.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/cab2c9fdf9d2.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/d0eea0e2aa22.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2158050ac9a8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f1a5d18031ef.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/6d5a734f5f4f.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/c4d4084fbf99.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o4-h1b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can language models tell whether trial reports include items required by reporting guidelines/QUE Q-Q1 - How accurately can language models tell whether trial reports include items required by reporting guidelines]]; [[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines/QUE Q-Q4 - How accurately can language models evaluate research reports' alignment with reporting guidelines]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-69e9-7dd5-9502-a6055bfc9ec9 |
| `draftID` | C-C1 |
| `title` | Fine-tuned text classifiers can recognize commonly reported checklist items in trial reports. |
| `summary` | Fine-tuned classifiers can recognize common checklist items, including eligibility criteria, outcomes, sample size determination, and registration. The results were weaker for infrequently reported items. |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/clm; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 16 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |

</details>
