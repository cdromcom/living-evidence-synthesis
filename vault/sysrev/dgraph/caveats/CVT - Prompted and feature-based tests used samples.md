---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - API limits restricted ChatGPT prompting and its feature-based detector to 100 sampled research reports per test set."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]"
  - "[[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d39-4729-7024-a44c-431d22c7a04b
draftID: V-V3
title: "Prompted and feature-based tests used samples"
summary: "Prompted and feature-based tests used samples. API limits restricted both direct ChatGPT and LLMFE results to 100 sampled reports per test set (Table 3, p. 12)."
source: "[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]"
citekey: abdallaBenchmarkDatasetDistinguish2023
run_id: 2026-12-05_o1b-m3
tags:
  - "dg/cvt"
  - "paper/abdallaBenchmarkDatasetDistinguish2023"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/not-addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "10"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M6-H3
tripod_llm_pct: 74pct
---

## Source

[[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023|Abdalla et al. 2023]]

### Caveat

API limits restricted ChatGPT prompting and its feature-based detector to 100 sampled research reports per test set.

### Supporting Quote

> [!info] Quotes
>
> "Due to API limitations, we classify only 100 randomly sampled papers from each test set using each of the four prompting styles."<span class="cite" data-cite="Abdalla et al., 2023, p. 10, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 10
> **Caption:** The quote from Abdalla et al., 2023, p. 10, Results, highlighted on the page.
>
> ![[abdallaBenchmarkDatasetDistinguish2023-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement|EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]: Direct ChatGPT prompting was evaluated on samples rather than the full test sets
- [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting|EVD E-F16 · Feature extraction improved on direct prompting]]: The feature-based detector's accuracies are sample estimates rather than full test-set scores


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:03 | `pirdot-v1.md` (not in a git repository) | `responses/55b3d6b3af52.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:15 | `recheck-v3.md` (not in a git repository) | `responses/a941c24de7d4.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:17 | `adjudicate-v2.md` (not in a git repository) | `responses/5becfe1cbe1e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:04 | `draft-nodes-v6.md` (not in a git repository) | `responses/9b5530351899.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:04 | `draft-nodes-v6.md` (not in a git repository) | `responses/e7f6a1ce341f.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:09 | `draft-nodes-v6.md` (not in a git repository) | `responses/081ffec80a83.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:10 | `que-tier-v2.md` (not in a git repository) | `responses/6a7d265d1fe1.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:13 | `link-reasons-v1.md` (not in a git repository) | `responses/70c5232110c5.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:50 | `link-stance-v2.md` (not in a git repository) | `responses/221986f170c6.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/a823b09abbb6.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/396fbde57676.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o1b-m3 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - API limits restricted ChatGPT prompting and its feature-based detector to 100 sampled research reports per test set. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Direct ChatGPT prompting rarely spotted machine involvement/EVD E-F15 · Direct ChatGPT prompting rarely spotted machine involvement]]; [[sysrev/dgraph/evidence/EVD - Feature extraction improved on direct prompting/EVD E-F16 · Feature extraction improved on direct prompting]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d39-4729-7024-a44c-431d22c7a04b |
| `draftID` | V-V3 |
| `title` | Prompted and feature-based tests used samples |
| `summary` | Prompted and feature-based tests used samples. API limits restricted both direct ChatGPT and LLMFE results to 100 sampled reports per test set (Table 3, p. 12). |
| `source` | [[sysrev/dgraph/source/abdallaBenchmarkDatasetDistinguish2023/Abdalla et al. 2023]] |
| `citekey` | abdallaBenchmarkDatasetDistinguish2023 |
| `run_id` | 2026-12-05_o1b-m3 |
| `tags` | dg/cvt; paper/abdallaBenchmarkDatasetDistinguish2023; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/not-addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 10 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M6-H3 |
| `tripod_llm_pct` | 74pct |

</details>
