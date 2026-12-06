---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The corpus covers parallel-group intervention effectiveness trials, not trial designs that need reporting guideline extensions."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Sentence classifier performed better on pooled labels|EVD E-F1 · Sentence classifier performed better on pooled labels]]"
  - "[[sysrev/dgraph/evidence/EVD - Protocol sentences showed uneven checklist detection|EVD E-F2 · Protocol sentences showed uneven checklist detection]]"
  - "[[sysrev/dgraph/evidence/EVD - Results sentences scored above the prior benchmark|EVD E-F3 · Results sentences scored above the prior benchmark]]"
  - "[[sysrev/dgraph/evidence/EVD - Whole articles scored higher than individual sentences|EVD E-F4 · Whole articles scored higher than individual sentences]]"
  - "[[sysrev/dgraph/evidence/EVD - Whole protocols showed stronger checklist item detection|EVD E-F5 · Whole protocols showed stronger checklist item detection]]"
  - "[[sysrev/dgraph/evidence/EVD - Whole results reports scored above prior work|EVD E-F6 · Whole results reports scored above prior work]]"
  - "[[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]]"
  - "[[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]]"
  - "[[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]]"
  - "[[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4f-1307-769e-9260-5d59378e348f
draftID: V-V4
title: "Trial design"
summary: "Trial design. The results do not establish performance on trial designs that need guideline extensions."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]"
citekey: jiangSPIRITCONSORTTMCorpusAssessing2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/cvt"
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

## Source

[[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025|Jiang et al. 2025]]

### Caveat

The corpus covers parallel-group intervention effectiveness trials, not trial designs that need reporting guideline extensions.

### Supporting Quote

> [!info] Quotes
>
> "We focused on parallel group trials about intervention effectiveness because those are the trials to which SPIRIT and CONSORT apply directly; future work might consider other types of trials for which SPIRIT and CONSORT extensions are available."<span class="cite" data-cite="Jiang et al., 2025, p. 13, Strengths and Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 13
> **Caption:** The quote from Jiang et al., 2025, p. 13, Strengths and Limitations, highlighted on the page.
>
> ![[jiangSPIRITCONSORTTMCorpusAssessing2025-cvt-V-V4-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Sentence classifier performed better on pooled labels|EVD E-F1 · Sentence classifier performed better on pooled labels]]: The sentence benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Protocol sentences showed uneven checklist detection|EVD E-F2 · Protocol sentences showed uneven checklist detection]]: The sentence benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Results sentences scored above the prior benchmark|EVD E-F3 · Results sentences scored above the prior benchmark]]: The sentence benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Whole articles scored higher than individual sentences|EVD E-F4 · Whole articles scored higher than individual sentences]]: The article benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Whole protocols showed stronger checklist item detection|EVD E-F5 · Whole protocols showed stronger checklist item detection]]: The article benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Whole results reports scored above prior work|EVD E-F6 · Whole results reports scored above prior work]]: The article benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap|EVD E-F7 · Baseline term extraction scored higher with overlap]]: The term benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1|EVD E-F8 · Document structure raised term extraction F1]]: The term benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores|EVD E-F9 · Known positive sentences improved baseline extraction scores]]: The term benchmark does not establish performance on trial designs that need guideline extensions
- [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences|EVD E-F10 · Enhanced extraction improved on known positive sentences]]: The term benchmark does not establish performance on trial designs that need guideline extensions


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
| `aliases` | CVT - The corpus covers parallel-group intervention effectiveness trials, not trial designs that need reporting guideline extensions. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Sentence classifier performed better on pooled labels/EVD E-F1 · Sentence classifier performed better on pooled labels]]; [[sysrev/dgraph/evidence/EVD - Protocol sentences showed uneven checklist detection/EVD E-F2 · Protocol sentences showed uneven checklist detection]]; [[sysrev/dgraph/evidence/EVD - Results sentences scored above the prior benchmark/EVD E-F3 · Results sentences scored above the prior benchmark]]; [[sysrev/dgraph/evidence/EVD - Whole articles scored higher than individual sentences/EVD E-F4 · Whole articles scored higher than individual sentences]]; [[sysrev/dgraph/evidence/EVD - Whole protocols showed stronger checklist item detection/EVD E-F5 · Whole protocols showed stronger checklist item detection]]; [[sysrev/dgraph/evidence/EVD - Whole results reports scored above prior work/EVD E-F6 · Whole results reports scored above prior work]]; [[sysrev/dgraph/evidence/EVD - Baseline term extraction scored higher with overlap/EVD E-F7 · Baseline term extraction scored higher with overlap]]; [[sysrev/dgraph/evidence/EVD - Document structure raised term extraction F1/EVD E-F8 · Document structure raised term extraction F1]]; [[sysrev/dgraph/evidence/EVD - Known positive sentences improved baseline extraction scores/EVD E-F9 · Known positive sentences improved baseline extraction scores]]; [[sysrev/dgraph/evidence/EVD - Enhanced extraction improved on known positive sentences/EVD E-F10 · Enhanced extraction improved on known positive sentences]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4f-1307-769e-9260-5d59378e348f |
| `draftID` | V-V4 |
| `title` | Trial design |
| `summary` | Trial design. The results do not establish performance on trial designs that need guideline extensions. |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTTMCorpusAssessing2025/Jiang et al. 2025]] |
| `citekey` | jiangSPIRITCONSORTTMCorpusAssessing2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/cvt; paper/jiangSPIRITCONSORTTMCorpusAssessing2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/addressed |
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
