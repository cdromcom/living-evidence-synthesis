---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Longer queries retrieved slightly more evidence|EVD E-F3 · Longer queries retrieved slightly more evidence]]"
  - "[[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]"
  - "[[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS|EVD E-F5 · Other evidence setups did not improve MultiVerS]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors|EVD E-F6 · GPT-4 scored higher overall but missed errors]]"
  - "[[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors|EVD E-F7 · The smaller prompted model rarely detected errors]]"
  - "[[sysrev/dgraph/evidence/EVD - Finding annotated evidence went with more correct predictions|EVD E-F9 · Finding annotated evidence went with more correct predictions]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a22514-b8f1-7656-ad13-9a60bb8cc97e
draftID: V-V6
title: "The retriever missed annotated evidence"
summary: "The retriever missed annotated evidence. The retriever was not trained on the study’s evidence annotations and found only 0.53 of them at 20 results with citance queries (Table 3, p. 6)."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/cvt"
  - "paper/sarolAssessingCitationIntegrity2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/prompt-engineering/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/addressed"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-applicable"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "top/code-quality-fair/2"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "7"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L0-M9-H2
tripod_llm_pct: 69pct
---

## Source

[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

### Caveat

The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results.

### Supporting Quote

> [!info] Quotes
>
> "Based on our preliminary experiments, we decided to use a pre-trained model for sentence retrieval, but further improvements might be possible by training a dense retriever using the annotated evidence sentences."<span class="cite" data-cite="Sarol et al., 2024, p. 7, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 7
> **Caption:** The quote from Sarol et al., 2024, p. 7, Discussion, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-cvt-V-V6-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Longer queries retrieved slightly more evidence|EVD E-F3 · Longer queries retrieved slightly more evidence]]
- [[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]
- [[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS|EVD E-F5 · Other evidence setups did not improve MultiVerS]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors|EVD E-F6 · GPT-4 scored higher overall but missed errors]]
- [[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors|EVD E-F7 · The smaller prompted model rarely detected errors]]
- [[sysrev/dgraph/evidence/EVD - Finding annotated evidence went with more correct predictions|EVD E-F9 · Finding annotated evidence went with more correct predictions]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/ccf2be129ce6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/30a0dc43520e.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/2140b3b5c47e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/7472264289f4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/9df63cddb38a.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/9e3fa528f742.txt` |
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
| `aliases` | CVT - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Longer queries retrieved slightly more evidence/EVD E-F3 · Longer queries retrieved slightly more evidence]]; [[sysrev/dgraph/evidence/EVD - Retrieved evidence raised MultiVerS scores numerically/EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]; [[sysrev/dgraph/evidence/EVD - Other evidence setups did not improve MultiVerS/EVD E-F5 · Other evidence setups did not improve MultiVerS]]; [[sysrev/dgraph/evidence/EVD - GPT-4 scored higher overall but missed errors/EVD E-F6 · GPT-4 scored higher overall but missed errors]]; [[sysrev/dgraph/evidence/EVD - The smaller prompted model rarely detected errors/EVD E-F7 · The smaller prompted model rarely detected errors]]; [[sysrev/dgraph/evidence/EVD - Finding annotated evidence went with more correct predictions/EVD E-F9 · Finding annotated evidence went with more correct predictions]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-29 |
| `nodeID` | 01a22514-b8f1-7656-ad13-9a60bb8cc97e |
| `draftID` | V-V6 |
| `title` | The retriever missed annotated evidence |
| `summary` | The retriever missed annotated evidence. The retriever was not trained on the study’s evidence annotations and found only 0.53 of them at 20 results with citance queries (Table 3, p. 6). |
| `source` | [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024/Sarol et al. 2024]] |
| `citekey` | sarolAssessingCitationIntegrity2024 |
| `run_id` | 2026-11-27_batch02 |
| `tags` | dg/cvt; paper/sarolAssessingCitationIntegrity2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/prompt-engineering/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/addressed; top/study-registration/not-disclosed; top/study-protocol/not-disclosed; integrity/ethical-approval/not-applicable; integrity/funding-disclosure/disclosed; integrity/coi-disclosure/disclosed; top/code-check/partial; top/repository-check/addressed |
| `page` | 7 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M9-H2 |
| `tripod_llm_pct` | 69pct |

</details>
