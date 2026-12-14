---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can language models identify reporting checklist items at different levels of detail?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4f-0ecc-765f-8fed-7ed38f655d66
draftID: Q-Q4
title: "How accurately can language models identify reporting checklist items at different levels of detail?"
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]"
citekey: jiangSPIRITCONSORTTMCorpusAssessing2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/que"
  - "paper/jiangSPIRITCONSORTTMCorpusAssessing2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/high"
page: "3"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 76pct
summary: "How accurately can language models identify reporting checklist items at different levels of detail?"
que_tier: primary
que_tier_reason: "Measures model accuracy in identifying checklist items at different levels of granularity. This fills P, I, and O for the reporting-guideline adherence judgement, and the granularity levels are part of how the accuracy is reported."
answers_RQ: "P, I, D, O"
taskType: "Reporting-guideline adherence and misreporting"
---

## Question

How accurately can language models identify reporting checklist items at different levels of detail?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We trained and validated strong baseline models based on state-of-the-art neural network architectures for article, sentence, and term level recognition of RCT characteristics."<span class="cite" data-cite="Jiang et al., 2025, p. 3, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 3
> **Caption:** The quote from Jiang et al., 2025, p. 3, Introduction, highlighted on the page.
>
> ![[jiangSPIRITCONSORTTMCorpusAssessing2025-que-Q-Q4-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors|CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]: The claim summarizes benchmark performance across levels of detail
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

- [[sysrev/dgraph/claims/CLM - Language models may be useful for detecting reporting checklist items in whole trial publications|CLM C-C3a - Language models may be useful for detecting reporting checklist items in whole trial publications.]]: The claim characterizes performance at the whole-report level
    - [[sysrev/dgraph/evidence/EVD - Whole articles scored higher than individual sentences|EVD E-F4 · Whole articles scored higher than individual sentences]] (supports): The article-level benchmark result informs whether checklist detection may be useful in practice
    - [[sysrev/dgraph/evidence/EVD - Whole protocols showed stronger checklist item detection|EVD E-F5 · Whole protocols showed stronger checklist item detection]] (supports): The article-level benchmark result informs whether checklist detection may be useful in practice
    - [[sysrev/dgraph/evidence/EVD - Whole results reports scored above prior work|EVD E-F6 · Whole results reports scored above prior work]] (supports): The article-level benchmark result informs whether checklist detection may be useful in practice

- [[sysrev/dgraph/claims/CLM - Section headings and sentence positions help models extract checklist terms from trial publications|CLM C-C4b - Section headings and sentence positions help models extract checklist terms from trial publications.]]: The claim identifies document context as a way to improve term-level recognition
    - [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]] (supports): The extraction benchmark provides a comparison for testing the benefit of section context
    - [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]] (supports): The extraction benchmark provides a comparison for testing the benefit of section context
    - [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]] (supports): The extraction benchmark provides a comparison for testing the benefit of section context
    - [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]] (supports): The extraction benchmark provides a comparison for testing the benefit of section context

- [[sysrev/dgraph/claims/CLM - Screening sentences for checklist items before extracting terms may improve term extraction|CLM C-C4c - Screening sentences for checklist items before extracting terms may improve term extraction.]]: The claim describes a possible way to improve term-level checklist recognition
    - [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]] (supports): Evaluation on all or only positive sentences informs whether screening sentences first might help
    - [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]] (supports): Evaluation on all or only positive sentences informs whether screening sentences first might help
    - [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]] (supports): Evaluation on all or only positive sentences informs whether screening sentences first might help
    - [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]] (supports): Evaluation on all or only positive sentences informs whether screening sentences first might help

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Language models still need improvement in finding the sentences that report trial checklist items|CLM C-C3b - Language models still need improvement in finding the sentences that report trial checklist items.]]: The claim identifies sentence-level recognition as an area that still needs improvement
    - [[sysrev/dgraph/evidence/EVD - Sentence classifier performed better on pooled labels|EVD E-F1 · Sentence classifier performed better on pooled labels]] (supports): The sentence-level result shows how well the model locates checklist items against expert labels
    - [[sysrev/dgraph/evidence/EVD - Protocol sentences showed uneven checklist detection|EVD E-F2 · Protocol sentences showed uneven checklist detection]] (supports): The sentence-level result shows how well the model locates checklist items against expert labels
    - [[sysrev/dgraph/evidence/EVD - Results sentences scored above the prior benchmark|EVD E-F3 · Results sentences scored above the prior benchmark]] (supports): The sentence-level result shows how well the model locates checklist items against expert labels

- [[sysrev/dgraph/claims/CLM - Term extraction models struggle to find the exact boundaries of text that reports checklist items|CLM C-C4a - Term extraction models struggle to find the exact boundaries of text that reports checklist items.]]: The claim identifies exact text boundaries as a difficulty in term-level checklist recognition
    - [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]] (supports): The comparison of exact and overlapping matches shows the effect of boundary errors
    - [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]] (supports): The comparison of exact and overlapping matches shows the effect of boundary errors
    - [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]] (supports): The comparison of exact and overlapping matches shows the effect of boundary errors
    - [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]] (supports): The comparison of exact and overlapping matches shows the effect of boundary errors
    - [[sysrev/dgraph/evidence/EVD - Standard terms were easier to extract|EVD E-F15 · Standard terms were easier to extract]] (supports): Longer terms showed larger gaps between exact and overlapping matches


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/a432a8510dd6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/bc2ac86f48e8.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:04 | `adjudicate-v2.md` (not in a git repository) | `responses/38167dc5d3cb.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/354f27c69573.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/1a6eb30d6a28.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/31d13e2bca9c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/b4618fafa91f.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/af2af1d5a7f5.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/330fc182d41e.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/72c257b1693a.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/2e74c9176f6e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/2b0251798217.txt` |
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
| `aliases` | QUE - How accurately can language models identify reporting checklist items at different levels of detail? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4f-0ecc-765f-8fed-7ed38f655d66 |
| `draftID` | Q-Q4 |
| `title` | How accurately can language models identify reporting checklist items at different levels of detail? |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025/Jiang et al. 2025]] |
| `citekey` | jiangSPIRITCONSORTTMCorpusAssessing2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/que; paper/jiangSPIRITCONSORTTMCorpusAssessing2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/reporting-guideline-adherence-and-misreporting |
| `page` | 3 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 76pct |
| `summary` | How accurately can language models identify reporting checklist items at different levels of detail? |
| `que_tier` | primary |
| `que_tier_reason` | Measures model accuracy in identifying checklist items at different levels of granularity. This fills P, I, and O for the reporting-guideline adherence judgement, and the granularity levels are part of how the accuracy is reported. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
