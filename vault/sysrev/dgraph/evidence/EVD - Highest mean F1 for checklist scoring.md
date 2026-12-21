---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini-2.5-pro checked 70 medical prediction model research reports from a systematic review for TRIPOD adherence and scored highest against human ratings (mean F1 score 0.74; median 0.80, IQR 0.66-0.91)."
evd_tier: primary
evd_tier_reason: "Directly measures Gemini-2.5-pro's score correctness on the TRIPOD checklist against the manual reference standard."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing|CLM C-C1 - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment|CLM C-C4 - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs show similar reporting checklist performance across some study designs|CLM C-C5 - LLMs show similar reporting checklist performance across some study designs.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d54-c07a-72aa-a727-3f49098512c4
draftID: E-F1
title: "Highest mean F1 for checklist scoring"
summary: "Highest mean F1 for checklist scoring. F1 combines sensitivity, the share of reported items found, and precision, the share of reported labels that were correct (Section 2.5.2, p. 3). Against reviewer ratings, Gemini-2.5-pro had the highest mean TRIPOD F1, 0.74, versus 0.58 for random guessing (Table 1, p. 6). Its mean sensitivity was 0.77 and mean precision was 0.73 on the same task (Table 1, p. ..."
source: "[[sysrev/dgraph/source/spieroUsingLargeLanguage2026|Spiero et al. 2026]]"
citekey: spieroUsingLargeLanguage2026
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
  - "paper/spieroUsingLargeLanguage2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/not-addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/unresolved"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/level-1-disclosed"
  - "top/study-protocol/level-1-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.82
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: -0.91"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M8-H1
tripod_llm_pct: 68pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/spieroUsingLargeLanguage2026|Spiero et al. 2026]]

## Evidence

Gemini-2.5-pro checked 70 medical prediction model research reports from a systematic review for TRIPOD adherence and scored highest against human ratings (mean F1 score 0.74; median 0.80, IQR 0.66-0.91).

> "Gemini-2.5-pro 0.77 (0.00–1.00) 0.90 (0.66–0.95) 0.73 (0.00–1.00) 0.78 (0.61–0.93) 0.74 (0.00–1.00) 0.80 (0.66–0.91)"<span class="cite" data-cite="Spiero et al., 2026, p. 6, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Spiero et al., 2026, p. 6, Results, highlighted on the page.
>
> ![[spieroUsingLargeLanguage2026-evd-E-F1-quote.png]]


