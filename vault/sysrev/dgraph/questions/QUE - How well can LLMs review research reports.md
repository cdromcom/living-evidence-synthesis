---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs review research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a226a8-5f52-78f4-bc6b-0125fadb09d0
draftID: Q-Q6
title: "How well can LLMs review research reports?"
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/que"
  - "paper/tuPaperAuditBenchBenchmarkingError2026"
  - "paper/tyserAIDrivenReviewSystems2024"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/high-risk"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/addressed"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/not-addressed"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/partial"
  - "rigor/chance-corrected-metrics/not-addressed"
  - "rigor/multiple-comparisons/not-addressed"
  - "rigor/data-leakage/not-addressed"
  - "rigor/statistical-power/inadequate"
  - "rigor/study-type/exploratory"
  - "transparency/effect-size/addressed"
  - "transparency/exact-p-values/not-addressed"
  - "integrity/spin/not-addressed"
  - "task/review-generation-and-recommendation"
  - "top/study-registration/not-disclosed"
  - "top/study-protocol/not-disclosed"
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/not-disclosed"
  - "integrity/coi-disclosure/not-disclosed"
  - "top/code-check/partial"
  - "top/repository-check/partial"
  - "rigor/prompt-engineering/partial"
  - "integrity/ai-writing-check/addressed"
  - "tripod-llm/compliance/low"
page: "2"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How well can LLMs review research reports?"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
que_tier: primary
que_tier_reason: "broad accuracy of AI review"
answers_RQ: "P, I, O"
taskType: "Review generation and recommendation"
---

## Question

How well can LLMs review research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]
> [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Four evaluation methods: (i) Human evaluation; (ii) Automatic LLM evaluation; (iii) Automatic LLM prediction of human preferences; and (iv) Automatic discovery of LLM review limitations, using synthesis and analysis to map errors and shortcomings in LLM based reviewing."<span class="cite" data-cite="Tyser et al., 2024, p. 2, Introduction">1</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Tyser et al., 2024, p. 2, Introduction, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-que-Q-Q6-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

#### Human expert evaluation

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in blind human evaluation|CLM C-C1a - LLM reviews align well with human reviews in blind human evaluation.]]: Concludes LLMs can review research reports well, judged by humans
    - [[sysrev/dgraph/evidence/EVD - Experts ranked GPT-4 Turbo first overall|EVD E-F1 · Experts ranked GPT-4 Turbo first overall]]: Experts ranking GPT-4 Turbo above humans in blind comparisons supports the alignment claim

- [[sysrev/dgraph/evidence/EVD - Experts preferred human reviews head-to-head|EVD E-F2 · Experts preferred human reviews head-to-head]]: The 27% vs 73% loss to humans qualifies how well the LLM reviews papers

#### Automated LLM judging

- [[sysrev/dgraph/claims/CLM - LLM reviews align well with human reviews in automated LLM comparison|CLM C-C1b - LLM reviews align well with human reviews in automated LLM comparison.]]: Concludes LLMs can review research reports well per automated evaluation
    - [[sysrev/dgraph/evidence/EVD - The model judge matched the top ranks|EVD E-F3 · The model judge matched the top ranks]]: GPT-4 Turbo's ranking of reviews underlies the automated comparison claim
    - [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews explained scores better|EVD E-F9 · Judges differed on which reviews explained scores better]]: Explanation ratings from GPT-4 show favorable LLM review quality
    - [[sysrev/dgraph/evidence/EVD - Both judges rated model revision guidance higher|EVD E-F10 · Both judges rated model revision guidance higher]]: Guidance ratings show LLM reviews rated higher by both judges
    - [[sysrev/dgraph/evidence/EVD - Judges differed on which reviews were more specific|EVD E-F11 · Judges differed on which reviews were more specific]]: Paper-specificity ratings provide a further quality comparison
    - [[sysrev/dgraph/evidence/EVD - The model found more shared points with humans|EVD E-F15 · The model found more shared points with humans]]: Higher overlap with human reviewers supports alignment claim

- [[sysrev/dgraph/evidence/EVD - The model judge also preferred human reviews head-to-head|EVD E-F4 · The model judge also preferred human reviews head-to-head]]: GPT-4 Turbo preferring human reviews over its own bears on how good LLM reviews are

