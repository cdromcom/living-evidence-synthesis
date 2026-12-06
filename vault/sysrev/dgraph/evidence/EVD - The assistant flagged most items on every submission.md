---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-4 checking 234 NeurIPS 2024 research report submissions flagged more items for improvement than it cleared on every submission (8-13 of 15 questions flagged; more than half received 12 or more)."
evd_tier: secondary
evd_tier_reason: "Characterizes how strictly the LLM scored submissions across checklist questions, contextualizing author perceptions of excessive strictness."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions|CLM C-C3b - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4b-6c11-7fa9-9528-991f7d4347ac
draftID: E-F10
title: "The assistant flagged most items on every submission"
summary: "The assistant flagged most items on every submission. Secondary. It marked 8 to 13 of 15 questions per submission as needing improvement, and more than half of submissions received at least 12 flags (Figure 3, p. 8). These were model ratings, not confirmed reporting gaps."
source: "[[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024|Goldberg et al. 2024]]"
citekey: goldbergUsefulnessLLMsAuthor2024
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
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
  - "task/reporting-guideline-adherence-and-misreporting"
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
page: "8"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.76
check_writing_rules: "numbers not on the extraction card: -13, 2024"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024|Goldberg et al. 2024]]

## Evidence

GPT-4 checking 234 NeurIPS 2024 research report submissions flagged more items for improvement than it cleared on every submission (8-13 of 15 questions flagged; more than half received 12 or more).

> "All submissions received several ‘Needs improvement’ ratings, with each being advised to improve on 8 to 13 out of the 15 checklist questions."<span class="cite" data-cite="Goldberg et al., 2024, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Goldberg et al., 2024, p. 8, Results, highlighted on the page.
>
> ![[goldbergUsefulnessLLMsAuthor2024-evd-E-F10-quote.png]]


> [!grounding]- Grounding screenshot: Figure 3, p. 8
> **Caption:** Figure 3 of Goldberg et al. 2024, the table that the numbers come from.
>
> ![[goldbergUsefulnessLLMsAuthor2024-src-figure3-p8.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Frequency and distribution of LLM 'Needs improvement' vs 'No Concerns' checklist evaluations.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** GPT-4 Checklist Assistant (OpenAI; temperature=1, top_p=1, n=1; scores 0 and 0.5 merged as 'Needs improvement', 1 as 'No Concerns').

### How?

> **Reference test:** NeurIPS 2024 Author Checklist criteria (no human ground-truth reference).

### When?

> **Timeframe:** NeurIPS 2024 submission period (exact dates and GPT-4 snapshot date not reported; preprint v2 dated 8 Nov 2024).

### Who?

> **Population:** 234 NeurIPS 2024 paper submissions with completed author checklists.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Submitted papers | 234 | papers | 7 |
| Minimum 'Needs improvement' scores per submission | 8 | questions | 8 |
| Maximum 'Needs improvement' scores per submission | 13 | questions | 8 |
| Total checklist questions | 15 | questions | 8 |
| Threshold received by more than half of participants | 12 | questions | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Evidence outside extracted text|CVT V-V2 - The assistant checked extracted text only, so it could miss evidence in figures, tables, or external links.]]: Some items flagged for improvement may have been addressed in material the assistant did not check
- [[sysrev/dgraph/caveats/CVT - Flags are not verified errors|CVT V-V3 - Checklist ratings can misstate whether a report needs changes by flagging irrelevant issues or missing real errors.]]: Counts of flagged items are not counts of confirmed reporting problems
- [[sysrev/dgraph/caveats/CVT - Fairness in peer review remains untested|CVT V-V6 - If reviewers used the tool, model bias could disadvantage unconventional or interdisciplinary research.]]: Overall flag counts do not show whether unconventional submissions would face unfair scrutiny

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions|CLM C-C3b - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions.]]: The tool flagged most items on each submission, putting reports of strictness in context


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
| `aliases` | EVD - GPT-4 checking 234 NeurIPS 2024 research report submissions flagged more items for improvement than it cleared on every submission (8-13 of 15 questions flagged; more than half received 12 or more). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Characterizes how strictly the LLM scored submissions across checklist questions, contextualizing author perceptions of excessive strictness. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions/CLM C-C3b - Authors report that LLMs can apply reporting guidelines too strictly when checking submissions.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4b-6c11-7fa9-9528-991f7d4347ac |
| `draftID` | E-F10 |
| `title` | The assistant flagged most items on every submission |
| `summary` | The assistant flagged most items on every submission. Secondary. It marked 8 to 13 of 15 questions per submission as needing improvement, and more than half of submissions received at least 12 flags (Figure 3, p. 8). These were model ratings, not confirmed reporting gaps. |
| `source` | [[sysrev/dgraph/source/goldbergUsefulnessLLMsAuthor2024/Goldberg et al. 2024]] |
| `citekey` | goldbergUsefulnessLLMsAuthor2024 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/goldbergUsefulnessLLMsAuthor2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/partial; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.76 |
| `check_writing_rules` | numbers not on the extraction card: -13, 2024 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
