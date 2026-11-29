---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus?"
overarchingRQ: "[[sysrev/dgraph/questions/QUE - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f7c-75e9-8ba5-414d2beef661
draftID: Q-Q2
title: "For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus?"
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
page: "1"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Question

For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/dgraph/questions/QUE - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "The objective was to quantify the agreement of LLMs with human consensus in appraisal of scientific reporting (Preferred Reporting Items for Systematic reviews and Meta-Analyses [PRISMA]) and methodological rigor (A MeaSurement Tool to Assess systematic Reviews [AMSTAR]) of systematic reviews and design of clinical trials (PRagmatic Explanatory Continuum Indicator Summary 2 [PRECIS-2]) and to identify areas where collaboration between humans and artificial intelligence (AI) would outperform the traditional consensus process of human raters in efficiency." (Woelfle et al., 2024, p. 1, Abstract)

> [!grounding]- Grounding screenshot: quote, p. 1
> **Caption:** The quote from Woelfle et al., 2024, p. 1, Abstract, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-que-Q-Q2-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - A human-LLM pair can reduce second-rater workload for reporting appraisal|CLM C-C4a - A human-LLM pair can reduce second-rater workload for reporting appraisal.]]
    - [[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items|EVD E-F8 · Human and model agreement filtered reporting items]]

- [[sysrev/dgraph/claims/CLM - A human-LLM pair can reduce second-rater workload for methodological appraisal|CLM C-C4b - A human-LLM pair can reduce second-rater workload for methodological appraisal.]]
    - [[sysrev/dgraph/evidence/EVD - Two methods pairings illustrate the trade-off|EVD E-F9 · Two methods pairings illustrate the trade-off]]

- [[sysrev/dgraph/claims/CLM - A human-LLM pair does not reduce workload for trial pragmatism appraisal|CLM C-C4c - A human-LLM pair does not reduce workload for trial pragmatism appraisal.]]
    - [[sysrev/dgraph/evidence/EVD - Most trial pragmatism ratings still needed review|EVD E-F10 · Most trial pragmatism ratings still needed review]]

## Refuted By

None recorded. The extraction does not yet say whether an evidence item supports or refutes a claim.


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/a95196d19d7a.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/e97a3d96e694.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/04e13dafba94.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/1e6218194fd4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/62339c1ea808.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/5c45c141b78e.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/7de964f16fc5.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/58156c39a565.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/650995e4d738.txt` |
> | draft_rework | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `evd-fix-v1.md` (not in a git repository) | `responses/c451875195cb.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