#### Review content overlap

- [[sysrev/dgraph/claims/CLM - LLM reviewers detect some problems, such as overclaiming, better than others|CLM C-C3 - LLM reviewers detect some problems, such as overclaiming, better than others.]]: Concludes review ability is strong for some issues and weak for others
    - [[sysrev/dgraph/evidence/EVD - Overclaiming drew larger penalties than technical errors|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]: Different penalties by edit type show overclaiming detected more than technical errors
    - [[sysrev/dgraph/evidence/EVD - The model spotted a flipped inequality|EVD E-F14 · The model spotted a flipped inequality]]: The worked example shows detection of overclaiming and other edits

- [[sysrev/dgraph/evidence/EVD - Review overlap sets had limited similarity|EVD E-F16 · Review overlap sets had limited similarity]]: Similarity of LLM reviews to human reviews indicates how well LLMs cover the same issues

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.

### Also asked in Tu et al. 2026

> [!info] Quotes
>
> "To address this gap, we introduce PaperAudit-Bench, a benchmark for auditing scientific papers and evaluating the critical assessment behavior of automated peer review systems."<span class="cite" data-cite="Tu et al., 2026, p. 1, Introduction">2</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Tu et al., 2026, p. 1, Introduction, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-que-Q-Q3-quote.png]]

#### Supported By (Tu et al. 2026)

- [[sysrev/dgraph/claims/CLM - Structured error checks help LLMs find scientific errors in research reports|CLM C-C1b - Structured error checks help LLMs find scientific errors in research reports.]]: Finding errors is part of critically assessing a research report
    - [[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors|EVD E-F4 · Deeper audits found more planted errors]] (supports): Deep mode tests a more intensive structured approach to error detection

- [[sysrev/dgraph/claims/CLM - Document-wide context helps LLMs find inconsistencies across sections of research reports|CLM C-C1c - Document-wide context helps LLMs find inconsistencies across sections of research reports.]]: Checking whether sections agree is part of critically reviewing a research report
    - [[sysrev/dgraph/evidence/EVD - Shared memory helped find cross-section errors|EVD E-F5 · Shared memory helped find cross-section errors]] (supports): Removing shared document memory reduced detection of cross-section inconsistencies

- [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs find scientific errors using evidence from research reports|CLM C-C1d - Post-training helps compact LLMs find scientific errors using evidence from research reports.]]: Grounding error findings in the report supports critical assessment
    - [[sysrev/dgraph/evidence/EVD - Post-training improved detection on held-out sections|EVD E-F14 · Post-training improved detection on held-out sections]] (supports): The held-out evaluation compares compact detectors before and after post-training

- [[sysrev/dgraph/claims/CLM - LLMs give more conservative review scores when they use evidence of errors from the report|CLM C-C2a - LLMs give more conservative review scores when they use evidence of errors from the report.]]: The claim describes how manuscript evidence changes the scores LLM reviewers assign
    - [[sysrev/dgraph/evidence/EVD - Corrupted reports received lower review scores|EVD E-F12 · Corrupted reports received lower review scores]] (supports): The review experiment compares scores with and without explicit error evidence
    - [[sysrev/dgraph/evidence/EVD - Score drops varied by error type|EVD E-F13 · Score drops varied by error type]] (supports): The score-drop analysis links lower scores to specific types of detected error

- [[sysrev/dgraph/claims/CLM - LLMs distinguish research reports more sharply when their reviews use evidence of errors|CLM C-C2b - LLMs distinguish research reports more sharply when their reviews use evidence of errors.]]: The claim describes how error evidence helps LLM reviews distinguish between reports
    - [[sysrev/dgraph/evidence/EVD - Corrupted reports received lower review scores|EVD E-F12 · Corrupted reports received lower review scores]] (supports): The synthetic-error comparison tests whether evidence of errors makes reviews more discriminating
    - [[sysrev/dgraph/evidence/EVD - Score drops varied by error type|EVD E-F13 · Score drops varied by error type]] (supports): Score reductions were associated more strongly with some error categories than with others

