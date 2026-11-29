---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Multimodal Claude 3 Opus averaged 63% accuracy versus 59% for text-only Claude 2, a modest gap the authors attributed more to model differences than to input format."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a224db-5f82-769e-b295-b4d8149b4bea
draftID: C-C5
title: "Multimodal Claude 3 Opus averaged 63% accuracy versus 59% for text-only Claude 2, a modest gap the authors attributed more to model differences than to input format."
summary: "The model that read page images had a modest average advantage over its text-only predecessor. The authors attributed more of the gap to model differences, but the comparison did not isolate input format."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/clm"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
page: "9"
check_detail_check: "pass (supported, supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "However, the difference in average accuracy between Claude-3- Opus (multimodal, 63%) and Claude-2 (text-only, 59%) was not major, and only a part of this difference is due to multimodality of the input datadthe presumably bigger part is due to LLM-properties." (Woelfle et al., 2024, p. 9, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 9
> **Caption:** The quote from Woelfle et al., 2024, p. 9, Discussion, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-clm-C-C5-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus led Claude 2, GPT-4, Mixtral-8x22B and GPT 3.5 on PRISMA, AMSTAR and PRECIS-2 across 112 pediatric|EVD E-F4 · Claude led on average, not everywhere]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Different prompts make it hard to compare the models directly|CVT V-V1 - Different prompts make it hard to compare the models directly.]]
- [[sysrev/dgraph/caveats/CVT - Because the consensus ratings were public, the authors could not rule out their presence in training data without|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]
- [[sysrev/dgraph/caveats/CVT - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]
- [[sysrev/dgraph/caveats/CVT - The reference standard was consensus between only two experts per dataset, not a definitive ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]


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
