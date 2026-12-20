---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - Bespoke VERISCI checked 36 COVID-19 claims against CORD-19 and returned responses that a medical student judged plausible for most claims (23 of 36)."
evd_tier: primary
evd_tier_reason: "Directly evaluates VERISCI's real-world efficacy verifying COVID-19 claims against the CORD-19 corpus."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - Scientific fact-checking models can verify real-world COVID-19 claims with some success|CLM C-C1 - Scientific fact-checking models can verify real-world COVID-19 claims with some success.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d46-49ad-7a3a-bf7c-bbb3950f0443
draftID: E-F9
title: "Most COVID-19 responses met the plausibility rule"
summary: "Most COVID-19 responses met the plausibility rule. *Primary.* The medical student judged VeriSci’s CORD-19 responses plausible for 23 of 36 claims (Section 6.3, p. 8). The rule required a nonempty evidence set and reasonable rationales and labels for at least half the returned abstracts (Section 6.3, p. 8)."
source: "[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]"
citekey: waddenFactFictionVerifying2020
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/evd"
  - "paper/waddenFactFictionVerifying2020"
  - "appraisal/construct-validity/low-risk"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/not-addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "8"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.85
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M3-H3
tripod_llm_pct: 76pct
taskType: "Claim verification and conclusion judging"
---

## Source

[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]

## Evidence

Bespoke VERISCI checked 36 COVID-19 claims against CORD-19 and returned responses that a medical student judged plausible for most claims (23 of 36).

> "For 23 / 36 claims, the response of VERISCI was deemed plausible by our annotator, demonstrating that VERISCI is able to successfully retrieve and classify evidence in many cases."<span class="cite" data-cite="Wadden et al., 2020, p. 8, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 8
> **Caption:** The quote from Wadden et al., 2020, p. 8, Results, highlighted on the page.
>
> ![[waddenFactFictionVerifying2020-evd-E-F9-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Plausible retrieval, rationale selection, and SUPPORTS/REFUTES classification for real-world COVID-19 claims..
>
> **Outcome measured:** accuracy: Plausible claim verification responses = 23 / 36 claims (PDF page 8).
>
> **Index test (AI system):** VERISCI end-to-end claim verification pipeline (TF-IDF retrieval + RoBERTa-large rationale selector and label predictor)..

### How?

> **Reference test:** Plausibility judgment by one medical student annotator (nonempty retrieval and at least half reasonable rationales and labels)..

### When?

> **Timeframe:** Preprint Oct 2020; CORD-19 (2020), RoBERTa-large (2019); exact CORD-19 snapshot and evaluation dates not reported..

### Who?

> **Population:** 36 expert-written COVID-19 claims verified against the CORD-19 biomedical literature corpus (size not reported)..

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/waddenFactFictionVerifying2020#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Total COVID-19 claims | 36 | claims | 8 |
| Plausible VERISCI responses | 23 | claims | 8 |
| Plausible response fraction | 23 / 36 | claims | 8 |

## Caveats

> [!info] Caveats applying to this evidence

- [[sysrev/dgraph/caveats/CVT - Not for medical decisions|CVT V-V1 - VeriSci is a research prototype and should not be used to make medical decisions.]]: The COVID-19 demonstration does not validate the prototype for medical decisions
- [[sysrev/dgraph/caveats/CVT - Support from an abstract is not overall truth|CVT V-V2 - The benchmark checks whether individual abstracts support claims, not whether the claims hold across the research literature.]]: The COVID-19 demonstration identifies relevant evidence rather than establishing overall truth
- [[sysrev/dgraph/caveats/CVT - Finding evidence is not the same as interpreting it|CVT V-V7 - The verification model does not reliably apply the scientific background knowledge needed to interpret evidence.]]: The COVID-19 examples do not establish that the model can reliably apply domain knowledge

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Scientific fact-checking models can verify real-world COVID-19 claims with some success|CLM C-C1 - Scientific fact-checking models can verify real-world COVID-19 claims with some success.]]: The COVID-19 demonstration provides the evidence for this conclusion


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 05:00 | `pirdot-v1.md` (not in a git repository) | `responses/7a168a651d67.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:10 | `recheck-v3.md` (not in a git repository) | `responses/bf1dc64055c2.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:12 | `adjudicate-v2.md` (not in a git repository) | `responses/b5fb39fcfd57.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/aafd2757c410.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:23 | `draft-nodes-v6.md` (not in a git repository) | `responses/7664ddf93103.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:48 | `draft-nodes-v6.md` (not in a git repository) | `responses/91b1c57f9f79.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:56 | `que-tier-v2.md` (not in a git repository) | `responses/37471d6a2593.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/61efb5ada09b.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/5a609893ccfe.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/f833ddac54ac.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/923b7b664c87.txt` |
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
| `aliases` | EVD - Bespoke VERISCI checked 36 COVID-19 claims against CORD-19 and returned responses that a medical student judged plausible for most claims (23 of 36). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly evaluates VERISCI's real-world efficacy verifying COVID-19 claims against the CORD-19 corpus. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - Scientific fact-checking models can verify real-world COVID-19 claims with some success/CLM C-C1 - Scientific fact-checking models can verify real-world COVID-19 claims with some success.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d46-49ad-7a3a-bf7c-bbb3950f0443 |
| `draftID` | E-F9 |
| `title` | Most COVID-19 responses met the plausibility rule |
| `summary` | Most COVID-19 responses met the plausibility rule. *Primary.* The medical student judged VeriSci’s CORD-19 responses plausible for 23 of 36 claims (Section 6.3, p. 8). The rule required a nonempty evidence set and reasonable rationales and labels for at least half the returned abstracts (Section 6.3, p. 8). |
| `source` | [[sysrev/dgraph/source/waddenFactFictionVerifying2020/Wadden et al. 2020]] |
| `citekey` | waddenFactFictionVerifying2020 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/evd; paper/waddenFactFictionVerifying2020; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 8 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.85 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M3-H3 |
| `tripod_llm_pct` | 76pct |
| `taskType` | Claim verification and conclusion judging |

</details>
