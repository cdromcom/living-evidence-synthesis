---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and|EVD E-F3 · Models struggled most with trial pragmatism]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRECIS-2 for 56 randomized|EVD E-F7 · Unanimity left few pragmatism ratings to use]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2|EVD E-F10 · Most trial pragmatism ratings still needed review]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a224db-5f85-7b2f-a866-ee49f17dfdde
draftID: V-V4
title: "The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample."
summary: "The trial sample favored pragmatic designs. The ranking of smaller models may change in a more balanced sample."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/cvt"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
page: "9"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

## Source

[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

### Limitation

The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample.

### Supporting Quote

> [!info] Quotes
>
> "Second, as discussed above, the dataset used in this study to assess PRECIS-2 contains mostly pragmatic trials and few explanatory ones. A more balanced dataset could complement the current findings and challenge the surprising superiority of GPT-3.5 and Mixtral-8x22B compared to larger models." (Woelfle et al., 2024, p. 9, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 9
> **Caption:** The quote from Woelfle et al., 2024, p. 9, Discussion, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-cvt-V-V4-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and|EVD E-F3 · Models struggled most with trial pragmatism]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRECIS-2 for 56 randomized|EVD E-F7 · Unanimity left few pragmatism ratings to use]]
- [[sysrev/dgraph/evidence/EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2|EVD E-F10 · Most trial pragmatism ratings still needed review]]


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
