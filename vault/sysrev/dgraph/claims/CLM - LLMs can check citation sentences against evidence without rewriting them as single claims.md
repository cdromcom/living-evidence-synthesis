---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can check citation sentences against evidence without rewriting them as single claims."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim|QUE Q-Q3 - How accurately can LLMs judge whether text in a research report supports or contradicts a claim]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-e2a8-7c6b-9416-31e8451214b7
draftID: C-C3
title: "LLMs can check citation sentences against evidence without rewriting them as single claims."
summary: "The stronger model could check citation sentences directly against their abstracts without first rewriting them as separate claims."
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

LLMs can check citation sentences against evidence without rewriting them as single claims.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "This indicates that GPT-4 is able to reason about citation-evidence relationships out-of-the-box and without modifying citances into atomic claims."<span class="cite" data-cite="Alvarez et al., 2024, p. 272, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 272
> **Caption:** The quote from Alvarez et al., 2024, p. 272, Results, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-clm-C-C3-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Primary Zero-shot leads three-way citation verification|EVD E-F1 · Primary: Zero-shot leads three-way citation verification]]: The zero-shot test checks citation sentences against abstracts without rewriting them
- [[sysrev/dgraph/evidence/EVD - Primary Citation examples lower citation verification scores|EVD E-F2 · Primary: Citation examples lower citation verification scores]]: The few-shot test checks citation sentences against abstracts without rewriting them
- [[sysrev/dgraph/evidence/EVD - Secondary Supervised baseline trails on micro-F1|EVD E-F5 · Secondary: Supervised baseline trails on micro-F1]]: The supervised baseline gives context for how well prompted verification handles citation sentences

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence|QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]: The conclusion identifies a form of scientific claim that LLMs can check directly
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim|QUE Q-Q3 - How accurately can LLMs judge whether text in a research report supports or contradicts a claim]]: The conclusion shows that prompted models can judge how abstracts relate to citation sentences

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Prompt wording matters|CVT V-V1 - Small changes to prompt wording could substantially change verification performance.]]
- [[sysrev/dgraph/caveats/CVT - Complex sentences remain difficult|CVT V-V2 - Even the best prompts did not prevent errors on some naturally occurring citation sentences with complex structure.]]
- [[sysrev/dgraph/caveats/CVT - Explanations went unevaluated|CVT V-V4 - The study did not assess whether models could explain their claim verification decisions.]]
- [[sysrev/dgraph/caveats/CVT - One biomedical data source|CVT V-V5 - The study tested verification only on biomedical material from SciFact and its derived citation dataset.]]
- [[sysrev/dgraph/caveats/CVT - The supervised baseline saw different inputs at training|CVT V-V7 - MultiVerS was trained on single claims paired with abstracts but tested on citation sentences in SCitance.]]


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
| `aliases` | CLM - LLMs can check citation sentences against evidence without rewriting them as single claims. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs check scientific claims against published evidence/QUE Q-Q1 - How accurately can LLMs check scientific claims against published evidence]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge whether text in a research report supports or contradicts a claim/QUE Q-Q3 - How accurately can LLMs judge whether text in a research report supports or contradicts a claim]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-e2a8-7c6b-9416-31e8451214b7 |
| `draftID` | C-C3 |
| `title` | LLMs can check citation sentences against evidence without rewriting them as single claims. |
| `summary` | The stronger model could check citation sentences directly against their abstracts without first rewriting them as separate claims. |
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
