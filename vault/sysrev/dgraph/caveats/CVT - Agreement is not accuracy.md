---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Crude percent agreement does not distinguish observed agreement from agreement expected by chance."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]]"
  - "[[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]]"
  - "[[sysrev/dgraph/evidence/EVD - High agreement on aims reflected uniform ratings|EVD E-F3 · High agreement on aims reflected uniform ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Both sides agreed on research value|EVD E-F12 · Both sides agreed on research value]]"
  - "[[sysrev/dgraph/evidence/EVD - Worldview and methodology fit rarely matched|EVD E-F13 · Worldview and methodology fit rarely matched]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d5e-4cb2-71bd-9cb7-71f18ab49ead
draftID: V-V1
title: "Agreement is not accuracy"
summary: "Agreement is not accuracy. Crude agreement can be high when raters mostly use the same category. Human consensus gives a comparison point, but it does not establish the correct rating."
source: "[[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]"
citekey: shereefdeenPilotStudyGenerative2025
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/cvt"
  - "paper/shereefdeenPilotStudyGenerative2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/high-risk"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/adequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/partial"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/moderate"
page: "3"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 74pct
---

## Source

[[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]

### Caveat

Crude percent agreement does not distinguish observed agreement from agreement expected by chance.

### Supporting Quote

> [!info] Quotes
>
> "This crude measure reflects the proportion of results that agree between the human reviewer and ChatGPT (GPT-5) but does not account for agreement due to chance."<span class="cite" data-cite="Shereefdeen et al., 2025, p. 3, Methods">1</span>

> [!grounding]- Grounding screenshot: quote, p. 3
> **Caption:** The quote from Shereefdeen et al., 2025, p. 3, Methods, highlighted on the page.
>
> ![[shereefdeenPilotStudyGenerative2025-cvt-V-V1-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]]: Crude CASP agreement does not adjust for chance matches
- [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]]: Crude JBI agreement does not adjust for chance matches
- [[sysrev/dgraph/evidence/EVD - High agreement on aims reflected uniform ratings|EVD E-F3 · High agreement on aims reflected uniform ratings]]: Crude agreement on study aims does not adjust for chance matches
- [[sysrev/dgraph/evidence/EVD - Both sides agreed on research value|EVD E-F12 · Both sides agreed on research value]]: Crude agreement on research value does not adjust for chance matches
- [[sysrev/dgraph/evidence/EVD - Worldview and methodology fit rarely matched|EVD E-F13 · Worldview and methodology fit rarely matched]]: Crude agreement on worldview-methodology fit does not adjust for chance matches


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:55 | `pirdot-v1.md` (not in a git repository) | `responses/5b398375db55.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:07 | `recheck-v3.md` (not in a git repository) | `responses/515a541bdeb9.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:09 | `adjudicate-v2.md` (not in a git repository) | `responses/6c5421794b89.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/e2da3c38ca0f.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 07:08 | `draft-nodes-v6.md` (not in a git repository) | `responses/e9c21fab7e4d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:33 | `draft-nodes-v6.md` (not in a git repository) | `responses/8e68ed4c1b41.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/7df0728cf502.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/cf06535a1251.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/e218516e324e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/f53b90a43880.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/dce8ccd86fe9.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:35 | `evd-fix-v1.md` (not in a git repository) | `responses/81505e1eb077.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:37 | `que-tier-v2.md` (not in a git repository) | `responses/467e2152e868.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/dad6c45bc957.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/57037ceed7ec.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:55 | `link-check-v1.md` (not in a git repository) | `responses/2ddd99690143.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 10:56 | `link-check-new-v1.md` (not in a git repository) | `responses/829485bc879a.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o6-h2b (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | CVT - Crude percent agreement does not distinguish observed agreement from agreement expected by chance. |
| `appliesTo` | [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items/EVD E-F1 · CASP agreement varied widely across items]]; [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items/EVD E-F2 · JBI agreement also varied across items]]; [[sysrev/dgraph/evidence/EVD - High agreement on aims reflected uniform ratings/EVD E-F3 · High agreement on aims reflected uniform ratings]]; [[sysrev/dgraph/evidence/EVD - Both sides agreed on research value/EVD E-F12 · Both sides agreed on research value]]; [[sysrev/dgraph/evidence/EVD - Worldview and methodology fit rarely matched/EVD E-F13 · Worldview and methodology fit rarely matched]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d5e-4cb2-71bd-9cb7-71f18ab49ead |
| `draftID` | V-V1 |
| `title` | Agreement is not accuracy |
| `summary` | Agreement is not accuracy. Crude agreement can be high when raters mostly use the same category. Human consensus gives a comparison point, but it does not establish the correct rating. |
| `source` | [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025/Shereefdeen et al. 2025]] |
| `citekey` | shereefdeenPilotStudyGenerative2025 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/cvt; paper/shereefdeenPilotStudyGenerative2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 3 |
| `check_detail_check` | pass (supported; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 74pct |

</details>
