---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
aliases:
  - "CVT - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2."
appliesTo:
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B checked 112 pediatric surgery systematic reviews against|EVD E-F1 · Models trailed humans on reporting checks]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with|EVD E-F2 · Models trailed humans on review methods]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRISMA for 112 pediatric|EVD E-F5 · Stricter model agreement improved reporting ratings]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on AMSTAR for 112 pediatric|EVD E-F6 · Stricter agreement sent most methods items back]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone|EVD E-F8 · Human and model agreement filtered reporting items]]"
  - "[[sysrev/dgraph/evidence/EVD - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater|EVD E-F9 · Two methods pairings illustrate the trade-off]]"
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a224db-5f85-7339-8545-91960e427768
draftID: V-V5
title: "Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2."
summary: "The reporting and methods tools have changed. Results from the older checklists may not carry over to the updated versions."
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

Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2.

### Supporting Quote

> [!info] Quotes
>
> "Third, 2 of the 3 tools used have seen updates in recent years: PRISMA 2020 [33] and AMSTAR-2 [34], meaning the current results might only partly apply to them." (Woelfle et al., 2024, p. 9, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 9
> **Caption:** The quote from Woelfle et al., 2024, p. 9, Discussion, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-cvt-V-V5-quote.png]]

### Applies To

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B checked 112 pediatric surgery systematic reviews against|EVD E-F1 · Models trailed humans on reporting checks]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with|EVD E-F2 · Models trailed humans on review methods]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on PRISMA for 112 pediatric|EVD E-F5 · Stricter model agreement improved reporting ratings]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B agreed more with consensus on AMSTAR for 112 pediatric|EVD E-F6 · Stricter agreement sent most methods items back]]
- [[sysrev/dgraph/evidence/EVD - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone|EVD E-F8 · Human and model agreement filtered reporting items]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater|EVD E-F9 · Two methods pairings illustrate the trade-off]]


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
