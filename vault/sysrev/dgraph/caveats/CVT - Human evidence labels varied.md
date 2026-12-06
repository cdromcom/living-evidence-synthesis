---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Human raters often marked different supporting sentences, making the evidence reference less reliable."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]]"
  - "[[sysrev/dgraph/evidence/EVD - Some model links spanned long distances|EVD E-F4 · Some model links spanned long distances]]"
  - "[[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]]"
  - "[[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths|EVD E-F6 · One-by-One kept recall steadier across lengths]]"
  - "[[sysrev/dgraph/evidence/EVD - Models selected less of the authors’ interpretation|EVD E-F8 · Models selected less of the authors’ interpretation]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-f43f-7741-bf66-028648938b8c
draftID: V-V3
title: "Human evidence labels varied"
summary: "Human evidence labels varied. A model can find relevant evidence without matching the passage a human annotator selected."
source: "[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]"
citekey: javajiCanAIValidate2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/cvt"
  - "paper/javajiCanAIValidate2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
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
  - "tripod-llm/compliance/moderate"
page: "2372"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 67pct
---

## Source

[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]

### Caveat

Human raters often marked different supporting sentences, making the evidence reference less reliable.

### Supporting Quote

> [!info] Quotes
>
> "The lower agreement for evidence was anticipated, given sparse and dispersed evidence sentences (<0.3% of total text). Minor boundary discrepancies or multiple valid evidence spans legitimately lowered agreement."<span class="cite" data-cite="Javaji et al., 2025, p. 2372, Appendix">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2372
> **Caption:** The quote from Javaji et al., 2025, p. 2372, Appendix, highlighted on the page.
>
> ![[javajiCanAIValidate2025-cvt-V-V3-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]]: A model can find a valid passage that does not match the human annotation
- [[sysrev/dgraph/evidence/EVD - Some model links spanned long distances|EVD E-F4 · Some model links spanned long distances]]: Different valid supporting passages can produce different distances from the same claim
- [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]]: Some apparent strategy differences may depend on which valid passage humans marked
- [[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths|EVD E-F6 · One-by-One kept recall steadier across lengths]]: Differences from the reference may reflect annotation choices as well as model mistakes
- [[sysrev/dgraph/evidence/EVD - Models selected less of the authors’ interpretation|EVD E-F8 · Models selected less of the authors’ interpretation]]: Different human evidence selections can change which passages enter the type comparison


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/9ce43f403ef1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/a07d083d6d94.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/c7a5d5059ed5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f03a6dc1af14.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/9de2c272e245.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/adc82e67262f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/95688a947f58.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/254cbd7c7d0e.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f0d0c6b3f4d1.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/cdad42839ed4.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/a729973bae22.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/21411dd23e17.txt` |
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
| `aliases` | CVT - Human raters often marked different supporting sentences, making the evidence reference less reliable. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well/EVD E-F2 · Evidence matched human annotations less well]]; [[sysrev/dgraph/evidence/EVD - Some model links spanned long distances/EVD E-F4 · Some model links spanned long distances]]; [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass/EVD E-F5 · One-by-One produced more pairs than Single-Pass]]; [[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths/EVD E-F6 · One-by-One kept recall steadier across lengths]]; [[sysrev/dgraph/evidence/EVD - Models selected less of the authors’ interpretation/EVD E-F8 · Models selected less of the authors’ interpretation]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-f43f-7741-bf66-028648938b8c |
| `draftID` | V-V3 |
| `title` | Human evidence labels varied |
| `summary` | Human evidence labels varied. A model can find relevant evidence without matching the passage a human annotator selected. |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/cvt; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 2372 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |

</details>
