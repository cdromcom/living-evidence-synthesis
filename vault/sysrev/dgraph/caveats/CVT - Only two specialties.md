---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Primary Checklists improved agreement with human ratings|EVD E-F1 · Primary: Checklists improved agreement with human ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary No checklist format clearly outperformed another|EVD E-F2 · Primary: No checklist format clearly outperformed another]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Models differed in what they detected|EVD E-F3 · Primary: Models differed in what they detected]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Follow-up tests confirmed a model trade-off|EVD E-F4 · Primary: Follow-up tests confirmed a model trade-off]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Model differences persisted in rehabilitation reviews|EVD E-F5 · Primary: Model differences persisted in rehabilitation reviews]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Abstract judgments matched human ratings less often|EVD E-F6 · Primary: Abstract judgments matched human ratings less often]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary The model missed reported protocol amendments|EVD E-F7 · Primary: The model missed reported protocol amendments]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary The model credited unreported methods|EVD E-F8 · Primary: The model credited unreported methods]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d53-1f9c-7a6b-a715-4d2b54e26494
draftID: V-V1
title: "Only two specialties"
summary: "Only two specialties. Results from emergency medicine and rehabilitation do not establish performance in other fields."
source: "[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]"
citekey: kataokaLargeLanguageModels2025
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/cvt"
  - "paper/kataokaLargeLanguageModels2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/3"
  - "tripod-llm/compliance/high"
page: "19"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M6-H0
tripod_llm_pct: 80pct
---

## Source

[[sysrev/dgraph/source/kataokaLargeLanguageModels2025|Kataoka et al. 2025]]

### Caveat

The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties.

### Supporting Quote

> [!info] Quotes
>
> "First, our domain scope is limited to emergency medicine and rehabilitation, which may affect generalizability to other medical specialties."<span class="cite" data-cite="Kataoka et al., 2025, p. 19, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 19
> **Caption:** The quote from Kataoka et al., 2025, p. 19, Discussion, highlighted on the page.
>
> ![[kataokaLargeLanguageModels2025-cvt-V-V1-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Primary Checklists improved agreement with human ratings|EVD E-F1 · Primary: Checklists improved agreement with human ratings]]: The effect of supplying a checklist may differ in other specialties
- [[sysrev/dgraph/evidence/EVD - Primary No checklist format clearly outperformed another|EVD E-F2 · Primary: No checklist format clearly outperformed another]]: Checklist format results may differ in other specialties
- [[sysrev/dgraph/evidence/EVD - Primary Models differed in what they detected|EVD E-F3 · Primary: Models differed in what they detected]]: The development model rankings may not transfer to other specialties
- [[sysrev/dgraph/evidence/EVD - Primary Follow-up tests confirmed a model trade-off|EVD E-F4 · Primary: Follow-up tests confirmed a model trade-off]]: Model trade-offs may differ in other specialties
- [[sysrev/dgraph/evidence/EVD - Primary Model differences persisted in rehabilitation reviews|EVD E-F5 · Primary: Model differences persisted in rehabilitation reviews]]: Validation in rehabilitation does not establish performance in other specialties
- [[sysrev/dgraph/evidence/EVD - Primary Abstract judgments matched human ratings less often|EVD E-F6 · Primary: Abstract judgments matched human ratings less often]]: The broader sample still does not establish performance in other specialties
- [[sysrev/dgraph/evidence/EVD - Primary The model missed reported protocol amendments|EVD E-F7 · Primary: The model missed reported protocol amendments]]: The items most often missed may differ in other specialties
- [[sysrev/dgraph/evidence/EVD - Primary The model credited unreported methods|EVD E-F8 · Primary: The model credited unreported methods]]: Other specialties may show different patterns of unwarranted credit


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/122632007b50.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/e1c2d365ae40.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/bac6703cffa2.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/cdb88ab767ee.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/2ee08eb6e813.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/84f920ffb856.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/5e866da654ce.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/1aa9c51e794f.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/497fe5f9dd97.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/6b06ae0374b8.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:09 | `caption-verify-v1.md` (not in a git repository) | `responses/29b636750b00.txt` |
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
| `aliases` | CVT - The benchmark covered only emergency medicine and rehabilitation systematic reviews, so results may not generalize to other specialties. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Primary Checklists improved agreement with human ratings/EVD E-F1 · Primary: Checklists improved agreement with human ratings]]; [[sysrev/dgraph/evidence/EVD - Primary No checklist format clearly outperformed another/EVD E-F2 · Primary: No checklist format clearly outperformed another]]; [[sysrev/dgraph/evidence/EVD - Primary Models differed in what they detected/EVD E-F3 · Primary: Models differed in what they detected]]; [[sysrev/dgraph/evidence/EVD - Primary Follow-up tests confirmed a model trade-off/EVD E-F4 · Primary: Follow-up tests confirmed a model trade-off]]; [[sysrev/dgraph/evidence/EVD - Primary Model differences persisted in rehabilitation reviews/EVD E-F5 · Primary: Model differences persisted in rehabilitation reviews]]; [[sysrev/dgraph/evidence/EVD - Primary Abstract judgments matched human ratings less often/EVD E-F6 · Primary: Abstract judgments matched human ratings less often]]; [[sysrev/dgraph/evidence/EVD - Primary The model missed reported protocol amendments/EVD E-F7 · Primary: The model missed reported protocol amendments]]; [[sysrev/dgraph/evidence/EVD - Primary The model credited unreported methods/EVD E-F8 · Primary: The model credited unreported methods]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d53-1f9c-7a6b-a715-4d2b54e26494 |
| `draftID` | V-V1 |
| `title` | Only two specialties |
| `summary` | Only two specialties. Results from emergency medicine and rehabilitation do not establish performance in other fields. |
| `source` | [[sysrev/dgraph/source/kataokaLargeLanguageModels2025/Kataoka et al. 2025]] |
| `citekey` | kataokaLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/cvt; paper/kataokaLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 19 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M6-H0 |
| `tripod_llm_pct` | 80pct |

</details>
