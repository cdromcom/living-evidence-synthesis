---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]"
  - "[[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods|EVD E-F2 · Models trailed humans on review methods]]"
  - "[[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism|EVD E-F3 · Models struggled most with trial pragmatism]]"
  - "[[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back|EVD E-F6 · Stricter agreement sent most methods items back]]"
  - "[[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use|EVD E-F7 · Unanimity left few pragmatism ratings to use]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f89-7d8b-9aa6-9949a7074452
draftID: V-V9
title: "The results apply to the tested setup"
summary: "The results apply to the tested setup. Other prompts or models tuned for a specific tool could yield different results."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/cvt"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/prompt-engineering/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/high"
page: "9"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M5-H3
tripod_llm_pct: 76pct
---

## Source

[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

### Caveat

The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models.

### Supporting Quote

> [!info] Quotes
>
> "Overall, these levels of accuracy suggest that individual and combined LLMs with our prompts are not yet good enough to be used alone in these evidence appraisals, and their performance is worse in more complex situations."<span class="cite" data-cite="Woelfle et al., 2024, p. 9, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Woelfle et al., 2024, p. 9, Discussion, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-cvt-V-V9-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]
- [[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods|EVD E-F2 · Models trailed humans on review methods]]
- [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism|EVD E-F3 · Models struggled most with trial pragmatism]]
- [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]
- [[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back|EVD E-F6 · Stricter agreement sent most methods items back]]
- [[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use|EVD E-F7 · Unanimity left few pragmatism ratings to use]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks/EVD E-F1 · Models trailed humans on reporting checks]]; [[sysrev/dgraph/evidence/EVD - Models trailed humans on review methods/EVD E-F2 · Models trailed humans on review methods]]; [[sysrev/dgraph/evidence/EVD - Models struggled most with trial pragmatism/EVD E-F3 · Models struggled most with trial pragmatism]]; [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings/EVD E-F5 · Stricter model agreement improved reporting ratings]]; [[sysrev/dgraph/evidence/EVD - Stricter agreement sent most methods items back/EVD E-F6 · Stricter agreement sent most methods items back]]; [[sysrev/dgraph/evidence/EVD - Unanimity left few pragmatism ratings to use/EVD E-F7 · Unanimity left few pragmatism ratings to use]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a224db-5f89-7d8b-9aa6-9949a7074452 |
| `draftID` | V-V9 |
| `title` | The results apply to the tested setup |
| `summary` | The results apply to the tested setup. Other prompts or models tuned for a specific tool could yield different results. |
| `source` | [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024/Woelfle et al. 2024]] |
| `citekey` | woelfleBenchmarkingHumanAICollaboration2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/cvt; paper/woelfleBenchmarkingHumanAICollaboration2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/prompt-engineering/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/addressed; top/repository-check/addressed |
| `page` | 9 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M5-H3 |
| `tripod_llm_pct` | 76pct |

</details>
