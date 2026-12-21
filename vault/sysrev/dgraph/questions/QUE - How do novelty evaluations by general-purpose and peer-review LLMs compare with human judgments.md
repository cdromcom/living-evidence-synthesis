---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-61a8-7052-ad3d-081e257113a2
draftID: Q-Q4
title: "How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments?"
source: "[[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]"
citekey: wuNovBenchEvaluatingLarge2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/que"
  - "paper/wuNovBenchEvaluatingLarge2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/novelty-assessment"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/partial"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/1"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/high"
page: "2"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments?"
cssclasses:
  - dg-node
appraisal_overall: L1-M8-H2
tripod_llm_pct: 77pct
que_tier: primary
que_tier_reason: "Compares novelty evaluations by general-purpose and peer-review LLMs with human judgments. It fills I (two kinds of LLM systems), C (human raters) and O (accuracy). It is a direct performance comparison, not a contextual factor."
answers_RQ: "I, C, O"
taskType: "Novelty assessment"
---

## Question

How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We conduct systematic evaluation and benchmarking of current general LLMs (e.g., GPT-5 (OpenAI, 2025), Gemini-2.5-flash (Gemini Team, 2025)) and specialized LLMs on the novelty evaluation task. Based on this benchmark, we further analyze the gap between LLM-generated evaluations and human judgments, providing an in-depth understanding of these models’ advantages and limitations in identifying and articulating novelty."<span class="cite" data-cite="Wu et al., 2026, p. 2, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Wu et al., 2026, p. 2, Introduction, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-que-Q-Q4-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded.

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

#### Method limitations

- [[sysrev/dgraph/claims/CLM - Giving LLMs retrieved material alone does not make them reliable judges of research novelty|CLM C-C1a - Giving LLMs retrieved material alone does not make them reliable judges of research novelty.]]: The claim explains why retrieval alone does not close the gap with human novelty judgments
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]] (supports): Zero-shot results provide a baseline for judging whether retrieval resolves the gaps in novelty assessment
    - [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]] (supports): The retrieval results directly test whether access to related material resolves weaknesses in novelty assessment

- [[sysrev/dgraph/claims/CLM - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty|CLM C-C1b - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty.]]: The claim says the tested prompts are not enough to close the gap with human novelty judgments
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]] (supports): Zero-shot performance shows the starting point for comparing changes to the prompt
    - [[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance|EVD E-F2 · Examples helped coverage more than relevance]] (supports): Few-shot performance tests whether examples in the prompt overcome weaknesses in novelty judgment
    - [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]] (supports): The retrieval condition tests another way of changing what the model sees in the prompt

#### Novelty understanding gaps

- [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]: The claim describes a specific difference between model-written and human novelty evaluations
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]] (supports): Zero-shot coverage measures overlap with the novelty points human reviewers raise
    - [[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance|EVD E-F2 · Examples helped coverage more than relevance]] (supports): Few-shot coverage tests whether examples help models address the points human reviewers raise
    - [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]] (supports): Retrieval-based coverage tests whether related material helps models address reviewer priorities
    - [[sysrev/dgraph/evidence/EVD - Review-tuned models led on different measures|EVD E-F4 · Review-tuned models led on different measures]] (supports): The model comparison shows whether the coverage gap extends beyond a single model or setup
    - [[sysrev/dgraph/evidence/EVD - Some review-tuned models struggled with instructions|EVD E-F5 · Some review-tuned models struggled with instructions]] (supports): The specialized reviewer comparison shows whether peer-review training resolves the coverage gap
    - [[sysrev/dgraph/evidence/EVD - Models tracked introductions more closely than reviewers|EVD E-F6 · Models tracked introductions more closely than reviewers]] (supports): added after a person approved Opus 5.5's check (weak): LLMs track the introduction's novelty points more closely than reviewers do, which hints at a different focus

- [[sysrev/dgraph/claims/CLM - LLMs can clearly restate novelty claims without showing that they understand what makes the work new|CLM C-C3 - LLMs can clearly restate novelty claims without showing that they understand what makes the work new.]]: The claim explains why a clear model-written evaluation need not match a human novelty judgment
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]] (supports): The zero-shot results distinguish clarity from agreement with the substance of human reviews
    - [[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance|EVD E-F2 · Examples helped coverage more than relevance]] (supports): The few-shot results show whether clarity can coexist with gaps in substantive judgment
    - [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]] (supports): The retrieval results let clarity be compared with coverage and correctness under added context
    - [[sysrev/dgraph/evidence/EVD - Review-tuned models led on different measures|EVD E-F4 · Review-tuned models led on different measures]] (supports): The broader model comparison helps distinguish clear writing from substantive novelty assessment
    - [[sysrev/dgraph/evidence/EVD - Context helped models find novelty claims|EVD E-F16 · Context helped models find novelty claims]] (supports): added after a person approved Opus 5.5's check (weak): Shows strong claim extraction, the restating half of the claim, but says nothing about understanding

#### Model type differences

- [[sysrev/dgraph/claims/CLM - General-purpose LLMs tend to give more favorable novelty feedback than LLMs fine-tuned on peer reviews|CLM C-C4a - General-purpose LLMs tend to give more favorable novelty feedback than LLMs fine-tuned on peer reviews.]]: The claim distinguishes the tone of novelty assessments from general-purpose and specialized models
    - [[sysrev/dgraph/evidence/EVD - Models differed from reviewers in tone|EVD E-F7 · Models differed from reviewers in tone]] (supports): The comparison of feedback tone underlies the contrast between general-purpose and specialized models

- [[sysrev/dgraph/claims/CLM - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions|CLM C-C5 - Some LLMs fine-tuned on peer reviews struggle to follow novelty assessment instructions.]]: The claim identifies a weakness that limits the performance of some specialized reviewers
    - [[sysrev/dgraph/evidence/EVD - Some review-tuned models struggled with instructions|EVD E-F5 · Some review-tuned models struggled with instructions]] (supports): The specialized model results tie some performance losses to failures to follow task instructions


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/d02feab49763.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/0778c1503845.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/6afb83e00c6e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/5d4f12017abb.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/3aa4ff4e928c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/98d5de220de9.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/387c77714a6e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/f40aef5da2ce.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/dbc69868893b.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/809b5573d701.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/219a31590396.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/fc3d6149a147.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/33e6d14b4578.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/243801ed10b4.txt` |
> | caption_verify | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-12-05 23:59 | `caption-verify-v1.md` (not in a git repository) | `responses/ad4058b85e89.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_e1-novelty (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-61a8-7052-ad3d-081e257113a2 |
| `draftID` | Q-Q4 |
| `title` | How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments? |
| `source` | [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026/Wu et al. 2026]] |
| `citekey` | wuNovBenchEvaluatingLarge2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/que; paper/wuNovBenchEvaluatingLarge2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How do novelty evaluations by general-purpose and peer-review LLMs compare with human judgments? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M8-H2 |
| `tripod_llm_pct` | 77pct |
| `que_tier` | primary |
| `que_tier_reason` | Compares novelty evaluations by general-purpose and peer-review LLMs with human judgments. It fills I (two kinds of LLM systems), C (human raters) and O (accuracy). It is a direct performance comparison, not a contextual factor. |
| `answers_RQ` | I, C, O |
| `taskType` | Novelty assessment |

</details>
