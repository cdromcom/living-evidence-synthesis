---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How well can LLMs evaluate the novelty of research reports?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-12-05
updated: 2026-12-05
nodeID: 01a248f9-3f8f-7b32-8e8b-57fe67710210
draftID: Q-Q1
title: "How well can LLMs evaluate the novelty of research reports?"
source: "[[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026|Mostafa et al. 2026]]"
citekey: mostafaNoveltyReviewerLargeScale2026
run_id: 2026-12-05_e1-novelty
tags:
  - "dg/que"
  - "paper/zhangNovGaugeFineGrainedBenchmark2026"
  - "paper/wuNovBenchEvaluatingLarge2026"
  - "paper/mostafaNoveltyReviewerLargeScale2026"
  - "appraisal/construct-validity/some-concerns"
  - "appraisal/internal-validity/some-concerns"
  - "appraisal/external-validity/some-concerns"
  - "appraisal/statistical-rigor/high-risk"
  - "trust/reproducibility/some-concerns"
  - "rigor/baseline-adequacy/partial"
  - "rigor/human-baseline/partial"
  - "rigor/train-dev-test/partial"
  - "rigor/ablation-experiments/addressed"
  - "rigor/confidence-intervals/not-addressed"
  - "rigor/chance-corrected-metrics/not-addressed"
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
  - "integrity/ethical-approval/not-disclosed"
  - "integrity/funding-disclosure/disclosed"
  - "integrity/coi-disclosure/disclosed"
  - "top/code-check/addressed"
  - "top/repository-check/addressed"
  - "rigor/prompt-engineering/not-addressed"
  - "top/code-quality-fair/3"
  - "integrity/ai-writing-check/partial"
  - "tripod-llm/compliance/moderate"
page: "1"
check_writing_rules: "pass"
check_review_status: "content verified by JP"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
summary: "How well can LLMs evaluate the novelty of research reports?"
cssclasses:
  - dg-node
appraisal_overall: L0-M8-H3
tripod_llm_pct: 64pct
que_tier: primary
que_tier_reason: "Measures how well LLMs (I) judge the novelty of research reports (P), which is an accuracy outcome (O) in an evaluation of AI performance. An answer fills the P, I and O cells of the overarching question directly. The benchmark setting (S) is implied. No evidence items answer it yet, but the tier depends on what the question asks."
answers_RQ: "P, I, O"
taskType: "Novelty assessment"
---

## Question