> [!grounding]- Grounding screenshot: Table 1, p. 6
> **Caption:** Table 1 of Spiero et al. 2026, the table that the numbers come from.
>
> ![[spieroUsingLargeLanguage2026-src-table1-p6.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Presence ('reported' vs 'not reported') of each applicable 2015 TRIPOD checklist subitem.
>
> **Outcome measured:** accuracy: Mean F1-score = 0.74 score (PDF page 6); accuracy: Median F1-score = 0.80 score (PDF page 6); accuracy: Mean sensitivity = 0.77 score (PDF page 6); accuracy: Median sensitivity = 0.90 score (PDF page 6); accuracy: Mean precision = 0.73 score (PDF page 6); accuracy: Median precision = 0.78 score (PDF page 6).
>
> **Index test (AI system):** Gemini-2.5-pro (API) prompted per manuscript section with an unoptimized 519-word prompt (5 abstract examples) to score applicable TRIPOD subitems.

### How?

> **Reference test:** Manual double-reviewer TRIPOD checklist scores from a previously published systematic review (excluding NA subitems).

### When?

> **Timeframe:** Run dates and exact model version dates not reported; uses 2015 TRIPOD, 2018 review dataset, Python 3.14; published May 2026.

### Who?

> **Population:** 70 open-access medical prediction model papers (89 assessments across 93 TRIPOD subitems) from a prior systematic review; paper years not reported.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/spieroUsingLargeLanguage2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of assessments | 89 | assessments | 6 |
| Number of papers | 70 | papers | 6 |
| Mean F1-score | 0.74 | score | 6 |
| F1-score range | 0.00–1.00 | score | 6 |
| Median F1-score | 0.80 | score | 6 |
| F1-score IQR | 0.66–0.91 | score | 6 |
| Mean sensitivity | 0.77 | score | 6 |
| Sensitivity range | 0.00–1.00 | score | 6 |
| Median sensitivity | 0.90 | score | 6 |
| Sensitivity IQR | 0.66–0.95 | score | 6 |
| Mean precision | 0.73 | score | 6 |
| Precision range | 0.00–1.00 | score | 6 |
| Median precision | 0.78 | score | 6 |
| Precision IQR | 0.61–0.93 | score | 6 |

## Caveats

> [!info] Caveats applying to this evidence

#### Sample and input data

- [[sysrev/dgraph/caveats/CVT - Convenience sample|CVT V-V1 - The benchmark used a convenience sample of open-access medical prediction model reports from a prior systematic review.]]: The checklist scores may not generalize beyond this convenience sample

- [[sysrev/dgraph/caveats/CVT - Possible prior exposure|CVT V-V2 - The open-access reports may have been in the models' pretraining data.]]: Prior exposure to the reports may have affected checklist scoring

- [[sysrev/dgraph/caveats/CVT - Incomplete access to reporting details|CVT V-V5 - The models could not read tables, figures, or supplementary files that might contain relevant reporting details.]]: The model could miss items reported only in material it could not read

#### Benchmark design choices

- [[sysrev/dgraph/caveats/CVT - Older checklist|CVT V-V3 - The benchmark used the 2015 TRIPOD checklist rather than TRIPOD+AI because reference scores were only available for the older version.]]: The scoring result does not establish performance on the updated checklist

- [[sysrev/dgraph/caveats/CVT - No preset standard for acceptable scores|CVT V-V6 - The study did not set a threshold for acceptable LLM performance before the benchmark.]]: No preset threshold showed whether checklist scoring was good enough for use

- [[sysrev/dgraph/caveats/CVT - Prompt not optimized|CVT V-V7 - The benchmark used an unoptimized prompt with brief TRIPOD item descriptions.]]: Checklist scoring may differ with prompts that explain the items in more detail

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing|CLM C-C1 - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing.]]: This model matched reviewer checklist scores better than the prevalence-based random baseline
- [[sysrev/dgraph/claims/CLM - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment|CLM C-C4 - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment.]]: The model still made checklist scoring errors when compared with human reviewers
- [[sysrev/dgraph/claims/CLM - LLMs show similar reporting checklist performance across some study designs|CLM C-C5 - LLMs show similar reporting checklist performance across some study designs.]]: This score provides one point of comparison with earlier work on trial reporting


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/b892a51900b1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/0e9c7d2275ee.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/ca88452fc601.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/0df3a7f3acd7.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/05de59129550.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/0933e3805726.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/4b3c9889f065.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/ead9eb7c5e9c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/faf54ff4a77c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/87e683a572ca.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/86532413d2f4.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/fa30388ebe15.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/073e228ccbe0.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/dbd1fe3ba858.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/01012fe9578f.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/7b2642a079e0.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/f0948953d766.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/cb23b8f90e61.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o4-h1b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | EVD - Gemini-2.5-pro checked 70 medical prediction model research reports from a systematic review for TRIPOD adherence and scored highest against human ratings (mean F1 score 0.74; median 0.80, IQR 0.66-0.91). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures Gemini-2.5-pro's score correctness on the TRIPOD checklist against the manual reference standard. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing/CLM C-C1 - Some LLMs score reporting checklist items substantially better than prevalence-based random guessing.]]; [[sysrev/dgraph/claims/CLM - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment/CLM C-C4 - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment.]]; [[sysrev/dgraph/claims/CLM - LLMs show similar reporting checklist performance across some study designs/CLM C-C5 - LLMs show similar reporting checklist performance across some study designs.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d54-c07a-72aa-a727-3f49098512c4 |
| `draftID` | E-F1 |
| `title` | Highest mean F1 for checklist scoring |
| `summary` | Highest mean F1 for checklist scoring. F1 combines sensitivity, the share of reported items found, and precision, the share of reported labels that were correct (Section 2.5.2, p. 3). Against reviewer ratings, Gemini-2.5-pro had the highest mean TRIPOD F1, 0.74, versus 0.58 for random guessing (Table 1, p. 6). Its mean sensitivity was 0.77 and mean precision was 0.73 on the same task (Table 1, p. ... |
| `source` | [[sysrev/dgraph/source/spieroUsingLargeLanguage2026/Spiero et al. 2026]] |
| `citekey` | spieroUsingLargeLanguage2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/spieroUsingLargeLanguage2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.82 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -0.91 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M8-H1 |
| `tripod_llm_pct` | 68pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
