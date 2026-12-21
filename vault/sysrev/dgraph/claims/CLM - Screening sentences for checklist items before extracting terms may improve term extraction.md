---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Screening sentences for checklist items before extracting terms may improve term extraction."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can language models identify reporting checklist items at different levels of detail|QUE Q-Q4 - How accurately can language models identify reporting checklist items at different levels of detail]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4f-1083-77a7-a422-566348066ed5
draftID: C-C4c
title: "Screening sentences for checklist items before extracting terms may improve term extraction."
summary: "Screening sentences before extracting terms may improve precision. The authors tested this idea using expert-marked positive sentences, not predictions from a screening model."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]"
citekey: jiangSPIRITCONSORTTMCorpusAssessing2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/clm"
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
page: "12"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 76pct
---

## Claim

Screening sentences for checklist items before extracting terms may improve term extraction.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Precision increases significantly in positive sentence only evaluation compared to all sentences evaluation, indicating that sentence-level classification before applying the term extraction model would improve performance."<span class="cite" data-cite="Jiang et al., 2025, p. 12, Technical Validation">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12
> **Caption:** The quote from Jiang et al., 2025, p. 12, Technical Validation, highlighted on the page.
>
> ![[jiangSPIRITCONSORTTMCorpusAssessing2025-clm-C-C4c-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]]: Evaluation on all or only positive sentences informs whether screening sentences first might help
- [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]]: Evaluation on all or only positive sentences informs whether screening sentences first might help
- [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]]: Evaluation on all or only positive sentences informs whether screening sentences first might help
- [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]]: Evaluation on all or only positive sentences informs whether screening sentences first might help

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can language models identify reporting checklist items at different levels of detail|QUE Q-Q4 - How accurately can language models identify reporting checklist items at different levels of detail]]: The claim describes a possible way to improve term-level checklist recognition

### Caveats

> [!info] Caveats that apply to the evidence under this claim

#### Corpus scope and coverage

- [[sysrev/dgraph/caveats/CVT - Source coverage|CVT V-V1 - PubMed Central trial publications may not represent all randomized trial publications.]]

- [[sysrev/dgraph/caveats/CVT - Presence, not adherence|CVT V-V3 - The corpus marks text related to reporting checklist items but does not judge whether reports follow the recommendations.]]

- [[sysrev/dgraph/caveats/CVT - Trial design|CVT V-V4 - The corpus covers parallel-group intervention effectiveness trials, not trial designs that need reporting guideline extensions.]]

#### Evaluation and annotation

- [[sysrev/dgraph/caveats/CVT - No external validation|CVT V-V5 - The authors tested the models only on their own curated test set, without external validation.]]

- [[sysrev/dgraph/caveats/CVT - Discontinuous terms|CVT V-V6 - The term extraction benchmark excluded annotations whose words did not form a continuous span.]]

- [[sysrev/dgraph/caveats/CVT - Single annotation after reconciliation|CVT V-V7 - After the initial double annotation, only one expert labeled each remaining protocol and results pair.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - Screening sentences for checklist items before extracting terms may improve term extraction. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can language models identify reporting checklist items at different levels of detail/QUE Q-Q4 - How accurately can language models identify reporting checklist items at different levels of detail]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4f-1083-77a7-a422-566348066ed5 |
| `draftID` | C-C4c |
| `title` | Screening sentences for checklist items before extracting terms may improve term extraction. |
| `summary` | Screening sentences before extracting terms may improve precision. The authors tested this idea using expert-marked positive sentences, not predictions from a screening model. |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025/Jiang et al. 2025]] |
| `citekey` | jiangSPIRITCONSORTTMCorpusAssessing2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/clm; paper/jiangSPIRITCONSORTTMCorpusAssessing2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/addressed |
| `page` | 12 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 76pct |

</details>
