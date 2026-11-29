---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Pairing the first human rater with an LLM may reduce the second rater's workload while keeping accuracy high for PRISMA and AMSTAR, but not for PRECIS-2."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a224db-5f81-71c8-8a22-583b1bc2a37e
draftID: C-C4
title: "Pairing the first human rater with an LLM may reduce the second rater's workload while keeping accuracy high for PRISMA and AMSTAR, but not for PRECIS-2."
summary: "Pairing a human with a model could spare a second rater many reporting and methods judgments, but most trial pragmatism judgments still needed review. The study did not establish time savings."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/clm"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
page: "10"
check_detail_check: "pass (supported; by another model)"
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
> "Pairing a ﬁrst human rater with an LLM as humaneAI collaboration may reduce workload for the second human rater for the assessment of reporting (PRISMA) and methodological rigor (AMSTAR) while maintaining very high accuracy but not for more complex tasks such as assessing pragmatism of clinical trials (PRE- CIS-2)." (Woelfle et al., 2024, p. 10, Conclusion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 10
> **Caption:** The quote from Woelfle et al., 2024, p. 10, Conclusion, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-clm-C-C4-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Claude 2 and human rater 1 checked 112 pediatric surgery systematic reviews against PRISMA, beating the rater alone|EVD E-F8 · Human and model agreement filtered reporting items]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus and human rater 1 appraised 112 pediatric surgery systematic reviews with AMSTAR, beating the rater|EVD E-F9 · Two methods pairings illustrate the trade-off]]
- [[sysrev/dgraph/evidence/EVD - GPT 3.5 paired with human rater 2 was the only pairing to significantly beat its human rater alone on PRECIS-2|EVD E-F10 · Most trial pragmatism ratings still needed review]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus|QUE Q-Q2 - For which evidence appraisal tasks could human–AI collaboration reduce the work of reaching human consensus]]
- [[sysrev/dgraph/questions/QUE - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters|QUE Q-Q8 - Can pairing a human rater with an LLM make evidence appraisal more efficient than using two human raters]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Workload savings may be small if the second rater still needs to read items not assigned to them to understand the|CVT V-V2 - Workload savings may be small if the second rater still needs to read items not assigned to them to understand the items they must assess.]]
- [[sysrev/dgraph/caveats/CVT - Because the consensus ratings were public, the authors could not rule out their presence in training data without|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]
- [[sysrev/dgraph/caveats/CVT - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more|CVT V-V4 - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample.]]
- [[sysrev/dgraph/caveats/CVT - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2|CVT V-V5 - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2.]]
- [[sysrev/dgraph/caveats/CVT - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]
- [[sysrev/dgraph/caveats/CVT - The reference standard was consensus between only two experts per dataset, not a definitive ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]
- [[sysrev/dgraph/caveats/CVT - Without measurements of the time humans spent appraising items and reaching consensus, the study could not quantify|CVT V-V8 - Without measurements of the time humans spent appraising items and reaching consensus, the study could not quantify time savings.]]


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
