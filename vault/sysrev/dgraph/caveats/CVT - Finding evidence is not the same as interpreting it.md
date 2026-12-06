---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The verification model does not reliably apply the scientific background knowledge needed to interpret evidence."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Given gold abstracts, VeriSci selected evidence better|EVD E-F6 · Given gold abstracts, VeriSci selected evidence better]]"
  - "[[sysrev/dgraph/evidence/EVD - With open search, sentence scores remained low|EVD E-F8 · With open search, sentence scores remained low]]"
  - "[[sysrev/dgraph/evidence/EVD - Most COVID-19 responses met the plausibility rule|EVD E-F9 · Most COVID-19 responses met the plausibility rule]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d46-6d58-7dc8-ad58-4ebc320661ee
draftID: V-V7
title: "Finding evidence is not the same as interpreting it"
summary: "Finding evidence is not the same as interpreting it. The error analysis showed that VeriSci could retrieve the right abstract and still miss the scientific reasoning needed to judge the claim."
source: "[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]"
citekey: waddenFactFictionVerifying2020
run_id: 2026-12-05_o3-e4b-h1a
tags:
  - "dg/cvt"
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

## Source

[[sysrev/dgraph/source/waddenFactFictionVerifying2020|Wadden et al. 2020]]

### Caveat

The verification model does not reliably apply the scientific background knowledge needed to interpret evidence.

### Supporting Quote

> [!info] Quotes
>
> "Scientific claim verification presents a number of promising avenues for research on models capable of incorporating background information, reasoning about scientific processes, and assessing the strength and provenance of various evidence sources."<span class="cite" data-cite="Wadden et al., 2020, p. 9, Conclusion and future work">1</span>

> [!grounding]- Grounding screenshot: quote, p. 9
> **Caption:** The quote from Wadden et al., 2020, p. 9, Conclusion and future work, highlighted on the page.
>
> ![[waddenFactFictionVerifying2020-cvt-V-V7-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Given gold abstracts, VeriSci selected evidence better|EVD E-F6 · Given gold abstracts, VeriSci selected evidence better]]: Providing the abstract does not resolve gaps in the knowledge needed to interpret it
- [[sysrev/dgraph/evidence/EVD - With open search, sentence scores remained low|EVD E-F8 · With open search, sentence scores remained low]]: Finding a relevant abstract does not ensure the model can interpret its evidence
- [[sysrev/dgraph/evidence/EVD - Most COVID-19 responses met the plausibility rule|EVD E-F9 · Most COVID-19 responses met the plausibility rule]]: The COVID-19 examples do not establish that the model can reliably apply domain knowledge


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
| `aliases` | CVT - The verification model does not reliably apply the scientific background knowledge needed to interpret evidence. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - Given gold abstracts, VeriSci selected evidence better/EVD E-F6 · Given gold abstracts, VeriSci selected evidence better]]; [[sysrev/dgraph/evidence/EVD - With open search, sentence scores remained low/EVD E-F8 · With open search, sentence scores remained low]]; [[sysrev/dgraph/evidence/EVD - Most COVID-19 responses met the plausibility rule/EVD E-F9 · Most COVID-19 responses met the plausibility rule]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d46-6d58-7dc8-ad58-4ebc320661ee |
| `draftID` | V-V7 |
| `title` | Finding evidence is not the same as interpreting it |
| `summary` | Finding evidence is not the same as interpreting it. The error analysis showed that VeriSci could retrieve the right abstract and still miss the scientific reasoning needed to judge the claim. |
| `source` | [[sysrev/dgraph/source/waddenFactFictionVerifying2020/Wadden et al. 2020]] |
| `citekey` | waddenFactFictionVerifying2020 |
| `run_id` | 2026-12-05_o3-e4b-h1a |
| `tags` | dg/cvt; paper/waddenFactFictionVerifying2020; appraisal/construct-validity/low-risk; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/not-addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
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
