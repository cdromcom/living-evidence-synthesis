---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines?"
overarchingRQ: "[[sysrev/indexes/QUE - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?]]"
created: 2026-11-29
updated: 2026-11-29
nodeID: 01a224db-5f7c-7edb-81fc-2557ba81609b
draftID: Q-Q3
title: "How accurately can LLMs evaluate research reports' alignment with reporting guidelines?"
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/que"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
page: "2"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Question

How accurately can LLMs evaluate research reports' alignment with reporting guidelines?

### Overarching Question

> [!info] The project-level research question that every question from a paper serves

- [[sysrev/indexes/QUE - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks|Overarching RQ - How accurately, quickly and cost-effectively can AI models evaluate scholarly work in benchmarks?]]

### Key Papers Asking Question

> [!info] Papers
>
> [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "Our objectives were to quantify the agreement of 5 individual LLMs with human consensus in the assessment of evidence appraisal tools of different levels of complexity: reporting (PRISMA) and methodological rigor (AMSTAR) of systematic reviews, and degree of pragmatism of clinical trials (PRECIS-2)." (Woelfle et al., 2024, p. 2, Introduction)

> [!grounding]- Grounding screenshot: quote, p. 2
> **Caption:** The quote from Woelfle et al., 2024, p. 2, Introduction, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-que-Q-Q3-quote.png]]

## Supported By

> [!info] Claims that answer this question, with the evidence under each claim (drafted from the paper; verify before citing)

- [[sysrev/dgraph/claims/CLM - LLMs alone appraise reporting quality less accurately than human raters|CLM C-C1a - LLMs alone appraise reporting quality less accurately than human raters.]]
    - [[sysrev/dgraph/evidence/EVD - Models trailed humans on reporting checks|EVD E-F1 · Models trailed humans on reporting checks]]

- [[sysrev/dgraph/claims/CLM - Page-image input gives LLMs only a modest advantage in evidence appraisal|CLM C-C5 - Page-image input gives LLMs only a modest advantage in evidence appraisal.]]
    - [[sysrev/dgraph/evidence/EVD - Claude led on average, not everywhere|EVD E-F4 · Claude led on average, not everywhere]]

- [[sysrev/dgraph/evidence/EVD - Stricter model agreement improved reporting ratings|EVD E-F5 · Stricter model agreement improved reporting ratings]]
- [[sysrev/dgraph/evidence/EVD - Human and model agreement filtered reporting items|EVD E-F8 · Human and model agreement filtered reporting items]]
- [[sysrev/dgraph/evidence/EVD - Repeatability varied across models on reporting|EVD E-F13 · Repeatability varied across models on reporting]]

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
