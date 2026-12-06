---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim|QUE Q-Q3 - How accurately can LLMs judge whether text in a research report supports or contradicts a claim]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-e19e-7b8a-9dbc-b943e968b651
draftID: C-C1
title: "LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims."
summary: "On SciFact, prompting with citation examples brought the stronger model close to the supervised baseline and to prompting with expert-written examples."
source: "[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]"
citekey: alvarezZeroShotScientificClaim2024
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/clm"
  - "paper/alvarezZeroShotScientificClaim2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/partial"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "272"
check_detail_check: "fail (unsupported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M5-H4
tripod_llm_pct: 57pct
---

## Claim

LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "GPT-4, when prompted with ICL examples from SCitance, performs within 1-pt F1 of finetuned models that rely on manually curated claim-evidence pairs."<span class="cite" data-cite="Alvarez et al., 2024, p. 272, Discussion &amp; Conclusion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 272
> **Caption:** The quote from Alvarez et al., 2024, p. 272, Discussion & Conclusion, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Primary Citation examples improve SciFact claim verification|EVD E-F6 · Primary: Citation examples improve SciFact claim verification]]: The citation-example prompt provides the few-shot result on the claim verification benchmark
- [[sysrev/dgraph/evidence/EVD - Secondary Supervised baseline leads on SciFact|EVD E-F12 · Secondary: Supervised baseline leads on SciFact]]: The supervised result provides the fine-tuned comparison on the same benchmark

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]: The conclusion compares prompted claim verification with a supervised reference model
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim|QUE Q-Q3 - How accurately can LLMs judge whether text in a research report supports or contradicts a claim]]: The conclusion shows how close few-shot abstract-based verification comes to supervised performance

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Prompt wording matters|CVT V-V1 - Small changes to prompt wording could substantially change verification performance.]]
- [[sysrev/dgraph/caveats/CVT - Explanations went unevaluated|CVT V-V4 - The study did not assess whether models could explain their claim verification decisions.]]
- [[sysrev/dgraph/caveats/CVT - One biomedical data source|CVT V-V5 - The study tested verification only on biomedical material from SciFact and its derived citation dataset.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/1c8b37375963.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/82809238afca.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/a2a0bbe1a2e1.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/af907dd66ffb.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/98f91d8f63b8.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/40885b5af212.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/636af01a4e4c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/2f5dbce1313c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/d618c2db6155.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/2f705800d799.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/31df69b4c123.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/e25f5c2d778d.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/2fa056a43b4e.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/03d8783b4632.txt` |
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
| `aliases` | CLM - LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence/QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim/QUE Q-Q3 - How accurately can LLMs judge whether text in a research report supports or contradicts a claim]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-e19e-7b8a-9dbc-b943e968b651 |
| `draftID` | C-C1 |
| `title` | LLMs prompted with citation examples can nearly match fine-tuned models at verifying scientific claims. |
| `summary` | On SciFact, prompting with citation examples brought the stronger model close to the supervised baseline and to prompting with expert-written examples. |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/clm; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial |
| `page` | 272 |
| `check_detail_check` | fail (unsupported, supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |

</details>
