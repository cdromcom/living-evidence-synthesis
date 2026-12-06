---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Both models tended to judge risk of bias for whole trials rather than for individual outcomes as the revised checklist required."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - All raters matched on some checklist items|EVD E-F1 · All raters matched on some checklist items]]"
  - "[[sysrev/dgraph/evidence/EVD - Trial design drew the least agreement|EVD E-F2 · Trial design drew the least agreement]]"
  - "[[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]]"
  - "[[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]]"
  - "[[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer|EVD E-F10 · Models more often gave the opposite answer]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5a-8146-7f6a-b862-aff41952eabb
draftID: V-V1
title: "Whole-trial ratings can miss outcome differences"
summary: "Whole-trial ratings can miss outcome differences. The models often rated the trial as a whole instead of judging bias separately for each outcome."
source: "[[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]"
citekey: lettnerNewPeerReviewer2026
run_id: 2026-12-06_o5b-h2a
tags:
  - "dg/cvt"
  - "paper/lettnerNewPeerReviewer2026"
  - "appraisal/construct-validity/high-risk"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/unresolved"
  - "tripod-llm/compliance/high"
page: "1450"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M2-H8
tripod_llm_pct: 75pct
---

## Source

[[sysrev/dgraph/source/lettnerNewPeerReviewer2026|Lettner et al. 2026]]

### Caveat

Both models tended to judge risk of bias for whole trials rather than for individual outcomes as the revised checklist required.

### Supporting Quote

> [!info] Quotes
>
> "Instead, they tended to default to a more general, study-level interpretation, failing to capture the level of nuance required by the revised tool."<span class="cite" data-cite="Lettner et al., 2026, p. 1450, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1450
> **Caption:** The quote from Lettner et al., 2026, p. 1450, Discussion, highlighted on the page.
>
> ![[lettnerNewPeerReviewer2026-cvt-V-V1-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - All raters matched on some checklist items|EVD E-F1 · All raters matched on some checklist items]]: Strong performance on some criteria does not establish correct outcome-level appraisal
- [[sysrev/dgraph/evidence/EVD - Trial design drew the least agreement|EVD E-F2 · Trial design drew the least agreement]]: Whole-trial judgments can miss distinctions that interpretive criteria require
- [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items|EVD E-F3 · ChatGPT differed from the expert on key items]]: The deviation rate reflects ratings that did not consistently follow the outcome-level framework
- [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement|EVD E-F4 · DeepSeek showed a similar pattern of disagreement]]: The deviation rate reflects ratings that did not consistently follow the outcome-level framework
- [[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer|EVD E-F10 · Models more often gave the opposite answer]]: Some reversals may reflect models and the expert judging risk at different levels


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:13 | `pirdot-v1.md` (not in a git repository) | `responses/da81a734aff4.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/204cedb732a3.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/9bc11188070a.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0cb34fda521.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:15 | `draft-nodes-v6.md` (not in a git repository) | `responses/eed3c4d5daaa.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2513396f603.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:24 | `evd-fix-v1.md` (not in a git repository) | `responses/280d8bf45b04.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:26 | `que-tier-v2.md` (not in a git repository) | `responses/ede71ce3e682.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:27 | `link-reasons-v1.md` (not in a git repository) | `responses/68d894534eda.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/d3b475b7b470.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/85434c7feb8e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/62a007971e63.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-06_o5b-h2a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - Both models tended to judge risk of bias for whole trials rather than for individual outcomes as the revised checklist required. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - All raters matched on some checklist items/EVD E-F1 · All raters matched on some checklist items]]; [[sysrev/dgraph/evidence/EVD - Trial design drew the least agreement/EVD E-F2 · Trial design drew the least agreement]]; [[sysrev/dgraph/evidence/EVD - ChatGPT differed from the expert on key items/EVD E-F3 · ChatGPT differed from the expert on key items]]; [[sysrev/dgraph/evidence/EVD - DeepSeek showed a similar pattern of disagreement/EVD E-F4 · DeepSeek showed a similar pattern of disagreement]]; [[sysrev/dgraph/evidence/EVD - Models more often gave the opposite answer/EVD E-F10 · Models more often gave the opposite answer]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5a-8146-7f6a-b862-aff41952eabb |
| `draftID` | V-V1 |
| `title` | Whole-trial ratings can miss outcome differences |
| `summary` | Whole-trial ratings can miss outcome differences. The models often rated the trial as a whole instead of judging bias separately for each outcome. |
| `source` | [[sysrev/dgraph/source/lettnerNewPeerReviewer2026/Lettner et al. 2026]] |
| `citekey` | lettnerNewPeerReviewer2026 |
| `run_id` | 2026-12-06_o5b-h2a |
| `tags` | dg/cvt; paper/lettnerNewPeerReviewer2026; appraisal/construct-validity/high-risk; appraisal/internal-validity/high-risk; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 1450 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M2-H8 |
| `tripod_llm_pct` | 75pct |

</details>
