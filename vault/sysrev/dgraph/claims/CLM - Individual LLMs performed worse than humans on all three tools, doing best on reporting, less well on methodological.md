---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - Individual LLMs performed worse than humans on all three tools, doing best on reporting, less well on methodological rigor, and too poorly on trial pragmatism to be useful in research practice."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a224db-5f7e-760d-a517-cf2dbfb2b5e9
draftID: C-C1
title: "Individual LLMs performed worse than humans on all three tools, doing best on reporting, less well on methodological rigor, and too poorly on trial pragmatism to be useful in research practice."
summary: "The tested models appraised evidence less accurately than humans on all three tools. They generally did best on reporting and worst on trial pragmatism."
source: "[[sysrev/dgraph/source/woelfleBenchmarkingHumanAICollaboration2024|Woelfle et al. 2024]]"
citekey: woelfleBenchmarkingHumanAICollaboration2024
run_id: 2026-11-27_batch02
tags:
  - "dg/clm"
  - "paper/woelfleBenchmarkingHumanAICollaboration2024"
page: "8"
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
> "Individual LLMs performed significantly worse than humans for all three evidence appraisal tools. They generally performed best for reporting assessment with PRISMA, followed by the assessment of systematic review methodological rigor with AMSTAR. For the assessment of clinical trial pragmatism through PRECIS-2, the accuracy was poor and not useful in research practice." (Woelfle et al., 2024, p. 8, Discussion)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 8
> **Caption:** The quote from Woelfle et al., 2024, p. 8, Discussion, highlighted on the page.
>
> ![[woelfleBenchmarkingHumanAICollaboration2024-clm-C-C1-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B checked 112 pediatric surgery systematic reviews against|EVD E-F1 · Models trailed humans on reporting checks]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B appraised 112 pediatric surgery systematic reviews with|EVD E-F2 · Models trailed humans on review methods]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus, Claude 2, GPT-4, GPT 3.5 and Mixtral-8x22B rated 56 randomized trials from PragMeta with PRECIS-2 and|EVD E-F3 · Models struggled most with trial pragmatism]]
- [[sysrev/dgraph/evidence/EVD - Claude 3 Opus led Claude 2, GPT-4, Mixtral-8x22B and GPT 3.5 on PRISMA, AMSTAR and PRECIS-2 across 112 pediatric|EVD E-F4 · Claude led on average, not everywhere]]
- [[sysrev/dgraph/evidence/EVD - Human raters appraising 97 systematic reviews and 56 trials agreed less with each other on PRECIS-2 than on AMSTAR or|EVD E-F12 · Humans agreed least with each other on pragmatism]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How closely do LLM appraisals of research reports match human consensus|QUE Q-Q1 - How closely do LLM appraisals of research reports match human consensus]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' alignment with reporting guidelines|QUE Q-Q3 - How accurately can LLMs evaluate research reports' alignment with reporting guidelines]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs evaluate research reports' methodological rigor|QUE Q-Q4 - How accurately can LLMs evaluate research reports' methodological rigor]]
- [[sysrev/dgraph/questions/QUE - How accurately can LLMs judge how closely clinical trial designs reflect routine care|QUE Q-Q5 - How accurately can LLMs judge how closely clinical trial designs reflect routine care]]
- [[sysrev/dgraph/questions/QUE - How does LLM accuracy change as evidence appraisal tasks get harder|QUE Q-Q6 - How does LLM accuracy change as evidence appraisal tasks get harder]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Different prompts make it hard to compare the models directly|CVT V-V1 - Different prompts make it hard to compare the models directly.]]
- [[sysrev/dgraph/caveats/CVT - Because the consensus ratings were public, the authors could not rule out their presence in training data without|CVT V-V3 - Because the consensus ratings were public, the authors could not rule out their presence in training data without retesting on new datasets.]]
- [[sysrev/dgraph/caveats/CVT - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more|CVT V-V4 - The PRECIS-2 dataset contained mostly pragmatic trials, and the smaller models' advantage might not hold in a more balanced sample.]]
- [[sysrev/dgraph/caveats/CVT - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2|CVT V-V5 - Results from older versions of the tools may only partly apply to PRISMA 2020 and AMSTAR-2.]]
- [[sysrev/dgraph/caveats/CVT - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as|CVT V-V6 - Only Claude 3 Opus could process images, so the other models could miss evidence in flowcharts or tables presented as images.]]
- [[sysrev/dgraph/caveats/CVT - The reference standard was consensus between only two experts per dataset, not a definitive ground truth|CVT V-V7 - The reference standard was consensus between only two experts per dataset, not a definitive ground truth.]]
- [[sysrev/dgraph/caveats/CVT - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models|CVT V-V9 - The standalone accuracy results apply to the tested prompts and may differ with other prompts or fine-tuned models.]]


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
