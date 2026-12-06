---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Models outscored humans on original major errors|EVD E-F4 · Models outscored humans on original major errors]]"
  - "[[sysrev/dgraph/evidence/EVD - Models also outscored humans on minor errors|EVD E-F5 · Models also outscored humans on minor errors]]"
  - "[[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports|EVD E-F10 · Major-error scores stayed high on recent reports]]"
  - "[[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models|EVD E-F11 · Overall detection varied widely across tested models]]"
  - "[[sysrev/dgraph/evidence/EVD - Leading models consistently caught errors requiring cross-checks|EVD E-F14 · Leading models consistently caught errors requiring cross-checks]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d2b-f5f1-78d0-8119-53754e90cfb9
draftID: V-V3
title: "A narrow benchmark"
summary: "A narrow benchmark. The study tested predefined errors in randomized trial reports, not overall peer-review quality."
source: "[[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]"
citekey: brianLargeLanguageModels2026
run_id: 2026-12-05_o1a-e3
tags:
  - "dg/cvt"
  - "paper/brianLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/3"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "14"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M9-H1
tripod_llm_pct: 77pct
---

## Source

[[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]

### Caveat

The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review.

### Supporting Quote

> [!info] Quotes
>
> "We assessed predefined methodological errors in reports of randomized clinical trials, and the findings may not generalize to other study designs or broader aspects of peer review."<span class="cite" data-cite="Brian et al., 2026, p. 14, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Brian et al., 2026, p. 14, Discussion, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Models outscored humans on original major errors|EVD E-F4 · Models outscored humans on original major errors]]: The original benchmark does not establish detection performance beyond the tested trial errors
- [[sysrev/dgraph/evidence/EVD - Models also outscored humans on minor errors|EVD E-F5 · Models also outscored humans on minor errors]]: The human comparison covers a narrow detection task, not overall peer review quality
- [[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports|EVD E-F10 · Major-error scores stayed high on recent reports]]: The recent subset does not show whether detection carries over to other study designs
- [[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models|EVD E-F11 · Overall detection varied widely across tested models]]: The sensitivity estimates apply to predefined errors in randomized trial reports
- [[sysrev/dgraph/evidence/EVD - Leading models consistently caught errors requiring cross-checks|EVD E-F14 · Leading models consistently caught errors requiring cross-checks]]: The error-type breakdown covers only the predefined categories


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost_cut1 | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 05:00 | `draft-nodes-v6.md` (not in a git repository) | `responses/89aad2a73875.txt` |
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/36434d310602.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:09 | `recheck-v3.md` (not in a git repository) | `responses/4558130b66de.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:11 | `adjudicate-v2.md` (not in a git repository) | `responses/a6d35b3c050d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/f20aed302aa8.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:01 | `draft-nodes-v6.md` (not in a git repository) | `responses/65531ae9f82e.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/b5cc96ef1b0f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/1d3bf15761f8.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/5665d6d0f4d5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:07 | `evd-fix-v1.md` (not in a git repository) | `responses/93e6265632c4.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:08 | `que-tier-v2.md` (not in a git repository) | `responses/9032515e9cfb.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `link-reasons-v1.md` (not in a git repository) | `responses/a9d83bb14b91.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/9f851189992f.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/30f17f329238.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/093e44675bbf.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1a-e3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - The benchmark tested predefined errors in randomized trial reports, not other study designs or other aspects of peer review. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Models outscored humans on original major errors/EVD E-F4 · Models outscored humans on original major errors]]; [[sysrev/dgraph/evidence/EVD - Models also outscored humans on minor errors/EVD E-F5 · Models also outscored humans on minor errors]]; [[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports/EVD E-F10 · Major-error scores stayed high on recent reports]]; [[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models/EVD E-F11 · Overall detection varied widely across tested models]]; [[sysrev/dgraph/evidence/EVD - Leading models consistently caught errors requiring cross-checks/EVD E-F14 · Leading models consistently caught errors requiring cross-checks]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d2b-f5f1-78d0-8119-53754e90cfb9 |
| `draftID` | V-V3 |
| `title` | A narrow benchmark |
| `summary` | A narrow benchmark. The study tested predefined errors in randomized trial reports, not overall peer-review quality. |
| `source` | [[sysrev/dgraph/source/brianLargeLanguageModels2026/Brian et al. 2026]] |
| `citekey` | brianLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o1a-e3 |
| `tags` | dg/cvt; paper/brianLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/addressed; integrity/spin/partial |
| `page` | 14 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M9-H1 |
| `tripod_llm_pct` | 77pct |

</details>
