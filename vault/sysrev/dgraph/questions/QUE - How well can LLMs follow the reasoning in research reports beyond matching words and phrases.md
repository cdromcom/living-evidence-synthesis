---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs follow the reasoning in research reports beyond matching words and phrases?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-06
updated: 2026-12-06
nodeID: 01a24d3b-e4ab-7ea0-a7d2-5ecb917d6b59
draftID: Q-Q2
title: "How well can LLMs follow the reasoning in research reports beyond matching words and phrases?"
source: "[[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]"
citekey: javajiCanAIValidate2025
run_id: 2026-12-05_o2-e4a
tags:
  - "dg/que"
  - "paper/javajiCanAIValidate2025"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/addressed"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/partial"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/partial"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/partial"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/partial"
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
  - "rigor/prompt-engineering/partial"
  - "top/code-quality-fair/1"
  - "tripod-llm/compliance/moderate"
page: "2355"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
cssclasses:
  - dg-node
appraisal_overall: L1-M7-H3
tripod_llm_pct: 67pct
summary: "How well can LLMs follow the reasoning in research reports beyond matching words and phrases?"
que_tier: primary
que_tier_reason: "Asks how well LLMs follow reasoning in research reports beyond lexical matching. It probes the AI's capability on research reports (P, I) and is closely tied to the validity judgement (D). It is framed as an understanding ability rather than a clear accuracy outcome against a reference. It does not describe the human baseline, an explanatory factor, or acceptance, so it is not secondary. It still concerns the AI's own performance on scholarly material and fills the I and P cells, so it is primary."
answers_RQ: "P, I, D"
taskType: "Claim verification and conclusion judging"
---

## Question

How well can LLMs follow the reasoning in research reports beyond matching words and phrases?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/javajiCanAIValidate2025|Javaji et al. 2025]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Behind these tasks, a fundamental question emerges: to what extent do these LLMs truly understand scientific papers beyond surface-level pattern recognition?"<span class="cite" data-cite="Javaji et al., 2025, p. 2355, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2355
> **Caption:** The quote from Javaji et al., 2025, p. 2355, Introduction, highlighted on the page.
>
> ![[javajiCanAIValidate2025-que-Q-Q2-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

None recorded.

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

#### Recall-precision tradeoff

- [[sysrev/dgraph/claims/CLM - LLMs that find more evidence also propose plausible links that do not support the claim|CLM C-C1a - LLMs that find more evidence also propose plausible links that do not support the claim.]]: Plausible but incorrect links show that a convincing match need not reflect sound reasoning
    - [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]] (supports): The evidence extraction results show how broader coverage can come with more incorrect matches
    - [[sysrev/dgraph/evidence/EVD - Higher recall often came with lower precision|EVD E-F3 · Higher recall often came with lower precision]] (supports): The link reasoning results bear directly on whether the proposed links are valid

- [[sysrev/dgraph/claims/CLM - LLMs make more incorrect selections when they try to retrieve more scattered evidence|CLM C-C2b - LLMs make more incorrect selections when they try to retrieve more scattered evidence.]]: The trade-off shows that finding more candidate passages does not ensure sound reasoning
    - [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]] (supports): The evidence extraction results show the trade-off between coverage and correct selections
    - [[sysrev/dgraph/evidence/EVD - Some model links spanned long distances|EVD E-F4 · Some model links spanned long distances]] (supports): Sentence gaps show how far models reach when selecting supporting passages

#### Missed evidence links

- [[sysrev/dgraph/claims/CLM - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports|CLM C-C1b - Smaller LLMs and single-pass prompts can miss evidence far from the claims it supports.]]: Missing distant context limits a model's ability to follow an argument across a report
    - [[sysrev/dgraph/evidence/EVD - Some model links spanned long distances|EVD E-F4 · Some model links spanned long distances]] (supports): The distance analysis shows how far models reach to find supporting evidence
    - [[sysrev/dgraph/evidence/EVD - One-by-One produced more pairs than Single-Pass|EVD E-F5 · One-by-One produced more pairs than Single-Pass]] (supports): The prompting comparison bears on whether a single pass can recover distant support

