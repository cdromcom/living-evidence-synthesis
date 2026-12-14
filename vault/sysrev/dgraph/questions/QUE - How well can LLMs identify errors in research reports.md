---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs identify errors in research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-30
nodeID: 01a22516-3b85-7169-81c8-ee8a36fec624
draftID: Q-Q4
title: "How well can LLMs identify errors in research reports?"
source: "[[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]"
citekey: tyserAIDrivenReviewSystems2024
run_id: 2026-11-27_batch04
tags:
  - "dg/que"
  - "paper/xiFLAWSBenchmarkError2026"
  - "paper/tuPaperAuditBenchBenchmarkingError2026"
  - "paper/brianLargeLanguageModels2026"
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
  - "task/error-detection"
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
page: "1"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How well can LLMs identify errors in research reports?"
cssclasses:
  - dg-node
appraisal_overall: L1-M4-H6
tripod_llm_pct: 49pct
que_tier: primary
que_tier_reason: "accuracy of finding errors"
answers_RQ: "P, I, O"
taskType: "Error detection"
---

## Question

How well can LLMs identify errors in research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024|Tyser et al. 2024]]
> [[sysrev/dgraph/source/brianLargeLanguageModels2026|Brian et al. 2026]]
> [[sysrev/dgraph/source/tuPaperAuditBenchBenchmarkingError2026|Tu et al. 2026]]
> [[sysrev/dgraph/source/xiFLAWSBenchmarkError2026|Xi et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "We artificially introduce errors into papers and analyze the LLM’s responses to identify limitations, use adaptive review questions, meta prompting, role-playing, integrate visual and textual analysis, use venue-specific reviewing materials, and predict human preferences, improving upon the limitations of the traditional review processes."<span class="cite" data-cite="Tyser et al., 2024, p. 1, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Tyser et al., 2024, p. 1, Abstract, highlighted on the page.
>
> ![[tyserAIDrivenReviewSystems2024-que-Q-Q4-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLM reviewers detect some problems, such as overclaiming, better than others|CLM C-C3 - LLM reviewers detect some problems, such as overclaiming, better than others.]]: Concludes LLM error detection is uneven across error types
    - [[sysrev/dgraph/evidence/EVD - Overclaiming drew larger penalties than technical errors|EVD E-F13 · Overclaiming drew larger penalties than technical errors]]: Different penalties by edit type show overclaiming detected more than technical errors
    - [[sysrev/dgraph/evidence/EVD - The model spotted a flipped inequality|EVD E-F14 · The model spotted a flipped inequality]]: The worked example shows detection of overclaiming and other edits

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.

### Also asked in Brian et al. 2026

> [!info] Quotes
>
> "We tested whether 15 large language models (LLMs), including four open-weight models, detect the same errors."<span class="cite" data-cite="Brian et al., 2026, p. 1, Abstract">2</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Brian et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[brianLargeLanguageModels2026-que-Q-Q1-quote.png]]

#### Supported By (Brian et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs can find methodological errors in clinical trial reports that human reviewers miss|CLM C-C1a - LLMs can find methodological errors in clinical trial reports that human reviewers miss.]]: The claim identifies a kind of research report error that models can detect
    - [[sysrev/dgraph/evidence/EVD - Models outscored humans on original major errors|EVD E-F4 · Models outscored humans on original major errors]] (supports): The original inserted-error benchmark measured model detection on reports used in the historical experiment
    - [[sysrev/dgraph/evidence/EVD - Models also outscored humans on minor errors|EVD E-F5 · Models also outscored humans on minor errors]] (supports): The historical comparison tested model detection against what human reviewers found
    - [[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports|EVD E-F10 · Major-error scores stayed high on recent reports]] (supports): The recent trial subset shows that models also detected inserted errors outside the historical benchmark
    - [[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models|EVD E-F11 · Overall detection varied widely across tested models]] (supports): The expanded trial set tested model detection on a broader sample of recent reports

- [[sysrev/dgraph/claims/CLM - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks|CLM C-C1b - Memorization of the original reports is unlikely to explain LLM error detection on clinical trial benchmarks.]]: The claim addresses whether benchmark detection reflects recall of the original reports
    - [[sysrev/dgraph/evidence/EVD - Models recalled error types, not answer keys|EVD E-F8 · Models recalled error types, not answer keys]] (supports): The original-report probes found no recall of the answer keys or inserted error locations
    - [[sysrev/dgraph/evidence/EVD - Some models recognized trials but not results|EVD E-F9 · Some models recognized trials but not results]] (supports): The recent-report probes found some trial recognition but no recall of published result values
    - [[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports|EVD E-F10 · Major-error scores stayed high on recent reports]] (supports): Detection on newly published trials shows that performance was not confined to the original reports
    - [[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models|EVD E-F11 · Overall detection varied widely across tested models]] (supports): Detection across the expanded recent set makes recall of the original reports less plausible as an explanation
    - [[sysrev/dgraph/evidence/EVD - Most models scored similarly on both sets|EVD E-F13 · Most models scored similarly on both sets]] (supports): Most models had similar detection scores on the original and recent trial reports

- [[sysrev/dgraph/claims/CLM - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports|CLM C-C2 - Leading LLMs can find nearly all tested methodological errors that are visible in trial reports.]]: The claim gives the level of detection leading models can reach on visible errors
    - [[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports|EVD E-F10 · Major-error scores stayed high on recent reports]] (supports): The recent subset measured how many of the inserted errors the leading models could find
    - [[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models|EVD E-F11 · Overall detection varied widely across tested models]] (supports): The expanded benchmark measured sensitivity to predefined errors visible in trial reports
    - [[sysrev/dgraph/evidence/EVD - Leading models consistently caught errors requiring cross-checks|EVD E-F14 · Leading models consistently caught errors requiring cross-checks]] (supports): The breakdown by error type shows what models could detect from the report text

- [[sysrev/dgraph/claims/CLM - AI-assisted methodological checks can complement human peer review of clinical trial reports|CLM C-C4 - AI-assisted methodological checks can complement human peer review of clinical trial reports.]]: The claim places model error detection alongside human review rather than in its place
    - [[sysrev/dgraph/evidence/EVD - Models outscored humans on original major errors|EVD E-F4 · Models outscored humans on original major errors]] (supports): Detection on the original benchmark shows what a model check could add to human review
    - [[sysrev/dgraph/evidence/EVD - Major-error scores stayed high on recent reports|EVD E-F10 · Major-error scores stayed high on recent reports]] (supports): Detection on the recent trial subset shows that a model check can find errors in newer reports
    - [[sysrev/dgraph/evidence/EVD - Overall detection varied widely across tested models|EVD E-F11 · Overall detection varied widely across tested models]] (supports): Sensitivity on the expanded trial set shows the potential reach of a supplementary check
    - [[sysrev/dgraph/evidence/EVD - Models also raised concerns on control reports|EVD E-F16 · Models also raised concerns on control reports]] (refutes): Flags on unmodified reports show why model comments may still need human judgment
    - [[sysrev/dgraph/evidence/EVD - Model reviews took minutes rather than hours|EVD E-F19 · Model reviews took minutes rather than hours]] (supports): Short model review times make a supplementary check practical to run
    - [[sysrev/dgraph/evidence/EVD - Higher detection sometimes cost more per review|EVD E-F20 · Higher detection sometimes cost more per review]] (supports): Low estimated costs for some models make a supplementary check practical to run

#### Refuted By (Brian et al. 2026)

None recorded. No claim of this paper refutes this question.

### Also asked in Tu et al. 2026

> [!info] Quotes
>
> "We introduce PaperAudit-Bench, a benchmark for evaluating paper-level error detection and error-aware automated review."<span class="cite" data-cite="Tu et al., 2026, p. 1, Abstract">3</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Tu et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[tuPaperAuditBenchBenchmarkingError2026-que-Q-Q1-quote.png]]

