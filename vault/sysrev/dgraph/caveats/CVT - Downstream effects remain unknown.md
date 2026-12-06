---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The study did not test whether rating disagreements would change systematic review conclusions or judgments about the certainty of evidence."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias|EVD E-F1 · Optimized prompt: slight agreement on overall bias]]"
  - "[[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias|EVD E-F2 · Minimal prompt: slight agreement on overall bias]]"
  - "[[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias|EVD E-F3 · Maximal prompt: slight agreement on overall bias]]"
  - "[[sysrev/dgraph/evidence/EVD - Optimized prompt pulled ratings toward the middle|EVD E-F19 · Optimized prompt pulled ratings toward the middle]]"
  - "[[sysrev/dgraph/evidence/EVD - Minimal prompt also favored the middle|EVD E-F20 · Minimal prompt also favored the middle]]"
  - "[[sysrev/dgraph/evidence/EVD - Maximal prompt showed the same rating shift|EVD E-F21 · Maximal prompt showed the same rating shift]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5e-4ea4-7f43-ad32-b8fbbdd64cd0
draftID: V-V3
title: "Downstream effects remain unknown"
summary: "Downstream effects remain unknown. The study did not test whether different ratings would change review conclusions or certainty judgments."
source: "[[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]"
citekey: pitreChatGPTAssessingRisk2023
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/cvt"
  - "paper/pitreChatGPTAssessingRisk2023"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/low-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "11"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 75pct
---

## Source

[[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023|Pitre et al. 2023]]

### Caveat

The study did not test whether rating disagreements would change systematic review conclusions or judgments about the certainty of evidence.

### Supporting Quote

> [!info] Quotes
>
> "Finally, while we evaluated the degree of agreement between risk of bias judgments reported in systematic reviews and those made by ChatGPT, we did not consider the impact of these discrepancies."<span class="cite" data-cite="Pitre et al., 2023, p. 11, Discussion">1</span>

### Applies To

- [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias|EVD E-F1 · Optimized prompt: slight agreement on overall bias]]: Overall agreement does not show whether the disagreements would change review conclusions
- [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias|EVD E-F2 · Minimal prompt: slight agreement on overall bias]]: Overall agreement does not show whether the disagreements would change review conclusions
- [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias|EVD E-F3 · Maximal prompt: slight agreement on overall bias]]: Overall agreement does not show whether the disagreements would change review conclusions
- [[sysrev/dgraph/evidence/EVD - Optimized prompt pulled ratings toward the middle|EVD E-F19 · Optimized prompt pulled ratings toward the middle]]: The rating shifts show how judgments differed but not whether those differences would change a review
- [[sysrev/dgraph/evidence/EVD - Minimal prompt also favored the middle|EVD E-F20 · Minimal prompt also favored the middle]]: The rating shifts show how judgments differed but not whether those differences would change a review
- [[sysrev/dgraph/evidence/EVD - Maximal prompt showed the same rating shift|EVD E-F21 · Maximal prompt showed the same rating shift]]: The rating shifts show how judgments differed but not whether those differences would change a review


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/77613dafa1ae.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/3833af0de773.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/a0f8eb5c997b.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/4f3820f16c38.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/5f03c935744b.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/9e59e1bbafab.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/c8f7a1ceda87.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/858dc19bce68.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/55838495534f.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/4858373692b9.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/d29ad43f6d4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/6e8ec75a450d.txt` |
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
| `aliases` | CVT - The study did not test whether rating disagreements would change systematic review conclusions or judgments about the certainty of evidence. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Optimized prompt slight agreement on overall bias/EVD E-F1 · Optimized prompt: slight agreement on overall bias]]; [[sysrev/dgraph/evidence/EVD - Minimal prompt slight agreement on overall bias/EVD E-F2 · Minimal prompt: slight agreement on overall bias]]; [[sysrev/dgraph/evidence/EVD - Maximal prompt slight agreement on overall bias/EVD E-F3 · Maximal prompt: slight agreement on overall bias]]; [[sysrev/dgraph/evidence/EVD - Optimized prompt pulled ratings toward the middle/EVD E-F19 · Optimized prompt pulled ratings toward the middle]]; [[sysrev/dgraph/evidence/EVD - Minimal prompt also favored the middle/EVD E-F20 · Minimal prompt also favored the middle]]; [[sysrev/dgraph/evidence/EVD - Maximal prompt showed the same rating shift/EVD E-F21 · Maximal prompt showed the same rating shift]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5e-4ea4-7f43-ad32-b8fbbdd64cd0 |
| `draftID` | V-V3 |
| `title` | Downstream effects remain unknown |
| `summary` | Downstream effects remain unknown. The study did not test whether different ratings would change review conclusions or certainty judgments. |
| `source` | [[sysrev/dgraph/source/pitreChatGPTAssessingRisk2023/Pitre et al. 2023]] |
| `citekey` | pitreChatGPTAssessingRisk2023 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/cvt; paper/pitreChatGPTAssessingRisk2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/low-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 11 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 75pct |

</details>
