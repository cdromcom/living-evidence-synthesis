---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Scientific fact-checking models can verify real-world COVID-19 claims with some success."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports|QUE Q-Q2 - How accurately can models verify scientific claims against research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can models verify COVID-19 scientific claims against research reports|QUE Q-Q5 - How accurately can models verify COVID-19 scientific claims against research reports]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d46-57ec-7fda-86d9-fb658719d211
draftID: C-C1
title: "Scientific fact-checking models can verify real-world COVID-19 claims with some success."
summary: "VeriSci found and classified plausible evidence for most claims in the small COVID-19 demonstration. That supports its use as a way to surface evidence for review, not as a way to settle a claim."
source: "[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]"
citekey: waddenFactFictionVerifying2020
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/clm"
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
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "9"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L5-M3-H3
tripod_llm_pct: 76pct
---

## Claim

Scientific fact-checking models can verify real-world COVID-19 claims with some success.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our results indicate that it is possible to train models for scientific fact-checking and deploy them with reasonable efficacy on real-world claims related to COVID-19."<span class="cite" data-cite="Wadden et al., 2020, p. 9, Conclusion and future work">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Wadden et al., 2020, p. 9, Conclusion and future work, highlighted on the page.
>
> ![[waddenFactFictionVerifying2020-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Most COVID-19 responses met the plausibility rule|EVD E-F9 · Most COVID-19 responses met the plausibility rule]]: The COVID-19 demonstration provides the evidence for this conclusion

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports|QUE Q-Q2 - How accurately can models verify scientific claims against research reports]]: The claim reports some success at checking COVID-19 claims against research evidence
- [[sysrev/dgraph/questions/QUE - How accurately can models verify COVID-19 scientific claims against research reports|QUE Q-Q5 - How accurately can models verify COVID-19 scientific claims against research reports]]: The claim describes what the model could do with expert-written claims in the demonstration

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Not for medical decisions|CVT V-V1 - VeriSci is a research prototype and should not be used to make medical decisions.]]
- [[sysrev/dgraph/caveats/CVT - Support from an abstract is not overall truth|CVT V-V2 - The benchmark checks whether individual abstracts support claims, not whether the claims hold across the research literature.]]
- [[sysrev/dgraph/caveats/CVT - Finding evidence is not the same as interpreting it|CVT V-V7 - The verification model does not reliably apply the scientific background knowledge needed to interpret evidence.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - Scientific fact-checking models can verify real-world COVID-19 claims with some success. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can models verify scientific claims against research reports/QUE Q-Q2 - How accurately can models verify scientific claims against research reports]]; [[sysrev/dgraph/questions/QUE - How accurately can models verify COVID-19 scientific claims against research reports/QUE Q-Q5 - How accurately can models verify COVID-19 scientific claims against research reports]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d46-57ec-7fda-86d9-fb658719d211 |
| `draftID` | C-C1 |
| `title` | Scientific fact-checking models can verify real-world COVID-19 claims with some success. |
| `summary` | VeriSci found and classified plausible evidence for most claims in the small COVID-19 demonstration. That supports its use as a way to surface evidence for review, not as a way to settle a claim. |
| `source` | [[sysrev/dgraph/source/waddenFactFictionVerifying2020/Wadden et al. 2020]] |
| `citekey` | waddenFactFictionVerifying2020 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/clm; paper/waddenFactFictionVerifying2020; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 9 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L5-M3-H3 |
| `tripod_llm_pct` | 76pct |

</details>
