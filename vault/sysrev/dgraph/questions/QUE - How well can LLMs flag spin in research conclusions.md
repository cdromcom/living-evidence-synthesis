---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs flag spin in research conclusions?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3e-eccf-7c91-a55d-9440a475d2c3
draftID: Q-Q3
title: "How well can LLMs flag spin in research conclusions?"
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
  - "task/reporting-guideline-adherence-and-misreporting"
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
page: "6"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
summary: "How well can LLMs flag spin in research conclusions?"
que_tier: primary
que_tier_reason: "Measures LLM detection of spin where a negative result is framed as positive. This is a narrower subset of spin detection, still a validity judgement on trial reports by an LLM scored against a reference. It fills P, I, D and O directly. It is a performance question, not about the setting or human baseline, so it is primary rather than secondary."
answers_RQ: "P, I, D, O"
taskType: "Reporting-guideline adherence and misreporting"
---

## Question

How well can LLMs flag spin in research conclusions?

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
> "As multiple studies have identified the conclusion as the most frequent source of spin4,5, we hypothesized that trials which are correctly classified as negative by an LLM when provided with the title and abstract, but incorrectly classified as positive when provided with only the conclusion, would be likely to contain some form of spin."<span class="cite" data-cite="Koechli et al., 2025, p. 6, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Koechli et al., 2025, p. 6, Introduction, highlighted on the page.
>
> ![[koechliLargeLanguageModels2025-que-Q-Q3-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract|CLM C-C2 - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract.]]: The claim explains why a shift from negative to positive may signal spin
    - [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]] (supports): Conclusion-only errors supply the positive judgments that can trigger a flag
    - [[sysrev/dgraph/evidence/EVD - o1 using title and full abstract|EVD E-F12 · o1 using title and full abstract]] (supports): The classification comparison identifies negative trials that the model reads as positive from the conclusion alone
    - [[sysrev/dgraph/evidence/EVD - Conclusion-only errors had several possible explanations|EVD E-F13 · Conclusion-only errors had several possible explanations]] (supports): The review of flagged conclusions shows which discrepancies had wording that could be read as spin

- [[sysrev/dgraph/claims/CLM - LLMs can flag possible spin or unclear wording in trial conclusions for human review|CLM C-C3 - LLMs can flag possible spin or unclear wording in trial conclusions for human review.]]: The claim explains how a mismatch can help reviewers decide which conclusions to check
    - [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]] (supports): Conclusion-only errors show why a flag still needs a human check
    - [[sysrev/dgraph/evidence/EVD - o1 using title and full abstract|EVD E-F12 · o1 using title and full abstract]] (supports): Differences across inputs provide a way to select conclusions for human review
    - [[sysrev/dgraph/evidence/EVD - Conclusion-only errors had several possible explanations|EVD E-F13 · Conclusion-only errors had several possible explanations]] (supports): The flagged cases illustrate why a reviewer must distinguish possible spin from other explanations

- [[sysrev/dgraph/claims/CLM - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree|CLM C-C4 - LLMs can flag possible spin in cancer trials when judgments from conclusions and full abstracts disagree.]]: The claim identifies disagreement between conclusion and abstract judgments as the signal
    - [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]] (supports): Conclusion-only classification provides one side of the comparison used to flag possible spin
    - [[sysrev/dgraph/evidence/EVD - o1 using title and full abstract|EVD E-F12 · o1 using title and full abstract]] (supports): The classification results provide the comparison between abstract and conclusion judgments
    - [[sysrev/dgraph/evidence/EVD - Conclusion-only errors had several possible explanations|EVD E-F13 · Conclusion-only errors had several possible explanations]] (supports): The review of flagged cases shows that some mismatches correspond to questionable reporting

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
| `aliases` | QUE - How well can LLMs flag spin in research conclusions? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3e-eccf-7c91-a55d-9440a475d2c3 |
| `draftID` | Q-Q3 |
| `title` | How well can LLMs flag spin in research conclusions? |
| `source` | [[sysrev/dgraph/source/koechliLargeLanguageModels2025/Koechli et al. 2025]] |
| `citekey` | koechliLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/koechliLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 6 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |
| `summary` | How well can LLMs flag spin in research conclusions? |
| `que_tier` | primary |
| `que_tier_reason` | Measures LLM detection of spin where a negative result is framed as positive. This is a narrower subset of spin detection, still a validity judgement on trial reports by an LLM scored against a reference. It fills P, I, D and O directly. It is a performance question, not about the setting or human baseline, so it is primary rather than secondary. |
| `answers_RQ` | P, I, D, O |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
