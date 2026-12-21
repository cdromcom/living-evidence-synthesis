---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can language models evaluate research reports' alignment with reporting guidelines]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can language models identify reporting checklist items at different levels of detail|QUE Q-Q4 - How accurately can language models identify reporting checklist items at different levels of detail]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4f-0ed8-7994-ae81-1d5414265f76
draftID: C-C2
title: "Baseline language models identify trial reporting checklist items reasonably well, but still make errors."
summary: "The benchmark models detected many checklist items but missed some rare items and confused similar labels."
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
page: "13"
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

Baseline language models identify trial reporting checklist items reasonably well, but still make errors.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our baseline models show reasonable performance, although there is room for improvement."<span class="cite" data-cite="Jiang et al., 2025, p. 13, Strengths and Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Jiang et al., 2025, p. 13, Strengths and Limitations, highlighted on the page.
>
> ![[jiangSPIRITCONSORTTMCorpusAssessing2025-clm-C-C2-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

#### Sentence-level classification

- [[sysrev/dgraph/evidence/EVD - Sentence classifier performed better on pooled labels|EVD E-F1 · Sentence classifier performed better on pooled labels]]: The sentence recognition result contributes to the overall assessment of checklist item detection

- [[sysrev/dgraph/evidence/EVD - Protocol sentences showed uneven checklist detection|EVD E-F2 · Protocol sentences showed uneven checklist detection]]: The sentence recognition result contributes to the overall assessment of checklist item detection

- [[sysrev/dgraph/evidence/EVD - Results sentences scored above the prior benchmark|EVD E-F3 · Results sentences scored above the prior benchmark]]: The sentence recognition result contributes to the overall assessment of checklist item detection

#### Article-level classification

- [[sysrev/dgraph/evidence/EVD - Whole articles scored higher than individual sentences|EVD E-F4 · Whole articles scored higher than individual sentences]]: The article recognition result shows how well the baseline detects checklist items in whole reports

- [[sysrev/dgraph/evidence/EVD - Whole protocols showed stronger checklist item detection|EVD E-F5 · Whole protocols showed stronger checklist item detection]]: The article recognition result shows how well the baseline detects checklist items in whole reports

- [[sysrev/dgraph/evidence/EVD - Whole results reports scored above prior work|EVD E-F6 · Whole results reports scored above prior work]]: The article recognition result shows how well the baseline detects checklist items in whole reports

#### Term extraction

- [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]]: The term extraction result shows how well the baseline finds specific mentions of checklist items

- [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]]: The term extraction result shows how well the baseline finds specific mentions of checklist items

- [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]]: The term extraction result shows how well a tested model finds specific mentions of checklist items

- [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]]: The term extraction result shows how well a tested model finds specific mentions of checklist items

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can language models evaluate research reports' alignment with reporting guidelines]]: The claim summarizes how well baseline models detect whether reports include checklist items
- [[sysrev/dgraph/questions/QUE - How accurately can language models identify reporting checklist items at different levels of detail|QUE Q-Q4 - How accurately can language models identify reporting checklist items at different levels of detail]]: The claim summarizes benchmark performance across levels of detail

### Caveats

> [!info] Caveats that apply to the evidence under this claim

#### Corpus coverage

- [[sysrev/dgraph/caveats/CVT - Source coverage|CVT V-V1 - PubMed Central trial publications may not represent all randomized trial publications.]]

- [[sysrev/dgraph/caveats/CVT - Trial design|CVT V-V4 - The corpus covers parallel-group intervention effectiveness trials, not trial designs that need reporting guideline extensions.]]

#### Annotation scope and process

- [[sysrev/dgraph/caveats/CVT - Presence, not adherence|CVT V-V3 - The corpus marks text related to reporting checklist items but does not judge whether reports follow the recommendations.]]

- [[sysrev/dgraph/caveats/CVT - Single annotation after reconciliation|CVT V-V7 - After the initial double annotation, only one expert labeled each remaining protocol and results pair.]]

- [[sysrev/dgraph/caveats/CVT - Selected checklist items|CVT V-V8 - The annotations omitted some broad, subjective, or rarely reported guideline items.]]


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

#### Model evaluation limits

- [[sysrev/dgraph/caveats/CVT - Rare checklist items|CVT V-V2 - Rarely reported checklist items had few examples in the corpus, which can limit model performance on those labels.]]

- [[sysrev/dgraph/caveats/CVT - No external validation|CVT V-V5 - The authors tested the models only on their own curated test set, without external validation.]]

- [[sysrev/dgraph/caveats/CVT - Discontinuous terms|CVT V-V6 - The term extraction benchmark excluded annotations whose words did not form a continuous span.]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `TruthValue` | 0.5 |
| `aliases` | CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can language models evaluate research reports' alignment with reporting guidelines/QUE Q-Q2 - How accurately can language models evaluate research reports' alignment with reporting guidelines]]; [[sysrev/dgraph/questions/QUE - How accurately can language models identify reporting checklist items at different levels of detail/QUE Q-Q4 - How accurately can language models identify reporting checklist items at different levels of detail]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4f-0ed8-7994-ae81-1d5414265f76 |
| `draftID` | C-C2 |
| `title` | Baseline language models identify trial reporting checklist items reasonably well, but still make errors. |
| `summary` | The benchmark models detected many checklist items but missed some rare items and confused similar labels. |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025/Jiang et al. 2025]] |
| `citekey` | jiangSPIRITCONSORTTMCorpusAssessing2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/clm; paper/jiangSPIRITCONSORTTMCorpusAssessing2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/addressed |
| `page` | 13 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 76pct |

</details>
