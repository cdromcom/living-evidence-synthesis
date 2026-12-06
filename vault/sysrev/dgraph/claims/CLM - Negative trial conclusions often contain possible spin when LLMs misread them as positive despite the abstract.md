---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs flag spin in research conclusions|QUE Q-Q2 - How well can LLMs flag spin in research conclusions]]"
  - "[[sysrev/dgraph/questions/QUE - How well can LLMs flag spin in research conclusions|QUE Q-Q3 - How well can LLMs flag spin in research conclusions]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3e-ee41-78dc-a1da-983be05edc4d
draftID: C-C2
title: "Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract."
summary: "Several negative trials that o1 misread from the conclusion alone omitted the primary endpoint or gave prominence to subgroup or secondary results."
source: "[[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]"
citekey: koechliLargeLanguageModels2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/clm"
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
page: "14"
check_detail_check: "minor (supported, partly; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 71pct
---

## Claim

Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our findings also support the hypothesis that trials which are correctly classified as negative by an LLM when provided with the title and abstract, but incorrectly classified as positive when provided with only the conclusion are likely to contain patterns that may be interpreted as spin."<span class="cite" data-cite="Koechli et al., 2025, p. 14, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Koechli et al., 2025, p. 14, Discussion, highlighted on the page.
>
> ![[koechliLargeLanguageModels2025-clm-C-C2-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]]: Conclusion-only errors supply the positive judgments that can trigger a flag
- [[sysrev/dgraph/evidence/EVD - o1 using title and full abstract|EVD E-F12 · o1 using title and full abstract]]: The classification comparison identifies negative trials that the model reads as positive from the conclusion alone
- [[sysrev/dgraph/evidence/EVD - Conclusion-only errors had several possible explanations|EVD E-F13 · Conclusion-only errors had several possible explanations]]: The review of flagged conclusions shows which discrepancies had wording that could be read as spin

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How well can LLMs flag spin in research conclusions|QUE Q-Q2 - How well can LLMs flag spin in research conclusions]]: The claim identifies a model error that can point to possible spin in trial conclusions
- [[sysrev/dgraph/questions/QUE - How well can LLMs flag spin in research conclusions|QUE Q-Q3 - How well can LLMs flag spin in research conclusions]]: The claim explains why a shift from negative to positive may signal spin

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - No reference standard for spin|CVT V-V1 - Without a definitive standard for spin, deciding whether a flagged conclusion contains spin depends on judgment.]]
- [[sysrev/dgraph/caveats/CVT - Control-arm confusion can trigger a flag|CVT V-V2 - Even a clear conclusion can trigger a false flag when the model mistakes the better-performing control arm for the intervention.]]
- [[sysrev/dgraph/caveats/CVT - Flags need human review|CVT V-V3 - The approach is likely unsuitable for fully automated spin detection because it can flag conclusions that do not mislead.]]
- [[sysrev/dgraph/caveats/CVT - The benchmark excluded more complex trials|CVT V-V4 - The benchmark included only two-arm cancer trials with a single primary endpoint.]]
- [[sysrev/dgraph/caveats/CVT - The benchmark used standard hypothesis testing|CVT V-V5 - The benchmark excluded trials that used approaches other than standard hypothesis testing, such as Bayesian designs.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How well can LLMs flag spin in research conclusions/QUE Q-Q2 - How well can LLMs flag spin in research conclusions]]; [[sysrev/dgraph/questions/QUE - How well can LLMs flag spin in research conclusions/QUE Q-Q3 - How well can LLMs flag spin in research conclusions]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3e-ee41-78dc-a1da-983be05edc4d |
| `draftID` | C-C2 |
| `title` | Negative trial conclusions often contain possible spin when LLMs misread them as positive despite the abstract. |
| `summary` | Several negative trials that o1 misread from the conclusion alone omitted the primary endpoint or gave prominence to subgroup or secondary results. |
| `source` | [[sysrev/dgraph/source/koechliLargeLanguageModels2025/Koechli et al. 2025]] |
| `citekey` | koechliLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/koechliLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 14 |
| `check_detail_check` | minor (supported, partly; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |

</details>
