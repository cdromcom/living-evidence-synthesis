---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - PubMedBERT checked sentences from PubMed Central trial results reports for CONSORT items against expert labels and scored above the prior CONSORT-TM benchmark (F1 score: 0.748 vs. 0.71)."
evd_tier: primary
evd_tier_reason: "Directly evaluates sentence-level NLP classification accuracy on trial results publications for CONSORT items and compares with prior work."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors|CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]"
  - "[[sysrev/dgraph/claims/CLM - Language models still need improvement in finding the sentences that report trial checklist items|CLM C-C3b - Language models still need improvement in finding the sentences that report trial checklist items.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4f-07c8-7e6d-adb0-cbf25717ce44
draftID: E-F3
title: "Results sentences scored above the prior benchmark"
summary: "Results sentences scored above the prior benchmark. Against expert CONSORT sentence labels, PubMedBERT reached micro F1 of 0.748 and macro F1 of 0.701 (Table 3, p. 10). The authors reported higher scores than prior work, which reported micro F1 of 0.71 and macro F1 of 0.67 (NLP models and evaluation, p. 10)."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]"
citekey: jiangSPIRITCONSORTTMCorpusAssessing2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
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
page: "10"
check_detail_check: "minor (supported, supported, supported, partly; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 76pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]

## Evidence

PubMedBERT checked sentences from PubMed Central trial results reports for CONSORT items against expert labels and scored above the prior CONSORT-TM benchmark (F1 score: 0.748 vs. 0.71).

> "Sentence-level performance on the CONSORT checklist is higher than performance reported in prior work34; micro-F1 (0.748 vs. 0.71) and macro-F1 (0.701 vs. 0.67)."<span class="cite" data-cite="Jiang et al., 2025, p. 10, Technical Validation">1</span>