How well can LLMs evaluate the novelty of research reports?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026|Mostafa et al. 2026]]
> [[sysrev/dgraph/source/wuNovBenchEvaluatingLarge2026|Wu et al. 2026]]
> [[sysrev/dgraph/source/zhangNovGaugeFineGrainedBenchmark2026|Zhang et al. 2026]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Furthermore, we analyze different LLMs’ abilities to assess originality and detect potential conceptual plagiarism."<span class="cite" data-cite="Mostafa et al., 2026, p. 1, Abstract">1</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Mostafa et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[mostafaNoveltyReviewerLargeScale2026-que-Q-Q1-quote.png]]


> [!info] Quotes
>
> "This paper addresses these challenges by introducing a reviewer-oriented framework for originality assessment, designed to generate human-like evaluative commentary that is explicitly grounded in systematic comparisons to relevant prior work."<span class="cite" data-cite="Mostafa et al., 2026, p. 2, Introduction">2</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Mostafa et al., 2026, p. 2, Introduction, highlighted on the page.
>
> ![[mostafaNoveltyReviewerLargeScale2026-que-Q-Q3-quote.png]]

## Supported By

> [!info] Claims that support this question, with the evidence under each claim (drafted from the paper; verify before citing)

#### Rating alignment and interpretability

- [[sysrev/dgraph/claims/CLM - Reviewer-oriented LLM frameworks like Novelty Reviewer assign novelty ratings in proportions close to those of peer|CLM C-C1a - Reviewer-oriented LLM frameworks like Novelty Reviewer assign novelty ratings in proportions close to those of peer reviewers.]]: The claim addresses how closely the model's rating distribution matches peer reviewers' judgments
    - [[sysrev/dgraph/evidence/EVD - Secondary Baselines gave more high ratings|EVD E-F27 · Secondary: Baselines gave more high ratings]] (supports): The plotted rating distribution tracks the proportions in the peer-review annotations

- [[sysrev/dgraph/claims/CLM - Reviewer-oriented LLM frameworks like Novelty Reviewer produce novelty assessments that readers can interpret|CLM C-C1b - Reviewer-oriented LLM frameworks like Novelty Reviewer produce novelty assessments that readers can interpret.]]: Interpretability addresses the aim of producing useful evaluative commentary on novelty

#### Baselines and retrieval

- [[sysrev/dgraph/claims/CLM - Reviewer-oriented LLM frameworks like Novelty Reviewer outperform baseline LLMs at assessing the novelty of research|CLM C-C1c - Reviewer-oriented LLM frameworks like Novelty Reviewer outperform baseline LLMs at assessing the novelty of research reports.]]: The claim summarizes how the system's novelty assessments compare with those of other models
    - [[sysrev/dgraph/evidence/EVD - Primary Retrieval led the held-out benchmark|EVD E-F1 · Primary: Retrieval led the held-out benchmark]] (supports): This result contributes benchmark evidence for the system's advantage over the baselines
    - [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone beat the baselines|EVD E-F2 · Primary: Fine-tuning alone beat the baselines]] (supports): This result contributes benchmark evidence for the system's advantage over the baselines
    - [[sysrev/dgraph/evidence/EVD - Primary Retrieval led at the unseen venue|EVD E-F10 · Primary: Retrieval led at the unseen venue]] (supports): This result contributes evidence of the system's advantage at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone also transferred to MIDL|EVD E-F11 · Primary: Fine-tuning alone also transferred to MIDL]] (supports): This result contributes evidence of the system's advantage at the unseen venue

- [[sysrev/dgraph/claims/CLM - Reviewer-oriented LLM frameworks like Novelty Reviewer outperform baseline LLMs at novelty assessment with or without|CLM C-C2a - Reviewer-oriented LLM frameworks like Novelty Reviewer outperform baseline LLMs at novelty assessment with or without retrieval.]]: The claim summarizes how the model ranks against alternatives on novelty assessment
    - [[sysrev/dgraph/evidence/EVD - Primary Retrieval led the held-out benchmark|EVD E-F1 · Primary: Retrieval led the held-out benchmark]] (supports): This finding gives a benchmark result for one version of Novelty Reviewer
    - [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone beat the baselines|EVD E-F2 · Primary: Fine-tuning alone beat the baselines]] (supports): This finding gives a benchmark result for the other version of Novelty Reviewer
    - [[sysrev/dgraph/evidence/EVD - Primary Best baseline for held-out ratings|EVD E-F3 · Primary: Best baseline for held-out ratings]] (supports): This baseline result provides a comparison for the system's benchmark performance
    - [[sysrev/dgraph/evidence/EVD - Primary The base model trailed fine-tuning|EVD E-F4 · Primary: The base model trailed fine-tuning]] (supports): This baseline result provides a comparison for the system's benchmark performance
    - [[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched held-out ratings|EVD E-F5 · Primary: Mistral rarely matched held-out ratings]] (supports): This baseline result provides a comparison for the system's benchmark performance
    - [[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched held-out ratings|EVD E-F6 · Primary: Qwen rarely matched held-out ratings]] (supports): This baseline result provides a comparison for the system's benchmark performance
    - [[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched held-out ratings|EVD E-F7 · Primary: SciLlama rarely matched held-out ratings]] (supports): This baseline result provides a comparison for the system's benchmark performance
    - [[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on held-out reports|EVD E-F8 · Primary: Paper Reviewer trailed on held-out reports]] (supports): This baseline result provides a comparison for the system's benchmark performance
    - [[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched held-out ratings|EVD E-F9 · Primary: OpenReviewer rarely matched held-out ratings]] (supports): This baseline result provides a comparison for the system's benchmark performance