#### Supported By (Tu et al. 2026)

- [[sysrev/dgraph/claims/CLM - Structured error checks help LLMs find scientific errors in research reports|CLM C-C1b - Structured error checks help LLMs find scientific errors in research reports.]]: The claim describes how structured checking changes error detection
    - [[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors|EVD E-F4 · Deeper audits found more planted errors]] (supports): Deep mode tests a more intensive structured approach to error detection

- [[sysrev/dgraph/claims/CLM - Document-wide context helps LLMs find inconsistencies across sections of research reports|CLM C-C1c - Document-wide context helps LLMs find inconsistencies across sections of research reports.]]: The claim identifies when seeing the full document helps error detection
    - [[sysrev/dgraph/evidence/EVD - Shared memory helped find cross-section errors|EVD E-F5 · Shared memory helped find cross-section errors]] (supports): Removing shared document memory reduced detection of cross-section inconsistencies

- [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs find scientific errors using evidence from research reports|CLM C-C1d - Post-training helps compact LLMs find scientific errors using evidence from research reports.]]: The claim identifies post-training as a way to improve compact models' error detection
    - [[sysrev/dgraph/evidence/EVD - Post-training improved detection on held-out sections|EVD E-F14 · Post-training improved detection on held-out sections]] (supports): The held-out evaluation compares compact detectors before and after post-training

- [[sysrev/dgraph/claims/CLM - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors|CLM C-C3 - Post-training helps compact LLMs match or surpass larger general-purpose models at finding scientific errors.]]: The claim compares the error detection of post-trained compact models with that of larger models
    - [[sysrev/dgraph/evidence/EVD - Post-training improved detection on held-out sections|EVD E-F14 · Post-training improved detection on held-out sections]] (supports): The held-out comparison tests whether post-trained compact detectors can compete with larger models