> [!grounding]- Grounding screenshot: quote, p. 10
> **Caption:** The quote from Jiang et al., 2025, p. 10, Technical Validation, highlighted on the page.
>
> ![[jiangSPIRITCONSORTTMCorpusAssessing2025-evd-E-F3-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence of CONSORT reporting checklist items in results publication sentences..
>
> **Outcome measured:** accuracy: Micro-averaged precision = 0.767 proportion (PDF page 10); accuracy: Micro-averaged recall = 0.729 proportion (PDF page 10); accuracy: Micro-averaged F1 = 0.748 proportion (PDF page 10); accuracy: Macro-averaged precision = 0.743 proportion (PDF page 10); accuracy: Macro-averaged recall = 0.683 proportion (PDF page 10); accuracy: Macro-averaged F1 = 0.701 proportion (PDF page 10).
>
> **Index test (AI system):** PubMedBERT multi-label sentence classifier with 3-sentence context window and prepended section headers..

### How?

> **Reference test:** Expert-annotated sentence-level CONSORT labels and prior CONSORT-TM model benchmark (Jiang et al., 2024)..

### When?

> **Timeframe:** Protocols Jan 2011-Aug 2022 (searched Aug-Sep 2022); PubMedBERT (2021); prior benchmark (2024); preprint Jan 15, 2025..

### Who?

> **Population:** 20 test-set parallel-group RCT results publications from PubMed Central, 2011-2022..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Micro precision (Sentence-level, CONSORT-only) | 0.767 | proportion | 10 |
| Micro precision 95% CI | 0.758-0.774 | proportion | 10 |
| Micro recall (Sentence-level, CONSORT-only) | 0.729 | proportion | 10 |
| Micro recall 95% CI | 0.720-0.740 | proportion | 10 |
| Micro F1 (Sentence-level, CONSORT-only) | 0.748 | proportion | 10 |
| Micro F1 95% CI | 0.744-0.751 | proportion | 10 |
| Macro precision (Sentence-level, CONSORT-only) | 0.743 | proportion | 10 |
| Macro precision 95% CI | 0.721-0.762 | proportion | 10 |
| Macro recall (Sentence-level, CONSORT-only) | 0.683 | proportion | 10 |
| Macro recall 95% CI | 0.672-0.693 | proportion | 10 |
| Macro F1 (Sentence-level, CONSORT-only) | 0.701 | proportion | 10 |
| Macro F1 95% CI | 0.692-0.708 | proportion | 10 |
| Prior work CONSORT sentence-level micro-F1 | 0.71 | proportion | 10 |
| Prior work CONSORT sentence-level macro-F1 | 0.67 | proportion | 10 |
| Confidence interval level | 95 | % | 10 |

## Caveats

> [!info] Caveats applying to this evidence

#### Corpus coverage

- [[sysrev/dgraph/caveats/CVT - Source coverage|CVT V-V1 - PubMed Central trial publications may not represent all randomized trial publications.]]: The sentence benchmark may not generalize to trial publications outside PubMed Central

- [[sysrev/dgraph/caveats/CVT - Trial design|CVT V-V4 - The corpus covers parallel-group intervention effectiveness trials, not trial designs that need reporting guideline extensions.]]: The sentence benchmark does not establish performance on trial designs that need guideline extensions

#### Model performance and validation

- [[sysrev/dgraph/caveats/CVT - Rare checklist items|CVT V-V2 - Rarely reported checklist items had few examples in the corpus, which can limit model performance on those labels.]]: The sentence-level score may hide weak performance on labels with few examples

- [[sysrev/dgraph/caveats/CVT - No external validation|CVT V-V5 - The authors tested the models only on their own curated test set, without external validation.]]: The sentence-level result has not been checked on an external test set

#### Annotation scope and process

- [[sysrev/dgraph/caveats/CVT - Presence, not adherence|CVT V-V3 - The corpus marks text related to reporting checklist items but does not judge whether reports follow the recommendations.]]: Finding a relevant sentence does not show that it reports the item adequately

- [[sysrev/dgraph/caveats/CVT - Single annotation after reconciliation|CVT V-V7 - After the initial double annotation, only one expert labeled each remaining protocol and results pair.]]: Some reference sentence labels came from a single expert without a duplicate check

- [[sysrev/dgraph/caveats/CVT - Selected checklist items|CVT V-V8 - The annotations omitted some broad, subjective, or rarely reported guideline items.]]: The sentence benchmark covers selected checklist items rather than the full guidelines

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors|CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]: The sentence recognition result contributes to the overall assessment of checklist item detection
- [[sysrev/dgraph/claims/CLM - Language models still need improvement in finding the sentences that report trial checklist items|CLM C-C3b - Language models still need improvement in finding the sentences that report trial checklist items.]]: The sentence-level result shows how well the model locates checklist items against expert labels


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
| `aliases` | EVD - PubMedBERT checked sentences from PubMed Central trial results reports for CONSORT items against expert labels and scored above the prior CONSORT-TM benchmark (F1 score: 0.748 vs. 0.71). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates sentence-level NLP classification accuracy on trial results publications for CONSORT items and compares with prior work. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Baseline language models identify trial reporting checklist items reasonably well, but still make errors/CLM C-C2 - Baseline language models identify trial reporting checklist items reasonably well, but still make errors.]]; [[sysrev/dgraph/claims/CLM - Language models still need improvement in finding the sentences that report trial checklist items/CLM C-C3b - Language models still need improvement in finding the sentences that report trial checklist items.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4f-07c8-7e6d-adb0-cbf25717ce44 |
| `draftID` | E-F3 |
| `title` | Results sentences scored above the prior benchmark |
| `summary` | Results sentences scored above the prior benchmark. Against expert CONSORT sentence labels, PubMedBERT reached micro F1 of 0.748 and macro F1 of 0.701 (Table 3, p. 10). The authors reported higher scores than prior work, which reported micro F1 of 0.71 and macro F1 of 0.67 (NLP models and evaluation, p. 10). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025/Jiang et al. 2025]] |
| `citekey` | jiangSPIRITCONSORTTMCorpusAssessing2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTTMCorpusAssessing2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/addressed; task/reporting-guideline-adherence-and-misreporting |
| `page` | 10 |
| `check_detail_check` | minor (supported, supported, supported, partly; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
