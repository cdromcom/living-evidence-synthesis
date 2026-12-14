---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-6614-7c7e-8793-013308eafedd
draftID: Q-Q7
title: "How accurately can language models evaluate research reports' alignment with reporting guidelines?"
source: "[[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]"
citekey: jiangTextClassificationModels2024
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/que"
  - "paper/jiangSPIRITCONSORTTMCorpusAssessing2025"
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
  - "task/reporting-guideline-adherence-and-misreporting"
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
page: "4"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M6-H2
tripod_llm_pct: 64pct
summary: "How accurately can language models evaluate research reports' alignment with reporting guidelines?"
que_tier: primary
que_tier_reason: "Measures accuracy of prompted LLMs at recognizing checklist items in trial reports. This is guideline adherence checking (D) by LLMs (I) with accuracy (O) on manuscripts (P). It directly fills the overarching question."
answers_RQ: "P, I, D, O"
taskType: "Reporting-guideline adherence and misreporting"
---

## Question

How accurately can language models evaluate research reports' alignment with reporting guidelines?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]
> [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We assess in-context learning using GPT-4 for the task."<span class="cite" data-cite="Jiang et al., 2024, p. 4, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Jiang et al., 2024, p. 4, Introduction, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-que-Q-Q7-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded.

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items|CLM C-C4b - Prompted generative models show no clear advantage over fine-tuned classifiers at recognizing checklist items.]]: The claim puts prompted recognition in context by comparing it with fine-tuned classification
    - [[sysrev/dgraph/evidence/EVD - Section headings and nearby sentences helped|EVD E-F7 · Section headings and nearby sentences helped]] (supports): The fine-tuned classifier provides a benchmark for prompted recognition
    - [[sysrev/dgraph/evidence/EVD - GPT-4 scored lower without demonstration examples|EVD E-F9 · GPT-4 scored lower without demonstration examples]] (supports): This GPT-4 result tests checklist item recognition by prompting
    - [[sysrev/dgraph/evidence/EVD - One-shot prompting reduced GPT-4 sentence scores|EVD E-F10 · One-shot prompting reduced GPT-4 sentence scores]] (supports): This GPT-4 result shows whether another prompt setup helps recognition
    - [[sysrev/dgraph/evidence/EVD - Five-shot prompting reduced GPT-4 scores further|EVD E-F11 · Five-shot prompting reduced GPT-4 scores further]] (supports): This GPT-4 result rounds out the evidence across the tested prompt setups

### Also asked in Jiang et al. 2025

> [!info] Quotes
>
> "We also trained natural language processing (NLP) models that automatically identify these items in publications."<span class="cite" data-cite="Jiang et al., 2025, p. 1, Abstract">2</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Jiang et al., 2025, p. 1, Abstract, highlighted on the page.
>
> ![[jiangSPIRITCONSORTTMCorpusAssessing2025-que-Q-Q2-quote.png]]

#### Supported By (Jiang et al. 2025)

- [[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors|CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]: The claim summarizes how well baseline models detect whether reports include checklist items
    - [[sysrev/dgraph/evidence/EVD - Sentence classifier performed better on pooled labels|EVD E-F1 · Sentence classifier performed better on pooled labels]] (supports): The sentence recognition result contributes to the overall assessment of checklist item detection
    - [[sysrev/dgraph/evidence/EVD - Protocol sentences showed uneven checklist detection|EVD E-F2 · Protocol sentences showed uneven checklist detection]] (supports): The sentence recognition result contributes to the overall assessment of checklist item detection
    - [[sysrev/dgraph/evidence/EVD - Results sentences scored above the prior benchmark|EVD E-F3 · Results sentences scored above the prior benchmark]] (supports): The sentence recognition result contributes to the overall assessment of checklist item detection
    - [[sysrev/dgraph/evidence/EVD - Whole articles scored higher than individual sentences|EVD E-F4 · Whole articles scored higher than individual sentences]] (supports): The article recognition result shows how well the baseline detects checklist items in whole reports
    - [[sysrev/dgraph/evidence/EVD - Whole protocols showed stronger checklist item detection|EVD E-F5 · Whole protocols showed stronger checklist item detection]] (supports): The article recognition result shows how well the baseline detects checklist items in whole reports
    - [[sysrev/dgraph/evidence/EVD - Whole results reports scored above prior work|EVD E-F6 · Whole results reports scored above prior work]] (supports): The article recognition result shows how well the baseline detects checklist items in whole reports
    - [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]] (supports): The term extraction result shows how well the baseline finds specific mentions of checklist items
    - [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]] (supports): The term extraction result shows how well the baseline finds specific mentions of checklist items
    - [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]] (supports): The term extraction result shows how well a tested model finds specific mentions of checklist items
    - [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]] (supports): The term extraction result shows how well a tested model finds specific mentions of checklist items

- [[sysrev/dgraph/claims/CLM - Language models may be useful for detecting reporting checklist items in whole trial publications|CLM C-C3a - Language models may be useful for detecting reporting checklist items in whole trial publications.]]: The claim interprets accuracy for detecting checklist item presence in whole reports
    - [[sysrev/dgraph/evidence/EVD - Whole articles scored higher than individual sentences|EVD E-F4 · Whole articles scored higher than individual sentences]] (supports): The article-level benchmark result informs whether checklist detection may be useful in practice
    - [[sysrev/dgraph/evidence/EVD - Whole protocols showed stronger checklist item detection|EVD E-F5 · Whole protocols showed stronger checklist item detection]] (supports): The article-level benchmark result informs whether checklist detection may be useful in practice
    - [[sysrev/dgraph/evidence/EVD - Whole results reports scored above prior work|EVD E-F6 · Whole results reports scored above prior work]] (supports): The article-level benchmark result informs whether checklist detection may be useful in practice

#### Refuted By (Jiang et al. 2025)

None recorded. No claim of this paper refutes this question.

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
| `aliases` | QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-6614-7c7e-8793-013308eafedd |
| `draftID` | Q-Q7 |
| `title` | How accurately can language models evaluate research reports' alignment with reporting guidelines? |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/que; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 4 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |
| `summary` | How accurately can language models evaluate research reports' alignment with reporting guidelines? |
| `que_tier` | primary |
| `que_tier_reason` | Measures accuracy of prompted LLMs at recognizing checklist items in trial reports. This is guideline adherence checking (D) by LLMs (I) with accuracy (O) on manuscripts (P). It directly fills the overarching question. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
