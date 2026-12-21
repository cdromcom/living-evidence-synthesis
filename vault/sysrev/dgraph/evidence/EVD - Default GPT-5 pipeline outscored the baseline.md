---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "EVD - GPT-5 zero-shot evaluated reporting completeness in 40 randomized trial research reports from SPIRIT-CONSORT-TM against expert ratings (F1 score 0.822; accuracy 0.852; Gwet's AC1 0.796; 2.35 minutes and 1.45 USD per report)."
evd_tier: primary
evd_tier_reason: "Directly measures the performance, speed, and cost of the primary automated GPT-5 pipeline on element-level reporting assessment."
supports_CLM:
  - "[[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]"
  - "[[sysrev/dgraph/claims/CLM - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting|CLM C-C2b - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting.]]"
  - "[[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence|CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]"
  - "[[sysrev/dgraph/claims/CLM - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting|CLM C-C4b - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting.]]"
  - "[[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]"
refutes_CLM:
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d50-f7d4-7a39-8067-5d1de5e595f7
draftID: E-F1
title: "Default GPT-5 pipeline outscored the baseline"
summary: "Default GPT-5 pipeline outscored the baseline. Primary. On 119 reporting questions, GPT-5 with automated retrieval and no worked examples scored 0.822 F1, 0.852 accuracy, and 0.796 Gwet’s AC1 against expert labels (Table 3, pp. 15–16). Its reporting checks took 2.35 minutes and cost $1.45 in API charges per report (Table 3, p. 15)."
source: "[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]"
citekey: jiangSPIRITCONSORTELMElementLevelAnnotated2026
run_id: 2026-12-05_o4-h1b
tags:
  - "dg/evd"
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
  - "task/reporting-guideline-adherence-and-misreporting"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/partial"
  - "tripod-llm/compliance/high"
page: "15"
check_detail_check: "pass (supported, supported; by another model)"
check_decision_model_score: 0.92
check_writing_rules: "flagged: caps_ok"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L6-M4-H1
tripod_llm_pct: 77pct
taskType: "Reporting-guideline adherence and misreporting"
---

## Source

[[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026|Jiang et al. 2026]]

## Evidence

