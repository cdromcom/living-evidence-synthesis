---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric|EVD E-F1 · Overall scores depended on the metric]]"
  - "[[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization|EVD E-F3 · Models came close on exposure randomization]]"
  - "[[sysrev/dgraph/evidence/EVD - Reasoning models did better on timing|EVD E-F4 · Reasoning models did better on timing]]"
  - "[[sysrev/dgraph/evidence/EVD - Baseline adjustment was easier to identify|EVD E-F5 · Baseline adjustment was easier to identify]]"
  - "[[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables|EVD E-F7 · Models overcalled adjustment for post-exposure variables]]"
  - "[[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests|EVD E-F8 · High accuracy hid missed linearity tests]]"
  - "[[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer|EVD E-F9 · Interaction checks favored the top reviewer]]"
  - "[[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult|EVD E-F11 · Assumption and sensitivity checks remained difficult]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d62-847d-7b85-9dd6-dbb57f3be294
draftID: V-V2
title: "Binary labels are not full appraisals"
summary: "Binary labels are not full appraisals. A matching label does not show whether a model can justify its decision, handle ambiguity, or write a useful critique."
source: "[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]"
citekey: zhangLargeLanguageModels2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/cvt"
  - "paper/zhangLargeLanguageModels2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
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
  - "top/repository-check/not-addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "-18"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 57pct
---

## Source

[[sysrev/dgraph/source/zhangLargeLanguageModels2026|Zhang et al. Not reported]]

### Caveat

The benchmark scored yes-or-no labels and did not test open-ended methods appraisals.

### Supporting Quote

> [!info] Quotes
>
> "Second, our evaluation relied on binary labels, whereas more nuanced, open-ended assessments could enhance the applicability of our findings to broader methodological synthesis." (Zhang et al. Not reported, p. -18, Discussion)

> [!grounding]- Grounding screenshot: quote, p. -18
> **Caption:** The quote from Zhang et al. Not reported, p. -18, Discussion, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric|EVD E-F1 · Overall scores depended on the metric]]: The overall scores measure label agreement, not the quality of a written appraisal
- [[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization|EVD E-F3 · Models came close on exposure randomization]]: A correct label does not show that the model can explain the relevant methods detail
- [[sysrev/dgraph/evidence/EVD - Reasoning models did better on timing|EVD E-F4 · Reasoning models did better on timing]]: Identifying causal mediation does not test whether the model can justify its assessment
- [[sysrev/dgraph/evidence/EVD - Baseline adjustment was easier to identify|EVD E-F5 · Baseline adjustment was easier to identify]]: The score does not capture nuance beyond the yes-or-no judgment
- [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables|EVD E-F7 · Models overcalled adjustment for post-exposure variables]]: The evaluation measures binary decisions rather than the quality of the model’s reasoning
- [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests|EVD E-F8 · High accuracy hid missed linearity tests]]: A binary label does not capture partial or qualified judgments about the criterion
- [[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer|EVD E-F9 · Interaction checks favored the top reviewer]]: The model was not scored on how well it explained the harder judgments
- [[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult|EVD E-F11 · Assumption and sensitivity checks remained difficult]]: The error analysis concerns incorrect labels rather than errors in written critiques


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/808d909f1712.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/826cd9d84914.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/5050d076e321.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/00201cbc685c.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/8d8bd64a4e58.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/f0990fc243d1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/b19d53222d65.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/4b1ceb619209.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f59cac057ec7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/2f1054e1da10.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/0b6bdb4b65cb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/31b84b322a06.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - The benchmark scored yes-or-no labels and did not test open-ended methods appraisals. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric/EVD E-F1 · Overall scores depended on the metric]]; [[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization/EVD E-F3 · Models came close on exposure randomization]]; [[sysrev/dgraph/evidence/EVD - Reasoning models did better on timing/EVD E-F4 · Reasoning models did better on timing]]; [[sysrev/dgraph/evidence/EVD - Baseline adjustment was easier to identify/EVD E-F5 · Baseline adjustment was easier to identify]]; [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables/EVD E-F7 · Models overcalled adjustment for post-exposure variables]]; [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests/EVD E-F8 · High accuracy hid missed linearity tests]]; [[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer/EVD E-F9 · Interaction checks favored the top reviewer]]; [[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult/EVD E-F11 · Assumption and sensitivity checks remained difficult]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-847d-7b85-9dd6-dbb57f3be294 |
| `draftID` | V-V2 |
| `title` | Binary labels are not full appraisals |
| `summary` | Binary labels are not full appraisals. A matching label does not show whether a model can justify its decision, handle ambiguity, or write a useful critique. |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/cvt; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | -18 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |

</details>