- [[sysrev/dgraph/claims/CLM - Reviewer-oriented LLM frameworks like Novelty Reviewer assess novelty better when they retrieve relevant prior work|CLM C-C2b - Reviewer-oriented LLM frameworks like Novelty Reviewer assess novelty better when they retrieve relevant prior work.]]: The claim identifies which version performs better at assessing novelty
    - [[sysrev/dgraph/evidence/EVD - Primary Retrieval led the held-out benchmark|EVD E-F1 · Primary: Retrieval led the held-out benchmark]] (supports): This finding contributes the benchmark result for the comparison between versions
    - [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone beat the baselines|EVD E-F2 · Primary: Fine-tuning alone beat the baselines]] (supports): This finding contributes the benchmark result for the comparison between versions

#### Unseen venue generalization

- [[sysrev/dgraph/claims/CLM - Reviewer-oriented LLM frameworks like Novelty Reviewer assess novelty at venues they do not see during training|CLM C-C1e - Reviewer-oriented LLM frameworks like Novelty Reviewer assess novelty at venues they do not see during training.]]: The claim addresses whether the model can assess novelty outside its training venues
    - [[sysrev/dgraph/evidence/EVD - Primary Retrieval led at the unseen venue|EVD E-F10 · Primary: Retrieval led at the unseen venue]] (supports): This finding tests novelty assessment on submissions from a venue absent from training
    - [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone also transferred to MIDL|EVD E-F11 · Primary: Fine-tuning alone also transferred to MIDL]] (supports): This finding tests novelty assessment on submissions from a venue absent from training

- [[sysrev/dgraph/claims/CLM - Reviewer-oriented LLM frameworks like Novelty Reviewer outperform baseline LLMs at novelty assessment at unseen medical|CLM C-C3 - Reviewer-oriented LLM frameworks like Novelty Reviewer outperform baseline LLMs at novelty assessment at unseen medical imaging venues.]]: The claim compares novelty assessment performance outside the model's training venues
    - [[sysrev/dgraph/evidence/EVD - Primary Retrieval led at the unseen venue|EVD E-F10 · Primary: Retrieval led at the unseen venue]] (supports): This finding gives a Novelty Reviewer result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary Fine-tuning alone also transferred to MIDL|EVD E-F11 · Primary: Fine-tuning alone also transferred to MIDL]] (supports): This finding gives a Novelty Reviewer result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary Best baseline for MIDL rating accuracy|EVD E-F12 · Primary: Best baseline for MIDL rating accuracy]] (supports): This finding gives a baseline result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary The base model trailed on MIDL|EVD E-F13 · Primary: The base model trailed on MIDL]] (supports): This finding gives a baseline result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary Mistral rarely matched MIDL ratings|EVD E-F14 · Primary: Mistral rarely matched MIDL ratings]] (supports): This finding gives a baseline result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary Qwen rarely matched MIDL ratings|EVD E-F15 · Primary: Qwen rarely matched MIDL ratings]] (supports): This finding gives a baseline result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary SciLlama rarely matched MIDL ratings|EVD E-F16 · Primary: SciLlama rarely matched MIDL ratings]] (supports): This finding gives a baseline result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary Paper Reviewer trailed on MIDL reports|EVD E-F17 · Primary: Paper Reviewer trailed on MIDL reports]] (supports): This finding gives a baseline result at the unseen venue
    - [[sysrev/dgraph/evidence/EVD - Primary OpenReviewer rarely matched MIDL ratings|EVD E-F18 · Primary: OpenReviewer rarely matched MIDL ratings]] (supports): This finding gives a baseline result at the unseen venue

## Refuted By

> [!info] Claims that refute this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - General-purpose LLMs tend to overrate novelty compared with peer reviewers|CLM C-C4 - General-purpose LLMs tend to overrate novelty compared with peer reviewers.]]: The claim identifies the direction in which baseline novelty ratings tend to diverge from peer review
    - [[sysrev/dgraph/evidence/EVD - Secondary Baselines gave more high ratings|EVD E-F27 · Secondary: Baselines gave more high ratings]] (supports): The plotted distributions show that baseline models favor moderate or high ratings

### Also asked in Wu et al. 2026

