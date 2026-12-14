---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3c-f6bb-7169-9d8a-b24fe9b70a46
draftID: Q-Q5
title: "How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods?"
source: "[[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]"
citekey: koCanLLMsReliably2026
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/que"
  - "paper/koCanLLMsReliably2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/some-concerns"
  - "trust/reproducibility/low-risk"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/partial"
  - "task/claim-verification-and-conclusion-judging"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/addressed"
  - "top/code-quality-fair/2"
  - "tripod-llm/compliance/moderate"
page: "12593"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L2-M7-H2
tripod_llm_pct: 73pct
summary: "How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods?"
que_tier: primary
que_tier_reason: "Compares LLM accuracy with simpler methods on identifying causal conclusions. This is an accuracy outcome (O) for the AI system against another reference or comparator, so it fills I and O."
answers_RQ: "I, O"
taskType: "Claim verification and conclusion judging"
---

## Question

How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/koCanLLMsReliably2026|Ko et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "In each setting, we compare LLM performance with non-LLM baselines."<span class="cite" data-cite="Ko et al., 2026, p. 12593, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 12593
> **Caption:** The quote from Ko et al., 2026, p. 12593, Introduction, highlighted on the page.
>
> ![[koCanLLMsReliably2026-que-Q-Q5-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded.

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - Supervised fine-tuning improves overall performance at classifying scientific conclusions as causal|CLM C-C2a - Supervised fine-tuning improves overall performance at classifying scientific conclusions as causal.]]: The claim identifies an advantage of a supervised baseline on classifying causal conclusions
    - [[sysrev/dgraph/evidence/EVD - SciBERT led when given human-written conclusions|EVD E-F15 · SciBERT led when given human-written conclusions]] (supports): The supervised classifier's aggregate performance supports the conclusion on classification

- [[sysrev/dgraph/claims/CLM - Supervised fine-tuning alone does not reliably prevent false causal labels|CLM C-C2b - Supervised fine-tuning alone does not reliably prevent false causal labels.]]: The claim identifies a weakness that can persist in a supervised baseline
    - [[sysrev/dgraph/evidence/EVD - SciBERT produced more false causal labels|EVD E-F16 · SciBERT produced more false causal labels]] (supports): The classification-only comparison shows that supervised training does not guarantee fewer false positives

- [[sysrev/dgraph/claims/CLM - Better overall performance at detecting causal claims can come with more false causal labels|CLM C-C4 - Better overall performance at detecting causal claims can come with more false causal labels.]]: The claim shows why comparisons with supervised baselines should consider false positives as well as overall scores
    - [[sysrev/dgraph/evidence/EVD - False alarms occurred at higher rates|EVD E-F7 · False alarms occurred at higher rates]] (supports): False-positive rates provide the error measure that can diverge from overall model performance
    - [[sysrev/dgraph/evidence/EVD - SciBERT led when given human-written conclusions|EVD E-F15 · SciBERT led when given human-written conclusions]] (supports): The supervised classifier's overall score supplies one side of the comparison with LLMs
    - [[sysrev/dgraph/evidence/EVD - SciBERT produced more false causal labels|EVD E-F16 · SciBERT produced more false causal labels]] (supports): The classification-only false-positive rates supply the other side of the comparison with overall scores


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/b71f3ae0700b.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/d08cc772d965.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/ed6752137920.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/0d631c6a5f6d.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/b2db67a1b23c.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/835944e736f7.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/074b8c7b8e70.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/c849d7d73a58.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/f55c53a26127.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/e73a8de6c924.txt` |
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
| `aliases` | QUE - How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3c-f6bb-7169-9d8a-b24fe9b70a46 |
| `draftID` | Q-Q5 |
| `title` | How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods? |
| `source` | [[sysrev/dgraph/source/koCanLLMsReliably2026/Ko et al. 2026]] |
| `citekey` | koCanLLMsReliably2026 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/koCanLLMsReliably2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/some-concerns; trust/reproducibility/low-risk; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 12593 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L2-M7-H2 |
| `tripod_llm_pct` | 73pct |
| `summary` | How well do LLMs identify causal conclusions in scientific abstracts compared with simpler methods? |
| `que_tier` | primary |
| `que_tier_reason` | Compares LLM accuracy with simpler methods on identifying causal conclusions. This is an accuracy outcome (O) for the AI system against another reference or comparator, so it fills I and O. |
| `answers_RQ` | I, O |
| `taskType` | Claim verification and conclusion judging |

</details>