GPT-5 zero-shot evaluated reporting completeness in 40 randomized trial research reports from SPIRIT-CONSORT-TM against expert ratings (F1 score 0.822; accuracy 0.852; Gwet's AC1 0.796; 2.35 minutes and 1.45 USD per report).

> "GPT-5 (gpt-5-chat-latest) 0.822 (0.794–0.847) 0.852 (0.826–0.876) 0.796 (0.76–0.829) 2.35 1.45"<span class="cite" data-cite="Jiang et al., 2026, p. 15, Results">1</span>

> [!grounding]- Grounding screenshot: quote, p. 15
> **Caption:** The quote from Jiang et al., 2026, p. 15, Results, highlighted on the page.
>
> ![[jiangSPIRITCONSORTELMElementLevelAnnotated2026-evd-E-F1-quote.png]]

## Methods Context

> [!info] From the extraction card; the quotes behind these lines are in the extraction sheet, not yet on this page.

### What?

> **Diagnosis of interest:** Element-level RCT reporting completeness across SPIRIT 2013 and CONSORT 2010 checklist items.
>
> **Outcome measured:** accuracy: F1 = 0.822 proportion (PDF page 15); accuracy: Accuracy = 0.852 proportion (PDF page 15); consistency: Gwet's AC1 = 0.796 none (PDF page 15); time: Processing time = 2.35 minutes per article (PDF page 15); cost: API cost = 1.45 USD per article (PDF page 15).
>
> **Index test (AI system):** GPT-5 (gpt-5-chat-latest) with PubMedBERT SPIRIT-CONSORT-TM evidence retrieval, hand-crafted CoT prompt template, zero-shot.

### How?

> **Reference test:** Expert element-level annotations in SPIRIT-CONSORT-ELM.

### When?

> **Timeframe:** Experiments run Feb 3–20, 2026; gpt-5-chat-latest; SPIRIT-CONSORT-TM (2025); SPIRIT 2013 and CONSORT 2010.

### Who?

> **Population:** Test split of 40 RCT articles (20 protocol-results pairs) from SPIRIT-CONSORT-TM across 119 element-level questions.

## Other Notes

> [!info] TRIPOD-LLM item 17 (Performance), EVD-specific. For the other items see [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026#TRIPOD-LLM reporting|the TRIPOD-LLM table of the source page]].

| Measure | Value | Unit | PDF page |
| --- | --- | --- | --- |
| Test pairs | 20 | protocol-results pairs | 12 |
| Test articles | 40 | articles | 15 |
| Number of questions | 119 | questions | 15 |
| GPT-5 F1 | 0.822 | proportion | 15 |
| Confidence level | 95 | % | 15 |
| GPT-5 F1 95% CI | 0.794–0.847 | proportion | 15 |
| GPT-5 Accuracy | 0.852 | proportion | 15 |
| GPT-5 Accuracy 95% CI | 0.826–0.876 | proportion | 15 |
| GPT-5 Gwet's AC1 | 0.796 | none | 15 |
| GPT-5 Gwet's AC1 95% CI | 0.76–0.829 | none | 15 |
| GPT-5 Time | 2.35 | minutes per article | 15 |
| GPT-5 Cost | 1.45 | USD per article | 15 |

## Caveats

> [!info] Caveats applying to this evidence

#### Data and coverage

- [[sysrev/dgraph/caveats/CVT - Few distinct reports|CVT V-V1 - The corpus drew many judgments from relatively few trial reports, which may limit the variety of reporting patterns it represents.]]: GPT-5's scores may not generalize to reporting patterns absent from the test reports

- [[sysrev/dgraph/caveats/CVT - Older checklist versions|CVT V-V4 - The benchmark uses older reporting guidelines and does not fully cover the updated checklists.]]: GPT-5's benchmark scores do not demonstrate performance on all current checklist requirements

- [[sysrev/dgraph/caveats/CVT - Figures and tables were not assessed|CVT V-V6 - The automated assessment does not read figures or tables, where trial results may be reported.]]: The default model may miss evidence that appears only in a figure or table

#### Practical deployment

- [[sysrev/dgraph/caveats/CVT - Routine use remains untested|CVT V-V2 - The benchmark does not establish that the automated reporting checks are reliable enough for routine use.]]: The default GPT-5 result does not establish that the pipeline is ready for routine use

- [[sysrev/dgraph/caveats/CVT - Computing demands|CVT V-V3 - Checking each report through many separate questions can make inference computationally demanding.]]: The default GPT-5 setup needs to answer separate questions for each report it checks

- [[sysrev/dgraph/caveats/CVT - Small gains from extra prompting|CVT V-V7 - Chain-of-thought prompting adds time and cost for little improvement in reporting judgments.]]: The default prompt incurred the time and cost of asking for explicit reasoning

## Supports Claim(s)

> [!info] Claims this evidence supports (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example|CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]: GPT-5 agreed reasonably well with experts without a worked example
- [[sysrev/dgraph/claims/CLM - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting|CLM C-C2b - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting.]]: GPT-5 provides the higher-capacity proprietary comparator
- [[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence|CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]: The default system shows what the reporting assessment achieved using task-specific retrieval
- [[sysrev/dgraph/claims/CLM - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting|CLM C-C4b - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting.]]: The default prompt provides the score with chain-of-thought
- [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use|CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]]: GPT-5's scores show that it can assess reporting details but does not always match expert labels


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
| `aliases` | EVD - GPT-5 zero-shot evaluated reporting completeness in 40 randomized trial research reports from SPIRIT-CONSORT-TM against expert ratings (F1 score 0.822; accuracy 0.852; Gwet's AC1 0.796; 2.35 minutes and 1.45 USD per report). |
| `evd_tier` | primary |
| `evd_tier_reason` | Directly measures the performance, speed, and cost of the primary automated GPT-5 pipeline on element-level reporting assessment. |
| `supports_CLM` | [[sysrev/dgraph/claims/CLM - LLMs judge individual trial reporting details reasonably well with or without a worked example/CLM C-C2a - LLMs judge individual trial reporting details reasonably well with or without a worked example.]]; [[sysrev/dgraph/claims/CLM - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting/CLM C-C2b - Smaller open-weight models can approach higher-capacity proprietary models at judging trial reporting.]]; [[sysrev/dgraph/claims/CLM - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence/CLM C-C3 - Task-specific retrieval helps assess trial reporting more than asking a general-purpose LLM to find evidence.]]; [[sysrev/dgraph/claims/CLM - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting/CLM C-C4b - Chain-of-thought prompts produce only small gains in how accurately LLMs assess trial reporting.]]; [[sysrev/dgraph/claims/CLM - LLMs can check individual trial reporting details, but they need to be more reliable for routine use/CLM C-C6 - LLMs can check individual trial reporting details, but they need to be more reliable for routine use.]] |
| `refutes_CLM` |  |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d50-f7d4-7a39-8067-5d1de5e595f7 |
| `draftID` | E-F1 |
| `title` | Default GPT-5 pipeline outscored the baseline |
| `summary` | Default GPT-5 pipeline outscored the baseline. Primary. On 119 reporting questions, GPT-5 with automated retrieval and no worked examples scored 0.822 F1, 0.852 accuracy, and 0.796 Gwet’s AC1 against expert labels (Table 3, pp. 15–16). Its reporting checks took 2.35 minutes and cost $1.45 in API charges per report (Table 3, p. 15). |
| `source` | [[sysrev/dgraph/source/jiangSPIRITCONSORTELMElementLevelAnnotated2026/Jiang et al. 2026]] |
| `citekey` | jiangSPIRITCONSORTELMElementLevelAnnotated2026 |
| `run_id` | 2026-12-05_o4-h1b |
| `tags` | dg/evd; paper/jiangSPIRITCONSORTELMElementLevelAnnotated2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/addressed; rigor/train-dev-test/addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/addressed; rigor/statistical-power/justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/reporting-guideline-adherence-and-misreporting |
| `page` | 15 |
| `check_detail_check` | pass (supported, supported; by another model) |
| `check_decision_model_score` | 0.92 |
| `check_writing_rules` | flagged: caps_ok |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L6-M4-H1 |
| `tripod_llm_pct` | 77pct |
| `taskType` | Reporting-guideline adherence and misreporting |

</details>
