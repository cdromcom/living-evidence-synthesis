---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint|QUE Q-Q1 - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3e-ed8e-775b-bc35-a6390c8033b8
draftID: C-C1
title: "LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text."
summary: "The tested LLMs generally agreed with human judgments about whether the sampled oncology trials met their primary endpoint, even from conclusions alone."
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
check_detail_check: "minor (partly, partly, supported; by another model)"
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

LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/koechliLargeLanguageModels2025|Koechli et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our findings demonstrate that modern LLMs, particularly more advanced models, can achieve high classification accuracy even when provided with limited information."<span class="cite" data-cite="Koechli et al., 2025, p. 14, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 14
> **Caption:** The quote from Koechli et al., 2025, p. 14, Discussion, highlighted on the page.
>
> ![[koechliLargeLanguageModels2025-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

#### Conclusion only

- [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using the conclusion alone|EVD E-F1 · GPT-3.5 Turbo using the conclusion alone]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - GPT-4o using the conclusion alone|EVD E-F2 · GPT-4o using the conclusion alone]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - o1 led with the conclusion alone|EVD E-F3 · o1 led with the conclusion alone]]: The conclusion-only result shows how well the model judged trial outcomes with less context

#### Methods and conclusion

- [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using methods and conclusion|EVD E-F4 · GPT-3.5 Turbo using methods and conclusion]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - GPT-4o using methods and conclusion|EVD E-F5 · GPT-4o using methods and conclusion]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - o1 using methods and conclusion|EVD E-F6 · o1 using methods and conclusion]]: The benchmark checks model judgments of primary endpoint achievement against human labels

#### Methods, results, conclusion

- [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using methods, results, and conclusion|EVD E-F7 · GPT-3.5 Turbo using methods, results, and conclusion]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - GPT-4o using methods, results, and conclusion|EVD E-F8 · GPT-4o using methods, results, and conclusion]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - o1 reached its highest F1 with results|EVD E-F9 · o1 reached its highest F1 with results]]: The benchmark checks model judgments of primary endpoint achievement against human labels

#### Title and abstract

- [[sysrev/dgraph/evidence/EVD - GPT-3.5 Turbo using title and full abstract|EVD E-F10 · GPT-3.5 Turbo using title and full abstract]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - GPT-4o using title and full abstract|EVD E-F11 · GPT-4o using title and full abstract]]: The benchmark checks model judgments of primary endpoint achievement against human labels

- [[sysrev/dgraph/evidence/EVD - o1 using title and full abstract|EVD E-F12 · o1 using title and full abstract]]: The classification results show how model judgments of trial outcomes depend on the text provided

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint|QUE Q-Q1 - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint]]: The claim answers whether limited abstract text can suffice for accurate endpoint judgments

### Caveats

> [!info] Caveats that apply to the evidence under this claim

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
| `aliases` | CLM - LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint/QUE Q-Q1 - How accurately can LLMs judge from different parts of an research report whether a trial met its primary endpoint]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3e-ed8e-775b-bc35-a6390c8033b8 |
| `draftID` | C-C1 |
| `title` | LLMs can accurately judge whether cancer trials meet their primary endpoints from limited abstract text. |
| `summary` | The tested LLMs generally agreed with human judgments about whether the sampled oncology trials met their primary endpoint, even from conclusions alone. |
| `source` | [[sysrev/dgraph/source/koechliLargeLanguageModels2025/Koechli et al. 2025]] |
| `citekey` | koechliLargeLanguageModels2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/koechliLargeLanguageModels2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 14 |
| `check_detail_check` | minor (partly, partly, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 71pct |

</details>
