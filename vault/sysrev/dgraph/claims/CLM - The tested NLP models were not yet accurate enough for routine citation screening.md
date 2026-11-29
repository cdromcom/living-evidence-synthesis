---
NodeFormality: draft
human_reviewed: no
status: "test, not validated"
TruthValue: 0.5
aliases:
  - "CLM - The tested NLP models were not yet accurate enough for routine citation screening."
created: 2026-11-28
updated: 2026-11-28
nodeID: 01a22514-b47e-76ff-82fd-65bd98560a27
draftID: C-C4
title: "The tested NLP models were not yet accurate enough for routine citation screening."
summary: "The tested models were not accurate enough for routine citation screening. In practice, a future tool could flag citations for human review rather than decide whether they are correct."
source: "[[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]"
citekey: sarolAssessingCitationIntegrity2024
run_id: 2026-11-27_batch02
tags:
  - "dg/clm"
  - "paper/sarolAssessingCitationIntegrity2024"
page: "7"
check_detail_check: "pass (supported; by another model)"
check_writing_rules: "pass"
check_review_status: "pass"
drafted_by: "sol"
checked_by: "scripts and decision models only; no human has read this page"
---

### Key Papers Making This Claim

> [!info] Papers
>
> [[sysrev/dgraph/source/sarolAssessingCitationIntegrity2024|Sarol et al. 2024]]

### Snippet: Quote(s) & Screenshots

> [!info] Quotes
>
> "While the performance of the models are not yet high for practical use, with further improvements, such models could help authors in improving their citation practices and journals in scrutinizing submitted manuscripts more effectively for citation integrity errors." (Sarol et al., 2024, p. 7, Conclusions)

> [!grounding]- 🪏 Grounding screenshot: quote, p. 7
> **Caption:** The quote from Sarol et al., 2024, p. 7, Conclusions, highlighted on the page.
>
> ![[sarolAssessingCitationIntegrity2024-clm-C-C4-quote.png]]

### Supporting Evidence

> [!info] EVDs from the cited paper (drafted from the paper; verify before citing)

- [[sysrev/dgraph/evidence/EVD - Fine-tuned PubMedBERT identified citation contexts in PMC-OA biomedical research reports but scored slightly below|EVD E-F1 · The citation sentence beat the trained selector]]
- [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo used 5-shot prompting to identify citation contexts in PMC-OA biomedical research reports but scored|EVD E-F2 · Prompting did not improve context selection]]
- [[sysrev/dgraph/evidence/EVD - BM25 with MonoT5 retrieved evidence in PMC-OA biomedical research reports, with full-context queries ahead of|EVD E-F3 · Longer queries retrieved slightly more evidence]]
- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations from a corpus of 3063; 20 retrieved sentences did not significantly beat title|EVD E-F4 · Retrieved evidence raised MultiVerS scores numerically]]
- [[sysrev/dgraph/evidence/EVD - MultiVerS checked biomedical citations against human labels with top 5, top 10 or top 20 plus training annotations|EVD E-F5 · Other evidence setups did not improve MultiVerS]]
- [[sysrev/dgraph/evidence/EVD - GPT-4 used 4-shot prompting to check biomedical citations from a corpus of 3063 with 5 retrieved sentences, scoring|EVD E-F6 · GPT-4 scored higher overall but missed errors]]
- [[sysrev/dgraph/evidence/EVD - GPT-3.5-turbo-0613 used 4-shot prompting to check biomedical citations from a corpus of 3063 and did not differ|EVD E-F7 · The smaller prompted model rarely detected errors]]

### Answers Question(s)

- [[sysrev/dgraph/questions/QUE - How well can NLP models identify citation errors in biomedical research reports|QUE Q-Q1 - How well can NLP models identify citation errors in biomedical research reports]]
- [[sysrev/dgraph/questions/QUE - How well can NLP models identify inaccurate citations at scale|QUE Q-Q2 - How well can NLP models identify inaccurate citations at scale]]
- [[sysrev/dgraph/questions/QUE - How well can NLP models identify citation errors in biomedical research reports|QUE Q-Q3 - How well can NLP models screen research reports for citation errors]]

### Caveats

> [!info] Caveats that apply to the evidence under this claim

- [[sysrev/dgraph/caveats/CVT - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and|CVT V-V1 - Annotators without topic-specific expertise achieved only fair agreement on which sentences counted as evidence and whether citations were accurate.]]
- [[sysrev/dgraph/caveats/CVT - The study did not distinguish citations that mattered to the citing report from those included in passing|CVT V-V2 - The study did not distinguish citations that mattered to the citing report from those included in passing.]]
- [[sysrev/dgraph/caveats/CVT - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material|CVT V-V3 - The study excluded citations whose relevant evidence appeared in tables, figures, or supplementary material.]]
- [[sysrev/dgraph/caveats/CVT - The model evaluation used only three broad classes rather than testing whether models could distinguish specific|CVT V-V4 - The model evaluation used only three broad classes rather than testing whether models could distinguish specific citation errors.]]
- [[sysrev/dgraph/caveats/CVT - GPT-3.5-turbo and GPT-4 were tested with only the top five retrieved sentences and slight variations on one|CVT V-V5 - GPT-3.5-turbo and GPT-4 were tested with only the top five retrieved sentences and slight variations on one hand-written prompt.]]
- [[sysrev/dgraph/caveats/CVT - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when|CVT V-V6 - The sentence retriever was not trained on the annotated evidence and missed nearly half of those sentences even when returning its top 20 results.]]


> [!info]- AI use: Gemini 4 Neon, GPT-6.2 Sol, Sonnet 5.5 · 2026-11-28 · not yet human-checked
>
> | Step | Model and version | Effort | Accessed (UTC) | Prompt | Response |
> |---|---|---|---|---|---|
> | picost | Gemini 4 Neon (`gemini-4-neon`) | high | 2026-11-28 01:23 | `picost-v7.md` (not in a git repository) | `responses/ccf2be129ce6.txt` |
> | recheck | GPT-6.2 Sol (`gpt-6.2-sol`) | high | 2026-11-28 01:39 | `recheck-v2.md` (not in a git repository) | `responses/30a0dc43520e.txt` |
> | adjudicate | Claude Sonnet 5.5 (`claude-sonnet-5-5`) | high | 2026-11-28 01:50 | `adjudicate-v2.md` (not in a git repository) | `responses/2140b3b5c47e.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/7472264289f4.txt` |
> | draft_r0 | GPT-6.2 Sol (`gpt-6.2-sol`) | medium | 2026-11-28 01:57 | `draft-nodes-v4.md` (not in a git repository) | `responses/9df63cddb38a.txt` |
> | draft_check | Gemini 4 Neon (`gemini-4-neon`) | medium | 2026-11-28 02:00 | `draft-nodes-v4.md` (not in a git repository) | `responses/9e3fa528f742.txt` |
>
> **Role:** extracted and drafted this node from the PDF · **Sections:** all · **Checked by:** not yet human-checked
> Run 2026-11-27_batch02 (`pipeline/runs/<run>/`: `calls.jsonl`, `responses/`) · [[pipeline/provenance/AI-disclosure|full AI disclosure (GAMER)]]