> [!info] Quotes
>
> "To address this gap, we introduce NovBench, the first large-scale benchmark designed to evaluate LLMs’ capability to generate novelty evaluations in support of human peer review."<span class="cite" data-cite="Wu et al., 2026, p. 1, Abstract">3</span>

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Wu et al., 2026, p. 1, Abstract, highlighted on the page.
>
> ![[wuNovBenchEvaluatingLarge2026-que-Q-Q1-quote.png]]

#### Supported By (Wu et al. 2026)

None recorded.

#### Refuted By (Wu et al. 2026)

- [[sysrev/dgraph/claims/CLM - Giving LLMs retrieved material alone does not make them reliable judges of research novelty|CLM C-C1a - Giving LLMs retrieved material alone does not make them reliable judges of research novelty.]]: The claim identifies a limit on how well LLMs judge novelty even when given retrieved material
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]] (supports): Zero-shot results provide a baseline for judging whether retrieval resolves the gaps in novelty assessment
    - [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]] (supports): The retrieval results directly test whether access to related material resolves weaknesses in novelty assessment

- [[sysrev/dgraph/claims/CLM - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty|CLM C-C1b - The prompting strategies tested do not by themselves make LLMs reliable judges of research novelty.]]: The claim describes what LLMs still struggle with when the prompt changes
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]] (supports): Zero-shot performance shows the starting point for comparing changes to the prompt
    - [[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance|EVD E-F2 · Examples helped coverage more than relevance]] (supports): Few-shot performance tests whether examples in the prompt overcome weaknesses in novelty judgment
    - [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]] (supports): The retrieval condition tests another way of changing what the model sees in the prompt

- [[sysrev/dgraph/claims/CLM - LLMs often focus on different novelty claims than human reviewers do|CLM C-C2 - LLMs often focus on different novelty claims than human reviewers do.]]: The claim identifies missed reviewer priorities as a weakness in LLM novelty assessment
    - [[sysrev/dgraph/evidence/EVD - GPT-4o led most zero-shot measures|EVD E-F1 · GPT-4o led most zero-shot measures]] (supports): Zero-shot coverage measures overlap with the novelty points human reviewers raise
    - [[sysrev/dgraph/evidence/EVD - Examples helped coverage more than relevance|EVD E-F2 · Examples helped coverage more than relevance]] (supports): Few-shot coverage tests whether examples help models address the points human reviewers raise
    - [[sysrev/dgraph/evidence/EVD - Retrieval changed which general model led|EVD E-F3 · Retrieval changed which general model led]] (supports): Retrieval-based coverage tests whether related material helps models address reviewer priorities
    - [[sysrev/dgraph/evidence/EVD - Review-tuned models led on different measures|EVD E-F4 · Review-tuned models led on different measures]] (supports): The model comparison shows whether the coverage gap extends beyond a single model or setup
    - [[sysrev/dgraph/evidence/EVD - Some review-tuned models struggled with instructions|EVD E-F5 · Some review-tuned models struggled with instructions]] (supports): The specialized reviewer comparison shows whether peer-review training resolves the coverage gap
    - [[sysrev/dgraph/evidence/EVD - Models tracked introductions more closely than reviewers|EVD E-F6 · Models tracked introductions more closely than reviewers]] (supports): added after a person approved Opus 5.5's check (weak): LLMs track the introduction's novelty points more closely than reviewers do, which hints at a different focus

### Also asked in Zhang et al. 2026

> [!info] Quotes
>
> "We introduce NOVGAUGE, a benchmark designed to enable fine-grained diagnosis of novelty judgment."<span class="cite" data-cite="Zhang et al., 2026, p. 2, Introduction">4</span>

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Zhang et al., 2026, p. 2, Introduction, highlighted on the page.
>
> ![[zhangNovGaugeFineGrainedBenchmark2026-que-Q-Q3-quote.png]]

#### Supported By (Zhang et al. 2026)

None recorded.

#### Refuted By (Zhang et al. 2026)

