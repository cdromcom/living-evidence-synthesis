---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Gemini-2.5-pro quoted 7 medical prediction model research reports for correctly identified TRIPOD items; human review accepted more quotes than automatic matching did (80-97% vs. 21-73% across 9 assessments)."
evd_tier: primary
evd_tier_reason: "Directly measures Gemini-2.5-pro's supporting text quote correctness under both automatic and manual evaluation."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment|CLM C-C4 - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d54-c25c-7f2d-8007-1cb1e50583c8
draftID: E-F7
title: "Human review accepted more supporting quotes"
summary: "Human review accepted more supporting quotes. For correctly identified TRIPOD subitems, reviewers accepted 80% to 97% of Gemini-2.5-pro quotes, versus 21% to 73% by automatic matching (Section 3.2, p. 4). This comparison covered 9 assessments of 7 reports with reference quotes (Table 2, p. 7)."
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
page: "4"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "flagged: caps_ok; numbers not on the extraction card: -73, -97"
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

Gemini-2.5-pro quoted 7 medical prediction model research reports for correctly identified TRIPOD items; human review accepted more quotes than automatic matching did (80-97% vs. 21-73% across 9 assessments).

> "Furthermore, manual evaluation of the best performing LLM in terms of scoring, Gemini-2.5-pro, showed that 80% to 97% of the quotes were actually correct across papers as opposed to 21% to 73% assigned as correct by automatic evaluation."<span class="cite" data-cite="Spiero et al., 2026, p. 4, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 4
> **Caption:** The quote from Spiero et al., 2026, p. 4, Results, highlighted on the page.
>
> ![[spieroUsingLargeLanguage2026-evd-E-F7-quote.png]]


> [!grounding]- Grounding screenshot: Table 2, p. 7
> **Caption:** Table 2 of Spiero et al. 2026, the table that the numbers come from.
>
> ![[spieroUsingLargeLanguage2026-src-table2-p7.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Correctness of retrieved supporting text quotes for correctly classified 'reported' TRIPOD subitems.
>
> **Outcome measured:** accuracy: Minimum automatic quote correctness = 0.21 proportion (PDF page 7); accuracy: Maximum automatic quote correctness = 0.73 proportion (PDF page 7); accuracy: Minimum manual quote correctness = 0.80 proportion (PDF page 7); accuracy: Maximum manual quote correctness = 0.97 proportion (PDF page 7).
>
> **Index test (AI system):** Gemini-2.5-pro (API) prompted per section with an unoptimized 519-word prompt to extract supporting quotes for 'reported' TRIPOD subitems.

### How?

> **Reference test:** Manual reference text quotes compared automatically (exact/substring match) and manually (content comparison for non-exact matches).

### When?

> **Timeframe:** Run dates and exact model version dates not reported; uses 2015 TRIPOD, 2018 review dataset; published May 2026.

### Who?

> **Population:** 7 open-access medical prediction model papers (9 study-type assessments with reference text quotes); paper years not reported.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/spieroUsingLargeLanguage2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Number of assessments in Table 2 | 9 | assessments | 7 |
| Number of papers with reference quotes | 7 | papers | 3 |
| Minimum applicable subitems | 19 | subitems | 7 |
| Maximum applicable subitems | 50 | subitems | 7 |
| Minimum automatic quote correctness (proportion) | 0.21 | proportion | 7 |
| Maximum automatic quote correctness (proportion) | 0.73 | proportion | 7 |
| Minimum automatic quote correctness (%) | 21% | % | 4 |
| Maximum automatic quote correctness (%) | 73% | % | 4 |
| Minimum manual quote correctness (proportion) | 0.80 | proportion | 7 |
| Maximum manual quote correctness (proportion) | 0.97 | proportion | 7 |
| Minimum manual quote correctness (%) | 80% | % | 4 |
| Maximum manual quote correctness (%) | 97% | % | 4 |

## Caveats

> [!info] Caveats applying to this evidence

#### Report sample

- [[sysrev/dgraph/caveats/CVT - Convenience sample|CVT V-V1 - The benchmark used a convenience sample of open-access medical prediction model reports from a prior systematic review.]]: Quote retrieval may work differently outside this convenience sample

- [[sysrev/dgraph/caveats/CVT - Possible prior exposure|CVT V-V2 - The open-access reports may have been in the models' pretraining data.]]: Prior exposure to the reports may have affected quote retrieval

#### Reference and evaluation

- [[sysrev/dgraph/caveats/CVT - Older checklist|CVT V-V3 - The benchmark used the 2015 TRIPOD checklist rather than TRIPOD+AI because reference scores were only available for the older version.]]: The quote check covered items from the older checklist only

- [[sysrev/dgraph/caveats/CVT - Few reference quotes|CVT V-V4 - Reference quotes were available for only 7 reports.]]: The quote correctness results cover only the small subset with reference quotes

- [[sysrev/dgraph/caveats/CVT - No preset standard for acceptable scores|CVT V-V6 - The study did not set a threshold for acceptable LLM performance before the benchmark.]]: No preset threshold showed whether quote retrieval was good enough for use

#### Model input constraints

- [[sysrev/dgraph/caveats/CVT - Incomplete access to reporting details|CVT V-V5 - The models could not read tables, figures, or supplementary files that might contain relevant reporting details.]]: The model could not retrieve supporting text from material it could not read

- [[sysrev/dgraph/caveats/CVT - Prompt not optimized|CVT V-V7 - The benchmark used an unoptimized prompt with brief TRIPOD item descriptions.]]: Quote retrieval may differ with prompts that explain the items in more detail

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment|CLM C-C4 - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment.]]: Human review found that some quotes did not adequately support checklist judgments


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
| `aliases` | EVD - Gemini-2.5-pro quoted 7 medical prediction model research reports for correctly identified TRIPOD items; human review accepted more quotes than automatic matching did (80-97% vs. 21-73% across 9 assessments). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures Gemini-2.5-pro's supporting text quote correctness under both automatic and manual evaluation. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment/CLM C-C4 - LLMs can assist with reporting checklist scoring but are not reliable enough to replace human judgment.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d54-c25c-7f2d-8007-1cb1e50583c8 |
| `draftID` | E-F7 |
| `title` | Human review accepted more supporting quotes |
| `summary` | Human review accepted more supporting quotes. For correctly identified TRIPOD subitems, reviewers accepted 80% to 97% of Gemini-2.5-pro quotes, versus 21% to 73% by automatic matching (Section 3.2, p. 4). This comparison covered 9 assessments of 7 reports with reference quotes (Table 2, p. 7). |
| `source` | [[sysrev/dgraph/source/spieroUsingLargeLanguage2026/Spiero et al. 2026]] |
| `citekey` | spieroUsingLargeLanguage2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/spieroUsingLargeLanguage2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/not-addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/unresolved; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 4 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | flagged: caps_ok; numbers not on the extraction card: -73, -97 |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M8-H1 |
| `tripod_llm_pct` | 68pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
