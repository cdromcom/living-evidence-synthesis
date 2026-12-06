---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The study tested verification only on biomedical material from SciFact and its derived citation dataset."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Primary Zero-shot leads three-way citation verification|EVD E-F1 · Primary: Zero-shot leads three-way citation verification]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Citation examples lower citation verification scores|EVD E-F2 · Primary: Citation examples lower citation verification scores]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Citation examples improve SciFact claim verification|EVD E-F6 · Primary: Citation examples improve SciFact claim verification]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Expert-written examples score slightly higher|EVD E-F7 · Primary: Expert-written examples score slightly higher]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-e52f-7c3a-852e-b2035d913921
draftID: V-V5
title: "One biomedical data source"
summary: "One biomedical data source. SCitance reused manually checked relationships from SciFact, so the results do not establish transfer to other fields or fully automatic dataset construction."
source: "[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]"
citekey: alvarezZeroShotScientificClaim2024
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/cvt"
  - "paper/alvarezZeroShotScientificClaim2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "273"
check_detail_check: "minor (partly; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M5-H4
tripod_llm_pct: 57pct
---

## Source

[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

### Caveat

The study tested verification only on biomedical material from SciFact and its derived citation dataset.

### Supporting Quote

> [!info] Quotes
>
> "Finally, the demonstrated effectiveness of LLMs is limited to one dataset in a single scientific subdomain, and the dataset used was not entirely free from manual curation since it is based on SciFact."<span class="cite" data-cite="Alvarez et al., 2024, p. 273, Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 273
> **Caption:** The quote from Alvarez et al., 2024, p. 273, Limitations, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-cvt-V-V5-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Primary Zero-shot leads three-way citation verification|EVD E-F1 · Primary: Zero-shot leads three-way citation verification]]: The zero-shot citation result does not establish performance outside the tested biomedical domain
- [[sysrev/dgraph/evidence/EVD - Primary Citation examples lower citation verification scores|EVD E-F2 · Primary: Citation examples lower citation verification scores]]: The few-shot citation result does not establish performance outside the tested biomedical domain
- [[sysrev/dgraph/evidence/EVD - Primary Citation examples improve SciFact claim verification|EVD E-F6 · Primary: Citation examples improve SciFact claim verification]]: The result with citation examples does not establish transfer to another field
- [[sysrev/dgraph/evidence/EVD - Primary Expert-written examples score slightly higher|EVD E-F7 · Primary: Expert-written examples score slightly higher]]: The result with claim examples does not establish transfer to another field


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/1c8b37375963.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/82809238afca.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/a2a0bbe1a2e1.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/af907dd66ffb.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/98f91d8f63b8.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/40885b5af212.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/636af01a4e4c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/2f5dbce1313c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d618c2db6155.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/2f705800d799.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/31df69b4c123.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/e25f5c2d778d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/2fa056a43b4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/03d8783b4632.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - The study tested verification only on biomedical material from SciFact and its derived citation dataset. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Primary Zero-shot leads three-way citation verification/EVD E-F1 · Primary: Zero-shot leads three-way citation verification]]; [[sysrev/dgraph/evidence/EVD - Primary Citation examples lower citation verification scores/EVD E-F2 · Primary: Citation examples lower citation verification scores]]; [[sysrev/dgraph/evidence/EVD - Primary Citation examples improve SciFact claim verification/EVD E-F6 · Primary: Citation examples improve SciFact claim verification]]; [[sysrev/dgraph/evidence/EVD - Primary Expert-written examples score slightly higher/EVD E-F7 · Primary: Expert-written examples score slightly higher]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-e52f-7c3a-852e-b2035d913921 |
| `draftID` | V-V5 |
| `title` | One biomedical data source |
| `summary` | One biomedical data source. SCitance reused manually checked relationships from SciFact, so the results do not establish transfer to other fields or fully automatic dataset construction. |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/cvt; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 273 |
| `check_detail_check` | minor (partly; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |

</details>
