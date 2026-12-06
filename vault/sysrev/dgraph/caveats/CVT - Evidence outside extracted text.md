---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The assistant checked extracted text only, so it could miss evidence in figures, tables, or external links."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - The assistant flagged most items on every submission|EVD E-F10 · The assistant flagged most items on every submission]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4b-71c9-7ef6-957c-5d76dcf3929c
draftID: V-V2
title: "Evidence outside extracted text"
summary: "Evidence outside extracted text. The assistant could flag information as missing even when it appeared in material the tool did not inspect."
source: "[[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024|Goldberg et al. 2024]]"
citekey: goldbergUsefulnessLLMsAuthor2024
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/cvt"
  - "paper/goldbergUsefulnessLLMsAuthor2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "16"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
---

## Source

[[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024|Goldberg et al. 2024]]

### Caveat

The assistant checked extracted text only, so it could miss evidence in figures, tables, or external links.

### Supporting Quote

> [!info] Quotes
>
> "Furthermore, the Checklist Assistant that we implemented was based only on the text of the paper and did not check figures, tables, and external links (such as Github repositories), hence it may have complained about missing information that are found in those assets."<span class="cite" data-cite="Goldberg et al., 2024, p. 16, Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 16
> **Caption:** The quote from Goldberg et al., 2024, p. 16, Limitations, highlighted on the page.
>
> ![[goldbergUsefulnessLLMsAuthor2024-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - The assistant flagged most items on every submission|EVD E-F10 · The assistant flagged most items on every submission]]: Some items flagged for improvement may have been addressed in material the assistant did not check


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/bcab4a54ec5b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/88327bd5b3c7.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:12 | `adjudicate-v2.md` (not in a git repository) | `responses/7542cfef4bb2.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | hash `n/a` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/ae1846b00844.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/add556c75c5b.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:53 | `evd-fix-v1.md` (not in a git repository) | `responses/f4487f5547a0.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/6ae7011973f6.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2173f9468fc3.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/a19cf9ca396e.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/9ba005cb77b4.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/3ae7a8767e15.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-06 11:48 | `caption-verify-v1.md` (not in a git repository) | `responses/7d64e61e8ae9.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o3-e4b-h1a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - The assistant checked extracted text only, so it could miss evidence in figures, tables, or external links. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - The assistant flagged most items on every submission/EVD E-F10 · The assistant flagged most items on every submission]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4b-71c9-7ef6-957c-5d76dcf3929c |
| `draftID` | V-V2 |
| `title` | Evidence outside extracted text |
| `summary` | Evidence outside extracted text. The assistant could flag information as missing even when it appeared in material the tool did not inspect. |
| `source` | [[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024/Goldberg et al. 2024]] |
| `citekey` | goldbergUsefulnessLLMsAuthor2024 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/cvt; paper/goldbergUsefulnessLLMsAuthor2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 16 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |

</details>
