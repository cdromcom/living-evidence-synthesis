---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q4 - How accurately can LLMs judge whether randomized trial reports include the details their guidelines require]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d51-0b1e-7bce-a710-4e4d6c5e7d99
draftID: C-C2a
title: "LLMs judge individual trial reporting details reasonably well with or without a worked example."
summary: "LLMs answered questions about individual trial reporting details better than the most-frequent-answer baseline, even without worked examples. A matched example improved the top score only slightly."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]"
citekey: jiangSPIRITCONSORTELMElementLevelAnnotated2026
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/clm"
  - "paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "19"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L6-M4-H1
tripod_llm_pct: 77pct
---

## Claim

LLMs judge individual trial reporting details reasonably well with or without a worked example.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Experiments show that LLMs can answer fine-grained, multiple-choice questions about RCT reporting with reasonable performance in both zero-shot (F1: 0.822) and one-shot settings (F1: 0.830)."<span class="cite" data-cite="Jiang et al., 2026, p. 19, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 19
> **Caption:** The quote from Jiang et al., 2026, p. 19, Discussion, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-clm-C-C2a-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Default GPT-5 pipeline outscored the baseline|EVD E-F1 · Default GPT-5 pipeline outscored the baseline]]: GPT-5 agreed reasonably well with experts without a worked example
- [[sysrev/dgraph/evidence/EVD - Local Qwen-2.5 scored close to GPT-5|EVD E-F2 · Local Qwen-2.5 scored close to GPT-5]]: Qwen-2.5 provides another zero-shot comparison against expert labels
- [[sysrev/dgraph/evidence/EVD - Most frequent answers scored below both models|EVD E-F3 · Most frequent answers scored below both models]]: The majority-class baseline shows that always choosing the common response scored lower
- [[sysrev/dgraph/evidence/EVD - A matched example offered a small gain|EVD E-F13 · A matched example offered a small gain]]: A single semantically matched example slightly improved the default F1 score

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]: The claim describes how accurately models assess reporting guidelines with and without an example
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q4 - How accurately can LLMs judge whether randomized trial reports include the details their guidelines require]]: The models answered questions about individual reporting details rather than whole checklist items

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Few distinct reports|CVT V-V1 - The corpus drew many judgments from relatively few trial reports, which may limit the variety of reporting patterns it represents.]]
- [[sysrev/dgraph/caveats/CVT - Routine use remains untested|CVT V-V2 - The benchmark does not establish that the automated reporting checks are reliable enough for routine use.]]
- [[sysrev/dgraph/caveats/CVT - Computing demands|CVT V-V3 - Checking each report through many separate questions can make inference computationally demanding.]]
- [[sysrev/dgraph/caveats/CVT - Older checklist versions|CVT V-V4 - The benchmark uses older reporting guidelines and does not fully cover the updated checklists.]]
- [[sysrev/dgraph/caveats/CVT - Figures and tables were not assessed|CVT V-V6 - The automated assessment does not read figures or tables, where trial results may be reported.]]
- [[sysrev/dgraph/caveats/CVT - Small gains from extra prompting|CVT V-V7 - Chain-of-thought prompting adds time and cost for little improvement in reporting judgments.]]
- [[sysrev/dgraph/caveats/CVT - Direct charges omit infrastructure|CVT V-V9 - The reported cost comparison does not include indirect infrastructure expenses such as server hosting.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:51 | `pirdot-v1.md` (not in a git repository) | `responses/331781596bc2.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:02 | `recheck-v3.md` (not in a git repository) | `responses/8049440dd411.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:04 | `adjudicate-v2.md` (not in a git repository) | `responses/1ec8190877dd.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/6e56c6e50ebc.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/a7dfe536a8e0.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:05 | `draft-nodes-v6.md` (not in a git repository) | `responses/c30ccf86dced.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/57bb974fd581.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/e9145a834617.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/7684eed556b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/93dfc5c02ac1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/ed64c9f62428.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/35f772a8b06f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:08 | `evd-fix-v1.md` (not in a git repository) | `responses/27c5559fb3bb.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:09 | `que-tier-v2.md` (not in a git repository) | `responses/6f7d2462d488.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/d347a0420194.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/ce6c7e600827.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/48e4da0f9e5d.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:57 | `link-check-new-v1.md` (not in a git repository) | `responses/4b2ff321ddeb.txt` |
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
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q2 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines/QUE Q-Q4 - How accurately can LLMs judge whether randomized trial reports include the details their guidelines require]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d51-0b1e-7bce-a710-4e4d6c5e7d99 |
| `draftID` | C-C2a |
| `title` | LLMs judge individual trial reporting details reasonably well with or without a worked example. |
| `summary` | LLMs answered questions about individual trial reporting details better than the most-frequent-answer baseline, even without worked examples. A matched example improved the top score only slightly. |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/clm; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 19 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |

</details>