- [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs|CLM C-C2 - LLMs have more trouble backing up novelty judgments when grouping reports than when comparing pairs.]]: The conclusion qualifies novelty judgments when models assess several reports at once
    - [[sysrev/dgraph/evidence/EVD - Primary Grouping scores trail scores for pairs|EVD E-F9 · Primary: Grouping scores trail scores for pairs]] (supports): The pairwise and grouping comparison shows a larger drop in verified performance for grouping
    - [[sysrev/dgraph/evidence/EVD - Primary Grouping explanations often outrun the excerpts|EVD E-F10 · Primary: Grouping explanations often outrun the excerpts]] (supports): The grouping results show that evidence checking substantially reduces even the leading model's performance
    - [[sysrev/dgraph/evidence/EVD - Secondary Grouping shifts rankings below the leaders|EVD E-F18 · Secondary: Grouping shifts rankings below the leaders]] (supports): added after a person approved Opus 5.5's check (weak): Rank shifts and Claude's collapse in grouping hint at harder grouping, but no direct pair-vs-group comparison

- [[sysrev/dgraph/claims/CLM - LLMs have the hardest time backing up judgments about whether a research method is new|CLM C-C3a - LLMs have the hardest time backing up judgments about whether a research method is new.]]: The claim distinguishes method judgments from judgments about tasks and problems
    - [[sysrev/dgraph/evidence/EVD - Primary Method overlap is harder to substantiate|EVD E-F4 · Primary: Method overlap is harder to substantiate]] (supports): The comparison across dimensions identifies method judgments as especially hard to substantiate

- [[sysrev/dgraph/claims/CLM - LLMs have more trouble backing up novelty judgments when they receive more of each report|CLM C-C3b - LLMs have more trouble backing up novelty judgments when they receive more of each report.]]: The amount of text affects how well models substantiate their judgments across novelty dimensions
    - [[sysrev/dgraph/evidence/EVD - Primary More text usually lowers verified scores|EVD E-F7 · Primary: More text usually lowers verified scores]] (supports): The comparison across input lengths shows that longer inputs can worsen evidence grounding

- [[sysrev/dgraph/claims/CLM - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there|CLM C-C4 - LLMs miss genuine overlap between research reports more often than they flag overlap that is not there.]]: The claim identifies the more common error in judging whether contributions overlap
    - [[sysrev/dgraph/evidence/EVD - Primary Models miss overlap more than they overcall it|EVD E-F5 · Primary: Models miss overlap more than they overcall it]] (supports): The error analysis shows more missed overlaps than false alarms

- [[sysrev/dgraph/claims/CLM - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence|CLM C-C5 - LLMs remain unreliable at judging scientific novelty when their judgments must be backed by evidence.]]: Weak evidence grounding limits confidence in model judgments across novelty dimensions
    - [[sysrev/dgraph/evidence/EVD - Primary Evidence checks sharply reduce pairwise scores|EVD E-F1 · Primary: Evidence checks sharply reduce pairwise scores]] (supports): The gap between raw and verified scores shows weak performance under the evidence requirement
    - [[sysrev/dgraph/evidence/EVD - Primary The lead changes after evidence checks|EVD E-F2 · Primary: The lead changes after evidence checks]] (supports): The verified pairwise scores show weak evidence-backed overlap judgments
    - [[sysrev/dgraph/evidence/EVD - Primary Review-tuned models score lower after verification|EVD E-F3 · Primary: Review-tuned models score lower after verification]] (supports): The model comparison shows that evidence grounding remains a problem across systems
    - [[sysrev/dgraph/evidence/EVD - Primary Grouping scores trail scores for pairs|EVD E-F9 · Primary: Grouping scores trail scores for pairs]] (supports): The grouping results extend the reliability concern beyond pairwise comparisons

> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5, Opus 5.5 · 2026-12-05 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-12-05 19:25 | `pirdot-v1.md` (not in a git repository) | `responses/7c377a642a65.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-12-05 19:33 | `recheck-v3.md` (not in a git repository) | `responses/7de622baf3ae.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 19:35 | `adjudicate-v2.md` (not in a git repository) | `responses/b16041d0c380.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/ecf7bccfca7a.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-12-05 20:13 | `draft-nodes-v6.md` (not in a git repository) | `responses/bdb709adcf52.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:20 | `draft-nodes-v6.md` (not in a git repository) | `responses/42916d37c74b.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b5dd7e078101.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/375e66b7c7b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/d004e5cdfd6d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/c6cd7f3ba6c1.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/97a833af3c1a.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/f035506d890a.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/eb24a83d9dbe.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b13b45b47b92.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/caa22b6324b5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/3da8c3919675.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/5f03b5bcbafd.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/a69beff13b2b.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/040e92df9705.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/566c0681dea2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/2b77536b8e86.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/7c7f26854ba4.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/e0cb8a3e1627.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b46ac414137d.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/8eac3c2e42f4.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b27111498ee2.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-12-05 20:21 | `evd-fix-v1.md` (not in a git repository) | `responses/b64d17553e9a.txt` |
> | question_tier | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:24 | `que-tier-v2.md` (not in a git repository) | `responses/5e3e988473b1.txt` |
> | link_reasons | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 20:26 | `link-reasons-v1.md` (not in a git repository) | `responses/6c0530776a65.txt` |
> | link_stance | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:20 | `link-stance-v1.md` (not in a git repository) | `responses/184243bbd0da.txt` |
> | link_stance2 | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-12-05 22:26 | `link-stance-v2.md` (not in a git repository) | `responses/661d93d74bd1.txt` |
> | link_check_opus | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:05 | `link-check-v1.md` (not in a git repository) | `responses/c138ef19e28c.txt` |
> | link_check_opus_new | Claude Opus 5.5 (`claude-opus-5-5`) | high | 2026-12-05 23:46 | `link-check-new-v1.md` (not in a git repository) | `responses/a3b761c6a1f4.txt` |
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
| `aliases` | QUE - How well can LLMs evaluate the novelty of research reports? |
| `overarchingRQ` | [[sysrev/indexes/QUE - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks/Overarching RQ - How accurately, quickly, and cost-effectively can AI models evaluate scholarly work in benchmarks?]] |
| `created` | 2026-12-05 |
| `updated` | 2026-12-05 |
| `nodeID` | 01a248f9-3f8f-7b32-8e8b-57fe67710210 |
| `draftID` | Q-Q1 |
| `title` | How well can LLMs evaluate the novelty of research reports? |
| `source` | [[sysrev/dgraph/source/mostafaNoveltyReviewerLargeScale2026/Mostafa et al. 2026]] |
| `citekey` | mostafaNoveltyReviewerLargeScale2026 |
| `run_id` | 2026-12-05_e1-novelty |
| `tags` | dg/que; paper/zhangNovGaugeFineGrainedBenchmark2026; paper/wuNovBenchEvaluatingLarge2026; paper/mostafaNoveltyReviewerLargeScale2026; appraisal/construct-validity/some-concerns; appraisal/internal-validity/some-concerns; appraisal/external-validity/some-concerns; appraisal/statistical-rigor/high-risk; trust/reproducibility/some-concerns; rigor/baseline-adequacy/partial; rigor/human-baseline/partial; rigor/train-dev-test/partial; rigor/ablation-experiments/addressed; rigor/confidence-intervals/not-addressed; rigor/chance-corrected-metrics/not-addressed; rigor/multiple-comparisons/not-addressed; rigor/data-leakage/partial; rigor/statistical-power/not-justified; rigor/study-type/exploratory; transparency/effect-size/partial; transparency/exact-p-values/not-addressed; integrity/spin/partial; task/novelty-assessment |
| `page` | 1 |
| `check_writing_rules` | pass |
| `check_review_status` | content verified by JP |
| `drafted_by` | sol |
| `checked_by` | scripts and decision models only; no human has read this page |
| `summary` | How well can LLMs evaluate the novelty of research reports? |
| `cssclasses` | dg-node |
| `appraisal_overall` | L0-M8-H3 |
| `tripod_llm_pct` | 64pct |
| `que_tier` | primary |
| `que_tier_reason` | Measures how well LLMs (I) judge the novelty of research reports (P), which is an accuracy outcome (O) in an evaluation of AI performance. An answer fills the P, I and O cells of the overarching question directly. The benchmark setting (S) is implied. No evidence items answer it yet, but the tier depends on what the question asks. |
| `answers_RQ` | P, I, O |
| `taskType` | Novelty assessment |

</details>
