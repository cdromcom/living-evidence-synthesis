---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Workload savings may be small if the second rater still needs to read items not assigned to them to understand the items they must assess."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone|EVD E-F8 · Human and model agreement filtered reporting items]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater|EVD E-F9 · Two methods pairings illustrate the trade-off]]"
  - "[[sysrev/dgraph/evidence/EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2|EVD E-F10 · Most trial pragmatism ratings still needed review]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a224db-5f83-7b44-ab83-4653d41c49b2
draftID: V-V2
title: "Workload savings may be small if the second rater still needs to read items not assigned to them to understand the items they must assess."
summary: "Fewer ratings may not mean less reading. A second rater may still need the full report to judge the deferred items."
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

Workload savings may be small if the second rater still needs to read items not assigned to them to understand the items they must assess.

### Supporting Quote

> [!info] Quotes
>
> "We cannot exclude that the reduction may not be that substantial, for example, if the context of the nondeferred items needs to be read and understood anyway before the deferred items are also appraised." (Woelfle et al., 2024, p. 9, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 9
> **Caption:** The quote from Woelfle et al., 2024, p. 9, Discussion, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-cvt-V-V2-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone|EVD E-F8 · Human and model agreement filtered reporting items]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater|EVD E-F9 · Two methods pairings illustrate the trade-off]]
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
