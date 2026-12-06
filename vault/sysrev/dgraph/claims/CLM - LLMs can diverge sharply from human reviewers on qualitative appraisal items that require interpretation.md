---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation."
supports_QUE:
refutes_QUE:
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs appraise the quality of qualitative research reports]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - Which aspects of qualitative research quality can LLMs appraise reliably]]"
  - "[[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How closely do LLM and human assessments of qualitative research quality agree]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d60-d886-76a1-8a6b-61548d9f58d5
draftID: C-C2a
title: "LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation."
summary: "ChatGPT diverged sharply from human reviewers on some judgments that require interpretation, especially design appropriateness, worldview–methodology fit and researcher influence."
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

LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation.

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/shereefdeenPilotStudyGenerative2025|Shereefdeen et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "reflect challenges with applying nuanced, interpretive judgment."<span class="cite" data-cite="Shereefdeen et al., 2025, p. 6, Discussion">1</span>

> [!grounding]- Grounding screenshot: quote, p. 6
> **Caption:** The quote from Shereefdeen et al., 2025, p. 6, Discussion, highlighted on the page.
>
> ![[shereefdeenPilotStudyGenerative2025-clm-C-C2a-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - CASP agreement varied widely across items|EVD E-F1 · CASP agreement varied widely across items]]: The CASP results put the weakest interpretive items in the context of the full checklist
- [[sysrev/dgraph/evidence/EVD - JBI agreement also varied across items|EVD E-F2 · JBI agreement also varied across items]]: The JBI results put the weakest interpretive items in the context of the full checklist
- [[sysrev/dgraph/evidence/EVD - Research design had the lowest CASP match|EVD E-F5 · Research design had the lowest CASP match]]: The research design result tests agreement on an interpretive judgment
- [[sysrev/dgraph/evidence/EVD - Researcher and participant relationships showed low agreement|EVD E-F8 · Researcher and participant relationships showed low agreement]]: The researcher-participant result tests agreement on a context-dependent judgment
- [[sysrev/dgraph/evidence/EVD - Worldview and methodology fit rarely matched|EVD E-F13 · Worldview and methodology fit rarely matched]]: The worldview-methodology result tests agreement on a nuanced question of fit
- [[sysrev/dgraph/evidence/EVD - Design and analysis fit showed limited agreement|EVD E-F16 · Design and analysis fit showed limited agreement]]: The design-analysis result tests how well the model and reviewers aligned on methodological fit
- [[sysrev/dgraph/evidence/EVD - Judgments about researcher influence rarely matched|EVD E-F19 · Judgments about researcher influence rarely matched]]: The researcher influence result tests agreement on a judgment about the research context
- [[sysrev/dgraph/evidence/EVD - ChatGPT more often endorsed the study design|EVD E-F26 · ChatGPT more often endorsed the study design]]: The model mostly used yes for research design, while reviewers mostly used unclear
- [[sysrev/dgraph/evidence/EVD - Relationship ratings differed in how they expressed doubt|EVD E-F29 · Relationship ratings differed in how they expressed doubt]]: The model and reviewers favored different categories for researcher-participant ties
- [[sysrev/dgraph/evidence/EVD - Reviewers and ChatGPT used different worldview ratings|EVD E-F34 · Reviewers and ChatGPT used different worldview ratings]]: The model rarely used no for worldview-method fit, although reviewers always did
- [[sysrev/dgraph/evidence/EVD - ChatGPT more often endorsed design and analysis fit|EVD E-F37 · ChatGPT more often endorsed design and analysis fit]]: The model rated design-analysis fit yes much more often than reviewers
- [[sysrev/dgraph/evidence/EVD - ChatGPT more often marked researcher influence unclear|EVD E-F40 · ChatGPT more often marked researcher influence unclear]]: The model and reviewers favored different categories when judging researcher influence

### Refutes Question(s)

- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q1 - How accurately can LLMs appraise the quality of qualitative research reports]]: The claim identifies interpretive appraisal as a weak point against the human reference
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q2 - Which aspects of qualitative research quality can LLMs appraise reliably]]: The claim identifies judgments requiring interpretation as less dependable
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How closely do LLM and human assessments of qualitative research quality agree]]: The claim identifies where model and human appraisals can diverge sharply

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
| `aliases` | CLM - LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation. |
| `supports_QUE` |  |
| `refutes_QUE` | [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q1 - How accurately can LLMs appraise the quality of qualitative research reports]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q2 - Which aspects of qualitative research quality can LLMs appraise reliably]]; [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor/QUE Q-Q4 - How closely do LLM and human assessments of qualitative research quality agree]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d60-d886-76a1-8a6b-61548d9f58d5 |
| `draftID` | C-C2a |
| `title` | LLMs can diverge sharply from human reviewers on qualitative appraisal items that require interpretation. |
| `summary` | ChatGPT diverged sharply from human reviewers on some judgments that require interpretation, especially design appropriateness, worldview–methodology fit and researcher influence. |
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
