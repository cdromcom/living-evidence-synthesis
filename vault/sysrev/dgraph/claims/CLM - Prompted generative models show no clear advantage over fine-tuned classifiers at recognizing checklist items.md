---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines|QUE Q-Q7 - How accurately can language models evaluate research reports' alignment with reporting guidelines]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-6dc8-72c2-b807-9bc3fd61a960
draftID: C-C4b
title: "Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items."
summary: "Prompted GPT-4 scored below the reported fine-tuned classifier results. Adding the randomly selected examples did not improve its F1 scores."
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
page: "19"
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

Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We did not observe significant benefits from using LLMs for data augmentation or in-context learning"<span class="cite" data-cite="Jiang et al., 2024, p. 19, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 19
> **Caption:** The quote from Jiang et al., 2024, p. 19, Discussion, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-clm-C-C4b-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Section headings and nearby sentences helped|EVD E-F7 · Section headings and nearby sentences helped]]: The fine-tuned classifier provides a benchmark for prompted recognition
- [[sysrev/dgraph/evidence/EVD - GPT-4 scored lower without demonstration examples|EVD E-F9 · GPT-4 scored lower without demonstration examples]]: This GPT-4 result tests checklist item recognition by prompting
- [[sysrev/dgraph/evidence/EVD - One-shot prompting reduced GPT-4 sentence scores|EVD E-F10 · One-shot prompting reduced GPT-4 sentence scores]]: This GPT-4 result shows whether another prompt setup helps recognition
- [[sysrev/dgraph/evidence/EVD - Five-shot prompting reduced GPT-4 scores further|EVD E-F11 · Five-shot prompting reduced GPT-4 scores further]]: This GPT-4 result rounds out the evidence across the tested prompt setups

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines|QUE Q-Q7 - How accurately can language models evaluate research reports' alignment with reporting guidelines]]: The claim puts prompted recognition in context by comparing it with fine-tuned classification

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Few examples of rare items|CVT V-V1 - The small training set contained few examples of infrequently reported checklist items.]]
- [[sysrev/dgraph/caveats/CVT - Few prompting strategies tested|CVT V-V2 - The study tested few prompting strategies for generative models.]]
- [[sysrev/dgraph/caveats/CVT - Detection is not an adherence check|CVT V-V3 - The models detected whether reports mentioned checklist items, not whether the reporting or methods were adequate.]]
- [[sysrev/dgraph/caveats/CVT - Different evaluation samples|CVT V-V4 - The study tested GPT-4 in-context learning on only 10 randomly sampled trial reports rather than the full corpus.]]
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
| `aliases` | CLM - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines/QUE Q-Q7 - How accurately can language models evaluate research reports' alignment with reporting guidelines]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-6dc8-72c2-b807-9bc3fd61a960 |
| `draftID` | C-C4b |
| `title` | Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items. |
| `summary` | Prompted GPT-4 scored below the reported fine-tuned classifier results. Adding the randomly selected examples did not improve its F1 scores. |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/clm; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 19 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |

</details>
