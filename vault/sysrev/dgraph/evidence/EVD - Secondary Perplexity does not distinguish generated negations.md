---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-2 scored original biomedical SCitance citation sentences and GPT-3.5-generated negations, and a two-tailed t-test found no significant difference in their perplexity distributions (t = 0.727; p = 0.468)."
evd_tier: secondary
evd_tier_reason: "Tests for lexical distribution bias in automatically generated negations used to construct SCitance."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]"
  - "[[sysrev/dgraph/claims/CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences|CLM C-C5 - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3a-e085-72e3-9a86-f8614ee10e3a
draftID: E-F17
title: "Secondary: Perplexity does not distinguish generated negations"
summary: "Secondary: Perplexity does not distinguish generated negations. A two-tailed t-test comparing generated negations with original citation sentences found no statistically significant difference in perplexity: t = 0.727 and p = 0.468 (Appendix C, p. 274). This test does not rule out other wording cues."
source: "[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]"
citekey: alvarezZeroShotScientificClaim2024
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/evd"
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
  - "task/claim-verification-and-conclusion-judging"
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
page: "6"
check_detail_check: "pass (supported, supported, supported; by another model)"
check_decision_model_score: 0.91
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M5-H4
tripod_llm_pct: 57pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024|Alvarez et al. 2024]]

## Evidence

GPT-2 scored original biomedical SCitance citation sentences and GPT-3.5-generated negations, and a two-tailed t-test found no significant difference in their perplexity distributions (t = 0.727; p = 0.468).

> "We conduct an independent two-tailed T-test and find that any difference between the two perplexity distributions (Figure 1) is not statistically significant (t = 0.727; p = 0.468)."<span class="cite" data-cite="Alvarez et al., 2024, p. 6, Appendix C">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Alvarez et al., 2024, p. 6, Appendix C, highlighted on the page.
>
> ![[alvarezZeroShotScientificClaim2024-evd-E-F17-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Lexical distribution difference / lexical bias between original citances and generated negations.
>
> **Outcome measured:** Not reported.
>
> **Index test (AI system):** GPT-3.5 (text-davinci-003) automatic citance negation evaluated via GPT-2 (Radford et al., 2019) perplexity scores.

### How?

> **Reference test:** Original unmodified SCitance citances.

### When?

> **Timeframe:** Experiment dates not reported; text-davinci-003 (deprecated), GPT-2 (2019), published August 2024.

### Who?

> **Population:** Original citances and automatically generated negations in SCitance (exact split or count used not explicitly stated).

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Independent two-tailed t-statistic for perplexity difference | 0.727 | t-statistic | 6 |
| p-value for perplexity difference | 0.468 | p-value | 6 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - The negation generator was retired|CVT V-V6 - The retirement of text-davinci-003 makes the SCitance negation generation step harder to reproduce.]]: Repeating the comparison with newly generated negations would require the retired model

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data|CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]: The perplexity test did not detect a wording difference between originals and generated negations
- [[sysrev/dgraph/claims/CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences|CLM C-C5 - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.]]: The perplexity test did not detect a difference between generated negations and original sentences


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
| `aliases` | EVD - GPT-2 scored original biomedical SCitance citation sentences and GPT-3.5-generated negations, and a two-tailed t-test found no significant difference in their perplexity distributions (t = 0.727; p = 0.468). |
| `evd_tier` | secondary |
| `evd_tier_reason` | Tests for lexical distribution bias in automatically generated negations used to construct SCitance. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data/CLM C-C2 - Citation sentences with generated counterexamples can reduce the need for hand-labeled verification data.]]; [[sysrev/dgraph/claims/CLM - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences/CLM C-C5 - Generated negations do not appear to give LLMs strong shortcuts for verifying citation sentences.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3a-e085-72e3-9a86-f8614ee10e3a |
| `draftID` | E-F17 |
| `title` | Secondary: Perplexity does not distinguish generated negations |
| `summary` | Secondary: Perplexity does not distinguish generated negations. A two-tailed t-test comparing generated negations with original citation sentences found no statistically significant difference in perplexity: t = 0.727 and p = 0.468 (Appendix C, p. 274). This test does not rule out other wording cues. |
| `source` | [[sysrev/dgraph/source/alvarezZeroShotScientificClaim2024/Alvarez et al. 2024]] |
| `citekey` | alvarezZeroShotScientificClaim2024 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/evd; paper/alvarezZeroShotScientificClaim2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/partial; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 6 |
| `check_detail_check` | pass (supported, supported, supported; by another model) |
| `check_decision_model_score` | 0.91 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M5-H4 |
| `tripod_llm_pct` | 57pct |
| `taskType` | Claim verification and conclusion judging |

</details>
