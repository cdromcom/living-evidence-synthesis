---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal."
supports_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs appraise the quality of qualitative research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - Which aspects of qualitative research quality can LLMs appraise reliably]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How closely do LLM and human assessments of qualitative research quality agree]]"
refutes_QUE:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d60-d1ea-7206-a8cb-f7a2de807616
draftID: C-C1
title: "LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal."
summary: "ChatGPT often matched human reviewers on clearly reported features. Participant voices showed close agreement even after chance adjustment, while study aims showed high crude agreement but no agreement beyond chance."
source: "[[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]"
citekey: shereefdeenPilotStudyGenerative2025
run_id: 2026-12-05_o6-h2b
tags:
  - "dg/clm"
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
page: "6"
check_detail_check: "minor (supported, partly; by another model)"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M6-H4
tripod_llm_pct: 74pct
---

## Claim

LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our findings demonstrate that ChatGPT (GPT-5) makes sound decisions when identifying simpler, descriptive components."<span class="cite" data-cite="Shereefdeen et al., 2025, p. 6, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Shereefdeen et al., 2025, p. 6, Discussion, highlighted on the page.
>
> ![[shereefdeenPilotStudyGenerative2025-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]]: The CASP results give context for the relative strength on descriptive items
- [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]]: The JBI results give context for the relative strength on descriptive items
- [[sysrev/dgraph/evidence/EVD - High agreement on aims reflected uniform ratings|EVD E-F3 · High agreement on aims reflected uniform ratings]]: The study aims result tests a simple reporting judgment
- [[sysrev/dgraph/evidence/EVD - CASP ethics ratings showed moderate adjusted agreement|EVD E-F9 · CASP ethics ratings showed moderate adjusted agreement]]: The ethics result tests alignment on a reporting-related item
- [[sysrev/dgraph/evidence/EVD - Both sides agreed on research value|EVD E-F12 · Both sides agreed on research value]]: The research value result shows alignment on a descriptive item
- [[sysrev/dgraph/evidence/EVD - Participant voice ratings showed close agreement|EVD E-F20 · Participant voice ratings showed close agreement]]: The participant voices result tests whether the model and reviewers recognized the same reporting feature
- [[sysrev/dgraph/evidence/EVD - ChatGPT marked every study aim clear|EVD E-F24 · ChatGPT marked every study aim clear]]: The model and human reviewers nearly always marked study aims yes
- [[sysrev/dgraph/evidence/EVD - Equal ethics totals hid differences in ratings|EVD E-F30 · Equal ethics totals hid differences in ratings]]: Both sides used yes equally often for ethics, though their other ratings differed
- [[sysrev/dgraph/evidence/EVD - Both sides marked every report valuable|EVD E-F33 · Both sides marked every report valuable]]: Both sides rated research value yes for every report
- [[sysrev/dgraph/evidence/EVD - Participant voice ratings had equal positive totals|EVD E-F41 · Participant voice ratings had equal positive totals]]: Both sides marked participant voices yes equally often, though the other category totals differed
- [[sysrev/dgraph/evidence/EVD - ChatGPT more often marked ethical approval present|EVD E-F42 · ChatGPT more often marked ethical approval present]]: Both sides mostly rated ethical approval yes
- [[sysrev/dgraph/evidence/EVD - Conclusion ratings nearly matched without adjusted agreement|EVD E-F43 · Conclusion ratings nearly matched without adjusted agreement]]: The model differed from the unanimous human ratings on only one conclusion item

### Refuting Evidence

> [!info] EVDs from the cited paper that count against this claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Ethical approval matched more often than kappa suggests|EVD E-F21 · Ethical approval matched more often than kappa suggests]]: The ethical approval result tests a concrete reporting feature

### Supports Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs appraise the quality of qualitative research reports]]: The claim identifies simpler reporting judgments as a relative strength
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - Which aspects of qualitative research quality can LLMs appraise reliably]]: The claim identifies the kind of appraisal item where alignment is more plausible
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How closely do LLM and human assessments of qualitative research quality agree]]: The claim describes close agreement on simpler reporting items

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Agreement is not accuracy|CVT V-V1 - Crude percent agreement does not distinguish observed agreement from agreement expected by chance.]]
- [[sysrev/dgraph/caveats/CVT - Only one model in the main benchmark|CVT V-V2 - The main benchmark evaluated only ChatGPT (GPT-5), so its agreement results may not generalize to other LLMs.]]
- [[sysrev/dgraph/caveats/CVT - Reasons were not checked|CVT V-V3 - The authors did not evaluate the quality of the model’s written reasons for its ratings.]]
- [[sysrev/dgraph/caveats/CVT - The sample came from one review topic|CVT V-V4 - The pilot drew its small sample from one review of AI in healthcare, limiting generalization to other topics.]]
- [[sysrev/dgraph/caveats/CVT - Fixed response options can hide nuance|CVT V-V5 - The fixed response options on qualitative appraisal checklists may limit how models express context-dependent judgments.]]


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
| `TruthValue` | 0.5 |
| `aliases` | CLM - LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal. |
| `supports_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs appraise the quality of qualitative research reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - Which aspects of qualitative research quality can LLMs appraise reliably]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q4 - How closely do LLM and human assessments of qualitative research quality agree]] |
| `refutes_QUE` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d60-d1ea-7206-a8cb-f7a2de807616 |
| `draftID` | C-C1 |
| `title` | LLMs can align closely with human reviewers on simpler reporting items in qualitative appraisal. |
| `summary` | ChatGPT often matched human reviewers on clearly reported features. Participant voices showed close agreement even after chance adjustment, while study aims showed high crude agreement but no agreement beyond chance. |
| `source` | [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025/Shereefdeen et al. 2025]] |
| `citekey` | shereefdeenPilotStudyGenerative2025 |
| `run_id` | 2026-12-05_o6-h2b |
| `tags` | dg/clm; paper/shereefdeenPilotStudyGenerative2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/high-risk; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial |
| `page` | 6 |
| `check_detail_check` | minor (supported, partly; by another model) |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M6-H4 |
| `tripod_llm_pct` | 74pct |

</details>
