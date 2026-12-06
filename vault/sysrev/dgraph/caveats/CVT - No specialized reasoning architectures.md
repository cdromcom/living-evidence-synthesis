---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The study did not test architectures designed specifically for reasoning across long research reports."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Claude had the highest claim F1|EVD E-F1 · Claude had the highest claim F1]]"
  - "[[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]]"
  - "[[sysrev/dgraph/evidence/EVD - Higher recall often came with lower precision|EVD E-F3 · Higher recall often came with lower precision]]"
  - "[[sysrev/dgraph/evidence/EVD - Some model links spanned long distances|EVD E-F4 · Some model links spanned long distances]]"
  - "[[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]]"
  - "[[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths|EVD E-F6 · One-by-One kept recall steadier across lengths]]"
  - "[[sysrev/dgraph/evidence/EVD - Models selected less of the authors’ interpretation|EVD E-F8 · Models selected less of the authors’ interpretation]]"
  - "[[sysrev/dgraph/evidence/EVD - Single-Pass usually took less time|EVD E-F11 · Single-Pass usually took less time]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-f42f-7c19-b6a9-e00a0fe4bfaf
draftID: V-V2
title: "No specialized reasoning architectures"
summary: "No specialized reasoning architectures. The comparison does not establish how models built for long scientific arguments would perform."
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
page: "2363"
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

The study did not test architectures designed specifically for reasoning across long research reports.

### Supporting Quote

> [!info] Quotes
>
> "Second, the evaluation relies on existing LLM architectures."<span class="cite" data-cite="Javaji et al., 2025, p. 2363, Limitations">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2363
> **Caption:** The quote from Javaji et al., 2025, p. 2363, Limitations, highlighted on the page.
>
> ![[javajiCanAIValidate2025-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Claude had the highest claim F1|EVD E-F1 · Claude had the highest claim F1]]: The claim extraction results cover only the architectures tested
- [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]]: The evidence extraction results do not cover architectures designed for long reports
- [[sysrev/dgraph/evidence/EVD - Higher recall often came with lower precision|EVD E-F3 · Higher recall often came with lower precision]]: The link reasoning results do not test architectures built for that task
- [[sysrev/dgraph/evidence/EVD - Some model links spanned long distances|EVD E-F4 · Some model links spanned long distances]]: The observed evidence distances do not establish what specialized architectures could reach
- [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]]: Prompting strategies may behave differently on architectures designed for long reports
- [[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths|EVD E-F6 · One-by-One kept recall steadier across lengths]]: The model comparison excludes architectures designed for long scientific arguments
- [[sysrev/dgraph/evidence/EVD - Models selected less of the authors’ interpretation|EVD E-F8 · Models selected less of the authors’ interpretation]]: The observed mix of evidence types may differ with specialized architectures
- [[sysrev/dgraph/evidence/EVD - Single-Pass usually took less time|EVD E-F11 · Single-Pass usually took less time]]: The timing comparison does not cover architectures designed for long reports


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
| `aliases` | CVT - The study did not test architectures designed specifically for reasoning across long research reports. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Claude had the highest claim F1/EVD E-F1 · Claude had the highest claim F1]]; [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well/EVD E-F2 · Evidence matched human annotations less well]]; [[sysrev/dgraph/evidence/EVD - Higher recall often came with lower precision/EVD E-F3 · Higher recall often came with lower precision]]; [[sysrev/dgraph/evidence/EVD - Some model links spanned long distances/EVD E-F4 · Some model links spanned long distances]]; [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass/EVD E-F5 · One-by-One produced more pairs than Single-Pass]]; [[sysrev/dgraph/evidence/EVD - One-by-One kept recall steadier across lengths/EVD E-F6 · One-by-One kept recall steadier across lengths]]; [[sysrev/dgraph/evidence/EVD - Models selected less of the authors’ interpretation/EVD E-F8 · Models selected less of the authors’ interpretation]]; [[sysrev/dgraph/evidence/EVD - Single-Pass usually took less time/EVD E-F11 · Single-Pass usually took less time]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-f42f-7c19-b6a9-e00a0fe4bfaf |
| `draftID` | V-V2 |
| `title` | No specialized reasoning architectures |
| `summary` | No specialized reasoning architectures. The comparison does not establish how models built for long scientific arguments would perform. |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/cvt; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 2363 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |

</details>
