---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The benchmark used decade-old trials that may not reflect current reporting practices."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - RegCheck found most COMPare trial outcomes|EVD E-F1 · RegCheck found most COMPare trial outcomes]]"
  - "[[sysrev/dgraph/evidence/EVD - Outcome classification was less reliable than extraction|EVD E-F2 · Outcome classification was less reliable than extraction]]"
  - "[[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments|EVD E-F9 · Misreporting checks matched most original judgments]]"
  - "[[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores|EVD E-F11 · Revising the benchmark raised misreporting scores]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d4a-237c-7e4e-a75e-71fb60e81f80
draftID: V-V5
title: "Older trials"
summary: "Older trials. Current research reports may present outcomes differently from the COMPare reports."
source: "[[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]"
citekey: cumminsAutomatingClinicalTrial2026
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/cvt"
  - "paper/cumminsAutomatingClinicalTrial2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/confirmatory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "353"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L3-M7-H1
tripod_llm_pct: 81pct
---

## Source

[[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026|Cummins et al. 2026]]

### Caveat

The benchmark used decade-old trials that may not reflect current reporting practices.

### Supporting Quote

> [!info] Quotes
>
> "First, COMPare, although highly rigorous, was conducted 371 on trials from 10 years ago, and may not necessarily reflect how outcomes are reported 372 and discussed today."<span class="cite" data-cite="Cummins et al., 2026, p. 353, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 353
> **Caption:** The quote from Cummins et al., 2026, p. 353, Discussion, highlighted on the page.
>
> ![[cumminsAutomatingClinicalTrial2026-cvt-V-V5-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - RegCheck found most COMPare trial outcomes|EVD E-F1 · RegCheck found most COMPare trial outcomes]]: Current trial documents may present outcomes differently, limiting transfer of the extraction result
- [[sysrev/dgraph/evidence/EVD - Outcome classification was less reliable than extraction|EVD E-F2 · Outcome classification was less reliable than extraction]]: Current reporting practices may affect how easily outcome categories can be assigned
- [[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments|EVD E-F9 · Misreporting checks matched most original judgments]]: Detection accuracy on older reports may not carry over to current reports
- [[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores|EVD E-F11 · Revising the benchmark raised misreporting scores]]: Adjudication does not address whether the benchmark reflects current reporting practices


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/5181c4fbd116.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/51f4c925510f.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/b333a7a2f407.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/96ccc18dfb06.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/e755be6917e2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:53 | `evd-fix-v1.md` (not in a git repository) | `responses/ec093023505f.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/b29951bfeb97.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/2cda144849d8.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/e8b5d3a05325.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/003b90918470.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/5e35eed8a7e0.txt` |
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
| `aliases` | CVT - The benchmark used decade-old trials that may not reflect current reporting practices. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - RegCheck found most COMPare trial outcomes/EVD E-F1 · RegCheck found most COMPare trial outcomes]]; [[sysrev/dgraph/evidence/EVD - Outcome classification was less reliable than extraction/EVD E-F2 · Outcome classification was less reliable than extraction]]; [[sysrev/dgraph/evidence/EVD - Misreporting checks matched most original judgments/EVD E-F9 · Misreporting checks matched most original judgments]]; [[sysrev/dgraph/evidence/EVD - Revising the benchmark raised misreporting scores/EVD E-F11 · Revising the benchmark raised misreporting scores]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d4a-237c-7e4e-a75e-71fb60e81f80 |
| `draftID` | V-V5 |
| `title` | Older trials |
| `summary` | Older trials. Current research reports may present outcomes differently from the COMPare reports. |
| `source` | [[sysrev/dgraph/source/cumminsAutomatingClinicalTrial2026/Cummins et al. 2026]] |
| `citekey` | cumminsAutomatingClinicalTrial2026 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/cvt; paper/cumminsAutomatingClinicalTrial2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/confirmatory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 353 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L3-M7-H1 |
| `tripod_llm_pct` | 81pct |

</details>
