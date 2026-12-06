---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader|EVD E-F2 · Primary: Balanced scoring changed the leader]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Different models led precision and recall|EVD E-F3 · Primary: Different models led precision and recall]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Anthropic’s models differed substantially|EVD E-F4 · Primary: Anthropic’s models differed substantially]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary OpenAI’s models spanned both extremes|EVD E-F5 · Primary: OpenAI’s models spanned both extremes]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary xAI’s configurations were not interchangeable|EVD E-F7 · Primary: xAI’s configurations were not interchangeable]]"
  - "[[sysrev/dgraph/evidence/EVD - Primary Model appraisals took less time|EVD E-F10 · Primary: Model appraisals took less time]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5c-812b-775f-bd17-d05365226195
draftID: V-V8
title: "Prompt effects were not isolated"
summary: "Prompt effects were not isolated. The paper describes both standard and retrieval modes but does not report separate quantitative results for them."
source: "[[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]"
citekey: okekeComparativePerformanceLarge2026
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/cvt"
  - "paper/okekeComparativePerformanceLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/moderate"
page: "1072"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 71pct
---

## Source

[[sysrev/dgraph/source/okekeComparativePerformanceLarge2026|Okeke et al. 2026]]

### Caveat

The benchmark did not test what changed when parts of the three-layer prompt were altered or removed.

### Supporting Quote

> [!info] Quotes
>
> "Lastly, because the study's primary aim was to compare LLM performance against a human reference standard using a standardized prompting approach, prompt ablation or sensitivity analyses varying the prompting architecture were not conducted."<span class="cite" data-cite="Okeke et al., 2026, p. 1072, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1072
> **Caption:** The quote from Okeke et al., 2026, p. 1072, Discussion, highlighted on the page.
>
> ![[okekeComparativePerformanceLarge2026-cvt-V-V8-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely|EVD E-F1 · Primary: Overall agreement varied widely]]: Overall accuracy may depend on the prompt structure used in the benchmark
- [[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader|EVD E-F2 · Primary: Balanced scoring changed the leader]]: Other prompts might change how well models handle different bias categories
- [[sysrev/dgraph/evidence/EVD - Primary Different models led precision and recall|EVD E-F3 · Primary: Different models led precision and recall]]: Agreement with the reference may shift if the instructions change
- [[sysrev/dgraph/evidence/EVD - Primary Anthropic’s models differed substantially|EVD E-F4 · Primary: Anthropic’s models differed substantially]]: The result does not show which parts of the prompt affected classifications
- [[sysrev/dgraph/evidence/EVD - Primary OpenAI’s models spanned both extremes|EVD E-F5 · Primary: OpenAI’s models spanned both extremes]]: Different instructions might change the observed pattern of errors
- [[sysrev/dgraph/evidence/EVD - Primary xAI’s configurations were not interchangeable|EVD E-F7 · Primary: xAI’s configurations were not interchangeable]]: Appraisal performance under alternative instructions remains unknown
- [[sysrev/dgraph/evidence/EVD - Primary Model appraisals took less time|EVD E-F10 · Primary: Model appraisals took less time]]: A different prompt structure could change the time saved over manual appraisal


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/ef9147d5900e.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/8d4fdf2a9b57.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/eb13ac1c7712.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/d58f024f1e94.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/425bf185635f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/e77810825d20.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/15b8408e1a37.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2a6cf75a4b73.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/90e9739b396d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/945f832db5bb.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/9f4b81a142c7.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - The benchmark did not test what changed when parts of the three-layer prompt were altered or removed. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Primary Overall agreement varied widely/EVD E-F1 · Primary: Overall agreement varied widely]]; [[sysrev/dgraph/evidence/EVD - Primary Balanced scoring changed the leader/EVD E-F2 · Primary: Balanced scoring changed the leader]]; [[sysrev/dgraph/evidence/EVD - Primary Different models led precision and recall/EVD E-F3 · Primary: Different models led precision and recall]]; [[sysrev/dgraph/evidence/EVD - Primary Anthropic’s models differed substantially/EVD E-F4 · Primary: Anthropic’s models differed substantially]]; [[sysrev/dgraph/evidence/EVD - Primary OpenAI’s models spanned both extremes/EVD E-F5 · Primary: OpenAI’s models spanned both extremes]]; [[sysrev/dgraph/evidence/EVD - Primary xAI’s configurations were not interchangeable/EVD E-F7 · Primary: xAI’s configurations were not interchangeable]]; [[sysrev/dgraph/evidence/EVD - Primary Model appraisals took less time/EVD E-F10 · Primary: Model appraisals took less time]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5c-812b-775f-bd17-d05365226195 |
| `draftID` | V-V8 |
| `title` | Prompt effects were not isolated |
| `summary` | Prompt effects were not isolated. The paper describes both standard and retrieval modes but does not report separate quantitative results for them. |
| `source` | [[sysrev/dgraph/source/okekeComparativePerformanceLarge2026/Okeke et al. 2026]] |
| `citekey` | okekeComparativePerformanceLarge2026 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/cvt; paper/okekeComparativePerformanceLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 1072 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 71pct |

</details>