- [[sysrev/dgraph/claims/CLM - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews|CLM C-C2c - LLM reviews grounded in manuscript errors align more closely with human reviews than baseline automated reviews.]]: Agreement with human reviewers is one measure of how well LLMs review reports
    - [[sysrev/dgraph/evidence/EVD - Review rankings moved closer to human rankings|EVD E-F10 · Review rankings moved closer to human rankings]] (supports): The comparison with human reviewers measures alignment for error-aware reviews
    - [[sysrev/dgraph/evidence/EVD - Reviews covered more human-identified weaknesses|EVD E-F11 · Reviews covered more human-identified weaknesses]] (supports): The automated-review comparison tests whether the alignment gain holds against other baselines

- [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors|CLM C-C3 - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors.]]: The comparison shows what compact models can contribute to technical checks during review
    - [[sysrev/dgraph/evidence/EVD - Post-training improved detection on held-out sections|EVD E-F14 · Post-training improved detection on held-out sections]] (supports): The held-out comparison tests whether post-trained compact detectors can compete with larger models

- [[sysrev/dgraph/claims/CLM - LLM error checks can help authors audit their research reports before submission|CLM C-C4 - LLM error checks can help authors audit their research reports before submission.]]: The claim limits the practical role to assisting an author's own review
    - [[sysrev/dgraph/evidence/EVD - Combined audits matched more PubPeer issues|EVD E-F9 · Combined audits matched more PubPeer issues]] (supports): Transfer to reports discussed on PubPeer tests detection against naturally occurring issues

#### Refuted By (Tu et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]: Missing scattered errors limits the technical scrutiny an LLM review can provide
    - [[sysrev/dgraph/evidence/EVD - Fast scans missed many planted errors|EVD E-F1 · Fast scans missed many planted errors]] (supports): Fast-mode results show the difficulty of finding injected errors across full reports
    - [[sysrev/dgraph/evidence/EVD - Standard coverage varied by detector and generator|EVD E-F3 · Standard coverage varied by detector and generator]] (supports): Standard-mode results show how much of the injected error set remains undetected
    - [[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors|EVD E-F4 · Deeper audits found more planted errors]] (refutes): Deep-mode results show that more intensive checking still misses some errors

> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 to 2026-11-30 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 02:44 | `picost-v7.md` (not in a git repository) | `responses/556fbb073a89.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 02:55 | `recheck-v2.md` (not in a git repository) | `responses/90be713e0665.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 02:57 | `adjudicate-v2.md` (not in a git repository) | `responses/78b8ae1d93bf.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/6ffbd0af1dce.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 02:59 | `draft-nodes-v4.md` (not in a git repository) | `responses/e349e3011a78.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:03 | `draft-nodes-v4.md` (not in a git repository) | `responses/372c619b3558.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/7d4f7bd1036f.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 03:09 | `evd-fix-v1.md` (not in a git repository) | `responses/146a8d9d69aa.txt` |
> | qt_eval_a1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:08 | `que-tier-v1.md` (not in a git repository) | `responses/a19040180781.txt` |
> | qt_eval_a2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:12 | `que-tier-v1.md` (not in a git repository) | `responses/f513345780cc.txt` |
> | qt_eval_b1 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:17 | `que-tier-v2.md` (not in a git repository) | `responses/319957c1f4df.txt` |
> | qt_eval_b2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | medium | 2026-11-30 08:21 | `que-tier-v2.md` (not in a git repository) | `responses/314823546f21.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-30 08:54 | `link-reasons-v1.md` (not in a git repository) | `responses/0827b278d870.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch04 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]

<!-- properties-table -->
<details class="provenance-quiet">
<summary>Properties (every value in the Properties panel above)</summary>

| Property | Value |
| --- | --- |
| `NodeFormality` | draft |
| `human_reviewed` | False |
| `status` | test, not validated |
| `aliases` | QUE - How well can LLMs review research reports? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a226a8-5f52-78f4-bc6b-0125fadb09d0 |
| `draftID` | Q-Q6 |
| `title` | How well can LLMs review research reports? |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/que; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/review-generation-and-recommendation |
| `page` | 2 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How well can LLMs review research reports? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `que_tier` | primary |
| `que_tier_reason` | broad accuracy of AI review |
| `answers_RQ` | P, I, O |
| `taskType` | Review generation and recommendation |

</details>