- [[sysrev/dgraph/claims/CLM - LLMs struggle to connect reported data to the conclusions that authors draw from them|CLM C-C4b - LLMs struggle to connect reported data to the conclusions that authors draw from them.]]: Connecting data to a conclusion requires more than recognizing matching words
    - [[sysrev/dgraph/evidence/EVD - Models selected less of the authors’ interpretation|EVD E-F8 · Models selected less of the authors’ interpretation]] (supports): The comparison shows that models identify expert evidence less often than human annotators do


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-06 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-06 04:52 | `pirdot-v1.md` (not in a git repository) | `responses/9ce43f403ef1.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-06 05:20 | `recheck-v3.md` (not in a git repository) | `responses/a07d083d6d94.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 05:21 | `adjudicate-v2.md` (not in a git repository) | `responses/c7a5d5059ed5.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/f03a6dc1af14.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-06 06:59 | `draft-nodes-v6.md` (not in a git repository) | `responses/9de2c272e245.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:03 | `draft-nodes-v6.md` (not in a git repository) | `responses/adc82e67262f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-06 07:04 | `evd-fix-v1.md` (not in a git repository) | `responses/95688a947f58.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 07:06 | `que-tier-v2.md` (not in a git repository) | `responses/254cbd7c7d0e.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 08:44 | `link-reasons-v1.md` (not in a git repository) | `responses/f0d0c6b3f4d1.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-06 10:52 | `link-stance-v2.md` (not in a git repository) | `responses/cdad42839ed4.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:12 | `link-check-v1.md` (not in a git repository) | `responses/a729973bae22.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-06 11:17 | `link-check-new-v1.md` (not in a git repository) | `responses/21411dd23e17.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-12-05_o2-e4a (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

#### Explicit content strengths

- [[sysrev/dgraph/claims/CLM - LLMs identify clearly stated claims more precisely than they identify supporting evidence|CLM C-C2a - LLMs identify clearly stated claims more precisely than they identify supporting evidence.]]: The contrast shows that models are stronger at finding explicit statements than supporting passages
    - [[sysrev/dgraph/evidence/EVD - Claude had the highest claim F1|EVD E-F1 · Claude had the highest claim F1]] (supports): The claim extraction results show how precisely models identify explicit claims
    - [[sysrev/dgraph/evidence/EVD - Evidence matched human annotations less well|EVD E-F2 · Evidence matched human annotations less well]] (supports): The evidence extraction results supply the comparison with finding supporting passages

- [[sysrev/dgraph/claims/CLM - LLMs can pull isolated facts from research reports|CLM C-C4a - LLMs can pull isolated facts from research reports.]]: Finding isolated facts establishes a basic capability but does not demonstrate deeper reasoning

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How well can LLMs follow the reasoning in research reports beyond matching words and phrases? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-06 |
| `updated` | 2026-12-06 |
| `nodeID` | 01a24d3b-e4ab-7ea0-a7d2-5ecb917d6b59 |
| `draftID` | Q-Q2 |
| `title` | How well can LLMs follow the reasoning in research reports beyond matching words and phrases? |
| `source` | [[sysrev/dgraph/source/javajiCanAIValidate2025/Javaji et al. 2025]] |
| `citekey` | javajiCanAIValidate2025 |
| `run_id` | 2026-12-05_o2-e4a |
| `tags` | dg/que; paper/javajiCanAIValidate2025; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/addressed; rigor/train-dev-test/partial; rigor/ablation-experiments/partial; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/partial; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/claim-verification-and-conclusion-judging |
| `page` | 2355 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M7-H3 |
| `tripod_llm_pct` | 67pct |
| `summary` | How well can LLMs follow the reasoning in research reports beyond matching words and phrases? |
| `que_tier` | primary |
| `que_tier_reason` | Asks how well LLMs follow reasoning in research reports beyond lexical matching. It probes the AI's capability on research reports (P, I) and is closely tied to the validity judgement (D). It is framed as an understanding ability rather than a clear accuracy outcome against a reference. It does not describe the human baseline, an explanatory factor, or acceptance, so it is not secondary. It still concerns the AI's own performance on scholarly material and fills the I and P cells, so it is primary. |
| `answers_RQ` | P, I, D |
| `taskType` | Claim verification and conclusion judging |

</details>
