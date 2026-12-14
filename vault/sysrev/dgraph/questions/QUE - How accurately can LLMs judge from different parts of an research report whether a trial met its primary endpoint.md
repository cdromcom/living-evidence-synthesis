---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3e-ecc0-744c-b96b-29f63073aec7
draftID: Q-Q1
title: "How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint?"
source: "[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]"
citekey: koechliLargeLanguageModels2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/que"
  - "paper/koechliLargeLanguageModels2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "4"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
summary: "How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint?"
que_tier: primary
que_tier_reason: "Measures LLM accuracy in judging whether a cancer trial met its primary endpoint from abstract parts. This is a correctness judgement on abstracts (P), by an LLM (I), scored as accuracy (O) against a labelled reference. It fills a cell of the overarching question directly, so it is primary. Zero evidence items answer it, but that does not change the tier."
answers_RQ: "P, I, D, O"
taskType: "Claim verification and conclusion judging"
---

## Question

How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "To determine whether large language models (LLMs) can accurately classify oncology RCTs as positive or negative based on primary endpoint achievement when provided with different sections of the trial report"<span class="cite" data-cite="Koechli et al., 2025, p. 4, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Koechli et al., 2025, p. 4, Abstract, highlighted on the page.
>
> ![[koechliLargeLanguageModels2025-que-Q-Q1-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text|CLM C-C1 - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text.]]: The claim answers whether limited abstract text can suffice for accurate endpoint judgments
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using the conclusion alone|EVD E-F1 · GPT-3.5 Turbo using the conclusion alone]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - GPT-4o using the conclusion alone|EVD E-F2 · GPT-4o using the conclusion alone]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]] (supports): The conclusion-only result shows how well the model judged trial outcomes with less context
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using methods and conclusion|EVD E-F4 · GPT-3.5 Turbo using methods and conclusion]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - GPT-4o using methods and conclusion|EVD E-F5 · GPT-4o using methods and conclusion]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - o1 using methods and conclusion|EVD E-F6 · o1 using methods and conclusion]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using methods, results, and conclusion|EVD E-F7 · GPT-3.5 Turbo using methods, results, and conclusion]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - GPT-4o using methods, results, and conclusion|EVD E-F8 · GPT-4o using methods, results, and conclusion]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - o1 reached its highest F1 with results|EVD E-F9 · o1 reached its highest F1 with results]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using title and full abstract|EVD E-F10 · GPT-3.5 Turbo using title and full abstract]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - GPT-4o using title and full abstract|EVD E-F11 · GPT-4o using title and full abstract]] (supports): The benchmark checks model judgments of primary endpoint achievement against human labels
    - [[sysrev/dgraph/evidence/EVD - o1 using title and full abstract|EVD E-F12 · o1 using title and full abstract]] (supports): The classification results show how model judgments of trial outcomes depend on the text provided

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded. No claim of this paper refutes this question.


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/736cc0fc8469.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/b13a33db785d.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/b768a344d1a3.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/be98a72cc3d3.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/d25eb596daa3.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/610a733c7891.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/fd5008fcd3c7.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/26ad3a4692e9.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/c4af43c902fe.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/857d99d728c6.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3e-ecc0-744c-b96b-29f63073aec7 |
| `draftID` | Q-Q1 |
| `title` | How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint? |
| `source` | [[sysrev/dgraph/source/koechliLargeLanguageModels2025/Koechli et al. 2025]] |
| `citekey` | koechliLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/koechliLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 4 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |
| `summary` | How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint? |
| `que_tier` | primary |
| `que_tier_reason` | Measures LLM accuracy in judging whether a cancer trial met its primary endpoint from abstract parts. This is a correctness judgement on abstracts (P), by an LLM (I), scored as accuracy (O) against a labelled reference. It fills a cell of the overarching question directly, so it is primary. Zero evidence items answer it, but that does not change the tier. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Claim verification and conclusion judging |

</details>
