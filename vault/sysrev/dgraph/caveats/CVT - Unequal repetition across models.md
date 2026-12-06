---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - GPT-5 results came from single runs rather than averages across repeated runs like the other models."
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
nodeID: 01a24d62-9037-7926-88e3-5c923ededd78
draftID: V-V5
title: "Unequal repetition across models"
summary: "Unequal repetition across models. A single run does not show whether a model’s scores or prompt gains would recur."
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
page: "-22"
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

GPT-5 results came from single runs rather than averages across repeated runs like the other models.

### Supporting Quote

> [!info] Quotes
>
> "Results for GPT-4o, GPT-4o-mini, and GPT-o3 are all averaged over 5 runs; GPT-5 used single runs due to preview access limitations." (Zhang et al. Not reported, p. -22, Methods)

> [!grounding]- Grounding screenshot: quote, p. -22
> **Caption:** The quote from Zhang et al. Not reported, p. -22, Methods, highlighted on the page.
>
> ![[zhangLargeLanguageModels2026-cvt-V-V5-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric|EVD E-F1 · Overall scores depended on the metric]]: The models’ overall scores were not based on the same amount of repetition
- [[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization|EVD E-F3 · Models came close on exposure randomization]]: The GPT-5 result does not show whether its performance repeats across runs
- [[sysrev/dgraph/evidence/EVD - Reasoning models did better on timing|EVD E-F4 · Reasoning models did better on timing]]: The GPT-5 result on causal mediation lacks a repeated-run check
- [[sysrev/dgraph/evidence/EVD - Baseline adjustment was easier to identify|EVD E-F5 · Baseline adjustment was easier to identify]]: The criterion-level comparison gives less information about GPT-5’s run-to-run stability
- [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables|EVD E-F7 · Models overcalled adjustment for post-exposure variables]]: The GPT-5 estimate for this criterion was not averaged over repeated runs
- [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests|EVD E-F8 · High accuracy hid missed linearity tests]]: The evaluation cannot show whether GPT-5’s performance on this criterion repeats
- [[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer|EVD E-F9 · Interaction checks favored the top reviewer]]: The observed GPT-5 errors may not recur at the same rate on another run
- [[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult|EVD E-F11 · Assumption and sensitivity checks remained difficult]]: GPT-5’s observed errors cannot be separated from run-to-run variation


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
| `aliases` | CVT - GPT-5 results came from single runs rather than averages across repeated runs like the other models. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Overall scores depended on the metric/EVD E-F1 · Overall scores depended on the metric]]; [[sysrev/dgraph/evidence/EVD - Models came close on exposure randomization/EVD E-F3 · Models came close on exposure randomization]]; [[sysrev/dgraph/evidence/EVD - Reasoning models did better on timing/EVD E-F4 · Reasoning models did better on timing]]; [[sysrev/dgraph/evidence/EVD - Baseline adjustment was easier to identify/EVD E-F5 · Baseline adjustment was easier to identify]]; [[sysrev/dgraph/evidence/EVD - Models overcalled adjustment for post-exposure variables/EVD E-F7 · Models overcalled adjustment for post-exposure variables]]; [[sysrev/dgraph/evidence/EVD - High accuracy hid missed linearity tests/EVD E-F8 · High accuracy hid missed linearity tests]]; [[sysrev/dgraph/evidence/EVD - Interaction checks favored the top reviewer/EVD E-F9 · Interaction checks favored the top reviewer]]; [[sysrev/dgraph/evidence/EVD - Assumption and sensitivity checks remained difficult/EVD E-F11 · Assumption and sensitivity checks remained difficult]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d62-9037-7926-88e3-5c923ededd78 |
| `draftID` | V-V5 |
| `title` | Unequal repetition across models |
| `summary` | Unequal repetition across models. A single run does not show whether a model’s scores or prompt gains would recur. |
| `source` | [[sysrev/dgraph/source/zhangLargeLanguageModels2026/Zhang et al. Not reported]] |
| `citekey` | zhangLargeLanguageModels2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/cvt; paper/zhangLargeLanguageModels2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | -22 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 57pct |

</details>