- [[sysrev/dgraph/claims/CLM - LLM error checks can help authors audit their research reports before submission|CLM C-C4 - LLM error checks can help authors audit their research reports before submission.]]: The claim describes an assistive use for detecting errors in research reports
    - [[sysrev/dgraph/evidence/EVD - Combined audits matched more PubPeer issues|EVD E-F9 · Combined audits matched more PubPeer issues]] (supports): Transfer to reports discussed on PubPeer tests detection against naturally occurring issues

#### Refuted By (Tu et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs struggle to find errors scattered throughout research reports|CLM C-C1a - LLMs struggle to find errors scattered throughout research reports.]]: The claim identifies a kind of error that LLMs struggle to detect
    - [[sysrev/dgraph/evidence/EVD - Fast scans missed many planted errors|EVD E-F1 · Fast scans missed many planted errors]] (supports): Fast-mode results show the difficulty of finding injected errors across full reports
    - [[sysrev/dgraph/evidence/EVD - Standard coverage varied by detector and generator|EVD E-F3 · Standard coverage varied by detector and generator]] (supports): Standard-mode results show how much of the injected error set remains undetected
    - [[sysrev/dgraph/evidence/EVD - Deeper audits found more planted errors|EVD E-F4 · Deeper audits found more planted errors]] (refutes): Deep-mode results show that more intensive checking still misses some errors

### Also asked in Xi et al. 2026

> [!info] Quotes
>
> "In this work, we introduce Fault Localization Across Writing in Science (FLAWS), an automated benchmark consisting of 713 paper-error pairs designed to evaluate how effectively LLMs detect errors that undermine key claims in research papers."<span class="cite" data-cite="Xi et al., 2026, p. 1, Abstract">4</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Xi et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[xiFLAWSBenchmarkError2026-que-Q-Q1-quote.png]]

#### Supported By (Xi et al. 2026)

- [[sysrev/dgraph/claims/CLM - Frontier LLMs differ in how accurately they find errors that undermine research claims|CLM C-C2 - Frontier LLMs differ in how accurately they find errors that undermine research claims.]]: The claim shows that detection accuracy depends on which model does the checking
    - [[sysrev/dgraph/evidence/EVD - The best detector still missed most errors|EVD E-F1 · The best detector still missed most errors]] (supports): The benchmark recorded different detection rates for the tested models
    - [[sysrev/dgraph/evidence/EVD - The adjusted ranking kept the same leader|EVD E-F2 · The adjusted ranking kept the same leader]] (supports): The overall model ranking showed a clear leader on the benchmark
    - [[sysrev/dgraph/evidence/EVD - The leading models changed with list length|EVD E-F4 · The leading models changed with list length]] (supports): The comparison across candidate cutoffs showed how model performance varied with list length

#### Refuted By (Xi et al. 2026)

- [[sysrev/dgraph/claims/CLM - Frontier LLMs miss most errors that undermine research claims even when they can flag several passages|CLM C-C1 - Frontier LLMs miss most errors that undermine research claims even when they can flag several passages.]]: The claim describes how often the tested models miss claim-undermining errors
    - [[sysrev/dgraph/evidence/EVD - The best detector still missed most errors|EVD E-F1 · The best detector still missed most errors]] (supports): The best detection rate remained below half even at the largest tested candidate cutoff

- [[sysrev/dgraph/claims/CLM - LLMs appear to struggle to find scientific errors in computer science outside machine learning too|CLM C-C5 - LLMs appear to struggle to find scientific errors in computer science outside machine learning too.]]: The claim extends the detection result beyond the machine learning reports in the main benchmark
    - [[sysrev/dgraph/evidence/EVD - Outside machine learning, the short-list leader changed|EVD E-F11 · Outside machine learning, the short-list leader changed]] (supports): The preliminary extension found low detection performance on non-ML computer science reports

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
| `aliases` | QUE - How well can LLMs identify errors in research reports? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-11-29 |
| `updated` | 2026-11-30 |
| `nodeID` | 01a22516-3b85-7169-81c8-ee8a36fec624 |
| `draftID` | Q-Q4 |
| `title` | How well can LLMs identify errors in research reports? |
| `source` | [[sysrev/dgraph/source/tyserAIDrivenReviewSystems2024/Tyser et al. 2024]] |
| `citekey` | tyserAIDrivenReviewSystems2024 |
| `run_id` | 2026-11-27_batch04 |
| `tags` | dg/que; paper/tyserAIDrivenReviewSystems2024; appraisal/construct-validity/some-concerns; appraisal/internal-validity/high-risk; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/addressed; rigor/human-baseline/partial; rigor/train-dev-test/not-addressed; rigor/ablation-experiments/addressed; rigor/confidence-intervals/partial; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/not-addressed; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/addressed; transparency/exact-p-values/not-addressed; integrity/spin/not-addressed; task/error-detection |
| `page` | 1 |
| `check_writing_rules` | pass |
| `check_review_status` | pass |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How well can LLMs identify errors in research reports? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L1-M4-H6 |
| `tripod_llm_pct` | 49pct |
| `que_tier` | primary |
| `que_tier_reason` | accuracy of finding errors |
| `answers_RQ` | P, I, O |
| `taskType` | Error detection |

</details>
