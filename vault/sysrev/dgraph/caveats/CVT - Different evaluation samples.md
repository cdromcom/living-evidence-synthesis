---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The study tested GPT-4 in-context learning on only 10 randomly sampled trial reports rather than the full corpus."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 scored lower without demonstration examples|EVD E-F9 · GPT-4 scored lower without demonstration examples]]"
  - "[[sysrev/dgraph/evidence/EVD - One-shot prompting reduced GPT-4 sentence scores|EVD E-F10 · One-shot prompting reduced GPT-4 sentence scores]]"
  - "[[sysrev/dgraph/evidence/EVD - Five-shot prompting reduced GPT-4 scores further|EVD E-F11 · Five-shot prompting reduced GPT-4 scores further]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4d-71c3-753c-abaf-d4bdb7dcafeb
draftID: V-V4
title: "Different evaluation samples"
summary: "Different evaluation samples. The authors tested GPT-4 on a smaller sample rather than using the full-corpus cross-validation applied to the fine-tuned models."
source: "[[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]"
citekey: jiangTextClassificationModels2024
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/cvt"
  - "paper/jiangTextClassificationModels2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "11"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M6-H2
tripod_llm_pct: 64pct
---

## Source

[[sysrev/dgraph/source/jiangTextClassificationModels2024|Jiang et al. 2024]]

### Caveat

The study tested GPT-4 in-context learning on only 10 randomly sampled trial reports rather than the full corpus.

### Supporting Quote

> [!info] Quotes
>
> "To evaluate in-context learning with GPT-4, we randomly sampled 10 articles as the test set, because the model yielded only modest performance in preliminary experiments (see Results) and using OpenAI API for GPT-4 incurs significant cost."<span class="cite" data-cite="Jiang et al., 2024, p. 11, Methods">1</span>

> [!grounding]- Grounding screenshot: quote, p. 11
> **Caption:** The quote from Jiang et al., 2024, p. 11, Methods, highlighted on the page.
>
> ![[jiangTextClassificationModels2024-cvt-V-V4-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - GPT-4 scored lower without demonstration examples|EVD E-F9 · GPT-4 scored lower without demonstration examples]]: The GPT-4 estimate comes from a small sample rather than the full corpus
- [[sysrev/dgraph/evidence/EVD - One-shot prompting reduced GPT-4 sentence scores|EVD E-F10 · One-shot prompting reduced GPT-4 sentence scores]]: The GPT-4 estimate comes from a small sample rather than the full corpus
- [[sysrev/dgraph/evidence/EVD - Five-shot prompting reduced GPT-4 scores further|EVD E-F11 · Five-shot prompting reduced GPT-4 scores further]]: The GPT-4 estimate comes from a small sample rather than the full corpus


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/7cec598cb66c.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/d8f3c25ddef5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/a2c947d60def.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f4040f9ff6e5.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/94bdc48ae3d8.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/c7f2f82c88ee.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/cab2c9fdf9d2.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/d0eea0e2aa22.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2158050ac9a8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f1a5d18031ef.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/6d5a734f5f4f.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/c4d4084fbf99.txt` |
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
| `aliases` | CVT - The study tested GPT-4 in-context learning on only 10 randomly sampled trial reports rather than the full corpus. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - GPT-4 scored lower without demonstration examples/EVD E-F9 · GPT-4 scored lower without demonstration examples]]; [[sysrev/dgraph/evidence/EVD - One-shot prompting reduced GPT-4 sentence scores/EVD E-F10 · One-shot prompting reduced GPT-4 sentence scores]]; [[sysrev/dgraph/evidence/EVD - Five-shot prompting reduced GPT-4 scores further/EVD E-F11 · Five-shot prompting reduced GPT-4 scores further]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4d-71c3-753c-abaf-d4bdb7dcafeb |
| `draftID` | V-V4 |
| `title` | Different evaluation samples |
| `summary` | Different evaluation samples. The authors tested GPT-4 on a smaller sample rather than using the full-corpus cross-validation applied to the fine-tuned models. |
| `source` | [[sysrev/dgraph/source/jiangTextClassificationModels2024/Jiang et al. 2024]] |
| `citekey` | jiangTextClassificationModels2024 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/cvt; paper/jiangTextClassificationModels2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 11 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M6-H2 |
| `tripod_llm_pct` | 64pct |

</details>
